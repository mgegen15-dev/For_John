# Engine cycle 23: in pre-chemotherapy biopsies from two European cohorts, processed together, does 9p21 (CDKN2A/MTAP) copy-number loss go with a poor response to chemotherapy before surgery?

*Pre-registered December 8, 2026. Before this file was committed, only the following was read or done:*
- *GEO GSE33153 (Leiden), file `GSE33153_series_matrix.txt.gz`: the sample header lines. These are the titles (L-IDs), sex, age, histological subtype, tumour site, Huvos grade, the "matching expression data" flag and the processing text (which names the 27 normal controls used by the authors). The response labels were counted by `annotations_count.py`; the Huvos values of the first samples were also visible in a raw print of the header. The series matrix holds no data rows.*
- *ArrayExpress E-MTAB-3034 (Munich): the IDF and SDRF files. The response labels were counted.*
- *For the overlap check and the calibration, from the copies in `data/engine/cycle01/raw/`: the sample titles of GSE21257 and GSE33382 (L-IDs only), and whether the MYC, CDKN2A and MTAP probes chosen by cycle 1's rule exist in both matrices. No RNA value was read.*
- *The SNP6 array's library file (ArrayExpress A-AFFY-142, the binary CDF) and marker positions (GEO GPL6801, hg19). The number of markers in each gene window was counted from positions alone.*
- *A feasibility run of the copy-number pipeline, on five tumour arrays (Leiden GSM820994 and GSM820995; Munich OS_005, OS_011 and OS_016) and three normal controls (GSM566679, GSM566716, GSM566745 from GSE22984). Only genome-wide checks were made: noise, chromosome and arm medians, the X and Y chromosomes, and profile variability. No response label was loaded, and no value in any gene window (MYC, 9p21, CDKN2A, MTAP, CDK4) was computed. For the two Leiden arrays, the genome-wide 1-Mb profiles were compared with the authors' processed values on GEO (all markers of GSM820994 and GSM820995).*
- *The authors' processed values for all 32 Leiden arrays, in the check windows, were downloaded for the built-in check and hashed, but not opened.*
- *Both cohorts' abstracts were read, from the project's literature file `data/literature/osteosarcoma_pubtator.jsonl`. Neither reports copy number against chemotherapy response.*
  - *The Munich abstract (PMID 25848766, PLoS One 2015) names CDKN2A, with EZR and MAP3K5, among "genes with possible prognostic significance in OS for further investigation" in this cohort.*
  - *The Leiden abstract (PMID 22454324, Genes Chromosomes Cancer 2012) reports that genomic instability predicted metastasis-free survival.*
  - *So 9p21 has already been flagged as possibly prognostic in the Munich patients, and general instability as prognostic in the Leiden patients. Secondary analysis 8 (adjustment for genome-wide spread) addresses the second.*
- *The full texts must not be read before the run, because they may report copy number by response.*

*The processing and quality thresholds were written down (`thresholds_fixed_before_processing.txt`) before the full set of arrays was processed. This file is committed to git before the analysis; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

## Why this question

Engine cycle 22 (`research_notes/Engine/cycle-22-copy-number-response/PREREGISTRATION.md`; `reports/Engine cycle 22 - does MYC copy number go with poor chemotherapy response.md`) tested MYC, CCNE1 and 9p21 copy number against response in 50 Japanese patients (GSE154540, array CGH).
- **9p21 loss was the strongest of the three:** odds ratio 2.56 per standard deviation of loss (98.33% CI 0.98–6.71; 95% CI 1.16–5.63).
- It missed the pre-set rule (corrected for three tests) by a small margin, and it comes from one hospital.
- The report's stated next step was a new pre-registered test in an independent cohort with 9p21 copy number and histologic response. This is Research Queue question 35.
- Cycle 15's 9p21 RNA score pointed the same way (1.29 per SD, 95% CI 0.85–1.97), but in RNA, not copy number.

