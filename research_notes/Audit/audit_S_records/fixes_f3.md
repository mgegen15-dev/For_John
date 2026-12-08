# Fixes applied from audit record f3 (December 8, 2026)

Files edited: `reports/Why kinase-inhibitor pills work in osteosarcoma.md` (Pills), `reports/Copy-number changes and the kinase-pill biomarker.md` (CN), `reports/Osteosarcoma pooled control dataset.md` (Pooled). Each has one December 8, 2026 change-log entry citing `research_notes/Audit/audit_S_second_model_recheck_2026-12-08.md`. No git, build or stamp commands were run.

Checked by me before applying: PubMed abstracts for PMIDs 42856637, 41017203, 39030807, 32021426 and 34562750; PMC full text of PMC11581622 (OLIE subgroups, 14 crossovers) and PMC7134333 (VEGFA 23%, sorafenib in matched and non-matched PDTX, VEGFR2 as the marker); ClinicalTrials.gov API v2 for NCT04154189 (participant flow 0 / 16 "Optional Lenvatinib Treatment"), NCT07871864 (recruiting, 1 of 77 sites recruiting), NCT05691478 (201 of 205 suspended), NCT04055220, NCT04351308, NCT04803877, NCT05019703, NCT05182164, NCT06156410, NCT03900793, NCT07619950 and NCT06341712 (all statuses as the report states); the copy-number `summary.json` (KIT `wgs_only` 1); the pooled script and CSVs (8 arms, 271 patients, 14.2%; with ESMMO and Norway/Italy pembrolizumab, 14.9% across 298); `data/osteosarcoma_trials.csv` (123 basket trials with posted results) and the basket notes (114 searched on November 14). Power at 325 instead of 323 patients is unchanged (99.9%, 97%, 92%).

## Applied

- **1** → Pills: resistance-table row now says the escape followed an MCL1 inhibitor, was blocked by an FGFR inhibitor or by pazopanib, and is "escape from a different drug, not from a VEGFR2-blocking pill". Section 4 FGFR combination now reads "The only support is indirect: FGFR1 amplification in 18.5% of poor chemotherapy responders." The section 6 runner-up "Pill plus an FGFR blocker" was deleted.
- **2** → Pills, "Earlier use" row: OLIE subgroups now given as 8.2 vs 6.0 and 6.9 vs 5.5 months. The authors call these similar to the overall result, suggest earlier use may help, and call the subgroups exploratory and limited by small numbers. (I kept the authors' own "may benefit from earlier" sentence, which the auditor's wording left out.)
- **3** → Pills, same row: the French data are now given as time to next treatment (7.6 / 6 / 4.8 months), set against all treatments (8.2 / 5.7 / 3.7). The row says this does not show that earlier use helps the pills in particular. Strength changed to "None shown".
- **4** → Pills, lung-only row: PMID 39030807 removed. Strength now reads "Moderate (one trial plus the same group's later comment)".
- **6** → Pills: the section 1 bullet and the leads-table row now say that, in 37 patients, poor appetite went with longer PFS and an underactive thyroid with clinical benefit, and that the high-blood-pressure and collapsed-lung links did not reach significance (P = 0.07). The bullet heading was softened to "Some side effects may go with benefit."
- **7** → Pills: the ITCC-050 row now adds "the trial did not reject its null hypothesis (paper, abstract only)". The summary now reads "…sorafenib and apatinib, and weaker evidence for lenvatinib".
- **8** → Pills: the 6p21 × 4q12 overlap is now "did not exclude each other: 4 of 81 tumours carried both, a borderline excess over chance (p = 0.0496) that is not seen at a stricter cut-off".
- **9** → Pills: header now reads "Last revised December 8, 2026 (see the change log)". Both status headings are now dated December 8, 2026. The AOST2032 site count is now dated December 8 (201 of 205, re-checked). The FOSTER-CabOS cell now reads "(1 of 77 listed sites open on December 8)". The "audit could not re-open it" caveat on the whole-genome paper was removed after I re-read PMC7134333.
- **10** → CN: KDR now reads "No clear link (correlation 0.20, p = 0.077), and amplified tumours did not make more KDR RNA (19.2 against 22.1 TPM)."
- **11** → CN: added after the SARC024 sentence: "For OLIE, the paper gives 14 crossovers at its primary cut-off; the registry's participant flow lists 16 by the end of the study." The pool and power figures were left unchanged, because they hold at the stated precision.
- **12** → CN: the cross-check now reads "…none of these 24 had a 4q12 amplification on the arrays (one was called KIT-amplified on whole-genome data only)…". The Limits bullet now says "no tumour with a 4q12 amplification on the arrays had whole-genome data".
- **13** → Pooled: "One row per trial arm, chosen by hand from the three files (the list is in `tools/pool_relapse_benchmarks.py`), weighted by patients." The 14.2% now refers to "the 8 selected arms", and a sentence was added: adding mycophenolate (40% of 15) and pembrolizumab (0% of 12) gives 14.9% across 298.
- **14** → Pooled: now reads "the 114 basket trials closed to enrolment that had posted results when the search was done (November 14, 2026; the trial file now lists 123 basket trials with posted results)". The 114 is the subset in `research_notes/Pooled controls/basket_trials_notes.md`: completed, terminated or active-not-recruiting.
- **15** → Pooled: now reads "26 trials whose results were not in our registry-results table (about 740 patients); some are registered trials that posted no usable results."
- **16** → Pooled: now reads "We found no reported single-agent ATR or PARP inhibitor cohort in osteosarcoma."
- **17** → Pooled: header now reads "Last revised December 8, 2026 (see the change log)". The FOSTER sentence now reads "…are listed as recruiting (FOSTER at 1 of its 77 listed sites on December 8, 2026) (registry)."

## Not applied

- **5** (cabozantinib "only tablets"): I could not confirm this from a fetched source. DailyMed, openFDA, EMA, accessdata.fda.gov, drugs.com and MedlinePlus are all blocked by this session's network, and the auditor wrote it from memory. The sentence is unchanged. To apply it, someone needs to fetch the Cometriq label (DailyMed or EMA) and confirm that a capsule form exists.
- **18** (researcher surnames in citations): left for the owner to decide, as instructed. "Sayles", "Kappa et al.", "Suehara", "Amary", "Lagmay", "Chou et al." and "van Ewijk et al." remain.

## Cross-file edits

None needed. I searched the reports, `SUMMARY.md`, `RESEARCH_QUEUE.md` and `PREDICTIONS.md`:
- None of them uses the FGFR–ERK preprint as pill resistance. `reports/Stopping lung metastasis in osteosarcoma.md` row 8 correctly says the escape followed MCL1 inhibition.
- None of them repeats the lenvatinib "best evidence" list, the apatinib side-effect claim or the "earlier use" claim.
- `research_notes/Kinase inhibitors/notes.md` (lines 109 and 166) still gives the preprint as the rationale for a pill + FGFR combination. That file is working notes, not public text, so I left it.
- The auditor's separate note on `SUMMARY.md` ("No study has checked…" against Pills' "no clinical study we found") is not a numbered finding. It is left for whoever next checks `SUMMARY.md`.
