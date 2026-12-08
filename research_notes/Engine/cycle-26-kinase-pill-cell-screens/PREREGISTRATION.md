# Engine cycle 26: in cancer cells grown in a dish (mostly not osteosarcoma), are lines with an amplified and switched-on PDGFRA or KIT gene more sensitive to drugs and laboratory compounds that block those proteins, and do they depend on the gene?

*Pre-registered December 8, 2026. This file is committed to git before the analysis; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

*What was read before this file was committed. In preparing this plan, no drug-response or gene-dependency value was compared between lines with and without the gene change, and no per-line response was read from any data file. What was already known from this project's public reports, including the response of one osteosarcoma line (MG-63), is listed below.*

- *Gene changes only: copy number and RNA of PDGFRA, KIT, KDR, the control genes, the genes beside PDGFRA and the growth-factor genes in every DepMap line (`OmicsCNGene.csv`, `OmicsExpressionProteinCodingGenesTPMLogp1.csv`, `Model.csv`, and the mutation and fusion files for the control and known-lesion lines). The 29 lines that meet this plan's definition were seen by name (10 of them are in the screen batch that carries the main test).*
- *Each compound's overall activity, all lines pooled, with no reference to gene changes or line names (PRISM `secondary-dose-response.csv`; the GDSC1 and GDSC2 fitted dose-response files): how many lines were measured, the spread and the extremes of the response values, the share of lines with AUC of 0.8 or lower, curve-fit summaries, and agreement between the two PRISM batches. The same for the overall spread of the RNAi scores of 19 genes (`D2_combined_gene_dep_scores.csv`): PDGFRA, KIT, KDR, the four control genes and twelve genes beside PDGFRA on 4q12. These were used to fix the drug lists, the activity filter, the outcome scale and the neighbour-gene controls below.*
- *Lists and identifiers: which compounds and lines are in each screen, at which doses, and the column layout of the second laboratory's files and of the Sanger CRISPR files. Files: the PRISM treatment and cell-line info files (secondary and primary screen), `screened_compounds_rel_8.5.csv`, the Sanger model list, `CRISPRScreenMap.csv`, the column names of DepMap's CRISPR file, and the header rows and gene names of both Project Score releases (the 2019 release is not used in this plan). From the PRISM per-dose file, only which values are present was read (which line has a value at which dose), not the values. From the RNAi file, apart from the pooled spread of the 19 genes named above, only which line has a score for which gene was read.*
- *Already public in this project, and known when this plan was written:*
  - *Cycle 10's report says that the osteosarcoma line MG-63 was among the most sensitive lines to five kinase pills (cabozantinib 0.00, apatinib 0.01, anlotinib 0.05, pazopanib 0.07, sunitinib 0.11 as rank among all lines), showed no measurable response to sorafenib or regorafenib, and that the other osteosarcoma lines "were spread across the range". MG-63 is one of the lines with the gene change here (PDGFRA at about four times the average copy number). Cycle 10's per-line file (`data/engine/cycle10/osteosarcoma_lines.csv`: seven osteosarcoma lines, eight pills) is public. It was not opened for this plan.*
  - *Cycle 10's report (Check A) and prediction P29 already give gate control G4. In PRISM, lines with altered TP53 were more resistant than lines with intact TP53 to AMG-232 (+1.19 standard deviations, 95% interval +0.99 to +1.39), CGM097 (+1.08, +0.87 to +1.29) and idasanutlin (+1.50, +1.35 to +1.65, batch MTS010), by the same model as here on raw AUC z-scores. The first two are the HTS002 measurements the gate uses. **G4 is therefore not blind: it is known to be detected at full size.** Its result after cutting down to nine lines has not been computed.*
  - *Cycle 8 compared amplification of KDR, KIT, PDGFRA and VEGFA (copy number only, RNA not required) with dependency on every gene in DepMap's CRISPR screens, and re-tested its hits in the RNAi data. Its results file lists "KIT amplification, dependency on PDGFRA" among the CRISPR hits. For this plan the gene names and labels of four rows of that file were read, not their numbers. (Its MDM2 row was also read in full when this plan was revised; the cycle 8 report prints that result, and it is the subject of the next bullet.) The pair is not among the 14 hits that cycle 8's report lists as confirmed by RNAi. Cycle 8 re-tested every hit that had at least five amplified lines with RNAi data, and at least seven KIT-amplified lines have PDGFRA RNAi data (seven of the nine lines that carry H2 are among them). So the pair was almost certainly re-tested and not confirmed: one of the 31 hits that cycle 8 counted as not replicated (a hit counted as replicated only if its RNAi estimate and its whole 95% interval were below zero). The number is in cycle 8's public results file and was not read. Cycle 8 used amplification of KIT alone; this plan requires PDGFRA itself to be amplified and switched on. **The genetic test (H2) is therefore not blind at project level, and cycle 8 points to no clear dependency.***
  - *Cycle 8's report also gives one of the four RNAi gate controls: MDM2 amplification with dependency on MDM2, in the same RNAi file (difference −0.22, 95% interval −0.36 to −0.08; cycle 8's results file gives 18 amplified lines with RNAi data, and this plan's control has 18 exposed units). **That control is not blind.***
  - *The second-model consultation (`research_notes/Consultations/consult_2026-12-08_creative_slate.md`) computed crude group medians of DepMap CRISPR dependency on PDGFRA, KIT and KDR in amplified against other lines, and saw the per-line values of 17 osteosarcoma lines. The numbers were not passed on. DepMap's CRISPR file also contains the Sanger screens, so no CRISPR dataset is blind. The consultation named PDGFRA as the first gene for the genetic arm after that look. This plan keeps that choice; KIT has only five exposed lines with RNAi data and is not tested.*
- *General knowledge held before the plan: published laboratory reports that the lung line NCI-H1703 (PDGFRA-amplified; one of the nine lines that carry the H1 verdict and one of the nine that carry H2) responds to PDGFR-blocking drugs, and that leukaemia lines with a BCR::ABL1 fusion, a KIT mutation or the FIP1L1::PDGFRA fusion respond to imatinib-type drugs.*

## Why this question

Lead 2 of this project asks whether extra gene copies in a tumour predict who benefits from the VEGFR2-blocking kinase pills used in relapsed osteosarcoma. The candidate gains are a block of chromosome 4q12 (the genes KDR, KIT and PDGFRA) and VEGFA. The copy-number report found a clear gain of one or the other in about a quarter of 81 tumours at diagnosis. Whether a gain predicts benefit is the open question.

Two large public screens treated hundreds of cancer cell lines with these and related drugs. This cycle asks the part of the question that cells in a dish can answer. It is a re-analysis of screens that other laboratories ran, with checks built in: positive controls that must come out right, negative controls, a specificity contrast, a second laboratory's screen, and a rule fixed now for "the assay failed".

**What this cycle cannot test, declared before the data are opened.**

