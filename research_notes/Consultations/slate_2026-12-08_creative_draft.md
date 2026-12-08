# Draft slate: lab-style computational experiments (2026-12-08)

The owner wants more creative, "lab-grade" computational work. Each experiment would follow the engine's rules: the plan and predictions are committed before the data are opened, the analysis is pre-specified, and every result is published.

The new design principle is to run each one **like a lab assay**:
- **Positive controls.** Known biomarker–drug pairs that must come out right, or the assay is declared uninformative before the hypothesis is read.
- **Negative controls.** Pairs that should show nothing.
- **Replication in a second, independent screen.**
- **A pre-set rule for "assay failed".**

What has already been done (not to repeat):
- CRISPR dependencies matched to osteosarcoma gene changes (cycles 5, 6, 8, 9, 13).
- PRISM real-drug check of those dependencies (cycle 10).
- Surface-target screen (cycle 11).
- Trial-access cycles (12, 16–19).
- RNA and copy-number outcome tests (1–3, 13–15, 20–24).

## E1. Virtual drug screen for lead 2: do cells with 4q12 (KDR/PDGFRA/KIT) or VEGFA gains respond more to VEGFR-blocking kinase pills?
- **Data:** PRISM Repurposing (already in `data/engine/prism/raw`, used by cycle 10) as the primary screen; GDSC1/GDSC2 (Sanger) as an independent replication; DepMap copy number.
- **Drugs:** regorafenib, cabozantinib, sorafenib, pazopanib, lenvatinib, sunitinib, axitinib, as available.
- **Test:** pan-cancer, because osteosarcoma lines alone number about 10–15. This tests whether the amplification is a cell-intrinsic sensitivity marker. Osteosarcoma lines are reported descriptively.
- **Positive controls**, which must reach a pre-set effect:
  - ERBB2 amplification with lapatinib;
  - BRAF V600E with dabrafenib or vemurafenib;
  - MDM2 amplification (TP53 wild-type) with nutlin or idasanutlin;
  - EGFR mutation with erlotinib or gefitinib.
- **Negative control:** 4q12 status against drugs with no relation to the pathway.
- **Caveat stated in advance:** in patients, the pills may work mainly on blood vessels. A null result in cells would therefore not refute lead 2, only its cell-intrinsic version. PDGFRA and KIT are more plausibly cell-intrinsic than KDR.
- **Value:** step 0 of the lab and crowdfunding initiative. It shows whether a paid cell experiment on lead 2 is worth doing.

## E2. Where are the drug targets? Single-cell location of LRRC15, B7-H3 (CD276), GPNMB, PTK7 and others in osteosarcoma tumours.
- **Data:** public osteosarcoma single-cell RNA atlases (e.g. GEO GSE152048, about 11 patients; GSE162454; others from the data scan).
- **Test:** for each target, the share of expression in malignant cells versus fibroblasts, endothelium and immune cells. Malignant cells are identified by inferred copy number, not by marker genes.
- **The lab analogue is immunostaining.** For an antibody-drug conjugate, a target sitting on stromal fibroblasts rather than tumour cells changes the drug strategy.
- **Positive controls:**
  - malignant cells carry the expected copy-number changes;
  - PTPRC is confined to immune cells;
  - PECAM1 is confined to endothelium.
- **Value:** firms up or qualifies lead 5. The question is new to this project.

## E3. Independent-screen replication of cycle 10's real-drug hits in GDSC.
- Cycle 10's drug matches are re-tested in a second, independently run drug screen, with different labs, assays and drug sources.
- A lab would never trust a single screen. This turns any surviving hit into a two-screen result.
- **Positive controls** as in E1.

## E4. Reverse the bad-outcome signature (computational drug repurposing)
- The idea is to find drugs whose transcriptional effect reverses the poor-chemotherapy-response or metastasis signature, as in the LINCS/CMap connectivity approach.
- Hits would be validated orthogonally in PRISM osteosarcoma lines.
- **Blocker:** the LINCS/CMap hosts (clue.io, maayanlab SigCom) are blocked by this environment's network. GEO's LINCS files are tens of GB.
- **Status:** probably drop it, or defer until access is added.

## Order proposed
- E1, then E2, then E3. E4 is deferred.
- Each is one pre-registered cycle (25, 26, 27), following the PLAN_BRIEF, RUN_BRIEF and Fable verification workflow.
