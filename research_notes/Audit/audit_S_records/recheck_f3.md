# Legacy audit: Why kinase-inhibitor pills work in osteosarcoma; Copy-number changes and the kinase-pill biomarker; Osteosarcoma pooled control dataset

*Auditor f3, second-model re-check (PROCESS.md rule 2), December 8, 2026. Nothing in the repository was edited. Short names below: **Pills** = `reports/Why kinase-inhibitor pills work in osteosarcoma.md`; **CN** = `reports/Copy-number changes and the kinase-pill biomarker.md`; **Pooled** = `reports/Osteosarcoma pooled control dataset.md`.*

## Method

**Recomputed from the repository's data (my own scripts, not the project's):**

- **Copy number (CN, and every CN figure quoted in Pills).** Re-derived from the raw files in `data/copy_number_raw/` (81 gene-level files, 81 ASCAT segment files): ploidy, every amplified / lenient / strict / ">4 copies" count, every deep-deletion and relative-loss count, all Wilson intervals, the group rows (4q12, VEGFA-or-4q12, plus FGFR1/MET), the 2×2 table, cross-product and conditional odds ratios, Fisher p, the 3× check, the 4q12 pattern (7 of 10 all three genes; KDR never without PDGFRA), the "8 of 10 between 2 and 3 times" and "three of four overlapping tumours" statements, PTK2 × MYC, ERBB2 at >4 copies, ages. **All match the report.**
- **RNA (CN section 3).** Re-derived Spearman correlations and amplified-vs-not medians for VEGFA, KDR, PDGFRA, KIT, FGFR1, CCNE1, MYC, CD276 from `data/surface_targets_raw/gdc_tsv/` (80 patients with both). All match.
- **Power (CN section 4).** Re-derived by hand from Schoenfeld's formula: 69 / 91 / 103 / 122 events, 101 / 169 patients, 122 events and 136 patients at 90% power, 364 / 409 events and 404–455 patients for Question B, and every cell of the "what the existing trials can do" table. All match. Pool arithmetic (323 = 174 + 149; 242; 247) matches.
- **Pooled class table (Pooled, and the 52.5% / 41.4% / 14.2% / 42–66% figures in Pills).** Ran `tools/pool_relapse_benchmarks.py` in a scratch copy and re-added the rows by hand: every row, the 49.6% and 41.4% sensitivity figures, 14.2% across 271 and 15.4% across 175 all match.
- **Dataset counts (Pooled).** 2,783 rows, 117 trials, 147 with results, 34 osteosarcoma-specific, 60 and 33 curated rows, 27 abstract-only rows, 96 = sum of the seven COG trials, 68 resected basket patients: all reproduce.

**Sources fetched:**

- **PubMed (E-utilities), 45 abstracts:** PMIDs 31013172, 30477937, 32078813, 30559126, 21527590, 34562750, 35692789, 35075361, 34050255, 39540661, 27400942, 19451433, 31175097, 24861215, 37812025, 32021426, 32215805, 41017203, 37724607, 37073613, 23434734, 25498219, 37715723, 34580111, 25257751, 27162053, 29693796, 41199591, 41290609, 42424099, 42856637, 43020951, 39030807, 38423639, 24687604, 29520051, 20003259, 29225166, 35318116, 37404767, 38532893, 34500044, 37738712, 42933637 (ARTEMIS-011), 32398945 (saracatinib).
- **PMC full text:** PMC8763616 (CABONE), PMC11581622 (OLIE), PMC12647724 (OAIE), PMC7223462 (APFAO), PMC6825534 (MSK), PMC4303166 (FGFR1 FISH), PMC11334773 (FOSTER sampling paper), PMC7134333 (whole-genome / patient-derived model paper), PMC11785636 (Japan C-CAT).
- **Preprints (bioRxiv / medRxiv API):** doi 10.64898/2026.09.21.753033 and doi 10.64898/2026.11.13.26368045.
- **ClinicalTrials.gov API v2, live on December 8, 2026, 29 records:** NCT05691478, NCT06341712, NCT07871864, NCT04055220, NCT04351308, NCT04803877, NCT05019703, NCT05182164, NCT06156410, NCT03900793, NCT07619950, NCT02867592, NCT02432274, NCT04154189, NCT02048371, NCT02243605, NCT02097238, NCT02470091, NCT02487979, NCT04417062, NCT03006848, NCT02484443, NCT00134030, NCT00667342, NCT00464620, NCT01154816, NCT02357810, NCT05277480, NCT02389244. Statuses, site counts and posted results were read from the records.