- **KDR (VEGFR2) and VEGFA.** These pills are thought to act largely on the blood vessels that feed a tumour. A dish of tumour cells has no blood vessels. KDR is amplified and switched on in only 7 of 1,596 lines. In the osteosarcoma lines its RNA is nearly absent: below 1 on the project's scale in 24 of the 25 lines with RNA data, and below 0.15 in 22. So nothing here tests the blood-vessel part of lead 2. **Whatever this cycle finds, it does not test whether a 4q12 or VEGFA gain predicts response through blood vessels.** That needs an animal model or patient samples.
- **Patients.** Every unit is a cell line. Most are lung, brain and other cancers, not osteosarcoma. No patient is studied. Nothing in this plan or its result is a reason to ask for, change or stop a treatment.
- **High-level amplification.** In the main panel every exposed line has between 2.05 and 4.04 times the average copy number of the gene that qualifies it (MG-63 is the 4.04; the nine lines that carry the verdict are between 2.05 and 3.95). The lines with ten times or more (SW1783, OS252, S462, NCI-H1930) are not in it. The textbook cases of a cancer depending on an amplified kinase gene mostly involve higher levels. The genetic test (H2) is only a little better placed: seven of its nine lines are between 2.0 and 4.0 times, one (LN382) is at 4.8 and one (SW1783) at 10.8.
- **Whether the receptor is active.** "Switched on" means only that RNA is present. In the four KIT-exposed lines of the main panel KIT RNA is 2.4 to 4.5 on the project's scale, against 7.6 and 8.5 in two KIT-mutant lines. An unmutated PDGFRA or KIT also needs its growth factor. In a dish that comes only from the serum or from the cells themselves; in a tumour, neighbouring cells can supply it. A null result here may reflect the dish, not the tumour.
- **Growth rate and assay length.** PRISM reads pooled cells after five days and GDSC reads single lines after three. A drug that slows growth without killing shows less effect in slow-growing lines. The plan adjusts for cancer type, not for growth rate.

## Data

| Source | What | Lines |
|---|---|---|
| PRISM Repurposing 20Q2, secondary screen (Broad Institute; Figshare article 20564034) | Area under the dose-response curve (AUC) for about 1,500 compounds at eight doses up to 10 µM; lower means more killing or slowing. Two batches: HTS002 (480 lines after identity checks) and MTS010 (725 lines). | Main test: 474 lines, 467 units (473 and 466 without MG-63) |
| The same screen, measured viability per dose (file 36794616) | log2 fold change at each dose, for the low-dose analysis | same |
| GDSC1 and GDSC2, release 8.5 (Sanger Institute and Massachusetts General Hospital) | AUC per drug and line. A second laboratory. | about 970; 343 of PRISM HTS002's 480 lines are also here |
| DEMETER2 combined RNAi (the copy used in cycle 8) | Gene dependency score; lower means the cells need the gene more | 641 lines with PDGFRA data, 628 units |
| Project Score CRISPR, release 2 (Sanger) and DepMap 24Q4 CRISPR | Descriptive only (see below) | 2 lines with the gene change in the Sanger screens |
| DepMap 24Q4 | Copy number, RNA, mutations, fusions, lineage, patient identifiers | 1,596 lines with copy number, RNA and lineage |

Files, addresses and checksums are in `tools/engine_cycle26_fetch.py`.

## Definitions, fixed now

**Amplified and switched on ("exposed").** For one gene: DepMap relative copy number of at least 2 (the project's amplification rule since cycle 6) **and** RNA of at least 1 on the log2(TPM+1) scale (the mirror of the project's "below 1 means lost or silent" rule). A line is **4q12-exposed** if PDGFRA or KIT meets this. Lines without copy number or RNA are left out.

- Across DepMap: PDGFRA 24 lines, KIT 17, either 29. Without the RNA rule it would be 36.
- In the main panel: 10 exposed units (lung 4, brain 2, and one each of head and neck, oesophagus or stomach, liver and bone). The bone line is MG-63.

**One unit per patient.** Lines from the same patient (same DepMap PatientID) with the same exposure status are averaged into one unit (the mean AUC per drug, or the mean RNAi score per gene, before any scoring). HOS and 143B therefore count once. Only the lines that have entered an analysis's panel are merged; the order is fixed under "Measures".

