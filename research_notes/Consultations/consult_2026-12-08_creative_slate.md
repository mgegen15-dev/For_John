# Second-model consultation: "lab-style" creative slate, December 8, 2026

*Review of `slate_2026-12-08_creative.md` (E1–E4) by a different frontier AI model from the one that drafted it. The repository was treated as read-only. Nothing here has been checked by a human scientist.*

## What I looked at, and what that unblinds

To judge feasibility I read local files and counted. The pre-registrations should record these looks.

- **Counts and expression only (no outcome):** which drugs are in PRISM, how many lines carry each copy-number change, and target-gene RNA in the osteosarcoma lines. Figures are in the sections below.
- **One outcome look.** I computed crude group medians of DepMap CRISPR dependency on PDGFRA, KIT and KDR in amplified against non-amplified lines, and saw the per-line values for the 17 osteosarcoma lines. I do not give those numbers here. Any genetic test built on DepMap CRISPR is therefore not blind; see N1 for the fix.
- **A look that already exists in the project.** Cycle 10's report says MG-63 was among the most sensitive lines to cabozantinib, apatinib, anlotinib, pazopanib and sunitinib. MG-63 carries a PDGFRA gain (relative copy number 4.0), so one of roughly a dozen "amplified" lines in E1 is already unblinded.
- **Network, checked today:** GEO single-cell files reachable (GSE152048, 11 files, about 0.9 GB; GSE162454, 479 MB). `cog.sanger.ac.uk` reachable: GDSC1/GDSC2 fitted dose-response files and the Sanger CRISPR (Project Score) files. This also unblocks queue row 18 (PTEN and FERMT2), which was waiting on that dataset.

## 1. Verdicts on E1–E4

### E1 (kinase pills and 4q12/VEGFA in cell screens): sound idea, wrong target and very low power as drafted. Redesign.

**Traps**

- **The VEGFR2 target is not there.** KDR RNA is essentially zero in all 17 osteosarcoma lines with expression data (log2(TPM+1) at most 0.83, most below 0.15). A dish test cannot measure "VEGFR-blocking" sensitivity through KDR, amplified or not. VEGFA gain is the same problem: its proposed action is on blood vessels. Only PDGFRA (expressed in most osteosarcoma lines) and KIT (expressed in a few) can be tested in cells.
- **About ten amplified lines.** In PRISM's secondary screen, 9–14 lines have KDR, PDGFRA or KIT at twice average copy number or more; 6–9 carry the whole 4q12 block. VEGFA: 2–5 lines. Most are glioma and lung lines. Cycle 10 had 16 amplified lines and an interval of about ±0.5 SD; here expect about ±0.65 SD.
  - "Supported" needs an observed effect near −0.65 SD, so only a textbook-size addiction is detectable (true effect near −0.9 SD for 80% power).
  - "Refuted" (whole interval above −0.2) needs an observed effect near +0.45 and is practically unreachable. The realistic outcomes are "Supported" or "Inconclusive". Say so in the plan.
- **Amplified is not expressed.** Passenger amplification is common. An amplified, silent gene dilutes the group.
- **Dose range.** PRISM runs to 10 µM. For these pills, killing above roughly 1 µM is mostly off-target. AUC over the full range partly measures general toxicity.
- **Some pills do not work in this assay.** Regorafenib and sorafenib gave MG-63 the maximum AUC of 1.0. A drug with no dynamic range cannot show a biomarker effect.
- **Multi-kinase drugs.** Cabozantinib also hits MET and AXL; a signal can come from another target.
- **Seven drugs times four genes** is 28 correlated tests without a single primary endpoint.
- **GDSC is not independent biology.** It is a second laboratory testing largely the same cell lines. It replicates the measurement, not the amplified-line sample. It does add osteosarcoma lines PRISM lacks (13 osteosarcoma lines with drug data, including HuO9, which has a 4q12 gain).
- **The proposed positive controls have 25–300 altered lines.** Their passing does not show that a 10-line test could have seen anything.

**Redesign**

- **Question:** are tumour cells with an amplified *and expressed* PDGFRA or KIT more sensitive to PDGFR/KIT-blocking pills? KDR and VEGFA are declared untestable in cells, in the plan, before data are opened.
- **Exposure:** relative copy number at least 2 and RNA above a threshold fixed in advance. Continuous copy number as a sensitivity analysis. HOS and 143B count once.
- **One primary endpoint:** a composite, the mean of per-drug z-scored AUC across a pre-listed set of PDGFR/KIT-potent drugs that pass the activity filter below. Linear model with cancer-type adjustment, as in cycle 10. Everything else is secondary with a Holm correction.
- **Specificity contrast inside the design:** PDGFR/KIT-selective drugs (imatinib, crenolanib, masitinib) against a VEGFR-selective one with little PDGFR/KIT activity (tivozanib). A cell-intrinsic PDGFRA/KIT effect should appear with the first group and not the second.
- **In-pathway positive controls (the important ones):**
  - MET amplification with crizotinib and cabozantinib (about 20 amplified lines; this checks cabozantinib itself);
  - lines with a known activating PDGFRA or KIT lesion, if present in the screen (check presence only before pre-registration);
  - the slate's ERBB2, BRAF, MDM2 and EGFR pairs as general checks.
