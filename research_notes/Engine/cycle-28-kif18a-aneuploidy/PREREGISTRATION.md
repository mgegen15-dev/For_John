# Engine cycle 28: are highly aneuploid / whole-genome-doubled cancer cell lines more dependent on KIF18A?

*Pre-registered December 12, 2026. This file is committed to git before the analysis; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

*This cycle replaces the held cycle 27 (PTEN / FERMT2 in the Sanger screens), which was pre-registered but, by the owner's decision, not run. Cycle 27's plan stays on its branch; the predictions it tentatively reserved (P69, P70) were never committed to `main`, so this cycle uses those numbers for its own predictions. Research Queue question 18 (PTEN / FERMT2) stays "proposed".*

## What was read before this file was committed

No KIF18A dependency value, and no effect size for either test, was read, printed or computed, from `CRISPRGeneEffect.csv` or from the DEMETER2 file, in preparing this plan. The test is therefore genuinely blind to its own outcome. Everything read was group-defining data, dataset structure, or this project's own public hit lists:

- **`OmicsSignatures.csv`** (DepMap 24Q4): the grouping columns `WGD`, `Aneuploidy` and `Ploidy`. The group counts in this plan were verified from this file, restricted to the 1,178 lines in `CRISPRGeneEffect.csv` (see "Definitions").
- **`CRISPRGeneEffect.csv`**: the identifier column only (column 0, the 1,178 cell-line ModelIDs), read to intersect with the grouping data and to build the power simulation's panel. **No gene-effect value, and in particular no KIF18A value, was read.**
- **`D2_combined_gene_dep_scores.csv`** (DEMETER2 combined RNAi): the header row only (the 712 cell-line column names), read to build the RNAi panel. **No dependency value, and in particular no KIF18A row, was read.** `D2_sample_info.csv` (line annotation) was read in full.
- **`Model.csv`**: `OncotreeLineage`, `OncotreePrimaryDisease`, `CCLEName`, `PatientID`, `GrowthPattern`, and the full column list (to check for a per-line growth-rate measure; there is none — see "Confounders").
- **`OmicsSomaticMutationsMatrixHotspot.csv`**: the BRAF, KRAS, NRAS and TP53 columns, to size the Step 0 controls and the TP53 covariate (BRAF-hotspot 89, KRAS-hotspot 176, NRAS 56, TP53-hotspot 586 within the CRISPR cohort). The damaging-mutation and copy-number files for TP53 were **not** read for this plan; they are read at run time.
- **This project's own hit lists**, to state independence: `data/engine/cycle08/hits.csv` and `data/engine/cycle09/hits.csv`. **KIF18A is in neither.** Cycle 8 and cycle 9 anchored on named single-gene lesions (amplifications of CDK4, CCNE1, MDM2, GLI1, SETDB1, KIT and others; deletions at CDKN2A/MTAP/PTEN; and the tumour-suppressor losses RB1, TP53, ATRX, PTEN, NF1), scanning dependency genes genome-wide; neither keyed on a karyotype-wide feature, and neither returned KIF18A.
- `data/engine/depmap/raw/README.txt` (for a growth-rate measure; none is present).

## Why this question

Whole-genome doubling (WGD) and high aneuploidy are among the most common events in osteosarcoma, whose genomes are heavily rearranged and frequently near-tetraploid. KIF18A is a mitotic kinesin that cancer cells with extra chromosomes and centrosomes rely on to build a stable bipolar spindle; near-diploid cells tolerate its loss. It is an actively pursued drug target: KIF18A inhibitors have entered clinical trials. If the dependency of aneuploid / WGD+ cells on KIF18A holds in these public screens, it points to a class of osteosarcomas that a KIF18A inhibitor might reach, and names the lines on which a direct experiment could be run.

This cycle asks the part of the question that cancer cells in a dish can answer: across hundreds of lines (mostly not osteosarcoma), are WGD+ lines, and more aneuploid lines, more dependent on KIF18A in a genome-wide CRISPR knockout screen, and does the same hold in a second, RNA-interference screen?

**What this cycle cannot test, declared before the data are opened.**

- **Osteosarcoma patients.** Every unit is a cell line; most are lung, lymphoid, brain and other cancers. DepMap has about 36 bone lines. No patient is studied. Nothing here is a reason to ask for, change or stop a treatment.
- **A drug.** This is a dependency screen (gene knockout and knockdown), not a test of any KIF18A inhibitor. A genetic dependency need not translate into drug response.
- **Causation, or the mechanism.** WGD and aneuploidy travel with many other things (TP53 loss, tissue, growth rate). The plan adjusts for what the public data allow and tests whether the association survives; it cannot prove the karyotype itself is the cause.