A second-model consultation (`research_notes/Consultations/consult_2026-12-08_research_slate.md`) set this design:
- **Two cohorts, one pipeline.** The two open European SNP6 cohorts with response are each too small alone (30 and 36 patients with a response). Their raw CEL files are reprocessed together, so the copy-number measure is the same.
- **One primary test:** 9p21 loss, pooled. MYC becomes secondary.
- **Fixed in advance:** a meta-analysis with cycle 22, and a sensitivity analysis without the Leiden patients already used by cycle 15.
- **An outcome-free calibration:** how well cycle 15's RNA stand-ins track copy number in the same Leiden patients.

**A correction to the consultation's premise.** The consultation said GEO holds only integer copy-number states for GSE33153. In fact each GEO sample table also holds per-marker log2 ratios (the authors' Genotyping Console output against 27 normal controls). This does not change the design: Munich has raw files only, so reprocessing both cohorts through one pipeline is still needed. The authors' values are used as a built-in check of our processing.

## Data

**Cohort 1: GEO GSE33153 (Leiden).** Pre-chemotherapy high-grade osteosarcoma biopsies, Affymetrix Genome-Wide Human SNP 6.0 (GPL6801). Paper: PMID 22454324.
- **Arrays:** 32 CEL files, one per patient (32 distinct L-IDs). XDA binary format, gzipped, about 33 MB each.
- **Outcome:** Huvos grade from `!Sample_characteristics_ch1` ("huvos grade: …").
  - Poor (coded 1): grade 1 (8), grade 2 (4), "1 or 2" (1); 13 in all.
  - Good (coded 0): grade 3 (10), grade 4 (6), "3 or 4" (1); 17 in all.
  - Unknown: 2, excluded from outcome analyses.
- **Sex** (for the pipeline check only): male 25, female 4, unknown 3.

**Cohort 2: ArrayExpress E-MTAB-3034 (Munich).** Pre-treatment biopsies ("sample taken before clinical treatment" for all 44), SNP 6.0 (A-AFFY-142). Paper: PLoS One 2015, PMID 25848766 (PMC4388529).
- **Arrays:** 44 CEL files, one per patient (44 distinct source names). Command Console ("Calvin") format, about 69 MB each, at `ftp.ebi.ac.uk/biostudies/fire/E-MTAB-/034/E-MTAB-3034/Files/`.
- **Outcome:** `Characteristics[clinical information]` in `E-MTAB-3034.sdrf.txt`.
  - The protocol (IDF) states: Salzer-Kuntschik grades 1–3 (10% or fewer viable tumour cells) are good responders; grades 4–6 (more than 10%) are poor.
  - Poor: 18. Good: 18. "not available": 8, excluded from outcome analyses.
- Grades themselves are not given, only good or poor.

**Outcome, both cohorts:** poor response, coded 1, meaning less than 90% of the tumour necrotic (more than 10% viable). This is the cut-off of cycles 15 and 22.

**Patients with a response: 66, of whom 31 responded poorly** (Leiden 30 with 13 poor; Munich 36 with 18 poor).

**All 76 tumour arrays are processed**, including the 10 without a response: they enter the per-cohort reference (below) and the frequency estimates, not the outcome models.

**Overlap with cohorts already used.**
- **GSE21257 (cycles 1, 14, 15, 20):** 11 of the 32 Leiden patients share an L-ID with GSE21257. All 11 have a Huvos grade here (5 poor, 6 good). Cycle 15 already saw their 9p21 and MYC RNA against response, so **the Leiden patients are not independent of cycle 15.** The sensitivity analysis below leaves these 11 out.
- **GSE33382 / GSE42352 (Leiden RNA, 84 biopsies):** 29 of the 32 share an L-ID with GSE33382 (all but L3657, L3658, L3659). The same 29 are in GSE42352, the Leiden superseries on the project's already-used list (`research_notes/Data sources/open_human_data_scan_2026-12-03.md`). Their RNA is therefore not new to the project, although no engine cycle has tested GSE33382 or GSE42352 against response. Used here only for the outcome-free calibration.
- **Munich:** no overlap with any cohort the engine has used for response. GSE21257 also holds 18 samples with numeric IDs ("#-#") from other centres; overlap with them cannot be ruled out by ID, but nothing suggests any.
- **Cycle 22 (GSE154540, Japan):** independent of both cohorts.

