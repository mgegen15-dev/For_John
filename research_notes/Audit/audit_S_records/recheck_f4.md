# Legacy audit: RESEARCH_QUEUE.md, PREDICTIONS.md, reports/Osteosarcoma research landscape and gaps.md

Auditor f4, December 8, 2026. Second-model re-check (PROCESS.md rule 2). Nothing in the repository was edited.

## Method

**Recomputed or checked against repository data**

- PREDICTIONS.md: every outcome P15–P59 was checked twice. (a) A script confirmed every number in each outcome line appears in the cycle report it cites. (b) Each estimate, interval, count and verdict was then compared by hand with the engine's own result files (`data/engine/cycle01`–`cycle22`: `results.csv`, `summary.json`, `results.json`, `controls.csv`, `hits.csv`, `trials_classified.csv`, `states.csv`). Each verdict was re-derived from the prediction's own "would be proved wrong if" rule. The scorecard was recounted from the Status column (21 right, 13 wrong, 34 resolved, 25 open/unresolved/ambiguous of 59).
- RESEARCH_QUEUE.md: every number in the "Tested" and "Next" tables was compared with the same result files and with the cycle reports (cycles 1–22).
- Cycle 19 site data (`data/engine/cycle19/trials.csv`) were re-tallied with and without NCT04616560 (finding 1).
- I did not re-run the engine scripts from raw data; the comparison is file-against-file, not a fresh computation.

**Fetched from sources**

- ClinicalTrials.gov API v2, live on December 8, 2026: all 23 NCT numbers named in the three files (status, enrolment, dates, minimum age, sites, posted results), plus the 34 trials behind P19 and P23 (status and minimum age).
- PubMed E-utilities: abstracts of all 37 PMIDs cited in the landscape report, each compared with the sentence citing it.
- PMC full text (E-utilities): PMC11581622 (OLIE), PMC11588040 (HER2 CAR-T), PMC7223462 (camrelizumab plus apatinib), PMC8642453 (RB1 and PARP inhibitors).
- Europe PMC: the COG preprint, doi 10.64898/2026.11.13.26368045.
- Cross-read: SUMMARY.md, docs/index.html (text), and the trials-landscape, pooled-control, cycle 2, 3, 5, 7, 8, 9, 11, 12, 15, 19, 20, 21 reports.

**Could not check, and why**

- Sources marked (press release only) and other web pages (OncLive, Targeted Oncology, ASCO Post, NICE, BioSpace, FDA, CRS, HHS, AACR, Friends of Cancer Research, Wilson Sonsini, Clinical Research News, Band of Parents, Dana-Farber, UCL, medRxiv): the session's network does not reach them. Unverified here: OST-HER2 72.7% against 45.8%; HS-20093 20.0% of 30 and 17.4%; the "about 7%" ASCO abstract; NICE's 0.72 (0.53–0.97); MIB Agents totals; NIH $47.493B; RACE Act figures; Pediatric MATCH 13%; the voucher sale; IGF1R 14% of 87; the Osteosarcoma Project target; the February 2026 retraction; the Jacks-lab preprint.
- From general knowledge only, and consistent with the text: eflornithine approval (December 2023, 14–6 vote, 84% against 73%, HR 0.48; 92 and 852), sodium thiosulfate (September 2022; 44% against 58% in 77 children), the 12–2 FDA panel vote on mifamurtide, Matthay 1999, Yu 2010, INRG 8,800, GD2-CART01, SEER 76% and 24%.
- Open predictions P1–P14 make no checkable claims yet; only the trial numbers in P12 were checked (all four still "unknown", no results).

## Findings

### 1. INCONSISTENCY — PREDICTIONS.md (P53 outcome) and RESEARCH_QUEUE.md (row 32), against the landscape report

Quote (PREDICTIONS.md): "**P53, 2026-11-27: right by its rule.** One trial (NCT04616560) lists sites in 21 states and DC (22 of 51); counting only sites marked recruiting or not yet recruiting, no trial reaches 20 states."