## How independent this test is

Two separate questions of independence, both answered plainly in every report.

- **Independent of this project's own work: yes.** Cycles 8 and 9 scanned DepMap for dependencies that go with named single-gene lesions. KIF18A is in neither hit list, and neither cycle used WGD or aneuploidy as an anchor. This cycle keys on a genome-wide karyotype feature and one pre-specified dependency gene, drawn from the external literature, not from a For John scan.
- **Independent of the field's prior work: the CRISPR arm is not.** The published reports that aneuploid and whole-genome-doubled cancer cell lines are selectively dependent on KIF18A were built substantially on DepMap / Project Achilles CRISPR screens — the same screens that `CRISPRGeneEffect.csv` contains. **So H1 (the CRISPR arm) re-derives a published analysis of the same data; it is labelled "not blind at field level" in every report, and a "Supported" H1 is confirmatory, not an independent test.** The DEMETER2 RNAi arm (H2) is more independent: a different assay (RNA interference, from a different screening effort), with lines only partly overlapping the CRISPR panel. H2 is the arm that carries this cycle's prediction.

Because of this, the design treats the CRISPR arm as the primary, best-powered read on magnitude and the RNAi arm as the replication that carries weight, and records a prediction only for the replication and the assay gate (see "Predictions").

## Data

| Source | What | Lines |
|---|---|---|
| DepMap 24Q4 CRISPR (`CRISPRGeneEffect.csv`, as used in cycles 8–10) | Chronos gene-effect score for KIF18A and every gene; more negative means the cells need the gene more | 1,178; 948 with a WGD call (697 WGD+, 251 WGD−) |
| DEMETER2 combined RNAi (`D2_combined_gene_dep_scores.csv`, the copy used in cycles 5–8) | Gene dependency score; more negative means more dependent. A different assay | 712; 514 mapped and with a WGD call (402 WGD+, 112 WGD−) |
| DepMap 24Q4 karyotype signatures (`OmicsSignatures.csv`) | `WGD` flag and the continuous `Aneuploidy` score (0–39), plus `Ploidy` | 1,607 of all lines scored; 948 within the CRISPR cohort |
| DepMap 24Q4 (`Model.csv`, `OmicsSomaticMutationsMatrixHotspot.csv`, `OmicsSomaticMutationsMatrixDamaging.csv`, `OmicsCNGene.csv`) | Lineage, patient identifiers, growth pattern; mutation and copy number for the controls and the TP53 covariate | — |
| DepMap reference gene lists (`AchillesCommonEssentialControls.csv`, `AchillesNonessentialControls.csv`; the Hart and Blomen reference lists, DepMap 24Q4 Figshare files 51063560 and 51063566) | Common-essential and non-essential gene sets, for the Step 0 scale check and the essentiality-confound guard | — |

The CRISPR, RNAi, signatures, `Model.csv`, mutation and copy-number files are already on disk under `data/engine/depmap/raw/`. The two reference control-gene lists are the only files this cycle downloads; `tools/engine_cycle28_fetch.py` (written after this file is committed) fetches them and records and checks the sha256 of every file this plan was written against, stopping if any differs.

## Definitions, fixed now

**Primary biomarker: whole-genome doubling (binary).** A line is **WGD+** if `OmicsSignatures.csv` column `WGD` equals 1, **WGD−** if it equals 0. Lines with no WGD call (NaN) are left out of the primary test. WGD is chosen as primary over the continuous aneuploidy score because it is the exact dichotomy the published KIF18A-vulnerability literature uses, it is a single pre-defined call needing no threshold chosen by us, and it gives two large groups (697 vs 251 in the CRISPR cohort). The continuous aneuploidy score is the pre-specified secondary biomarker (below), so the result does not hinge on one coding choice.

- Verified counts, within the 1,178 lines of `CRISPRGeneEffect.csv`: WGD+ 697, WGD− 251, no call 230; a continuous aneuploidy score for 948 (the same 948 that are WGD-scored).