**Could not check, and why:**

- Lagmay 2016 Table 2 (per-trial 4-month rates): PMC5012712 returns no body through the API. Only the abstract (96 patients, 12%; AOST0221 20%, 10–34%) was confirmed.
- SARC024 full text (PMC7799443): no body through the API.
- NCCN and ESMO guideline wording; drug prices (drugs.com, WebMDRx, NHSBSA); the FDA and lenvatinib label pages; Chinese registries. The reports already label these unverified.
- Full-text-only figures in papers not open through PMC: anlotinib 3-month PFS 76% in 29 patients, IMMUNOSARC osteosarcoma median PFS 3.5 months, apatinib "includes unconfirmed responses", imatinib 0% in the COG pool, cixutumumab + temsirolimus 3 of 24.
- "We found no…" search claims (no licence application, no biopsy-at-progression study, no trial of a given combination). A registry search for recruiting randomized osteosarcoma trials with a US site returned only AOST2032 with a kinase inhibitor, which agrees with Pooled.

## Findings

### 1. ERROR — Pills — a preprint about resistance to a different drug is cited as resistance to the pills

**Quotes.**
- Resistance table: "FGFR–ERK signalling switched on at the tumour–lung border when nearby tumour cells die | Live lung-metastasis models; blocked by an FGFR inhibitor or pazopanib | Lab, preprint (… PMID 42856637; abstract only)"
- Section 4: "**Pill + selective FGFR blocker.** No trial found. Supported by the FGFR–ERK escape preprint and by FGFR1 amplification in 18.5% of poor chemotherapy responders."
- Section 6: "**Pill plus an FGFR blocker**, to stop the FGFR–ERK escape seen at the tumour–lung border."

**Problem.** The preprint studied escape from an **MCL1 inhibitor**, not from a VEGFR2-blocking pill. It sits in a table headed "What is known about resistance" to the pills, and is then used as the rationale for adding an FGFR blocker to a pill. The same abstract reports that pazopanib, itself a VEGFR2-blocking pill, *suppressed* the escape. So the source does not show that tumours escape the pills through FGFR–ERK, and if anything it argues that a broad pill already covers that route.

**Evidence.** PMID 42856637 abstract: "…in living, biosensor-expressing osteosarcoma lung metastases ex vivo following MCL1 inhibitor exposure… MCL1 inhibition induced extensive tumor-cell death; however, persistent ERKhigh/Fra-1high reporter cells emerged and were enriched at the tumor-lung interface… Combinatorial inhibition of FGFR with fexagratinib, or broad-spectrum RTK inhibitor, pazopanib, suppressed adaptive ERK activation and enhanced MCL1 inhibitor response".

**Suggested replacements.**
- Table row: move it out of the pill-resistance table, or reword: "FGFR–ERK signalling switched on at the tumour–lung border after an MCL1 inhibitor killed nearby tumour cells | Live lung-metastasis models; blocked by an FGFR inhibitor or by pazopanib. This is escape from a different drug, not from a VEGFR2-blocking pill | Lab, preprint (…)".
- Section 4: "**Pill + selective FGFR blocker.** No trial found. The only support is indirect: FGFR1 amplification in 18.5% of poor chemotherapy responders."
- Section 6 runner-up: delete the bullet, or replace with "**Pill plus an FGFR blocker.** Untested; no study we found shows FGFR-driven escape from a pill."

### 2. OVERSTATEMENT — Pills — OLIE is cited as showing a larger benefit with earlier use; the paper calls the results similar

