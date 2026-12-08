# Second-model consultation: research slate, December 8, 2026

*Under PROCESS.md rule 7, the second frontier AI model reviewed the proposed slate before any new cycle was planned. Its advice and the decisions taken follow.*

## Proposed slate
1. **Cycle 23:** 9p21 and MYC copy number against chemotherapy response in GSE33153 (Leiden, 30 with a Huvos grade), possibly adding E-MTAB-3034 (Munich).
2. **Cycle 24:** 264 dogs with copy-number calls (Garg 2026): KIT/PDGFRA/KDR and MYC against relapse.
3. **Rescan** of Treehouse and PedcBioPortal.

## Advice
- **Cycle 23: redesign.**
  - 30 patients cannot reach a verdict, and GEO holds only integer copy-number states, so cycle 22's per-SD scale does not transfer.
  - 11 of the 32 overlap GSE21257, where cycle 15 already saw the 9p21 RNA result.
  - Proposed design: reprocess the Leiden and Munich SNP6 CEL files through one pipeline (about 66 patients) and test 9p21 loss as the single primary hypothesis, pooled. MYC becomes secondary. Fix in advance a secondary meta-analysis with cycle 22, and a sensitivity analysis without the overlapping patients. Check that the pipeline works before pre-registering.
- **Include an outcome-free calibration.** In the Leiden patients with both RNA and SNP6, measure how well MYC RNA tracks MYC copy number, and the 9p21 RNA score tracks 9p21 loss. This shows what cycle 15 actually measured.
- **Cycle 24: low value as proposed.**
  - Garg 2026 already reports MYC as prognostic in these dogs.
  - KIT/PDGFRA/KDR is one locus.
  - No dog received a VEGFR pill, so the result cannot inform lead 2.
  - 155 of these dogs overlap cycle 21.
- **Rescan: at most an hour.** Treehouse is still refused by the network proxy, and PedcBioPortal's API needs a login.
- **Missing, and higher value:**
  - GSE87437 (21 Rizzoli tumours, RNA and Huvos) as a cheap replication of the MYC RNA result. Check overlap with GSE21257 first.
  - A second-model re-check of family-facing and older pages that were checked by the same model before December 7.
  - Preparing the human expert review.
- **Do not:**
  - run three small cycles where one pooled test would do;
  - present dog MYC as a discovery;
  - count the Leiden patients as independent of cycle 15;
  - download the 11 GB CytoScan set, which has no outcomes.

## Decisions
- **Adopted:**
  - cycle 23 as redesigned, with the calibration inside it and a feasibility check before the plan;
  - a GSE87437 MYC RNA replication as cycle 24;
  - a second-model re-check of the most-read pages, family-facing pages first.
- **Dropped:**
  - the dog copy-number cycle;
  - the rescan (both sources unreachable without a login or a network change).
- **Not started:** applying for any portal login. That is the owner's decision.