Quote (RESEARCH_QUEUE.md): "The 32 relapse trials that list osteosarcoma, accept 12- to 17-year-olds and have a US site reach 33 states and DC (34 of 51) (66 cities)…"

Problem: NCT04616560 is PEPN1924, the trastuzumab deruxtecan trial. The landscape report, in this same audit set, says of it: "did not go beyond its first stage … only 1 of 9 treated patients had stable disease past 24 weeks". So the one trial that makes P53 "right", and the widest-reaching of the 32 trials families are told about, is a trial whose osteosarcoma group was reported as not expanding. Nothing in PREDICTIONS.md, the queue or the cycle 19 report says so.

Evidence:
- PMID 42131734 (abstract): "(ClinicalTrials.gov identifier: NCT04616560) … this study did not meet criteria to progress to stage II … T-DXd did not demonstrate sufficient activity to expand enrollment to the planned second stage in patients with OST."
- Registry, December 8, 2026: NCT04616560 is still RECRUITING (updated 2026-11-17), now titled for "Recurrent or Refractory Osteosarcoma, Wilms Tumor, and Desmoplastic Small Round Cell Tumor", and still lists osteosarcoma as a condition. The record does not say whether the osteosarcoma group is open, so I cannot confirm it is closed.
- `data/engine/cycle19/trials.csv`: without this trial the state count is unchanged (34 of 51), but the widest trial has sites in 18 states and DC, so P53 would be wrong.

Suggested dated note under P53 (the entry itself stays): "2026-12-08: the one trial is PEPN1924 (trastuzumab deruxtecan). Its published osteosarcoma result did not meet the rule to expand (1 of 9 patients; PMID 42131734), and the registry record, still recruiting for other tumours, does not say whether osteosarcoma patients can still join. Without it, no trial reaches 20 states (the next has 18 and DC). The verdict stands by the registry rule set in advance."

Suggested addition to queue row 32: "The widest trial (NCT04616560, 21 states and DC) has reported that its osteosarcoma group did not expand; the state count is the same without it."

The cycle 19 report (summary, "For advocates: the trial with the widest reach…") needs the same caveat; it is outside my assignment.

### 2. OVERSTATEMENT — landscape report

Quote: "In the randomized OLIE trial, adding lenvatinib to ifosfamide and etoposide delayed progression but missed its primary endpoint"

Problem: progression-free survival was the primary endpoint, and it was not significant. "Delayed progression" states as fact the result the trial failed to show.

Evidence: PMC11581622: "The primary end point was progression-free survival (PFS) … prespecified 1-sided significance threshold of .025"; "Median PFS was 6.5 months … and 5.5 months … (HR, 0.54; 95% CI, 0.27-1.08; 1-sided P = .04). This difference did not reach the prespecified statistical significance threshold". The survival figures that follow in the sentence (11.9 against 17.4 months, HR 1.28; final HR 0.93, 0.53–1.62) are correct.

Suggested replacement: "In the randomized OLIE trial, adding lenvatinib to ifosfamide and etoposide did not significantly lengthen progression-free survival, its primary endpoint (median 6.5 against 5.5 months; HR 0.54, 95% CI 0.27–1.08);"

### 3. STALE, with an overstatement — landscape report (mifamurtide paragraph and gap 5)

Quote: "A randomized confirmatory phase 2, Sarcome-13/OS2016 (NCT03643133, 60 patients), is active but no longer recruiting, with primary completion due in September 2026 and no results yet (registry)."

Quote (gap 5): "Front-line immune stimulation never got a clean confirmatory trial | **Under way**"

Problem: September 2026 has passed. "Due" now reads as a date still ahead. Separately, a 60-patient open-label phase 2 with event-free survival as its endpoint cannot confirm an overall-survival hazard ratio of 0.71; calling it "confirmatory", and marking the gap "Under way", promises more than the trial can deliver.

Evidence: registry, December 8, 2026: ACTIVE_NOT_RECRUITING; enrolment 60 (actual); phase 2, randomized, no masking; primary outcome "Compare event-free survival in the treatment arms"; primary completion 2026-09; last update 2026-05-18; no results posted.

