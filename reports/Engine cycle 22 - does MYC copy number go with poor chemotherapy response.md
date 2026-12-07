# Engine cycle 22: in biopsies taken before chemotherapy, does MYC copy-number gain, measured directly, go with a poor response to chemotherapy before surgery?

*Run December 7, 2026. The twenty-second cycle of the For John research engine. Pre-registration: `research_notes/Engine/cycle-22-copy-number-response/PREREGISTRATION.md`, committed at commit `81e6976` before any copy-number value was compared with response. Script: `tools/engine_cycle22_copy_number_response.py`. Results: `data/engine/cycle22/`. Research only; not about any patient's treatment.*

## Summary

Engine cycle 15 found that tumours with more MYC RNA responded worse to chemotherapy before surgery (odds ratio 1.58 per standard deviation, 95% CI 1.05–2.40), and said the right next test was MYC copy number itself. This cycle runs that test in a new cohort: 50 children and adolescents from one Japanese hospital, with copy number measured on a biopsy taken before any treatment, 21 of whom had a poor response (less than 90% of the tumour killed). CCNE1 gain and 9p21 loss were tested alongside, as in cycle 15. This time the plan fixed a correction for three tests: each verdict uses a 98.33% interval.

- **MYC copy number: inconclusive.**
  - Odds ratio for poor response 1.19 per standard deviation (98.33% CI 0.59–2.37; 95% CI 0.67–2.09; p = 0.56).
  - It points the same way as cycle 15, more weakly. Cycle 15's 1.58 lies inside this interval, so the two do not disagree; this cohort is too small to tell them apart.
  - Cycle 15's MYC result is therefore still unreplicated.
- **CCNE1 copy number: inconclusive,** 0.86 (0.42–1.77). No sign of a link, which fits cycle 15's refuted result, but 50 patients cannot rule out an effect on their own.
- **9p21 loss (the MTAP–CDKN2A region): inconclusive, by a small margin.**
  - 2.56 per standard deviation of loss (98.33% CI 0.98–6.71; 95% CI 1.16–5.63; p = 0.020).
  - This was the strongest of the three and points the same way as cycle 15's 9p21 RNA score (1.29 per SD). Without the correction for three tests it would have passed; with it, the lower end falls just below 1.
  - In every sensitivity analysis it stayed between 2.0 and 3.1 per SD, with the 95% interval above 1. But it comes from one cohort. It is a question for a new pre-registered test, not a finding.
