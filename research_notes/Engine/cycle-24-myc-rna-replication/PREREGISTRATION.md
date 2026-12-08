# Engine cycle 24: in new patients, do tumours with more MYC RNA respond worse to chemotherapy before surgery? (first cohort of the MYC replication pool)

*Pre-registered December 8, 2026. Before this file was committed, only the following was read:*
- *GEO GSE87437, file `GSE87437_series_matrix.txt.gz`:*
  - *the series and sample header lines: sample IDs (itcc numbers), age, histologic grade, site, histotype, the response label and the Huvos grade. Response and Huvos grade were counted (see "Data").*
  - *outcome-blind checks of the expression table, made by scripts that never loaded the response or Huvos fields (all beside this file):*
    - *each array's quartiles over all 54,675 probes (`array_qc.py`);*
    - *for MYC, CCNE1, CDKN2A and MTAP: which probes exist, that none has a missing value, and each probe's mean over all 21 arrays, to apply the probe rule (`probe_check.py`). No per-tumour value of these genes was printed;*
    - *the overlap check (`identity_check.py`): per-tumour levels of six sex-chromosome genes, and correlations between tumours across GSE87437 and GSE21257 over 2,000 variable genes. MYC, CCNE1, CDKN2A and MTAP were left out.*
  - *No value of any gene in this plan has been compared with response, in a table, a plot or a test.*
- *For the overlap check:*
  - *GSE21257 (used in cycles 1, 14, 15 and 20): its sample headers and expression table were re-read.*
  - *The sample headers of GSE14827, GSE16091, GSE39055 and GSE289059 were re-read.*
  - *The submitting institute of each GEO series the engine has used was looked up.*
- *The dataset's paper (PMID 27898692; PMC5127503): the abstract and two methods subsections, "Clinical samples" and "RNA isolation".*
  - *The abstract reports that high CDK2 RNA went with a worse clinical outcome. It names no result for MYC, CCNE1, CDKN2A or MTAP.*
  - *The Results have not been read. They must not be read before the run, because they may show cell-cycle genes by outcome.*

*This file is committed to git before the analysis; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

## Why this question

Engine cycle 15 (`research_notes/Engine/cycle-15-chemo-response/PREREGISTRATION.md`; `reports/Engine cycle 15 - do tumours with MYC gain respond worse to chemotherapy.md`) found that tumours with more MYC RNA responded worse to chemotherapy before surgery:
- odds ratio 1.58 per standard deviation (95% CI 1.05–2.40), pooled over 109 patients in three cohorts;
- verdict "Supported" under its rule, the engine's first "Supported" result in human data (P43 right).

That report said the result needs replication before anyone relies on it:
- three genes were tested without a correction;
- the lower end of the interval sat just above 1.

Engine cycle 22 tested MYC **copy number** in 50 new patients (GSE154540): 1.19 per SD (98.33% CI 0.59–2.37), inconclusive. Copy number is a different measure. So the RNA result itself has never been repeated in new patients.

GSE87437 has the same RNA platform as one of cycle 15's cohorts (Affymetrix U133 Plus 2.0, as in GSE14827), biopsies taken at diagnosis, and Huvos grade. It was ranked second in `research_notes/Data sources/open_human_data_scan_2026-12-03.md` for exactly this replication.

**The new-patients-only MYC replication pool.** No single open cohort is large enough to settle the question, so this cycle starts a pool:
- **Which cohorts join:**
  - pre-treatment tumour RNA with MYC measured;
  - response before surgery recorded as Huvos grade or an equivalent (poor means less than 90% of the tumour killed);
  - only patients who were not in cycle 15, shown by an overlap check;
  - each cohort pre-registered before its analysis, as here.