**Secondary biomarker: aneuploidy score (continuous).** `OmicsSignatures.csv` column `Aneuploidy` (an arm-level aneuploidy count, 0–39; median 20, IQR 12–25 within the cohort), used as a continuous predictor, standardised to mean 0 and SD 1 across the panel, and additionally as a high-vs-low split at the cohort median as a descriptive cross-check. Reported, not used for the primary verdict.

**Outcome.**
- H1 (CRISPR): the KIF18A column of `CRISPRGeneEffect.csv` (Chronos gene effect), on its own scale.
- H2 (RNAi): the KIF18A row of `D2_combined_gene_dep_scores.csv` (DEMETER2 score), on its own scale.
- A line enters a panel only if it has a KIF18A value in that assay and a WGD call. Negative outcome values mean more dependence in both assays.

**One unit per patient.** Lines from the same patient (`Model.csv` PatientID) with the same WGD status are averaged into one unit (the mean outcome) before scoring, as in cycle 26. DEMETER2 columns (CCLE_ID) are mapped to ModelID via `Model.csv` CCLEName; columns that do not map are dropped (expected: 11 of 712).

**Lineage.** `Model.csv` `OncotreeLineage`. In the CRISPR cohort the 948 WGD-scored lines span 30 lineages, 26 of which contain both WGD+ and WGD− lines; in the RNAi cohort the 514 scored lines span 25 lineages, 20 with both groups.

**TP53 status (covariate), cycle 9's rule.** TP53 is **altered** if its damaging-mutation matrix or hotspot matrix is above zero, or its relative copy number (`OmicsCNGene.csv`) is below 0.25; **intact** if all three are measured and none holds; otherwise **unknown**. Carried as a three-level fixed factor so no line is dropped from the primary.

## Confounders and how each is handled

Aneuploidy / WGD co-varies with TP53 status, lineage and growth rate, and a KIF18A association could ride on any of them. Set before any outcome is seen:

1. **Lineage** — adjusted in the primary model (fixed effects). A within-lineage permutation and a leave-one-lineage-out refit (below) guard against a result that is really a lineage contrast.
2. **TP53 status** — adjusted in a pre-specified confounder model (M2 below); a "Supported" verdict requires the effect to survive it.
3. **Growth rate** — *checked, not invented.* **There is no per-line continuous growth-rate or doubling-time measure in this repository.** `Model.csv` carries only `GrowthPattern` (a categorical adherent / suspension / mixed / unknown field: 921 / 161 / 55 / 41 in the CRISPR cohort), and `OmicsSignatures.csv` has no growth measure. Growth rate is therefore **not** adjusted directly. It is addressed three ways: (i) the **essentiality-confound guard** in Step 0 — the WGD contrast applied to reference common-essential and non-essential genes, so that a WGD+ group that merely scores more dependent on everything (as faster- or slower-cycling lines can in a fixed-length screen) is caught; (ii) the **genome-wide specificity** condition (b) of "Supported" — KIF18A must stand out among all genes for this contrast, which a general growth artefact would not produce; (iii) a reported **sensitivity model** adding `GrowthPattern` as a crude categorical proxy, labelled in the report as "a growth *pattern*, not a growth rate". The limitation is stated in every report.

## The model

For an outcome y (KIF18A score) in one assay:

- **M1 (primary):** OLS of y on WGD (1 = WGD+, 0 = WGD−) plus lineage as fixed effects, on the WGD+ and WGD− units with a KIF18A value. The **effect d** is the WGD coefficient (WGD+ minus WGD−, lineage-adjusted) divided by the SD of the lineage-adjusted outcome, with a classical t-based 95% interval. **Negative d means WGD+ lines are more dependent.** The raw adjusted difference, in gene-effect units, is reported beside d.
- **M2 (confounder model):** M1 plus TP53 status as a fixed factor.

The same model and d scale are used for the secondary aneuploidy predictor (continuous, standardised; the coefficient is per SD of aneuploidy), for both assays, and for the Step 0 controls.

## Step 0: assay checks, read before H1 or H2

Run and recorded first (`step0.json`); H1 and H2 are not computed until Step 0 is written. Each assay (CRISPR, RNAi) has its own Step 0.

**Scale check (the assay works).** Across the cohort, the median gene-effect of the reference **common-essential** genes must be **−0.5 or lower** (Chronos common-essentials sit near −1; DEMETER2 common-essentials are strongly negative), and the median of the reference **non-essential** genes must be **within ±0.1 of 0**. This confirms the scale's orientation (negative = dependent).

**Biomarker-dependency positive controls (the gate).**

