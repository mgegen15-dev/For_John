# Fixes applied from audit record f2

Files edited: `reports/Ranked leads and research partners.md`, `reports/Osteosarcoma clinical trials landscape.md`. Every finding was checked against its source before it was applied: NIH RePORTER for R01 CA262802 (project end date 2026-06-30, latest fiscal year 2025, is_active false); the ClinicalTrials.gov v2 record for NCT04616248 (phase 1, adults, solid tumours with injectable disease, conditions include breast, melanoma, skin cancers and soft-tissue and bone sarcoma; active, not recruiting); the PubMed abstract for PMID 42933637 (PFS HR 0.33, 0.20–0.55; OS immature, HR 0.51, 0.21–1.23; follow-up 7.1 months; 2 or more prior lines; the abstract does not say "measurable disease"); the trials report's own "ended, or were due to end" wording and its 21 trials / about 810 patients; the pooled control dataset's basket-trial extension; the literature map's opening line ("Step 2 of the For John dot-connecting plan"); and lead 7's line 183, which holds the stopped-trial figure.

## Applied

- 1 → Lead 4 partner: "(its NIH grant, R01 CA262802, ended in June 2026; registry)".
- 2 → Lead 1: NCT04616248 now "an adult phase 1 immunotherapy combination trial in several solid tumours, bone sarcoma among them".
- 3 → Lead 1: "Both drugs are approved for other diseases, not for osteosarcoma: … the latter also sold as biosimilars" ("inexpensive" removed).
- 4 → Lead 2: "lengthened progression-free survival against chemotherapy". Lead 7: "shown longer progression-free survival", OS immature (HR 0.51, 0.21–1.23) added, "in measurable disease" replaced with "in patients with two or more prior lines of treatment".
- 5 → Lead 11: "about 21 trials that ended, or were due to end, with about 810 patients".
- 6 → Suggested order: basket-trial line deleted.
- 7 → Trials landscape Next steps 3: "Step 2 of the plan is done: `reports/Osteosarcoma literature map.md`."
- 8 → Headers: leads report adds "; updated December 2, 7 and 8, 2026 (see the change log)"; trials report adds "; updated December 2 and 8, 2026 (see the change log)". I added December 8 as well, since today's edits change claims and the same staleness would otherwise recur at once.
- 9 → Leads change log, December 2 entry: "lead 13's context" became "lead 7".
- Change-log entries dated December 8, 2026 added to both files (leads: newest-first, at the top; trials: appended after the December 2 entry, as that file's December entries run oldest-first at the end).

## Not applied

- None.

## Cross-file edits

- None needed. I searched the other Markdown files for the same wording. `SUMMARY.md` line 39 says "beat chemotherapy … (5.5 against 1.4 months without progression) … whether it helps people live longer is not yet known", and `reports/Osteosarcoma research landscape and gaps.md` says "beat chemotherapy on progression … survival data are immature". Both already name progression and say survival is unknown, so neither overstates the result. `briefs/Brief - pet dog trial of FAK or DKK1 blockade.md` already says that the Einstein grant ended in June 2026 (line 114). The change log there still mentions "funded through June 2026", but only as a historical entry.
