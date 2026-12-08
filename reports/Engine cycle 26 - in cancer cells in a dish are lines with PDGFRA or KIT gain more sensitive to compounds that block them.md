# Engine cycle 26: in cancer cells grown in a dish (mostly not osteosarcoma), are lines with an amplified and switched-on PDGFRA or KIT gene more sensitive to compounds that block those proteins, and is their RNAi score for PDGFRA lower?

*Run December 8, 2026. The twenty-sixth cycle of the For John research engine. Pre-registration: `research_notes/Engine/cycle-26-kinase-pill-cell-screens/PREREGISTRATION.md`, committed at commit `4167efc` before any drug-response or dependency value was compared between lines with and without the gene change, with the record of the reviews in `consultation.md` beside it. Script: `tools/engine_cycle26_kinase_pill_cells.py`. Results: `data/engine/cycle26/`. A re-analysis of screens that other laboratories ran. Research only; no patient was studied, and nothing here is about any patient's treatment.*

## Summary

Lead 2 of this project asks whether extra copies of a block of chromosome 4q12 (the genes KDR, KIT and PDGFRA) or of VEGFA predict who benefits from the kinase pills used in relapsed osteosarcoma. This cycle asks the part of that question that cancer cells in a dish can answer, in a re-analysis of screens that other laboratories ran: are cell lines with an amplified and switched-on PDGFRA or KIT gene (at least twice the average copy number, and RNA present) more sensitive to six compounds that block those proteins, and do they have a lower RNAi score for PDGFRA? The lines are cancer cells in a dish, mostly not osteosarcoma (lung 4, brain 2, and one each of head and neck, oesophagus or stomach, and liver in the main test). No patient was studied. This cycle does not test the blood-vessel part of lead 2 at all: a dish of tumour cells has no blood vessels.

- **Step 0, read before either hypothesis.** The drug-screen gate passed (three of four textbook controls detected at full size). The RNAi gate passed (four of four). Neither "assay failed" rule fired.
  - **Detection rates, an upper limit.** Cut down at random to nine lines, the size of the main test, the four drug-screen controls were detected in 9%, 31%, 62% and over 99% of draws (median 46%). **So at this group size the test would more often than not have missed even a textbook pair.** The four RNAi controls: over 99%, 51%, 48% and 55% (median 53%).
  - **Controls matched to this test in amplification level or in how the compounds were chosen were mostly missed** when cut down to nine (see Step 0). The rates are an upper limit, for the reasons given there.
- **H1 (main): Supported, and underpowered by the project's rule.** In cancer cells in a dish, mostly not osteosarcoma, 466 units (lines from the same person counted once), the 9 with the gene change were more sensitive to the set S compounds (six compounds that are not the VEGF-receptor-blocking pills of osteosarcoma trials; one of them, imatinib, was tried in osteosarcoma trials and did not work): **d = −1.47 standard deviations (95% CI −2.13 to −0.82)**. None of 2,000 random sets of six other compounds did as well in the same lines (rule (b)), and the result held with any one of the nine left out (rule (c)). With the osteosarcoma line MG-63 included: −1.68 (−2.30 to −1.06). It rests on nine cancer cell lines, mostly lung and brain, and like any "Supported" estimate here it overstates the true effect.
  - **Specificity to PDGFR/KIT-blocking compounds was not shown.** Against fruquintinib, a VEGF-receptor blocker without PDGFR or KIT, the contrast was −0.63 (−1.40 to +0.14).
  - **The second laboratory, largely the same cell lines, did not show it:** −0.31 (−0.92 to +0.30), with partly different compounds of the same class.
- **H2: Supported, not blind at project level (cycle 8 had already looked at a related pair in this RNAi data), and underpowered.** In cancer cells in a dish, mostly not osteosarcoma, 628 units, the 9 with an amplified and switched-on PDGFRA had a lower RNAi score for PDGFRA: d = −1.62 (−2.28 to −0.96), an average difference of −0.245 on the score's scale. Like any "Supported" estimate here, it overstates the true effect. Only **2 of the 9** were at −0.5 or lower, the level used here for "need"; one of the two is NCI-H1703, a line already known from published work to respond to PDGFR-blocking drugs (general knowledge stated in the plan). **One neighbour-gene control, GSX2, was also detected**, although GSX2 is switched on in only about 2% of all lines (two of the nine).
- **Predictions:** P67 (at least three of the four drug-screen controls with a detection rate of 50% or more, given 55%) was wrong: two of four. P68 (H1 supported, given 10%) was right.

Nothing here is a reason to ask for, change or stop a treatment.

**How to read the labels.** Every number here is **(our calculation)** from open data unless marked otherwise.

## What was tested

