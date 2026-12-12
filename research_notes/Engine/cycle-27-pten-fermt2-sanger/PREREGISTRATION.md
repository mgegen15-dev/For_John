# Engine cycle 27: in the Sanger Institute's CRISPR screens, do cancer cell lines that have lost PTEN depend more on FERMT2?

*Pre-registered December 12, 2026. This file is committed to git before the analysis; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

*What was read before this file was committed. No FERMT2 value, and no other dependency value, was read from any file for this plan. The Sanger file that carries the test (`essentiality_matrices.zip`, below) has not been downloaded: only its file listing (read from the end of the zip with an HTTP range request), its `_ReadMe.txt` and the header row of `01_corrected_logFCs.tsv` (the 325 cell-line names, fetched by a range request and cut at the first line break) were read. Everything else read was annotation, gene-change data or screen bookkeeping:*

- *Cell Model Passports (Sanger), downloaded December 12, 2026 into `data/engine/cycle27/raw/` (not committed): `model_list_latest.csv` (names, synonyms, tissue, MSI status, Broad identifiers), `cnv_summary_latest.csv.gz` (copy-number category per gene) and `mutations_summary_latest.csv.gz` (coding mutations in cancer genes). From these, PTEN, BRAF and KRAS status was worked out for the Project Score lines, the 26 PTEN-lost lines below were seen by name, and the tissue counts in "Power" were made. HTTP headers (size, date) were read for other files in the same folder.*
- *DepMap 24Q4 screen bookkeeping, downloaded the same day: `CRISPRScreenMap.csv` and `ScreenSequenceMap.csv` (which screens, from which library, make up each line's row of the CRISPR file). Also read: the 24Q4 README already on disk, the row names (line identifiers) of the 24Q4 `CRISPRGeneEffect.csv`, and the PTEN column of `OmicsCNGene.csv`, to find which Project Score lines were among cycle 8's 18 PTEN-deleted lines.*
- *Project Score release 2 (`Project_Score2_fitness_scores_Sanger_v2_Broad_21Q2_20240111.zip`, on disk since cycle 26): its `ReadMe.txt` and the four header rows of the fold-change file (model name, model id, source, QC). No value row was read.*
- *Already public in this project: cycle 8's report and its results row for PTEN loss with FERMT2 (lineage-adjusted difference −0.40 in DepMap's CRISPR screens, 18 deleted lines; −0.34 in the RNAi screens, 8 lines; mean score −1.19 in deleted lines against −0.61 in the rest; in bone and soft-tissue sarcoma lines +0.35 on 2 deleted lines). Cycle 9's report, which says that PTEN "gave no hits" when loss was defined more broadly (see "What is already known").*

## Why this question

Cycle 8 scanned DepMap for weaknesses that go with the gene losses and gains seen in osteosarcoma. Of its fourteen replicated pairs, one was neither a known pair, nor a tumour depending on its own amplified gene, nor a likely artefact, nor in a paper we could find: cancer cell lines that have lost PTEN by deletion depended more on FERMT2 (kindlin-2, a protein that helps cells grip their surroundings). About 5% of osteosarcomas have lost PTEN. The pair rests on 18 lines in one screen and 8 in the other, and the report said it "needs testing in an independent dataset before anyone treats it as real". This is Research Queue question 18.

FERMT2 has no drug. Whatever this cycle finds, it is a question about cancer cells in a dish, mostly not osteosarcoma. No patient is studied, and nothing here is a reason to ask for, change or stop a treatment.

## What is already known, and how independent this test can be

**The Sanger screens are already inside cycle 8's data.** DepMap's 24Q4 CRISPR file, which cycle 8 used, is built by Chronos from Broad's own screens *and* Sanger's Project Score screens (the 24Q4 README: "Achilles combined with Sanger's Project SCORE (KY Cas9 library) screens"). From `CRISPRScreenMap.csv`, 315 of the 1,178 lines in that file include a Project Score screen, and for 119 of them it is the only screen.