**Quote.** "Earlier use | OLIE: larger gap in patients with no prior ifosfamide or one prior line (paper, full text)."

**Problem.** The paper presents these subgroups as consistent with the main result, not as a larger effect, and the intervals are wide and open-ended.

**Evidence.** PMC11581622: "Similar outcomes were observed in patients without prior ifosfamide treatment (median, 8.2 [95% CI, 4.4 to NE] vs 6.0 [95% CI, 2.8 to NE] months in the LEN-IE and IE arms, respectively) … or in those with 1 prior line of treatment (median, 6.9 [95% CI, 5.7-10.4] vs 5.5 [95% CI, 2.8 to NE] months".

**Suggested replacement.** "OLIE: results were similar in patients with no prior ifosfamide (8.2 against 6.0 months) and with one prior line (6.9 against 5.5), so it does not show a larger benefit with earlier use (paper, full text)."

### 3. OVERSTATEMENT — Pills — the French real-world figures do not single out the pills

**Quote.** "French real-world data: disease stays controlled longer when pills are used earlier, 7.6 months as first treatment for metastatic disease vs 4.8 as third (paper, abstract only)"

**Problem.** The measure is time to next treatment, not disease control, and the same fall with each later line is reported for all systemic treatment. The abstract gives no evidence that earlier use helps the pills in particular.

**Evidence.** PMID 41017203: "Median TTNT was 8.2 months…, 5.7 months…, 3.7 months…, and 2.9 months… in first, second, third, and fourth line. It was 7.6 months…, 6 months…, and 4.8 months… for tyrosine kinase inhibitors such as regorafenib or cabozantinib in first, second, and third line."

**Suggested replacement.** "French real-world data: time to next treatment on a pill was 7.6 months as first treatment for metastatic disease, 6 as second and 4.8 as third; all treatments in the same series showed a similar fall with each line (8.2, 5.7, 3.7 months), so this does not show that earlier use helps the pills in particular (paper, abstract only)."

With findings 2 and 3 together, the "Earlier use" row has no positive support left; its strength should read "None shown", or the row should be removed.

### 4. ERROR — Pills — one of three sources for the "lung-only disease" lead does not support it

**Quote.** "**Lung-only disease** | … | Moderate, consistent across reports | PMC7223462; OAIE authors' comment, PMC12647724; PMID 39030807"

**Problem.** PMID 39030807 is a retrospective study of fruquintinib, mostly in combination, across bone and soft-tissue sarcomas (56 of 124 osteosarcoma). Its finding groups lung and bone together against everything else, which is not "lung responds, bone resists". The other two sources do support the row.

**Evidence.** PMID 39030807: "a high hazard ratio for progression was associated with target lesions located outside the lung and bone with 1.79 (95% CI, 1.10-2.93; p = 0.020)". Supporting: PMC7223462 (musculoskeletal lesions only 2.1 months, pulmonary only 6.9, both 5.7; "only the locations of lesions significantly influenced PFS"); PMC12647724 ("controlling extrapulmonary lesions remains difficult").

**Suggested replacement.** Drop PMID 39030807 from the row and change the strength to "Moderate (one trial plus the same group's later comment)". The resistance-table row "Bone lesions resist; lung lesions respond" rests on the same two sources and is correctly sourced.

### 5. ERROR (small) — Pills — cabozantinib is not sold only as tablets

**Quote.** "Cabozantinib comes only as tablets (no liquid found)"

**Problem.** Cabozantinib is marketed as tablets (Cabometyx) and as capsules (Cometriq, for medullary thyroid cancer). The two are not interchangeable. This is from my own knowledge of the two US products; I did not fetch a label in this session, so confirm against the labels before changing.

**Suggested replacement.** "Cabozantinib comes as tablets and, under a separate brand, as capsules; the two are not interchangeable, and we found no liquid form."

### 6. OVERSTATEMENT — Pills — side effects "linked to benefit" are stated more firmly than the abstract supports