- **Limit-of-detection control:** down-sample each positive control's altered group to the size of the 4q12 group 1,000 times, and report how often it still meets "Supported". That is the test's real sensitivity, and it goes next to the verdict.
- **Negative controls:**
  - the same amplification status against every other compound in the screen, giving an empirical null and a calibrated rank for the composite;
  - two or three passenger amplicons of similar frequency with no kinase target.
- **Drug activity filter (assay-failure rule per drug):** a drug enters the composite only if it shows dynamic range and kills its in-pathway control lines. Fixed before the 4q12 contrast is read.
- **Dose sensitivity analysis:** viability at doses of about 1 µM and below.
- **Replication:** GDSC as a pre-specified second estimate, reported as "same cell lines, second laboratory", with a fixed-effect combination as secondary.
- **Unblinding:** state the MG-63 result from cycle 10, and give the primary estimate with and without MG-63.
- **Osteosarcoma output:** a line-selection table for a paid experiment, not a test. Candidates by copy number: OS252 (PDGFRA and KIT about 10 times average), MG-63 (PDGFRA 4.0), HuO9 (4q12 2.7), OS384 (4q12 2.2, VEGFA 2.9); VEGFA gains in HSOS1, CCLF_PEDS_0019_T, OS525. This table is the most useful thing E1 can give a laboratory.

**Worth doing?** Yes, redesigned, as one cycle that also absorbs E3. Expect "Inconclusive". Its real products are the line-selection table and a clear statement that the VEGFR2 part of lead 2 needs an animal or a patient sample, not a dish.

### E2 (single-cell location of the targets): the best item on the slate. Not wholly new; redesign and widen.

**Not new in part.** Cycles 2 and 11 already used GSE152048 and GSE318840, including a "tumour cells only" measure for CXCR4 and LRRC15. Cycle 11 itself recommended making directly measured tumour cells the primary measure. What is new: copy-number-based malignant calling, fibroblast against malignant-cell separation, and the compartment question. The plan must list what was already seen (for example, the share of tumour-classed cells with LRRC15 reads).

**Traps**

- **The hardest call is the one that matters.** Malignant osteosarcoma cells and fibroblasts are both mesenchymal and both make collagen. Marker genes cannot separate them. Copy-number inference can, but only with a clean normal reference, and a wrong reference invents copy-number changes.
- **The patient is the unit, not the cell.** About 100,000 cells from 11 tumours is n = 11. All intervals and rules must be per patient.
- **"Share of expression" is confounded** by how many cells of each type survive dissociation. Bone-forming tumour cells embedded in matrix are under-recovered; immune cells are over-recovered.
- **Dropout.** A cell with no reads for a low-abundance gene is not a negative cell. Per-cell positivity is biased low and depends on sequencing depth.
- **Ambient RNA** from burst tumour cells makes other cell types look positive.
- **Most GSE152048 tumours were sampled after chemotherapy;** stroma is over-represented in treated tumours. Record treatment status per sample from the source.
- **Copy-number inference cannot see focal events** such as 4q12. Do not try to link amplification to expression within these data.
- **RNA is not surface protein.** The drugs bind protein.
- **Lung metastases:** four with single-cell data. Descriptive only.

**Redesign**

- **Malignant calling:** one named copy-number method, fixed parameters, immune and endothelial cells as reference. A second method as a concordance check. Cells with ambiguous calls form a third group, reported, never forced.
- **Assay-validity rules, read before any target gene:**
  - fewer than 2% of immune and endothelial cells called malignant;
  - the two methods agree on at least a pre-set share of cells;
  - PTPRC and PECAM1 in malignant cells give the ambient floor, and COL1A1 in immune cells gives the leak the other way;
  - a tumour with fewer than about 50 malignant and 50 fibroblast cells is excluded for that contrast;
  - if fewer than 8 patients pass, the cycle is declared uninformative.