**Lines with a known lesion that by itself predicts response to these drugs** are removed from both groups in every analysis and reported separately as in-pathway control lines: a hotspot KIT or PDGFRA mutation (DepMap hotspot matrix), a BCR::ABL1 fusion (DepMap fusion file), and the line EOL-1 (FIP1L1::PDGFRA, from the literature; DepMap's fusion file does not list it). DepMap has 31 such lines. None is in the batch that carries the main test, so the main test has no in-pathway control line. The second laboratory's screen has 12 (Kasumi-1, EOL-1 and ten BCR::ABL1 lines); 11 of them were measured with its set S drugs (nine of the BCR::ABL1 lines).

**Drug sets, chosen by a rule on each screen's own target annotation.** The rule's cut-offs (at most eight annotated targets, which is imatinib's own count; at least 300 lines; at least 2% of lines with AUC of 0.8 or lower) were settled after seeing which drugs each choice let in, with all lines pooled and no reference to gene changes. A first list of five drugs was picked by hand and then replaced by the rule.

- **Activity filter (per drug, computed on all lines with no reference to gene changes):** a valid AUC in at least 300 lines, and at least 2% of them with AUC of 0.8 or lower. The filter is crude and is not proof that a drug works in the assay. In batch HTS002 the AUC is not calibrated: 36% of values are above 1 and whole compound plates read high, so the filter mostly removes compounds whose plate reads high (it passes 90% of HTS002 compounds with a median AUC of 1 or lower and 22% of the rest). It wrongly fails nutlin-3, although cycle 10 saw its expected effect, and it fails masitinib for the same reason. It passes CP-673451, quizartinib and GTP-14564 on 2.9%, 2.9% and 7.4% of lines, although all three are among the noisier compounds of the batch and about half of their values are above 1 (44%, 53% and 54%). For CP-673451 and quizartinib most of the spread is above 1, which is measurement noise.
- **Set S, PDGFR/KIT-blocking drugs (main test).** PRISM compounds whose annotated targets include PDGFRA or KIT, do not include a VEGF receptor (KDR, FLT1, FLT4), number eight or fewer, and that pass the filter:
  - **imatinib, crenolanib, CP-673451, quizartinib, GTP-14564** (batch HTS002) and **pexidartinib** (batch MTS010).
  - Failed the filter: masitinib, nilotinib, tandutinib, trapidil. Excluded for 16 annotated targets: dasatinib.
  - By the screen's annotation GTP-14564 and pexidartinib do not block PDGFRA. Six of the ten exposed units (five of the nine that carry the verdict) are exposed through PDGFRA alone, so for them two of the six drugs are off-target. The two units exposed through KIT alone have no pexidartinib measurement; of the four KIT-exposed units only one has it. This dilutes the composite.
- **Set M, the eight pills from osteosarcoma trials (secondary):** cabozantinib, regorafenib, apatinib (HTS002); sorafenib, lenvatinib, pazopanib, sunitinib, anlotinib (MTS010). These are cycle 10's eight. All pass the filter.
- **Comparator V, a VEGF-receptor blocker that the screen does not annotate with PDGFR or KIT:** fruquintinib (MTS010), the only filter-passing compound whose sole annotated target is KDR and whose only annotated mechanism is "VEGFR inhibitor". Tivozanib, which the screen annotates with KIT, PDGFRA and PDGFRB as well as the VEGF receptors, is reported beside it with no reading attached. Tivozanib is read from its HTS002 measurement, the batch of five of the six set S drugs (439 units, 9 exposed; MG-63 has no HTS002 measurement of it).
- **Second laboratory, set S:** GDSC compounds annotated with PDGFR or KIT and no VEGF receptor (the annotation terms VEGFR, VEGFR1, VEGFR2, VEGFR3, KDR, FLT1 and FLT4), not in set M, not dasatinib, passing the same filter: **imatinib** (GDSC1, drug id 34), **masitinib** (GDSC1, 292) and **amuvatinib** (GDSC1, 293). Only imatinib is shared with PRISM's set, and imatinib has only two exposed lines there.
- **Batch rule:** cycle 10's. Where a compound is in both PRISM batches, MTS010 is used; otherwise HTS002. Median AUC where a line has more than one curve. Lines failing identity profiling are dropped. Exceptions, each stated where it applies: the gate and the other controls of Step 0, the random composites of rule (b) and tivozanib use the HTS002 measurement.

## Measures

**H1 (main), drug sensitivity.** 4q12-exposed units against all other units, PRISM set S composite.

- **Scale: rank-based normal scores.** Each drug's AUC is turned into a score across the units of the panel that have a value for it: ranks with ties averaged, converted by the inverse normal of (rank − 0.5) / n. This is the scale for every drug outcome in this plan (H1, the gate and the other controls, every composite, the random composites, the second laboratory, the low-dose analysis).
- **Why not cycle 10's raw AUC z-scores (a departure from cycle 10, made before any outcome was seen).** In HTS002 most of the spread of CP-673451 and quizartinib is values above 1 (median to 95th percentile: 0.61 and 0.59 AUC units; median to 5th percentile: 0.13 and 0.26). Their standard deviations (0.28 and 0.31) are 2.3 to 2.5 times imatinib's (0.12) for that reason, which would shrink any real sensitivity to these two drugs by the same factor. Raw z-scores also weight single lines unevenly: with all lines pooled, the most sensitive line is 6.4 standard deviations below the mean for pexidartinib (MTS010, where AUC is capped at 1) and 1.6 to 4.0 for the five HTS002 drugs. The raw-scale estimate is the first robustness row.
- A unit's composite is the mean of its scores. A line enters the panel only if it has at least three of the six drugs; lines are merged into units after that (474 lines, 467 units; 473 and 466 without MG-63). The same order holds wherever an analysis needs a line to have certain measurements (a minimum number of a composite's drugs, or both parts of the specificity contrast): the condition is applied to lines, and units are formed from the lines that meet it. The random composites of rule (b) are the one exception: they are built on the units of the verdict panel.
- **Scaling, stated explicitly:** the composite is itself rescaled to mean 0 and standard deviation 1 across the panel, because the mean of several scores does not have a standard deviation of 1. The same is done for every composite in this plan (set M, the second laboratory's set, the control composites, the low-dose composite).

**H2, genetic dependency.** PDGFRA-exposed units against all other units, DEMETER2 RNAi score for PDGFRA, on the score's own scale. Labelled "not blind at project level" in every report (see the header).

- Beside d, the report gives the adjusted difference in the score's own units, and the number of exposed units and of other units with a PDGFRA score of −0.5 or lower (the level this plan uses for "needed" when it sets FIP1L1 aside; 0.4% of all lines are at or below it for PDGFRA).

## Effect and model

Both hypotheses use cycle 10's model: ordinary least squares of the outcome on exposure, with lineage (DepMap OncotreeLineage) as fixed effects. The effect **d** is the adjusted difference divided by the standard deviation of the lineage-adjusted outcome, with a t-based 95% confidence interval. Negative d means the exposed lines are more sensitive (H1) or more dependent (H2).

## Step 0: assay checks, read before H1 or H2

**The gate (positive controls at full size).** Read in batch HTS002, where five of the six main drugs were screened, even for compounds that also have an MTS010 measurement.

| Control | Units with the change | Drug | Exposed units |
|---|---|---|---|
| G1, in-pathway for this drug class | MET amplified and switched on | crizotinib | 19 of 459 |
| G2 | ERBB2 amplified and switched on | lapatinib | 21 of 454 |
| G3 | BRAF p.V600E | PLX-4720 | 41 of 460 |
| G4 | TP53 intact (cycle 9's rule) against altered | composite of AMG-232, idasanutlin and CGM097 (at least two of the three) | 136 of 461 |

- A control is **detected** if d is −0.2 or lower with the whole 95% interval below zero.
- **The gate passes if at least three of the four are detected. If it fails, the result is "assay failed": H1 is not read and gets no verdict.**
- G4 is not blind (cycle 10 already published it; see the header). The gate therefore rests on at least two of the three controls not seen before: G1, G2 and G3.
- **The gate, exactly.** Every control in Step 0 uses units (one per patient and alteration status), with the known-lesion lines removed and MG-63 left out. A line enters G4's panel only if it has at least two of the three drugs; each drug is scored across G4's panel and the composite is rescaled, as for H1. G4's units are one per patient and TP53 status. Cycle 9's rule: TP53 is altered if the damaging-mutation matrix or the hotspot matrix is above zero or its relative copy number is below 0.25; intact if all three are measured and none of these holds; otherwise unknown, and left out (no line of G4's panel is unknown). In the down-sampling, scores and composites are computed once on the full control panel and are not recomputed for a draw.
- H2 has its own gate in the RNAi data: amplified and switched-on ERBB2, MET, EGFR and MDM2, each against the RNAi score of the same gene (31 of 629, 24 of 630, 50 of 630 and 18 of 629 exposed units). Same rule: at least three of four detected, or H2 is "assay failed". The MDM2 control is not blind (cycle 8; see the header), so this gate also rests on at least two of the three controls not seen before.

**Limit of detection.** Positive controls with 19 to 136 altered units do not show that a test with nine could see anything. So each control's altered group is cut down at random to the size of the group that carries the verdict (nine expected), 1,000 times (seeded; see "Random draws, fixed now"), with the unexposed units kept and the other altered units set aside. The **detection rate** is the share of draws that meet conditions (a) and (c) of "Supported", exactly as the verdict applies them. The four rates are printed beside the H1 verdict, and the four RNAi rates beside H2, as upper limits (rule (b) is not applied to the draws). If the median of the four (the mean of the two middle rates) is below 50%, the report must say that at this group size the test would more often than not have missed even a textbook pair. The same sentence is required beside H2 if the median of the four RNAi rates is below 50%.

**What the detection rates do not show.** They are an upper limit on what the main test could have seen, and the report says "upper limit" wherever a rate is quoted.

1. The detection rate applies conditions (a) and (c) exactly as the verdict does. It does not apply condition (b), and the down-sampled groups do not have the 4q12 group's mix of cancer types, so it is an upper limit on how often the full rule would have been met.
2. The drugs of the three single-drug controls are among the more tightly measured in the batch (PLX-4720, crizotinib and lapatinib are at the 12th, 14th and 35th percentile of AUC spread among 1,352 HTS002 compounds), while three of the five HTS002 drugs in set S are among the noisiest (GTP-14564 77th, CP-673451 96th, quizartinib 99th). The same cannot be said of G4: its three drugs have a wide spread (AMG-232 92nd, idasanutlin 79th, CGM097 100th percentile), so this point applies to G1 to G3 only.
3. The ERBB2 control group is mostly high-level amplification (11 of 21 lines at six times the average copy number or more), while every 4q12-exposed line in the main panel is between 2.05 and 4.04 times.
4. No set S drug has a line in batch HTS002 that is known to respond to it, so nothing shows that these drugs reached PDGFRA or KIT in this assay.
5. The RNAi rates come from other genes' reagents (ERBB2, MET, EGFR, MDM2). They do not show that the RNAi reagents for PDGFRA worked: no line known to depend on PDGFRA has RNAi data outside the tested group (EOL-1 has none, and NCI-H1703 is one of the nine exposed lines).

**Like-for-like controls (reported beside the detection rates; not part of the gate).** These match the test in the two respects above, as far as the data allow.

- *Same amplification level.* G1 and G2, and the four RNAi controls, are read again with the exposed group restricted to lines whose relative copy number of the control gene is below 4.1 (the range of the 4q12 group in the drug panel); exposed lines at 4.1 or above are set aside before units are formed. Where more than nine remain, the group is cut down to nine as above and its detection rate is given. Where nine or fewer remain, the control is read once at that size, by conditions (a) and (c). Expected sizes: in HTS002, 14 MET units and 8 ERBB2 units; in the RNAi data, 17 MET, 8 ERBB2, 37 EGFR and 10 MDM2 units.
- *Same way of choosing drugs.* For MET, ERBB2 and BRAF, a composite built as set S is built: every compound whose annotated targets include the gene and number eight or fewer, and whose HTS002 measurement passes the activity filter (set S's VEGF-receptor exclusion has no counterpart here and is not applied). Its HTS002 AUC is scored, averaged and rescaled as for H1; a line needs at least half of the drugs (5 of 10, 9 of 18, 5 of 10). It is tested against the same exposure as G1 to G3, at full size (20 of 470, 21 of 468 and 41 of 461 units) and cut down to nine.
  - MET (10): alectinib, cabozantinib, crizotinib, foretinib, INC-280, LY2801653, MGCD-265, PF-04217903, PHA-665752, tivantinib.
  - ERBB2 (18): AEE788, afatinib, ARRY-334543, AV-412, AZD8931, BIBX-1382, BMS-690514, canertinib, CP-724714, dacomitinib, FERB-033, GW-583340, lapatinib, mubritinib, neratinib, PD-168393, TAK-285, WZ-4002.
  - BRAF (10): AZ-628, CEP-32496, dabrafenib, GDC-0879, LGX818, PLX-4720, RAF265, SB-590885, TAK-632, vemurafenib.
- *Reading, fixed now.* If the same-level MET drug control has a detection rate below 50%, or fewer than two of the three rule-built composites have a detection rate of 50% or more when cut down to nine, the report must say beside the H1 verdict that a textbook pair matched to this test in amplification level, or in how its drugs were chosen, would more often than not have been missed. If fewer than two of the same-level RNAi controls that are cut down (MET, EGFR and MDM2 expected) have a detection rate of 50% or more, the report says the same beside H2.

**Negative controls (reported beside the verdict).**

- **Other compounds, same lines.** The d of each set S drug, on the units of the verdict panel, is placed, as a percentile, among the d values of every other compound whose measurement in the same batch passes the activity filter (for the HTS002 drugs, every compound whose HTS002 measurement passes, whether or not it also has an MTS010 measurement; for the MTS010 drugs, every compound whose MTS010 measurement passes), each tested on the units of the same panel that have a value for it. The percentile is the share of those d values that are at or below the drug's own. When this plan was written, 898 compounds passed on their HTS002 measurement and 140 on their MTS010 measurement, the named drug included. The composite is compared with random composites (see the verdict rule).
- **Other amplicons, same drugs.** Amplified and switched-on CCNE1, KLF5 and NKX2-1 (none holds a kinase these drugs block) against the set S composite. 4q12-exposed units and MG-63 are removed from both groups first. Each control is then built as its own panel: units are one per patient and that control's status, scored and tested as H1 (9 of 457, 10 of 458 and 9 of 457 exposed units). Expected: not detected.
- **Neighbour genes (H2).** Dependency on CHIC2, GSX2 and LNX1, which sit beside PDGFRA, in the same exposed lines against the rest. CHIC2 and GSX2 are amplified in all nine exposed lines and LNX1 in five. With an RNAi score for the gene there are 8, 9 and 5 exposed units; only two of LNX1's five are amplified for LNX1, so LNX1 is a weak control and is labelled so. Expected: not detected. FIP1L1 is left out because most lines need it.
- **If a negative control is detected.** By chance alone, at least one of three is detected about 7% of the time. One detected control is named beside the verdict. If two or more of the three amplicon controls (H1) or of the three neighbour genes (H2) are detected, the report says the result cannot be told apart from a general property of amplified lines.

**Other positive controls (reported beside the verdict; not part of the gate).** All use the HTS002 measurement unless stated.

- **Cabozantinib itself:** MET-exposed units against cabozantinib (19 of 441), since it is one of the osteosarcoma pills. Expected: detected.
- **Erlotinib:** EGFR amplified and switched on (43 of 450). Expected: detected.
- **Idasanutlin:** MDM2 amplified and switched on, among TP53-intact lines only, in batch MTS010 (10 of 188 units; only seven such units in HTS002). Expected: direction only (a negative d); with ten units, "detected" is not expected.

## Verdict rules, fixed now

**Which estimate carries the H1 verdict: the one without MG-63.** MG-63's sensitivity to five of the osteosarcoma pills (set M, which shares targets with set S) is already public, so it is removed from the panel for the verdict, before the scores are computed (9 exposed of 466 units expected). The estimate with MG-63 is given beside it.

| Verdict | H1 | H2 |
|---|---|---|
| **Supported** | All three: (a) d is −0.2 or lower and the whole 95% interval is below zero; (b) fewer than 100 of 2,000 random composites have a d at or below the set S composite's d (fewer than 5%; the composites are defined under "Random draws, fixed now"); (c) with any one exposed unit left out and the model refitted (scores and composites are not recomputed), d stays at −0.2 or lower and the whole 80% interval stays below zero | The same (a) and (c); for (b), fewer than 5% of the other genes have a d at or below PDGFRA's. The other genes are those with a score in at least 600 of the lines that map to DepMap (6,138 genes, PDGFRA included); each gene is tested on the units that have a score for it, with the same exposure and model |
| **Refuted** | The whole 95% interval is above −0.2, both without and with MG-63 | The whole 95% interval is above −0.2 |
| **Inconclusive** | Anything else. If (a) holds but (b) or (c) fails, the report says which: "not beyond what random drug sets show in these lines" for (b), "does not hold when one exposed line is left out" for (c) | Anything else, with the same two sentences ("random genes" in place of "random drug sets") |
| **Assay failed** | The gate fails | The RNAi gate fails |

For H2's rule (b), rows of the RNAi file that name more than one gene (41 of the 6,138) are kept as they are, and units are formed for each gene from the lines that have a score for it.

Cycle 10's rule also applies: with fewer than ten exposed lines, the result is reported as **underpowered whatever it shows**. Nine are expected for both H1 and H2, so this label will be attached.

**Random draws, fixed now.** All use numpy's `default_rng`; the numpy version is recorded in the report (2.5.3 when this plan was written). Before any draw, units are sorted by DepMap ModelID (a merged unit takes its lowest ModelID) and compounds by lower-case name. A draw of k from m is `rng.choice(m, size=k, replace=False)` on the sorted list.

- **Random composites for rule (b):** `default_rng(26)`; 2,000 draws of six compounds without replacement. The pool is every compound whose HTS002 measurement passes the activity filter, whether or not it also has an MTS010 measurement, except compounds annotated with PDGFRA, PDGFRB or KIT and the compounds of set M (871 compounds when this plan was written). Its HTS002 AUC is used. Each random composite is built and tested as the set S composite is, on the units of the verdict panel. A unit's random composite needs at least three of its six compounds; a unit with fewer is missing for that draw. Rule (b) holds if fewer than 100 of the 2,000 random composites have a d at or below the set S composite's d. The random composites are all-HTS002, while set S has one MTS010 drug (pexidartinib, measured in 337 of the 474 lines).
- **Down-sampling:** `default_rng(2601)` for the PRISM controls in the order G1, G2, G3, G4; `default_rng(2602)` for the RNAi controls in the order ERBB2, MET, EGFR, MDM2. Each: 1,000 draws without replacement of as many altered units as the group that carries the verdict. A detection rate of "50% or more" means 500 or more of the 1,000 draws.
- **Permutation p-value:** `default_rng(2603)`; 10,000 shuffles; in each, lineages are taken in alphabetical order and exposure is shuffled within the lineage with `rng.permutation`.
- **Like-for-like controls:** `default_rng(2604)`; 1,000 draws each, in the order: same-level G1, same-level G2; same-level RNAi ERBB2, MET, EGFR, MDM2; rule-built MET, ERBB2, BRAF. A control with nine or fewer exposed units left is read once and takes no draw.

## Power, stated before looking

Simulated from the real design: the real lines, lineages and exposure, with simulated outcomes (`power_sim.py` beside this plan; 20,000 runs per row; rule (b) cannot be simulated, so "Supported" rates are upper limits). For H1 the outcome scale is rank-based normal scores, so the bell-shaped outcomes of the simulation match the scale. H2 is read on the RNAi score's own scale, which is not exactly bell-shaped, so for H2 the table is approximate.

- **H1, without MG-63:** 466 units, 9 exposed, 22 lineages. The 95% interval is about ±0.67 standard deviations. H2 (628 units, 9 exposed, 25 lineages) is the same within a point.

| If the truth is | Supported | Refuted | Inconclusive |
|---|---|---|---|
| no effect | 2.2% | 8.6% | 89% |
| every exposed line shifted by 0.5 SD | 29% | 0% | 71% |
| every exposed line shifted by 0.9 SD | 73% | 0% | 27% |
| every exposed line shifted by 1.2 SD | 93% | 0% | 7% |
| one exposed line sensitive (3 SD), the rest unchanged | 9% | 1% | 90% |
| one exposed line very sensitive (4 SD), the rest unchanged | 10% | 0% | 90% |
| one exposed line at 5 SD, the rest unchanged | 10% | 0% | 90% |
| two lines at 4 SD | 45% | 0% | 55% |
| three lines at 4 SD | 88% | 0% | 12% |

- Condition (a) alone is a one-sided 2.5% test by construction. Condition (c) takes about 0.2 points off it when there is no effect.
- **One of the nine lines (NCI-H1703) is known from published work to respond to PDGFR-blocking drugs. If it alone responds, "Supported" is still reached about one time in ten.** It is also one of the nine lines of H2.
- **"Supported" needs an observed effect of about −0.67 SD or stronger.** Only an effect of textbook size, or two to three strongly sensitive lines out of nine, is likely to be seen.
- **If a verdict is "Supported", its estimate overstates the true effect**, because only an observed effect of about −0.67 or stronger can pass. A true effect of −0.5 would be reported as about −0.9 on average. The report says so beside any supported estimate.
- **The table is on the composite's scale.** If the effect is in only some of the six drugs, a 1 SD shift in each of three drugs moves the composite by about 0.8 to 1.2 SD, and in each of two drugs by about 0.5 to 0.8 SD, depending on how much the drugs agree.
- **"Refuted" is practically out of reach.** It needs an observed effect of about +0.47 SD, and would be reached only about 9% of the time even if there were no effect at all. **The realistic outcomes are "Supported" and "Inconclusive", and "Inconclusive" is the expected one.** An inconclusive result here is weak evidence either way.
- **A positive control cut down to nine** has a detection rate of 50% or more in about half of simulated data sets if its true effect is 0.7 SD in every altered unit (40% to 53% across the four gate designs), and in 68% to 92% if it is 0.9 SD.

## Secondary analyses (reported, not used for the verdicts)

MG-63 is left out of every analysis below, as in the verdict analysis, unless the line says otherwise. Counts are units without MG-63.

**Tested, with Holm correction across these six** (two-sided p-values from the same model). A secondary is called "significant after correction" if its Holm-adjusted two-sided p is below 0.05. None changes a verdict.

1. Set M composite (at least four of the eight pills; 662 units, 9 exposed). Also given with MG-63 (663 units, 10 exposed), whose result is already public for seven of the eight (five ranks and two "no measurable response" in cycle 10's report); the eighth, lenvatinib, is in cycle 10's public per-line file, which was not opened for this plan.
2. **Specificity contrast:** per unit, the set S composite minus the fruquintinib score, on the units formed from the lines that have both, that is, at least three of the six set S drugs and a fruquintinib value (309 units, 7 exposed; 310 and 8 with MG-63). Both are recomputed on those units: each drug is scored across them, the composite is rebuilt and rescaled, and the fruquintinib score is rescaled to mean 0 and SD 1, before the subtraction. A tumour-cell effect of PDGFRA or KIT should show with set S and not with the comparator. If H1 is supported and the contrast's 95% interval includes zero, the report says specificity to PDGFR/KIT-blocking drugs was not shown. If fruquintinib alone is detected on those units (d of −0.2 or lower, whole 95% interval below zero), the report says the effect is not specific. Tivozanib carries no such reading, because the screen annotates it with KIT and PDGFR as well.
3. PDGFRA-exposed units against all other units of the verdict panel (7 exposed of 466; 8 of 467 with MG-63), set S composite.
4. **Low dose:** the set S composite rebuilt from measured viability at doses of 1 µM and below. For each drug and line, the mean log2 fold change over the six lowest doses (about 0.0006 to 0.64 µM), requiring at least five of the six; where a line has more than one row or compound id, the median is taken at each dose first. The lines are those of the verdict panel that have such a value for at least three of the six drugs. The values are then merged into units, scored, averaged and rescaled exactly as the AUC composite. Every line of the verdict panel is expected to qualify (473 lines, 466 units, 9 exposed). A low-dose value is used wherever it exists, whether or not the line has an AUC for that drug: the screen's files hold per-dose values for some pairs of line and drug that have no fitted curve (for pexidartinib, 470 of the 473 lines have a low-dose value and 336 have an AUC). This composite therefore rests on more measurements than the AUC composite, and the two differ in more than the dose range. Above about 1 µM, killing by these drugs is more likely to come through other targets.
5. **Second laboratory:** the GDSC set S composite (at least two of the three drugs; 663 units, 11 exposed; 664 and 12 with MG-63), same scale and model. Reported as "second laboratory, largely the same cell lines, partly different drugs of the same class". Eight of PRISM's ten exposed lines are also in GDSC. GDSC adds four exposed lines that PRISM's panel lacks (HuO9, NCI-H2085, RO82-W-1, SW1783); they are part of this estimate and are named in the report. GDSC measured masitinib and amuvatinib up to 20 µM (imatinib up to 2 µM), so its AUC leans more on off-target killing than PRISM's.
6. **Both laboratories, one value per line:** each screen's composite is computed as in its own analysis; a line in both screens takes the mean of its two values; lines are merged into units and the result is rescaled. Then the same model, with an added fixed effect for which screens the unit is in (PRISM only, GDSC only, both) (791 units, 13 exposed; 792 and 14 with MG-63). A fixed-effect combination of the two estimates is not used, because it would count the shared lines twice and give an interval that is too narrow.

**Robustness of H1 (same test, different choices; no correction):**

- raw AUC z-scores in place of rank-based normal scores (cycle 10's scale);
- with MG-63 (the estimate named in the verdict rule);
- without NCI-H1703, which is known from published work to respond (465 units, 8 exposed; about ±0.71 SD);
- only units in which PDGFRA or KIT is switched on (171 units, 9 exposed; about ±0.70 SD), so that amplified lines are compared with lines that make the protein without the amplification. If H1 is supported and this row's 95% interval includes zero, the report says the result does not separate the amplification from the gene simply being switched on;
- RNA of at least 3 instead of 1 (8 exposed);
- copy number of at least 1.5, the copy-number report's lenient call (15 exposed);
- amplified regardless of RNA (469 units, 11 exposed);
- PDGFRA copy number as a continuous measure (log2) in place of exposure, among units of the verdict panel with PDGFRA switched on (93 units): d per doubling of copy number;
- target-matched: PDGFRA-exposed units against a composite of the four set S drugs whose annotated targets include PDGFRA (imatinib, crenolanib, CP-673451, quizartinib; at least two of the four; 467 units, 7 exposed);
- set S restricted to the three tightly measured drugs (imatinib, crenolanib, pexidartinib; at least two of the three; 455 units, 9 exposed);
- no lineage adjustment;
- adjustment for cancer type (OncotreePrimaryDisease) instead of lineage;
- lung lines left out (374 units, 5 exposed); brain lines left out (432 units, 7 exposed);
- a permutation p-value with exposure shuffled within lineage (10,000 seeded shuffles).

**Robustness of H2 (no correction):** without NCI-H1703 (627 units, 8 exposed; about ±0.71 SD); only units in which PDGFRA is switched on (136 units, 9 exposed; about ±0.73 SD), with the same sentence as the matching H1 row; rank-based normal scores in place of the RNAi score.

**Reported, not tested:**

- Each set S and set M drug alone, with the percentile of its d in the reference set defined under "Negative controls". A set S drug is tested on the units of the verdict panel. A set M drug is tested on the units of the set M panel (secondary 1), and so are the compounds of its reference set. Tivozanib (HTS002) beside fruquintinib.
- KIT-exposed units alone (4 in the drug panel; 5 with RNAi data): too few to test.
- In-pathway control lines, matched to the drug. A response is expected only where the drug's annotated targets include the altered gene: SKNO1 (KIT p.N822K) with pexidartinib in MTS010; Kasumi-1 (KIT p.N822K) and EOL-1 (FIP1L1::PDGFRA) with imatinib, masitinib and amuvatinib in GDSC; the nine BCR::ABL1 lines that have an imatinib measurement in GDSC, with imatinib. For each pair that has a measurement, the line's rank among all lines for that drug. Other pairs (BCR::ABL1 lines or EOL-1 with pexidartinib; BCR::ABL1 lines with masitinib or amuvatinib) are listed as "not matched", not as failures. The lines with KIT p.D816V or p.D816N, a change that resists imatinib-type drugs, are in none of the screens. This is the only check that the drugs hit their targets in these assays, and the batch that carries the main test has none.
- RNAi reagent check: where KIT ranks among all genes in Kasumi-1 and SKNO1 (KIT p.N822K; both have a KIT score). There is no such line for PDGFRA, and the report says so beside H2.
- RNA of the growth-factor genes PDGFA, PDGFB, PDGFC, PDGFD and KITLG in the exposed lines.
- H2 in the Sanger CRISPR screens: only two exposed lines, both brain tumour lines. For each, where PDGFRA and KIT rank among all genes. Ranks use the fold-change matrix of the release (`Project_score_combined_Sanger_v2_Broad_21Q2_fitness_scores_fold_change_values_20240111.tsv`), columns with source Sanger and qc_pass true; rank 1 is the most negative. DepMap CRISPR: the same model as H2, labelled "seen before the plan". CRISPR cutting in an amplified region lowers fitness whatever gene is cut, and the screens' corrections remove this only partly. In both CRISPR datasets the neighbours CHIC2, GSX2 and LNX1 are therefore reported beside PDGFRA and KIT, and PDGFRA or KIT is described as a dependency only if it stands apart from them.
- One line outside this cycle's question, kept from the dropped GDSC replication idea: CCNE1 amplification against adavosertib in GDSC2, by cycle 10's definition, as a second-laboratory estimate of cycle 10's inconclusive test.

## The osteosarcoma table (a resource, not a test)

For every DepMap osteosarcoma line (28): relative copy number and RNA of PDGFRA, KIT, KDR and VEGFA; RNA of the growth-factor genes PDGFA, PDGFB, PDGFC, PDGFD and KITLG; whether it meets the definition; and which screens contain it. Four meet it: OS252, MG-63, HuO9 and OS384. Only MG-63 is in PRISM; MG-63 and HuO9 are in GDSC. PDGFRA is switched on in all 25 osteosarcoma lines with RNA data, and KIT in 11. Where a line has drug data, its rank for the composite is listed as "one line, exploratory". The table has one row per cell line and no donor field. It is for a laboratory choosing lines for a direct experiment. **It will be published whatever H1 and H2 show.**

## How the result will be read, fixed now

Each hypothesis is read by its own line below. The first three lines add the joint reading when at least one is supported.

- **H1 supported and H2 supported, and at least two exposed units have a PDGFRA score of −0.5 or lower:** the tumour-cell part of lead 2 has support across cancers in a dish. A direct experiment in the osteosarcoma lines of the table is reasonable to propose. The blood-vessel part stays untested.
- **H1 supported, H2 not supported** (or supported with fewer than two exposed units at −0.5 or lower): the drug result is reported with the sentence that the genetic test did not show that these cells need PDGFRA (or, if the RNAi gate failed, that the genetic test gave no verdict). Lead 2 is not described as strengthened.
- **H2 supported, H1 not supported:** the genetic result is reported with the sentence that the drug screens did not show extra sensitivity (or, if the gate failed, that the drug test gave no verdict). Lead 2 is not described as strengthened.
- **H1 inconclusive (expected):** recorded. Lead 2 is neither strengthened nor weakened, whatever the detection rates are. The detection rates are an upper limit on what the test could have seen (see Step 0). They are not quoted as the test's sensitivity.
- **H1 refuted:** in these screens, lines with the gene change were not more sensitive to these drugs than other lines by 0.2 SD or more. This is not a test of the blood-vessel mechanism and is not reported as "the marker failed" (wording rule 3). The place of d among the random composites is given; if fewer than 100 of the 2,000 are at or below it although the verdict is "Refuted", the report says these lines were less sensitive to drugs in general.
- **H2 refuted:** in these RNAi screens, on average, lines with an amplified and switched-on PDGFRA did not need the gene more than other lines did by 0.2 SD or more. If H1 is also not supported, that is a reason to prefer an animal model or stored trial samples over a dish experiment for lead 2. It is a statement about cells in a dish, where the growth factor that PDGFRA responds to may be missing. It says nothing about patients or about the blood-vessel part. The report adds that no line known to depend on PDGFRA was available to show that the RNAi reagents for PDGFRA worked.
- **H2 inconclusive (expected):** recorded as inconclusive, whatever the RNAi detection rates are. Those rates come from other genes (ERBB2, MET, EGFR, MDM2). They do not show that the RNAi reagents for PDGFRA worked: no line known to depend on PDGFRA has RNAi data outside the tested group (EOL-1 has none, and NCI-H1703 is one of the nine exposed lines). No statement is made about whether these cells need PDGFRA, and no conclusion about which experiment to fund is drawn from an inconclusive H2.
- **Whatever H2 shows,** the report gives cycle 8's earlier RNAi result for the related pair (KIT amplification with dependency on PDGFRA), read from cycle 8's public results file after this plan is committed.
- **Assay failed (either gate):** that hypothesis has no verdict and no reading. The other is read by the lines above.

## Wording rules for the report and for any text that cites it

1. Say "re-analysis of screens that other laboratories ran". Do not say the project tested drugs, and do not use "virtual drug screen", "lab-grade" or "like a lab would run".
2. Say "cancer cells in a dish, mostly not osteosarcoma" each time the result is stated, and that no patient was studied. Never write that tumours with the change "respond more".
3. A null or inconclusive result must not read as "the marker failed": the blood-vessel mechanism cannot be tested in a dish. A supported result must say it rests on about nine lines, mostly lung and brain.
4. Do not write "the method works" or cite the positive controls without the down-sampled detection rates beside the verdict, and the sentence that these rates are an upper limit, for the reasons listed under "What the detection rates do not show": among them, that the drugs of three of the four controls (crizotinib, lapatinib, PLX-4720) were measured more tightly than three of the five HTS002 drugs of set S, and that more than half of the ERBB2 control lines are amplified to a higher level than any 4q12-exposed line in the main panel.
5. Do not write "two-screen result" or "independent replication". Say "second laboratory, largely the same cell lines".
6. Any fundraising or crowdfunding text reports this result whatever it is, including "inconclusive" and "assay failed". The result is not shaped by a fundraising need.
7. Wherever approved drugs are named in family-facing text, add: nothing here is a reason to ask for, change or stop a treatment.
8. H2 is always labelled "not blind at project level", with the reason.
9. No per-patient claim and no medical advice.
10. No ranked list of drugs is published. The d values of compounds outside sets S, M and V and the named controls are a reference distribution only: the report and the public data files give its percentiles and where each named drug falls in it, and name no other compound. The members of the rule-built control composites are named in this plan. Their single-drug results are not published, except for those that are named controls or set M drugs in their own right (crizotinib, lapatinib, PLX-4720 and cabozantinib). The pills of set M are not ranked against each other in text.
11. The osteosarcoma table has one row per cell line and no donor field. A line's composite rank appears only in that table, labelled "one line, exploratory". It is not quoted in the summary, on the homepage or in family-facing text.
12. Say that the six compounds of the main test are not the pills used in osteosarcoma trials. By the screen's own annotation, two are preclinical laboratory compounds (CP-673451, GTP-14564), three were in clinical trials when the screen was annotated (crenolanib, quizartinib, pexidartinib) and one is an approved medicine (imatinib). Do not call the set "pills" or "medicines". The osteosarcoma-trial pills are set M, a secondary analysis.
13. H2 "Supported" means a lower average RNAi score. The report uses "need" or "depend" only for lines with a score of −0.5 or lower and gives their number. If no exposed line is at −0.5 or lower, it says "a small average shift, not a dependency by the usual threshold".
14. If H1 or H2 is supported and the 95% interval without NCI-H1703 includes zero, the report says that the support rests largely on a line already known to respond.
15. Any supported estimate is given with the sentence that it overstates the true effect (see "Power").
16. Public text says "frontier AI models" and names no researcher.

## Second-model consultation (December 8, 2026)

Before this plan was drafted, the idea was reviewed as an entry on a slate of four, by a different frontier AI model from the one that drafted the slate (`research_notes/Consultations/consult_2026-12-08_creative_slate.md`). Adopted: the redesign around amplified and switched-on PDGFRA or KIT; KDR and VEGFA declared untestable; one composite main endpoint; the specificity contrast; in-pathway and general positive controls; the limit-of-detection control; the empirical null and control amplicons; the activity filter; the low-dose analysis; the second laboratory as a pre-specified estimate; the genetic arm; MG-63 in and out; the osteosarcoma table; every overclaiming risk as a wording rule.

Departures, each found in the outcome-free feasibility check:

- **Masitinib** (named in the advice) fails the activity filter in PRISM because its plate reads high (median AUC 1.34), not because it was shown to be inactive. It is not in the main set.
- **Tivozanib** (the suggested comparator) is annotated by the screen as also blocking KIT and PDGFR. Fruquintinib is the pre-specified comparator; tivozanib is reported beside it.
- **"Kills its in-pathway control lines"** could not be made part of the per-drug filter: the batch with five of the six drugs contains no such line. The filter uses dynamic range only, and this gap is stated.
- **MDM2 amplification with MDM2 inhibitors** has only seven altered units in HTS002, fewer than the group it would be cut down to. Cycle 10's TP53 control takes its place in the gate, although its full-size result is already public (see the header).
- **The Sanger CRISPR screens cannot carry a test:** two exposed lines. They are also not independent of DepMap's CRISPR file, which contains them.
- **RNAi is not blind at project level** (cycle 8; see the header). H2 keeps its verdict rule but carries the label, and no prediction is recorded for it.
- **KIT as a second genetic endpoint** is not tested: five KIT-exposed lines have RNAi data. It is listed, not tested.
- **Fixed-effect combination** of the two laboratories replaced by one value per line (see secondary 6).
- **The detection rate uses conditions (a) and (c) of "Supported", not (b).** The advice was to report how often a cut-down control still meets "Supported". Condition (b) would need new random composites for every draw. The rates are therefore upper limits and are labelled so.
- **Set S was built by an annotation rule, not from a list of potent drugs.** The rule admits three drugs the advice did not name and that are better known for other targets (quizartinib, GTP-14564, pexidartinib). Two of the six (GTP-14564, pexidartinib) are not annotated with PDGFRA, while eight of the ten exposed units are PDGFRA-exposed. Secondary analysis 3, the target-matched robustness row and the per-drug rows show whether this matters.
- **The osteosarcoma table adds each line's composite rank** where drug data exist. The advice proposed a table by copy number.
- **Conditions (b) and (c) of "Supported"** go beyond the advice. They guard against a result produced by lines that are sensitive to everything, or by a single line.
- **Rank-based normal scores** replace cycle 10's raw AUC z-scores as the outcome scale (see "Measures"). The advice did not cover the scale.

Reviews of this written plan held before the commit are recorded by the coordinator in `consultation.md` beside this file, with what was done about each finding. That record says, for each review, whether the reviewer was a different model from the one that drafted the plan.

## Predictions, recorded before the data

In `PREDICTIONS.md`:

- **P67:** at least three of the four PRISM gate controls (G1 to G4) have a detection rate of 50% or more, as "detection rate" is defined under "Limit of detection" (1,000 seeded draws at the size of the group that carries the H1 verdict; conditions (a) and (c)), and the gate on the full-size controls passes (55%). One of the four (G4) was already known to be detected at full size when this prediction was made. P67 at this probability assumes that at least two of the three single-drug pairs (G1 to G3) have a lineage-adjusted effect well above 0.7 SD in HTS002: in the simulation, a control cut down to nine reaches a detection rate of 50% in 40% to 53% of data sets at 0.7 SD and in 68% to 81% at 0.9 SD.
- **P68:** H1 is supported (10%).

No prediction is recorded for H2, because its likely answer can be partly inferred from cycle 8.

## Files for the run

- `tools/engine_cycle26_fetch.py`: downloads the new files into `data/engine/cycle26/raw/` and checks the shared files against the copies this plan was written against.
- `power_sim.py` (beside this plan): the power simulation above.
- The analysis script is written after this file is committed.

## Deviations

**2026-12-08 (run).** No departure from the analysis above that affects a verdict. Step 0 was run first and read before H1 or H2 (the script's `step0` mode; `data/engine/cycle26/step0.json`). All nine new files and all eleven shared files matched the sha256 values recorded in `tools/engine_cycle26_fetch.py`; `model_list_latest.csv.gz` was unchanged, and 968 of GDSC1's 970 lines and 967 of GDSC2's 969 mapped to DepMap, as when the plan was written. Set S by the annotation rule, the activity filter counts (898 HTS002, 140 MTS010), the random-composite pool (871), the H2 gene pool (6,138) and every panel count in the plan were reproduced exactly. Details the plan left open, fixed in `tools/engine_cycle26_kinase_pill_cells.py`:
- **Permutation p-value (H1 robustness).** Two-sided: the share of the 10,000 within-lineage shuffles with |d| at or above the observed |d|, computed as (count + 1) / (10,000 + 1). The one-sided share (d at or below the observed) is given beside it in `results.csv`.
- **Robustness rows** rebuild their own panel (lines first, then units) and recompute the rank-based scores and the composite on it, as "Measures" defines the scale for a panel. Condition (c) and the down-sampling keep the scores fixed, as the plan says.
- **The continuous copy-number row:** a unit's PDGFRA copy number is the mean of log2 relative copy number over its lines; a unit counts as "PDGFRA switched on" if the mean PDGFRA RNA over its lines is at least 1 (93 units, as planned).
- **Secondary 6:** a unit whose lines differ in screen membership is labelled "both".
- **Single-compound reference sets:** every reference compound gave a d (none dropped), with no minimum number of exposed units, as the plan says. A compound's own d is left out of its reference.
- **In-pathway control ranks** are ranks among every line with a value for that compound in the screen file (DepMap-mapped, identity-checked for PRISM, known-lesion lines included), 1 = most sensitive.
- **CRISPR ranks (Sanger)** are ranks among the genes with a value in that line's column; the file's empty "symbol" header row is skipped. DepMap CRISPR rows use every line with a CRISPR score and PDGFRA exposure data (1,046 units, 14 exposed), MG-63 and known-lesion lines left out.
- **Growth-factor RNA in the exposed lines** is given as a summary over the 27 exposed lines outside the known-lesion set (median, range, share with RNA of at least 1), not line by line, to keep committed outputs aggregate.
- **CCNE1 with adavosertib in GDSC2** uses cycle 10's definition exactly: lines (not units), raw AUC, copy number of at least 2 with no RNA rule.
- **Stale path, noted only:** `tools/engine_cycle26_fetch.py` gives this folder as `cycle-26-4q12-cell-screens`; the folder is `cycle-26-kinase-pill-cell-screens`. The fetch script was not changed by the run. The same stale name in P67's source cell in `PREDICTIONS.md` was corrected when the outcomes were recorded (see its change log).

**2026-12-08 (after the independent check, round 1).** No change to any analysis, estimate or verdict; the re-run gave byte-identical `results.csv`, `step0.json`, `reference_percentiles.csv` and `osteosarcoma_lines.csv`. Added to `summary.json`, so that every number the report quotes is in a committed output: `GSX2_rna` (share of DepMap lines with GSX2 RNA of at least 1, and how many of the nine H2 exposed lines; aggregate counts, descriptive, not pre-registered) and `in_pathway_not_matched` (the pairs this plan lists as "not matched", and the KIT p.D816V/N note). The figure gained the specificity contrast (secondary 2) and a footer saying these are cancer cell lines in a dish and that no patient was studied. A post-hoc description of the nine H1 units' composites was removed from the report.

- **2026-12-08, wording rule 12 (before publication, after the independent check).** Rule 12's sentence that the six compounds of set S are not the pills used in osteosarcoma trials is wrong for imatinib, which was tried in osteosarcoma trials and did not work (the project's kinase-pill report). Public pages say instead that set S is not the VEGF-receptor-blocking pills of osteosarcoma trials (set M), and name imatinib. No rule, threshold or verdict is affected.
