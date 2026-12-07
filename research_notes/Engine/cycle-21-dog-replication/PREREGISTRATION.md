# Engine cycle 21: in 186 more pet dogs with osteosarcoma, do the project's leads go with faster relapse?

*Pre-registered December 7, 2026. Before this file was committed, the following was read. No gene's expression has been compared with any outcome, in any form (no model, test, plot or split by outcome).*
- *Outcomes, counted only: Mannheimer et al. 2023, Supplementary Data 1 (`42003_2023_5208_MOESM4_ESM.xlsx`), sheet "Figure S1": the number of dogs, DFI events, deaths, censoring patterns, trial and ALP-status counts. Garg et al. 2026, Table S2 (`ccr-25-4593_table_s2_suppts2.xlsx`): treatment received, tumour location, and agreement of its DFI and survival values with Mannheimer's.*
- *Sample annotations: the GEO series matrix of GSE238110 (sample titles, trial, processing description) and the column names and gene names of `GSE238110_RawCountFile_combined.csv.gz`.*
- *Quality checks on expression, without any outcome: library sizes, and for each of the 11 genes named below its share of zero counts, mean, standard deviation and range, plus the Spearman correlations between the genes within each score.*
- *Seen by accident: listing the sheets of Supplementary Data 1 printed the first rows of every sheet, which include the paper's own results. Those rows show its prognosis-group labels; pathway names from its enrichment tables ("Allograft Rejection", "Inflammatory Response", "IL6 JAK STAT3 Signaling" at the top, with positive scores; which groups were compared was not read); and, for five dogs in its "PP" (poor-prognosis) group, immune-gene scores that are all negative. The paper's abstract was also read. Together these suggest that the paper found immune-rich tumours did better. So the immune tests (H4, H5) are not blind in this cohort, and the prediction for H4 takes that into account.*
- *The project's December 3 canine data scan (`research_notes/Data sources/open_canine_data_scan_2026-12-03.md`) had already opened these supplements and counted events. It compared no gene with outcome.*

*This file is committed to git before the analysis is run; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

## Why this question

Engine cycle 13 (`reports/Engine cycle 13 - in pet dogs does tumour inflammation go with faster relapse.md`) asked whether, in 59 pet dogs (GEO GSE180303, 47 events), tumour RNA for the project's dog leads went with faster relapse:
- **Lead 1** (block IL-1 or IL-6 after amputation): the inflammation score (IL6, IL1B, CXCL8) was inconclusive, 1.24 per SD (0.93–1.66). IL1B alone leaned towards faster relapse, 1.34 (1.04–1.72), an unplanned single-gene result. Research queue item 25 asks for it to be retested in a second dog cohort.
- **Lead 4** (block FAK or DKK1): DKK1 was refuted, 0.92 (0.67–1.26); PTK2 (FAK) was inconclusive, 1.08 (0.80–1.46).
- The built-in check, serum alkaline phosphatase, only leaned the expected way. With 59 dogs, moderate effects could be missed.

Cycles 14 and 20 tested a macrophage score (CD163, CD14, CD68) and a T-cell score (CD3E, CD8A) in people. Cycle 14 found that more macrophage signal went with longer metastasis-free survival in the Leiden cohort where the link was first reported, but only weakly in new patients. Cycle 20 found neither score clearly linked with chemotherapy response. Neither score has been tested in dogs.

The December 3 data scan found per-dog disease-free interval for 186 dogs with tumour RNA-seq (GEO GSE238110), with 143 events, three times cycle 13's events. This cycle repeats cycle 13 in those dogs, with the same rules, and adds the two immune scores. It is an **indirect** test of the leads: tumour RNA before treatment does not measure inflammation in the body after surgery (lead 1), and no result here shows whether blocking IL-1, IL-6, FAK or DKK1 would help.

## Data

