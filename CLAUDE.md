# CLAUDE.md — Emergency Medicine & Resuscitation (book)

Open-source rapid-access clinical reference book by Dr. Shaheen Salih Abdalaziz Ahmed, First Edition 2026. Eleven organ-system/trauma sections: algorithms, diagnostic hallmarks, pharmacotherapy checklists, pearls, pitfalls.
Remote: `ShaheenMedTech/Emergency-Medicine-and-Resuscitation`, branch `main`.
(`../Emergency---Medicine---and---Resuscitation` is an older copy on the old account — don't edit it.)

## Layout
- `DOCX/Emergency_Medicine_and_Resuscitation.docx` — the editable master manuscript.
- `PDF/Emergency_Medicine_and_Resuscitation.pdf` — published export; regenerate from the DOCX, never edit directly.
- `Cover/front-cover.png`, `Cover/back-cover.png`. `README.md` — landing page with contents. `CHANGELOG.md` — edition history.

## Rules
- Content is clinical: never change a dose, threshold or algorithm step without the author's explicit approval and a named source. Propose edits as a list first; use `TODO(verify)` for doubts.
- Edit the DOCX with proper .docx tooling (preserve styles, tables, flowcharts); don't convert and overwrite it with a lossy format.
- When the DOCX changes: re-export the PDF, add a CHANGELOG entry, and keep README contents in sync with the section list.
- Keep cover images and the license untouched unless asked.