**Project Score (2019 release, Behan et al., Nature 2019):** 324 lines (325 columns; HT-29 appears twice). 322 map to exactly one Cell Model Passports model (the two HT-29 columns match no name, T-T matches two). Of the 322:

- 311 had their Project Score screen in cycle 8's CRISPR file (195 with a Broad screen as well, 116 without);
- 1 was in cycle 8's file through a Broad screen only;
- 10 were not in cycle 8's file at all. None of the 10 has lost PTEN.

**Project Score release 2 (Pacini et al., Cancer Cell 2024):** 350 Sanger-screened lines. 309 had a Project Score screen in cycle 8's file, 6 a Broad screen only, and 35 were not in it. Of the 41 not screened by Sanger in cycle 8's file, 22 have PTEN data and **one** has lost PTEN (NCI-H290, a lung line, by the rule below).

So a test on **new cell lines** is not possible with the Sanger data reachable here: there is one new PTEN-lost line. (Later DepMap releases may have screened new lines; that is not this cycle.)

**Cycle 8's own PTEN-lost lines in the Sanger screens.** Four of cycle 8's 18 PTEN-deleted lines have a Project Score screen: HCC1937, MC-IXC, SF539 and SW1088. The other 14 were screened by Broad only.

**Cycle 9 already looked at a broader PTEN loss, in the same DepMap data.** Cycle 9 defined PTEN loss as a damaging mutation, a deep deletion or near-absent RNA (146 lost lines in DepMap 24Q4) and scanned every gene. Its report says PTEN "gave no hits". A hit there needed a lineage-adjusted difference of −0.2 or lower *and* a false-discovery rate below 5%. So with 146 lost lines, among them cycle 8's 18 and most of the lines tested here, FERMT2 did not pass that bar. Cycle 9 kept only its hits, so the size of that difference is not on file, and it was not computed for this plan. This lowers what we expect (see "Predictions"). **The test is therefore not blind at project level.**

**What this cycle can test, and how it is independent.** Whether the pair holds in *other* PTEN-lost lines, measured in Sanger's screens and processed by Sanger's own pipeline:

1. **Different lost lines.** Cycle 8's 18 PTEN-deleted lines are removed. Every PTEN-lost line in the test was, in cycle 8, in the comparison group, so if they too depend more on FERMT2 that would have *weakened* cycle 8's result, not produced it. Most of the chance in a discovery scan sits in the small altered group (18 lines), not in the comparison group of over a thousand, so this removes the main route by which cycle 8's result could repeat by chance.
2. **Different processing.** The outcome is Sanger's 2019 gene-level fold change, corrected for copy number by CRISPRcleanR, from Sanger's screens alone. It does not go through Chronos and is not corrected jointly with Broad's screens. (Release 2 was corrected jointly with Broad's screens, so it is used only as a secondary analysis.)
3. **Different gene-change data.** PTEN status comes from Sanger's Cell Model Passports annotation, not from DepMap's copy-number file that defined cycle 8's groups.

What is **not** independent: the raw Sanger screens of nearly every line here, lost or intact, were part of DepMap's 24Q4 CRISPR file, so they fed cycle 8's comparison group and cycle 9's broader scan. The report must say "partly independent: different PTEN-lost lines and Sanger's own processing of screens that DepMap's file also contains", never "an independent screen" or "independent replication".

## Data

| Source | What | Lines |
|---|---|---|
| Project Score, 2019 release (Sanger; Cell Model Passports `essentiality_matrices.zip`, 241,487,762 bytes, dated April 10, 2019) | `01_corrected_logFCs.tsv`: CRISPRcleanR-corrected gene-level fold change, 17,995 genes; lower means the cells need the gene more | 322 lines mapped; 288 in the test |
| Project Score release 2 (Sanger and Broad combined; on disk since cycle 26) | Fold-change matrix, Sanger columns only. Secondary | 350 Sanger lines |
| Cell Model Passports annotation (downloaded December 12, 2026) | Names and synonyms, tissue, MSI status; PTEN, BRAF and KRAS copy number and mutations | all |
| DepMap 24Q4 (as used in cycle 8) | `AchillesCommonEssentialControls.csv` and `AchillesNonessentialControls.csv` (the Hart and Blomen reference lists, Figshare files 51063560 and 51063566), for scaling; the PTEN column of `OmicsCNGene.csv` and the row names of `CRISPRGeneEffect.csv`, to find cycle 8's lines | — |

