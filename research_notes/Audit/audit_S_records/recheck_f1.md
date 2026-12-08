# Legacy audit: FAMILIES.md, docs/index.html, SUMMARY.md, briefs/Brief - trial access for teenagers with osteosarcoma.md

Reviewer f1, December 8, 2026. Independent second-model re-check (PROCESS.md rule 2). Nothing in the repository was edited.

## Method

**Live registry (ClinicalTrials.gov API v2, December 8, 2026).**
- All 33 trials behind the brief's and homepage's headline count (25 from `data/engine/cycle04/trials_classified.csv`, 8 from `data/engine/cycle07/trials_classified.csv`): overall status, minimum age and United States site compared with the saved records. No trial differs on any of the three.
- The seven trials the brief names (NCT04855656, NCT05732831, NCT06796699, NCT07549022, NCT06137144, NCT05238922, NCT07593573): status, sponsor, phase, ages, countries, arm names and eligibility text read in full. All statuses match `data/trial_status_snapshot.csv`.
- LRRC15 trials (search term "LRRC15"), PTK7 trials (search term "PTK7"), and a search for osteosarcoma trials of IL-1 or IL-6 blockers (anakinra, canakinumab, tocilizumab, siltuximab, sarilumab, rilonacept, satralizumab).
- Eligibility text of the 33 trials searched for a measurable or evaluable disease requirement.

**Recomputed from repository data.**
- Brief: 25 and 8 trials, 12 and 5 with a US site, 2 under 18, 31 of 33 at phase 1 or 1/2, 30 others at 18 or older with one at 19 (cycle 4 and 7 tables).
- Stopped-trial counts (99; 44 poor recruitment; 14 osteosarcoma-only with 11 and 1; 83 multi-cancer with 31 and 6) and 27 randomized of 98 osteosarcoma-only trials, from `data/osteosarcoma_trials.csv` and `data/osteosarcoma_trials_flags.csv`.
- 758 registry records and 33,242 papers (row counts of `data/osteosarcoma_trials.csv` and `data/osteosarcoma_paper_tags.csv`).
- Cycle 3, 7, 12 and 17 figures read from their `summary.json` / `results.json` (35 of 179, 17 of 179, 2 of 15, 78 of 1,434, 44 of 58, 99 of 905 against 102 of 2,028); 1,238,742 + 86,020 comparisons for cycles 8 and 9.

**Papers fetched.**
- PubMed E-utilities: PMID 42933637 (ARTEMIS-011), 37788412 (CANOPY-A), 41209004 (inhaled IL-15 in dogs), 22102563 and 20740623 (AKT inhibitors in xenografts).
- Crossref: the Children's Oncology Group preprint, doi 10.64898/2026.11.13.26368045 (abstract).

**Read for consistency.** RESEARCH_QUEUE.md (tested table), the summaries of the trials, kinase-pill, copy-number, lung-metastasis, funding, risk-flag and ranked-leads reports, engine cycles 3, 4, 6, 7, 10, 12 and 17, and the brief's PDF (text matches the Markdown).

**Not checked, and why.**
- The FDA guidance text: fda.gov is not reachable from this session. The brief's description matches my knowledge of the March 2019 guidance, but it was not re-read.
- The drug names vopimetostat (TNG462) and navlimetostat (BMS-986504): the registry records give only the code names.
- The 1,434-trial and 58-trial counts were not re-run against today's registry; they are dated November 26 in the brief and on the homepage.
- SUMMARY.md figures for the kinase pills (41–53%, 14%, 42–66%, 23.5% and 46.9%, about 320), funding and retractions were compared with the reports that own them, not recomputed from raw data. The 53% end of the range and "survival has barely changed since the 1980s" were not traced to a source.
- PREDICTIONS.md was not read line by line.

## Findings

**1. OVERSTATEMENT — docs/index.html (Research Engine, "Cycles 3, 7")**
- Quote: "About 1 in 5 relapsed or metastatic tumours have lost CDKN2A (part of 9p21) and 1 in 10 carry extra CCNE1 on tumour gene tests; both have targeted drugs in trials."
- Problem: the trials the project counted select for MTAP loss, not CDKN2A loss. A parent holding a report that shows a CDKN2A deletion could read this as "there are trials for my child's result".
- Evidence: cycle 4 report, "about a quarter of CDKN2A-deleted tumours kept MTAP (5 of 19; cycle 3), so a CDKN2A result does not settle MTAP status"; cycle 3 gives MTAP loss as an estimate of about 1 in 7 (2 of 15 measured directly). The brief words this correctly.
- Suggested: "About 1 in 5 relapsed or metastatic tumours have lost CDKN2A (part of 9p21), and an estimated 1 in 7 its neighbour MTAP; 1 in 10 carry extra CCNE1 on tumour gene tests. MTAP loss and extra CCNE1 have targeted drugs in trials."