## Processing: one pipeline for both cohorts

The standard SNP6 tools could not be set up here.
- **Annotation files are unreachable.** aroma.affymetrix, rawcopy, ASCAT with PennCNV-style preprocessing, and Bioconductor's pd.genomewidesnp.6 all need annotation files from servers that this environment cannot reach. These are the aroma-project server, bioconductor.org and its Galaxy mirror, the Affymetrix/Thermo Fisher site and the PennCNV site.
- **Packages are unreachable too:** CRAN and Bioconductor.
- **Disk is short:** about 0.65 GB is free.

The pipeline is therefore written in Python (numpy only). It follows the steps of standard total-copy-number processing (as in CRMA) and uses only files that are reachable: the CDF from ArrayExpress and the marker positions from GEO. It was checked in the feasibility run (see "Feasibility" in `notes.md`).

1. **Library and positions.**
   - The array layout comes from the binary CDF (`A-AFFY-142.cdf.gz`, GenomeWideSNP_6): 1,856,069 units, 6,706,495 probe cells.
   - Positions come from GEO GPL6801 (netaffx build 32, hg19 = GRCh37). The midpoint of RANGE_START–RANGE_STOP is used where "Physical Position" is empty.
   - **Markers used:** 1,851,037 SNP and CN markers with a position (905,422 SNP, 945,615 CN): 1,756,096 autosomal, 85,964 on X, 8,870 on Y. Control units (AFFX) are not used.
2. **Reading.** CEL intensities are read directly (XDA version 4 for Leiden; Command Console for Munich), and log2-transformed.
3. **Normalisation.** Each array's probe intensities are quantile-normalised to one fixed target distribution. The target is the mean of the sorted log2 intensities of three normal controls from the Leiden lab (GSE22984: GSM566679, GSM566716, GSM566745). Each array is therefore normalised on its own: adding or removing arrays changes no other array.
4. **Marker signal (θ).**
   - SNP markers: the median of the allele-A probes plus the median of the allele-B probes, on the linear scale.
   - CN markers: the single probe.
5. **Reference: per cohort.** For each marker, the median of θ over all tumour arrays of the same cohort (32 Leiden, 44 Munich), whatever their response status.
   - **Why per cohort.** In the feasibility run, a reference from the same lab cut the noise of a Munich array from 0.435 to 0.328 (DLRS, see below), even when the reference was only two Munich arrays. Lab-specific probe effects therefore matter.
   - **Why tumours, not normals.** Munich has no normal arrays.
   - **What this costs.** A tumour-median reference shifts every array at a given locus by the same amount within a cohort. The primary measure is standardised within each cohort and the model has a cohort term, so this shift cannot affect it. It does affect the binary calls (secondary): at a locus lost in many tumours the reference is lowered and losses are under-called.
6. **Log2 ratio:** log2(θ / reference).
7. **Re-centring, as in cycle 22.** The array's median log2 ratio over all autosomal markers is subtracted. A value of 0 then marks the tumour's own typical copy number, so ploidy is set aside. There is no purity or absolute-ploidy estimate (no allele-specific model could be installed here).
8. **Gene value:** the median re-centred log2 ratio of all markers within the gene ±100 kb (GRCh37), the same window rule and coordinates as cycle 22. SNP6 has many more markers per window than cycle 22's array.

