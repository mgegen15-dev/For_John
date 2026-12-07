# Engine cycle 21: in 186 more pet dogs with osteosarcoma, do the project's leads go with faster relapse?

*Run December 7, 2026. The twenty-first cycle of the For John research engine. Pre-registration: `research_notes/Engine/cycle-21-dog-replication/PREREGISTRATION.md`, committed at commit `81e6976` before any gene's expression was compared with any outcome. The two immune tests were not blind; see "What was tested". Script: `tools/engine_cycle21_dog_replication.py`. Results: `data/engine/cycle21/`. Research only; not about any dog's or patient's treatment.*

## Summary

Engine cycle 13 asked whether, in 59 pet dogs, tumour RNA for two of the project's leads went with faster relapse. Its results were small and uncertain. This cycle repeats that test, under the same rules, in a separate and larger group: 186 dogs from two US trials (COTC021 and COTC022), treated with amputation and then carboplatin, with 143 relapses. It also adds the macrophage and T-cell scores that cycles 14 and 20 tested in people.

- **Inflammation score (IL6, IL1B, CXCL8; lead 1): refuted.** Hazard ratio 1.03 per standard deviation (95% CI 0.89–1.18). Dogs whose tumours carried more of this signal did not relapse faster, and an effect of 1.3 per SD or more is ruled out.
- **IL1B alone (the unplanned pointer from cycle 13; secondary): refuted,** 0.97 (0.83–1.14). The pointer did not replicate.
- **DKK1 (lead 4): inconclusive,** 1.10 (0.93–1.31). The upper end, 1.307, misses the refutation threshold of 1.3 by a hair. The planned adjusted model and the rank-based analysis both refuted it.
- **PTK2 (FAK; lead 4): refuted,** 1.03 (0.88–1.21).
- **Macrophage score (CD163, CD14, CD68): supported.** 0.81 (0.69–0.94): dogs whose tumours had more macrophage signal relapsed more slowly.
- **T-cell score (CD3E, CD8A): supported,** 0.83 (0.69–0.98), but fragile: 0.88 (0.74–1.04) in the planned adjusted model, and it would not pass a correction for five tests (p = 0.03).
- **The built-in check was weak again.** Elevated serum alkaline phosphatase leaned towards faster relapse, 1.30 (0.90–1.88), but its interval includes 1.
- **Predictions:** P56 (inflammation score supported, 15%) was wrong. P57 (macrophage score supported, 45%) was right.

**What it means for the leads.**
- **Lead 1 is weakened.** In a cohort with three times cycle 13's events, the tumour inflammation score and IL1B (per SD) are ruled out as markers of faster relapse. IL1B was undetected in 89 of 186 tumours; tumours with any IL1B detected leaned towards faster relapse (1.36, 95% CI 0.97–1.89), a secondary, uncorrected result. This removes the only supporting signal the project had found in dog tumour data.
- This was an indirect test. Tumour RNA before surgery does not measure inflammation in the body after surgery, so the idea of blocking IL-1 or IL-6 after amputation is not itself tested here.
- **For lead 4,** neither FAK nor DKK1 tumour RNA marked the dogs that did worse, here or in cycle 13. Whether blocking either helps is a different question, not tested here.
- **The immune result is the clearest positive finding in the engine's dog data,** with two caveats:
  - it was not a blind test, because the paper that published these dogs reported a similar immune pattern;
  - it shows only that dogs with more immune signal did better. It does not show that any treatment acting on immune cells would help.

**How to read the labels.** Every number here is **(our calculation)** from open data unless marked otherwise.

## What was tested

- **Data:**
  - **Expression:** GEO GSE238110. Bulk RNA sequencing of treatment-naive primary tumours from the NCI Comparative Oncology Trials Consortium trials COTC021 and COTC022 (93 dogs each), as RSEM gene counts.
  - **Outcomes:** per-dog disease-free interval (DFI) and survival, from Mannheimer et al. 2023, Supplementary Data 1, sheet "Figure S1" (paper, full text: Methods and supplement only).
  - **Covariates:** treatment received and tumour location, from Garg et al. 2026, Table S2.
  - All 186 dogs matched one to one. They are not the dogs of cycle 13, which came from a different trial.