**2. OVERSTATEMENT (low) — SUMMARY.md, item 4**
- Quote: "AKT blockers, which slowed every mouse model tested"
- Problem: true, but it leaves out that no tumour shrank and that the drugs tested were two older AKT blockers, not the one the lead proposes.
- Evidence: PMID 22102563 (MK-2206): EFS differences in 6 of 6 osteosarcoma xenografts, "Objective responses were not observed". PMID 20740623 (GSK690693): increased EFS in all 6 osteosarcoma models, "No objective responses", "only modest antitumor activity". The approved-drugs report says "but shrank none".
- Suggested: "AKT blockers, two of which slowed all six mouse models tested but shrank none"

**3. MINOR — brief, note under the table**
- Quote: "Frequencies (our calculation) from 341 patients in two clinical sequencing cohorts, plus 49 from a European relapse trial"
- Problem: the table's frequencies are for relapsed or metastatic patients, and those rest on 179 patients (130 of the 341, plus 49), not 390.
- Evidence: cycle 3 (35 of 179) and cycle 7 (17 of 179); `data/engine/cycle03/summary.json` group_R 107 + 23.
- Suggested: "Frequencies (our calculation) from 179 relapsed or metastatic patients: 130 in two clinical sequencing cohorts of 341 patients, plus 49 in a European relapse trial"

**4. MINOR — brief, "Some trials of these drugs already include adolescents"**
- Quote: "one closed CDK2-inhibitor study had a group for "Other tumor indications excluding bone cancers" (NCT05238922)"
- Problem: the study is still running; it is closed to new patients only. The quoted group name is exact.
- Evidence: registry, December 8, 2026: ACTIVE_NOT_RECRUITING, last updated July 21, 2026. Cycle 7 says "no longer enrolling".
- Suggested: "one CDK2-inhibitor study, now closed to new patients, has a group for ..."

**5. MINOR — brief, Limits**
- Quote: "our laboratory-data checks (cycles 5 and 6) could not confirm in osteosarcoma cell lines the weaknesses the drugs aim at, because too few lines carry the changes"
- Problem: the reason fits cycle 5 (3 of 27 lines without MTAP). Cycle 6 used all 17 lines and found a trend that could be chance. Cycle 10, run the next day, tested the same two links with real drugs and was also inconclusive; the brief does not mention it.
- Evidence: cycle 6 summary (slope −0.06, −0.15 to +0.03, inconclusive); cycle 10 summary (CCNE1 and adavosertib −0.21, −0.73 to +0.30; MTAP and an early PRMT5 drug −0.05, −0.29 to +0.19).
- Suggested: "our laboratory-data checks (cycles 5, 6 and 10) could not confirm the weaknesses the drugs aim at: too few osteosarcoma cell lines have lost MTAP, and the CCNE1 trends could be chance"

**6. MINOR — docs/index.html, `og:description` and `twitter:description`**
- Quote: "33,242 papers, 758 trials, 14 ranked leads"
- Problem: 758 is the number of registry records; 603 of them are interventional trials.
- Evidence: trials report, "758 studies, 603 of them interventional trials"; row count of `data/osteosarcoma_trials.csv` is 758.
- Suggested: "758 registered studies"

**7. MINOR (stale date) — SUMMARY.md, first line**
- Quote: "*November 2026. An open, independent analysis ..."
- Problem: the page reports a result dated December 7, 2026 (cycle 22) and the homepage says "Updated December 7, 2026".
- Suggested: "*Updated December 7, 2026. ..."

