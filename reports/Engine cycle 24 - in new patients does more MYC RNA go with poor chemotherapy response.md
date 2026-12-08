# Engine cycle 24: in new patients, do tumours with more MYC RNA respond worse to chemotherapy before surgery?

*Run December 8, 2026. The twenty-fourth cycle of the For John research engine, and look 1 of a new-patients-only MYC replication pool. Pre-registration: `research_notes/Engine/cycle-24-myc-rna-replication/PREREGISTRATION.md`, committed at commit `8944af5` before any gene in the plan was compared with response, with the second-model consultation in `consultation.md` beside it. Script: `tools/engine_cycle24_myc_rna_replication.py`. Results: `data/engine/cycle24/`. Research only; not about any patient's treatment.*

## Summary

Engine cycle 15 found that tumours with more MYC RNA responded worse to chemotherapy before surgery: odds ratio 1.58 per standard deviation (95% CI 1.05–2.40) in 109 patients. It said this needed repeating in new patients before anyone relies on it. This cycle is the first such test: 18 patients from a Rizzoli Institute cohort who were not in cycle 15, 10 of whom had a poor response (less than 90% of the tumour killed). It had very low power, as the plan said in advance.

- **MYC RNA: inconclusive.**
  - Odds ratio for poor response 1.34 per standard deviation (95% CI 0.48–3.73; p = 0.57).
  - It pointed the same way as cycle 15, but 18 patients are too few to confirm or rule it out. Cycle 15's 1.58 lies well inside this interval.
  - The lean is weak and not robust: with MYC replaced by its rank, the estimate was 0.98.
- **The replication pool, look 1** (one cohort so far): the same result, inconclusive. Cycle 15's MYC result is still unreplicated in new patients.
- **Built-in check:** none. No RNA marker of chemotherapy response is established well enough to serve as one, as cycle 15 also stated.
- **Predictions:** P62 (MYC supported, given 5%) was wrong. P63 (the odds ratio above 1, given 65%) was right.

**How to read the labels.** Every number here is **(our calculation)** from open data unless marked otherwise.

## What was tested

