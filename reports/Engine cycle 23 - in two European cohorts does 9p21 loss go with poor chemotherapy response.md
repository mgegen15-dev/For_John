# Engine cycle 23: in pre-chemotherapy biopsies from two European cohorts, processed together, does 9p21 (CDKN2A/MTAP) copy-number loss go with a poor response to chemotherapy before surgery?

*Run December 8, 2026. The twenty-third cycle of the For John research engine. Pre-registration: `research_notes/Engine/cycle-23-9p21-response/PREREGISTRATION.md`, committed at commit `67cdfeb` before any copy-number value was compared with response, with the second-model consultation in `consultation.md` and the processing thresholds in `thresholds_fixed_before_processing.txt` beside it. Script: `tools/engine_cycle23_9p21_response.py`. Results: `data/engine/cycle23/`. Research only; not about any patient's treatment.*

## Summary

Engine cycle 22 found that, in 50 Japanese patients, tumours with more 9p21 loss leaned towards a poor response to chemotherapy before surgery (2.56 per standard deviation of loss), just short of its pre-set rule. Its stated next step was a new pre-registered test in independent patients (Research Queue question 35). This cycle is that test: 66 patients from two European cohorts (Leiden and Munich), 31 of whom had a poor response (less than 90% of the tumour killed), with copy number measured on a biopsy taken before treatment. Both cohorts' raw array files were reprocessed through one pipeline, so the measure is the same in both.

- **Built-in check (a gate): passed.** Our 9p21 values matched the Leiden authors' own processed values closely (Spearman 0.96 across 32 arrays; MYC 0.98). The verdict was therefore not capped.
- **9p21 loss: inconclusive.**
  - Odds ratio for poor response 1.54 per within-cohort standard deviation of loss (95% CI 0.89–2.68; p = 0.12).
  - It points the same way as cycle 22, more weakly. Cycle 22's 2.56 lies just inside this interval, and so does no effect.
  - It is not refuted: a refutation needed the upper end to be below 1.5, and it is 2.68.
  - **The two cohorts disagree.** Munich alone: 3.68 (1.07–12.60). Leiden alone: 0.90 (0.43–1.87), no sign of a link. The pooled lean rests on Munich.
- **Outcome-free calibration: cycle 15's 9p21 RNA score tracks 9p21 copy number well** in the 29 Leiden patients with both (Spearman 0.68, 95% CI 0.38–0.85).
- **Predictions:** P60 (9p21 loss supported, given 25%) was wrong. P61 (the RNA score tracks copy number well, given 30%) was right.

**How to read the labels.** Every number here is **(our calculation)** from open data unless marked otherwise.

## What was tested

- **Data.**
  - **Leiden:** NCBI GEO GSE33153. 32 pre-chemotherapy biopsies of high-grade osteosarcoma, one per patient; 30 with a Huvos grade (13 poor, 17 good).
  - **Munich:** ArrayExpress E-MTAB-3034. 44 biopsies taken before treatment, one per patient; 36 with a response label (18 poor, 18 good). The labels use Salzer-Kuntschik grades: grades 4–6 (more than 10% viable tumour) are poor.
  - Both on Affymetrix SNP 6.0 arrays. All 76 tumour arrays were processed; the 10 without a response were used only for the reference and the frequencies.
- **Outcome:** poor response, meaning less than 90% of the tumour necrotic at surgery, as in cycles 15 and 22.
- **Processing.**
  - The standard SNP 6.0 tools could not be installed here, so the raw files were processed with a small pipeline written for this cycle (`tools/snp6_cel.py`, `tools/snp6cn.py`).
  - Each array was normalised to a fixed target; the reference for each marker was the median of the tumours in the same cohort.
  - Each tumour was re-centred on its own median, so 0 means the tumour's typical copy number. There is no estimate of tumour-cell content or absolute copy number.
  - The 9p21 value is the median of the 269 markers from the start of MTAP to the end of CDKN2A, ±100 kb, as in cycle 22. The 9p21 loss score is its negative.