- **Primary measure:** per patient, pseudobulk expression (counts per million) in malignant cells against fibroblasts, as a log ratio, pooled across patients with a random-effects model. Secondary: share of malignant cells with any read, above the ambient floor.
- **Pre-set categories per target:** "mainly tumour cells", "mainly stroma", "both", "undetermined", with thresholds fixed in advance and a required consistency across patients (for example, same direction in at least three-quarters).
- **Add heterogeneity,** which matters more for cell therapies than for conjugates with a bystander effect: the share of patients in whom a large fraction of malignant cells has no detectable target RNA, reported with the dropout caveat.
- **Widen the gene panel, fixed in advance, so that one cycle answers the compartment question for every lead:**
  - lead 5: LRRC15, CD276, GPNMB, PTK7 (primary panel);
  - lead 2: KDR, PDGFRA, PDGFRB, KIT, VEGFA, MET. Is VEGFR2 RNA on endothelium only? This decides how to read E1 and what a paid experiment should be;
  - queue row 8: CXCR4 on tumour cells or immune cells, done properly this time;
  - lead 3: which cells make IL1A, IL1B, IL6 and CXCL8, in primaries and in the four lung metastases;
  - lead 4: DKK1 and PTK2.
- **Datasets:** GSE152048 and GSE162454 as the core (17 tumours); GSE318840 as already used. Candidates to verify before pre-registration (human tumour tissue, patient count, treatment status, overlap): GSE198896, GSE237070, GSE270231. I did not verify their contents.
- **Feasibility check first,** outcome-free: confirm the copy-number method runs within memory on the largest sample and passes the immune-cell control. Then pre-register.

**Worth doing?** Yes. It is tumour data from patients, it bears on four leads at once, and every answer is reportable.

### E3 (GDSC replication of cycle 10's hits): drop as a standalone cycle.

- Cycle 10 had no hits. Both tests were inconclusive; only the positive controls were clear. There is nothing to promote to a "two-screen result".
- GDSC tests largely the same cell lines, so pooling tightens the CCNE1 and adavosertib interval only a little, and the CCNE1 trials use other drugs anyway.
- Keep GDSC as the replication arm inside E1. If the pooled CCNE1 estimate is wanted, add it there as one pre-specified secondary line.

### E4 (signature reversal): drop, and not only because of the network.

- The poor-response and metastasis signatures come from bulk tumours, so they largely reflect cell mix (immune and stromal content), not a tumour-cell state a drug could reverse.
- The perturbation libraries were built in a handful of non-osteosarcoma lines.
- The method returns a ranked drug list whatever the input. For families, a list of named approved drugs is the highest overclaiming risk on the slate.

## 2. What I would do instead or in addition

### N1. A genetic arm for E1: is the 4q12 amplicon a driver or a passenger? (fold into E1, not a separate cycle)

- **Why:** a knockout or knockdown of PDGFRA or KIT is a cleaner cell-intrinsic test than a multi-kinase pill at up to 10 µM.
- **Blind data:** RNAi dependency (DEMETER2, already local in `data/engine/depmap/raw`) and the Sanger CRISPR screens (reachable; few osteosarcoma lines, so pan-cancer only). I looked at neither.
- **Not blind:** DepMap CRISPR, because of my look above. Report it, labelled as seen in consultation.
- **Endpoint:** dependency on PDGFRA (primary) and KIT in amplified-and-expressed lines against the rest, adjusted for cancer type.
- **Positive controls:** ERBB2, MET, EGFR and MDM2 amplification with dependency on the same gene, with the same down-sampling control as E1.
- **Negative control:** dependency on the amplified gene's non-kinase neighbours on 4q12.
- **Decision value:** if amplified PDGFRA or KIT is not a dependency even genetically, a dish experiment on lead 2 is poor value and money should go to an animal model or to the stored trial samples.

### N2. Published mouse-xenograft responses to the kinase pills against each model's copy number (a small evidence table, not a test)

- **Why:** a patient-derived xenograft has blood vessels. It is the only public setting where the vascular mechanism of lead 2 is present. The project already cites the 2019 study that matched osteosarcoma xenografts to drugs by amplification (VEGFA with sorafenib).
- **Data:** per-model results of the US paediatric preclinical testing programme for sorafenib, sunitinib, pazopanib, regorafenib and cabozantinib in its osteosarcoma xenograft panel (about six models), plus those models' published copy number. Feasibility must be checked first: I did not confirm that per-model tables and copy number are reachable from here (the paediatric cBioPortal is blocked; supplements via Europe PMC may work).
- **Design:** extraction rules fixed in advance; blind double extraction, as was done for cycle 12; output is a table of model, 4q12, VEGFA, drug, response. No statistics beyond counts.
- **Decision value:** shows a funder whether in-vivo evidence for the biomarker exists at all beyond one paper, and which models a laboratory could request. Stop at the feasibility check if fewer than about five models have both data types.

### N3. Is MYC's link to poor chemotherapy response cell-intrinsic? (one cycle, optional, after E2 and E1)

- **Honest framing:** what the MYC lead needs most is more patients, and the replication pool already does that. This cycle asks a different question: mechanism.
- **Data:** PRISM and GDSC; MYC copy number and RNA from DepMap.
- **Drugs: doxorubicin and methotrexate only.**
  - Ifosfamide is a prodrug activated by the liver and is inactive in a dish.
  - Cisplatin loses activity when stored in DMSO, the usual solvent in these screens. Use cisplatin only if its positive control passes.