**Quotes.** "With apatinib, patients who got high blood pressure, poor appetite or an underactive thyroid did better (PMID 32021426, abstract only)." and, in the leads table, "High blood pressure, anorexia and thyroid changes linked to benefit".

**Problem.** In 37 patients, only the anorexia link reached conventional significance for progression-free survival. Hypertension did not (P = 0.07). The thyroid link was with clinical benefit rate, not PFS. The abstract's fourth marker, collapsed lung, is left out.

**Evidence.** PMID 32021426: "Only hypertension was an independent predictive factor for both PFS (hazard ratio [HR], 0.44; P = 0.07) and CBR (P = 0.07). Anorexia was also significantly related to a longer PFS in a Cox regression model (HR, 0.35; P =0.01). For CBR, pneumothorax and hypothyroidism showed more clinical benefit (P = 0.07 and 0.00, respectively)."

**Suggested replacement.** "With apatinib, in 37 patients, poor appetite went with longer progression-free survival and an underactive thyroid with clinical benefit; the links with high blood pressure and collapsed lung did not reach statistical significance (P = 0.07) (PMID 32021426, abstract only)."

### 7. OVERSTATEMENT (small) — Pills — lenvatinib alone is listed among the drugs with "the best evidence" without saying its trial missed its statistical target

**Quotes.** Summary: "with the best evidence for regorafenib, cabozantinib, sorafenib, apatinib and lenvatinib". Table row: "Lenvatinib | ITCC-050 | 31 | 4-month PFS 29% by simple count, 38% by Kaplan–Meier…".

**Evidence.** PMID 34562750: "Single-agent lenvatinib showed activity in osteosarcoma; however, the null hypothesis could not be rejected." OLIE also missed its threshold, which the report does say.

**Suggested replacement.** Add to the ITCC-050 row: "; the trial did not reject its null hypothesis". In the summary, either drop lenvatinib from the list or write "…sorafenib and apatinib, and weaker evidence for lenvatinib".

### 8. MINOR — Pills — the 6p21 × 4q12 overlap is described more firmly than in the copy-number report

**Quote.** "in open TARGET-OS data they overlapped in 4 of 81 tumours, more often than chance, though weakly (p = 0.0496; copy-number report)"

**Problem.** The numbers are right (I reproduce 4 / 9 / 6 / 62, Fisher p = 0.0496). But the result is one uncorrected test just under 0.05, and at the 3× cut-off it disappears (p = 0.23), as CN itself says ("if anything… no pattern either way can be shown").

**Suggested replacement.** "in open TARGET-OS data they did not exclude each other: 4 of 81 tumours carried both, a borderline excess over chance (p = 0.0496) that is not seen at a stricter cut-off (copy-number report)."

### 9. STALE (dates) — Pills — header and table dates are older than the content; trial statuses themselves are current

**Quotes.** "*…Last revised November 14, 2026, after an independent audit; updated November 19, 2026…*"; "**Front-line and maintenance trials, status on 14 November 2026** (registry)"; "**Running, no results yet** (registry, 14 November 2026)".

**Problem.** The change log records revisions on November 20 and December 2, and the AOST2032 row describes December 2. A reader cannot tell how fresh the statuses are.

**Evidence (live registry, December 8, 2026).** Every status in the report still holds:
- NCT05691478 recruiting, last update submitted November 23; sites 201 suspended, 3 recruiting, 1 active not recruiting (205).
- NCT06341712 terminated, 10 enrolled, started November 22, 2024, completed February 27, 2026, results posted October 29, 2026; no efficacy analyses; adverse events for 5 and 3 patients.
- NCT07871864 recruiting since October 7, 2026, 530 planned, 8 countries; **1 of 77 sites is marked recruiting, 76 not yet recruiting**.
- NCT04055220 recruiting, 168 planned, comparison arm "Surveillance".
- NCT04351308 unknown. NCT04803877 active, not recruiting. NCT05019703, NCT05182164, NCT06156410, NCT03900793 recruiting, none with results. NCT07619950 not yet recruiting.