- **Measure:** the loss score as a z-score **within each cohort**, so the effect is **per within-cohort standard deviation** of loss. One SD is 0.28 log2 units in Leiden and 0.29 in Munich. Cycle 22's SD, on another array type, was 0.63.
- **Effect:** odds ratio from a logistic model with a term for cohort. Every model converged, so the planned Firth fallback was not needed.
- **Verdict rule, fixed in advance:**
  - Supported: odds ratio above 1, whole 95% interval above 1.
  - Refuted: upper end below 1.5, and the same with the flat arrays (below) left out.
  - Inconclusive: anything else.
  - Capped at "Inconclusive" if the built-in check failed.
- **Power, stated in the plan:** "Supported" was likely only if the true effect were near 2 per SD or more. At 1.5 the chance was about 1 in 3, so "Inconclusive" was a likely result.

## Built-in checks (reported first)

**Check 1, a gate: our processing against the Leiden authors' own values.** For each Leiden array, our 9p21 and MYC values (before re-centring) were compared with the median of the authors' published values in the same window.

| Window | Arrays | Spearman | Gate (0.8 or more) |
|---|---|---|---|
| 9p21 region ±100 kb | 32 | 0.96 | **Passed** |
| MYC ±100 kb | 32 | 0.98 | Passed |

**Check 2: sex chromosomes.** Against a mostly male Leiden reference, the X chromosome should read higher in the arrays recorded as female.

| Leiden arrays | Number | Median X value (log2) |
|---|---|---|
| Recorded male | 25 | −0.03 |
| Recorded female | 4 | +0.46 (all 4 above every male array) |
| Not recorded | 3 | −0.09 |

Munich has no recorded sex and no published processed values, so it has no built-in validation beyond the same pipeline, its noise and its X and Y behaviour (median X −0.05, range −0.35 to +0.48).

**Array quality.** No array failed. Noise (DLRS) had a median of 0.22 in Leiden and 0.25 in Munich. One Munich array was noisy. Eight arrays were "flat", with almost no copy-number change anywhere (most likely few tumour cells, our inference): 1 in Leiden (no response recorded) and 7 in Munich (5 with a response).

## Outcome-free calibration (no outcome used)