Suggested replacement: "A small randomized phase 2, Sarcome-13/OS2016 (NCT03643133, 60 patients), is closed to recruitment; its listed primary completion date was September 2026 and no results were posted by December 8, 2026 (registry). It is too small to settle the question." Gap 5 status: "**Small trial awaiting results**".

### 4. STALE — landscape report (dates)

Quote: "*Last revised November 19, 2026 (new-evidence update; see the change log)."* and "'Status' is as of November 14, 2026."

Problem: the change log records later revisions (November 20; December 2, twice), and the text carries a December 2 registry reading for AOST2032. The gap table also holds items newer than November 14 (the November 2026 preprint, the October 2026 paper).

Suggested replacement: "*Last revised December 2, 2026 (see the change log)."* and "'Status' is as of November 14, 2026, with later updates noted in the change log."

### 5. INCONSISTENCY — landscape report (transfer table), against SUMMARY.md and cycles 13 and 21

Quote: "Existing IL-1 and IL-6 blockers to prevent lung spread | Rheumatology | Mouse data only; endpoint would be metastasis-free survival"

Problem: newer project results bear on this row and it does not mention them. SUMMARY.md item 3 now lists evidence against (a 1,382-patient lung-cancer trial of IL-1 beta blockade after surgery that did not help; tumour inflammation RNA not going with faster relapse in 186 dogs). The queue says lead 1 "loses its support from dog tumour data".

Evidence: `data/engine/cycle21/results.csv`, H1 1.025 (0.888–1.184), "Refuted"; SUMMARY.md item 3; RESEARCH_QUEUE.md row 34.

Suggested replacement for the "Basis" cell: "Efficacy data in mice only. Since then: tumour inflammation RNA did not go with faster relapse in 186 pet dogs (engine cycle 21; an indirect test), and IL-1 beta blockade after lung-cancer surgery did not help in a large trial (see SUMMARY.md). Endpoint would be metastasis-free survival".

### 6. MINOR — PREDICTIONS.md (P16 outcome) and RESEARCH_QUEUE.md (row 2)

Quote (PREDICTIONS.md): "The lean disappeared after adjusting for immune cells (+0.06)."

Quote (RESEARCH_QUEUE.md): "but the lean disappeared once immune cells were accounted for (+0.06). CXCL12 was not lower (−0.08, −0.55 to +0.39)."

Problem: P16's own wording names the adjustment "for lung and immune tissue". That pre-registered adjustment gave +0.60 (−0.20 to +1.40), not +0.06; +0.06 is the immune-only adjustment. Only the figure that removes the lean is quoted. The verdict (inconclusive) is unaffected.

Evidence: `data/engine/cycle02/results.csv`: "adjusted for immune, pooled" CXCR4 0.058 (−0.356 to 0.473); "adjusted for lung+immune, pooled" CXCR4 0.599 (−0.200 to 1.399). The cycle 2 report's table shows both.

Suggested replacement: "Adjusted for immune cells alone the lean fell to +0.06 (−0.36 to +0.47); adjusted for lung and immune tissue together it was +0.60 (−0.20 to +1.40). Neither is firm." (As a dated note under P16; in place in the queue.)

### 7. OVERSTATEMENT (small) — RESEARCH_QUEUE.md (row 34)

Quote: "**…macrophage and T-cell supported.**" and "as did more T-cell signal (0.83, 0.69–0.98)"

Problem: the cycle 21 report calls the T-cell result "supported, … but fragile: 0.88 (0.74–1.04) in the planned adjusted model, and it would not pass a correction for five tests". The queue drops the caveat.

Evidence: `data/engine/cycle21/results.csv`: H5 0.825 (0.695–0.980), p = 0.029; adjusted (secondary) 0.878 (0.739–1.043), "Inconclusive".

Suggested replacement: "as did more T-cell signal (0.83, 0.69–0.98), though that one is fragile (0.88, 0.74–1.04 in the planned adjusted model)".

### 8. MINOR — landscape report (MAPAC)

