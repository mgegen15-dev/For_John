# Engine cycle 22: in biopsies taken before chemotherapy, does MYC copy-number gain, measured directly, go with a poor response to chemotherapy before surgery?

*Pre-registered December 7, 2026. Before this file was committed, only the following was read:*
- *GEO GSE154540, file `GSE154540_series_matrix.txt.gz`: the sample header lines. These were the sample titles and descriptions, from which the response labels were counted (29 good, 21 poor, 50 distinct patient IDs). Also read: the treatment and response text, the reference sample (normal placenta) and the processing text. The definition of the data values was read from one sample's GEO record (GSM4673117).*
- *The array's probe table (GEO GPL5477): probe positions and gene names.*
- *Outcome-blind checks of the copy-number table, made by a script that never loaded the response labels:*
  - *missing values, each sample's centre and each sample's noise;*
  - *the spread across all 50 tumours of the MYC, CCNE1, CDKN2A, MTAP and 9p21-region values, including how many tumours pass each threshold below.*
  - *No copy-number value has been compared with response, in a table, a plot or a test.*
- *The abstract (not the full text) of the dataset's paper, PMID 34036394. It reports that gain of 12q14.1 (CDK4) was more frequent in poor responders (5 of 21 against 0 of 29). It names no result for MYC, CCNE1 or 9p21. The full text has not been read and must not be read before the run, because it may report these regions by response.*
- *For the overlap check: the sample header of GSE14827 (used in cycle 15) was re-read.*

*The gain and loss thresholds were written down before any gene-level value was computed. The gene window was set to ±100 kb after the outcome-blind check (see "Measures"). This file is committed to git before the analysis; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

## Why this question

Engine cycle 15 (`research_notes/Engine/cycle-15-chemo-response/PREREGISTRATION.md`; `reports/Engine cycle 15 - do tumours with MYC gain respond worse to chemotherapy.md`) found that tumours with more MYC RNA responded worse to chemotherapy before surgery:
- odds ratio 1.58 per standard deviation (95% CI 1.05–2.40), pooled over 109 patients in three cohorts;
- verdict "Supported" under its rule, the engine's first;
- prediction P43 was right.

That report gave three reasons to doubt the result:
- **RNA stood in for copy number.** In TARGET-OS, MYC copy number and MYC RNA correlate only moderately (Spearman 0.41; `reports/Copy-number changes and the kinase-pill biomarker.md`).
- **No correction for three tests.** With one, the MYC result would not have passed.
- **The lower end of the interval sat just above 1.**

Its stated next step was to test MYC copy number, not RNA, against histologic response. GSE154540 does exactly that: array copy number from biopsies taken before chemotherapy, with response recorded (`research_notes/Data sources/open_human_data_scan_2026-12-03.md`, ranked first).

As in cycle 15, CCNE1 gain and 9p21 (CDKN2A/MTAP) loss are tested too. Both point to drugs in trials (cycles 3–7). This time a correction for three tests is fixed in advance.

## Data

**Source.** NCBI GEO GSE154540, from Chiba Cancer Center, Japan (Iwata et al., *Oncology Reports* 2021, PMID 34036394).
- **Patients:** 50 children and adolescents with high-grade osteosarcoma (paper, abstract only).
- **Samples:** one biopsy each, taken before any treatment.
- **Array:** Agilent Human Genome CGH 4x44K (GPL5477), comparing tumour DNA (Cy3) with normal placenta DNA (Cy5).
- **File used:** `GSE154540_series_matrix.txt.gz`, the processed data.
  - One value per probe and tumour: "normalized log2 ratio (Cy3/Cy5) representing test/reference", after Agilent Feature Extraction background subtraction and LOWESS normalisation.
  - 43,072 probes, all with a genome position (hg19/GRCh37) in the GPL5477 table, and no missing values.
- **Not used:** the raw per-sample files (`GSE154540_RAW.tar`, 441 MB).