| Control | Lines with the change | Dependency gene | Expected mutant lines (CRISPR) |
|---|---|---|---|
| C1 | BRAF hotspot (overwhelmingly p.V600E; hotspot matrix > 0) | BRAF | 89 |
| C2 | KRAS hotspot (codon 12/13/61; hotspot matrix > 0) | KRAS | 176 |

- Each is read with the same model (dependency gene effect on mutation status, lineage-adjusted; mutant vs lines with no hotspot in that gene). **Detected** if d ≤ −0.2 with the whole 95% interval below zero.
- **The gate passes if the scale check passes and both C1 and C2 are detected. If it fails, that assay's hypothesis is "assay failed" and gets no verdict.** Both are textbook dependencies, extremely robust in DepMap; requiring both, rather than one of several, keeps the gate strict.

**Essentiality-confound guard (reported, read in Step 0, not part of pass/fail).** The WGD contrast (M1) is applied to every reference common-essential gene and every reference non-essential gene. If the **median WGD d across the common-essential genes is −0.2 or lower** (the same direction and the threshold size), the report must say beside the verdict that WGD+ lines score more dependent on common-essential genes generally, so KIF18A's association cannot be cleanly separated from a general dependency / growth confound. The distribution of non-essential-gene WGD d is reported as a null band.

## Hypotheses and verdict rules, fixed now

**H1 (primary assay, CRISPR, "not blind at field level"):** WGD+ lines are more dependent on KIF18A than WGD− lines, adjusting for lineage.

**H2 (replication, DEMETER2 RNAi, more independent):** the same, in the RNAi assay. H2 carries the prediction.

**Uninformative floor.** If an assay has fewer than **30 WGD+ or fewer than 30 WGD− units** with a KIF18A value, or fewer than **10 lineages containing both groups**, that hypothesis is reported **"uninformative"** whatever the estimate. (CRISPR 697 / 251 / 26 and RNAi 402 / 112 / 20 are all well above this; the floor guards against an unexpected shortfall of KIF18A-measured lines.)