**Suggested replacement.** Header: "Last revised December 2, 2026 (see the change log)". Table and list headings: "status on December 8, 2026 (registry)". FOSTER-CabOS status cell: "**Recruiting** since 7 October 2026 (1 of 77 listed sites open on December 8)".

Also in Pills: the 6p21 row says of the whole-genome paper "(paper, full text; the audit could not re-open it)". I re-opened PMC7134333: VEGFA amplified in 23%, the amplified patient-derived tumour shrank on sorafenib in two passages, the non-matched one did not, and the authors propose VEGFR2 protein as the better marker. The caveat can be removed.

### 10. MINOR — CN — "No link at all" for KDR contradicts the table beside it

**Quote.** "**KDR.** No link at all."

**Problem.** The table gives KDR a correlation of 0.20 (p = 0.077), almost the same as VEGFA's 0.22 (p = 0.051), which the report calls "weak and not clearly different from zero". I reproduce 0.198 and 0.219.

**Suggested replacement.** "**KDR.** No clear link (correlation 0.20, p = 0.077), and amplified tumours did not make more KDR RNA (19.2 against 22.1 TPM)."

### 11. INCONSISTENCY (small) — CN — OLIE crossovers: the registry says 16, the paper 14

**Quote.** "| OLIE | lenvatinib + IE | randomized vs IE | 40 | 41 | 14 | NCT04154189 (registry); crossovers from PMC11581622 (paper, full text) |"

**Problem.** The paper's 14 is at the primary data cut-off (June 22, 2022). The registry participant flow, which covers the whole study, lists 16 control-arm patients under "Optional Lenvatinib Treatment (Arm B Only)". The report already notes the same kind of registry-versus-paper gap for SARC024 (11 against 10) but not here.

**Evidence.** NCT04154189 participant flow: started 40 / 41; "Optional Lenvatinib Treatment (Arm B Only)" 0 / 16. PMC11581622: "Fourteen patients (34.1%) had crossed over".

**Effect.** The pool would be 325, not 323. "About 320" and every power figure are unchanged to the stated precision.

**Suggested addition** after the SARC024 sentence: "For OLIE, the paper gives 14 crossovers at its primary cut-off; the registry's participant flow lists 16 by the end of the study."

### 12. MINOR — CN — the whole-genome check did find one 4q12 call the arrays did not

**Quote.** "The 4q12 genes also agreed (23 or 24 of 24), but none of these 24 had a 4q12 amplification, so this check says little about 4q12." Limits: "No 4q12-amplified tumour had whole-genome data".

**Problem.** True by the array call. But the "23 of 24" is one tumour called KIT-amplified on whole-genome data and not on the array (`summary.json`: KIT `wgs_only` 1).

**Suggested replacement.** "…but none of these 24 had a 4q12 amplification on the arrays (one was called KIT-amplified on whole-genome data only), so this check says little about 4q12."

### 13. MINOR — Pooled — the pooled arms were hand-picked, and the report does not say so

**Quotes.** "One row per trial arm, weighted by patients."; "**All arms without a VEGFR2 inhibitor or IE.** Pooling the 8 arms that contain neither a VEGFR2-blocking pill nor IE (271 patients) gives **14.2%**"

**Problem.** The script's own description says "One hand-picked row per trial arm". The curated files hold other arms with a rate at about four months that were not pooled: mycophenolate mofetil (ESMMO), 40% at 16 weeks in 15 patients, and pembrolizumab (Norway/Italy), 0% at 18 weeks in 12 patients. The R1507 arm, also an 18-week rate, was included. A reader would take "the 8 arms" to be all such arms in the dataset.

**Evidence.** `data/osteosarcoma_relapse_benchmarks_published.csv` rows for ESMMO and Norway/Italy pembrolizumab. Adding both gives 14.9% across 298 patients (my calculation), so the conclusion does not change; the "0–28%" spread across arms becomes 0–40%.

