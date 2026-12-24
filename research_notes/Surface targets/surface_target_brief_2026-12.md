# Surface targets for osteosarcoma: B7-H3 and LRRC15

*Private working brief for the December 15 lab-and-funding session. Not a public page. For John research project, December 12, 2026 (v3 — every claim below checked against the paper's own text or the trial registry; outreach-ready subject to the owner's decision to reach out).*

## One-line summary

Two cell-surface proteins — **B7-H3** and **LRRC15** — are already in or near the clinic as osteosarcoma drug targets. The question cycle 25 tried and failed to answer (is the target on the tumour cells or the cells around them?) has, in the past year, been **largely answered by other groups** using better tools: both proteins are on the osteosarcoma tumour cells. That changes the project's best move from "propose a study to find out" to "connect with the groups doing this, and help with the harder problem they've uncovered — the target is patchy across a tumour, so one drug may not reach all of it."

---

## Why these two targets

Both are on the cell surface, so an antibody-based drug — an antibody–drug conjugate (ADC) or a CAR-T cell — can reach them. Both already have osteosarcoma data, which is rare for this disease:

- **B7-H3 (gene CD276):** B7-H3 CAR-T cells are in the clinic for osteosarcoma now — a phase 2 trial giving them after standard chemotherapy in newly diagnosed high-risk patients (NCT07428993, recruiting), and phase 1 trials in relapsed/refractory paediatric solid tumours or sarcomas that include osteosarcoma (NCT04897321, NCT07222735, NCT06500819, all recruiting). B7-H3 ADCs are active in paediatric models (preclinical).
- **LRRC15:** the ADC ABBV-085 completed a first-in-human phase 1 trial (sarcomas incl. osteosarcoma), and in 2026 a LRRC15-targeting **CAR-T** was published for osteosarcoma (preclinical). A newer LRRC15 ADC, SOT106, has a phase 1/2 trial in osteosarcoma and soft-tissue sarcoma registered (NCT07801222, not yet recruiting as of its September 2026 update).

So neither is blue-sky — both are being drugged. The project's value is not to re-prove that; it is to help with the targeting questions that decide which patients such a drug could help.

---

## The crux: where does the protein sit? (now largely answered)

For a surface-targeted drug, cell-of-origin is the key question. If the target is on the **tumour cells**, the drug can kill the tumour directly; if only on the **support cells** (fibroblasts, vessels), the rationale is weaker and patient selection harder.

### B7-H3 — on the tumour cells (well established)
- By protein staining (IHC) of **61 primary osteosarcomas**, B7-H3 was positive in **91.8% (56/61)**; only 5 (8.2%) had no tumour-cell expression. Staining was **"predominantly in the membrane and cytoplasm of tumour cells."** Case-matched normal bone was essentially negative. Higher B7-H3 tracked with worse survival, more metastasis and earlier recurrence. *(PLoS One 2013;8(8):e70689, PMID 23940627 — read in full.)*
- Consistent with our cycle 25, where CD276 RNA was present in tumour cells (though the RNA signal was highest in blood-vessel cells — a known difference between RNA and where the protein ends up).
- **Note:** B7-H3 does **not** appear in the 2026 spatial surfaceome atlas below at all (checked against its full text). Its strength rests on the dedicated IHC above plus clinical CAR-T momentum, not on that atlas.
- **Bottom line:** mature, well-characterised osteosarcoma target. The opportunity is **connection** with the CAR-T trial groups, not new data.

