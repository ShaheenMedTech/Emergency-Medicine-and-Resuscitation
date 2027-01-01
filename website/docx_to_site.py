"""Turn the book's DOCX into MkDocs pages, one page per chapter.

The DOCX stays the single source: this script reads its paragraph styles
(Heading 1-3, Sub Label, Clinical Bullet, Callout, Pearl, Figure ...) and writes
Markdown/HTML pages, the figures and the site navigation. It stops with an error
if it meets a style it does not know, so that no text is lost silently.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

HERE = Path(__file__).resolve().parent
DOCS = HERE / "docs"
BOOK = DOCS / "book"
IMG = DOCS / "assets" / "figures"
W = qn("w:x")[:-1]
A_BLIP, R_EMBED = qn("a:blip"), qn("r:embed")
NAVY = "0B2545"
esc = lambda s: html.escape(s, quote=False)
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower().replace("&", "and")).strip("-")[:60].strip("-")


def text_of(el):
    return "".join(t.text or "" for t in el.iter(W + "t"))


def style_of(p):
    s = p.find(W + "pPr/" + W + "pStyle")
    return s.get(W + "val") if s is not None else "Normal"


def on(rpr, tag):
    x = rpr.find(W + tag) if rpr is not None else None
    return x is not None and x.get(W + "val") not in ("0", "false")


def inline(p):
    """Runs of a paragraph as HTML: bold, italics, sub/superscript, line breaks."""
    out = []
    for r in p.iter(W + "r"):
        rpr, s = r.find(W + "rPr"), ""
        for c in r:
            if c.tag == W + "t":
                s += esc((c.text or "").replace("\u200f", " "))
            elif c.tag == W + "br" and c.get(W + "type") != "page":
                s += "<br>"
            elif c.tag == W + "tab":
                s += " "
        if not s.strip():
            out.append(s)
            continue
        va = rpr.find(W + "vertAlign") if rpr is not None else None
        if va is not None and va.get(W + "val") in ("subscript", "superscript"):
            k = va.get(W + "val")[:3]
            s = f"<{k}>{s}</{k}>"
        if on(rpr, "i"):
            s = f"<em>{s}</em>"
        if on(rpr, "b"):
            s = f"<strong>{s}</strong>"
        out.append(s)
    h = "".join(out).replace("</strong><strong>", "")
    return re.sub(r"(<br>\s*){2,}", "<br>", h).strip()


def table(tbl):
    rows = tbl.findall(W + "tr")
    grid = []  # cells as [row, col, rowspan, colspan, element]
    opened = {}
    for ri, tr in enumerate(rows):
        col = 0
        for tc in tr.findall(W + "tc"):
            pr = tc.find(W + "tcPr")
            gs, vm = pr.find(W + "gridSpan"), pr.find(W + "vMerge")
            span = int(gs.get(W + "val")) if gs is not None else 1
            if vm is not None and vm.get(W + "val") != "restart" and col in opened:
                opened[col][2] += 1
                if text_of(tc).strip():
                    raise SystemExit("text inside a merged table cell: " + text_of(tc)[:80])
            else:
                cell = [ri, col, 1, span, tc]
                grid.append(cell)
                opened[col] = cell
            col += span
    cols = max(c[1] + c[3] for c in grid)
    data = tbl.find(".//" + W + "tblHeader") is not None and cols > 1
    o = [f'<div class="tw"><table class="{"data" if data else "flow"}">']
    for ri in range(len(rows)):
        o.append("<tr>")
        for r, c, rs, cs, tc in (x for x in grid if x[0] == ri):
            sh = tc.find(W + "tcPr/" + W + "shd")
            head = sh is not None and sh.get(W + "fill") == NAVY
            body = "<br>".join(x for x in (inline(p) for p in tc.findall(W + "p")) if x)
            tag = "th" if head else "td"
            at = (f' rowspan="{rs}"' if rs > 1 else "") + (f' colspan="{cs}"' if cs > 1 else "")
            o.append(f"<{tag}{at}>{body}</{tag}>")
        o.append("</tr>")
    return "".join(o) + "</table></div>"


class Page:
    def __init__(self, path, title, meta=""):
        self.path, self.title, self.out, self.items = path, title, [], []
        self.meta = meta

    def flush(self):
        if self.items:
            self.out.append("<ul>" + "".join(f"<li>{i}</li>" for i in self.items) + "</ul>")
            self.items = []

    def add(self, s):
        self.flush()
        self.out.append(s)

    def write(self):
        self.flush()
        f = BOOK / self.path
        f.parent.mkdir(parents=True, exist_ok=True)
        head = f"---\ntitle: {json.dumps(self.title, ensure_ascii=False)}\n{self.meta}---\n\n"
        f.write_text(head + "\n\n".join(self.out) + "\n", encoding="utf-8")


def nice(s):
    """Section names are in capitals in the DOCX; use title case, keep abbreviations."""
    s = s.title()
    return re.sub(r"\b(Als|Ed|Gu)\b", lambda m: m[0].upper(), s).replace("'S", "'s")


def md_heading(level, t):
    t = esc(re.sub(r"^(\d+)\.\s", r"\1\\. ", t))
    return "#" * level + " " + re.sub(r"([*_`\[\]])", r"\\\1", t)


def main(src):
    doc = Document(src)
    for d in (BOOK, IMG):
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)

    def image(el):
        rid = el.find(".//" + A_BLIP).get(R_EMBED)
        part = doc.part.related_parts[rid]
        name = Path(str(part.partname)).name
        (IMG / name).write_bytes(part.blob)
        alt = next(iter(el.iter(qn("wp:docPr")))).get("descr") or ""
        return name, alt

    pages, nav = [], []
    page = sec = None
    skip = opener = False
    bg = None
    fig = None
    used = set()

    def new(path, title, meta=""):
        nonlocal page
        if path in used:
            raise SystemExit("two pages with one address: " + path)
        used.add(path)
        page = Page(path, title, meta)
        pages.append(page)
        return page

    started = False
    for el in doc.element.body:
        if el.tag == W + "sectPr":
            continue
        if el.tag == W + "tbl":
            if skip:
                raise SystemExit("table in a skipped part")
            if opener:  # the rapid pathway on a section title page
                cells = [[text_of(p) for p in tc.findall(W + "p")] for tc in el.iter(W + "tc")]
                steps = [c for c in cells if len(c) == 2]
                sec["steps"] = steps
            else:
                page.add(table(el))
            continue
        st, t = style_of(el), text_of(el).strip()
        pic = el.find(".//" + W + "drawing") is not None
        if st == "Spacer":
            if pic:
                n, alt = image(el)
                if alt.startswith("Section "):
                    bg = n
                else:
                    (IMG / n).unlink()  # covers
            elif t:
                raise SystemExit("text in a Spacer paragraph: " + t[:80])
            continue
        if st in ("TOC1", "TOC2"):
            continue
        if st in ("Heading1", "FrontTitle"):
            skip, opener, fig = t in ("BOOK STRUCTURE", "TABLE OF CONTENTS"), False, None
            if skip:
                continue
            m = re.match(r"SECTION (\d+) — (.*)", t)
            a = re.match(r"APPENDIX ([A-Z]) — (.*)", t)
            if m:
                n, name = int(m[1]), m[2]
                sec = dict(n=n, name=name, dir=f"section-{n:02d}", bg=bg, focus=[], steps=[], title="", chapters=[])
                sec["page"] = new(sec["dir"] + "/index.md", f"Section {n:02d}: {nice(name)}", "hide:\n  - toc\n")
                nav.append(sec)
                opener = True
            else:
                sec = None
                title = f"Appendix {a[1]}: {nice(a[2])}" if a else t
                new(("appendix-" + a[1].lower() if a else slug(t)) + ".md", title)
                page.add(md_heading(1, title))
                nav.append(page)
            continue
        if skip:
            continue
        if not t and not pic:
            continue
        if st == "Heading2":
            opener = False
            if sec:
                new(f"{sec['dir']}/{slug(t)}.md", t)
                page.add(f'<p class="crumb">Section {sec["n"]:02d}</p>')
                page.add(md_heading(1, t))
                sec["chapters"].append(page)
            else:
                page.add(md_heading(2, t))
            continue
        if opener and st == "OpenerTitle":
            if t.startswith("•"):
                sec["focus"].append(t[1:].strip())
            elif t != "CLINICAL FOCUS":
                sec["title"] = t
            continue
        if opener:  # overview text after a title page belongs to the section page
            opener = False
        h = inline(el)
        if st == "Heading3":
            page.add(md_heading(2, t))
        elif st == "SubLabel":
            page.add(f"<h3>{re.sub('</?strong>', '', h)}</h3>")
        elif st == "ClinicalBullet":
            page.items.append(h)
        elif st == "Normal":
            page.add(f"<p>{h}</p>")
        elif st == "TableTitle":
            page.add(f'<p class="tt">{re.sub("</?strong>", "", h)}</p>')
        elif st == "Callout":
            page.add(f'<div class="call">{h}</div>')
        elif st == "Pearl":
            page.add(f'<div class="call pearl">{h}</div>')
        elif st == "Figure":
            fig = image(el)
        elif st == "FigureCaption":
            n, alt = fig
            depth = "../" * (page.path.count("/") + 2)
            page.add(f'<figure><img src="{depth}assets/figures/{n}" alt="{html.escape(alt)}" loading="lazy"><figcaption>{h}</figcaption></figure>')
            fig = None
        else:
            raise SystemExit(f"unknown style {st!r}: {t[:80]}")

    for s in nav:
        if isinstance(s, Page):
            continue
        p = s["page"]
        rest, p.out = p.out + ([] if not p.items else ["<ul>" + "".join(f"<li>{i}</li>" for i in p.items) + "</ul>"]), []
        p.items = []
        p.out.append(f'<div class="hero" style="background-image:url(../../assets/figures/{s["bg"]})"></div>')
        p.out.append(f'<p class="crumb">Section {s["n"]:02d}</p>')
        p.out.append(md_heading(1, s["page"].title.split(": ", 1)[1]))
        if s["steps"]:
            p.out.append(f'<p class="tt">{esc(s["title"])}</p>')
            p.out.append('<ol class="steps">' + "".join(f"<li><strong>{esc(a)}</strong><span>{esc(b)}</span></li>" for a, b in s["steps"]) + "</ol>")
        p.out.append('<div class="grid-ch">' + "".join(f'<a href="{Path(c.path).stem}/">{esc(c.title)}</a>' for c in s["chapters"]) + "</div>")
        p.out += rest
    for p in pages:
        p.write()

    Y = lambda s: json.dumps(s, ensure_ascii=False)
    o = ["INHERIT: mkdocs.yml", "nav:", "  - Home: index.md"]
    plain = lambda p: f"  - {Y(p.title)}: book/{p.path}"
    firsts = [x for x in nav if isinstance(x, Page)]
    front = [x for x in firsts if nav.index(x) < next(i for i, x in enumerate(nav) if not isinstance(x, Page))]
    o.append('  - "About this book":')
    o += ["    " + plain(p).strip() for p in front + [x for x in firsts if x.title == "Illustration Credits"]]
    for s in nav:
        if isinstance(s, Page):
            continue
        o.append(f'  - {Y("%02d · %s" % (s["n"], s["page"].title.split(": ", 1)[1]))}:')
        o.append(f'    - book/{s["page"].path}')
        o += [f"    - {Y(esc(c.title))}: book/{c.path}" for c in s["chapters"]]
    o += [plain(p) for p in firsts if p not in front and p.title != "Illustration Credits"]
    (HERE / "mkdocs.gen.yml").write_text("\n".join(o) + "\n", encoding="utf-8")

    cards = "".join(
        f'<a href="book/{s["dir"]}/"><b>{s["n"]:02d}</b><strong>{esc(s["page"].title.split(": ", 1)[1])}</strong><span>{len(s["chapters"])} chapters</span></a>'
        for s in nav if not isinstance(s, Page))
    apx = "".join(f'<a href="book/{Path(p.path).stem}/"><b>{p.title[9]}</b><strong>{esc(p.title.split(": ", 1)[1])}</strong><span>Appendix</span></a>' for p in firsts if p.title.startswith("Appendix"))
    tpl = (HERE / "home.template.md").read_text(encoding="utf-8")
    (DOCS / "index.md").write_text(tpl.replace("{{SECTIONS}}", cards).replace("{{APPENDICES}}", apx), encoding="utf-8")
    print(f"{len(pages)} pages, {len(list(IMG.iterdir()))} images")


if __name__ == "__main__":
    main(sys.argv[1])