**Suggested replacement.** "One row per trial arm, chosen by hand from the three files (the list is in `tools/pool_relapse_benchmarks.py`), weighted by patients." and "Pooling the 8 selected arms… gives **14.2%**… Adding two arms with rates at 16–18 weeks that were left out (mycophenolate, 40% of 15; pembrolizumab, 0% of 12) gives 14.9% across 298."

### 14. MINOR — Pooled — "114 basket trials with posted results" does not match the data file

**Quote.** "We searched the 114 basket trials with posted results and their papers."

**Evidence.** `data/osteosarcoma_trials.csv` has 123 trials with scope `basket` and posted results; `data/osteosarcoma_posted_outcomes.csv` has 100 basket trials with efficacy rows. Neither is 114. The figure probably predates the scope re-tagging described in the change log.

**Suggested replacement.** Recount and state which set was searched, for example "the 123 basket trials with posted results (100 with efficacy outcomes)", or, if the search was done before the re-tagging, "the 114 trials then tagged as basket".

### 15. MINOR — Pooled — "26 trials not in the registry file" is ambiguous

**Quote.** "**Published papers.** These add 26 trials not in the registry file (about 740 patients)…"

**Problem.** I reproduce 26 trials and 738 patients (616 without ARTEMIS-011) only by counting trials absent from the curated registry-results table (`data/osteosarcoma_relapse_benchmarks.csv`). Nine of the 26 are in the project's own trial file, `data/osteosarcoma_trials.csv` (REGOBONE, sorafenib + everolimus, APFAO, the Norway/Italy pembrolizumab trial, the pazopanib trial, OAIE, PEPN1924, saracatinib, SARC028), and a tenth, the anlotinib trial, is registered (NCT03527888) though not in that file. Audit M reached the same reconstruction.

**Suggested replacement.** "These add 26 trials whose results were not in our registry-results table (about 740 patients); some are registered trials that posted no usable results."

### 16. MINOR — Pooled — an absolute "none has reported" that rests on our own search

**Quote.** "No single-agent ATR or PARP inhibitor cohort in osteosarcoma has reported."

**Suggested replacement.** "We found no reported single-agent ATR or PARP inhibitor cohort in osteosarcoma." (The elimusertib trial that was removed on November 14 shows how easily this kind of statement goes wrong.)

### 17. STALE (dates) — Pooled — header date; FOSTER "recruiting"

**Quotes.** "*…Last revised November 14, 2026, after an independent audit; updated November 19, 2026…*"; "In Europe, FOSTER-CabOS (part of NCT07871864) and a French regorafenib maintenance trial (NCT04055220) are recruiting (registry)."

**Evidence.** The change log has entries for November 20 and December 2. Live registry, December 8: NCT07871864 overall status recruiting, 1 of 77 sites recruiting. The AOST2032 site counts in this report (3 of 184 US sites recruiting; 180 suspended; Canada, Australia and New Zealand all suspended) are exact today: 180 + 3 + 1 US sites, 12 + 7 + 2 others.

**Suggested replacement.** Header: "Last revised December 2, 2026". Sentence: "…are listed as recruiting (FOSTER at 1 of its 77 listed sites on December 8, 2026) (registry)."

### 18. MINOR — all three files — researcher surnames in citations (owner's call)

**Quotes.** Pills: "Kappa et al., bioRxiv", "Sayles 2019". CN: "Suehara 2019", "Sayles 2019", "Amary 2014", "Kappa et al.". Pooled: "Lagmay 2016", "Chou et al., medRxiv", "van Ewijk et al.".

**Problem.** The owner's rule is "Researcher names stay out of public reports". These are literature citations, not people named as contacts, so the rule may not be meant to cover them; the gate does not check it. If it does apply, each can be replaced by its identifier, which is already given beside most of them (for example "PMC6825534", "PMID 27400942", "medRxiv, doi 10.64898/2026.11.13.26368045").

## Checked and correct

**Pills**