**Treatment** (GEO sample record).
- All patients received MAP chemotherapy before surgery: methotrexate, doxorubicin and cisplatin.
- Ifosfamide was added if imaging showed the tumour growing.
- Response was graded on the resected tumour.

**Outcome:** poor response, coded 1. The definitions:
- "Poor" means less than 90% of the tumour was necrotic; "good" means 90% or more.
- This matches cycle 15's cut-off (Huvos 1–2 against 3–4).
- Read from the suffix of each `!Sample_title` ("…_good" / "…_poor") and checked against `!Sample_description`. The two agree for all 50 samples.
- **Counts:** 50 patients, 21 poor, 29 good, matching the open-data scan. No patient is excluded.

**Overlap with cohorts already used.** None found.
- Every sample is labelled `chOS-<number>` (chOS-3 to chOS-108), from one hospital, Chiba Cancer Center.
- **GSE14827 (cycle 15)** is the only other Japanese cohort the engine has used. It comes from a different institution, the National Cancer Center Research Institute in Tokyo, and uses different IDs (OSR07–OSR50 and OS-K01–OS-K15). Because the ID schemes differ, overlap cannot be ruled out by ID, but nothing suggests any.
- **GSE21257 and GSE33153** (Leiden L-IDs and Rizzoli IOR-IDs), **GSE87437** (Rizzoli, itcc IDs), **TARGET-OS** (US, TARGET-40-*) and **GSE289059** (Italian ISG/OS2) are from other countries.
- No repository file other than the data scan mentions GSE154540.
- **This is therefore a new, independent cohort for cycle 15's question.**

## Measures