- **The rules:**
  - Each cohort's estimate comes from this plan's model: odds ratio per SD of MYC RNA, logistic, Wald 95%.
  - The pool is combined by cycle 15's `pool()`: fixed effect by inverse-variance weighting, with random effects reported.
  - Cycle 15's verdict rule (below) is applied to the pool each time a cohort is added. The result is reported whatever it is, with the number of times the pool has been tested.
  - Repeated looks raise the chance of a false "Supported" at some point. That is why every look is reported, not only the last.
  - Cycle 15's own patients are never in the pool. Copy-number cohorts such as cycle 22's are not in it either, because they measure something else.
- **This cycle adds the first entry,** GSE87437 (18 new patients). With one cohort, the pool's verdict is the same as this cycle's stand-alone verdict.
- **Next candidate:** GEO GSE81892, which has 14 pre-chemotherapy biopsies with response (6 good, 8 poor) on a spotted cDNA array (open-data scan, item 4). It would need its own plan and overlap check. Its raw per-sample files need processing first, and whether MYC is on its array is not yet checked.

**Second-model advice** (`research_notes/Consultations/consult_2026-12-08_research_slate.md`, PROCESS.md rule 7):
- **Advice:** add GSE87437 as a cheap replication of the MYC RNA result, after checking overlap with GSE21257, and do not count overlapping patients as independent.
- **Done:**
  - the overlap check was run first (below);
  - the overlapping patients are excluded from the main test;
  - MYC is the single hypothesis with a verdict;
  - the meta-analysis with cycle 15 is fixed now, with its limits stated.
- A second consultation, on this plan itself, is recorded below under "Second-model consultation (December 8, 2026)" and in `consultation.md` beside this file.

## Data

**Source.** NCBI GEO GSE87437, "Gene expression data of primary Osteosarcomas" (PMID 27898692).
- **Samples:** Rizzoli Institute (Bologna) samples, submitted through Amsterdam UMC.
- **Patients:** 21 conventional high-grade osteosarcomas of the extremities, in patients younger than 40.
- **Tissue:** surgical biopsies taken at diagnosis, before chemotherapy. RNA was taken only from specimens with at least 90% tumour cells (paper, methods).
- **Treatment:** chemotherapy before surgery, in protocols based on doxorubicin, methotrexate, cisplatin and ifosfamide (paper, methods).
- **Array:** Affymetrix HG-U133 Plus 2.0 (GPL570), MAS5.0 signal with target 100 (GEO processing text).
  - Outcome-blind check: every array has a 2%-trimmed mean of 100.0, similar quartiles and no missing values.
- **File used:** `GSE87437_series_matrix.txt.gz` (2,261,005 bytes; sha256 `0c3648559160c0d347739f4de5f4ce8ac31f6a3d111330c07dacd34b65abbc63`). The CEL files are not used.
- **Probe annotation:** `GPL570.annot.gz`, the file cycle 15 used. Its sha256 matches cycle 1's copy.

**Outcome.** Poor response, coded 1: Huvos grade 1 or 2, meaning less than 90% of the tumour killed. This is cycle 15's definition ("Huvos grade 1 or 2, or labelled 'poor'").
- **Field:** `tumor necrosis after preoperative chemotherapy (huvos grade)`. The GOOD/POOR field (`response to preoperative chemotherapy`) is used in a secondary analysis.
- **The two fields disagree for one tumour.** itcc0500 (GSM2331352) is recorded as Huvos grade 2 but labelled GOOD. Every other tumour agrees.
- **Why the grade is primary:**
  - the grade is the direct measurement;
  - cycle 15's rule counts grade 1–2 as poor;
  - we cannot tell which field is wrong.
  - The label coding, and leaving out itcc0500, are both secondary analyses.
  - itcc0500 is one of the 18 patients in the main test. Its coding alone moves the main test's split from 10 poor and 8 good (grade) to 9 poor and 9 good (label).
- **Counts, all 21:**
  - Huvos 1 = 6, 2 = 6, 3 = 8, 4 = 1;
  - by grade: 12 poor, 9 good;
  - by label: 11 poor, 10 good.

**Overlap with cohorts already used.**