- **Positive controls:** SLFN11 RNA with sensitivity to DNA-damaging drugs; ABCB1 RNA with doxorubicin resistance. Both are large, well-replicated effects.
- **The main confounder:** growth rate. Fast-growing lines die more easily in a five-day assay, and high-MYC lines grow fast. Adjust for doubling time or the screen's own growth covariate, as primary.
- **Reading, fixed in advance:** resistance in MYC-high lines after adjustment supports a tumour-cell mechanism and an isogenic-line laboratory experiment. No effect, or more sensitivity, points to the tumour's surroundings or to a marker of something else. Neither result changes the patient-level evidence.
- Cell lines are not patients; a null does not weaken cycle 15.

### Not proposed

- More small-cohort outcome tests of the same markers: the replication pool covers it.
- Anything that outputs a ranked list of drugs.

## 3. Recommended order

1. **E2, widened (cycle 25). The single best first experiment.**
   - It uses patient tumours, not cell lines.
   - It answers a concrete question for leads 2, 3 and 5 and for queue row 8 in one pre-registered pass.
   - Its lead-2 panel decides how E1 should be read: if VEGFR2 RNA sits on endothelium and PDGFRA or KIT on tumour cells, E1's redesign is confirmed before it is run.
   - Any outcome is useful to an antibody or cell-therapy group, and none of them tells a family what to do.
   - It fixes a weakness cycles 2 and 11 named themselves.
2. **E1 redesigned, with N1 and the GDSC arm inside it (cycle 26).** E3 is absorbed.
3. **N2 feasibility check** (an hour); run only if the data are there.
4. **N3**, optional.
5. **Queue row 18** is now unblocked by the Sanger files, if a cheap existing question is preferred to N3.
6. **E4:** dropped.

Two cycles done properly are better than four. Each needs its outcome-free feasibility check before the pre-registration, as cycle 23 did.

## 4. Overclaiming risks for families

- **"Virtual drug screen", "lab-grade", "like a lab would run".** These are re-analyses of screens other laboratories ran, mostly on other cancers' cells. Public text should say that, and should not say the project "tested drugs".
- **"Respond more to the pills".** A reader may take this as "a tumour with this change will respond". Say "cancer cells in a dish, mostly not osteosarcoma", every time, and that no patient was studied.
- **A null in E1 must not read as "the biomarker failed".** The VEGFR2 mechanism cannot be tested in a dish. Equally, "Supported" would be driven by glioma and lung lines.
- **"The method works."** Positive controls with hundreds of altered lines do not show that a ten-line test had power. Put the down-sampled detection rate beside the verdict.
- **"Two-screen result" and "independent replication".** GDSC and PRISM share cell lines. Say "second laboratory, same cell lines".
- **E2: "where the targets are" and "the analogue of immunostaining".** It measures RNA, mostly in tumours sampled after chemotherapy, from about 17 patients. Write "RNA for the target was found mainly in…", not "the target is on…".
- **E2 and open trials.** "LRRC15 is mainly in stroma" could be read as "the LRRC15 trial will not work". It does not follow: a conjugate can act through neighbouring cells. Families may be weighing these trials. State what the result does not mean, and give no view on any trial.
- **"Step 0 of the crowdfunding initiative."** A result must not be shaped by a fundraising need. Commit in the pre-registration that the fundraising text will report the result whatever it is, including "inconclusive".
- **Named approved drugs** (E1's seven pills, N3's chemotherapy drugs) in family-facing text need the standing line that nothing here is a reason to ask for, change or stop a treatment.
- **N3:** "MYC makes tumours resist chemotherapy" must not appear. The patient evidence is one modest supported result with two inconclusive replications.

---

## What was done with this advice (coordinator, 2026-12-08)

- **Adopted the order.** E2, widened to the full gene panel above, becomes engine cycle 25. E1, redesigned with N1 and the GDSC arm, becomes engine cycle 26. Each gets an outcome-free feasibility check before its pre-registration.
- **E3 dropped as a standalone cycle.** GDSC is kept as the replication arm inside cycle 26.
- **E4 dropped.** This was for scientific reasons as well as network access.
- **N2 (published xenograft responses against copy number):** a feasibility check only, after cycle 26.
- **N3 (whether MYC's link to chemotherapy response is cell-intrinsic):** deferred.
- **Cycle 26 constraints:** DepMap CRISPR is recorded as not blind, so N1 uses RNAi and the Sanger CRISPR screens. MG-63 is recorded as already unblinded, and cycle 26 reports its primary estimate with and without it.
- **Overclaiming risks:** each one listed above goes into both plans as a wording rule for the reports.
