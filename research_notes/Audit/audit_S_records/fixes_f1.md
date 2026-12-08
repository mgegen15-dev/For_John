# Fixes applied from audit record f1 (December 8, 2026)

Files edited: docs/index.html, SUMMARY.md, briefs/Brief - trial access for teenagers with osteosarcoma.md. FAMILIES.md not touched (the audit found it clean). No change log was added to SUMMARY.md or docs/index.html, as instructed. One change-log entry (newest first, matching the file) was added to the brief.

## Applied

- **1 (docs/index.html, Research Engine, "Cycles 3, 7")**: checked against the cycle 3 report (20% × 74% gives an estimated 1 in 7 with MTAP loss; 2 of 15 measured directly) and cycle 4 (5 of 19 CDKN2A-deleted tumours kept MTAP). The text now reads: "About 1 in 5 relapsed or metastatic tumours have lost CDKN2A (part of 9p21), an estimated 1 in 7 its neighbour MTAP, and about 1 in 10 carry extra CCNE1 on tumour gene tests. MTAP loss and extra CCNE1 have targeted drugs in trials." Markup still parses.
- **2 (SUMMARY.md, item 4)**: checked against PubMed abstracts 22102563 (MK-2206: 6 of 6 osteosarcoma xenografts, no objective responses) and 20740623 (GSK690693: all 6 osteosarcoma models, no objective responses). Changed to "AKT blockers, two of which slowed all six osteosarcoma mouse models tested but shrank none". I added "osteosarcoma" to the auditor's wording, because both papers tested more models than these six and the drugs slowed only some of the others.
- **3 (brief, note under the table)**: checked against cycle 3 and cycle 7 summary.json (relapsed or metastatic group 107 + 23 = 130, plus 49 from MAPPYACTS = 179; 35 of 179 and 17 of 179). Now reads "Frequencies (our calculation) from 179 relapsed or metastatic patients: 130 in two clinical sequencing cohorts of 341 patients, plus 49 in a European relapse trial;".
- **4 (brief, NCT05238922)**: checked on the ClinicalTrials.gov API on December 8: ACTIVE_NOT_RECRUITING, last updated July 21, 2026. "Disease Group 6: Other tumor indications excluding bone cancers" appears in its eligibility text. Changed to "one CDK2-inhibitor study, now closed to new patients, has a group for ...".
- **5 (brief, Limits)**: checked against the cycle 5, 6 and 10 summaries. I did not use the auditor's wording, because cycle 10 tested lines from all cancer types, not osteosarcoma lines, and its MTAP test used an early PRMT5 drug. Now reads: "our laboratory-data checks could not confirm in osteosarcoma cell lines the weaknesses the drugs aim at: too few lines have lost MTAP (cycle 5), and the CCNE1 trend could be chance (cycle 6). A check with real drugs across many cancer types (cycle 10) was also inconclusive."
- **6 (docs/index.html, og:description and twitter:description)**: `data/osteosarcoma_trials.csv` has 758 rows (603 interventional, 148 observational, 7 expanded access). "758 trials" changed to "758 registered studies" in both meta tags. "758" appears nowhere else on the page.
- **7 (SUMMARY.md, first line)**: "*November 2026." changed to "*Updated December 7, 2026.", matching the homepage's "Updated December 7, 2026" and the cycle 22 run date. Note: both SUMMARY.md and docs/index.html were edited on December 8. The caller may want to set both dates to December 8 at publication. I changed neither to December 8, so the two stay consistent.

## Not applied

- **8 (SUMMARY.md, item 1, the "about 1 in 5 stayed free of a further relapse" figure)**: this is for the owner to decide, as instructed. The auditor found the figure correct (preprint: 99 patients, 12-month event-free survival 22%, 95% CI 15–31%) and the caveat present. The only open question is whether a family-reachable page should carry an outcome statistic at all (PROCESS.md rule 6 keeps such statistics off the For Families page and the briefs). The auditor's alternative wording, if the owner wants it: "A Children's Oncology Group preprint pooling 99 such patients concludes that single-arm trials can detect only large effects and that modest gains will need randomized trials."

## Cross-file edits

None required.

## Other follow-ups (not done here)

- **Brief PDF**: `docs/briefs/For-John-brief-trial-access-for-teenagers.pdf` needs re-exporting from the edited Markdown. Its text currently matches the old wording of findings 3, 4 and 5. I did not attempt the export.
- **Outside my files, not a finding of this audit**: the cycle 6 report's summary says "About one in five osteosarcomas has extra CCNE1", while cycle 7 and the brief give about 1 in 10 at relapse (17 of 179). The figures may refer to different groups; I did not check this. It is worth a look by whoever owns that report.