### LRRC15 — on the tumour (cancer) compartment, newly shown by spatial data
- LRRC15 is famous as a **cancer-associated-fibroblast (stromal) marker** in most (epithelial) cancers. But in **mesenchymal tumours — sarcomas, which osteosarcoma is — it is also on the cancer cells**: "LRRC15 was expressed not only by stromal cells but also by cancer cells" in a 711-case soft-tissue-sarcoma IHC study, rising with grade. *(Cancers 2020;12(3):757, PMID 32210091 — read.)*
- **New and decisive (2026 spatial atlas):** spatial transcriptomics on **26 osteosarcoma samples from 19 patients** (mostly aggressive/relapsed) compared **cancer regions vs stromal regions** directly. Of 3,545 surface genes, 306 were enriched in cancer regions; **LRRC15 was among the 18 genes enriched in the cancer compartment across all samples**, and is one of a validated **9-gene osteosarcoma surface signature** (FRMD6, ANKH, **LRRC15**, PTH1R, MXRA8, CLMP, MMP14, RHBDL2, IFITM5), confirmed by IHC. LRRC15 also showed **low expression in all normal tissues, notably lung** (relevant to safety and to lung metastases). *(Nat Commun 2026;17:8294, PMID 42399228 — read; this is the direct, protein-validated answer to cycle 25's question.)*
- **New therapeutic (2026 CAR-T):** a LRRC15-CAR-T for osteosarcoma. LRRC15 protein confirmed by IHC on a tissue microarray of **18 paediatric osteosarcomas** (median H-score 113.5 of 300; range 0–236; a majority >100). Limited in normal tissues. CAR-T was specific and cytotoxic in vitro and improved survival in several mouse osteosarcoma models (one construct cleared an orthotopic tumour with no recurrence at 10 weeks); reported positive safety. *(Clin Cancer Res 2026;32(8):1557-1573, PMID 41627173 — read.)*
- **Honest caveats that matter:**
  - The CAR-T paper did **not** state the patient-level compartment (tumour cell vs CAF) for its TMA, and in one mouse xenograft LRRC15 was **"most prominent at the tumour–stromal interface."** So "on the tumour compartment" is strongest from the spatial atlas; the picture is not uniform.
  - LRRC15 is **patchy**: H-scores ranged down to 0, and the earlier ABBV-085 osteosarcoma models showed response only where LRRC15 was high (and some effect was the drug's chemotherapy payload, not LRRC15 targeting).
  - The 2026 atlas cohort was mostly **relapsed/metastatic** disease (17 of 19 patients died); primary, pre-chemotherapy tumours are less covered.
  - **The one apparent conflict:** a 2026 conference abstract (not on PubMed; seen only through a secondary report, so **not verified and not to be cited**) reportedly scored *membranous* expression of six surface targets incl. LRRC15 and B7-H3 across 342 specimens of 38 paediatric/AYA tumour types and found little LRRC15 staining. Osteosarcoma-specific studies point the other way: LRRC15 staining in **63 of 69 (91.3%)** osteosarcomas, strong (3+) in 37.7% and moderate (2+) in 36.2%, with membrane localisation in cell lines, and higher LRRC15 linked to more metastasis, chemoresistance and shorter 5-year survival *(J Orthop Res 2020;38(11):2362-2372, PMID 32902907 — abstract read)*; ≥10% LRRC15+ cells in 59% of paediatric OS (sponsor data, secondhand); and the CAR-T TMA above. So the honest reading is **not** "is LRRC15 there" (it mostly is) but "**how much drug-reachable membranous LRRC15, by what cutoff**" — which is exactly the unsettled, additive question in the opportunity list.

---

## What cycle 25 established, and why the field moved past it

Cycle 25 asked the right question with the wrong instrument. Single-cell RNA from dissociated tumours is noisy (dropout; tumour cells in bone under-recovered; it measures RNA, not surface protein), and it returned "inconclusive" for both genes with a failed positive control. The 2026 spatial atlas answered the same question cleanly because **spatial transcriptomics keeps each cell's location**, so it can separate cancer regions from stroma without dissociation — and it validated the result with protein staining. **Lesson: this is a protein/spatial question, and others have now largely answered it. Re-running a cycle-25-style analysis would add nothing.**

---

## So what is actually worth doing (the real opportunity)

The naive plan — "propose an IHC study to find out where LRRC15/B7-H3 sit" — is **largely already done** by the 2026 papers. The sharper, non-duplicative opportunities:

1. **Connect with the groups doing this work.** The B7-H3 CAR-T trial teams and the LRRC15 spatial-atlas / CAR-T groups are the natural experts and collaborators. A short, honest note (what For John is, what cycle 25 showed, that the project maps and checks osteosarcoma leads) could open a door. **No researcher is contacted without the owner's say-so.**
2. **Help with the harder problem the atlas revealed: heterogeneity / antigen escape.** The real obstacle is not "is the target there" but "the target is patchy across the tumour, so a single-antigen drug may miss parts of it." The atlas says so directly: its staining showed "a heterogeneous distribution of signature components across different cell populations, suggesting that no single target is uniformly expressed throughout the tumor," and "the compartmentalized expression pattern we observed argues against single-target approaches and instead supports combination strategies or sequential targeting based on individual tumor profiles" *(verified against the full text)*. The CAR-T paper names antigen escape as a limit. A useful project contribution would be a clear write-up of which osteosarcoma surface targets co-occur and which are mutually exclusive across patients — a question the public atlas data can speak to.
3. **One genuinely open sub-question the project could own:** is LRRC15's cancer-compartment enrichment also true in **primary, pre-chemotherapy** osteosarcoma (the atlas was mostly relapse/metastasis), and does the patient-level staining sit on tumour cells or the tumour–stroma interface (the one unresolved point across the 2026 papers)? This is still a "needs a partner" IHC/spatial question, but it is now **specific and additive**, not a redo — and the atlas authors call for exactly it: spatial biomarkers "require validation using cost-effective approaches, such as immunohistochemistry on whole tissue sections, to expand cohort sizes and more comprehensively assess intra- and inter-tumor heterogeneity." So the right study is **whole-section staining of LRRC15 (and the other signature genes) in a larger, mostly primary-tumour cohort**, scoring how patchy each target is — not the narrow "is it there" study we first had in mind.

---

## How this feeds the December 15 session

- **B7-H3:** opportunity = **connection** (CAR-T trial groups), not new data.
- **LRRC15:** opportunity = **connection** (atlas / CAR-T groups) + a **specific, fundable sub-question** (primary-tumour compartment), not a broad IHC prevalence study (done).
- **Crowdfunding framing:** the fundable piece is a focused, archive-based IHC/spatial study of a modest, nameable cost. A real figure needs a lab's quote — **do not invent a number.**
- **Relation to the PDGFRA experiment (queue Q39):** Q39 is a live-cell drug test; this is a tissue/spatial question. Different labs. Q39 is the more developed package; the surface-target thread is now mostly an **outreach-and-connect** play plus one specific add-on question.

---

## What is solid vs what to double-check before any outreach

- **Solid (read from primary sources):** B7-H3 on OS tumour-cell membrane/cytoplasm, 91.8% of 61 (PMID 23940627). LRRC15 on sarcoma cancer cells (PMID 32210091); LRRC15 enriched in the OS cancer compartment spatially and in a validated 9-gene signature, low in normal/lung (PMID 42399228); LRRC15 CAR-T with TMA protein confirmation, median H 113.5/18 tumours (PMID 41627173).
- **Checked Dec 12 (v3):** atlas combination wording and absence of B7-H3 (full text); trial phases, sponsors and statuses (ClinicalTrials.gov registry, Dec 12); the 2020 osteosarcoma LRRC15 study's PMID and numbers (abstract). **Still unverifiable:** the 2026 conference abstract reporting low LRRC15 staining — leave it out of anything outward-facing. Trial statuses change; recheck the registry on the day of any outreach.
- **Owner's rules applied:** no medical advice; nothing here is a reason to seek, change or stop a treatment; no patient data; citations by journal/year/PMID without researcher names, matching the project's public style. Private brief; not published.

## Sources
- B7-H3 osteosarcoma IHC + prognosis: PLoS One 2013;8(8):e70689, **PMID 23940627** *(read in full)*.
- B7-H3 CAR-T osteosarcoma trials (ClinicalTrials.gov, checked Dec 12, 2026): NCT07428993 (phase 2, St. Jude, newly diagnosed high-risk OS); NCT04897321 (phase 1, St. Jude); NCT07222735 (phase 1, St. Jude, with radiation); NCT06500819 (phase 1, Stanford) — all recruiting.
- LRRC15 in osteosarcoma, 69-patient TMA: J Orthop Res 2020;38(11):2362-2372, **PMID 32902907** *(abstract read)*.
- SOT106 (LRRC15 ADC): NCT07801222, phase 1/2, not yet recruiting *(registry, Dec 12, 2026)*.
- LRRC15 on sarcoma tumour cells, 711-case IHC: Cancers 2020;12(3):757, **PMID 32210091** *(read)*.
- ABBV-085 (LRRC15 ADC) osteosarcoma xenografts + phase 1: Mol Cancer Ther 2021;20(3):535-540, **PMID 33298592** *(read)*.
- Osteosarcoma spatial surfaceome atlas (LRRC15 cancer-compartment, 9-gene signature): Nat Commun 2026;17:8294, **PMID 42399228** *(read)*.
- LRRC15-CAR-T osteosarcoma (TMA IHC, preclinical): Clin Cancer Res 2026;32(8):1557-1573, **PMID 41627173** *(read)*.
- For John cycle 25 (single-cell RNA, target location): `reports/Engine cycle 25 ...md` *(internal)*.

*Provenance: literature search and synthesis by the For John session (Claude Opus models); six primary-source papers fetched and quoted by separate web-fetch sub-agents, with each sub-agent flagging which parts it read verbatim vs from a page summary. This is a private working document, not public project text, so the full publication check protocol was not run; anything from here that becomes public or outward-facing gets the normal independent check first. In v3 the remaining points were checked directly against the atlas full text, the PubMed abstract and the trial registry; the one claim that could not be verified (a 2026 conference abstract) is marked not to be cited.*