Quote: "The pill class has also been tested at diagnosis. MAPAC (NCT04351308, …) added apatinib or camrelizumab to chemotherapy … though its registry status has been unknown since 2020 and no results are posted"

Problem: nothing shows the trial ran to completion, so "has also been tested" and "added" say more than is known. "Unknown since 2020" is also not what the registry shows: the record was last updated in May 2020 and was then "recruiting"; "unknown" is the label the registry applies later to records not updated.

Evidence: registry: overallStatus UNKNOWN, lastKnownStatus RECRUITING, statusVerifiedDate 2020-05, lastUpdateSubmitDate 2020-05-15, enrolment 60 (estimated).

Suggested replacement: "Trials of the pill class at diagnosis have been registered. MAPAC (NCT04351308, Peking University People's Hospital, started May 2020) was designed to add apatinib or camrelizumab to chemotherapy in newly diagnosed patients with a poor response; its record has not been updated since May 2020 (status now "unknown") and no results are posted (registry)."

### 9. MINOR — landscape report (named laboratory, no identifier)

Quote: "A 2026 preprint from the Jacks lab sequences engineered-mouse tumours"

Problem: this names a researcher (the owner's rule keeps researcher names out of public reports), gives no identifier a reader could check, and carries no evidence label. I could not verify it.

Suggested replacement: "A 2026 preprint sequences engineered-mouse tumours (preprint, abstract only; add the DOI)". If the DOI cannot be found, remove the clause.

### 10. STALE (small) — landscape report ("Analyse data that is already open")

Quote: "4. Run a low-power drug-repurposing screen across DepMap, PRISM and LINCS."

Problem: listed as work to be done, but the project has since done most of it (`reports/Approved drugs worth testing in osteosarcoma.md`; engine cycles 8–10 on DepMap and PRISM).

Suggested replacement: "4. A drug-repurposing screen; a first version is done (`reports/Approved drugs worth testing in osteosarcoma.md`, and engine cycles 8 to 10 on DepMap and PRISM). LINCS is untouched."

### 11. MINOR — landscape report (two citations slightly wider than their sources)

Quote: "most die of lung metastases within a year or two even with chemotherapy (review; PMID 32165755)" (and "within a year or two" again in the transfer table)

Evidence: abstract: "Despite the use of adjuvant chemotherapy, most dogs succumb to metastatic disease within 1 year of diagnosis."

Suggested replacement: "most die of metastatic disease within about a year even with chemotherapy".

Quote: "Repurposed drugs such as disulfiram and ivermectin have only cell-line or mouse data ([PubMed 36503300]…)"

Evidence: PMID 36503300 is an ivermectin paper only (cell lines and a mouse xenograft); it does not cover disulfiram.

Suggested replacement: "Repurposed drugs such as ivermectin have only cell-line or mouse data ([PubMed 36503300]…)", or add a disulfiram source.

### 12. MINOR — landscape report (causal wording for associations)

Quote: "Risk tracks growth. A height genetic score raised risk by about 10% per standard deviation … and birth weight of 4,046 g or more raised it by about 35%"

Problem: both sources report associations (PMID 30311632: "associated with a 1.10-fold increase in the risk"; PMID 21465145: "had an increased osteosarcoma risk (OR 1.35, 95% CI 1.01-1.79)"). The numbers are right; "raised" claims cause.

Suggested replacement: "A genetic score for height went with about 10% higher risk per standard deviation … and birth weight of 4,046 g or more with about 35% higher risk".

## Checked and correct

**PREDICTIONS.md**
- All 45 recorded outcomes (P15–P59): every estimate, interval, count and patient or trial number matches the result files, and every verdict follows from the prediction's own rule. Spot values: P15 0.987 (0.737–1.321), 110 patients, 53 events; P18 1.101 (0.589–2.058); P22 1.137 (0.521–2.483); P33 +1.445 (0.763–2.127); P35 78 of 1,434; P43 1.584 (1.046–2.398); P47 0.431 (0.323–0.575); P51 0.297 (0.143–0.616); P56 1.025 (0.888–1.184); P57 0.807 (0.694–0.938); P58 1.186 (98.33% 0.593–2.372; 95% 0.673–2.092).
- P39's corrected upper limit (1.65; 1.655 in the file) is right. P54 and P55 per-SD figures match the cycle 20 report.
- P25 and P28 "ambiguous, not scored" match the hit tables (MCL1 self-dependence; RB1 with TP53).
- Scorecard: 34 resolved, 21 right, 13 wrong, 25 not resolved; total 59.
- P19 and P23 against the live registry: NCT06796699 still recruiting, age 12, China only; the other 24 MTAP trials still 18 or over; NCT04855656 still recruiting, age 12, five countries including the United States.
- P12: all four trials still "unknown" with no results.
- Wording rules: clean.

**RESEARCH_QUEUE.md**
- Every figure in the "Tested" table matches the result files and cycle reports (rows 1–4, 9, 10, 12, 13, 16, 21–24, 26–34), including 35 of 179, 17 of 179, 28 of 30, 3 of 27 lines, 14 replicated hits of 1.2 million comparisons, 58/44/32 trials, 34 of 51 states, 66 cities, 20 of 32 trials, 88%/88%/21%, 22% against 48%.
- "Next" rows 35 and 17 match (2.56, 0.98–6.71; 15 of 130 against 6 of 211).
- NCT07593573: registered by Peking University People's Hospital, active, no results; "its result is awaited" holds.
- Consistent with SUMMARY.md item 8 and docs/index.html (22 cycles; 78 of 1,434; MYC unreplicated; 33 trials, two from age 12).
- Wording rules: clean.

**Landscape report**
- All 23 trial statuses and counts match the live registry, including AOST2032 (recruiting, update submitted 2026-11-23, 1,122 planned, 201 of 205 sites suspended), ARTEMIS-011 (completed, 122), 3CAR4OS, the DFMO trial, FOSTER, CabOSTar (terminated, 10), saracatinib, ZKAB001, LEOPARD, AOST2031, NCT01650090, and NCT04417062 posted results (5 of 34; 4 of 10).
- All 37 PMIDs support the numbers cited to them, apart from findings 11 and 12. This includes ARTEMIS-011 (every figure in the paragraph), PEPN1924, AOST1321, AOST1421, AOST1521, MIOS, EURAMOS-1 (both questions), INT-0133, SARC024, Lagmay 2016 (12% of 96; 20%, 10–34%), the FOSTER reviews, Kempf-Bielack, Mettmann, saracatinib, Shulman 2018, the LEOPARD paper (Ewing sarcoma only), Mirabello, Chen, Ribi, Zhou, the 2025 Cell paper, the samotolisib arm, the sirolimus and Listeria dog trials, the inhaled IL-15 dog trial, and Gillani.
- Full-text checks: OLIE survival figures; HER2 CAR-T (50% clinical benefit; 42-month remission); camrelizumab plus apatinib (9 of 43; 50.9% against a 60% target; PD-L1 and lung-only trends); RB1 and PARP inhibitors.
- The COG preprint: 99 patients, 22% (15–31%), 14% to 29% across three trials (Europe PMC).
- Consistent with the pooled-control report (52.5%, 41.4%, 42–66%), the trials report (five to nine times; 10 or 11 against 1 or 2; 65 trials, about 1,970 patients), SUMMARY.md and docs/index.html.
- Evidence labels are right wherever I could test them.
- Wording rules: no AI model or company named; no "not a scientist"; no "died" about John.

## Verdict per file

- **RESEARCH_QUEUE.md**: clean after fixes 1, 6 and 7.
- **PREDICTIONS.md**: clean after fix 1 (a dated note under P53); 6 is optional (a dated note under P16). No outcome or status is wrong.
- **reports/Osteosarcoma research landscape and gaps.md**: clean after fixes 2, 3, 4 and 5; 8 to 12 are small. The press-release items listed under Method remain unverified by this audit.

Counts: ERROR 0 · OVERSTATEMENT 2 · STALE 3 · INCONSISTENCY 2 · MINOR 5.