- SARC024: 42 patients, 3.6 against 1.7 months, HR 0.42, 10 of 20 placebo patients crossed over, no survival difference (PMID 31013172); registry lists 22, 20 and 11 crossovers.
- REGOBONE: 43 randomized (29 / 14), 26 / 12 evaluable, 17 of 26 (65%) against 0, 10 crossovers (PMID 30477937).
- CABONE: 14 of 42 (33%, 20–50) at 6 months in paper and registry; Kaplan–Meier 71.4%, 52.4%, 9.5%; median OS 10.6 months; 5 of 42 responses; 12 of 90 collapsed lung (4 osteosarcoma, 8 Ewing), all with pleural or sub-pleural metastases, cavitation in seven; grade 3–4 in 4 of 45; complete histological response after surgery in one responder; 20 of 31 metabolic responses, 7.2 against 1.8 months, p < 0.0001; VEGF-A 13.2 against 8.2 and soluble MET 7.8 against 5.4 months in 36 patients (PMC8763616).
- ADVL1622: 29 patients, 35.18%, 14.71% and 35.86% (registry, record updated November 20, 2026; figures unchanged).
- Apatinib: 37 patients, 16 of 37 (43%), 56.76%, 4.50 months, wound breakdown 4 of 37, collapsed lung 16%, the NCCN remark (PMID 30559126). Sorafenib 35 patients, 46%, 4 months. Lenvatinib 29.0% / 37.8% / 3.0 months; registry 32.1% of 28. Anlotinib median 4.8 months.
- OLIE: 6.5 against 5.5 months, HR 0.54 (0.27–1.08), one-sided P = 0.04 against a 0.025 threshold; 76.3% against 66.0% at 4 months; OS 11.9 against 17.4, HR 1.28; final HR 0.93 (0.53–1.62); 12-month OS 49.2% against 72.1%; 14 of 41 crossed over; more surgery and later therapy in the IE arm; collapsed lung 17.9% treatment-related, 28.2% any cause.
- OAIE: 53 / 28; 5.5 against 3.4 months, HR 0.60, P = 0.0402; 65.8% against 41.6%; OS 18.1 against 22.9, HR 1.48 (0.76–2.89); IE days 1–3 against days 1–5 at the same daily doses (40% less per cycle); 30.2% against 18.9% with no further treatment; "almost all progressions in the ITCC-050 study occurred after the cessation…"; authors call it exploratory.
- Thin or negative table: pazopanib 3 of 8; PAZOTOP 69.55% and 28 patients; IMMUNOSARC 17 osteosarcoma, 1 response; imatinib 5 of 27; dasatinib 5 of 46 (10.9%); alisertib 0 of 10.
- Genomics: MSK 13 of 66 (20%) and 14 of 59 (24%), "at least 40%", "with one exception"; FGFR1 24 of 275 (8.7%; text prints 9.6%) and 18.5% of poor responders; relapse clones 6 of 7 (MYC) with VEGFA also seen; MYC paper 105 patients, 16%, 27% against 74%, HR 3.4.
- Lab and other sources as described: liver-cancer precedent, cabozantinib and sorafenib mechanism papers, apatinib and PD-L1, anlotinib resistance (three papers), mTORC2, sorafenib + everolimus 17 of 38 (45%, target 50%), cabozantinib with topotecan–cyclophosphamide, dogs (50% of 28), growth plates (5 of 53; 1 sunitinib, 4 pazopanib; reversible), paediatric cabozantinib phase 1, pazopanib + crizotinib, cabozantinib ± checkpoint series, Canadian and Japanese series, VEGFR2 genotype (5.0 against 3.1 months), APFAO (13 of 43 at 6 months, Kaplan–Meier 50.9%, target 60%, 66.3% at 4 months, PD-L1 6 of 28, p = 0.004).
- MYC preprint: mean IC50 5.51 against 0.65 µM (8.5-fold); cabozantinib-containing regimens still delayed progression in MYC-driven mice.
- FOSTER quote is exact. AOST2032 design details (1,122 planned; no cabozantinib in the first consolidation cycle; six 28-day maintenance cycles; feasibility phase closed May 9, 2025; port-site wound objective; circulating tumour DNA objectives) match the registry.
- Arithmetic: PFS gains 1.9, 1.0, 2.1 months; "about 320".
- Wording rules: no AI model or company named, no "not a scientist", no "died".