- **Expression:** GEO GSE238110 (`GSE238110_RawCountFile_combined.csv.gz`). Bulk mRNA sequencing (TruSeq stranded, NovaSeq 6000) of treatment-naive primary tumours from the NCI Comparative Oncology Trials Consortium trials COTC021 and COTC022.
  - Reads were mapped to the CanFam4 genome (NCBI annotation) with STAR and quantified with RSEM. Values are RSEM expected counts per gene, so some are not whole numbers.
  - The file has 198 sample columns: the 186 tumours in the GEO sample list, 4 more tumours (dogs 902, 1701, 1702 and 1706) that are neither in the GEO sample list nor in the outcome table, and 8 metastases. **Only the 186 are used.**
- **Treatment:** amputation, then adjuvant carboplatin, with or without sirolimus (rapamycin) in COTC021 (Mannheimer et al., Methods).
- **Outcomes:** Mannheimer JD et al., *Commun Biol* 2023;6:856 (PMID 37591946, PMC10435536), **Supplementary Data 1**, file `42003_2023_5208_MOESM4_ESM.xlsx`, **sheet "Figure S1"**. Columns: dog ID, `DFI`, `DFI.Censor`, `Survival`, `Surv.Censor`, `Study`, `ALP Status`.
  - Matching: supplement dog ID 102 is GEO sample `COTC022-0102-T` and count column `…_0102_…_tumor`. All 186 match, one to one.
  - The same DFI and censoring values appear in four other sheets of the file and in Garg et al. 2026, Table S2, for all 186 dogs (our check). The scan reports that they are also in Patkar et al. 2024, Table S10.
- **Covariates, available for all 186 dogs:**
  - ALP status, normal or elevated (Mannheimer, "Figure S1").
  - Treatment received, standard care or standard care plus sirolimus (Garg et al., *Clin Cancer Res* 2026, PMC13430567, Table S2, column "Treatment").
  - Tumour location, proximal humerus or not (Garg Table S2, column "PH vs NPH").
- **No overlap with cycle 13.** GSE180303 is a different trial: Colorado State University's single-centre COXEN trial, dogs `CSU-001` onwards, treated with carboplatin and/or doxorubicin chosen by a gene model. GSE238110 is the multicentre COTC021/022 trials, dogs `COTC021/022-NNNN`, treated with carboplatin with or without sirolimus. A dog receives one trial's adjuvant treatment, so it cannot be in both. The two datasets share no identifiers, and their platforms (array and RNA sequencing) differ, so overlap cannot be checked sample by sample. It rests on the trial designs.

## Outcome

- **Primary: disease-free interval (DFI)** in a Cox model, as given in the supplement.
  - `DFI.Censor` = 1 is an event (relapse or metastasis); 0 is censored.
  - 186 dogs, **143 events**, 43 censored. The Kaplan–Meier median DFI is 167 days.
  - This coding is consistent with the data: there are 124 deaths, fewer than the DFI events, and 5 dogs that died without a DFI event are censored for DFI.
  - **No censoring rule has to be invented** here, unlike cycle 13, whose dataset had no censoring flag.
- **Secondary:**
  - Overall survival (`Survival`, `Surv.Censor`; 124 deaths).
  - Relapse within one year: an event before day 365, against a DFI of 365 days or more. 120 against 41. The 25 dogs censored before day 365 are excluded, because their one-year status is unknown. Cycle 13 had no censoring flag and so could not exclude any.

## Measures