- **Data:** NCBI GEO GSE87437: 21 high-grade osteosarcomas of the limbs in patients younger than 40, Rizzoli Institute (Bologna) samples. Biopsies were taken at diagnosis, before chemotherapy, and contained at least 90% tumour cells. Patients had chemotherapy before surgery in protocols based on doxorubicin, methotrexate, cisplatin and ifosfamide (paper, full text: methods). Affymetrix HG-U133 Plus 2.0 arrays, 54,675 probes, no missing values.
- **Patients not in cycle 15:** an outcome-blind check, made before the plan was committed, found that 3 of the 21 tumours are very likely the same patients as Rizzoli biopsies in GSE21257 that cycle 15 used (itcc0486, itcc0078 and itcc0503; the third is a weaker match, excluded to be safe). They were left out, leaving **18 new patients**.
- **Outcome:** poor response, meaning Huvos grade 1 or 2 (less than 90% of the tumour killed): 10 poor, 8 good. This is cycle 15's definition.
- **Measure:** MYC RNA (probe 202431_s_at, the same probe cycle 15 used for its other cohort on this array), as a z-score across the 18, so the effect is **per standard deviation**. One SD is 1.23 log2 units of signal.
- **Effect:** odds ratio from an unadjusted logistic model (cycle 15's code).
- **Verdict rule, fixed in advance (cycle 15's):** Supported if the whole 95% interval is above 1; Refuted if the upper end is below 1.5; otherwise Inconclusive. One hypothesis, so no correction.
- **Power, stated in the plan:** if cycle 15's effect were real, the chance of "Supported" was 5%, and the estimate would land above 1 in about 83% of cohorts this size (50% if there were no effect). "Inconclusive" was the expected result.

## Results

![Poor response to chemotherapy before surgery: odds ratio per standard deviation of each gene's RNA, GEO GSE87437](../docs/figures/engine24_myc_rna_replication.svg)

| Measure | Patients (poor) | Odds ratio per SD | 95% CI | p | Verdict |
|---|---|---|---|---|---|
| **H1: MYC RNA** | **18 (10)** | **1.34** | **0.48–3.73** | 0.57 | **Inconclusive** |
| Replication pool, look 1 (this cohort only) | 18 (10) | 1.34 | 0.48–3.73 | 0.57 | Inconclusive |
| For comparison: cycle 15, MYC RNA, three cohorts | 109 (64) | 1.58 | 1.05–2.40 | 0.03 | Supported |

- **Per doubling of MYC signal instead of per SD:** 1.27 (0.55–2.92). The same result on another scale; a descriptive rescale not named in the plan (see Deviations).
- **Not refuted:** the upper end, 3.73, is far above the 1.5 that would rule out cycle 15's size of effect.

## Secondary analyses (not used for the verdict)

| # | Analysis | Patients (poor) | Odds ratio per SD (95% CI) | p |
|---|---|---|---|---|
| 1 | All 21 tumours, the 3 likely also in cycle 15 included (**not independent of cycle 15**) | 21 (12) | 1.67 (0.59–4.72) | 0.33 |
| 2 | The GOOD/POOR label as the outcome | 18 (9) | 1.26 (0.47–3.33) | 0.65 |
| 3 | Without the one tumour whose Huvos grade and response label disagree | 17 (9) | 1.31 (0.47–3.66) | 0.61 |
| 4 | Spearman correlation of MYC with Huvos grade 1–4 (negative = poorer response with more MYC) | 18 | ρ = +0.08 | 0.74 |
| 5 | Firth's penalised model | 18 (10) | 1.23 (0.46–3.31) | 0.68 |
| 6 | Rank-based normal scores | 18 (10) | 0.98 (0.38–2.56) | 0.97 |
| 7a | CCNE1 RNA (no verdict; cycle 15: 0.88, 0.59–1.30) | 18 (10) | 1.23 (0.46–3.25) | 0.68 |
| 7b | 9p21 loss score, per SD of the score (no verdict; cycle 15: 1.29, 0.85–1.97) | 18 (10) | 1.34 (0.49–3.63) | 0.57 |
| 8 | Fixed-effect meta-analysis of cycle 15's three cohorts with this cycle. **Not evidence of replication:** cycle 15 carries 86% of the weight, and the plan showed this interval stays above 1 in about half of runs even with no effect in new patients | 127 (74) | 1.55 (1.05–2.27) | 0.03 |

- Cochran's Q comparing this cycle with cycle 15: 0.09 (1 degree of freedom, p = 0.77). With one cohort of 18, this test has almost no power, so it says little about agreement.
- Every maximum-likelihood fit converged, so the planned Firth fallback was not needed; Firth's model (row 5) gave a similar answer.
- **The direction is not robust.** Rows 4 and 6, which use ranks and so weigh extreme values less, point nowhere or very slightly the other way. The lean above 1 in the main model likely rests on a few tumours with the most extreme MYC values (our inference).

## What this means

- **MYC.** This small cohort neither confirms nor contradicts cycle 15. Its estimate points the same way, weakly, and its interval includes both no effect and cycle 15's estimate. With 18 patients, a clear result was unlikely whatever the truth, as the plan said in advance.
- **Cycle 15's MYC result stays where it was:** one modest RNA result, uncorrected for three tests, not yet repeated in new patients. Neither this cycle nor cycle 22's copy-number test (1.19 per SD, inconclusive) changes that.
- **The pool continues.** Each new cohort with pre-treatment RNA, a recorded response and patients not in cycle 15 will be added under its own plan, and every look will be reported. The next candidate is GEO GSE81892 (14 biopsies), which first needs its own plan, an overlap check and a check that MYC is on its array.
- **For families:** nothing here changes care. Response to chemotherapy is measured on the removed tumour and used by care teams; no gene test replaces it. A poor response is a sign of risk; it does not mean a different treatment would help.

## Limits

- 18 patients, 10 poor responders, from one institute. Power was very low, as stated before the run.
- The 18 are new patients but not a new institution: three other Rizzoli patients were in cycle 15.
- Overlap with GSE21257 was found by matching characteristics and expression, not by shared IDs. A missed match is possible, though the check found none among the 18.
- No built-in check was possible.
- The model was unadjusted, as planned. The dataset records no sex or survival.

## Deviations

None that affects a verdict. One descriptive rescale not named in the plan is reported: the main result per doubling of MYC signal. Details the plan left open (the annotation file used, how convergence was checked, how Cochran's Q was computed, z-scoring the rank-based scores) were fixed in the script before it was first run, and are recorded in the plan's Deviations section. The planning script `array_qc.py`, listed in the plan but left out of its commit, is added unchanged beside the plan.

## Re-running

- `python3 tools/engine_cycle24_myc_rna_replication.py fetch` (or `python3 tools/engine_cycle24_fetch.py`) downloads the GSE87437 series matrix and the GPL570 annotation into `data/engine/cycle24/raw/` (not in git), with the two GSE21257 files used only by the overlap check, and checks each file's SHA-256 against the copy the plan was written from.
- `python3 tools/engine_cycle24_myc_rna_replication.py` runs the analysis in seconds.
- Outputs: `data/engine/cycle24/results.csv`, `data/engine/cycle24/summary.json` and `docs/figures/engine24_myc_rna_replication.svg`. They hold aggregate results only.
- The planning scripts (`array_qc.py`, `probe_check.py`, `identity_check.py`, `power_sim.py`) are next to the plan.

## Data sources and credit

- **NCBI GEO GSE87437:** "Gene expression data of primary Osteosarcomas", Rizzoli Institute (Bologna) samples, submitted through Amsterdam UMC. Paper: "Targeting CDKs with Roscovitine Increases Sensitivity to DNA Damaging Drugs of Human Osteosarcoma Cells", *PLoS ONE* 2016 (PubMed 27898692; PMC5127503). The paper reports no result for MYC (paper, full text, searched after the run).
- **NCBI GEO GPL570:** Affymetrix HG-U133 Plus 2.0 probe annotation.
- **NCBI GEO GSE21257:** used only for the overlap check.
- **Cycle 15's results:** `data/engine/cycle15/results.csv` (our calculation).

## Change log

- 2026-12-08: after an independent check on the second model, the per-doubling result is declared as unplanned, the tumour with discordant grade and label is no longer identified, and a section repeating the summary was removed.
- 2026-12-08: cycle run and reported. H1 (MYC RNA, 18 new patients) inconclusive: 1.34 per SD (95% CI 0.48–3.73). Replication pool look 1 inconclusive. No built-in check. P62 wrong, P63 right. No deviations in the analysis.