The Cell Model Passports "latest" files are regenerated by Sanger from time to time. The copies this plan was written against have these sha256 values; the run checks them and stops if they differ:

- `model_list_latest.csv` 5e2868d7c063dfd83b8965cbab60f7531f5089968107999e316a2a38e07da6d9
- `cnv_summary_latest.csv.gz` 5154d0f67590be1ab646885b1a82da98433c21dff183500934e78e91de5a63e5
- `mutations_summary_latest.csv.gz` 6533fe8275d363962732f859b1b63487d376c4fc6327a4290add4efa0445b1b0
- `CRISPRScreenMap.csv` 668347965c7d5283da79ef7b6d315951d0cf6c5313551305971e8eec9503b3be
- `ScreenSequenceMap.csv` ed2cbceee14ed0955420fa87a77a9adeef1214ae08ffdd5dc02a069d4a70be83

The fetch script records the sha256 of `essentiality_matrices.zip` on first download.

## Definitions, fixed now

**Matching lines.** A Project Score column is matched to a Cell Model Passports model if its name, upper-cased with everything but letters and digits removed, equals the model's name or one of its synonyms treated the same way, for exactly one model. Unmatched or doubly matched columns are dropped (expected: the two HT-29 columns and T-T).

**PTEN data.** A line has PTEN data if it has a PTEN row in `cnv_summary_latest` and at least one row (any gene) in `mutations_summary_latest`. Lines without are dropped (expected: 11).

**Cycle 8's lines.** A line whose Broad identifier has DepMap 24Q4 PTEN relative copy number below 0.25 and a row in 24Q4's CRISPR file is one of cycle 8's 18 and is dropped from every test (expected in Project Score: HCC1937, MC-IXC, SF539, SW1088). Their Sanger values are described separately (secondary 6).

**PTEN lost.** Any one of:

- (a) **deletion:** a `Deletion` call for PTEN in `cnv_summary_latest`, from any source;
- (b) a **truncating mutation** (effect `nonsense`, `frameshift` or `ess_splice`) with variant allele fraction of 0.7 or more, from any source (most of the cell's copies carry it);
- (c) a truncating mutation in a line whose PTEN total copy number is 1 or less in any source (the other copy is gone);
- (d) **two or more different** truncating mutations (counted by protein change, or by cDNA change when the protein change is `p.?`).

**PTEN intact.** PTEN data, no `Deletion` call, and no PTEN mutation of any kind in `mutations_summary_latest`. A single-copy loss without a mutation counts as intact.

**Uncertain, left out of both groups:** a single truncating mutation that meets none of (b) to (d), or only missense, in-frame or other non-truncating PTEN mutations. Many PTEN missense changes disable the protein, but which ones is not settled from these files, and a single half-present truncating mutation, common in microsatellite-unstable lines, may leave a working copy.

**Expected counts** (from the annotation files, before any dependency value): 26 PTEN-lost (6 by deletion, 13 by (b), 1 by (c) only, 6 by (d) only), 262 intact, 19 uncertain, 4 of cycle 8's lines, 11 without data. The lost lines are: A172, HCC1395, HGC-27, OPM-2, SK-PN-DW, TMK-1 (deletion); CAS-1, COLO-684, D-542MG, EFO-27, EVSA-T, HCC70, LNZTA3WT4, MDA-MB-468, NCI-H1155, RL95-2, SF295, U-87-MG, U251 (b); LNCaP-Clone-FGC (c); CAL-51, KM12, LS-411N, OVK-18, SNG-M, TOV-21G (d). By tissue: brain 8, breast 5, endometrium 3, ovary 3, large intestine 2, stomach 2, and one each of blood, lung and prostate. Nine are microsatellite-unstable. None is an osteosarcoma line. Six of these lines had a PTEN deletion call from Sanger but DepMap relative copy number of 0.25 or more, so cycle 8 counted them as not deleted.

**Tissue.** Cell Model Passports `tissue` (17 tissues among the 288 lines).

**Outcome scale.** For each line, the fold change of every gene is rescaled so that the median of the reference non-essential genes is 0 and the median of the reference common-essential genes is −1: score = (x − median non-essential) / (median non-essential − median essential), using the genes of each DepMap list that are present in the file. This is the scale on which cycle 8's −0.2 threshold and −0.40 estimate were read (DepMap's Chronos scores are scaled the same way), so differences are comparable in rough size, not exactly.