| Measure | Region (GRCh37) | Markers in ±100 kb window | Markers in the region itself |
|---|---|---|---|
| **9p21 region (MTAP start to CDKN2A end): primary** | chr9:21,802,635–21,995,323 | 269 | 99 |
| MYC | chr8:128,747,680–128,755,197 | 152 | 4 |
| CDKN2A alone (secondary) | chr9:21,967,751–21,995,323 | 156 | 12 |
| MTAP alone (secondary) | chr9:21,802,635–21,941,114 | 233 | 70 |
| CDK4 (descriptive only) | chr12:58,141,510–58,146,093 | 92 | 8 |

**Disk and time.** The 79 CEL files total about 4.2 GB. This environment's root disk is 99% full (about 650 MB free).
- **Where files go.** Every CEL file and every per-array signal file goes to `/dev/shm` (a RAM disk with about 16 GB), named by a `--dest` argument; nothing large is written to the root disk.
- **One array at a time.** The analysis downloads each array, checks its SHA-256 against the manifest, processes it and deletes it.
- **What is kept per array:** its marker signal only. This is log2 θ stored as float16, about 3.7 MB per array; the rounding error is under 0.01 log2 units, far below the marker noise.
- **After the run:** the signal files are deleted, and only aggregate outputs are kept.
- **Download script.** `fetch.py` stops if its manifest is missing and removes partial (`.part`) files on any failure.
- **Time:** processing takes about 1–1.5 seconds per array; downloads take about 2 seconds per Leiden file and about 50–60 seconds per Munich file. See `notes.md`.

**Array quality rules** (fixed in `thresholds_fixed_before_processing.txt`, before processing):
- **Failure (excluded from everything, named in the report):** the file cannot be read, or its noise (DLRS) is above 0.80.
- **DLRS** (derivative log-ratio spread): the interquartile range of differences between neighbouring autosomal markers, divided by 1.349 and by √2.
- **Noisy** (sensitivity analysis only): DLRS more than 1.5 times its cohort's median DLRS.
- **Flat** (sensitivity analyses, and the extra condition for "Refuted"): standard deviation of the medians of autosomal 1-Mb bins (bins with at least 50 markers) below 0.08.
  - **Why this rule exists.** In the feasibility run, two of the three Munich arrays (OS_005, OS_016) showed almost no copy-number change anywhere (0.031 and 0.039, against 0.157–0.171 for the other three tumours). Their X and Y chromosomes behaved as expected, so the arrays work; most likely the biopsies held few tumour cells (our inference).
  - **Why flat arrays stay in the primary analysis.** Tumour-cell content varies continuously, and any cut-off is arbitrary. A 9p21 deletion, often lost on both copies, can still be seen at low tumour content. Leaving flat arrays in biases the estimate towards no effect rather than away from it.

## Measures

**H1 (the single primary hypothesis): 9p21 loss.** The 9p21 loss score is the negative of the 9p21 region value (±100 kb). Higher means more loss, and the hypothesis is that it means a poorer response.
- This is cycle 22's H3 measure, on the same window and coordinates.

**Scaling, stated explicitly.** The 9p21 loss score is converted to a z-score **within each cohort**, across the patients with a response in that cohort: subtract the cohort mean, then divide by the cohort SD (n − 1).
- The effect is therefore per one within-cohort standard deviation.
- No average of z-scores is used anywhere in the primary or secondary copy-number measures.
- The SD in log2 units is reported for each cohort, so results can also be read per halving.
- The calibration's RNA score (an average of two z-scores, cycle 15's definition) is used only in rank correlations, which do not depend on its scale.

**Why within-cohort.** The two cohorts come from different labs, with different reference sets and possibly different tumour-cell content. Within-cohort scaling with a cohort term asks the same question in both: do the tumours with more loss than others in their own cohort respond worse?

## Effect and model

