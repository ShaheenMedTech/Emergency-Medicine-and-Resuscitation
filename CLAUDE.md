# CLAUDE.md — Emergency Medicine & Resuscitation (book)

Rapid-access clinical reference book (public repo, all rights reserved; see `LICENSE`) by Dr. Shaheen Salih Abdalaziz Ahmed, First Edition 2026. Eleven organ-system/trauma sections: algorithms, diagnostic hallmarks, pharmacotherapy checklists, pearls, pitfalls.
Remote: `ShaheenMedTech/Emergency-Medicine-and-Resuscitation`, branch `main`.
(An older copy is archived in `../_archive-old-account/` — don't edit it.)

## Layout
- `DOCX/Emergency_Medicine_and_Resuscitation.docx` — the editable master manuscript.
- `PDF/Emergency_Medicine_and_Resuscitation.pdf` — published export; regenerate from the DOCX, never edit directly.
- `Cover/front-cover.png`, `Cover/back-cover.png`. `README.md` — landing page with contents. `CHANGELOG.md` — edition history.
- `website/` — book website (MkDocs Material). `website/build.sh` generates every page from the DOCX; never edit generated pages. It publishes to GitHub Pages when `main` changes. Keep the DOCX paragraph styles (Heading 1–3, Sub Label, Clinical Bullet, Callout, Pearl, Figure, Figure Caption), because the converter reads them and stops on an unknown style.

## Rules
- Content is clinical: never change a dose, threshold or algorithm step without the author's explicit approval and a named source. Propose edits as a list first; use `TODO(verify)` for doubts.
- Edit the DOCX with proper .docx tooling (preserve styles, tables, flowcharts); don't convert and overwrite it with a lossy format.
- When the DOCX changes: re-export the PDF, add a CHANGELOG entry, and keep README contents in sync with the section list.
- Keep cover images and the license untouched unless asked.