**8. MINOR (owner's judgement, no error) — SUMMARY.md, item 1**
- Quote: "only about 1 in 5 stayed free of a further relapse or other event a year later. This describes that trial group, not the outlook for any individual child."
- The figure is right (preprint abstract: 99 patients, 12-month event-free survival 22%, 95% CI 15–31%; conclusion: "Smaller effect sizes will require randomization"). The caveat is there. But the homepage's first button is "Read the Summary", so families will reach this outcome statistic. PROCESS.md rule 6 keeps such statistics off the For Families page and the briefs; the owner may want the same here. If so, one option: "A Children's Oncology Group preprint pooling 99 such patients concludes that single-arm trials can detect only large effects and that modest gains will need randomized trials."

## Checked and correct

**Brief**
- 33 trials (25 + 8); 12 and 5 with a US site; two accept under-18s, both from age 12; one of those in the US or Europe; 31 of 33 at phase 1 or 1/2; the other 30 start at 18 or older, one at 19. All 33 unchanged on the live registry today.
- Lunresertib (NCT04855656): recruiting, Debiopharm, from 12, under-18s at least 40 kg, five countries as listed, CCNE1 amplification or FBXW7 or PPP2R1A mutations.
- TNG462 (NCT05732831): recruiting, from 18, arm "MTAP-deleted sarcoma (soft tissue or bone)", United States, France, Spain.
- GH56 (NCT06796699): recruiting, from 12, China only.
- NCT07549022: recruiting, one US site, investigator sponsor, from 12, homozygous MTAP deletion. NCT06137144: from 12 and at least 40 kg in the Hodgkin lymphoma Part B. NCT07593573: Beijing, MTAP stain on stored samples, active.
- About 1 in 5 (35 of 179), about 1 in 7 (estimate), about 1 in 10 (17 of 179); 30 patients tested twice with 7 and 3 carrying a change; 15 measured directly, 2 lost.
- 78 of 1,434 (5%); 44 of 58; 11% against 5%.
- "Most of these trials also require disease that can be measured on scans": 26 of 33 records say so.
- PDF text matches the Markdown.

**docs/index.html**
- 33 trials, two under 18. 14 osteosarcoma-only trials, 10 or 11 and 1 or 2; 31 against 4 to 7 in the 83 multi-cancer trials.
- 41 to 53%, about 14%, no trial showing longer survival: agree with the kinase-pill report.
- No registered osteosarcoma trial of an IL-1 or IL-6 blocker (live search). CANOPY-A did not help. 186 dogs.
- B7-H3 conjugate: one open-label randomized trial in China, progression-free survival benefit, overall survival immature (PMID 42933637).
- LRRC15: three treatment trials (NCT07357519, NCT07374848, NCT07801222); NCT07357519 is for relapsed osteosarcoma only, first cohort 18 and over, later cohorts from 12; recruiting.
- 8.7% against 1.0%. 1.3 million comparisons. 78 of 1,434; 5% against 11%. Cycle 11, 15 and 22 lines agree with RESEARCH_QUEUE.md. 14 ranked leads; 22 cycles; 33,242 papers.
- Wording rules: no AI model or company named, no "not a scientist", no "died".

**SUMMARY.md**
- Item 1: 14, 10 or 11, 1 or 2; 99, 44, about 5–9; 27 randomized trials; preprint figures.
- Item 3: 1,382 patients, disease-free survival not improved (HR 0.94, 0.78–1.14); the dog trial of inhaled IL-15 did worse than historical controls; cycle 21 wording.
- Item 5: 5.5 against 1.4 months, heavier side effects (grade 3 or worse 93% against 83%), open-label, China; LRRC15 and PTK7 trial descriptions (all PTK7 drug trials found are 18 and over, none names osteosarcoma).
- Items 2, 6, 7: agree with their reports.
- Item 8: 22 cycles; three "Supported" results (cycle 15 MYC; cycle 21 macrophage and T-cell); cycle 22 inconclusive; 78 of 1,434; half as often; 89 patients. Agrees with RESEARCH_QUEUE.md.

**FAMILIES.md**
- No statistics, no advice; the questions are framed as questions for the care team.
- Trial lists dated November 24, 2026, and described as research documents, not recommendations. Every trial on both lists has the same status and minimum age on the registry today.
- Glossary definitions are accurate at the level given.

## Verdict per file

- **FAMILIES.md:** clean.
- **docs/index.html:** clean after fix 1; fix 6 is optional.
- **SUMMARY.md:** clean after fix 2; fix 7 is a date; finding 8 is the owner's call.
- **briefs/Brief - trial access for teenagers with osteosarcoma.md:** clean after fixes 3, 4 and 5 (all minor; no number in the brief is wrong). If the brief changes, the PDF needs re-exporting.