- **Data** (all public; see "Data sources and credit"):
  - **PRISM Repurposing 20Q2, secondary screen** (Broad Institute): area under the dose-response curve (AUC) at eight doses up to 10 µM; lower means more killing or slowing. Two batches, HTS002 and MTS010. The per-dose file gave the low-dose analysis.
  - **GDSC release 8.5** (Wellcome Sanger Institute and Massachusetts General Hospital): AUC per compound and line, a second laboratory.
  - **DEMETER2 combined RNAi:** a gene dependency score; lower means the cells need the gene more.
  - **DepMap 24Q4:** copy number, RNA, mutations, fusions, cancer type and patient identifiers. **Project Score CRISPR release 2** and **DepMap CRISPR**, descriptive only.
- **Exposure, fixed in the plan:** relative copy number of at least 2 **and** RNA of at least 1 (log2 TPM+1) for PDGFRA or KIT. 29 of 1,596 DepMap lines meet it. Lines from the same patient with the same exposure count as one unit.
- **Lines with a known lesion** that by itself predicts response (a hotspot KIT mutation, a BCR::ABL1 fusion, or EOL-1 with FIP1L1::PDGFRA; 31 lines) were removed from every test and reported separately.
- **The compounds of the main test (set S):** imatinib, crenolanib, CP-673451, quizartinib, GTP-14564 (batch HTS002) and pexidartinib (MTS010), chosen by a rule on the screen's own target annotation (PDGFRA or KIT, no VEGF receptor, at most eight targets, an activity filter). **These six are not the VEGF-receptor-blocking pills used in osteosarcoma trials (set M).** One of them, imatinib, was tried in osteosarcoma trials and did not work (see `reports/Why kinase-inhibitor pills work in osteosarcoma.md`). By the screen's annotation, two are preclinical laboratory compounds (CP-673451, GTP-14564), three were in clinical trials when the screen was annotated (crenolanib, quizartinib, pexidartinib) and one is an approved medicine (imatinib). The rule, re-run on the data, gave the same six.
- **Outcome scale:** each compound's AUC turned into rank-based normal scores across the panel; a unit's composite is the mean of its scores, rescaled to mean 0 and SD 1.
- **Model (cycle 10's):** ordinary least squares with cancer lineage as fixed effects. **d** is the adjusted difference divided by the SD of the lineage-adjusted outcome, with a t-based 95% interval. Negative means more sensitive (drugs) or a lower RNAi score (H2).
- **Verdict rule, fixed in advance.** "Supported" needs all three: (a) d of −0.2 or lower with the whole 95% interval below zero; (b) fewer than 100 of 2,000 random six-compound sets (871 compounds not annotated with PDGFRA, PDGFRB or KIT, and not the osteosarcoma-trial pills of set M) with a d at or below set S's (for H2: fewer than 5% of 6,137 other genes); (c) with any one exposed unit left out, d stays at −0.2 or lower and the whole 80% interval below zero. "Refuted" needs the whole 95% interval above −0.2 (for H1, both without and with MG-63). Anything else is "Inconclusive". A failed gate gives "assay failed". With fewer than ten exposed lines a result is labelled underpowered whatever it shows (cycle 10's rule).
- **MG-63 left out of the verdict.** MG-63, the one osteosarcoma line with the gene change in PRISM, was already public as very sensitive to five of the osteosarcoma-trial pills of set M (cycle 10). The verdict was taken without it; the estimate with it is given beside.
- **Power, stated in the plan:** with nine exposed lines the 95% interval is about ±0.67 SD. "Supported" was likely only for an effect of textbook size or two to three strongly sensitive lines; "Inconclusive" was the expected result.

## Step 0: assay checks (evaluated first)

The script's `step0` mode was run, and its output read, before H1 or H2 was computed; the same numbers are in `data/engine/cycle26/step0.json`. The gate and the "assay failed" rule were applied exactly as the plan orders.

**The drug-screen gate (PRISM batch HTS002; known-lesion lines removed; MG-63 left out).** A control is "detected" if d is −0.2 or lower with the whole 95% interval below zero.

| Control | Units (with the change) | d (95% CI) | Detected | Detection rate cut down to 9 (upper limit) |
|---|---|---|---|---|
| G1: MET amplified and switched on, crizotinib | 459 (19) | −0.29 (−0.76 to +0.19) | No | 9.3% |
| G2: ERBB2 amplified and switched on, lapatinib | 454 (21) | −0.55 (−1.01 to −0.09) | Yes | 30.5% |
| G3: BRAF p.V600E, PLX-4720 | 460 (41) | −0.79 (−1.24 to −0.35) | Yes | 62.4% |
| G4: intact TP53, three MDM2 blockers (not blind: cycle 10) | 461 (136) | −1.46 (−1.63 to −1.28) | Yes | 99.8% |

**Gate: passed (three of four).** Median detection rate 46.5%: **at this group size, the test would more often than not have missed even a textbook pair.**

**The RNAi gate (each gene amplified and switched on, against the RNAi score of the same gene).**