- **Model:** logistic regression of poor response on the 9p21 loss z-score plus a cohort indicator (Munich = 1). Fitted by maximum likelihood (Newton–Raphson, cycle 15's code extended by one term).
- **Effect:** the odds ratio for poor response per within-cohort standard deviation of 9p21 loss, with a Wald 95% interval and p value.
- **Non-convergence or separation, fixed now.** This rule applies to every logistic model in this plan, primary and secondary.
  - **Trigger:** Newton–Raphson does not converge within 100 iterations (largest step above 1e-8), or any |coefficient| exceeds 10, or any standard error exceeds 10.
  - **Then:** the model is refitted by Firth's penalised likelihood, with profile penalised-likelihood 95% intervals, and the verdict rules are applied to that fit.
  - **If Firth's fit also fails,** the result is reported as not estimable, and the H1 verdict is "Inconclusive".
  - Whichever fit is used is stated in the report.
- **One test, so no multiple-testing correction.** Every other analysis below is secondary and is not used for the verdict.

## Built-in checks (reported first; check 1 is a gate for the verdict)

1. **Pipeline against the authors' values (Leiden). A gate.**
   - **What is compared.** For each of the 32 Leiden arrays: the median of the authors' GEO per-marker Log2Ratio in each ±100 kb window (file `GSE33153_authors_log2ratio_windows.tsv.gz`), against our window value before re-centring.
   - **Statistic:** Spearman correlation across the 32 arrays, for the 9p21 region and for MYC.
   - **Gate:** if the 9p21-region correlation is below 0.8, the H1 verdict can be no stronger than "Inconclusive", whatever the odds ratio.
   - **MYC:** if its correlation is below 0.8, secondary analysis 1 is labelled as possibly mis-measured.
   - **Why not re-centred.** The authors' values are not re-centred, and we hold only their window values, so the uncentred values are compared.
   - **How the expectation was set.** In the feasibility run (against three normals), our genome-wide profiles matched the authors' for the two arrays compared: Pearson 0.92 per marker and 0.99 over 1-Mb bins, slope 1.0. No window value was compared.
2. **Sex chromosomes.** For each array, the median re-centred log2 ratio on X. Expected: lower in the arrays annotated male than in those annotated female (Leiden). Reported as a table of medians by recorded sex; Munich has no recorded sex, and its X values are shown alone.

**Munich has no built-in validation.** No processed copy-number values, normal samples or sex annotations were published for it. Its arrays are checked only by:
- the same pipeline, which passed the Leiden checks;
- their noise and X/Y behaviour.

The gate above checks the pipeline on Leiden only.

## Outcome-free calibration (reported before any outcome result; no outcome is used)

**Question:** how well do cycle 15's RNA stand-ins track the copy number they stood in for? This shows what cycle 15 actually measured.

**Patients:** the 29 Leiden patients with both SNP6 (this cycle) and RNA in GSE33382 (Illumina, GPL10295, the same platform as GSE21257). Also, separately, the 11 who are in GSE21257, using the GSE21257 values exactly as cycle 15 used them.

**RNA measures** (cycle 15's definitions):
- **Probes:** cycle 1's rule (`tools/engine_cycle01_ramp1.py`: the probe with the highest mean expression; log2 if not already on a log scale).
- **MYC RNA.**
- **9p21 RNA loss score:** the negative of the mean of the CDKN2A and MTAP RNA z-scores.
  - In GSE33382, z-scores are taken across the 84 osteosarcoma biopsies; the 3 osteoblast samples are left out.
  - In GSE21257, they are taken across the 47 patients with a Huvos grade, as in cycle 15.
- **Probe availability:** all present in both matrices (MYC 1 probe, CDKN2A 3, MTAP 1).

**Copy-number measures:** this cycle's Leiden MYC value and 9p21 loss score (re-centred, per-cohort reference). Also, for reference, MTAP RNA against MTAP copy number, and CDKN2A RNA against CDKN2A copy number.

**Statistic:** Spearman correlation, with a 95% CI by Fisher's z, using the Bonett–Wright standard error √((1 + ρ²/2)/(n − 3)).

**Reading, fixed now:**

| Spearman ρ | We say the RNA measure… |
|---|---|
| 0.5 or more | tracks copy number well |
| 0.3 to under 0.5 | tracks it moderately |
| under 0.3 | tracks it poorly |

- For comparison, MYC copy number and MYC RNA correlate at 0.41 in TARGET-OS (`reports/Copy-number changes and the kinase-pill biomarker.md`).
- With 29 patients, the 95% CI spans roughly ±0.3, so only the broad band is informative.
- **Also reported, descriptively:** the RNA values of tumours with a likely deep 9p21 deletion (≤ −1.0).

## Verdict rules, fixed now (H1)

| Verdict | Rule |
|---|---|
| **Supported** | odds ratio above 1, with the whole 95% interval above 1 |
| **Refuted** | the upper end of the 95% interval is below 1.5 (an odds ratio of 1.5 per SD or more is ruled out), **and** the same holds with the flat arrays left out (secondary analysis 5, re-standardised) |
| **Inconclusive** | anything else |

**Two conditions are added to cycle 15's thresholds.**
- **The gate.** If built-in check 1 fails for 9p21 (Spearman below 0.8), the verdict is at most "Inconclusive".
- **Low-purity arrays.** A refutation driven by arrays with almost no tumour signal would not be a fair test, so "Refuted" must also hold without the flat arrays.
- **Wording.** Any refutation is worded "refuted as measured": by array copy number relative to the tumour's typical level, without a purity estimate.

Cycle 22 used a 98.33% interval because it tested three genes; this cycle tests one, so the interval is 95%.

## Power, stated before looking

- **Sample:** 66 patients, 31 poor responders, in two cohorts.
- **Simulation:** `power_sim.py` in the planning folder. 4,000 seeded runs (seed 23) per scenario, using the same model as above (within-cohort z-score, cohort term, Wald 95% interval). The table gives the chance of "Supported".

| True odds ratio per SD | Normal measure | Skewed measure (a tail of deep losses) | Half the Munich arrays flat | Without the 11 GSE21257 patients (55, 26 poor) |
|---|---|---|---|---|
| 1.0 (no effect) | 2% | 1% | 2% | 2% |
| 1.29 (cycle 15's 9p21 RNA estimate) | 15% | 12% | 11% | 14% |
| 1.5 | 34% | 27% | 23% | 26% |
| 1.75 | 55% | 46% | 38% | 45% |
| 2.0 | 72% | 62% | 53% | 62% |
| 2.56 (cycle 22's estimate) | 91% | 86% | 76% | 85% |

**What each verdict can mean:**
- **"Refuted"** happens in about 35% of runs if there is no effect at all. With a standard error of about 0.25 on the log scale, it needs an estimate of about 0.9 or below.
- **"Supported"** is likely only if the true effect is near 2 per SD or more.
- Cycle 22's 2.56 came from a test that just missed its rule, so it is probably an overestimate (our inference). A true effect nearer 1.5 would most likely end "Inconclusive".
- **Flat arrays** lower power further, as the table shows.

## Secondary analyses (reported, not used for the verdict)

1. **MYC copy number per within-cohort SD**, in the same model, with a 95% CI. Higher means a poorer response, as in cycles 15 and 22.
2. **Meta-analysis with cycle 22, fixed now.**
   - **Method:** inverse-variance fixed-effect pooling of the log odds ratio per SD, with DerSimonian–Laird random effects and I² also reported.
   - **Cycle 22's inputs** (from `data/engine/cycle22/summary.json`):
     - 9p21 loss: β = 0.93926, SE = 0.40266;
     - MYC: β = 0.17071, SE = 0.28944.
   - **Pooled for:** 9p21 loss (this cycle's H1) and MYC (secondary 1).
   - **Caveats stated in advance.**
     - Cycle 22's 9p21 result is what prompted this cycle, so the pooled 9p21 estimate is not an independent test. The verdict comes from this cycle alone.
     - **The two cycles' "per SD" are not the same unit.** Cycle 22's SD is across 50 tumours on a two-colour CGH array (0.63 log2 units for 9p21 loss). This cycle's is within each cohort on SNP6, with different ratio compression and tumour-cell content.
     - Pooling per-SD log odds ratios assumes that one SD marks a similar step in true loss on both platforms. That is not tested, so the pooled estimate is descriptive.
3. **Without the 11 Leiden patients also in GSE21257**, identified by L-ID: 55 patients, 26 poor. The z-scores are recomputed within cohort on the remaining patients.
4. **Each cohort alone.**
   - An unadjusted logistic model per cohort (Leiden 30, Munich 36).
   - The two estimates pooled by inverse-variance weighting, cycle 15's method, as a check on the one-model estimate.
5. **Array quality.**
   - Without flat arrays.
   - Without noisy arrays.
   - Each re-standardised within cohort on the arrays that remain.
6. **Rank-based version.** Normal scores within each cohort (Blom's offset, (rank − 3/8)/(n + 1/4), average ranks for ties), then per SD. This checks that a few deep deletions do not drive the result.
7. **Other windows and genes.**
   - The 9p21 region without the ±100 kb flanks (99 markers).
   - CDKN2A alone and MTAP alone (±100 kb), each per SD of loss.
   - **Focal measure.**
     - **How it is computed.** Take the re-centred log2 ratios of the 156 markers within CDKN2A ±100 kb, in genome order. Compute the running median over 25 consecutive markers, then take its minimum. The negative of that minimum is the focal loss score.
     - **Scaling:** the score is z-scored within cohort, and its effect is per SD in the same model.
     - **Why.** A small deletion covering less than half the window can be missed by the window median and caught by this measure.
8. **Adjusted for genome-wide copy-number spread**, as in cycle 22: each array's median absolute deviation of re-centred autosomal log2 ratios, z-scored within cohort and added to the model.
9. **Binary calls**, with cycle 22's thresholds unchanged:
   - **Calls:** 9p21 relative loss (< −0.621) and likely deep deletion (≤ −1.0); MYC amplification (≥ 1.0) and lenient gain (≥ 0.585).
   - **Reported:** a 2 × 2 table per cohort with Fisher's exact p, and a Mantel–Haenszel odds ratio across the two cohorts with its 95% CI (Robins–Breslow–Greenland).
   - **Caveat:** SNP6 ratios are compressed differently from cycle 22's array, and a tumour-median reference under-calls common losses. These calls are descriptive.
10. **Frequencies at diagnosis**, by cohort, over all 76 arrays, with Wilson 95% CIs:
    - 9p21 relative loss and deep deletion;
    - MYC amplification;
    - shown against cycle 22 and TARGET-OS.
11. **Flat-array status against response.**
    - A 2 × 2 table per cohort with Fisher's exact p, and a Mantel–Haenszel odds ratio with its 95% CI.
    - **Why.** If biopsies with few tumour cells differ in response, leaving them in or out could bias the result.
12. **Noise floor in flat arrays.**
    - The SD, across the flat arrays, of the 9p21 region value and of the focal measure, against the same SDs across the other arrays, by cohort.
    - **Why.** Flat arrays show little true copy-number change, so their spread approximates how much of the measure's variation is noise.

## Predictions, recorded before the data

In `PREDICTIONS.md`:
- **P60:** H1 (9p21 copy-number loss) is supported under the 95% rule, pooled over the two cohorts (25%).
- **P61:** In the Leiden patients with both measures, cycle 15's 9p21 RNA loss score tracks 9p21 copy-number loss well (Spearman ρ of 0.5 or more) (30%).

These were first set at 30% and 40%, then lowered after the consultation below.

## Second-model consultation (December 8, 2026)

Under the model protocol, the second model reviewed this plan before it was committed. The full record is in `consultation.md` beside this file.

**Its recommendation:** run the cycle, with required changes. All were made:
1. **Built-in check 1 is now a gate.** A 9p21 Spearman below 0.8 against the Leiden authors' values caps H1 at "Inconclusive".
2. **"Refuted" is restricted.** It must also hold without the flat arrays, and it is worded "as measured".
3. **Three secondary analyses added:** the focal CDKN2A running-median measure, flat-array status against response, and the noise floor in flat arrays.
4. **Disclosures added:**
   - the Munich abstract names CDKN2A as possibly prognostic;
   - the Leiden abstract reports that instability predicts metastasis-free survival;
   - 29 Leiden patients are in GSE42352;
   - the meta-analysis pools unlike SD scales;
   - Munich has no built-in validation.
5. **A rule for non-convergence and separation** (Firth's method).
6. **Disk:** all CEL and signal files go to `/dev/shm` via `--dest`; `fetch.py` fails without its manifest and removes partial files.

**Its view of the predictions:**
- **P60:** 30% is slightly high; it would say 25%.
- **P61:** it would say 30%, because CDKN2A RNA follows RB1 status as well as 9p21 copy number. Tumours that have lost RB1 often express CDKN2A highly even with one copy (general knowledge), which weakens the correlation.

**What was done about the predictions:** both lowered to the consultant's values.
- **P60 to 25%.** Cycle 22's estimate is probably inflated, and the gate adds a second way to miss "Supported".
- **P61 to 30%.** The RB1 point is a good one and was not weighed in the first estimate.

## Deviations

**2026-12-08 (run).** No departure from the analysis above that affects the verdict. Details the plan left open, fixed in `tools/engine_cycle23_9p21_response.py` before any per-array value was computed (except the flat-rule reference, fixed before processing finished; see below):
- **Files.** All six small files and all 79 CEL files matched the sizes and SHA-256 values in the manifest. The planning `fetch.py` and manifest are in `tools/` as `engine_cycle23_fetch.py` and `engine_cycle23_manifest.json` (the manifest unchanged). The planning folder's `pipeline/` scripts were not committed with this plan; the reader and processing code is now in `tools/snp6_cel.py` and `tools/snp6cn.py`, with the same steps, and the feasibility-only scripts are not kept.
- **Noise (DLRS)** is computed in genome order within each chromosome, as `thresholds_fixed_before_processing.txt` says. The feasibility figures (0.35–0.45) had been computed in array (CDF) order against the normal controls; in genome order against the per-cohort reference the values are 0.18–0.40. Both rules (failure above 0.80; noisy above 1.5 times the cohort median) were applied unchanged: no array failed, one Munich array was noisy.
- **Flat rule reference.** The 0.08 cut-off was calibrated against the three normal controls, but the plan's log2 ratios use the per-cohort tumour-median reference, against which a nearly normal array shows the mirror image of its cohort's common changes. Rule fixed in the script before processing finished: use the per-cohort reference unless it misclassifies one of the five feasibility arrays (OS_005 and OS_016 flat; GSM820994, GSM820995 and OS_011 not). It did not (OS_005 0.074, OS_016 0.075; the others 0.136–0.165), so the per-cohort reference was used: 8 flat arrays (1 Leiden, 7 Munich; 5 with a response). Against the normal controls 11 would be flat (8 with a response); leaving those 8 out is reported as an unplanned, descriptive check (1.48, 95% CI 0.82–2.66).
- **Population SD** (as in the feasibility run) is used for the flat measure; ddof 1 everywhere else.
- **Calibration probes (GSE33382)** were chosen by cycle 1's rule over the 84 tumour biopsies, the 3 osteoblast samples left out as for the z-scores. They are the same three probes as cycle 15's choice in GSE21257.
- **Rank-based scores** are z-scored within cohort after Blom's transform, so the effect is per SD.
- **Firth fallback:** every maximum-likelihood fit converged with all coefficients and SEs below 10, so it was not used.
- **Cochran's Q** for the two cohorts (Q 3.71, p = 0.054) is reported beside the planned I² (73%), descriptively.
- **Focal measure:** the running median uses only full 25-marker windows (132 windows over the 156 markers).
- **Secondary 12:** Leiden has one flat array, so no SD across flat Leiden arrays exists; the Munich figures are reported.