- **Outcome:** DFI as given, with the trial's own censoring flag.
  - 143 events and 43 censored. The Kaplan–Meier median DFI is 167 days.
  - Unlike cycle 13, no censoring rule had to be assumed.
- **Measures:** log2 counts per million.
  - Single genes enter as z-scores across the 186 dogs.
  - Each composite score is the mean of its genes' z-scores, rescaled to a standard deviation of 1.
  - **Every hazard ratio is per one SD across these 186 dogs,** except where a row says otherwise.
- **Model:** an unadjusted Cox model of DFI for each measure, as in cycle 13.
- **Verdict rules, fixed in advance:**

| Verdict | H1–H3 (more → faster relapse; cycle 13's rule) | H4–H5 (more → slower relapse; cycle 14's rule) |
|---|---|---|
| Supported | whole 95% interval above 1 | whole 95% interval below 1 |
| Refuted | upper end below 1.3 | lower end above 0.77 |
| Inconclusive | anything else | anything else |

- **Power, stated before looking:** with 143 events, 80% power to detect a hazard ratio of about 1.26 per SD (or 0.79). If there is no effect, the 95% interval is expected to run from about 0.85 to 1.18.
- **What was seen before the plan:** the immune tests were not blind.
  - While the supplement's sheets were being listed, first rows that included the paper's own results were seen by accident. These showed immune pathways enriched with positive scores and negative immune-gene scores in five poor-prognosis dogs.
  - The paper's abstract reports prognostic gene signatures and immune differences, "predominantly for macrophages and CD8+ T cells" (paper, abstract).
  - P57's probability was raised from about 30% to 45% for this reason, before the analysis.

## Results

![Faster relapse in 186 pet dogs: hazard ratio per standard deviation across the 186 dogs (alkaline phosphatase: elevated against normal)](../docs/figures/engine21_dogs.svg)

| Measure | Hazard ratio for DFI (95% CI), 186 dogs, 143 events | Verdict |
|---|---|---|
| Check: alkaline phosphatase, elevated (51) against normal (135) | 1.30 (0.90–1.88) | weak |
| **H1: inflammation score (IL6, IL1B, CXCL8)** | **1.03 (0.89–1.18)** | **Refuted** |
| **H2: DKK1** | **1.10 (0.93–1.31)** | **Inconclusive** |
| **H3: PTK2 (FAK)** | **1.03 (0.88–1.21)** | **Refuted** |
| **H4: macrophage score (CD163, CD14, CD68)** | **0.81 (0.69–0.94)** | **Supported** |
| **H5: T-cell score (CD3E, CD8A)** | **0.83 (0.69–0.98)** | **Supported** |

- **For comparison, cycle 13 (59 dogs, 47 events):** H1 1.24 (0.93–1.65; first reported there as 0.93–1.66 after rounding twice, since corrected), H2 0.92 (0.67–1.26), H3 1.08 (0.80–1.46).
- **The results fell close to what the power statement expected under no effect** for H1 and H3. The two immune scores fell outside that range, on the protective side.
- **Multiple tests:** the plan judged each of the five tests on its own, without correction.
  - If none had any real effect, the chance of at least one "Supported" verdict by chance was about 12%.
  - With a correction for five tests (two-sided p below 0.01), the macrophage score would still pass (p = 0.005) and the T-cell score would not (p = 0.03).

### Built-in check

- Elevated serum alkaline phosphatase is a long-known sign of shorter disease-free interval in dogs (general knowledge). Here it leaned the expected way: 1.30 (0.90–1.88) for DFI and 1.44 (0.98–2.14) for survival. Neither interval excludes 1.
- The point estimate is above 1, so by the plan's rule the gene results are not flagged. But, as in cycle 13, the check is weak.
- The lean came from one trial. In COTC021 it was 1.70 (1.02–2.85); in COTC022 it was 1.03 (0.60–1.75).
- Only a normal-or-elevated category was available. That carries less information than cycle 13's measured values.

### Secondary analyses (not used for the verdicts)

**1. Adjusted model, pre-registered: for treatment received, ALP status and proximal-humerus location.**