| Control | Units (with the change) | d (95% CI) | Detected | Detection rate cut down to 9 (upper limit) |
|---|---|---|---|---|
| ERBB2 | 629 (31) | −2.21 (−2.56 to −1.86) | Yes | 99.9% |
| MET | 630 (24) | −1.23 (−1.63 to −0.82) | Yes | 51.3% |
| EGFR | 630 (50) | −0.80 (−1.09 to −0.50) | Yes | 47.7% |
| MDM2 (not blind: cycle 8) | 629 (18) | −0.78 (−1.25 to −0.30) | Yes | 55.2% |

**RNAi gate: passed (four of four).** Median detection rate 53%.

**The detection rates are an upper limit** on what the main tests could have seen. They apply conditions (a) and (c) of "Supported" but not (b), and the cut-down groups do not have the 4q12 group's mix of cancer types. The drugs of three of the four drug-screen controls (crizotinib, lapatinib, PLX-4720) were measured more tightly than three of the five HTS002 compounds of set S (GTP-14564, CP-673451 and quizartinib are among the noisiest of the batch). More than half of the ERBB2 control lines are amplified to a higher level than any 4q12-exposed line in the main panel. No set S compound has a line in batch HTS002 known to respond to it. The RNAi rates come from other genes' reagents and do not show that the RNAi reagents for PDGFRA work.

**Like-for-like controls (not part of the gate).**

| Control | Units (with the change) | Full size: d (95% CI) | Cut down to 9 (upper limit) |
|---|---|---|---|
| Same level: MET below 4.1 times, crizotinib | 454 (14) | +0.07 (−0.48 to +0.63) | 0.0% |
| Same level: ERBB2 below 4.1 times, lapatinib | 441 (8) | −0.97 (−1.68 to −0.26) | read once at 8: met (a) and (c) |
| Rule-built MET composite (10 compounds) | 470 (20) | −0.64 (−1.09 to −0.18) | 28.1% |
| Rule-built ERBB2 composite (18 compounds) | 468 (21) | −0.66 (−1.12 to −0.20) | 41.8% |
| Rule-built BRAF composite (10 compounds) | 461 (41) | −1.50 (−1.93 to −1.07) | 98.3% |
| RNAi same level: ERBB2 | 606 (8) | −1.29 (−1.99 to −0.59) | read once at 8: met (a) and (c) |
| RNAi same level: MET | 623 (17) | +0.02 (−0.47 to +0.51) | 0.3% |
| RNAi same level: EGFR | 617 (37) | −0.54 (−0.88 to −0.20) | 21.9% |
| RNAi same level: MDM2 | 621 (10) | −1.06 (−1.69 to −0.43) | 100% |

**By the plan's reading, beside both verdicts:** a textbook pair matched to this test in amplification level, or in how its compounds were chosen, would more often than not have been missed. (Drug screen: the same-level MET control was at 0%, and only one of the three rule-built composites reached 50%. RNAi: only one of the three cut-down same-level controls reached 50%.)

**Other positive controls (not part of the gate).** Cabozantinib with MET gain: −0.33 (−0.80 to +0.14), 19 of 441 units, not detected (expected: detected). Erlotinib with EGFR gain: −0.24 (−0.57 to +0.09), 43 of 450, not detected (expected: detected). Idasanutlin with MDM2 gain among TP53-intact lines (MTS010): −0.08 (−0.76 to +0.59), 10 of 188; the expected direction, which was all the plan asked of it.

**In-pathway control lines** (the only check that the compounds reach PDGFRA or KIT in these assays; the batch that carries the main test has none). Rank among all lines measured with that compound, 1 = most sensitive:
- Second laboratory (GDSC), imatinib: eight of the nine BCR::ABL1 lines ranked between 2nd and 11th of 402; the ninth ranked 178th. Kasumi-1 (KIT p.N822K) ranked 3rd of 911 with masitinib and 40th of 904 with amuvatinib, but 210th of 402 with imatinib (tested only up to 2 µM there). EOL-1 (FIP1L1::PDGFRA) ranked 2nd of 911 with masitinib, 36th of 904 with amuvatinib and 84th of 402 with imatinib.
- PRISM, pexidartinib (MTS010): SKNO-1 (KIT p.N822K) ranked 85th of 525.

Not matched (no response expected, not failures): BCR::ABL1 lines and EOL-1 with pexidartinib; BCR::ABL1 lines with masitinib or amuvatinib. Lines with KIT p.D816V or p.D816N, which resist imatinib-type compounds, are in none of the screens.

## Results

![Lines with the gene change minus lines without, lineage-adjusted, per standard deviation of the adjusted outcome, with 95% intervals](../docs/figures/engine26_kinase_cells.svg)

| Measure | Units (with the change) | d (95% CI) | p | Verdict |
|---|---|---|---|---|
| **H1: set S composite, 4q12 gain, MG-63 left out** | **466 (9)** | **−1.47 (−2.13 to −0.82)** | <0.001 | **Supported (underpowered)** |
| H1 with MG-63 | 467 (10) | −1.68 (−2.30 to −1.06) | <0.001 | (beside the verdict) |
| **H2: PDGFRA RNAi score, PDGFRA gain (not blind at project level)** | **628 (9)** | **−1.62 (−2.28 to −0.96)** | <0.001 | **Supported (underpowered)** |