How well do cycle 15's RNA stand-ins track the copy number they stood in for? Leiden patients with both this cycle's copy number and RNA (cycle 15's definitions). Spearman correlation with 95% CI.

| RNA measure against copy number | 29 patients (GSE33382) | 11 patients (GSE21257, as cycle 15 used them) |
|---|---|---|
| **9p21 RNA loss score against 9p21 loss** | **0.68 (0.38–0.85): tracks well** | 0.84 (0.38–0.97) |
| MYC RNA against MYC copy number | 0.49 (0.12–0.73): moderately | 0.37 (−0.31 to 0.80) |
| MTAP RNA against MTAP copy number | 0.52 (0.17–0.76) | 0.65 (0.02–0.91) |
| CDKN2A RNA against CDKN2A copy number | 0.63 (0.31–0.82) | 0.86 (0.46–0.97) |

So cycle 15's 9p21 RNA score was a fair stand-in for 9p21 copy number in these tumours. None of the 29 had a likely deep 9p21 deletion by cycle 22's cut-off, so this says nothing about how the RNA score behaves in such tumours.

## Results

![Poor response to chemotherapy before surgery: odds ratio per within-cohort standard deviation of 9p21 copy-number loss](../docs/figures/engine23_9p21_response.svg)

In the figure, the cycle 22 row shows its 95% interval; cycle 22's own rule used a 98.33% interval (0.98–6.71), under which it was inconclusive. Munich's interval runs past the right edge of the axis, to 12.60.

| Measure | Patients (poor) | Odds ratio per within-cohort SD | 95% CI | p | Verdict |
|---|---|---|---|---|---|
| **H1: 9p21 loss, two cohorts** | **66 (31)** | **1.54** | **0.89–2.68** | 0.12 | **Inconclusive** |
| For comparison: cycle 22, 9p21 loss, Japan | 50 (21) | 2.56 | 1.16–5.63 | 0.020 | Inconclusive (98.33% rule) |

- **Per halving of the 9p21 signal instead of per SD:** about 4.8 on Leiden's scale (95% CI 0.66–34.5) and 4.4 on Munich's (0.67–29.0). SNP 6.0 ratios are compressed, so a halving of the signal is a larger true change; this scale is not comparable with cycle 22's.
- **Not refuted:** the upper end, 2.68, is above 1.5, and so is the upper end without the flat arrays (2.55).

## Secondary analyses (not used for the verdict)

| # | Analysis | Patients (poor) | Odds ratio (95% CI) | p |
|---|---|---|---|---|
| 1 | MYC copy number, per within-cohort SD | 66 (31) | 1.16 (0.71–1.92) | 0.55 |
| 3 | 9p21 loss without the 11 Leiden patients also in GSE21257 (cycle 15) | 55 (26) | 1.44 (0.81–2.57) | 0.22 |
| 4 | Leiden alone | 30 (13) | 0.90 (0.43–1.87) | 0.77 |
| 4 | Munich alone | 36 (18) | 3.68 (1.07–12.60) | 0.038 |
| 4 | The two pooled by inverse variance (cycle 15's method) | 66 (31) | 1.30 (0.69–2.45) | 0.42 |
| 5 | Without the 5 flat arrays | 61 (31) | 1.45 (0.82–2.55) | 0.20 |
| 5 | Without the 1 noisy array | 65 (30) | 1.54 (0.89–2.67) | 0.13 |
| 6 | Rank-based normal scores | 66 (31) | 1.43 (0.86–2.39) | 0.17 |
| 7 | 9p21 region without the ±100 kb flanks | 66 (31) | 1.52 (0.88–2.64) | 0.13 |
| 7 | CDKN2A loss alone | 66 (31) | 1.44 (0.84–2.45) | 0.18 |
| 7 | MTAP loss alone | 66 (31) | 1.55 (0.89–2.70) | 0.12 |
| 7 | Focal CDKN2A loss (smallest 25-marker running median) | 66 (31) | 1.26 (0.76–2.09) | 0.38 |
| 8 | 9p21 loss adjusted for genome-wide copy-number spread | 66 (31) | 1.54 (0.89–2.68) | 0.12 |
| 8 | Genome-wide spread alone | 66 (31) | 1.03 (0.63–1.69) | 0.90 |

- **The cohorts differ (analysis 4).** I² was 73% (Cochran's Q 3.71, p = 0.054); the random-effects pooled estimate was 1.66 (0.42–6.54). With two cohorts this cannot be resolved. Leiden is the cohort whose processing could be checked against the authors' values.
- **The lean holds across measures but stays inconclusive.** Every 9p21 variant (analyses 3 and 5–8) gave 1.26–1.55, all with intervals including 1. The focal measure was weakest.
- **Meta-analysis with cycle 22 (analysis 2, descriptive).** 9p21 loss: 1.82 (1.16–2.86), I² 5%. MYC: 1.17 (0.81–1.71). This is not an independent test: cycle 22's result is what prompted this cycle, and one SD is not the same step on the two array types.
- **Binary calls (analysis 9).** With cycle 22's cut-offs, almost no tumour was called. 9p21 relative loss: 0 of 30 Leiden patients and 2 of 36 Munich patients, both poor responders (Fisher's p = 0.49). MYC amplification: 1 poor and 1 good responder. For the same reasons as in analysis 10, these cut-offs most likely under-call here (our inference).
- **Frequencies (analysis 10, all 76 arrays).** 9p21 relative loss: 0 of 32 in Leiden (0–11%) and 2 of 44 in Munich (5%, 1–15%), against 22% in cycle 22. CDKN2A relative loss: 0 of 32 and 3 of 44, against 48% in TARGET-OS. MYC amplification: 0 of 32 and 2 of 44, against 32% in TARGET-OS. These low shares most likely reflect how the values were made, not true rarity (our inference): ratios are compressed on this array, diluted by normal cells, and measured against a tumour-median reference, which the plan said would under-call common losses.
- **Flat arrays and response (analysis 11).** All 5 flat Munich arrays with a response came from good responders (0 of 5 poor, against 18 of 31; Fisher's p = 0.046). This was an uncorrected check for bias, not a test. Leaving them out changed the estimate little (analysis 5).
- **Noise floor (analysis 12).** Across the 7 flat Munich arrays, the 9p21 value varied with an SD of 0.05 log2 units, against 0.29 across the other Munich arrays (focal measure: 0.07 against 0.37). So most of the measure's spread is likely copy-number change rather than noise (our inference). Leiden had only one flat array.
- **An unplanned check.** Defining flat arrays against the normal controls instead (see Deviations) marks 8 patients' arrays flat instead of 5. Leaving those out gave 1.48 (0.82–2.66).

## What this means

- **For Research Queue question 35:** the independent test did not settle it.
  - The estimate points the same way as cycle 22, more weakly, and its interval includes both no effect and cycle 22's estimate.
  - The lean comes from Munich; Leiden showed none. Two cohorts disagreeing this much leaves the question open.
  - The question stays open. It needs a larger independent cohort with copy number at diagnosis and histologic response.
- **For 9p21 loss:** a link with poor response to chemotherapy is neither shown nor ruled out.
  - Of the three cohorts tested so far, two lean towards a poorer response with more loss (Japan 2.56 per SD, in cycle 22; Munich 3.68, a secondary analysis here) and one does not (Leiden 0.90). Neither pre-set test passed its rule.
  - The descriptive pool with cycle 22 (1.82) should not be read as confirmation, for the reasons given above.
  - As cycle 22 said, 9p21 loss is also the marker that MTAP-selected drug trials use. A link with poor response to standard chemotherapy, if it held, would not show that those drugs help.
- **For cycle 15:** in Leiden, on the RNA platform of one of cycle 15's three cohorts, its 9p21 RNA score tracked 9p21 copy number well (0.68). In that cohort its RNA result was therefore a reasonable, if indirect, test of the same idea. The RNA measures of cycle 15's other two cohorts were not checked, so this does not cover its pooled result (1.29 per SD) as a whole.
- **MYC copy number** was again inconclusive (1.16), as in cycle 22.
- **For families:** nothing here changes care. Response to chemotherapy is measured on the removed tumour and used by care teams; no gene test replaces it. A poor response is a sign of risk; it does not mean a different treatment would help.

## Limits

- 66 patients, 31 poor responders, in two cohorts that disagree. Moderate effects can be missed, as the plan's power estimate said.
- Copy number relative to the tumour's typical level, from a pipeline written here rather than the standard tools. There is no tumour-cell content or absolute copy-number estimate, and SNP 6.0 ratios are compressed, so true changes are understated.
- The pipeline was checked against the authors' values in Leiden only. Munich has no such check; its arrays were checked only for noise and the behaviour of X and Y.
- Eight arrays were flat, most likely from biopsies with few tumour cells (our inference). In Munich, the 5 with a response all came from good responders, which could bias the comparison either way.
- 11 of the 30 Leiden patients with a response were in GSE21257, so their 9p21 RNA was already seen against response in cycle 15. Leaving them out gave a similar estimate (1.44).
- The Munich paper's abstract names CDKN2A as possibly prognostic in this cohort (paper, abstract only), so 9p21 was not an unexamined gene there, though neither abstract reports copy number against chemotherapy response. The full texts were not read.
- The model has a term for cohort only. Age, sex, site and treatment details were not adjusted for.

## Predictions

- **P60: wrong.** 9p21 loss was not supported: 1.54 per within-cohort SD (95% CI 0.89–2.68), inconclusive, with the built-in check passed. Given 25%.
- **P61: right.** In the 29 Leiden patients with both measures, cycle 15's 9p21 RNA loss score tracked 9p21 copy-number loss well: Spearman 0.68 (95% CI 0.38–0.85). Given 30%.

## Deviations

None that affects the verdict. Details the plan left open, and two descriptive additions, are recorded in the plan's Deviations section:
- **Noise (DLRS)** was computed in genome order within each chromosome, as the thresholds file says. The feasibility figures had been computed in array order, so the values here are lower (0.18–0.40). Both rules (failure above 0.80; noisy above 1.5 times the cohort median) were applied unchanged.
- **Flat arrays.** The plan's per-cohort reference was used, under a rule written into the script before processing finished and without reference to response: keep it unless it misclassified one of the five arrays whose status the feasibility run had fixed. It did not. Against a tumour-median reference, a nearly normal array shows the mirror image of its cohort's common changes, so flat arrays read 0.07–0.08 rather than 0.03–0.04, close to the 0.08 cut-off. The version against the normal controls is reported as an unplanned check. The verdict does not depend on this choice.
- **Calibration probes** for GSE33382 were chosen by cycle 1's rule over the 84 tumour biopsies; they are the same probes cycle 15 used.
- **Cochran's Q** is reported beside the planned I².

## Re-running

- `python3 tools/engine_cycle23_9p21_response.py fetch` downloads the small files (annotations, the SNP 6.0 library file, marker positions and the Leiden authors' values in the check windows; about 90 MB) into `data/engine/cycle23/raw/` (not in git), and checks each against its SHA-256 in `tools/engine_cycle23_manifest.json`.
- The outcome-free calibration also needs three of cycle 1's downloads in `data/engine/cycle01/raw/` (`GSE33382_series_matrix.txt.gz`, `GSE21257_series_matrix.txt.gz`, `GPL10295.platform.txt`, from NCBI GEO; checksums in `data/raw_checksums.txt`), and cycle 22's committed `summary.json`. Without them the script stops after processing the arrays; with `--keep-signal` a second run resumes from the kept signal files.
- `python3 tools/engine_cycle23_9p21_response.py` then downloads the 79 raw array files (4.2 GB) one by one to `/dev/shm/c23` (a RAM disk; `--dest` to change), checks each, reduces it to its marker signal and deletes it. It runs the analysis and deletes the signal files at the end. It takes between about 15 minutes and an hour, depending on the connection; almost all of it is downloading the Munich files.
- Outputs: `data/engine/cycle23/results.csv`, `data/engine/cycle23/summary.json` and `docs/figures/engine23_9p21_response.svg`. They hold aggregate results only; no per-patient copy-number table is kept.
- The planning scripts (`power_sim.py`, `annotations_count.py`) are next to the plan.

## Data sources and credit

- **NCBI GEO GSE33153:** SNP 6.0 arrays of pre-chemotherapy osteosarcoma biopsies, Leiden University Medical Center. Paper: "Identification of osteosarcoma driver genes by integrative analysis of copy number and gene expression data", *Genes Chromosomes Cancer* 2012 (PubMed 22454324).
- **ArrayExpress E-MTAB-3034:** SNP 6.0 arrays of pre-treatment osteosarcoma biopsies, Munich. Paper: "Genomic heterogeneity of osteosarcoma – shift from single candidates to functional modules", *PLoS One* 2015 (PubMed 25848766).
- **NCBI GEO GSE22984:** three normal control arrays, used only for the normalisation target.
- **ArrayExpress A-AFFY-142 and NCBI GEO GPL6801:** the SNP 6.0 library file and marker positions (GRCh37).
- **NCBI GEO GSE33382 and GSE21257:** Leiden RNA, used only for the outcome-free calibration.
- **Cycle 22's results:** `data/engine/cycle22/summary.json` (our calculation). **TARGET-OS frequencies:** `reports/Copy-number changes and the kinase-pill biomarker.md`.

## Change log

- 2026-12-08: cycle run and reported. H1 (9p21 loss, 66 patients in two cohorts) inconclusive: 1.54 per within-cohort SD (95% CI 0.89–2.68). Built-in check 1 (the gate) passed: Spearman 0.96. Calibration: cycle 15's 9p21 RNA score tracks 9p21 copy number well (0.68). P60 wrong, P61 right. No deviation affecting the verdict.
- 2026-12-08: after an independent check by a different frontier AI model (`research_notes/Audit/audit_T_cycle_23_2026-12-08.md`), two upper limits corrected in the last digit (Leiden alone 1.88 to 1.87; without the flat arrays 2.56 to 2.55), the timing of the flat-array rule restated, and wording tightened on cycle 15, the call frequencies, the flat Munich arrays and re-running. No result, verdict or prediction score changed.