| Measure | Adjusted as planned | Adjusted with trial in place of treatment received (unplanned) |
|---|---|---|
| H1 inflammation | 1.02 (0.89–1.17), refuted | 1.02 (0.88–1.17), refuted |
| H2 DKK1 | 1.08 (0.91–1.29), **refuted** | 1.10 (0.92–1.30), inconclusive |
| H3 PTK2 | 1.08 (0.91–1.29), refuted | 1.04 (0.88–1.23), refuted |
| H4 macrophage | 0.80 (0.68–0.95), supported | 0.81 (0.69–0.94), supported |
| H5 T-cell | 0.88 (0.74–1.04), **inconclusive** | 0.84 (0.70–1.00; upper end 0.997), supported |

- Two verdicts would differ under the planned adjusted model: DKK1 becomes refuted, and the T-cell score becomes inconclusive.
- **That model has a problem, found by its own check.** Sirolimus was expected to make no difference, as in the trial report (LeBlanc et al. 2021; general knowledge, not rechecked here). Instead, the "treatment received" label gave a hazard ratio of 0.42 (0.29–0.61).
  - Within COTC021, the 42 dogs that Garg's table lists as standard care had a median DFI of 70 days. The 51 listed as receiving sirolimus had 322 days.
  - So the label seems to record whether a dog stayed relapse-free long enough to start sirolimus. It is not a baseline assignment, and adjusting for it is not sound.
  - The trial itself (COTC021, the sirolimus arm, against COTC022) gave 0.91 (0.65–1.27), as expected.
- An adjusted model with the trial in place of treatment received was therefore added after the run, and is declared below. In it, every verdict matches the unadjusted one.

**2. IL1B alone (research queue item 25).**
- Per SD, IL1B was refuted by H1's rule: 0.97 (0.83–1.14).
- IL1B was detected (any count above zero) in 97 tumours and not detected in 89. Detected against not detected gave 1.36 (0.97–1.89). This is a lean, not a result.
- IL1B is barely expressed in these tumours, so this test is weak. Whether that reflects low expression or reads assigned to another gene in the dog genome annotation was not checked.

**3. Single genes** (per SD; DFI):

| Gene | Hazard ratio (95% CI) | Gene | Hazard ratio (95% CI) |
|---|---|---|---|
| IL6 | 1.00 (0.85–1.18) | CD163 | 0.85 (0.72–1.00; upper end 0.997) |
| IL1B | 0.97 (0.83–1.14) | CD14 | 0.83 (0.71–0.97) |
| CXCL8 | 1.09 (0.95–1.26) | CD68 | 0.81 (0.69–0.95) |
| IL1A | 0.91 (0.77–1.07) | CD3E | 0.83 (0.71–0.98) |
| | | CD8A | 0.83 (0.69–0.99) |

- All five immune genes leaned the same way, by similar amounts.

**4 and 5. Overall survival (124 deaths) and relapse within one year.** For relapse within a year, 120 dogs relapsed before day 365 and 41 did not; 25 dogs censored earlier were excluded. The odds ratios are per SD across the 186 dogs.

| Measure | Survival: hazard ratio | One-year relapse: odds ratio |
|---|---|---|
| H1 inflammation | 1.01 (0.85–1.19) | 1.05 (0.72–1.55) |
| H2 DKK1 | 1.18 (0.98–1.41) | 1.22 (0.84–1.78) |
| H3 PTK2 | 1.09 (0.91–1.31) | 1.15 (0.81–1.63) |
| H4 macrophage | 0.81 (0.69–0.96) | 0.66 (0.45–0.98) |
| H5 T-cell | 0.87 (0.73–1.04) | 0.65 (0.46–0.90) |

**6. Rank-based expression** (genes replaced by inverse-normal ranks, to blunt outliers and zeros). Every verdict was the same as in the main analysis except DKK1, which became refuted:
- H1 1.09 (0.94–1.26), refuted;
- H2 1.08 (0.90–1.29), refuted;
- H3 1.04 (0.88–1.23), refuted;
- H4 0.80 (0.69–0.94), supported;
- H5 0.81 (0.69–0.95), supported.