**H1, the three conditions.**
- (a) met: d −1.47, whole interval below zero.
- (b) met: **0 of 2,000** random six-compound sets had a d at or below −1.47. The random sets themselves leaned the same way in these lines: median d −0.33 (5th percentile −0.81, 95th +0.14). So the nine lines were somewhat more sensitive to compounds in general, and set S stood well beyond that.
- (c) met: with any one of the nine left out, the weakest d was −1.23 and the highest upper end of the 80% interval −0.78.
- **Because only an observed effect of about −0.67 or stronger could pass, this estimate overstates the true effect** (the plan's simulation: a true effect of −0.5 would be reported as about −0.9 on average).
- **Detection rates, an upper limit** (see Step 0 for why): the four drug-screen controls, cut down to nine, were detected in 9.3%, 30.5%, 62.4% and 99.8% of draws (median 46.5%). **At this group size the test would more often than not have missed even a textbook pair**, and a textbook pair matched to this test in amplification level, or in how its compounds were chosen, would more often than not have been missed.

**H2, the three conditions.**
- (a) met: d −1.62; the average RNAi score was 0.245 lower in the exposed units (median −0.06 against 0.00 in the others).
- (b) met: 1 of 6,137 other genes (0.02%) had a d at or below PDGFRA's in the same lines.
- (c) met: with any one of the nine left out, the weakest d was −0.86 and the highest upper end of the 80% interval −0.40.
- **Only 2 of the 9 exposed units had a PDGFRA score of −0.5 or lower** (and 1 of the 619 others). For the other seven the shift is small: a small average shift, not a dependency by the usual threshold. One of the two is NCI-H1703.
- **This estimate also overstates the true effect**, for the same reason as H1.
- **Detection rates, an upper limit** (from other genes' reagents; see Step 0): the four RNAi controls, cut down to nine, were detected in 99.9%, 51.3%, 47.7% and 55.2% of draws (median 53%). A same-level RNAi control would more often than not have been missed: only one of the three cut-down same-level controls reached 50%.
- **One neighbour-gene control was detected: GSX2** (−0.97, −1.64 to −0.31; 9 of 627 units). GSX2 sits beside PDGFRA, is amplified in all nine lines, and is switched on (RNA of at least 1) in only about 2% of all lines and in two of the nine (RNA below 1 in the other seven; `summary.json`, `GSX2_rna`). A lower RNAi score for a gene that is mostly silent in these lines suggests that part of the H2 signal may come from the amplified region or the reagents rather than from the cells needing the PDGFRA protein (our inference). The other two neighbours were not detected: CHIC2 +0.40 (−0.32 to +1.11), LNX1 (a weak control) +0.10 (−0.81 to +1.00).
- **No line known to depend on PDGFRA was available to show that the RNAi reagents for PDGFRA work.** EOL-1 has no RNAi data, and NCI-H1703 is one of the nine tested lines. For KIT, the reagent check was mixed: Kasumi-1 (KIT p.N822K) ranked 56th of 13,380 genes for KIT, SKNO-1 (the same mutation) only 4,061st of 11,136.
- **Not blind at project level.** Cycle 8 had already compared KIT amplification with dependency on every gene, and re-tested its hits in this RNAi file; the plan disclosed this, and no prediction was recorded for H2. Cycle 8's result for the related pair, read after the plan was committed: in 12 KIT-amplified lines with RNAi data, a PDGFRA score difference of −0.088 (95% CI −0.176 to +0.001), not replicated by its rule. That used KIT amplification alone; this cycle requires PDGFRA itself to be amplified and switched on.

**Single compounds of set S** (on the units of the verdict panel; percentile of each compound's d among every other compound measured in the same batch that passed the activity filter, 897 in HTS002 and 139 in MTS010; lower means further towards sensitivity):

| Compound | Units (with the change) | d (95% CI) | Percentile |
|---|---|---|---|
| Imatinib | 444 (8) | −0.73 (−1.44 to −0.03) | 7.7 |
| Crenolanib | 457 (9) | −1.10 (−1.76 to −0.43) | 1.7 |
| CP-673451 | 434 (8) | −0.90 (−1.61 to −0.19) | 3.9 |
| Quizartinib | 444 (8) | −1.06 (−1.76 to −0.36) | 1.8 |
| GTP-14564 | 424 (8) | −0.49 (−1.20 to +0.22) | 23.0 |
| Pexidartinib (MTS010) | 334 (6) | −1.49 (−2.30 to −0.69) | 0.0 |

All six pointed the same way. The reference distribution itself was shifted: its median d on the same lines was −0.21 in HTS002 and −0.06 in MTS010 (`data/engine/cycle26/reference_percentiles.csv`; no other compound is named).

**Negative controls: other amplicons, same compounds** (4q12-exposed lines and MG-63 removed first). CCNE1: +0.06 (−0.63 to +0.74), 9 of 457. KLF5: +0.83 (+0.18 to +1.47), 10 of 458. NKX2-1: +0.24 (−0.45 to +0.92), 9 of 457. **None detected** (none was more sensitive). KLF5-amplified lines were less sensitive, with the whole interval above zero, so groups of about nine lines defined by an unrelated amplicon can differ from the rest by nearly 1 SD. None of the three other amplicons showed the H1 pattern.

## Robustness of H1 and H2 (same test, different choices; no correction)

| H1 variant | Units (with the change) | d (95% CI) |
|---|---|---|
| Raw AUC z-scores (cycle 10's scale) | 466 (9) | −1.49 (−2.15 to −0.84) |
| With MG-63 | 467 (10) | −1.68 (−2.30 to −1.06) |
| Without NCI-H1703 | 465 (8) | −1.25 (−1.95 to −0.55) |
| Only units with PDGFRA or KIT switched on | 171 (9) | −1.39 (−2.06 to −0.73) |
| RNA of at least 3 | 466 (8) | −1.40 (−2.10 to −0.70) |
| Copy number of at least 1.5 | 466 (15) | −0.89 (−1.41 to −0.36) |
| Amplified regardless of RNA | 469 (11) | −1.26 (−1.86 to −0.66) |
| PDGFRA copy number, per doubling, units with PDGFRA switched on | 93 | −0.49 (−0.91 to −0.07) |
| Target-matched: PDGFRA gain, the four set S compounds annotated with PDGFRA | 467 (7) | −1.43 (−2.18 to −0.68) |
| The three tightly measured compounds (imatinib, crenolanib, pexidartinib) | 455 (9) | −1.42 (−2.08 to −0.77) |
| No lineage adjustment | 466 (9) | −1.53 (−2.18 to −0.88) |
| Adjusted for cancer type instead of lineage | 466 (9) | −1.47 (−2.13 to −0.80) |
| Lung lines left out | 374 (5) | −1.41 (−2.30 to −0.52) |
| Brain lines left out | 432 (7) | −1.87 (−2.61 to −1.13) |
| Permutation within lineage (10,000 shuffles) | 466 (9) | none as extreme; p = 0.0001 |

| H2 variant | Units (with the change) | d (95% CI) |
|---|---|---|
| Without NCI-H1703 | 627 (8) | −1.38 (−2.08 to −0.68) |
| Only units with PDGFRA switched on | 136 (9) | −0.77 (−1.49 to −0.05) |
| Rank-based normal scores instead of the RNAi score | 628 (9) | −0.85 (−1.51 to −0.18) |

- Every H1 variant kept the whole interval below zero, including without NCI-H1703 and when amplified lines were compared only with lines that have RNA for the gene without the amplification. So the H1 result does not rest largely on a line already known to respond, and it is not only a matter of the gene being switched on.
- H2 also held in every variant, but weakened by about half on rank-based scores and among lines with PDGFRA switched on. Its size depends on a few low scores (our inference).

## Secondary analyses (Holm correction across the six; none changes a verdict)

| # | Analysis | Units (with the change) | d (95% CI) | Holm-adjusted p |
|---|---|---|---|---|
| 1 | Osteosarcoma-trial pills (set M: cabozantinib, regorafenib, apatinib, sorafenib, lenvatinib, pazopanib, sunitinib, anlotinib) | 662 (9) | −1.54 (−2.20 to −0.89) | <0.001 |
| 2 | Specificity: set S minus fruquintinib | 309 (7) | −0.63 (−1.40 to +0.14) | 0.21 |
| 3 | PDGFRA-exposed units only | 466 (7) | −1.59 (−2.33 to −0.84) | <0.001 |
| 4 | Set S at 1 µM and below (measured viability) | 466 (9) | −1.17 (−1.83 to −0.51) | 0.002 |
| 5 | Second laboratory (GDSC), largely the same cell lines, partly different compounds of the same class | 663 (11) | −0.31 (−0.92 to +0.30) | 0.31 |
| 6 | Both laboratories, one value per line | 791 (13) | −0.84 (−1.40 to −0.29) | 0.009 |

- **Specificity (2).** **Specificity to PDGFR/KIT-blocking compounds was not shown**: the contrast's interval includes zero. On the same 309 units, set S alone was −1.42 (−2.17 to −0.67) and fruquintinib alone −0.57 (−1.34 to +0.19), not detected. With MG-63 the contrast was −0.78 (−1.50 to −0.06). Tivozanib, which the screen annotates with KIT and PDGFR as well as the VEGF receptors, was −0.60 (−1.27 to +0.07) in 439 units (9 with the change); no reading is attached to it.
- **Osteosarcoma-trial pills (1).** By the screen's annotated targets, five of the eight pills (regorafenib, apatinib, sorafenib, pazopanib and sunitinib) are also annotated with KIT, and four of them with PDGFRA or PDGFRB; anlotinib is annotated with PDGFRB; cabozantinib and lenvatinib with neither (lenvatinib's mechanism field does list KIT and PDGFR). All eight pointed the same way, and six of the eight had the whole interval below zero. With MG-63, whose response to most of them was already public: −1.51 (−2.13 to −0.89). This is cancer cells in a dish, mostly not osteosarcoma; it is not a test of these pills in patients or of their action on blood vessels, and nothing here is a reason to ask for, change or stop a treatment.
- **Low dose (4).** At doses of about 0.6 µM and below, where these compounds are more likely to act through their intended targets, the effect remained. This composite rests on more measurements than the AUC composite (some line and compound pairs have per-dose values but no fitted curve).
- **Second laboratory (5).** GDSC adds four exposed lines that PRISM's panel lacks (HuO9, NCI-H2085, RO82-W-1 and SW1783). Its compounds are imatinib (only two exposed lines; tested up to 2 µM), masitinib and amuvatinib (up to 20 µM, where more of the killing is likely off-target). With MG-63: −0.14 (−0.73 to +0.44). The in-pathway lines suggest that these GDSC compounds do reach KIT, PDGFRA and ABL1 in that assay (see Step 0; our inference).
- **Both laboratories (6)** is significant after correction, but most of it comes from PRISM: the second laboratory alone showed no clear effect.

**Also reported, not tested.**
- **KIT-exposed units alone:** 4 in the drug panel and 5 with KIT RNAi data, too few to test.
- **Growth factors in the 27 exposed lines** (known-lesion lines left out): RNA of at least 1 for PDGFA in 81%, PDGFB 37%, PDGFC 100%, PDGFD 56% and KITLG 96%. So most of these lines have RNA for at least one growth factor that can activate the receptor (RNA, not protein; our inference).
- **Sanger CRISPR (Project Score, release 2):** only two exposed lines, both brain tumour lines. PDGFRA ranked 1,950th and 2,195th of 17,647 genes (fold change −0.49 and −0.40); KIT 5,818th and 8,723rd. The neighbour CHIC2 ranked 2,990th in one of the two. Not a clear dependency.
- **DepMap CRISPR (seen before the plan; descriptive):** PDGFRA −1.28 (−1.81 to −0.75) in 1,046 units, 14 with the change. Its neighbours: KIT +0.52, CHIC2 +0.42, LNX1 −0.28 (intervals include zero) and GSX2 −0.62 (−1.15 to −0.08). PDGFRA is the most negative of the five, but GSX2, a gene switched on in about 2% of all lines, is also below zero, so this is not clean evidence of a dependency.
- **Outside this cycle's question:** CCNE1 amplification with adavosertib in GDSC2 (cycle 10's definition, a second-laboratory estimate of cycle 10's inconclusive test): −0.36 (−0.75 to +0.03) in 956 lines, 27 amplified.

## The osteosarcoma table (a resource, not a test)

`data/engine/cycle26/osteosarcoma_lines.csv` lists every DepMap osteosarcoma line (28): copy number and RNA of PDGFRA, KIT, KDR and VEGFA; RNA of PDGFA, PDGFB, PDGFC, PDGFD and KITLG; whether it meets the definition; which screens contain it; and, where it has drug data, its composite rank, labelled "one line, exploratory". It has one row per cell line and no donor field. It is for a laboratory choosing lines for a direct experiment.

- Four lines meet the definition: OS252 (PDGFRA and KIT at about ten times the average copy number), MG-63, HuO9 and OS384. Only MG-63 is in PRISM; MG-63 and HuO9 are in GDSC.
- PDGFRA is switched on in all 25 osteosarcoma lines with RNA data, and KIT in 11. KDR RNA is below 1 in 24 of the 25.

## What this means

- **Read by the plan's fixed rule:** H1 and H2 were both supported, and two exposed units had a PDGFRA score of −0.5 or lower. So **the tumour-cell part of lead 2 has underpowered support in two overlapping groups of nine cancer cell lines in a dish, mostly lung and brain, though it was not shown to run through PDGFRA or KIT and a second laboratory did not see it. A direct experiment in the osteosarcoma lines of the table is reasonable to propose. The blood-vessel part stays untested.**
- **How much weight it bears.** Both results rest on about nine cell lines, mostly lung and brain, and no patient was studied. Both estimates overstate the true effect. The plan's own detection rates say that at this group size the test would more often than not have missed even a textbook pair, so a large observed effect here is partly the luck that lets any effect pass.
- **What weakens H1.**
  - Specificity to PDGFR/KIT-blocking compounds was not shown: the nine lines also leaned towards sensitivity to fruquintinib, which does not target PDGFR or KIT, and to compounds in general (though set S stood beyond all 2,000 random sets).
  - The second laboratory, largely the same cell lines but partly different compounds, did not show it.
  - The textbook controls behaved unevenly: MET gain with crizotinib was not detected at full size, and neither were the two other positive controls (cabozantinib with MET, erlotinib with EGFR).
- **What supports H1 beyond the verdict.** It held without the one line already known to respond (NCI-H1703), against lines that have RNA for the gene without the amplification, at low doses, in the three tightly measured compounds, with lung or brain lines left out, and per doubling of PDGFRA copy number. It was not seen with these three other amplicons (CCNE1, KLF5, NKX2-1).
- **What weakens H2.** Only two of the nine lines reached the usual level for needing the gene, and one of them is the line already known to respond. A neighbouring gene that is switched on in about 2% of all lines, and in only two of these nine (GSX2), also showed a lower score in the same lines. The RNAi reagents for PDGFRA could not be checked in a known dependent line. And H2 was not blind at project level. For the other seven lines this is a small average shift, not a dependency by the usual threshold.
- **For lead 2:** in cancer cells in a dish, mostly not osteosarcoma, lines with an amplified and switched-on PDGFRA or KIT were more sensitive to these compounds, but this did not show that the effect runs through PDGFRA or KIT (specificity was not shown, and the second laboratory did not see it). It is a reason for a direct laboratory experiment in osteosarcoma lines (OS252, MG-63, HuO9 and OS384 have the gene change), not a conclusion about patients. It does not show that a 4q12 gain in a tumour predicts benefit from any treatment, and it says nothing about the blood-vessel effects through which these pills are thought mainly to act.
- **For families:** nothing here changes care. These are cells in a dish. Nothing here is a reason to ask for, change or stop a treatment.

## Limits

- **Small groups.** Nine lines with the gene change in each main test, mostly lung and brain; one bone line (MG-63) only beside the verdict. Underpowered by the project's rule, whatever it showed.
- **Cells in a dish.** No blood vessels, and growth factors only from the serum or the cells themselves. Not a test of KDR or VEGFA, or of anything in patients.
- **Mostly low-level amplification.** In the drug verdict panel the qualifying gene is at 2.05 to 3.95 times the average copy number; H2's nine include one line at 4.8 and one at 10.8 times; "switched on" means RNA present, not an active receptor.
- **The compounds are not the VEGF-receptor-blocking pills of osteosarcoma trials.** Set S holds two preclinical compounds, three trial compounds and one approved medicine (imatinib, which did not work in osteosarcoma trials); two of the six are not annotated as blocking PDGFRA.
- **Assay noise.** Batch HTS002 is not calibrated (36% of AUC values above 1), and three of the five HTS002 set S compounds are among its noisiest. No set S compound has a line in HTS002 known to respond to it.
- **Detection rates are upper limits**, and the like-for-like controls were mostly missed when cut down to nine.
- **Growth rate and assay length** (five days in PRISM, three in GDSC) were not adjusted for.
- **Not blind.** MG-63's response to the osteosarcoma-trial pills of set M was public (it was left out of the verdict). H2 and two controls (G4 and the MDM2 RNAi control) were not blind at project level.
- **Models.** The plan and the reviews of it before the commit ran on one frontier AI model, in separate sessions. The analysis, this report, the first independent checks of both and the check before publication ran on another, the checks in separate sessions that had none of the analyst's context. So at each stage the author and the checkers were the same model, which the project's rules have allowed since December 8, 2026 (see `PROCESS.md`, rule 2). The models are named in `HOW_THIS_WAS_MADE.md`, and the check before publication is recorded in `research_notes/Audit/audit_V_cycles_25_26_2026-12-08.md`.

## Predictions

- **P67: wrong.** Two of the four drug-screen gate controls had a detection rate of 50% or more when cut down to nine (detection rates, an upper limit: BRAF p.V600E with PLX-4720 62.4%; intact TP53 with MDM2 blockers 99.8%), not three. MET gain with crizotinib reached 9.3% and ERBB2 gain with lapatinib 30.5%. The full-size gate passed (three of four). Given 55%.
- **P68: right.** H1 was supported: d −1.47 (95% CI −2.13 to −0.82) in 9 of 466 units, MG-63 left out; 0 of 2,000 random compound sets at or below; held with any one line left out. Given 10%. It rests on nine cancer cell lines in a dish, mostly not osteosarcoma, and the estimate overstates the true effect.

## Deviations

None that affects a verdict. Choices the plan left open are recorded, dated, in the plan's Deviations section: the permutation p-value is two-sided with (count + 1) / (shuffles + 1); each robustness row rebuilds its panel and recomputes the scores; a few descriptive items (growth-factor RNA, in-pathway ranks, CRISPR ranks) are given as summaries or ranks among all measured lines; and the gene-change copy number for the "per doubling" row is the mean of log2 copy number over a unit's lines. All file checksums matched the values recorded in the plan, and every panel count matched the plan's. After the independent check, two descriptive aggregates were added to `summary.json` (GSX2 RNA counts; the not-matched in-pathway pairs) and the specificity contrast was added to the figure; no estimate changed (recorded in the plan's Deviations).

## Re-running

- `python3 -I tools/engine_cycle26_kinase_pill_cells.py fetch` runs `tools/engine_cycle26_fetch.py`, which downloads the new files (GDSC release 8.5, the Sanger model list, Project Score release 2, PRISM's per-dose file, and three DepMap 24Q4 files; about 1.05 GB) into `data/engine/cycle26/raw/` (not in git) and checks every file, new and shared, against its SHA-256.
- It also needs the shared DepMap 24Q4, DEMETER2 and PRISM files of earlier cycles in `data/engine/depmap/raw/` and `data/engine/prism/raw/` (see `tools/engine_cycle05_06_depmap.py` and `tools/engine_cycle10_prism.py`).
- `python3 -I tools/engine_cycle26_kinase_pill_cells.py step0` runs Step 0 alone; with no argument it runs everything, Step 0 first. A full run took under three minutes on four cores, most of it reading the large files.
- Outputs: `data/engine/cycle26/results.csv`, `summary.json`, `step0.json`, `reference_percentiles.csv`, `osteosarcoma_lines.csv`, and `docs/figures/engine26_kinase_cells.svg`. They hold aggregate results, apart from the plan's osteosarcoma table (one row per cell line, no donor field). numpy 2.5.3, pandas 2.3.3, scipy 1.18.1.
- The power simulation (`power_sim.py`) is next to the plan.

## Data sources and credit

- **PRISM Repurposing 20Q2** (Broad Institute): secondary-screen dose-response, treatment and cell-line files, and the per-dose viability file; Figshare article 20564034.
- **Genomics of Drug Sensitivity in Cancer, release 8.5** (Wellcome Sanger Institute and Massachusetts General Hospital): GDSC1 and GDSC2 fitted dose-response files and the screened-compound list.
- **Cell Model Passports** (Wellcome Sanger Institute): model list, to map GDSC lines to DepMap.
- **Project Score CRISPR screens, release 2** (Wellcome Sanger Institute): fold-change values.
- **DEMETER2 combined RNAi dependency scores** (Broad Institute), the copy used in cycle 8.
- **DepMap 24Q4 Public** (Broad Institute): copy number, RNA, mutations, fusions, model information and CRISPR gene effect; Figshare article 27993248.
- **Earlier cycles:** cycle 8's results file (`data/engine/cycle08/hits.csv`) and cycle 10's report (our calculation).

## Change log

- 2026-12-08: cycle run and reported (cancer cells in a dish, mostly not osteosarcoma; no patient studied). Step 0 evaluated first: drug-screen gate passed (three of four), RNAi gate passed (four of four); detection rates (upper limits) median 46% and 53%. H1 supported (underpowered): d −1.47 (95% CI −2.13 to −0.82), 0 of 2,000 random sets at or below, held with any one line left out; specificity against fruquintinib not shown, and not seen in the second laboratory. H2 supported (underpowered, not blind at project level): d −1.62 (−2.28 to −0.96), 2 of 9 exposed lines at −0.5 or lower, neighbour-gene control GSX2 also detected. P67 wrong, P68 right. No deviation affecting a verdict.
- 2026-12-08: an independent check corrected the report before publication. GSX2 is switched on in two of the nine H2 lines (about 2% of all lines), not silent in them; the wording on it was corrected and the counts are now in `summary.json`. The "For lead 2" reading no longer calls the gene change a marker of sensitivity, since specificity was not shown. "Makes the protein" became "has RNA for the gene". The KLF5 control (less sensitive, whole interval above zero) is now reported, and the claim drawn from the amplicon controls was softened. The H1 "Refuted" rule is stated in full, the detection rates (an upper limit) are given beside both verdicts, the not-matched in-pathway pairs are listed, a post-hoc description of the nine units was removed, the amplification limit was corrected for H2, and the set M result and the figure now say that these are cells in a dish and that no patient was studied (the figure also shows the specificity contrast). No number or verdict changed.
- 2026-12-08: a second independent check corrected the report before publication. Two detection rates that were 99.8% and 99.9% had been rounded to 100% in the summary and now read "over 99%". The set M note now says it uses the screen's annotated targets, and that lenvatinib's mechanism field does list KIT and PDGFR. The second-laboratory note now says imatinib was tested only up to 2 µM there (masitinib and amuvatinib up to 20 µM). The figure footer now says the cell lines are mostly not osteosarcoma and that the nine lines with the 4q12 gain are mostly lung and brain. No number or verdict changed.
- 2026-12-08: before publication, "one per patient" in the summary became "lines from the same person counted once", so as not to suggest that patients were studied. No number or verdict changed.
- 2026-12-08: the independent check before publication re-ran the analysis byte for byte and found no wrong verdict. Corrected: set S is described as not the VEGF-receptor-blocking pills of osteosarcoma trials, since one of its six compounds, imatinib, was tried in osteosarcoma trials and did not work; the PRISM median detection rate is 46% (it had been rounded twice to 47%); the bold reading for lead 2 now carries its limits; the NCI-H1703 sentence is marked as general knowledge stated in the plan; a limit on which models did the work was added. No number or verdict changed.