- **Built-in check: passed.** CDK4 gain was found in 4 of 21 poor responders and 0 of 29 good responders (Fisher's p = 0.026). The dataset's paper reports 5 of 21 against 0 of 29 (paper, abstract only), so our processing reads the copy number and the response labels close to the way the authors did.
- **Predictions:** P58 (MYC supported, given 10%) was wrong. P59 (the MYC odds ratio above 1, given 60%) was right.

**How to read the labels.** Every number here is **(our calculation)** from open data unless marked otherwise.

## What was tested

- **Data:** NCBI GEO GSE154540, from Chiba Cancer Center, Japan.
  - 50 patients with high-grade osteosarcoma, one biopsy each, taken before any treatment (paper, abstract only).
  - Agilent 4x44K array comparative genomic hybridisation: tumour DNA against normal placenta DNA, as normalised log2 ratios. 43,072 probes, no missing values.
  - All patients received MAP chemotherapy (methotrexate, doxorubicin, cisplatin) before surgery, with ifosfamide added if the tumour grew on imaging.
  - No overlap with cohorts the engine has used was found; overlap with GSE14827 cannot be checked by ID.
- **Outcome:** poor response, meaning less than 90% of the tumour necrotic at surgery (21 poor, 29 good). The labels in the sample titles and descriptions agree for all 50.
- **Measures:**
  - Each tumour was re-centred on its own median over the autosomes, so 0 means the tumour's typical copy number and +1 about twice it.
  - The gene value is the median of the probes within the gene ±100 kb: MYC 5 probes, CCNE1 5, the 9p21 region (MTAP start to CDKN2A end) 12.
  - H1: MYC copy number. H2: CCNE1 copy number. H3: 9p21 loss, the negative of the 9p21 region value.
  - Each measure was converted to a z-score across the 50 tumours, so every effect is **per standard deviation** of that measure. One SD is 0.45 log2 units for MYC, 1.00 for CCNE1 and 0.63 for 9p21 loss.
- **Effect:** odds ratio for poor response from an unadjusted logistic model (cycle 15's code).
- **Verdict rules, fixed in advance** (98.33% interval, Bonferroni for three tests):
  - Supported: odds ratio above 1, whole interval above 1.
  - Refuted: upper end below 1.5.
  - Inconclusive: anything else.
- **Power, stated in the plan:** with 50 patients, the chance of "Supported" was 14% if the true effect were cycle 15's 1.58, and 35% at 2.0. "Inconclusive" was the expected result.

## Built-in check (reported first; not a gate)

The paper's abstract reports gain of 12q14.1 (CDK4) in 5 of 21 poor responders and 0 of 29 good responders (paper, abstract only). We asked whether our processing finds the same pattern.

| CDK4 measure | Poor responders with it | Good responders with it | Result |
|---|---|---|---|
| Lenient gain (≥ 0.585, at least 1.5 times typical) | 4 of 21 | 0 of 29 | Fisher's p = 0.026. **Passed** |
| Amplification (≥ 1.0, at least 2 times) | 4 of 21 | 0 of 29 | the same 4 tumours |
| Per standard deviation | | | 6.83 (98.33% CI 0.31–149; 95% CI 0.55–85), driven by these 4 tumours |

We find one fewer gained tumour than the paper. The paper may define a gain differently or use the raw array files; we used the processed values. The check is not independent evidence, because it uses the same data.

## Results

![Poor response to chemotherapy before surgery: odds ratio per standard deviation of each copy-number measure; loss measures per SD of loss](../docs/figures/engine22_copy_number_response.svg)

| Measure | Odds ratio per SD | 98.33% CI (verdict) | 95% CI | p | Verdict |
|---|---|---|---|---|---|
| **H1: MYC copy number** | **1.19** | **0.59–2.37** | 0.67–2.09 | 0.56 | **Inconclusive** |
| **H2: CCNE1 copy number** | **0.86** | **0.42–1.77** | 0.48–1.55 | 0.62 | **Inconclusive** |
| **H3: 9p21 loss** | **2.56** | **0.98–6.71** | 1.16–5.63 | 0.020 | **Inconclusive** |
| For comparison: cycle 15, MYC RNA, three cohorts | 1.58 | | 1.05–2.40 | 0.03 | Supported (95% rule) |

- **Per doubling instead of per SD:** MYC 1.46 per doubling of copy number (98.33% CI 0.32–6.72). For 9p21, 4.43 per halving (0.96–20.4). These are the same results on another scale.
- **CCNE1 was not refuted:** the upper end, 1.77, is above the 1.5 needed.

## Secondary analyses (not used for the verdicts)

**Binary calls.** Share of each group with a poor response; conditional odds ratio with exact 95% CI, and Fisher's exact p. Uncorrected for the number of calls.

| Call | Poor response, with the change | Poor response, without | Odds ratio (95% CI) | p |
|---|---|---|---|---|
| MYC amplification (≥ 2 times typical) | 3 of 7 | 18 of 43 | 1.04 (0.14–7.00) | 1.00 |
| MYC lenient gain (≥ 1.5 times) | 6 of 16 | 15 of 34 | 0.76 (0.18–2.98) | 0.76 |
| CCNE1 amplification | 4 of 9 | 17 of 41 | 1.13 (0.19–6.13) | 1.00 |
| CCNE1 lenient gain | 7 of 14 | 14 of 36 | 1.56 (0.38–6.52) | 0.53 |
| 9p21 region relative loss (< 0.65 times) | 9 of 11 | 12 of 39 | 9.62 (1.65–105) | 0.004 |
| 9p21 region likely deep deletion (≤ 0.5 times) | 5 of 6 | 16 of 44 | 8.39 (0.84–428) | 0.070 |
| CDKN2A relative loss | 7 of 10 | 14 of 40 | 4.20 (0.80–29.2) | 0.073 |
| CDKN2A likely deep deletion | 6 of 8 | 15 of 42 | 5.21 (0.80–59.1) | 0.056 |

MTAP alone uses the same 12 probes as the 9p21 region at ±100 kb, so its results are identical to the 9p21 region's.

**Sensitivity analyses,** odds ratio per SD (98.33% CI):

| Analysis | MYC | CCNE1 | 9p21 loss |
|---|---|---|---|
| Main analysis | 1.19 (0.59–2.37) | 0.86 (0.42–1.77) | 2.56 (0.98–6.71) |
| ±500 kb window | 1.17 (0.59–2.35) | 0.78 (0.37–1.65) | 2.56 (0.86–7.62) |
| 7 noisiest arrays left out (43 patients, 18 poor) | 1.25 (0.59–2.64) | 1.00 (0.47–2.11) | 3.09 (0.995–9.61) |
| Rank-based normal scores | 1.50 (0.72–3.11) | 0.80 (0.39–1.61) | 2.04 (0.92–4.54) |
| Adjusted for genome-wide copy-number spread | 1.35 (0.64–2.84) | 0.91 (0.44–1.89) | 2.69 (0.95–7.63) |
| GEO values without re-centring | 1.09 (0.54–2.17) | 0.84 (0.41–1.72) | 2.66 (1.01–7.01) |

- **CDKN2A alone** (8 probes): 2.61 per SD of loss (98.33% CI 0.99–6.85; 95% CI 1.18–5.75).
- **Genome-wide copy-number spread alone:** 0.65 per SD (98.33% CI 0.31–1.35). Tumours with more copy-number change overall did not respond worse, so the 9p21 lean is not explained by general genome disorder.
- **The rank-based MYC estimate (1.50) is higher than the main one (1.19).** The tumours with the highest MYC values responded poorly no more often than the rest (3 of the 7 amplified, against 18 of 43). The main model weighs those extreme values more, which is likely why its estimate is lower (our inference).

**Frequencies at diagnosis,** against TARGET-OS from this project's copy-number report:

| Change | This cohort (Wilson 95% CI) | TARGET-OS |
|---|---|---|
| MYC amplification (≥ 2 times) | 7 of 50, 14% (7–26%) | 32.1% |
| CCNE1 amplification | 9 of 50, 18% (10–31%) | 18.5% |
| CDKN2A relative loss | 10 of 50, 20% (11–33%) | 48.1% |
| CDKN2A likely deep deletion | 8 of 50, 16% (8–29%) | 13.6% |

MYC amplification and CDKN2A relative loss look rarer here than in TARGET-OS. That is expected: array ratios are compressed and diluted by normal cells, so fixed cut-offs call fewer changes. It is one reason the continuous measure was the main test.

## What this means

- **MYC.** The direct test of copy number neither confirms nor contradicts cycle 15.
  - The estimate points the same way, more weakly, and its interval includes both no effect and cycle 15's estimate.
  - With 50 patients this test had about a one-in-seven chance of a clear result even if cycle 15's effect were real, as the plan said in advance.
  - Cycle 15's MYC result stays where it was: one modest RNA result, uncorrected for three tests, not yet replicated. A cohort several times larger, with copy number and response, is still needed.
- **CCNE1.** Neither cohort suggests that CCNE1 gain marks a poor response to standard chemotherapy. This keeps the CCNE1-drug question (cycles 6, 7 and 10) separate from the question of who responds to standard treatment.
- **9p21 loss.** This is the result to watch, and also the one most easily over-read.
  - It was a planned test, not a search, and it points the same way as cycle 15's RNA score in different patients.
  - But it missed the pre-set rule, it comes from one hospital's 50 patients, and the striking binary result (9 of 11 with loss responding poorly) is a secondary, uncorrected analysis with a very wide interval.
  - The fair next step is a new pre-registered test in an independent cohort with 9p21 copy number and histologic response. It is added to the Research Queue.
  - Loss of 9p21 (CDKN2A and MTAP) is also the marker that the MTAP-selected drug trials in cycles 4 and 5 use. A link between 9p21 loss and poor response to standard chemotherapy, if it held, would not show that those drugs help.
- **For families:** nothing here changes care. Response to chemotherapy is already measured on the removed tumour and used by care teams; no gene test replaces it. A poor response is a sign of risk; it does not mean a different treatment would help.

## Limits

- 50 patients from one hospital, 21 poor responders. Moderate effects can be missed, as the plan's power estimate said.
- Array ratios, not absolute copy numbers. There is no purity or ploidy estimate, so true copy-number changes are understated. MYC has only 5 probes in its window.
- The dataset records no age, sex, tumour site, Huvos grade or survival, so nothing could be adjusted for.
- Spreads of these measures across all 50 tumours were seen before the plan, without response. That led to the choice of the ±100 kb window, as the plan disclosed; ±500 kb gave the same conclusions.
- The built-in check uses the same data and a finding the authors reported, so it tests our processing, not the biology.
- The full text of the dataset's paper (PMID 34036394) could not be read in this session, after the run either, so the comparison rests on its abstract.
- Whether the gene changes in these tumours overlap one another (for example 9p21 loss with CDK4 gain) was not examined.

## Predictions

- **P58: wrong.** MYC copy number was not supported under the 98.33% rule: 1.19 per SD (0.59–2.37). Given 10%.
- **P59: right.** The odds ratio was above 1 (1.19), the same direction as cycle 15. Given 60%.

## Deviations

None in the analysis. Three details the plan left open (re-standardising after leaving out noisy arrays, Blom's offset for the rank-based scores, and z-scoring the genome-wide spread) were fixed in the script before it was first run, and are recorded in the plan's Deviations section.

## Re-running

- `python3 tools/engine_cycle22_copy_number_response.py fetch` downloads the GSE154540 series matrix and the GPL5477 platform table into `data/engine/cycle22/raw/` (about 19 MB, not in git) and checks their SHA-256 against the copies the plan was written from.
- `python3 tools/engine_cycle22_copy_number_response.py` runs the analysis in seconds.
- Outputs: `data/engine/cycle22/results.csv`, `data/engine/cycle22/summary.json` and `docs/figures/engine22_copy_number_response.svg`. They hold aggregate results only.
- The planning scripts (`power_sim.py`, `qc_outcome_blind.py`) are next to the plan.

## Data sources and credit

- **NCBI GEO GSE154540:** array copy number from pre-chemotherapy osteosarcoma biopsies, Chiba Cancer Center Research Institute and Division of Orthopedic Surgery, Chiba, Japan. Paper: Iwata et al., "CDK4 overexpression is a predictive biomarker for resistance to conventional chemotherapy in patients with osteosarcoma", *Oncology Reports* 2021 (PubMed 34036394).
- **NCBI GEO GPL5477:** Agilent Human Genome CGH 4x44K platform table (probe positions, GRCh37).
- **NCBI Gene:** gene coordinates, GRCh37 annotation RS_2024_09.
- **TARGET-OS frequencies:** `reports/Copy-number changes and the kinase-pill biomarker.md` (NCI TARGET, via the Genomic Data Commons).

## Change log

- 2026-12-07: after an independent check, the overlap sentence states that GSE14827 cannot be checked by ID.
- 2026-12-07: cycle run and reported. H1 (MYC), H2 (CCNE1) and H3 (9p21 loss) inconclusive under the pre-registered 98.33% rule; 9p21 loss narrowly (lower end 0.98). Built-in CDK4 check passed. P58 wrong, P59 right. No deviations in the analysis.