**Accounting for ploidy.** The array gives only ratios, not absolute copy numbers. So ploidy (the tumour's average copy number) cannot be estimated directly: there are no allele frequencies and no purity estimate. However, the same amount of tumour and reference DNA is hybridised, and the ratios are normalised. A log2 ratio of 0 therefore marks the tumour's own typical copy number, not "two copies". To make this exact for every tumour:
- **Re-centring.** Each tumour's values are re-centred by subtracting that tumour's median over all autosomal probes (41,099). The X and Y chromosomes are left out, because the sex of the reference placenta is not recorded.
- Before re-centring, sample medians ranged from −0.16 to 0.51 (outcome-blind check), so the step matters for a few tumours.
- A re-centred log2 ratio of +1 then means about twice the tumour's typical copy number. That is the project's main amplification call (copy number at least 2 × ploidy; `tools/copy_number_map.py`).
- The project already treats a whole-genome log2 ratio of 1 as equivalent to that call (`stage_wgs` in `tools/copy_number_map.py`; VEGFA calls agreed in 24 of 24 patients).

**Gene-level value.**
- The median re-centred log2 ratio of the probes whose midpoint lies within the gene ±100 kb.
- **Coordinates:** GRCh37, from the NCBI Gene annotation RS_2024_09.
- **Why ±100 kb:** the array has only 3 or 4 probes inside each gene, and the median probe spacing on chromosomes 8 and 9 is about 44 kb, so a window is needed. The outcome-blind check showed that a ±500 kb window dilutes focal 9p21 deletions: 2 tumours at −1.0 or below, against 6 with ±100 kb. MYC and CCNE1 values were nearly identical in the two windows. ±500 kb is reported as a sensitivity analysis.

| Measure | Region (GRCh37) | Probes in window |
|---|---|---|
| MYC | chr8:128,747,680–128,755,197 | 5 |
| CCNE1 | chr19:30,302,898–30,315,219 | 5 |
| 9p21 region (MTAP start to CDKN2A end) | chr9:21,802,635–21,995,323 | 12 |
| CDKN2A alone (secondary) | chr9:21,967,751–21,995,323 | 8 |
| MTAP alone (secondary) | chr9:21,802,635–21,941,114 | 12 |
| CDK4 (built-in check) | chr12:58,141,510–58,146,093 | 19 |

**Hypotheses.** All three use a continuous measure as the primary test.
- **H1 (main):** MYC copy number. Higher means a poorer response.
- **H2:** CCNE1 copy number. Higher means a poorer response.
- **H3:** 9p21 loss score, the negative of the 9p21 region value. Higher means more loss and a poorer response.
  - **Departure from cycle 15:** H3 is one region measure, not the average of two genes' z-scores. CDKN2A and MTAP lie within 200 kb of each other and are lost together on a copy-number array. One measure also avoids the scaling error recorded in cycle 15's Deviations.
  - CDKN2A alone and MTAP alone are reported as secondary analyses.

**Scaling, stated explicitly.** Every measure, the 9p21 loss score included, is converted to a z-score across the 50 tumours before fitting: subtract the mean, then divide by the standard deviation (n − 1). Each effect is therefore per one standard deviation of that measure. No averages of z-scores are used. Each measure's SD in log2 units is reported, so results can also be read per doubling.

**Why continuous is primary and binary is secondary.**
- **Few tumours pass the 2× call.** The outcome-blind check found MYC at 2× or more in 7 of 50 tumours. With so few, a binary test has almost no power: 80% power would need an odds ratio of about 14.
- **Array ratios understate true copy-number change.** Two-colour arrays compress ratios, and normal cells in a biopsy dilute them (general knowledge). A fixed cut-off on uncorrected ratios is therefore less reliable than the ordering of tumours.
- **Binary calls are reported as secondary analyses.** They use the project's definitions:
  - **Amplification (main call):** re-centred log2 ratio ≥ 1.0, i.e. at least 2 × the tumour's typical copy number.
  - **Gain (lenient):** ≥ 0.585, i.e. at least 1.5 ×.
  - **Relative loss** (9p21, CDKN2A, MTAP): < −0.621, i.e. less than 0.65 ×.
  - **Likely deep deletion** (descriptive only): ≤ −1.0, i.e. half the typical copy number or less. Read through compression and normal-cell contamination, a value this low usually needs loss of both copies in most tumour cells (our inference).

## Effect and model

- **Effect:** the odds ratio for poor response per standard deviation, from an unadjusted logistic model fitted by maximum likelihood, as in cycle 15.
- **Intervals:** Wald intervals, reported at 98.33% for the verdicts and at 95% for comparison with cycle 15.
- **Cohorts:** one cohort only, so nothing is pooled.
- **Cycle 15 is not combined with this result,** because RNA and copy number are different measures. Cycle 15's estimate (1.58) is shown alongside for comparison.

## Built-in check (reported first; not a gate)

The paper's abstract reports 12q14.1 (CDK4) gain in 5 of 21 poor responders and 0 of 29 good responders. This check asks whether our processing reads the copy number and the labels the way the authors did. It is not independent evidence, because it comes from the same data.

- **Expected:** CDK4 gain at the lenient call (≥ 0.585) is more frequent in poor than in good responders, with Fisher's exact p below 0.05.
- **If not,** the report says that our processing may not match the authors', and labels all gene results accordingly.
- The main 2× call and the continuous odds ratio for CDK4 are also reported.

## Verdict rules, fixed now (H1, H2 and H3 each)

**Multiple testing.** Three hypotheses are tested, so each verdict uses a Bonferroni-adjusted interval: 98.33% two-sided, the same as α = 0.05/3, with z = 2.394. This applies to every verdict.

| Verdict | Rule |
|---|---|
| **Supported** | odds ratio above 1, with the whole 98.33% interval above 1 |
| **Refuted** | the upper end of the 98.33% interval is below 1.5 (an odds ratio of 1.5 per SD or more is ruled out) |
| **Inconclusive** | anything else |

These are cycle 15's thresholds; only the interval is widened for three tests.

**Power, stated before looking.**
- **Sample:** 50 patients, 21 poor responders. This is a small test and will most likely end "Inconclusive".
- **Simulated power** for one standard-normal measure: 4,000 seeded runs, a Wald interval, with the event rate as here (`power_sim.py` in the planning folder).

| True odds ratio per SD | Power, 98.33% rule (verdicts) | Power, 95% interval |
|---|---|---|
| 1.3 | 4% | 13% |
| 1.58 (cycle 15's MYC RNA estimate) | 14% | 31% |
| 2.0 | 35% | 58% |
| 2.5 | 59% | 80% |
| 3.2 | 80% | 93% |

- **Skew lowers power further.** With a skewed measure (a few high-level amplifications), power at 1.58 falls to about 8%.
- **"Refuted" is out of reach for moderate effects.** The standard error of the log odds ratio is about 0.29, so the 98.33% interval spans about two-fold either side of the estimate. Its upper end falls below 1.5 only if the estimate is below about 0.75, which means a clear effect in the opposite direction.
- **What each verdict can mean:**
  - **Inconclusive:** the expected result. It means only that this cohort is too small to decide.
  - **Supported:** needs an effect of about 2 per SD or more, which would be surprising.

## Secondary analyses (reported, not used for the verdicts)

1. 95% intervals for H1–H3, for comparison with cycle 15, with a note of whether 1.58 lies inside the MYC interval.
2. Binary calls against response: amplification (≥ 1.0), lenient gain (≥ 0.585), 9p21 relative loss (< −0.621) and likely deep deletion (≤ −1.0). Each is reported as a 2 × 2 table, with Fisher's exact two-sided p and the conditional maximum-likelihood odds ratio with exact 95% CI.
3. The ±500 kb window (MYC 8 probes, CCNE1 17, 9p21 region 23).
4. The 7 arrays with high probe-to-probe noise left out. The noise measure is the derivative log-ratio spread, the robust SD of differences between neighbouring autosomal probes divided by √2; these 7 are above 0.30.
5. A rank-based version. Each measure is converted to normal scores by rank (inverse-normal transform), then per SD. This checks that a few high-level amplifications do not drive the result.
6. Each model adjusted for genome-wide copy-number spread: the median absolute deviation of each tumour's re-centred autosomal log2 ratios. This asks whether a link reflects copy-number change in general rather than the gene.
7. CDKN2A alone and MTAP alone, per SD of loss.
8. No re-centring: the GEO values as given.
9. **Frequencies at diagnosis**, with Wilson 95% CIs, against TARGET-OS:
   - MYC 32.1% at 2×;
   - CCNE1 18.5% at 2×;
   - CDKN2A relative loss 48.1%;
   - CDKN2A deep deletion 13.6% (`reports/Copy-number changes and the kinase-pill biomarker.md`).

## Predictions, recorded before the data

In `PREDICTIONS.md`:
- **P58:** H1 (MYC copy number) is supported under the 98.33% rule (10%).
- **P59:** the MYC copy-number odds ratio per SD is above 1, pointing the same way as cycle 15 (60%).

## Deviations

**2026-12-07 (run).** No departure from the analysis above. Three details the plan left open were fixed in `tools/engine_cycle22_copy_number_response.py` before it was first run:
- **Noisy arrays left out (secondary 4):** each measure is re-standardised across the 43 remaining tumours, so the effect stays per SD.
- **Rank-based version (secondary 5):** normal scores use Blom's offset, (rank − 3/8)/(n + 1/4), with average ranks for ties.
- **Genome-wide spread (secondary 6):** the spread is z-scored before it enters the model; this does not change the gene's odds ratio.

Also: `power_sim.py`, `qc_outcome_blind.py` and `thresholds_fixed_before_distributions.txt` from the planning folder are copied unchanged next to this file, so the plan's references to them can be checked. The full text of PMID 34036394 could not be read after the run either (the publisher's site was blocked from the analysis session), so the comparison with the paper rests on its abstract.

**2026-12-07 (after an independent check).** The three planning files next to this plan (`power_sim.py`, `qc_outcome_blind.py`, `thresholds_fixed_before_distributions.txt`) were first committed with the results, so git cannot show they predate the run. The thresholds file records that the gene window was set at ±250 kb, then ±500 kb, then ±100 kb, each change made from outcome-blind distributions only, before any copy-number value was compared with response.
