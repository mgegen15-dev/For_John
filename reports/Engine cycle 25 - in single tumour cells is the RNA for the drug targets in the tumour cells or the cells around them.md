# Engine cycle 25: in osteosarcoma tumours profiled one cell at a time, is the RNA for the project's drug targets found mainly in the malignant cells or in the normal cells around them?

*Run December 8, 2026. The twenty-fifth cycle of the For John research engine. Pre-registration: `research_notes/Engine/cycle-25-single-cell-target-location/PREREGISTRATION.md`, committed at commit `4167efc` before any panel gene was read by cell type, with the record of the reviews of the plan before the commit (all made by the planner's own model, in separate sessions) in `consultation.md`, the public planning notes and the cell-calling code (`pipeline/`) beside it. Script: `tools/engine_cycle25_single_cell_targets.py`. Results: `data/engine/cycle25/`. Research only; not about any patient's treatment.*

## Summary

Several of the project's leads rest on RNA measured in whole pieces of tumour, which mix tumour cells with fibroblasts, blood-vessel cells and immune cells. This cycle re-analysed public single-cell RNA data that other laboratories produced (36 patients, 38 samples, five GEO series) to ask which cells carry the RNA for the project's target genes. Tumour cells were told apart from normal cells by the copy-number changes they carry, inferred from their RNA. The main comparison is between the malignant cells of each patient and the same sample's non-malignant connective-tissue cells (fibroblasts and similar cells). Only 10 patients (primary tumours and recurrences) had enough of both.

- **Assay controls (evaluated first, as the plan orders, before any panel gene was read):** the cycle is **not uninformative**. Controls C2, C3, C3b and C4 passed, and 22 patients passed quality control (8 needed). The negative control C5 passed. The dynamic-range control C6 passed. **The positive control C7 failed**: the dividing-cell genes MKI67 and TOP2A, expected higher in malignant cells, gave 2.01-fold (97.5% interval 0.52–7.76) and did not reach the class "mainly tumour cells". So the comparison did not show that it can detect a known difference, and a class "both" for a primary gene would have counted as "Inconclusive".
- **H1, LRRC15 (lead 5): Inconclusive.** Class "undetermined". In 10 patients, the pooled ratio of LRRC15's share of RNA in malignant cells to its share in the connective-tissue cells was 0.48-fold (97.5% interval 0.16–1.41). It leaned towards the connective-tissue cells (lower in malignant cells in 7 of 10 patients), but the interval includes equal levels. LRRC15 RNA was above the background level in malignant cells in 9 of 10 patients and in the connective-tissue cells in 8 of 10. Across all 22 patients with malignant cells, the compartment with the highest LRRC15 level was the malignant cells in 14 of 22, but in the 10 patients who had connective-tissue cells it was those cells in 7 (the other 12 had none that could be measured). Against immune and blood-vessel cells, LRRC15 was 11- to 23-fold higher in malignant cells (descriptive).
- **H2, CD276 (B7-H3): Inconclusive.** Class "undetermined". 0.68-fold (97.5% interval 0.34–1.35) in 10 patients, above background in both compartments in 8 of 10. The compartment with the highest CD276 level was most often the blood-vessel cells (13 of 22 patients).
- **Lead 2 (KDR, the VEGFR2 gene), pre-set reading:** VEGFR2 (KDR) RNA was found in blood-vessel cells and was not above background in malignant cells (21 patients; malignant cells against blood-vessel cells 0.003-fold, 95% interval 0.002–0.005).
- **Predictions:** P64 (LRRC15 "Supported", given 25%) and P65 (CD276 "Supported", given 15%) were both wrong.

**How to read the labels.** Every number here is **(our calculation)** from open data unless marked otherwise. All of it is RNA from dissociated cells, not protein, and not tissue staining.

## What was tested

- **Data.** Five public GEO series of osteosarcoma single-cell RNA (raw counts per gene and cell): GSE152048 (11 patients), GSE162454 (6), GSE299023 (6), GSE318840 (8) and GSE270231 (5 patients with lung metastases). 307,520 cells in the files; 234,253 passed quality control. 31 of 38 libraries passed the library gate.
- **Patients.** The primary set is the 27 patients whose sample was a primary tumour or a recurrence. 22 of them had a passing library with at least 50 malignant cells. 10 had at least 50 malignant cells and at least 50 non-malignant connective-tissue cells (8 primary tumours and 2 recurrences, from three of the cohorts: 4, 3 and 3 patients). Lung metastases (9 patients) are described only.
- **Chemotherapy, from each cohort's own record.** Of the 10 patients in the main comparison, 6 have chemotherapy on record: for 5 the record says it came before the sample, and for 1, a recurrence, the record lists chemotherapy without dates. 4 had none. Of the 22 patients with malignant cells, 9 had it before the sample, 1 without dates, 12 none. Patients without recoverable connective-tissue cells could not be measured.
- **Malignant cells.** Called from inferred copy number by two methods: one written for this cycle, and one built on the public package infercnvpy. The two methods are not independent: they share one decision rule and differ in how the copy-number profile is built. A cell is malignant only if both say so. The call is calibrated on immune and blood-vessel cells; its error rate on normal connective-tissue cells cannot be measured in these data, and control C3b is the nearest check. Copy-number inference from RNA cannot see small amplifications, so no link between amplification and expression is drawn.
- **The comparator.** Non-malignant cells in clusters that make collagen and are not immune, blood-vessel, lung-lining, mural (pericyte and smooth-muscle) or muscle cells. It holds fibroblasts and any other normal connective-tissue cell, such as bone-lining or stem-cell-like stromal cells, from the tumour and from normal tissue removed with it. Fibroblasts that sat in clusters with tumour cells were left out, so the fibroblasts that most resemble tumour cells are under-represented; this could make a fibroblast gene look more tumour-specific than it is.
- **Measure.** For each patient and gene, L = log2 of the gene's share of all reads in the malignant cells over its share in the connective-tissue cells (0.5 added to each count). L compares shares of a cell's RNA, not amounts per cell. Patients were pooled with a random-effects model (Hartung–Knapp interval). Two primary genes, so 97.5% intervals; the other 15 genes are descriptive, with 95% intervals.
- **Background.** RNA from burst cells ends up in every droplet. A gene counts as "above background" in a compartment only if its reads exceed twice the level expected from that RNA, estimated from genes the compartment should not make (PTPRC and PECAM1 for tumour and connective-tissue cells), and the excess is unlikely by chance.
- **Verdict rule, fixed in advance.** "Mainly tumour cells": at least 8 measurable patients, a pooled estimate of 2-fold or more, the whole 97.5% interval above 1-fold, higher in malignant cells in at least three-quarters of patients, and above background in malignant cells in at least three-quarters. "Mainly stromal fibroblasts" is the mirror image. "Both": the whole interval between 0.5- and 2-fold, above background in both in three-quarters of patients, and control C6 passed. Anything else is "undetermined". H1 and H2 are "Supported" only for "mainly tumour cells" with C5 passed, "Refuted" (with C5 passed) for "mainly stromal fibroblasts" or for "both" with C7 passed, and "Inconclusive" otherwise.
- **Power, stated in the plan (best case):** with 10 patients and a true 2-fold difference, "mainly tumour cells" was expected about half the time if patients were alike (between-patient SD 0.75) and about one time in four if they varied widely (SD 1.5). "Undetermined" was the most likely single result unless the true difference was about 3-fold or more (except with no true difference and patients alike, when "both" was most likely). The full power table is in the plan. The observed between-patient SD was 1.17 for LRRC15 and 1.15 for CD276.

## Assay controls (evaluated first, before any panel gene was read)

The script's controls stage wrote the controls to `data/engine/cycle25/controls.json`, and the file's checksum was recorded in the plan's Deviations section before the panel stage, which reads the panel genes, was run. The controls stage reads no panel gene, and the panel stage will not run without that file. Controls C1, C2, C3 and C3b had already been seen to pass when the plan was written, and their limits were set while those numbers were in view; this run checks that they reproduce. Only C4, C5, C6 and C7 were checks whose result was not known.

| Control | What it checks | Result | Rule |
|---|---|---|---|
| Pin | The cell calls reproduce the planning run exactly | Identical (SHA-256 of the pin file matched) | Must match, or be listed as a deviation |
| C1 | Library gate | 31 of 38 libraries pass (2 too few cells, 4 too few reference cells, 1 lung library with 18.5% of held-out reference cells called malignant) | Per library |
| C2 | Specificity: held-out immune and blood-vessel cells called malignant | Median 0.46% across 31 libraries (highest 6.8%) | **Passed** (below 2%) |
| C3 | Malignant cells carry gains of 1q, 6p, 8q and losses of 6q, 10q, 13q | G > 0 in 27 of 30 libraries (median +0.13); connective-tissue cells −0.04 to +0.03 | **Passed** (two-thirds) |
| C3b | The connective-tissue compartment does not carry the tumour's copy-number profile | Slope b ≤ 0.25 in 10 of 10 primary-set libraries (−0.09 to +0.11); lung −0.12 to +0.10 | **Passed** (80%) |
| C4 | Immune and blood-vessel marker RNA is low in malignant cells | PTPRC ratio ≤ 0.10 in 22 of 22 patients (median 0.02); PECAM1 in 21 of 21 (median 0.006). No patient excluded | **Passed** (75%) |
| C5 | Negative control: 11 housekeeping genes | Pooled ratio within 0.5- to 2-fold for 9 of 11; median log2 ratio −0.02 | **Passed** |
| C6 | Dynamic range: the measure can reach 4-fold both ways | Held in all 10 patients (1st percentile of L: median −3.9; 99th: median +4.6) | **Passed** |
| C7 | Positive control: MKI67 + TOP2A higher in malignant cells | 2.01-fold (97.5% interval 0.52–7.76), 10 patients | **Failed** (class "undetermined") |

- **Uninformative rule:** not triggered. C2, C3, C3b and C4 passed, and 22 primary-set patients passed quality control.
- **C5 detail.** The two genes outside ±1 were C1orf43 (+1.29) and PSMB4 (+1.15). Both lie on chromosome arm 1q, which is commonly gained in osteosarcoma; the plan said gene dosage alone would put them above 0.
- **C7 failing** means the comparison did not show here that it can detect a difference known in advance. It did not change either verdict, because neither primary gene was classed "both". It does mean that a result of "similar levels in both" could not have been read as a refutation.
- **Passing the other controls does not show that the test had power.** See the power statement above.

## Results

![Malignant cells against the same sample's non-malignant connective-tissue cells: pooled ratio of each gene's share of RNA reads, fold, log scale](../docs/figures/engine25_target_location.svg)

| Gene | Measurable patients | Pooled ratio, malignant over connective-tissue cells | Interval | Lower in malignant cells | Above background: malignant / connective-tissue | Class | Verdict |
|---|---|---|---|---|---|---|---|
| **H1: LRRC15** | 10 | **0.48-fold** | 0.16–1.41 (97.5%) | 7 of 10 | 9 / 8 of 10 | undetermined | **Inconclusive** |
| **H2: CD276** | 10 | **0.68-fold** | 0.34–1.35 (97.5%) | 7 of 10 | 9 / 9 of 10 | undetermined | **Inconclusive** |
| Control C7: MKI67 + TOP2A | 10 | 2.01-fold | 0.52–7.76 (97.5%) | 2 of 10 | 9 / 6 of 10 | undetermined | (control failed) |
| Control C5: median of 11 housekeeping genes | 8–10 | log2 −0.02 | — | — | — | — | (control passed) |

- **Why "undetermined".** For both genes the interval includes equal levels, so neither "mainly" class is reached. Neither is "both", because the interval runs below 0.5-fold.
- **Between-patient spread.** L ranged from −3.44 to +2.09 for LRRC15 and from −2.76 to +1.03 for CD276 (between-patient SD 1.17 and 1.15).
- **Among all genes.** In the same 10 patients, LRRC15's pooled ratio sat at the 11th percentile of the 11,883 genes measurable in at least 8 of them, and CD276's at the 22nd (secondary analysis 10, counting-noise intervals). The median gene was at +0.05 (log2).
- **Reads per cell.** Tumour cells gave more reads per cell than the connective-tissue cells in most patients (median 1.7 times as many; range 0.98 to 3.56 across the 10 patients), and cells with few reads were more often left uncalled. The mean number of LRRC15 reads per cell was 0.04 to 1.00 in malignant cells and 0.03 to 2.30 in the connective-tissue cells; for CD276, 0.12 to 2.16 and 0.09 to 3.32. A cell with no read of a gene is not a negative cell.

## Secondary analyses (not used for the verdict)

**All 17 genes, malignant cells against the connective-tissue cells (descriptive, 95% intervals; these genes carry no verdict).** "Not measurable": fewer than 8 measurable patients. "Not above background": the gene was above background in neither compartment in at least three-quarters of patients.

| Gene (lead) | Patients | Ratio (95% interval) | Descriptive class | Compartment with the highest level, most patients (of patients counted) |
|---|---|---|---|---|
| LRRC15 (5) | 10 | 0.48 (0.19–1.19) | undetermined | malignant cells (14 of 22); connective-tissue cells 7 (of the 10 with such cells) |
| CD276 | 10 | 0.68 (0.38–1.21) | undetermined | blood-vessel cells (13 of 22) |
| GPNMB | 10 | 0.47 (0.24–0.96) | undetermined (lower in malignant cells in 7 of 10 patients, and above background in the connective-tissue cells in 7 of 10; three-quarters needed) | myeloid cells (20 of 22) |
| PTK7 (6) | 10 | 1.02 (0.65–1.60) | undetermined (interval within 0.5- to 2-fold, but above background in both compartments in only 7 of 10 patients; three-quarters needed) | malignant cells (10 of 22); connective-tissue cells 6 (of the 10 with such cells) |
| KDR (2) | 7 | 0.66 (0.19–2.30) | not measurable | blood-vessel cells (21 of 22) |
| PDGFRA (2) | 10 | 0.32 (0.11–0.94) | mainly stromal fibroblasts | malignant cells (11 of 22); connective-tissue cells 8 (of the 10 with such cells) |
| PDGFRB (2) | 10 | 0.15 (0.04–0.53) | mainly stromal fibroblasts | mural cells (11 of 22) |
| KIT (2) | 5 | 1.44 (0.25–8.24) | not measurable | blood-vessel cells (15 of 20) |
| VEGFA (2) | 10 | 1.39 (0.75–2.58) | undetermined | myeloid cells (12 of 22); malignant cells 8 |
| MET (2) | 8 | 3.27 (0.86–12.49) | undetermined | blood-vessel cells (18 of 21) |
| CXCR4 (14) | 9 | 0.87 (0.53–1.41) | not above background | lymphoid cells (13 of 22); myeloid 8 |
| IL1A (1) | 4 | 0.47 (0.06–3.94) | not measurable | myeloid cells (14 of 14) |
| IL1B (1) | 8 | 0.51 (0.19–1.38) | not above background | myeloid cells (22 of 22) |
| IL6 (1) | 10 | 0.04 (0.01–0.14) | mainly stromal fibroblasts | spread: myeloid 6, connective-tissue 5, blood-vessel 4 (of 19) |
| CXCL8 (9) | 8 | 0.76 (0.38–1.51) | not above background | myeloid cells (20 of 22) |
| DKK1 (4) | 9 | 9.03 (2.94–27.7) | mainly tumour cells | malignant cells (19 of 21) |
| PTK2 (4) | 10 | 1.40 (1.05–1.86) | undetermined (interval within 0.5- to 2-fold, but above background in both compartments in only 7 of 10 patients; three-quarters needed) | blood-vessel cells (14 of 22) |

![Malignant cells against each other cell compartment: pooled log2 ratio of each gene's share of RNA reads](../docs/figures/engine25_compartments.svg)

- **Malignant cells against the other compartments (secondary analysis 2; descriptive, 95% intervals; 6 to 22 patients for the immune and blood-vessel compartments, 4 to 11 for mural cells).**
  - **LRRC15** was higher in malignant cells than in blood-vessel cells (11-fold, 5.3–23.5), myeloid cells (15-fold), osteoclasts (23-fold) and lymphoid cells (13-fold). Against mural cells: 3.8-fold (0.72–19.9).
  - **CD276** was lower in malignant cells than in blood-vessel cells (0.52-fold, 0.35–0.75) and mural cells (0.41-fold, 0.26–0.64), similar to myeloid cells and osteoclasts, and higher than in lymphoid cells (8.6-fold).
  - **PTK7** was 14- to 20-fold higher in malignant cells than in immune cells, similar to mural cells (1.02-fold) and 1.6-fold higher than in blood-vessel cells (1.09–2.39).
  - **GPNMB** was lower in malignant cells than in myeloid cells (0.13-fold) and osteoclasts (0.31-fold).
  - **KDR (lead 2), pre-set reading:** VEGFR2 (KDR) RNA was found in blood-vessel cells and was not above background in malignant cells. In 21 patients the ratio, malignant over blood-vessel cells, was 0.003-fold (0.002–0.005); KDR was above background in blood-vessel cells in all 21 and in malignant cells in 1. This is how engine cycle 26, which uses cell-line screens without blood vessels, is to be read.
  - **CXCR4 (lead 14)** was lower in malignant cells than in lymphoid cells (0.008-fold), myeloid cells (0.03-fold) and blood-vessel cells (0.05-fold), and was above background in malignant cells in no more than 1 patient in any comparison.
  - **IL1B, CXCL8 and IL1A (leads 1 and 9)** were lower in malignant cells than in myeloid cells (0.01-, 0.02- and 0.02-fold) and were rarely above background in malignant cells. **IL6** was lower in malignant cells than in the connective-tissue, mural, blood-vessel, myeloid and lymphoid cells, but not than in osteoclasts (1.43-fold, 0.53–3.85).
  - **DKK1 (lead 4)** was higher in malignant cells than in every other compartment (4.9- to 32-fold). Its descriptive class against the connective-tissue cells was "mainly tumour cells", and malignant cells had the highest level in 19 of 21 patients. This is a descriptive gene: the result is reported, not tested.
- **Share of all reads by compartment (secondary analysis 4).** In the 22 patients with malignant cells, a median of 70% of LRRC15 reads and 34% of CD276 reads came from malignant cells; in the 10 with connective-tissue cells, 22% and 8% came from those cells. These shares depend on which cells survive dissociation: tumour cells embedded in bone matrix are under-recovered and immune cells over-recovered.
- **Per cell (secondary analyses 5 and 6).** Thinned to 1,000 reads per cell, a median of 2.7% of malignant cells had any LRRC15 read (0% to 35%), against 0.3% expected from background, and 7.1% had a CD276 read (0.7% to 13.6%), against 0.9%. The share of malignant cells with no read did not exceed the share expected under uniform expression by more than 20 points in any patient for either gene. Few reads per cell make these shares low; they are not the share of cells that make the gene.
- **By group (secondary analysis 8; each group gives the number of patients and the range only; groups of fewer than 3 patients give the number only).** LRRC15, L by group: primary tumours 8 patients, −2.56 to +2.09; lung metastases: 3 patients, +0.90 to +3.46 (descriptive only, with lung fibroblasts as comparator); no chemotherapy 4 patients, −2.56 to −0.82 (all below 0); chemotherapy before the sample 6 patients, −2.42 to +2.09. The groups by chemotherapy and by cohort include the 3 patients with lung metastases; the chemotherapy-before-sample group is 5 patients of the main comparison and 1 lung metastasis. CD276 showed no clear pattern by group. These groups are small and overlap with cohort; no test was planned.
- **Sensitivity analyses (secondary analysis 9; 97.5% intervals; none changes a verdict).**

| Analysis | LRRC15: patients, ratio (interval) | CD276: patients, ratio (interval) |
|---|---|---|
| Main analysis | 10, 0.48 (0.16–1.41) | 10, 0.68 (0.34–1.35) |
| Never-used patients only | 5, 0.29 (0.06–1.36) | 5, 0.61 (0.12–2.97) |
| All lesions, lung metastases included | 13, 0.78 (0.27–2.27) | 13, 0.77 (0.43–1.36) |
| Primary tumours only | 8, 0.51 (0.15–1.77) | 8, 0.77 (0.45–1.31) |
| Method A calls alone | 10, 0.49 (0.17–1.41) | 10, 0.68 (0.35–1.34) |
| Method B calls alone | 11, 0.46 (0.17–1.27) | 11, 0.60 (0.31–1.15) |
| Connective-tissue and mural cells pooled | 14, 0.78 (0.26–2.38) | 14, 0.52 (0.30–0.88) |
| Muscle-class cells added back | 10, 0.48 (0.17–1.40) | 10, 0.69 (0.35–1.33) |
| Background-corrected | 10, 0.40 (0.10–1.60) | 10, 0.64 (0.25–1.62) |
| Leaving out GSE152048 | 6, 0.38 (0.08–1.91) | 6, 0.79 (0.46–1.35) |
| Leaving out GSE162454 | 7, 0.65 (0.12–3.39) | 7, 0.63 (0.24–1.64) |
| Leaving out GSE318840 | 7, 0.43 (0.12–1.49) | 7, 0.64 (0.24–1.69) |
| Leaving out the patient with one reference class | 9, 0.42 (0.13–1.38) | 9, 0.80 (0.50–1.28) |
| Without the 10-read minimum | 10, 0.48 (0.16–1.41) | 10, 0.68 (0.34–1.35) |
| Re-centred on the 11 housekeeping genes | 10, 0.40 (0.12–1.36) | 10, 0.56 (0.31–1.01) |

  - Leaving out GSE299023 changes nothing (it has no patient with connective-tissue cells).
  - With one patient left out (the one with a single reference class), CD276 would be classed "both" (0.80-fold, 0.50–1.28, 9 patients). This is a sensitivity analysis and changes no verdict; with control C7 failed, "both" would in any case count as "Inconclusive". Mixing of the two compartments pulls the ratio towards 1-fold, which favours "both".
  - Unweighted checks: LRRC15 mean L −0.99 (t-test p = 0.13), CD276 −0.55 (p = 0.13); 3 of 10 patients above 0 for each (sign test p = 0.34).
- **Cells (secondary analysis 11).** In the 31 passing libraries: 59,337 malignant cells, 5,679 non-malignant connective-tissue cells, 3,670 mural, 9,034 blood-vessel, 50,040 myeloid, 14,629 osteoclast and 20,652 lymphoid cells; 40,417 ambiguous and 6,545 unassigned cells were in no compartment. In the 10 patients of the main comparison: 97 to 6,785 malignant cells and 126 to 1,089 connective-tissue cells each. Per passing library (31 libraries; median, then range): 6,815 cells passed quality control (1,699 to 19,149); malignant cells 1,389 (14 to 6,785); myeloid 1,075 (0 to 6,433); lymphoid 252 (0 to 4,167); osteoclasts 250 (0 to 3,605); blood-vessel 237 (0 to 1,181); ambiguous 231 (33 to 9,734); unassigned 33 (0 to 1,711); mural 26 (0 to 754); connective-tissue 0 (0 to 1,089; 14 libraries had any); lung-lining 0 (0 to 795); muscle-class 0 (0 to 50); cells set aside by the cell-calling code 116 (0 to 2,522). Median reads per cell, per library (median across the libraries that had the cells, then range): malignant cells 12,991 (1,819 to 45,253; 31 libraries), osteoclasts 11,837 (1,598 to 41,040; 21), connective-tissue cells 5,699 (1,680 to 20,073; 14), mural 4,006 (1,242 to 16,892; 16), blood-vessel 3,974 (1,261 to 16,891; 29), myeloid 3,781 (1,232 to 11,542; 30) and lymphoid cells 2,416 (1,076 to 4,120; 21); ambiguous cells 4,788 (1,375 to 22,475; 31), cells set aside by the cell-calling code 2,380 (1,232 to 48,901; 19), unassigned 2,161 (1,022 to 18,061; 27), lung-lining 2,681 (1,723 to 3,665; 4); muscle-class cells were in 2 libraries. Groups of fewer than 4 libraries give no median and fewer than 3 the number only.

## What this means

- **For lead 5 (LRRC15):** this cycle could not say whether LRRC15 RNA is higher in osteosarcoma tumour cells or in the sample's non-malignant connective-tissue cells (fibroblasts and similar cells). In the 10 patients with both, the estimate leaned towards the connective-tissue cells (0.48-fold, 97.5% interval 0.16–1.41), with wide spread between patients. What the data do show, descriptively, is that LRRC15 RNA was found in both compartments and above background in tumour cells in 9 of 10 patients, and that it was far lower in immune and blood-vessel cells. So the bulk-tumour LRRC15 signal most likely comes from tumour cells and connective-tissue cells together, not from immune or blood-vessel cells (our inference). This is RNA, not the surface protein that drugs bind.
- **For CD276 (B7-H3):** also undetermined (0.68-fold). Its RNA was found in tumour cells, connective-tissue cells and especially blood-vessel cells, in line with what is reported in other cancers (general knowledge stated in the plan).
- **For lead 2:** VEGFR2 (KDR) RNA was in blood-vessel cells, not above background in malignant cells. If the protein follows the RNA, which these data cannot show, the VEGFR2 route would run through blood vessels rather than tumour cells (our inference). Cycle 26's cell-line screens, which have no blood vessels, cannot test that route.
- **For CXCR4 (lead 14, Research Queue question 8) and the inflammatory signals (leads 1 and 9):** in primary tumours and recurrences, CXCR4 RNA sat in immune cells, IL1B, CXCL8 and IL1A in myeloid cells, and IL6 in several non-malignant cell types. So bulk-tumour measures of these genes probably reflect non-malignant cells, as the project's reports had warned (our inference; dissociation over-recovers immune cells).
- **For lead 4 (DKK1):** descriptively, DKK1 RNA was higher in tumour cells than in the sample's non-malignant connective-tissue cells (9.0-fold, 95% interval 2.9–27.7, 9 patients), and malignant cells had the highest level in 19 of 21 patients, among the cell types measured. DKK1 was a descriptive gene, so this is not a tested result.
- **No view on any trial or treatment.** "LRRC15 RNA is mainly in stroma" would not mean a drug against LRRC15 cannot work, since an antibody-drug conjugate can act through neighbouring cells; and "more in tumour cells" would not mean it will work. Nothing here is a reason to ask for, change or stop a treatment.
- **What this is.** A re-analysis of data that other laboratories produced. The project did not test a drug, stain tissue or study a patient. It is closer to tissue staining than whole-tumour RNA, but it measures RNA in dissociated cells.

## Limits

- **Few patients.** The main comparison rests on 10 patients from three laboratories, treated as independent (see the leave-one-cohort-out rows). 12 of the 22 patients with malignant cells had no recoverable connective-tissue cells and could not be measured; those who could may differ (more stroma, more often after chemotherapy).
- **The positive control failed.** The pooled estimate for the dividing-cell genes was 2.0-fold higher in malignant cells (97.5% interval 0.52–7.76); patients varied widely (between-patient SD 2.14), so the interval included equal levels. Dividing normal cells may sit in clusters with tumour cells and be left out of the comparator, which should have favoured a pass. It limits what "no difference" could have meant.
- **Purity of the comparator.** Malignant cells miscalled as normal would pull every ratio towards 1-fold. Controls C3b and C6 found no sign of this, but neither can rule out a small share. The copy-number call is calibrated on immune and blood-vessel cells only.
- **RNA shares, not amounts.** L compares a gene's share of each cell type's RNA. Tumour cells gave more reads per cell, and cells with few reads were more often left uncalled.
- **Dissociation.** Which cells survive dissociation differs by type, so shares of reads by compartment are not shares of the tumour.
- **Not blind for every gene.** Cycles 2 and 11 had published per-sample values for LRRC15, CD276, GPNMB, PTK7 and CXCR4 (and, in cycle 11, other genes) in "tumour-classed" cells for 5 of the 10 patients, and the project's reports had discussed which cells make several panel genes (see the plan's header). The never-used patients alone gave the same direction for both primary genes (5 patients; no class with fewer than 8).
- **Models.** The plan and the reviews of it before the commit ran on one frontier AI model, in separate sessions; the last changes to the plan and its planning notes (two rounded figures in each, and the record of the re-check that asked for them), worded by its third re-check, were applied on the other model when the plan was committed. The analysis, this report, the first independent checks of both and the check before publication ran on that other model, the checks in separate sessions that had none of the analyst's context. So at each stage the author and the checkers were the same model, which the project's rules have allowed since December 8, 2026 (see `PROCESS.md`, rule 2). The models are named in `HOW_THIS_WAS_MADE.md`, and the check before publication is recorded in `research_notes/Audit/audit_V_cycles_25_26_2026-12-08.md`.

## Predictions

- **P64: wrong.** LRRC15 was not supported: class "undetermined", 0.48-fold (97.5% interval 0.16–1.41) in 10 patients; H1 Inconclusive. Given 25%.
- **P65: wrong.** CD276 was not supported: class "undetermined", 0.68-fold (97.5% interval 0.34–1.35) in 10 patients; H2 Inconclusive. Given 15%.

## Deviations

None that affects a verdict. Recorded in the plan's Deviations section:
- **Order of the controls file.** The plan says the controls file is committed before any panel gene is read. The analyst could not commit; instead the file's SHA-256 was recorded in the plan before the panel stage ran, and the panel stage refuses to run without it. The file is committed with the results.
- **Details the plan left open,** fixed in the script before the controls stage was run (the script as it now stands reproduces the controls file exactly): the bootstrap's draw order and n − 1 variance; background levels for pooled comparators; compartments for the method-A-alone and method-B-alone analyses rebuilt with the plan's rules; the variance of the background-corrected ratio; which patients count in secondary analyses 3 and 4; counting-noise variance for the all-gene context (secondary analysis 10). They enter the within-patient variances of H1, H2, C5 and C7 and the sensitivity analyses, but change no rule, threshold or class.
- **Secondary analysis 8** gives, for each group, the number of patients and the range only, as the plan says (no median, which with 3 patients would be one patient's value); a group of fewer than 3 patients gives the number only. The first version also gave medians; it was corrected after the independent check.
- **Secondary analysis 11** was at first incomplete; the per-library cell counts and median reads per cell of every compartment were added after the independent check (the number of libraries and the range, with a median where 4 or more libraries had the cells, and the number only where fewer than 3 did). No other number changed.
- **A script edit after the first panel run.** After the first panel run the script was edited (the subtitle text of the first figure only); the summary file was byte-identical before and after, and the controls file reproduces its recorded checksum.
- **The pin reproduced exactly,** so no stage-1 deviation was needed.

## Re-running

- `python3 tools/engine_cycle25_single_cell_targets.py fetch` downloads the count matrices, GENCODE v32 and the GEO text records (about 2.4 GB, 5 minutes) into `data/engine/cycle25/raw/` (not in git) and checks each against `tools/engine_cycle25_manifest.json`.
- Stage 1 needs infercnvpy 0.7.0: `python3 -m venv --system-site-packages <dir>`, then `<dir>/bin/pip install infercnvpy==0.7.0`. Then `<dir>/bin/python -I tools/engine_cycle25_single_cell_targets.py stage1` (about 9 minutes on 4 cores), `controls` (about 2 minutes) and `panel` (under 2 minutes), or no argument for all three. Versions used: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pandas 2.3.3, infercnvpy 0.7.0, scanpy 1.12.6, anndata 0.14.0, numba 0.68.1.
- Outputs: `data/engine/cycle25/controls.json`, `results.csv` and `summary.json`, and `docs/figures/engine25_target_location.svg` and `engine25_compartments.svg`. They hold aggregate results only; per-patient values stay in `data/engine/cycle25/raw/`.
- The cell-calling code is in the plan's folder (`pipeline/`), used unchanged; the script checks its SHA-256 values before it runs.

## Data sources and credit

- **NCBI GEO GSE152048:** single-cell RNA of 11 osteosarcoma lesions. Paper: PubMed 33303760 (paper, full text; only keyword-searched sentences were read before the run).
- **NCBI GEO GSE162454:** 6 primary osteosarcomas before chemotherapy. Paper: PubMed 34367994.
- **NCBI GEO GSE299023:** 6 primary biopsies before treatment. Paper: PubMed 40647416.
- **NCBI GEO GSE318840:** 8 patients, fixed-RNA probe-based single-cell profiling (registry record; no paper found).
- **NCBI GEO GSE270231:** lung metastases, 5 patients. Paper: PubMed 39540841.
- **GENCODE release 32:** gene positions (EBI).
- **infercnvpy** (public Python package): the copy-number matrix of method B.
- Earlier results quoted from this project: engine cycles 2 and 11, and the reports named in the plan's header.

## Change log

- 2026-12-08: cycle run and reported. Assay controls evaluated first: not uninformative; C2, C3, C3b, C4, C5 and C6 passed; C7 failed. H1 (LRRC15) Inconclusive, 0.48-fold (97.5% interval 0.16–1.41), class "undetermined"; H2 (CD276) Inconclusive, 0.68-fold (0.34–1.35), class "undetermined"; 10 patients. Pre-set lead-2 reading: KDR RNA in blood-vessel cells, not above background in malignant cells. P64 and P65 wrong. No deviation affecting a verdict.
- 2026-12-08: an independent check corrected the report before publication. Secondary analysis 8 now gives each group's number of patients and range only (the medians of groups of 3 were single patients' values); secondary analysis 11 now gives every compartment's per-library cell counts and median reads per cell; corrected the reason PTK2 and PTK7 are "undetermined", the number of patients in the comparisons with immune and blood-vessel cells (6 to 22, not 13 to 22), the lowest C3b slope (−0.09, not −0.10), the reading of which compartment had the highest LRRC15 level, the make-up of the chemotherapy groups, the list of genes published earlier, and two sentences that went beyond the data (VEGFR2 and the inflammatory signals, now marked as our inference). No verdict or prediction changed.
- 2026-12-08: a second independent check found that secondary analysis 11 gave median reads per cell for only 7 compartments; it now also gives them for ambiguous, set-aside, unassigned and lung-lining cells, and the number of libraries with muscle-class cells (2). No verdict, prediction or other number changed.
- 2026-12-08: a third independent check corrected two descriptions of secondary analysis 11: the Deviations entry now says medians are given where 4 or more libraries had the cells, and the change log no longer says median reads per cell are given for muscle-class cells (only the number of libraries, 2, is). No verdict, prediction or number changed.
- 2026-12-08: before publication, wording tightened after the last independent check: the failed positive control is described by its pooled estimate and the spread between patients (between-patient SD 2.14), without the unmeasured "few dividing cells"; "well above background" became "above background in 9 of 10 patients"; the power statement gives the plan's exception; the limit on models now describes the checks actually made. No number, verdict or prediction changed.
- 2026-12-08: the independent check before publication found no wrong number or verdict and re-ran the controls and panel stages byte for byte. Wording corrected: the Refuted rule now carries its C5 condition; the IL6 sentence now includes lymphoid cells and the osteoclast exception; the controls-file sentence says who recorded the checksum; "more reads per cell" is now "in most patients"; the plan's reviews are no longer called a second-model consultation; the claim about tissue staining was softened; the limit on models now includes the plan's last corrections and the check before publication. No number, verdict or prediction changed.