| Verdict | Rule (applies to H1 and to H2, each in its own assay) |
|---|---|
| **Supported** | All four: **(a)** d (M1) ≤ −0.2 and the whole 95% interval below zero; **(b)** KIF18A is among the most negative 5% of all genes tested with the same WGD contrast (genes with a value in at least 90% of the panel's lines; KIF18A included) — the genome-wide specificity / empirical-null guard; **(c)** with any one lineage dropped and M1 refitted, d stays ≤ −0.2 and the whole 80% interval stays below zero (no single lineage carries it); **(d)** the effect persists under TP53 adjustment (M2: d ≤ −0.2, whole 95% interval below zero) **and** a within-lineage permutation gives a two-sided p below 0.05 |
| **Smaller effect** | The whole 95% interval is below zero, but d is above −0.2 (a real, same-direction effect smaller than the threshold) |
| **Refuted** | The lower end of the 95% interval is above −0.2 (a difference of 0.2 SD or more, in the dependent direction, is ruled out; this covers no effect and the opposite direction) |
| **Inconclusive** | Anything else. If (a) holds but a later condition fails, the report says which: "not beyond what other genes show for this contrast" (b); "driven by one lineage" (c); "explained by TP53 status" or "not robust to a within-lineage permutation" (d) |
| **Assay failed** | That assay's Step 0 gate fails |

The −0.2 threshold is the project's standard for a dependency difference (cycles 8–10, 26). A "Supported" H1 is reported as confirmatory of a published analysis of the same CRISPR data; the weight of this cycle rests on H2 and on whether the two assays agree.

## Power, stated before looking

Simulated from the real design (`power_sim.py` beside this plan; 20,000 runs per row; real lines, lineages and WGD status; outcomes simulated as standard-normal noise with a shift added to WGD+ units; conditions (b) and (d) cannot be simulated outcome-free, so "Supported" rates are upper limits). Because d is the lineage-adjusted difference divided by the SD of the lineage-adjusted outcome, the standard-normal scale is exact for d and the simulated shifts are in SD units.

**H1, CRISPR:** 948 units, 697 WGD+, 251 WGD−, 30 lineages; the 95% interval is about ±0.16 SD; "Refuted" needs an observed d above about −0.04 (i.e. essentially no effect).

| If the truth is | Supported | Smaller effect | Refuted | Inconclusive |
|---|---|---|---|---|
| no effect | 0.3% | 1.7% | 67% | 32% |
| every WGD+ unit −0.10 SD | 5% | 11% | 22% | 62% |
| −0.15 SD | 15% | 17% | 9% | 60% |
| −0.20 SD | 33% | 17% | 3% | 47% |
| −0.30 SD | 77% | 6% | 0.1% | 16% |
| −0.40 SD | 97% | 0.5% | 0% | 2% |
| −0.50 SD | 100% | 0% | 0% | 0.1% |

**H2, DEMETER2 RNAi:** 514 units, 402 WGD+, 112 WGD−, 25 lineages; the 95% interval is about ±0.24 SD.

| If the truth is | Supported | Smaller effect | Refuted | Inconclusive |
|---|---|---|---|---|
| no effect | 1.7% | 0% | 37% | 61% |
| −0.10 SD | 10% | 0% | 12% | 78% |
| −0.15 SD | 19% | 0% | 6% | 75% |
| −0.20 SD | 32% | 0% | 3% | 66% |
| −0.30 SD | 64% | 0% | 0.2% | 36% |
| −0.40 SD | 88% | 0% | 0% | 12% |
| −0.50 SD | 98% | 0% | 0% | 2% |

- **The CRISPR arm is well-powered**: a true effect of −0.3 SD is "Supported" about three-quarters of the time, and "Refuted" is practically unreachable unless the true effect is essentially absent — so a "Refuted" H1 would be a real surprise against the published literature. Because of the tight interval, an effect between −0.15 and −0.2 SD often lands "Smaller effect".
- **The RNAi arm is noisier and genuinely uncertain**: "Supported" reaches a majority only once the true RNAi effect is about −0.3 SD or stronger. RNA interference gives a weaker, partial knockdown than CRISPR knockout, so the true RNAi effect may be smaller than the CRISPR one even if the biology is real. This is why P70 is set at 55%, not higher.
- **If a verdict is "Supported", its estimate overstates the true effect**, because only an observed d at or beyond the threshold can pass. The report says so beside any supported estimate.
- Part C of the simulation confirms the two gate controls (89 and 176 mutant lines) are large enough that a textbook dependency of 0.3 SD or more is detected with high power; detection is not the risk here. The risk is the opposite — large groups give tight intervals, so a trivial, confounded shift can clear (a), which is exactly why conditions (b), (c) and (d) are required.

## Secondary analyses (reported, not used for the verdicts)

1. **Continuous aneuploidy** (standardised) in place of WGD, same model, both assays; coefficient per SD of aneuploidy. Also an aneuploidy high-vs-low split at the cohort median.
2. **WGD and aneuploidy together** in one model, to see whether the binary WGD call carries anything beyond the continuous score.
3. **TP53-stratified**: the WGD contrast within TP53-altered lines only and within TP53-intact lines only (if each stratum clears the floor), since WGD is strongly confounded with TP53 loss.
4. **Ploidy** as a continuous predictor, as a cross-check that the signal tracks genome content.
5. **GrowthPattern** added to M1 as a crude categorical proxy for growth (labelled "a growth pattern, not a growth rate").
6. **Osteosarcoma / bone lines** (about 36): the KIF18A score and WGD status of each bone line, described one line at a time, labelled exploratory, with no verdict. A resource for a laboratory choosing lines.
7. **Agreement of the two assays**: for lines in both, whether KIF18A score and WGD status point the same way (descriptive).
8. **Rank-based normal scores** of the outcome in place of the raw score, both assays, as a robustness row (the DEMETER2 score is not exactly bell-shaped).
9. **Leave-one-lineage-out** estimates listed for the largest lineages (Lung, Lymphoid, CNS/Brain, Head and Neck), to show the result is not one tissue.

## How the result will be read, fixed now

- **H1 Supported and H2 Supported:** WGD+ cancer cells in a dish are more dependent on KIF18A across two assays. Reported as "confirmatory for the CRISPR arm (the published analysis used these same screens) and supported in the more independent RNAi assay", with the limits: most lines are not osteosarcoma; this is a dependency screen, not a drug test; the essentiality-confound guard result is given beside it. A direct experiment in the bone lines of secondary 6, and a reading of the aneuploidy/WGD status of osteosarcoma tumours, become reasonable to propose. Research Queue: a new question is opened.
- **H1 Supported, H2 not supported:** the CRISPR arm reproduces the published result in its own data, but the more independent RNAi assay does not confirm it. Reported with the sentence that the dependency was not confirmed in a second assay, and not described as independently established.
- **H2 Supported, H1 not supported:** unexpected (H1 is on the discovery data); reported as such, with scrutiny of both Step 0 gates.
- **H1 Refuted:** a real surprise against the published literature; reported plainly, with the question of whether the DepMap 24Q4 WGD calls or the Chronos scores differ from the data the published work used. Not called "the marker failed".
- **Smaller effect / Inconclusive (a real possibility for H2):** recorded as such; the association is neither confirmed nor refuted in that assay.
- **Uninformative or assay failed:** no reading of that hypothesis; the Step 0 result is reported.
- Whatever the verdict, the report states that H1 is not blind at field level, gives the essentiality-confound guard result, and notes that no per-line growth-rate measure was available to adjust for growth directly.

## Wording rules for the report and for any text that cites it

1. Say "cancer cell lines in a dish, mostly not osteosarcoma", and that no patient was studied, each time the result is stated.
2. H1 (CRISPR) is always labelled "not blind at field level: the published KIF18A–aneuploidy dependency was built on these same DepMap CRISPR screens", with the reason. Never call the two arms "independent replication"; say "a second assay (RNA interference), largely overlapping cell lines".
3. This is a gene-dependency screen (knockout and knockdown), not a test of any KIF18A inhibitor. Do not write that a drug was tested, or that patients with the change "respond".
4. A null, smaller-effect or inconclusive result must not read as "the marker failed"; give the number of lines and the power beside it.
5. Any supported estimate carries the sentence that it overstates the true effect, and the essentiality-confound guard result beside it.
6. No per-patient claim, no medical advice; nothing here is a reason to ask for, change or stop a treatment.
7. Public text that describes how the work was made and checked names the AI models by their official names, per `CLAUDE.md`; other public text keeps "frontier AI models". No researcher is named.
8. KIF18A's role (a mitotic kinesin that aneuploid cells with extra chromosomes and centrosomes rely on for a stable spindle) may be given as background, cited to general knowledge, with the note that KIF18A inhibitors are in clinical trials; no claim that it is an established osteosarcoma target.

## Consultant at a decision point

Per the model protocol, a separate session that did not draft this plan will review it before the analysis is run, say what it would do differently, and its advice, what was done about it, and the model that gave it will be recorded in `consultation.md` beside this file. This plan is committed without that file; `consultation.md` is added in a later commit, before the analysis is run. This cycle's author and checker models will be named in its audit record and, when the cycle is published, in `HOW_THIS_WAS_MADE.md`, taken from the session logs after the sessions end.

## Predictions, recorded before the data

In `PREDICTIONS.md`:

- **P69:** In the DepMap 24Q4 CRISPR gene-effect data, the Step 0 gate passes — the scale check passes (reference common-essential genes strongly negative, reference non-essential genes near zero) and both biomarker-dependency controls are detected (BRAF-hotspot lines depend more on BRAF; KRAS-hotspot lines depend more on KRAS; each lineage-adjusted d ≤ −0.2 with the whole 95% interval below zero). Probability 90%. A check that the screen and the scale work.
- **P70:** In the DEMETER2 combined RNAi data — a different assay from the CRISPR screens on which the published KIF18A–aneuploidy dependency was built — WGD+ cancer cell lines are more dependent on KIF18A than WGD− lines, adjusting for lineage and TP53 status: verdict "Supported". Probability 55%. Lower than the CRISPR arm's likely result because RNA interference gives a weaker, partial knockdown, the RNAi effect may be smaller than the CRISPR one, and the WGD− group is 112 lines; the simulation reaches "Supported" a majority of the time only at a true RNAi effect of about −0.3 SD or stronger.

**No prediction is recorded for the CRISPR primary (H1).** Its likely answer is largely known: the published KIF18A–aneuploidy / WGD dependency was established in these very screens, so a "Supported" H1 would re-derive that published analysis rather than forecast a new result. (This follows cycle 26, which recorded no prediction for its arm that was not blind at project level.)

## Files for the run

- `tools/engine_cycle28_fetch.py`: downloads the two reference control-gene lists (DepMap 24Q4 Figshare 51063560 and 51063566) and records and checks the sha256 of every file this plan was written against. Written after this file is committed.
- `power_sim.py` (beside this plan): the power simulation above.
- The analysis script is written after this file is committed.

## Deviations

*(none yet)*