## The model

For a gene g: OLS of the scaled score on PTEN-lost (1 or 0) plus tissue as fixed effects, on the lost and intact lines that have a value for g. The **estimate** is the coefficient of PTEN-lost (lost minus intact, adjusted for tissue); negative means the lost lines need the gene more. The 95% interval is the classical OLS t-interval, as in cycle 8.

## Step 0: assay checks, read before H1

Run and recorded first (`step0.json`). H1 is not computed until Step 0 is written.

- **G1, positive control.** BRAF p.V600E lines against lines with no BRAF mutation (other BRAF mutations left out), dependency on BRAF. Passes if the estimate is −0.20 or lower with the whole 95% interval below zero. Expected 12 V600E lines.
- **G2, positive control.** KRAS mutation at codon 12, 13 or 61 against lines with no KRAS mutation (other KRAS mutations left out), dependency on KRAS. Same pass rule. Expected 61 mutant lines.
- **G3, negative control.** The PTEN contrast of H1, on every reference non-essential gene present in the file (genes that cells should not need). Passes if no more than 10% of them have a two-sided p below 0.05. A failure would mean the contrast picks up something other than gene dependency, such as screen quality.
- **Data check.** FERMT2 must be a row of the file with values in at least 10 PTEN-lost lines. If it is missing, the result is "not testable".

If any of G1 to G3 fails, the verdict is **"assay failed"** and H1 has no reading. Both positive controls are textbook pairs reported by the Project Score paper; they show that the screens and the scaling work, not that PTEN loss is called correctly. No PTEN-specific control is used as a gate, because the expected partners (PIK3CB, AKT genes) did not show in cycles 8 and 9, so they cannot be relied on to pass (they are described under secondary 7).

## H1 and the verdict rules, fixed now

