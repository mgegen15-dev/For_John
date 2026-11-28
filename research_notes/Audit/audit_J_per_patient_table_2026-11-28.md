# Audit J: removing the per-patient survival table

*November 28, 2026, branch `remove-patient-table`. Two independent frontier-AI review passes, both read-only.*

## The change

At the owner's decision, `data/survival_raw/` is no longer in the live files: the open NCI TARGET-OS clinical downloads and the 89-row per-patient table built from them. Patient IDs were removed from `research_notes/Survival/notes.md`. The data are open NCI data; the change is about not republishing one row per patient, not about a leak. Before the change, `python3 tools/survival_analysis.py fetch` then `build` re-downloaded the files and rebuilt the table: `patients.csv` and both spreadsheets were byte-identical to the analysed versions. Their checksums are in `data/raw_checksums.txt`. No result changed. The files remain in the git history, including the `v1.0` and `v1.1` tags.

## Pass J1

**Confirmed:**
- no tracked file holds a TARGET-OS patient ID or case ID;
- the redacted counts in the notes match the table;
- the checksums match the local files;
- no links point at the removed files.

**5 findings, fixed in `b7660c7`:**
1. AUDIT_GUIDE: the new bullet had split the November 27 bullet. Restored, and "one of them" made explicit.
2. AUDIT_GUIDE: "remains in version 1.0 and earlier history" understated it. Now names `v1.0` and `v1.1`.
3. Notes: one patient's supplement value said "None"; it is blank.
4. Engine cycles 1, 14, 15 and 20 and their HOW_THIS_WAS_MADE rows: these now say to run `survival_analysis.py fetch` and `build` first.
5. For the owner: two files from public GEO have one row per tumour sample, some with sex, age, site and grade, but no outcomes (`data/engine/cycle02/sample_values.csv`, `data/engine/cycle11/tumour_cells.csv`). Left as they are.

## Pass J2

The J1 fixes were confirmed. One finding: cycle 1's docstring now names all three setup scripts. No public page was affected.

**Files found clean and stamped:** "Do the leads predict survival", HOW_THIS_WAS_MADE.md, AUDIT_GUIDE.md.