**7. Each trial alone.** The scale is still per SD across all 186 dogs.

| Measure | COTC021 (93 dogs, 71 events) | COTC022 (93 dogs, 72 events) |
|---|---|---|
| H1 inflammation | 0.86 (0.65–1.13) | 1.10 (0.94–1.27) |
| H2 DKK1 | 1.29 (1.02–1.61) | 0.88 (0.67–1.16) |
| H3 PTK2 | 1.06 (0.85–1.33) | 1.02 (0.80–1.31) |
| H4 macrophage | 0.80 (0.66–0.97) | 0.82 (0.64–1.04) |
| H5 T-cell | 0.77 (0.61–0.98) | 0.88 (0.69–1.12) |

- The macrophage score agreed closely between the trials.
- DKK1 pointed opposite ways in the two trials. The COTC021 result is one of many subgroup estimates and should not be read alone.

**8. Pooled with cycle 13** (fixed effect, descriptive, because the platforms differ; 245 dogs, 190 events):
- inflammation score 1.06 (0.94–1.21), I² 25%;
- DKK1 1.06 (0.91–1.23), I² 0%;
- PTK2 1.04 (0.90–1.20), I² 0%;
- IL1B alone 1.07 (0.93–1.22). The two cohorts disagree on IL1B (I² 77%, p = 0.04 for the difference).

**9. Other checks.**
- Proximal-humerus location: 1.13 (0.75–1.71), above 1 as expected but unclear (39 dogs).
- Sirolimus: see item 1 above.

## What this means

- **For lead 1 (block IL-1 or IL-6 after amputation in dogs):**
  - Cycle 13's lean and its IL1B pointer did not hold up in 186 new dogs. Both are now refuted by the pre-registered rule, and pooling the two cohorts gives no clear signal.
  - The project no longer has any support for lead 1 from dog tumour data. This weakens the lead, and the change should be stated wherever the lead is summarised.
  - **What it does not show:** tumour RNA taken before surgery is a poor stand-in for inflammation in the lungs or the blood in the weeks after surgery, which is what the lead is about. The mouse studies behind the lead are not touched by this result, and the idea of blocking IL-1 or IL-6 after surgery remains untested. IL1B is also barely measured in these tumours, so its test is weaker than the dog count suggests.
- **For lead 4 (block FAK or DKK1 in dogs):**
  - In two separate dog cohorts, tumour PTK2 RNA did not mark faster relapse.
  - Tumour DKK1 RNA did not either, though in this cohort the main test missed the refutation threshold by a hair.
  - So these data give no support for choosing dogs for a FAK or DKK1 trial by tumour RNA. Whether blocking either protein helps was not tested.