*GSE21257 (cycle 15).* GSE21257 holds 7 Rizzoli biopsies, IOR-001 to IOR-019. Six had a known Huvos grade and were in cycle 15's 47-patient GSE21257 analysis. The two series use different IDs, so overlap was checked in two ways.

1. **Characteristics.** For three IOR samples, age (in whole years), site, Huvos grade and sex agree with exactly one GSE87437 tumour. For one of the three, histotype differs. The pairs, by ID only (this project does not publish per-patient tables):
   - **IOR-001** (GSE21257) and **itcc0486** (GSM2331347), all characteristics agree;
   - **IOR-008** and **itcc0078** (GSM2331338), all characteristics agree;
   - **IOR-015** and **itcc0503** (GSM2331353), histotype differs.

   Further details:
   - GSE87437 records no sex. It was inferred from XIST and Y-chromosome genes (RPS4Y1, DDX3Y, KDM5D, EIF1AY), which separate the 21 tumours cleanly into 14 male and 7 female.
   - The other four IOR samples have no tumour in GSE87437 that matches on age, site and Huvos grade together.

2. **Expression identity across platforms** (`identity_check.py`; outcome-blind; plan genes excluded).
   - **Method:** 2,000 variable genes measured on both arrays, z-scored within each series, then correlated between every GSE87437 tumour and every GSE21257 biopsy.
   - **A "hub-robust" score was needed.** One GSE87437 tumour correlates with several unrelated Rizzoli samples. For example, IOR-019 correlates 0.54 with itcc0094, which differs from it in both age and sex. So each pair's correlation was standardised within its row and within its column, and the smaller of the two was kept.
   - **Results:** the three pairs above are the top three of all 1,113 pairs on this score.
   - Each is a mutual best match, and each is above the highest score among the 966 pairs with non-Rizzoli GSE21257 samples. Those pairs cannot be the same patients, and their highest score is 2.30.

   | Pair | Hub-robust score | Raw correlation |
   |---|---|---|
   | IOR-001 / itcc0486 | 2.93 | 0.56 |
   | IOR-008 / itcc0078 | 2.81 | 0.41 |
   | IOR-015 / itcc0503 | 2.47 | 0.67 |
   | Non-Rizzoli pairs (966) | maximum 2.30 | mean 0.00, SD 0.17 |

**Conclusion.** 3 of the 21 GSE87437 tumours (14%) are very likely the same patients as IOR-001, IOR-008 and IOR-015. All three were in cycle 15's MYC result.
- **They are excluded from the main test,** which therefore uses **18 patients, 10 poor and 8 good responders**. By label it would be 9 poor and 9 good.
- **The 18 are new patients for this question,** but not a new institution: 3 other Rizzoli patients from GSE21257 were in cycle 15.
- **The third pair, IOR-015 and itcc0503, is a weaker match.**
  - Its score, 2.47, is only a little above the null maximum of 2.30.
  - Its histotype differs.
  - It is excluded conservatively. If it is not in fact the same patient, one new patient is lost, which is a small cost. If it is the same patient and were kept, cycle 15's data would be counted twice.
- All 21 are analysed as a secondary analysis, labelled "not independent".

*Other cohorts.*
- **GSE14827** (cycle 15): National Cancer Center Research Institute, Tokyo.
- **GSE154540** (cycle 22): Chiba Cancer Center, Japan.
- **TARGET-OS** (cycle 15): United States.
- **GSE16091** and **GSE39055** (cycles 1 and 14): US institutes; no response used.
- **GSE289059** (cycle 20) is a Rizzoli-led ISG/OS-2 trial cohort.
  - That trial opened in June 2011 (NCT01459484). GSE87437's patients had at least 63 months of follow-up in a 2016 paper, so they were diagnosed no later than about 2011. Overlap is therefore unlikely, but it cannot be checked: GSE289059 records only sex, age, P-glycoprotein status and response.
  - Its NanoString panel contains none of MYC, CCNE1, CDKN2A or MTAP. Any overlap therefore cannot touch this cycle's measures.
