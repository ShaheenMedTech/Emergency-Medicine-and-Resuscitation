# Changelog

## Unreleased — DOCX and PDF

### New design and illustrations

- Added a [website version of the book](https://shaheenmedtech.github.io/Emergency-Medicine-and-Resuscitation/) with search, a dark mode and a phone layout. It is built from the DOCX and republished after every change to it.
- New page design for the whole book: A4 pages, illustrated section title pages, section tabs on the page edge, color callouts for warnings, and clearer tables. The PDF is now exported from the DOCX, and both match.
- Added 38 numbered figures: ECG tracings, anatomy, ultrasound signs, and treatment diagrams. The ECG and ultrasound images are schematic drawings.
- Added an Illustration Credits page. The anatomical drawings are adapted from Servier Medical Art (CC BY 3.0) and DBCLS Togo Picture Gallery (CC BY 4.0).
- Replaced the back cover inside the DOCX with `Cover/back-cover.png`, because text overlapped in the earlier one.
- Converted the last four text-drawn flowcharts to Word tables: King's College Criteria, Adrenal Crisis, Thoracic Decompression, and Canadian C-Spine Rule.
- The pathway boxes on seven section title pages are now live text instead of pictures, with the same wording.

### Text corrections

- Meningitis drug table (Section 04): rows from the CSF table had been merged into it. Removed these and a broken duplicate table. The chemoprophylaxis row now shows the three regimens and the indication that were already in the manuscript, in separate fragments.
- DKA corrected sodium, second form: added the missing brackets, now 1.6 × ((Glucose − 100) / 100).
- Thoracic Decompression: "Rapid scalp incision" corrected to "Rapid scalpel incision".

### Earlier changes

- Replaced the typed table of contents with an automatic one that matches the chapters and shows page numbers.
- Moved the acetaminophen and salicylate chapter from Section 07 to Section 08, with its text unchanged.
- Aligned the names of Sections 01, 03, 04, 06, and 09 with the PDF and README.
- Added "About the Author" and labelled the appendices A to C in their existing order.
- Completed the Clinical Focus lists in Sections 02 and 11, and removed two stray lines in Section 02.
- Removed the contents entry for a standalone anaphylaxis chapter, which is not yet written.
- Converted raw LaTeX markers to readable symbols in 328 paragraphs, such as ≥, ≤, °, D50W, and Na⁺, including the pediatric endotracheal tube formulas.
- Corrected a missing percent sign in the IV N-acetylcysteine protocol: Bag 3 now reads "5% Dextrose", matching Bags 1 and 2.
- Replaced the unreadable Rumack-Matthew drawing with its stated treatment line (150 µg/mL at 4 hours).
- Retitled the incomplete "Septic Arthritis vs. Gout / Pseudogout" table to "Septic Arthritis", because it has no gout column.
- Converted 55 text-drawn boxes and tables to Word tables in the book's existing table style, with their wording unchanged.
- Restored a missing closing bracket in the RUSH exam table.
- Completed seven words or phrases that had been cut short to fit the text-drawn boxes, such as "reflx" to "reflex".
- Retitled the heat stroke comparison table to "Exertional vs. Classic Heat Stroke", matching its columns.
- Converted 29 of the 33 text-drawn flowcharts to Word tables.
- Clarified unclear branches in six of these flowcharts, as approved by the author:
  - AMS / Coma: the screen step no longer asks "Normal?", so "Negative" and "Positive" are unambiguous.
  - Cord Compression / CES: the MRI contraindication check now comes before imaging, with "Yes" and "No" branches.
  - Acute Cholangitis: resuscitation and biliary decompression are labelled as concurrent.
  - Scrotal Pain: absent flow (torsion) now leads to immediate surgical exploration, as stated elsewhere in the chapter.
  - Toxic Alcohol: hemodialysis now reads "if indicated" and refers to the chapter's indications.
  - Smoke Inhalation: cyanide and carbon monoxide toxicity are assessed together, with a reference to the chapter's HBO indications.
- No dose amounts or threshold values were changed in the conversions above.

### Clinical values updated (approved by the author, 2027-01-02)

**DKA / HHS** — source: Umpierrez et al., *Hyperglycemic Crises in Adults With Diabetes: A Consensus Report*, 2024 (doi:10.1007/s00125-024-06183-8).
- Insulin is withheld below K⁺ 3.5 mmol/L (was 3.3), also in Appendix A. KCl when low: 10–20 mEq/h (was 20–40). Potassium is added at 3.5–5.0 (was 3.3–5.2).
- Dextrose 5–10% is added below 250 mg/dL (was 200 in DKA, 300 in HHS). Insulin is then reduced to 0.05 units/kg/h (was 0.02–0.05). Glucose target: about 200 mg/dL in DKA (was 150–200) and 200–250 in HHS (was 250–300).
- Initial fluids: 500–1000 mL/h for 2–4 hours without cardiac or renal compromise (was 1000–1500 mL in the first hour).
- DKA glucose criterion: ≥ 200 mg/dL or known diabetes (was > 250). Euglycemic DKA: < 200 mg/dL (was < 200–250).
- Bicarbonate: consider only if pH < 7.00 (was < 6.90). Basal insulin: at least 1–2 hours before stopping the infusion (was 2–4).
- Resolution: the anion gap is no longer a criterion.
- Ward admission and ED discharge criteria, here and in Appendix B, now use β-hydroxybutyrate instead of the anion gap: falling for the ward, < 0.6 mmol/L for discharge. The anion gap stays in the severity table.

**Hemodialysis in toxic alcohol poisoning** — sources: EXTRIP, methanol (doi:10.1097/CCM.0000000000000708) and ethylene glycol (doi:10.1186/s13054-022-04227-2).
- Level and osmolar gap thresholds now depend on the antidote given. Before: ≥ 50 mg/dL for both alcohols, or osmolar gap > 10, in every case.
- Acidosis criteria are now separate for methanol and ethylene glycol (was pH < 7.25–7.30). Coma and seizures were added.

**Canadian C-Spine Rule** — source: Stiell et al., JAMA 2001;286:1841.
- Step 2: any one low-risk criterion allows neck rotation testing; imaging if none is present (was "If NO to any of these").

**Needle decompression** — to match Section 10 of this book.
- Section 03 minimum needle length: 7–8 cm (was 4.5–7 cm).

**King's College Criteria, arterial lactate** — source: Bernal et al., Lancet 2002;359:558–563.
- > 3.5 mmol/L after early resuscitation (about 4 h): strongly consider listing (was > 3.0). > 3.0 mmol/L after full fluid resuscitation (about 12 h): list (was > 2.3).

**Acetaminophen nomogram** — source: Dart et al., JAMA Netw Open 2023;6(8):e2327739.
- Treatment line confirmed. Added the high-risk line, 300 µg/mL at 4 h.

**Pediatric endotracheal tubes** — sources: Duracher et al., Paediatr Anaesth 2008;18:113–118 (cuffed); Cole 1957 (uncuffed).
- Formulas unchanged. Added "age > 1 year".

**Septic arthritis vs. gout vs. pseudogout** — sources: Becker et al., Am Fam Physician 2016;94:810–816; University of Maryland joint fluid table; AMBOSS.
- Added gout and pseudogout columns, and a caution that crystals do not exclude infection. The septic arthritis column is unchanged.

**Hyperbaric oxygen in pregnancy** — source: CDC clinical guidance for carbon monoxide poisoning; the 15% figure is from secondary references.
- Consult in all cases, especially COHb > 15%, symptoms, or fetal distress (was COHb > 15% only).

### To verify

- TODO(verify): author review of the 38 new figures and their labels.

## 2026 — First Edition

- Initial publication of *Emergency Medicine & Resuscitation*.
- Professional page layout and visual identity.
- Rapid-access clinical structure with algorithms, tables, clinical pearls, and pitfalls.
- Finalized front and back cover design.
- Corrected flowchart typography and spacing to prevent text overlap.