- **For the immune scores:**
  - Dogs whose tumours carried more macrophage or T-cell signal before treatment relapsed more slowly: about 19% and 17% lower hazard per SD.
  - The macrophage result held in every secondary analysis (both adjusted models, rank-based expression, overall survival and relapse within a year), and was similar in the two trials.
  - The T-cell result was less steady: 0.87 (0.73–1.04) for survival and 0.88 (0.74–1.04) in the planned adjusted model.
  - It matches the direction of the 2011 Leiden finding in people, which cycle 14 reproduced in its own data (0.63) but found weaker in new patients (0.85, 0.67–1.08). It also matches cycle 20's lean towards better response to chemotherapy.
  - **But the test was not blind.** The paper that published these dogs reported immune differences, and some of its results were seen before the plan. So this confirms, with the project's own fixed scores and rules, a pattern the source paper had already described. It is not an independent discovery.
  - It also says nothing about treatment. Dogs whose tumours already had more immune cells did better. That does not mean adding an immune-stimulating drug would help: a canine trial that boosted immunity after amputation did worse than historical controls (this project's lung metastasis report).
- **The weak built-in check matters less here than in cycle 13,** because the immune scores gave clear results in the same data. But alkaline phosphatase, recorded only as normal or elevated, did not behave as strongly as expected. That is a reminder that this cohort's outcome data have limits.

## Limits

- **Two trials from one consortium,** with one round of tumour sequencing. Dogs were treated with carboplatin, with or without sirolimus.
- **Tumour RNA from one piece of the primary tumour** stands in for inflammation, macrophages and T cells. It is not the inflammation in the body after surgery.
- **Expression levels:** IL1B (89 of 186 with zero counts) and IL6 are expressed at low levels, which weakens H1.
- **Not blind:** the immune tests were not blind (see "What was tested").
- **Many tests:** five main tests, uncorrected by the plan, and many secondary analyses.
- **Disputed treatment label:** Mannheimer and Garg disagree on it, and the planned adjusted model used the label that turned out to be unsound.
- **Proportional hazards:** the assumption was not checked; the plan did not ask for it.
- **Pooling across platforms:** the pooling with cycle 13 combines arrays and RNA sequencing, and is descriptive only.

## Predictions

- **P56** (the inflammation score is supported, 15%): **wrong.** 1.03 (0.89–1.18), refuted.
- **P57** (the macrophage score is supported, 45%): **right.** 0.81 (0.69–0.94). The probability already took account of the paper's results seen before the plan.

## Deviations

Recorded in the plan on December 7, 2026, after the run. None changes a verdict.
1. **One unplanned analysis added.** An adjusted model with the trial in place of Garg's "treatment received" label, added because that label tracked early relapse (see secondary analysis 1). The planned version is reported as well.
2. **Details the plan left open, now stated.** The rank transform uses Blom's offsets. The analyses of each trial alone and of one-year relapse keep the scale of one SD across all 186 dogs.
3. **One descriptive addition.** IL1B alone is also pooled with cycle 13.

## Re-running

- `python3 tools/engine_cycle21_dog_replication.py fetch` downloads four open files, about 6.4 megabytes, not in git, and checks each against the checksum recorded when the plan was written:
  - the GEO count file and series matrix;
  - Mannheimer's Supplementary Data 1, from the publisher's file host;
  - Garg's Table S2, from Europe PMC.
- `python3 tools/engine_cycle21_dog_replication.py` runs the analysis in under a minute. It needs cycle 13's `data/engine/cycle13/summary.json` (in git) for the pooled rows.
- Outputs: `data/engine/cycle21/results.csv`, `data/engine/cycle21/summary.json` and `docs/figures/engine21_dogs.svg`. All are aggregate results; no per-dog table is written.

## Data sources and credit

- **NCBI GEO GSE238110:** RNA sequencing of primary tumours from the COTC021 and COTC022 trials (NCI Comparative Oncology Program).
- **Mannheimer JD et al.**, "Transcriptional profiling of canine osteosarcoma identifies prognostic gene expression signatures with translational value for humans", *Communications Biology* 2023;6:856 (PMID 37591946, PMC10435536). Supplementary Data 1 gives the per-dog outcomes.
- **Garg et al.**, "Integrated Multiomic Profiling Enhances Risk Stratification and Prognostication in Canine Osteosarcoma", *Clinical Cancer Research* 2026 (PMC13430567). Table S2 gives treatment received and tumour location.
- **LeBlanc AK et al.**, "Adjuvant sirolimus does not improve outcome in pet dogs receiving standard-of-care therapy for appendicular osteosarcoma: a prospective, randomized trial of 324 dogs", *Clinical Cancer Research* 2021 (the trial report; title from Mannheimer's reference list, not read here).
- **Engine cycle 13:** `data/engine/cycle13/summary.json` (GEO GSE180303).

## Change log

- 2026-12-07: after an independent check, the IL1B sentence says "per SD" and gives the detected-versus-not lean, and the T-cell result is marked as fragile.
- 2026-12-07: cycle run and reported. Under the pre-registered rules: H1 (inflammation) refuted, H2 (DKK1) inconclusive, H3 (PTK2) refuted, H4 (macrophage) supported and H5 (T-cell) supported. IL1B alone (secondary) refuted. The alkaline-phosphatase check leaned the expected way without reaching clarity. P56 wrong, P57 right. One unplanned adjusted model added and declared as a deviation; no verdict changed.
- 2026-12-07: comparison note updated, because cycle 13's report has now corrected its H1 upper limit to 1.65; no result changed.