- The metastasis series of cycles 2 and 11 have no response data and were not used for this question.

## Measures

**Probe rule (cycle 15's, unchanged).**
- Probes are found with cycle 15's `gpl570_map`: the GPL570 "Gene symbol" field, split on "///".
- One probe per gene is chosen by cycle 1's rule: the highest mean signal over all 21 arrays. The rule depends on no outcome.
- Values are log2 of the MAS5 signal, after values below 1 are set to 1 (cycle 1's `gene_values`).
- The outcome-blind check found the rule picks the same probes cycle 15 used in GSE14827:

| Gene | Probes on GPL570 | Chosen probe | Use |
|---|---|---|---|
| MYC | 1 | 202431_s_at (95th percentile of probe means) | **H1** |
| CCNE1 | 2 | 213523_at | secondary |
| CDKN2A | 3 | 209644_x_at | secondary (9p21 score) |
| MTAP | 6 | 231984_at | secondary (9p21 score) |

**H1 (the only hypothesis with a verdict):** MYC RNA. More MYC, poorer response.

**Scaling, stated explicitly.**
- Each measure is converted to a z-score across the patients in the analysis: subtract the mean, then divide by the SD (n − 1). In the main test that is the 18; in the all-21 secondary analysis it is the 21. This is what cycle 15 did within each cohort.
- **The 9p21 loss score:**
  - first, the negative of the mean of the CDKN2A and MTAP z-scores;
  - then that score is itself z-scored again, so its effect is per one SD of the score.
  - This avoids the scaling error recorded in cycle 15's Deviations.
- Every effect in this cycle is therefore per one standard deviation.

## Effect and model

- **Effect:** the odds ratio for poor response per SD.
- **Model:** an unadjusted logistic model fitted by maximum likelihood, with a Wald 95% interval (z = 1.96). This is cycle 15's `logistic()`, unchanged.
- **Fallback:** if the fit does not converge in 100 iterations or the absolute log odds ratio exceeds 10 (separation), Firth's penalised likelihood is used instead, with a Wald interval from its information matrix. This is reported as a deviation from the model, not from the plan.
- **Cohorts:** one cohort; nothing is pooled for the verdict.

**Built-in check:** none. As cycle 15 stated, no RNA marker of chemotherapy response is established well enough to serve as one. This is a weakness.

## Verdict rules, fixed now (H1 only)

These are cycle 15's thresholds, unchanged. There is one hypothesis, so no correction is needed.

| Verdict | Rule |
|---|---|
| **Supported** | odds ratio above 1, with the whole 95% interval above 1 |
| **Refuted** | the upper end of the 95% interval is below 1.5 (an odds ratio of 1.5 per SD or more is ruled out) |
| **Inconclusive** | anything else |

The verdict uses the 18 independent patients and the Huvos coding. Nothing else changes it.

**The replication pool after this cycle** holds one cohort, so its verdict is H1's verdict. It is reported as pool look 1 of the new-patients-only MYC replication pool.

## Power, stated before looking

**This test has very low power.** The sample is 18 patients, 10 of them poor responders. Power was simulated (`power_sim.py` beside this file):
- 4,000 seeded runs per row;
- one standard-normal measure, re-standardised in each sample;
- cycle 15's model and rule.

| True odds ratio per SD | Supported | Refuted | Inconclusive | Estimate above 1 | Typical SE of log OR |
|---|---|---|---|---|---|
| 1.0 (no effect) | 1% | 10% | 89% | 50% | 0.52 |
| 1.3 | 3% | 3% | 94% | 71% | 0.53 |
| **1.58 (cycle 15)** | **5%** | 1% | 93% | 83% | 0.55 |
| 2.0 | 11% | 0% | 89% | 90% | 0.59 |
| 3.2 | 26% | 0% | 74% | 98% | 0.73 |

With all 21 patients (not independent), power at 1.58 would be 8%.

**What each verdict can mean:**
- **Inconclusive is expected,** whatever the truth. It would mean only that 18 patients cannot decide.
- **Supported** needs an estimate of about 3 per SD or more. If cycle 15's estimate is right, that is unlikely.
- **Refuted** needs an estimate below about 0.55, a clear effect the other way.
  - It is about 10% likely even under no effect, so it is a weak signal.
  - **A Refuted result here would not overturn cycle 15.** It would be reported as one small cohort pointing the other way, and it would enter the replication pool like any other result.
- **No effect size gives adequate power.** 80% power would need a true odds ratio well above 3.2 per SD.
- **The most informative single number is the direction of the estimate.** If cycle 15's effect is real, the estimate should lie above 1 in about 83% of cohorts this size. If there is no effect, it lies above 1 in 50%. That is weak evidence either way, so it is a prediction (P63), not a verdict.

## Secondary analyses (reported, not used for the verdict)

| # | Analysis | Patients | Notes |
|---|---|---|---|
| 1 | All 21 tumours, the overlapping three included | 21 (12 poor) | Huvos coding; z-scored across the 21; labelled "not independent of cycle 15" |
| 2 | The GOOD/POOR label as the outcome | 18 (9 poor) | |
| 3 | Without itcc0500, whose label and grade disagree | 17 (9 poor) | |
| 4 | Huvos grade 1 to 4 as an ordered outcome, Spearman correlation | 18 | A negative value means poorer response with more MYC, as cycle 15 reported for GSE21257. Grades among the 18: 1 = 4, 2 = 6, 3 = 7, 4 = 1 |
| 5 | Firth's penalised logistic model, Wald interval | 18 | Small-sample check |
| 6 | Rank-based: MYC as normal scores by rank, then per SD | 18 | Blom's offset, (rank − 3/8)/(n + 1/4), average ranks for ties. Checks that one or two extreme tumours do not drive the result |
| 7 | CCNE1 RNA and the 9p21 loss score, per SD, 95% interval, no verdict | 18 | Shown beside cycle 15's pooled values: CCNE1 0.88 (0.59–1.30); 9p21 per SD 1.29 (0.85–1.97) |
| 8 | Meta-analysis with cycle 15 | 109 + 18 | See the details below |

**Details of row 8.**
- **Inputs:** cycle 15's three cohort-level MYC RNA rows in `data/engine/cycle15/results.csv`: 1.319 (0.720–2.418), 1.866 (0.788–4.421) and 1.856 (0.870–3.956). Each is converted with SE = (ln upper − ln lower) / 3.92. To these is added this cycle's 18-patient estimate.
- **Method:** fixed effect by cycle 15's `pool()`. One row: the odds ratio, its 95% interval, and cycle 15's weight.
- **Limits, stated now:**
  - Cycle 15 carries about 85% of the weight.
  - The pooled interval stays above 1 in about 54% of simulated runs even when there is no effect in the new patients.
  - Cochran's Q, comparing this cycle with cycle 15, has almost no power with one cohort of 18, so it is reported only as a number.
  - **This row must not appear in any summary or family-facing text.** It is not evidence of replication. The evidence from new patients is the stand-alone verdict and the replication pool.
- **Not combined with cycle 22,** whose measure is copy number.

**Wording fixed now for the report:**
- **H1 inconclusive, estimate above 1:** "pointed the same way as cycle 15, but 18 patients are too few to confirm or rule it out".
- **H1 inconclusive, estimate at or below 1:** "did not point the same way; too few patients to rule the earlier result out".
- **H1 refuted:** "this small cohort pointed the other way; it does not overturn cycle 15 on its own".

**Not done.** The immune and macrophage scores (cycles 14 and 20) and LRRC15/PTK7 were left out, to keep this cycle to one question.

## Second-model consultation (December 8, 2026)

Under PROCESS.md rule 7, the second frontier AI model reviewed a draft of this plan before it was committed.

**Its recommendation:** run, reframed.

**Its advice, and what was changed:**
1. **Make this the first entry of a new-patients-only MYC replication pool,** applying cycle 15's rules each time a cohort is added, whatever the result, and name GSE81892 as the next candidate. The stand-alone GSE87437 verdict stays as defined.
   - *Done:* the pool and its rules are under "Why this question"; GSE81892 is named.
2. **Demote the meta-analysis with cycle 15** to one secondary row. State that its interval stays above 1 in about 54% of null runs, so it must not appear in any summary or family-facing text, and that Cochran's Q has almost no power here.
   - *Done:* it is row 8 of the secondary table, with these limits.
3. **Remove the per-patient table** (age, site, Huvos grade, sex) for the three overlapping patients, under the project's rule against per-patient tables. Keep the ID pairs and the match scores.
   - *Done.*
4. **Call the third pair a weaker match** (score 2.47 against a null maximum of 2.30; histotype differs), excluded conservatively.
   - *Done.*
5. **State that a Refuted result here** (about 10% likely under no effect) **would not overturn cycle 15.**
   - *Done:* under "Power" and in the fixed report wording.
6. **State that itcc0500 is among the 18,** so its coding moves the split from 10/8 to 9/9.
   - *Done:* under "Outcome".

Verdict rules, hypotheses, predictions and the exclusion of the three overlapping patients are unchanged.

## Predictions, recorded before the data

In `PREDICTIONS.md`:
- **P62:** H1 is supported in the 18 independent patients: odds ratio for poor response per SD of MYC RNA above 1, with the whole 95% interval above 1 (5%).
- **P63:** in the same 18 patients, the odds ratio per SD of MYC RNA is above 1, the same direction as cycle 15 (65%).

## Files for the run

- `tools/engine_cycle24_fetch.py`: downloads the four files into `data/engine/cycle24/raw/` and checks their sha256 against the values recorded when this plan was written.
- `tools/engine_cycle24_myc_rna_replication.py` (to be written after this commit):
  - reuses cycle 15's `gpl570_map`, `logistic`, `pool` and cycle 1's `read_matrix` and `gene_values` by import;
  - excludes itcc0486, itcc0078 and itcc0503 by sample ID;
  - writes `data/engine/cycle24/results.csv` and `summary.json`.
- Beside this file, committed with it:
  - `consultation.md`;
  - `power_sim.py`;
  - `probe_check.py`;
  - `array_qc.py`;
  - `identity_check.py`.

## Deviations

**2026-12-08 (run).** No departure from the analysis above. Details the plan left open, fixed in `tools/engine_cycle24_myc_rna_replication.py` before it was first run:
- **Annotation file:** cycle 15's `gpl570_map` is pointed at `data/engine/cycle24/raw/GPL570.annot.gz`, which is byte-identical to cycle 1's copy (same sha256).
- **Convergence check for the Firth fallback:** cycle 15's `logistic` does not report convergence, so the script checks that the likelihood's gradient is zero at the returned estimate. Every maximum-likelihood fit converged and no estimate came near separation, so the fallback was not used.
- **Cochran's Q (row 8):** computed between this cycle's estimate and cycle 15's fixed-effect pooled estimate (1 degree of freedom).
- **Rank-based scores (row 6):** the Blom normal scores are z-scored before the model, so the effect is per SD.
- **The fetch step** is also reachable as `python3 tools/engine_cycle24_myc_rna_replication.py fetch`, which runs `tools/engine_cycle24_fetch.py`. All four files matched the sha256 values recorded when the plan was written.

Also: `array_qc.py`, listed under "Files for the run" as committed with this plan, was left out of commit `8944af5`. It is added unchanged from the planning folder with the results. It reads only the expression table (no sample characteristics), so it could not have shown response; but git cannot show that it predates the run.

**2026-12-08 (after the independent check).** The report also gives the main result per doubling of MYC signal (1.27, 0.55–2.92), a descriptive rescale not named in this plan. The summary file stores the count of tumours whose Huvos grade and label disagree, not the sample ID. The cycle 24 script and outputs were first committed in `4885f39`, a work-in-progress commit whose message does not name them.