**CN**

- Every count, percentage, interval, odds ratio and p-value in sections 1–3, and every figure in section 4, as listed under Method.
- Published comparisons: MSK sample percentages (11, 13, 11, 6 and 16 of 71 samples; 37 of 71 from metastases or relapses; CDK4 and MDM2 9 of 66), whole-genome paper (MYC 39% at >4 copies, CCNE1 33%, VEGFA 23%, CDK4 11%, TP53 74%, RB1 64%, PTEN 56%), Japan C-CAT (VEGFA 35 of 204, 17%; CDKN2A 18%), Foundation Medicine (653 patients; TP53 55%, MYC 17%; CDK4 and MDM2 amplification more frequent in young adults).
- Trial table against registry and papers: SARC024 22 / 20 / 11; REGOBONE; OLIE 40 / 41; OAIE 53 / 28; CABONE 45 enrolled, 42 evaluable; ADVL1622 29; ITCC-050 31 and 7 + 15 + 20.
- AOST2032 sentence in step 3 (3 US sites recruiting, most suspended) is exact today.
- HR 1.18 (0.54–2.56) and HR 0.56 (0.20–1.63) match `reports/Do the leads predict survival.md`.

**Pooled**

- Registry table: eribulin 0 of 19; denosumab 1 of 15 and 10 of 38; glembatumumab 3 of 22; olaparib + ceralasertib 5 of 34, 15.8% of 38, 4 of 10; lenvatinib 32.1% (15.9–52.4) of 28; lenvatinib + IE 66.7% (38.4–88.2) of 15, and 51% (34–69) of 35 in the paper; CABONE 33.3% (19.6–49.6); avelumab 8.0 weeks, 18 patients, no responses; dinutuximab 11 of 39; EURAMOS-1 four arms; bevacizumab 57.5% of 31; PAZOTOP median 4.47 months.
- Lagmay abstract (96 patients, 12%, 6–19; AOST0221 42 patients, 20%, 10–34). COG preprint: 99 patients, 22% (15–31), 14–29% across three trials, median 4.8 months, p = 0.009, and the quoted conclusion. Saracatinib 19.4 against 8.6 months, 18 / 19, p = 0.47. ARTEMIS-011 5.5 against 1.4 months, 80 + 42 patients, two or more prior lines. SARC028 and the Norway/Italy pembrolizumab figures match the data rows. FOSTER review: 58 trials, 1,361 patients.
- Class table and all three sensitivity checks.

**Consistency.** `SUMMARY.md` (41–53%, about 14%, 42–66%, a quarter / nearly half / at least 40%, about 320), `docs/index.html` (41 to 53%, about 14%), `PREDICTIONS.md` P1, P2 and P8, `RESEARCH_QUEUE.md` question 5, and `reports/Ranked leads and research partners.md` agree with the three reports. Engine cycles 15 and 22 (MYC and chemotherapy response) do not change anything these reports say. One note for whoever next checks `SUMMARY.md`: it says "No study has checked whether those patients are the ones who benefit", where Pills says "no clinical study we found".

## Verdict per file

- **Why kinase-inhibitor pills work in osteosarcoma:** clean after fixes 1, 2, 3, 4, 5, 6 (claims), 7, 8 (wording) and 9 (dates). Finding 1 is the one that matters most: it removes the only cited support for two proposed combinations.
- **Copy-number changes and the kinase-pill biomarker:** every number reproduces. Clean after fixes 10, 11, 12 (all small).
- **Osteosarcoma pooled control dataset:** every pooled figure reproduces. Clean after fixes 13, 14, 15, 16, 17 (all small).
- Finding 18 applies to all three and needs the owner's decision.

**Counts by class:** ERROR 3 (1, 4, 5) · OVERSTATEMENT 4 (2, 3, 6, 7) · STALE 2 (9, 17) · INCONSISTENCY 1 (11) · MINOR 8 (8, 10, 12, 13, 14, 15, 16, 18).