**H1:** PTEN-lost lines (by the rule above, cycle 8's lines removed) depend more on FERMT2 than PTEN-intact lines, adjusting for tissue, in the 2019 Project Score fold changes.

**Fewer than 10 PTEN-lost lines with a FERMT2 value: "uninformative"**, whatever the estimate. (26 are expected.)

| Verdict | Rule |
|---|---|
| **Supported** | All three: (a) estimate −0.20 or lower and the whole 95% interval below zero; (b) FERMT2's estimate is among the most negative 5% of all genes tested with the same contrast (genes with a value in at least 90% of the lines; FERMT2 included); (c) with any one PTEN-lost line left out and the model refitted, the estimate stays at −0.20 or lower and the whole 80% interval stays below zero |
| **Smaller effect** | The whole 95% interval below zero, but the estimate above −0.20 |
| **Refuted** | The 95% interval reaches zero or above, and its lower end is above −0.20 (no sign of more dependence, and a difference as large as cycle 8's threshold is ruled out) |
| **Inconclusive** | Anything else, including (a) met but (b) or (c) not; the report then says which: "not beyond what other genes show for this contrast" for (b), "does not hold when one PTEN-lost line is left out" for (c) |
| **Assay failed** | Any of G1 to G3 fails |

The −0.20 threshold is cycle 8's own threshold for a hit. Cycle 8's estimate of −0.40 is not the bar, because a discovery scan's winners overstate their size.

## Power, stated before looking

Simulated from the real design (`power_sim.py` beside this plan; 4,000 runs per row; 288 lines, 26 lost, 17 tissues; tissue effects and noise simulated, no dependency value used). Condition (b) cannot be simulated, so "Supported" rates are upper limits. The spread of FERMT2 scores in the Sanger data is not known before the data are opened. Cycle 8's published standard error implies a tissue-adjusted SD of about 0.42 in DepMap's scores; 0.30 and 0.60 bracket it. With SD 0.42 the 95% interval is about ±0.17.

| If the truth is (SD 0.42) | Supported | Smaller effect | Refuted | Inconclusive |
|---|---|---|---|---|
| no effect | 0.7% | 0.6% | 55% | 44% |
| every lost line −0.10 | 8% | 4% | 18% | 71% |
| every lost line −0.20 | 36% | 6% | 2% | 56% |
| every lost line −0.30 | 74% | 3% | 0.2% | 23% |
| every lost line −0.40 (cycle 8's estimate) | 96% | 0.5% | 0% | 4% |
| only the 6 deletion lines, −0.40 | 6% | 3% | 19% | 72% |
| only the 6 deletion lines, −0.80 | 28% | 4% | 2% | 66% |

- With SD 0.30, "no effect" is refuted 84% of the time and a −0.40 effect supported 99.6%; with SD 0.60, 32% and 84%. Heavy-tailed noise (t with 4 degrees of freedom) changes the SD 0.42 rows by less than 3 points.
- **If cycle 8's effect is real and as large in every PTEN-lost line, this test will almost certainly see it.** The expected outcome if there is no effect is "Refuted". A "Smaller effect" or "Inconclusive" result is weak evidence either way, and the report says so.
- **The deletion lines carry little of the test on their own.** Six of the 26 lost lines are deletions, the exact kind of loss cycle 8 scanned. If only those six depend on FERMT2, even at twice cycle 8's size, the test reaches "Supported" less than a third of the time and "Refuted" about a fifth. A deletion-only lean is therefore reported as its own number (secondary 1) and not read as a clean replication.
- **If the verdict is "Supported", the estimate overstates the effect**, because only an observed effect near the threshold or stronger can pass. The report says so beside any supported estimate.

## Secondary analyses (reported, not used for the verdict)

1. **Deletion lines only.** The same contrast restricted to the 6 PTEN-deletion lines against the intact group, described whatever H1 shows, because deletion is the loss type cycle 8 scanned.
2. **Microsatellite-unstable lines removed.** Nine of the 26 lost lines are microsatellite-unstable (Cell Model Passports `msi_status`), where a single truncating mutation is less likely to disable both copies; the contrast is repeated without them.
3. **Release 2 (joint Sanger and Broad processing).** H1's contrast on the release-2 fold-change matrix, Sanger columns only, with the same PTEN rule. Described as a check for consistency, not an independent test: this release was corrected jointly with Broad's screens, so it is closer to cycle 8's data.
4. **RNA, where available.** For lines with PTEN RNA in Cell Model Passports, whether the lost lines indeed have low PTEN RNA, as a check that the loss calls bite. (RNA is not required for the loss rule.)
5. **Osteosarcoma.** Cell Model Passports has few bone lines and the Project Score panel has essentially no osteosarcoma line with PTEN loss; any osteosarcoma line present is described one line at a time, labelled exploratory, with no verdict.
6. **Cycle 8's four lines in the Sanger screens.** The FERMT2 score of HCC1937, MC-IXC, SF539 and SW1088 (cycle 8's PTEN-deleted lines that Sanger also screened), described, not pooled with the test.
7. **The expected partners.** PIK3CB, AKT1, AKT2, AKT3, PIK3R2, MTOR under the same contrast, to see whether the canonical PTEN-loss dependencies show here, since they did not in cycles 8 and 9.
8. **FERMT1 and FERMT3**, FERMT2's family members, under the same contrast, described only.

## How the result will be read, fixed now

- **Supported:** cycle 8's PTEN loss–FERMT2 pair holds in different PTEN-lost cell lines, processed by Sanger's own pipeline. Reported as "partly independent support" with the limits above: about 26 lost lines, mostly brain, breast and gynaecological, none osteosarcoma; the Sanger raw screens were also inside cycle 8's data; FERMT2 has no drug. It raises, not settles, the case for a direct experiment. The queue question moves from "proposed" to answered, supported.
- **Refuted:** in these lines, PTEN-lost lines did not need FERMT2 more by cycle 8's threshold. Reported as "did not replicate in different PTEN-lost lines". Cycle 8's pair is then described as resting on its original 18 deleted lines and not holding in these others. Not called "the marker failed" and no patient claim is drawn.
- **Smaller effect:** the lost lines need FERMT2 somewhat more, but less than cycle 8's threshold. Reported as a weaker, same-direction lean.
- **Inconclusive (a real possibility):** recorded as inconclusive; cycle 8's pair is neither confirmed nor refuted.
- **Uninformative** (fewer than 10 lost lines) **or assay failed:** no reading of H1; the Step 0 result is reported.
- Whatever the verdict, the report gives cycle 9's finding that a broader PTEN loss gave no FERMT2 hit in DepMap's data, and notes that this test is not blind at project level.

## Wording rules for the report and for any text that cites it

1. Say "cancer cell lines in a dish, mostly not osteosarcoma", and that no patient was studied, each time the result is stated.
2. Never "an independent screen", "independent replication" or "two-screen result". Say "partly independent: different PTEN-lost lines, and Sanger's own processing of screens that DepMap's file also contains". Give the reason it is only partly independent (the raw Sanger screens were in cycle 8's CRISPR file).
3. A null or inconclusive result must not read as "the pair failed" without the number of lost lines and the power beside it. A supported result must say it rests on about 26 lines, mostly brain, breast and gynaecological, and that FERMT2 has no drug.
4. Do not cite the positive controls (G1, G2) as "the method works" without saying they test the screens and scaling, not the PTEN loss calls.
5. Any supported estimate carries the sentence that it overstates the true effect (see "Power"), and, if the 95% interval without any single lost line reaches zero, that the support rests largely on one line.
6. No per-patient claim, no medical advice, and nothing here is a reason to ask for, change or stop a treatment.
7. Public text that describes how the work was made and checked names the AI models by their official names, per `CLAUDE.md`; other public text keeps "frontier AI models". No researcher is named.
8. FERMT2's protein name (kindlin-2) and its role in cell adhesion may be given as background, cited to general knowledge, with no claim that it is a target in osteosarcoma.

## Consultant at a decision point

A separate session that did not draft this plan will review it before the analysis is run, say what it would do differently, and its advice, what was done about it, and the model that gave it will be recorded in `consultation.md` beside this file (per the model protocol). This plan is committed without that file; `consultation.md` is added in a later commit, before the analysis is run.

## Predictions, recorded before the data

In `PREDICTIONS.md`:

- **P69:** In the 2019 Project Score CRISPR fold changes, PTEN-lost cancer cell lines (the rule above; cycle 8's 18 PTEN-deleted lines removed, about 26 lost lines) depend more on FERMT2 than PTEN-intact lines, adjusting for tissue: verdict "Supported" (estimate −0.20 or lower, the whole 95% interval below zero, FERMT2 among the most negative 5% of genes for this contrast, and holding when any one lost line is left out). Probability 35%. Lower than a coin because cycle 9 already found that a broader PTEN loss gave no FERMT2 hit in DepMap's data, and because none of cycle 8's 18 original lines is in this test.
- **P70:** The two positive controls pass (BRAF V600E lines depend more on BRAF; KRAS-mutant lines depend more on KRAS; each estimate −0.20 or lower with the whole 95% interval below zero). Probability 90%. A check that the screens and scaling work.

## Files for the run

- `tools/engine_cycle27_fetch.py`: downloads `essentiality_matrices.zip` and the Cell Model Passports annotation files into `data/engine/cycle27/raw/` and checks the shared files against the sha256 values recorded above. (Written after this file is committed.)
- `power_sim.py` (beside this plan): the power simulation above.
- The analysis script is written after this file is committed.

## Deviations

*(none yet)*