**Expression processing** (the RNA-sequencing equivalent of cycle 13's rules):
- Library size is the sum of each tumour column over all 37,952 gene rows.
- Counts per million (CPM) is count / library size × 10⁶. Expression is log2(CPM + 1). No gene filtering.
- **Gene rows:** a row's gene symbol is its name with any trailing `_<digits>` removed (for example `DKK1_3` → DKK1). If a gene had several rows, the row with the highest mean log2(CPM + 1) would be used, as cycle 13 did for probes. Each of the 11 genes below has exactly one row. CXCL8 is named `CXCL8_3`, so cycle 13's alias IL8 is not needed.
- **z-score:** for each gene, (value − mean) / standard deviation across the 186 dogs (sample SD, ddof = 1).

**Hypotheses:**

| | Measure | Genes (count-file row) | Direction tested |
|---|---|---|---|
| **H1** (main) | Inflammation score, as in cycle 13 | IL6 (`IL6_3`), IL1B (`IL1B_3`), CXCL8 (`CXCL8_3`) | more → faster relapse |
| **H2** | DKK1 | `DKK1_3` | more → faster relapse |
| **H3** | PTK2 (FAK) | `PTK2_3` | more → faster relapse |
| **H4** | Macrophage score, as in cycles 14 and 20 | CD163 (`CD163_3`), CD14 (`CD14_3`), CD68 (`CD68_3`) | more → slower relapse |
| **H5** | T-cell score, as in cycles 14 and 20 | CD3E (`CD3E_3`), CD8A (`CD8A_3`) | more → slower relapse |

- **Composite scores (H1, H4, H5):** the mean of the genes' z-scores, **then rescaled to a standard deviation of 1 across the 186 dogs** before it enters any model. The mean of z-scores has an SD below 1 (0.81 for H1, 0.82 for H4, 0.97 for H5 here), and cycles 15 and 20 had to correct results reported without this step. Single genes enter as z-scores.
- **Every hazard and odds ratio in this cycle is therefore per one standard deviation across these 186 dogs**, for single genes and composite scores alike.
- If a gene had no row, a score would use the others, and fewer than two would mean the score is not tested (cycle 13's rule). It does not arise here.
- **Direction:** H1 to H3 follow cycle 13 (above 1 means faster relapse). H4 and H5 follow cycles 14 and 20 (below 1 means slower relapse, the direction in which the macrophage and T-cell lead is framed), with the mirrored threshold 0.77 that cycle 14 used.

## Effect and model

- A Cox proportional-hazards model of DFI for each measure on its own, **unadjusted**, giving the hazard ratio per SD with a 95% Wald interval. This is cycle 13's model, using the project's shared Cox code (`tools/survival_analysis.py`).
- **Why unadjusted for the verdicts:** to keep this a direct replication of cycle 13. Treatment was randomised within COTC021 and did not change outcome in the trial report (LeBlanc et al., *Clin Cancer Res* 2021; general knowledge, not rechecked here), so it should not confound tumour RNA.
- The arm label is also uncertain between sources. Mannheimer labels all 93 COTC021 dogs "Rapa"; Garg Table S2 says 51 of them received sirolimus and 42 standard care. Our verdicts should not rest on a disputed label.
- **An adjusted model is fixed now as the main secondary analysis** (below), using only covariates known for all 186 dogs.

## Built-in check (reported first; not a gate)

Elevated serum alkaline phosphatase is a long-known sign of shorter disease-free interval in dogs with osteosarcoma (general knowledge).
- **Expected:** a hazard ratio above 1 for elevated against normal ALP (51 against 135 dogs).
- **Departure from cycle 13:** the supplement gives ALP only as normal or elevated, so the check uses that category, not cycle 13's per-SD log ALP. The monocyte check from cycle 13 is dropped, because monocyte counts are missing for 162 of the 186 dogs.
- If the point estimate is not above 1, the report says the data may not show the expected outcome pattern and labels every gene result accordingly.

## Verdict rules, fixed now (H1 to H5 each; unadjusted Cox model, DFI)

| Verdict | H1, H2, H3 (cycle 13's rule) | H4, H5 (cycle 14's rule) |
|---|---|---|
| **Supported** | hazard ratio above 1, with the whole 95% interval above 1 | hazard ratio below 1, with the whole 95% interval below 1 |
| **Refuted** | the upper end of the 95% interval is below 1.3 (an effect of 1.3 per SD or more is ruled out) | the lower end of the 95% interval is above 0.77 (a protective effect of 0.77 per SD or stronger is ruled out) |
| **Inconclusive** | anything else | anything else |

- "Refuted" for H4 or H5 also covers a clear effect in the opposite direction (more immune signal, faster relapse). The report states the direction whenever this happens.
- Each hypothesis is judged on its own, without correction for multiple tests, as in cycle 13. If none of the five had any real effect, the chance that at least one is "Supported" by chance is about 12% (five one-sided 2.5% tests).

## Power, stated before looking

- **143 DFI events in 186 dogs**, against 47 in cycle 13.
- **Smallest effect detectable with 80% power** (Schoenfeld's approximation, two-sided 5%, per SD): about a hazard ratio of **1.26** (or 0.79 in the protective direction).
- **Expected precision:** if the true effect is nil, the 95% interval runs from about 0.85 to 1.18. A null effect therefore has about an 88% chance of being "Refuted", for both rule families. Refutation needs a point estimate below about 1.10 (H1–H3), or above about 0.91 (H4–H5).
- Unlike cycle 13, this cycle can therefore tell a small or absent effect from a moderate one.

## Secondary analyses (reported, not used for the verdicts)

1. **Adjusted model:** each measure adjusted for treatment received (sirolimus or not, from Garg Table S2), ALP status and proximal-humerus location, all known for all 186 dogs. The report says whether any verdict would differ under this model.
2. **IL1B alone (research queue item 25),** named here in advance. The same rule as H1 is applied and its verdict reported, labelled secondary.
   - IL1B is barely detected: 89 of 186 tumours have a count of zero.
   - So IL1B is also reported as detected (any count above zero) against not detected.
3. **Each gene alone:** IL6, IL1B, CXCL8, IL1A, CD163, CD14, CD68, CD3E, CD8A.
4. **Overall survival** for H1 to H5, by the same model.
5. **One-year relapse** (logistic, odds ratio per SD), as cycle 13's secondary model.
6. **Rank-based expression:** H1 to H5 with each gene replaced by its rank-based inverse-normal transform before the z-scores, composites again rescaled to SD 1. This guards against outlying values and the many zeros. Several genes have long upper tails; CD3E, for example, ranges from 0.2 to 9.8 on the log2 scale.
7. **Each trial alone** (COTC021, 93 dogs; COTC022, 93 dogs).
8. **Pooled with cycle 13** for H1, H2 and H3: fixed-effect inverse-variance pooling of the log hazard ratios from GSE180303 (59 dogs) and GSE238110 (186 dogs). This is descriptive, because the platforms differ.
9. **Checks:** the hazard ratios for sirolimus (expected near 1, as in the trial) and for proximal-humerus location (expected above 1; general knowledge).

## Caveats stated in advance

- Tumour RNA from one piece of the primary tumour is a rough stand-in for inflammation, macrophages or T cells, and says nothing about inflammation in the body after surgery.
- IL1B and IL6 are expressed at low levels in these tumours (median CPM about 0.05 and 0.7). Zero counts carry little information, which weakens H1 and the IL1B question.
- A link with outcome would not show that blocking or boosting any of these pathways changes outcome. Nothing here is about any dog's or any patient's treatment.

## Predictions, recorded before the data

In `PREDICTIONS.md`:
- **P56:** H1, the inflammation score, is supported (15%).
- **P57:** H4, the macrophage score, is supported (45%). This probability was raised from a prior of about 30% because of the paper's results seen by accident before this plan (see the header).

## Deviations

Recorded December 7, 2026, after the run. None changes a verdict.

1. **One unplanned analysis added.** The secondary check on sirolimus (item 9) was expected near 1 but gave a hazard ratio of 0.42 (0.29–0.61) for Garg's "treatment received". Within COTC021, the 42 dogs that Garg lists as standard care had a Kaplan–Meier median disease-free interval of 70 days, against 322 days for the 51 listed as receiving sirolimus. So this label seems to record whether a dog stayed relapse-free long enough to start sirolimus, not a baseline assignment. A covariate like that does not belong in the adjusted model. The adjusted model was therefore run a second time, with the trial (COTC021 or COTC022, the assigned arm, known at baseline) in place of treatment received. Both versions are reported. The pre-registered version remains the one named in the plan.
2. **Details the plan left open.**
   - The rank-based inverse-normal transform (item 6) uses Blom's offsets, (rank − 3/8) / (n + 1/4), with ties averaged.
   - The analyses of each trial alone (item 7) and of one-year relapse (item 5) keep the scale of one SD across all 186 dogs. Each trial is not rescaled on its own, and neither are the 161 dogs in the one-year analysis.
3. **One descriptive addition.** Besides H1 to H3, IL1B alone is also pooled with cycle 13 (item 8), because research queue item 25 asks about it.
