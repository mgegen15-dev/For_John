# Audit M: deep audit of the ten older reports, December 2, 2026

*Six independent frontier-AI auditors each checked one or two of the reports last reviewed on November 20, before the current review process, from scratch. A separate frontier-AI fixer then applied each audit, re-checking every finding at its source before changing anything. The fixes were themselves verified independently before the pages were stamped; that verification is recorded in Audit N. All of this was done read-only against the repository, except the fixers, who each edited only their assigned files.*

## Scope and results

| Audit | Files | Findings | Applied |
|---|---|---|---|
| M1 | Approved drugs worth testing; Dog genome re-analysis scope | 15 | 14 in the reports, 1 in SUMMARY |
| M2 | Copy-number changes and the kinase-pill biomarker; Osteosarcoma pooled control dataset | 16 | 13 in the reports, the rest in other files |
| M3 | New surface targets for osteosarcoma (and its protein-check notes) | 15 | 15 |
| M4 | Stopping lung metastasis in osteosarcoma | 14 | 14 |
| M5 | Why kinase-inhibitor pills work; Brief: pet dog trial of FAK or DKK1 blockade | 17 | 17 (2 in part) |
| M6 | Osteosarcoma literature map; What's new in osteosarcoma research | 17 | 17 |

**The most important corrections:**
- **AOST2032 (COG front-line cabozantinib):** four pages called it suspended. The registry has listed it as recruiting again in an update submitted November 23, 2026, though on December 2, 201 of its 205 sites were still marked suspended.
- **Post-surgery IL-1 blockade (SUMMARY item 3):** CANOPY-A, a 1,382-patient trial of IL-1 beta blockade after lung-cancer surgery, missed its primary endpoint. This contrary evidence was missing and is now on the summary, the home page, the ranked leads and the report.
- **The pill benefit range:** "40–50%" became "about half (41–53%, depending on how one trial is counted)". The pill-treated patient count became about 320 (323), not 309, after adding OLIE's 14 crossovers; the power table was recomputed.
- **Trial descriptions corrected:** NCT03612466 is a withdrawn osteosarcoma radiopharmaceutical trial, not a stem-cell-mobilisation study. NCT04671693 gives no vitamin D. MRC2 has an adult sarcoma programme (ADCE-D01, NCT06797999), and the report had said it had none.
- **Family-facing wording:**
  - the vitamin D row now says plainly that it is a research question, not a reason to take supplements;
  - "Expect it to work" is gone;
  - the lung-relapse "1 in 5" figure is limited to the trial group it describes;
  - the PTK7 and other conjugate trials are now marked adults-only where they are;
  - the LRRC15 osteosarcoma trial is described as open from age 12 only after a first, adults-only group.
- **Older claims updated with the project's own newer results:**
  - MYC amplification had no survival link in TARGET-OS;
  - LRRC15 RNA had no survival link;
  - the macrophage score was inconclusive in new cohorts (engine cycle 14).
- **Overstatements removed:**
  - the pet-dog brief's "only randomized win in relapse" (SARC024 and OAIE also met their endpoints);
  - "adding the pill delayed progression" (OLIE missed its threshold);
  - "work in dogs has already begun";
  - CXCR4 "consistent mouse data".

The full audit records and fixer reports follow, unedited.

---

## Appendix M1: audit record

### Legacy audit: reports/Approved drugs worth testing in osteosarcoma.md; reports/Dog genome re-analysis scope.md

Auditor: a1. Audit date: December 2, 2026. Nothing in /home/user/for_johnny was edited. All scratch work is in `scratchpad/legacy_audit/work_a1/`.

## Method

**Recomputed from repo data (read-only; no repo scripts run)**
- `data/osteosarcoma_repurposing_candidates.csv` (1,141 rows). I checked all 20 shortlist rows against the report table: score, drug, approval year, median TPM, % of tumours ≥ 5 TPM, gene paper counts (animal / patient), drug-paper counts and verdict. I also checked the RARA/RARB/RXRA per-gene counts, the existing-lead scores (PTK2, IL6R, IL6, IL6ST, IL1R1, ITGB3, F2R, PTGS1, CXCR1, CXCR2), the absence of DKK1 and LPAR1, MMP2 (347 papers), the MTOR trial list (21 NCTs), the number of genes crediting metformin (51), and the count of review notes (156).
- Hand-recomputed the score components for AKT1, CXCR4, VDR and EPAS1 from the formula in the report. They match, within rounding.
- `data/repurposing_raw/`: ChEMBL record counts (4,225 / 1,892 / 7,561), `build.json` (2,400 drugs, 1,141 genes) and the cached ClinicalTrials.gov hits. `data/osteosarcoma_trials.csv` has 758 rows.
- `data/surface_targets_raw/`: F3 GTEx lung median is 96.65 TPM; the tumour median is 12.78 TPM in 88 tumours.

**Recomputed from NCBI (dog report)**
- I re-ran the SRA query `"Canis lupus familiaris"[Organism] AND osteosarcoma AND "wgs"[Strategy]` (esearch + esummary on all 743 records). I parsed run counts, total bases, BioProject and library names, then counted dogs per project.
- I fetched BioProject esummaries for all ten projects.

**Sources fetched**
- PubMed efetch for all 36 PMIDs cited in the two reports (plus 22173290).
- PubMed searches: capivasertib/AZD5363, mavorixafor, belumosudil, belzutifan, tisotumab and pexidartinib, each with osteosarcoma; JAK inhibitors with osteosarcoma; COTC021 and COTC022.
- PMC full text of PMID 33753454 (PMC8172450) and of PMC11042397. The second names the 324-dog trial "COTC021/022".
- ClinicalTrials.gov API v2:
  - live records for NCT03612466, NCT02465060 and NCT04671693;
  - live searches with osteosarcoma as the condition for 16 drug names;
  - live counts of paediatric interventional trials for the 10 drugs in the report's "Children" column. All 10 match.

**Could not check**
- The Thai Clinical Trials Registry (thaiclinicaltrials.org): no connection from here. The TCTR20190701001 identifier is in the PubMed record of PMID 40938558.
- The Integrated Canine Data Commons holdings for COTC021/022 outcomes.
- FDA labels (openFDA/DailyMed).
- Full texts behind the "abstract only" claims.
- The per-dog identity of the 18 shallow PRJNA525883 runs (L001T…L106T) against L1–L24.

## Findings

**1. INCONSISTENCY: Approved drugs, CXCR4 row of "The eight new ideas" ("Our view" cell)**

> "Strong rationale and the most immediately usable drug, but the immune question could make it harmful. Already flagged in the lung-metastasis report"

- **Problem:** The row's evidence cites only patient data that favour the idea. Three newer results in the project say otherwise, and the report does not mention any of them:
  - **PMID 22173290** (223 pretherapeutic tumours): "expression of CXCL12 and CXCR4 [correlates] with a better long-term outcome and with a lower prevalence of metastases" (abstract). This is the opposite of PMID 15814634.
  - **Engine cycle 2** (Nov 24): CXCR4 RNA in lung metastases vs primaries was +0.43 SD (−0.05 to +0.91), then +0.06 after adjusting for immune content. Verdict: inconclusive.
  - **"Do the leads predict survival"**, lead 14 row: "No information".
- **Consistency:** Ranked leads lead 14 already carries all three ("Patient data point the other way"; "Our own test found no support"). This report is now the outlier.
- **Suggested replacement for the cell:** "Plausible but contested: the oral drug is usable, but in 223 patient tumours CXCR4 went with *better* outcome (PMID 22173290), our own comparison of lung metastases with primaries was inconclusive (engine cycle 2), and blocking it may keep killer T cells out. Settle the direction in patients before any animal study."
- **Suggested addition to the "Biggest problem" cell:** "In 223 patient tumours, strong CXCR4 and CXCL12 staining went with fewer metastases and better outcome, the opposite of the 47-tumour RNA study (paper, abstract only; PMID 22173290)."

**2. INCONSISTENCY / OVERSTATEMENT: SUMMARY.md finding 4 (repeats this report's headline)**

> "A screen of 2,400 approved and late-stage drugs adds two weaker ideas, AKT and CXCR4 blockers, both with consistent mouse data and real contradictions."

- **Problem:** The CXCR4 mouse data are not consistent:
  - PMID 18071913: "these results could only be consistently reproduced when the cells were pre-treated with the inhibitor".
  - PMID 27300512: blocking CXCR4 signalling "significantly accelerated tumor growth" of the primary.
- The report itself lists both. The newer patient-side contradiction is in finding 1.
- **Suggested replacement:** "A screen of 2,400 approved and late-stage drugs adds two weaker ideas: AKT blockers, which slowed every mouse model tested, and CXCR4 blockers, whose mouse results are mixed and whose patient studies disagree on direction."

**3. INCONSISTENCY: Approved drugs, AKT row ("Our view")**

> "Best single new lead: consistent slowing across models, an approved oral drug."

- **Problem:** The newer survival check is not mentioned. "Do the leads predict survival" found "AKT2: more RNA went with *longer* survival (HR 0.42 per doubling, 0.21–0.81, p = 0.010, q = 0.20), the opposite of the lead's logic … **Weakens slightly.**" Ranked leads lead 13 already records this.
- **Suggested addition after the quoted sentence:** "A later check in 85 TARGET-OS patients found no support: more AKT2 RNA leaned towards longer survival, not shorter (not significant after correction; `reports/Do the leads predict survival.md`)."

**4. INCONSISTENCY: Approved drugs, CSF1R row and Retinoids row**

> CSF1R, cheapest next experiment: "Re-analyse the TARGET-OS RNA already in this repository for macrophage subtypes against outcome, before any animal work"
>
> Retinoids, "Our view": "which fits the patient data better than CSF1R blockade does"

- **Problem:** Engine cycle 14 (Nov 26) has partly done this experiment, with total macrophage genes rather than subtypes. The Leiden result (PMID 21372215) reproduced in its own data, but in 155 independent patients the pooled HR was 0.85 (0.67–1.08), with TARGET-OS at 0.74 (0.55–1.00). Verdict: inconclusive.
- Engine cycle 20 found a macrophage lean towards better chemotherapy response, also inconclusive.
- So "the patient data" that both rows lean on rest on a single-cohort finding that did not clearly replicate.
- **Suggested replacement (CSF1R next experiment):** "Score macrophage subtypes (not just total macrophages) against outcome; a total-macrophage score was inconclusive in 155 independent patients (engine cycle 14)."
- **Suggested replacement (Retinoids view):** "Promising because it reprogrammes macrophages rather than removing them; the patient evidence that macrophages protect comes mainly from one cohort and was inconclusive in new patients (engine cycle 14)."

**5. ERROR: Approved drugs, paragraph after "Does the drug reach bone and lung?"**

> "none has an osteosarcoma trial on ClinicalTrials.gov (registry). The only hits were … a withdrawn stem-cell-mobilisation study using plerixafor (NCT03612466)"

- **Evidence:** The live record of NCT03612466 shows:
  - Title: "A Dose Finding Study of CycloSam® (153Sm-DOTMP) Combined With External Beam Radiotherapy to Treat High Risk Osteosarcoma and Other Solid Tumors Metastatic to Bone". Conditions: "Osteosarcoma", "Bone Metastases".
  - Status WITHDRAWN, enrolment 0 ("withdrawn before any participants could be enrolled").
  - Mozobil (plerixafor) is listed only "to help mobilize hematopoietic stem cells … for collection".
- **Problem:** This is an osteosarcoma treatment trial in which plerixafor was supportive care, not a stem-cell-mobilisation study. Calling it that contradicts "none has an osteosarcoma trial". The same wording is in Ranked leads lead 14 ("a withdrawn stem-cell-mobilisation study (NCT03612466; registry)"). The lung-metastasis notes already call it a "false match" (`research_notes/Lung metastasis/notes.md` l.488).
- **Suggested replacement:** "none has been tested against osteosarcoma in a trial on ClinicalTrials.gov (registry). Three hits are not such tests: an adult all-comer basket trial that includes capivasertib (NCI-MATCH, NCT02465060; osteosarcoma not among its conditions); a withdrawn, never-enrolled osteosarcoma trial of the radiopharmaceutical 153Sm-DOTMP that listed plerixafor only for stem-cell collection (NCT03612466); and a survivorship programme that measures vitamin D levels (NCT04671693) (registry, rechecked December 2, 2026)."
- Also fix Ranked leads lead 14 the same way.

**6. ERROR: Approved drugs, same paragraph**

> "a survivorship programme using cholecalciferol (NCT04671693)"

- **Evidence:** In the live record, the only intervention is "PASCA intervention" (type OTHER). Neither "cholecalciferol" nor any vitamin D product appears as an intervention. Vitamin D appears only as an outcome: "Incidence of insufficiency / deficiency of 25(OH) vitamin D".
- **Suggested replacement:** "a survivorship follow-up programme that measures blood vitamin D levels (NCT04671693)". This is folded into the sentence in finding 5.

**7. OVERSTATEMENT (family misreading): Approved drugs, Vitamin D row**

> "Cheapest idea on the list; worth a correlation study, not yet a drug study"

- **Problem:** Cholecalciferol is sold over the counter. A parent reading "cheapest idea" next to "approved for decades" could start supplements. The only safety signal in the row comes from active vitamin D: calcitriol in mice "exhibited weight loss and elevated serum calcium levels" (PMID 28643892). No study cited shows that supplements help patients.
- **Suggested addition to the cell:** "Nothing here shows that vitamin D supplements help people with osteosarcoma; the active form raised blood calcium and caused weight loss in mice. Families should not start supplements on the strength of this page; ask the treating team."

**8. OVERSTATEMENT (minor): Approved drugs, AKT row**

> "Expect it to work, if at all, alongside chemotherapy"

- **Problem:** Lifted out of context, "Expect it to work" reads as a prediction of benefit.
- **Suggested replacement:** "If it has any effect, it is most likely to be alongside chemotherapy, not alone."

**9. MINOR: Approved drugs, Dead ends, mycophenolate row**

> "registered only in the Thai Clinical Trials Registry (TCTR20190701001; registry), treated 15 patients; most could take only 3 g a day, and only 1 (6.7%) had stable disease as best response."

- **Evidence:** The PMID 40938558 abstract says: "At 16 weeks, the PFS rate was 40%, with only one patient (6.7%) achieving stable disease."
  - "As best response" is not in the abstract.
  - The 40% figure is omitted.
- **Label problem:** The "(registry)" label claims the registry record was read. The TCTR site is unreachable from here, and the identifier comes from the PubMed record. "Only" was not checked against other registries.
- **Suggested replacement:** "registered in the Thai Clinical Trials Registry (TCTR20190701001, as cited in the paper's PubMed record) and not on ClinicalTrials.gov, treated 15 patients; most could take only 3 g a day. At 16 weeks 40% were free of progression, but only 1 (6.7%) achieved stable disease, and the authors call it a negative trial (paper, abstract only; PMID 40938558)."

**10. MINOR: Approved drugs, Dead ends, mycophenolate row**

> "Ranked 7th of 1,141 before review"

- **Evidence (CSV):** CD4, AKT1, KEAP1, CXCR4 and EPAS1 come first. IMPDH1 and IMPDH2 are tied at 79.1, which is 6th and 7th.
- **Suggested replacement:** "Ranked 6th of 1,141 before review (IMPDH1 and IMPDH2 tied)".

**11. MINOR: Approved drugs, Summary**

> "The screen ranks the project's existing FAK, IL-6/IL-1 and platelet leads in the same band as its own best new candidates, which suggests the scoring is sensible."

- **Problem 1:** The agreement is not independent. The existing leads came from the same osteosarcoma literature that supplies 30 of the 100 score points.
- **Problem 2:** The report itself shows only part of the IL-6 lead in that band:
  - the top of the IL-6 range (IL6ST 73.0) is called "probably an annotation artefact";
  - IL6R (tocilizumab) scores 45.9;
  - CXCR1/2 (lead 9) score 33–38.
- **Suggested replacement:** "The screen scores the project's existing FAK, IL-1 and platelet leads in the same band as its best new candidates, a consistency check rather than independent validation, since both draw on the same literature."

**12. INCONSISTENCY: Dog genome, Summary**

> "That turns the lead from 'is the genome-shattering pattern … present in dogs?' into a better question: **does it predict outcome in dogs, as genome-wide loss of heterozygosity does in people?**"

- **Problem (a): it conflates two measures.** The PMID 39814020 abstract reports LTA chromothripsis in "about half" of tumours. Separately, it reports "the level of genome-wide loss of heterozygosity as a strong prognostic indicator". The pattern ("it") was not reported as prognostic; LOH was.
- **Problem (b): the project's own replication is not mentioned.** "Do the leads predict survival" (lead 12 row) found genome-wide LOH did not predict outcome in TARGET-OS. "If anything, more LOH leaned towards *fewer* relapses (HR 0.55, 0.28–1.05, p = 0.06) … **Weakens slightly.**" Ranked leads lead 12 records this; this report does not.
- **Suggested replacement:** "That turns the lead into a better question: does genome-wide loss of heterozygosity, which a 2025 *Cell* paper found prognostic in people, predict outcome in dogs, and how common is the LTA pattern there? (This project's cruder array-based check in 79 TARGET-OS patients did not reproduce the human LOH finding; `reports/Do the leads predict survival.md`.)"

**13. OVERSTATEMENT (minor): Dog genome, Summary**

> "If it does, dogs become a validated model for testing drugs aimed at that biology."

- **Problem:** One prognostic association in dogs would not validate a drug-testing model. No approved drug targets chromothripsis or LOH as such.
- **Suggested replacement:** "If it does, that would strengthen the case for pet dogs as a model for this aspect of the disease."

**14. MINOR: Dog genome, project table and kinds table**

> "**Tumour-only** WGS from 209 dogs … about 16 Gbases per run (roughly 6–7x). Good for copy number, weak for structural-variant calling" and "Shallow tumour-only WGS (~2–7x)"

- **Evidence: the two registry sources disagree.**
  - SRA run sizes for PRJNA1367604: mean 16.1 Gb, range 3.4–46.4 Gb. On a ~2.4 Gb genome that is about 1.4–19x, mean about 6.7x.
  - The BioProject's own description states: "The mapped sequencing depth coverage (after alignment and marking duplicates) was between 22x-133x". The uploads may be subsampled, or the description may be boilerplate. Either way, the "copy number only" judgement rests on one of two conflicting registry statements.
- **Shallow range:** The 18 shallow PRJNA525883 runs are 2–6 Gb, about 1–2.5x, so "~2–7x" understates the low end.
- **Suggested addition under the project table:** "The BioProject description for PRJNA1367604 states 22–133x mapped depth, but the SRA files average 16 Gbases (about 7x); the deposited data are what can be re-analysed, so check with the submitters whether deeper data exist." Change "~2–7x" to "~1–7x on average".

**15. MINOR: Dog genome, "The trial link"**

> "Because outcomes were recorded for every dog, the 55 deep genomes and the 209 shallow ones from COTC trials can, in principle, be tested against survival."

- **Evidence:** By library name, the 209 dogs in PRJNA1367604 come from COTC021 (57), COTC022 (66), COTC026 (62) and COTC030 (24). PMID 33753454, cited for "outcomes recorded for every dog", covers only the 324-dog COTC021/022 trial.
- **Suggested replacement:** "Because outcomes were recorded for every dog in COTC021/022, the 55 deep genomes and 123 of the shallow ones can, in principle, be tested against survival; the other 86 shallow genomes come from COTC026 and COTC030, whose outcome records we have not checked."

## Checked and correct

**Approved drugs**
- **Shortlist table:** all 20 rows match the CSV in score, drug, TPM, %, gene and drug paper counts and verdict. The retinoid per-gene counts are right (RARA 13 (5/3), RARB 5 (1/3), RXRA 17 (8/3)). The score components reproduce for AKT1, CXCR4, VDR and EPAS1.
- **Approval-year corrections:** calcitriol 1978 and abatacept 2005 are correct; the CSV still holds the ChEMBL values 1999 and 2006.
- **Screen totals:** 2,400 drugs on 1,141 genes; ChEMBL 4,225 / 1,892 / 7,561; 758 trials; 88 TARGET-OS tumours; 156 review notes; metformin across 51 genes; mTOR 21 osteosarcoma trials.
- **Existing-lead numbers:**
  - FAK 75.4 (evidence 21.7), which would sit 7th.
  - IL6R 45.9, IL6 62.4, IL6ST 73.0; IL-6 median 0.3 TPM.
  - IL1R1 45.9 TPM (95.5% of tumours) and 67.4.
  - Abciximab 69.3, vorapaxar 68.2, aspirin 61.7.
  - CXCR1/2 33.2–37.8 (0.6–0.7 TPM).
  - DKK1 and LPAR1 are absent from the screen; MMP9/MMP2 have 357/347 papers.
- **Tissue factor:** GTEx lung 96.7 vs tumour 12.8 TPM.
- **Paediatric trial counts** match a live ClinicalTrials.gov recount today for all 10 drugs: capivasertib 2, mavorixafor 4, plerixafor 36, belumosudil 10, cholecalciferol 572, calcitriol 36, tretinoin 142, pexidartinib 1, belzutifan 5, tisotumab 0.
- **No-trial checks:**
  - Live searches with osteosarcoma as the condition return 0 hits for every candidate drug except plerixafor (finding 5).
  - PubMed has 0 papers for capivasertib/AZD5363, mavorixafor, belumosudil, belzutifan or tisotumab with osteosarcoma.
  - NCI-MATCH is adults only, with no osteosarcoma or sarcoma among its 52 conditions.
- **Abstracts confirm the stated content** of PMIDs 22102563, 20740623, 39994220, 25482935, 15814634, 16528367, 18071913, 15701832, 27300512, 29735547, 28468584, 31878963, 30992323, 20872237, 37228489, 28643892, 41872253, 27810204, 28515123, 22485251, 36681687, 26763081, 29949655, 18300418 (a symposium chapter), 34088832 (senior author a paid consultant for Daiichi Sankyo, as stated), 32251854, 21372215, 36179729, 31609477, 40938558 and 19307728.
- **Lead numbering** is right: platelet circuit = lead 10.
- **Wording rules:** no AI model or company named; no "not a scientist"; no "died".

**Dog genome**
- **SRA totals:** 743 experiments, 747 runs, 39.44 Tbases, ten projects. Every per-project run count and volume in the table is right.
- **Kinds split:** 220 / 227 / 289 / 11 runs. The deep set totals about 33.7 Tbases (shallow 3.43, plasma 0.32, cell lines 1.98).
- **PRJNA1374203:** 55 tumour–normal pairs (18 COTC021, 37 COTC022), registered 2025-12-04, sampled at amputation. Mean 159 Gb per run, about 66x (tumours about 100x, normals about 30x). No overlap with PRJNA1367604 by library name.
- **Other projects:**
  - PRJNA525883: 24 dogs × tumour, normal and tumour replicate, plus 18 shallow runs.
  - PRJNA1154710: the description says "eight dogs with mandibular osteosarcoma".
  - PRJNA247491: 12 experiments, 16 runs, 4 biosamples.
  - PRJNA680382: 2 dogs.
  - PRJNA1469753: a 2026 palbociclib study.
  - The two cell-free DNA projects hold 518 + 252 = 770 runs.
- **Total of about 91 deep dogs** is correct.
- **COTC021/022 is the randomized 324-dog trial:** confirmed by PMC11042397, which says "prospective, randomized clinical trial (NCI-COTC021/022)". The trial found no difference in disease-free interval or survival (PMID 33753454).
- **Cell 2025 (PMID 39814020):** LTA chromothripsis in about half of paediatric and adult high-grade osteosarcomas; LOH prognostic.
- **Cross-references:** lead 12 and ctDNA lead 8 are right; PREDICTIONS P14 is consistent.
- **Wording rules:** clean.

## Verdict per file

- **reports/Approved drugs worth testing in osteosarcoma.md:** clean after fixes 1, 3, 4, 5, 6, 7, 8, 9, 10 and 11. Fix 2 is in SUMMARY.md, and the NCT03612466 wording in fix 5 also needs fixing in Ranked leads lead 14.
- **reports/Dog genome re-analysis scope.md:** clean after fixes 12, 13, 14 and 15.

## Appendix M1: fixer report

### Fixes applied from audit record a1

Files edited: `reports/Approved drugs worth testing in osteosarcoma.md`, `reports/Dog genome re-analysis scope.md`. Verification scratch: `scratchpad/legacy_audit/work_fix_a1/`.

#### Applied
- 1 → I checked the PMID 22173290 abstract (223 pretherapeutic samples; CXCR4/CXCL12 "expression" went with better outcome and fewer metastases) and the engine cycle 2 result (+0.43 SD, −0.05 to +0.91, inconclusive). The CXCR4 "Biggest problem" cell now includes the 223-tumour study. I wrote "expression", not "staining", because the abstract does not name the method. The "Our view" cell is now "Plausible but contested…". It cites the study and engine cycle 2 and says to settle the direction in patient data before any animal study. "Already flagged in the lung-metastasis report" is kept.
- 3 → I checked "Do the leads predict survival": AKT2 HR 0.42, n = 85, q = 0.20. The AKT "Our view" cell now has a sentence on the later survival check.
- 4 → I checked engine cycle 14 (155 patients from 3 independent cohorts, HR 0.85, 0.67–1.08, inconclusive). The CSF1R next experiment now reads "score macrophage subtypes (not just total)…" and notes the inconclusive total-macrophage result. The retinoid view no longer claims a fit with "the patient data". It now says that the evidence that macrophages protect comes mainly from one cohort and was inconclusive in new patients.
- 5 → I checked the live NCT03612466 record (withdrawn, 0 enrolled, osteosarcoma condition, 153Sm-DOTMP; Mozobil listed for stem-cell collection). The trial-search paragraph now reads "none has been tested against osteosarcoma in a trial on ClinicalTrials.gov". It describes the three hits accurately, and the recheck date is now December 2, 2026.
- 6 → I checked the live NCT04671693 record: the only intervention is "PASCA intervention", and vitamin D appears only as an outcome. The paragraph now says the programme "measures blood vitamin D levels" (merged into the fix for finding 5).
- 7 → The vitamin D "Our view" cell now opens "Cheapest research question on the list" and adds in bold: "This is a research question, not a reason to take vitamin D supplements." It also says that nothing here shows supplements help, and that in mice the active form raised blood calcium and caused weight loss (PMID 28643892, checked). It ends: "Families should talk to their care team before starting any supplement."
- 8 → "Expect it to work, if at all, alongside chemotherapy" is now "If it has any effect, it is most likely to be alongside chemotherapy, not alone".
- 9 → I checked the PMID 40938558 abstract (40% PFS at 16 weeks, 1 of 15 with stable disease, "negative trial") and that TCTR20190701001 is in the PubMed record. ClinicalTrials.gov searches for ESMMO and for mycophenolate with osteosarcoma return nothing that matches. The row now reads "registered in the Thai Clinical Trials Registry (TCTR20190701001, as cited in the paper's PubMed record) and not on ClinicalTrials.gov". It adds the 40% figure and drops "as best response". The Summary's "registered only in Thailand" is also changed to "registered in Thailand and not on ClinicalTrials.gov".
- 10 → I checked the CSV: IMPDH1 and IMPDH2 are tied at 79.1 in 6th and 7th place. The row now says "Ranked 6th of 1,141 before review (IMPDH1 and IMPDH2 tied)".
- 11 → The last Summary sentence now reads: "The screen scores the project's existing FAK, IL-1 and platelet leads in the same band as its best new candidates. That is a consistency check, not independent validation, since both draw on the same literature."
- 12 → I checked the PMID 39814020 abstract (LTA in about half of tumours; genome-wide LOH prognostic) and the survival report (LOH, n = 79, EFS HR 0.55). The Dog genome Summary now asks whether genome-wide LOH predicts outcome in dogs and how common the LTA pattern is. It notes that the project's array-based check in 79 TARGET-OS patients did not reproduce the human finding.
- 13 → "dogs become a validated model for testing drugs aimed at that biology" is now "that would strengthen the case for pet dogs as a model for this aspect of the disease".
- 14 → I re-fetched the BioProject description ("between 22x-133x") and the SRA runs for PRJNA1367604 (mean 16.1 Gb, range 3.4–46.4 Gb). The shallow PRJNA525883 runs are 2.1–6.1 Gb, about 0.9–2.5x. A note under the project table now gives both registry statements, and the kinds table now reads "~1–7x on average".
- 15 → I checked the library names: COTC021 57, COTC022 66, COTC026 62, COTC030 24. "The trial link" now says outcomes are recorded for COTC021/022, which covers the 55 deep genomes and 123 shallow ones, and that outcome records for the 86 COTC026/030 dogs were not checked.
- Change-log entries dated December 2, 2026 were added to both files. Both logs run oldest-first, so the new entries go last.

#### Not applied
- 2 → This finding is in SUMMARY.md, which is not assigned to me. It is listed under Cross-file edits below.

#### Cross-file edits

1. **SUMMARY.md** (line 34), finding 2
   - Current: "A screen of 2,400 approved and late-stage drugs adds two weaker ideas, AKT and CXCR4 blockers, both with consistent mouse data and real contradictions."
   - Replacement: "A screen of 2,400 approved and late-stage drugs adds two weaker ideas: AKT blockers, which slowed every mouse model tested, and CXCR4 blockers, whose mouse results are mixed and whose patient studies disagree on direction."
   - Reason: the CXCR4 mouse data are not consistent (PMIDs 18071913, 27300512), and patient studies point both ways (PMIDs 15814634, 22173290).

2. **reports/Ranked leads and research partners.md** (line 260, lead 14), finding 5
   - Current: "Neither has an anti-metastasis trial in osteosarcoma on ClinicalTrials.gov; plerixafor appears only in a withdrawn stem-cell-mobilisation study (NCT03612466; registry)."
   - Replacement: "Neither has an anti-metastasis trial in osteosarcoma on ClinicalTrials.gov; plerixafor appears only in a withdrawn, never-enrolled osteosarcoma trial of the radiopharmaceutical 153Sm-DOTMP, which listed it only to help collect stem cells (NCT03612466; registry)."
   - Reason: the live record shows an osteosarcoma treatment trial in which plerixafor was supportive care.

3. **reports/Ranked leads and research partners.md** (line 262, lead 14), optional and minor
   - Current: "strong CXCR4 and CXCL12 staining went with a better outcome"
   - Replacement: "CXCR4 and CXCL12 expression went with a better outcome"
   - Reason: the PMID 22173290 abstract says "expression" and does not name the method. "Staining" was not checked.

4. **docs/** pages (`docs/reports/approved-drugs-worth-testing-in-osteosarcoma.html`, `docs/reports/dog-genome-re-analysis-scope.html`, `docs/reports/ranked-leads-and-research-partners.html`, `docs/summary.html`)
   - These still carry the old wording. They are generated, so they need a site rebuild, which I did not run.

---

## Appendix M2: audit record

### Legacy audit: "Copy-number changes and the kinase-pill biomarker.md" and "Osteosarcoma pooled control dataset.md"

Auditor: a2. Date: 2 December 2026. Repository read-only; all runs were in `/tmp/claude-0/-home-user/f08cabaf-a7e0-5ade-8af3-ad70aa01bfdf/scratchpad/legacy_audit/work_a2/`.

## Method

**Recomputed (our scratch copy of `tools/` and `data/`, with the local `data/copy_number_raw/` copied in and `data/surface_targets_raw/` linked read-only):**

- `tools/copy_number_map.py call`, `wgs`, `expression`, `power`. The regenerated `data/osteosarcoma_copy_number_frequencies.csv` is byte-identical to the committed one. Every frequency, 95% CI, co-occurrence count, Fisher p, WGS agreement, Spearman rho/CI/p, median TPM, event count, enrolment count and power figure in the copy-number report reproduced.
- Independent checks outside the script:
  - Wilson CIs (13, 19, 26, 38, 8 and 52 of 81) recomputed with a separate formula.
  - Fisher p and odds ratios for the 6p21 × 4q12 table with scipy: conditional MLE, sample OR and Haldane OR.
  - Schoenfeld events by hand: 91, 122, 364 and 409 events.
  - From `patient_calls.csv`: ploidy median and the number of tumours with ploidy ≥3, ERBB2 >4 copies, the 4q12 gene patterns, the 4q12 and VEGFA fold levels in the overlapping tumours, and the 3× cut-off.
- `tools/pool_relapse_benchmarks.py`: every class row (12.5, 12.7, 19.7, 18.5, 52.5, 65.0, 66.3 and 56.1%) and every sensitivity figure (41.4%, 49.6%, 14.2% on 271 patients) reproduced.
- Counts recomputed from the data files:
  - 117 trials and 34 osteosarcoma-specific trials in the posted-outcomes extract.
  - 147 trials with posted results in `osteosarcoma_trials.csv`.
  - 60 published rows, 27 of them marked abstract-only.
  - Basket arms: 332 measurable-relapse and 68 resected-relapse patients across 16 basket trials plus the St Jude trial.
  - The "about 740 / about 620" published-paper patient count could only be reconstructed as about 738 / 616, by treating SARC028 and saracatinib as paper additions. It is plausible but ambiguous, so it is not a finding.

**Sources fetched:**

- PubMed abstracts (eutils):
  - 41199591 (MYC, *Cancer* 2025)
  - 37812025 (Kinnaman)
  - 42424099 (Foundation Medicine)
  - 30477937 (REGOBONE)
  - 31175097 (Suehara)
  - 32078813 (CABONE)
  - 39418029 (OLIE)
  - 31013172 (SARC024)
  - 27400942 (Lagmay)
  - 34416158 (ITCC-050 combination)
  - 32398945 (saracatinib)
  - 37738712 (FOSTER review)
  - 42933637 (ARTEMIS-011)
- PMC full texts (eutils, db=pmc):
  - PMC8763616 (CABONE: 71.4 / 52.4 / 9.5%)
  - PMC6825534 (Suehara: "with one exception", 14 of 59, KDR/KIT/PDGFRA, CCNE1 8%)
  - PMC12647724 (OAIE: all figures, dosing, "exploratory")
  - PMC11581622 (OLIE: the .025 threshold, and the final HR 0.93 analysis requested by the FDA)
  - PMC4303166 (Amary: 9.6% in the text, 8.7% in Table 4)
  - PMC7134333 (Sayles)
  - PMC11785636 (C-CAT)
  - PMC8477142 (ITCC-050 2B: 29.0% binomial, 37.8% KM)
- ClinicalTrials.gov API v2:
  - Outcome measures: NCT02048371, NCT02243605, NCT02867592, NCT02432274, NCT02097238, NCT02470091, NCT02487979, NCT04417062, NCT03006848, NCT02484443, NCT00134030, NCT00667342, NCT02357810, NCT00752206.
  - Status only: NCT02389244, NCT04154189, NCT05277480, NCT07871864, NCT04055220, NCT05691478 (AOST2032), NCT06341712 (CabOSTar).
- Preprints, read through api.biorxiv.org and Europe PMC (both reachable):
  - Chou et al., medRxiv 10.64898/2026.11.13.26368045. Every number quoted matches. Not yet published.
  - Kappa et al., bioRxiv 10.64898/2026.09.21.753033. IC50 5.51 against 0.65 µM matches.

**Could not check:**

- Lagmay 2016 Table 2 per-trial rates. The PMC efetch returned front matter only, and the abstract does not give them. The report already says the audit could not re-open the table.
- MSK cBioPortal data (not attempted).
- The sorafenib, apatinib, APFAO, Chugh imatinib and checkpoint-inhibitor rows beyond their data-file source notes.
- The "114 basket trials" count. Audit B confirmed it at the time. The current trials file tags 123 trials with results as basket after the 13–14 November scope fix. I could not establish which set was searched, so this is not raised as a finding.

## Findings

**1. STALE (important): `Osteosarcoma pooled control dataset.md`**
- Quote: "**Front-line testing of the pills has stalled in the US.** COG's front-line cabozantinib trial, AOST2032, is suspended (registry). … We found no randomized kinase-inhibitor trial currently enrolling at a US site (registry; our calculation)."
- Problem: NCT05691478 (AOST2032) now has overall status **RECRUITING** on ClinicalTrials.gov. That status was submitted on 23 November 2026 and posted on 25 November, verified November 2026. The trial is randomized: a four-arm efficacy phase of MAP with or without cabozantinib, with 1,122 planned. Three US sites are marked recruiting (Indianapolis, Williamsville NY, Providence RI). 180 US sites are still marked suspended. The project's snapshot (`data/osteosarcoma_trials.csv`) still records SUSPENDED as of 27 October. All three statements in the quote are therefore out of date.
- Same stale fact elsewhere: `Why kinase-inhibitor pills work in osteosarcoma.md` lines 196, 221, 247 and 255, and `Osteosarcoma clinical trials landscape.md` line 41.
- Suggested replacement: "COG's front-line cabozantinib trial, AOST2032 (NCT05691478), was suspended in October 2026 and was listed as recruiting again on 25 November 2026, though most of its sites were still marked suspended (registry). Ipsen's maintenance trial CabOSTar closed after 10 patients (registry). In Europe, FOSTER-CabOS (part of NCT07871864) and a French regorafenib maintenance trial (NCT04055220) are recruiting (registry)."

**2. INCONSISTENCY (important): `Copy-number changes and the kinase-pill biomarker.md`, design step 6**
- Quote: "In 105 children and young adults, MYC amplification (more than 7 copies, 16%) went with 3-year overall survival of 27% against 74%, adjusted HR 3.4 (paper, abstract only; *Cancer* 2025, PMID 41199591). … So MYC should be measured … both as a possible confounder of a VEGFA or 4q12 effect and as a candidate marker of pill resistance in its own right (our inference)."
- Problem: the newer `Do the leads predict survival.md` (22 November) tested the same 2× MYC call in the same TARGET-OS patients. It found no effect: HR 1.18 (0.54–2.56), 5-year OS 60% against 61%. The upper bound falls below the published 3.4. That report says this "weakens the claim that MYC amplification is a strong poor-outlook marker". The ranked-leads report has already added this caveat; the copy-number report has not. A reader of this report alone gets only the HR 3.4 result. The PMID 41199591 figures themselves are quoted correctly (verified against the abstract).
- Suggested replacement (add after the PMID 41199591 sentence): "In TARGET-OS, however, MYC amplification by our call did not go with survival under standard chemotherapy (HR 1.18, 95% CI 0.54–2.56; our calculation, `reports/Do the leads predict survival.md`), which argues against an effect as large as HR 3.4."

**3. ERROR: `Copy-number changes and the kinase-pill biomarker.md`, section 1 (introduced by the 20 November "audit correction")**
- Quote: "Odds ratio 4.55 (conditional maximum-likelihood estimate; the simple cross-product ratio is 4.59), Fisher p = 0.0496 (our calculation)"
- Problem: 4.55 is the Haldane-corrected odds ratio (add 0.5 to each cell): (4.5 × 62.5)/(9.5 × 6.5) = 4.555. The script computes and names it `odds_ratio_haldane`. The conditional MLE for the table [[4, 9], [6, 62]] is 4.47 (scipy `odds_ratio(kind="conditional")`). Fisher p = 0.0496 is correct. The change-log line "The odds ratio is identified as the conditional estimate" is also wrong.
- Suggested replacement: "Odds ratio 4.59 (4.47 by conditional maximum likelihood), Fisher p = 0.0496 (our calculation)". Change the change-log line to: "The odds ratio is given as the cross-product (4.59) with the conditional estimate (4.47); the 4.55 shown earlier was a 0.5-corrected estimate."

**4. OVERSTATEMENT: `Osteosarcoma pooled control dataset.md`, Summary**
- Quote: "In the two randomized pill-plus-IE trials, adding the pill delayed progression but did not improve overall survival."
- Problem: OLIE did not show delayed progression to its own standard. Its HR was 0.54 (0.27–1.08), one-sided P = 0.04, against a prespecified 0.025, and the authors write "LEN-IE did not meet prespecified statistical significance for improved PFS" (PMID 39418029). The report body says this correctly. Only OAIE met its PFS endpoint (HR 0.60, 0.37–0.98, P = 0.04), and its authors call the result exploratory. As written, the summary tells families that adding the pill delays progression.
- Suggested replacement: "In the two randomized pill-plus-IE trials, median progression-free survival was 1–2 months longer with the pill (statistically clear in OAIE, not in OLIE), and neither showed longer overall survival."

**5. OVERSTATEMENT / INCONSISTENCY: `Osteosarcoma pooled control dataset.md`, "What this shows"**
- Quote: "VEGFR2-blocking kinase-inhibitor pills given alone sit well above every single-agent class without a VEGFR2 inhibitor. That is the most consistent signal in relapsed osteosarcoma."
- Problem: the dataset's own published file (rows 45–46) includes ARTEMIS-011, a single-agent B7-H3 antibody-drug conjugate. In a randomized phase 3 it gave median PFS 5.5 against 1.4 months with gemcitabine–docetaxel, HR 0.33 (0.20–0.55) (PMID 42933637, abstract verified). It is not in the class table because it reports no 4-month rate, but the sentence says "every single-agent class". The ranked-leads report corrected the same wording on its own lead 2, noting that ARTEMIS-011 also sits above the benchmark; this report was not updated.
- Suggested replacement: "VEGFR2-blocking pills given alone sit well above the other single-agent classes in this table, the most consistent signal across trials in relapsed osteosarcoma. Outside the table, one randomized phase 3 of a B7-H3 antibody-drug conjugate (ARTEMIS-011; median progression-free survival 5.5 against 1.4 months with chemotherapy; paper, abstract only) also showed activity."

**6. INCONSISTENCY: `Copy-number changes and the kinase-pill biomarker.md`, Limits**
- Quote: "**No outcomes.** We did not link copy number to survival or treatment in TARGET-OS, which used front-line chemotherapy, not pills."
- Problem: the project did this two days later (`Do the leads predict survival.md`). VEGFA-or-4q12 amplification was not linked to worse survival under chemotherapy: HR 0.56 (0.20–1.63), 70% against 58%. That result also bears on the report's Question B point that "amplified tumours could simply do better whatever the treatment".
- Suggested replacement: "**No pill outcomes.** TARGET-OS patients received front-line chemotherapy, not pills. A later test in the same patients found no clear link between VEGFA or 4q12 amplification and survival under chemotherapy (HR 0.56, 95% CI 0.20–1.63; `reports/Do the leads predict survival.md`), but it cannot show who benefits from a pill."

**7. OVERSTATEMENT: `Osteosarcoma pooled control dataset.md`, checkpoint-inhibitor bullet**
- Quote: "The one immunotherapy combination with clear activity so far pairs a VEGFR2-blocking pill with a PD-1 antibody (APFAO, 66% at 4 months), and it missed its own 6-month target."
- Problem: APFAO is single-arm. Apatinib alone gave 56.8% at 4 months (same group; dataset row). The activity cannot be attributed to adding the PD-1 antibody, and "clear activity" for an immunotherapy combination may read as evidence that immunotherapy works.
- Suggested replacement: "The one immunotherapy combination with a high rate so far pairs a VEGFR2-blocking pill with a PD-1 antibody (APFAO, 66% at 4 months, against 57% for apatinib alone in a separate trial), and it missed its own 6-month target."

**8. STALE: `Copy-number changes and the kinase-pill biomarker.md`, design step 3**
- Quote: "plan to add FOSTER-CabOS and any restarted AOST2032 to a later pooled analysis."
- Problem: AOST2032 is listed as recruiting again (see finding 1).
- Suggested replacement: "plan to add FOSTER-CabOS and AOST2032 (listed as recruiting again since 25 November 2026) to a later pooled analysis."

**9. STALE: `Copy-number changes and the kinase-pill biomarker.md`, Limits**
- Quote: "cBioPortal could not be reached from this workspace, so MSK figures come from the paper, not its data portal."
- Problem: engine cycles 3 and 7 (24 November) read MSK-IMPACT data from cBioPortal, so the portal is reachable now. The MSK figures are correct as taken from the paper.
- Suggested replacement: "cBioPortal could not be reached when this report was written, so MSK figures come from the paper (later engine cycles read MSK data from cBioPortal)."

**10. MINOR: `Osteosarcoma pooled control dataset.md`, Summary; also `SUMMARY.md` item 2 and `docs/index.html` ("against about 14% for other single drugs")**
- Quote: "In measurable relapsed disease, drugs without a VEGFR2-blocking kinase inhibitor leave about **14% of patients event-free at four months**, close to the historical benchmark of 12%."
- Problems:
  - The 271-patient pool includes the 96 Lagmay patients who are the 12% benchmark, so the closeness is partly by construction. Without them it is 15.4% on 175 patients (our recomputation).
  - It excludes IE chemotherapy, which is also "without a VEGFR2-blocking kinase inhibitor".
  - "Other single drugs" on the summary page and website also covers two combinations: gemcitabine with nab-paclitaxel, and olaparib with ceralasertib.
- Suggested replacement: "In measurable relapsed disease, the other drugs in this dataset, apart from IE chemotherapy, leave about **14% of patients event-free at four months** (15% leaving out the 96 patients behind the 12% historical benchmark)."

**11. MINOR: `Osteosarcoma pooled control dataset.md`, OAIE**
- Quotes:
  - "Median 18.1 against 22.9 months, HR 1.48, favouring IE alone (paper, full text)"
  - "**Survival.** Overall survival favoured IE alone (HR 1.48)."
- Problem: the paper gives a 95% CI of 0.76–2.89 with nominal P = 0.25 (PMC12647724). Without the CI, a parent may read this as the pill shortening life.
- Suggested replacement: "Median 18.1 against 22.9 months, HR 1.48 (95% CI 0.76–2.89), not a significant difference (paper, full text)". In the bullet: "Overall survival was not better with the pill (HR 1.48, 0.76–2.89)."

**12. MINOR: `Osteosarcoma pooled control dataset.md`, Summary and sensitivity check; same range on `SUMMARY.md` and the website**
- Quotes:
  - "VEGFR2-blocking kinase-inhibitor pills given alone reach roughly **40–50%**"
  - "The true 4-month figure for the class therefore lies roughly between 40% and 50%."
- Problem: the main pooled estimate is 52.5% (rough interval 44–61%) and the alternative is 41.4%. The second figure substitutes a 6-month crude count for a 4-month rate, so it understates rather than bounds the 4-month value. The range should include the main estimate.
- Suggested replacement: "reach roughly **41–53%**, depending on how the cabozantinib trial is counted". For the sensitivity sentence: "The class figure therefore lies roughly between 41% and 53%, depending on which CABONE figure is used."

**13. MINOR: `Copy-number changes and the kinase-pill biomarker.md`, design step 6**
- Quote: "Cell lines from MYC-driven mouse osteosarcomas were about 8 times less sensitive to cabozantinib than p53-driven lines … and as a candidate marker of pill resistance in its own right (our inference)."
- Problem: the preprint abstract also reports that "in MYC-hyperactivated models cabozantinib-containing regimens delayed tumor progression relative to control". Leaving this out makes the resistance signal look stronger than the source.
- Suggested replacement: add "(in mice with these tumours, cabozantinib still slowed tumour growth; same preprint)" after the IC50 sentence.

**14. MINOR: `data/osteosarcoma_copy_number_frequencies.csv` (FGFR1 row) and `tools/copy_number_map.py` `PUBLISHED`**
- Quote (data file): "9.6% (24 of 275 bone osteosarcomas) by FISH, Amary 2014 (paper, full text; PMC4303166)"
- Problem: the report was corrected to 8.7% (24/275; Table 4), but the published-comparison column in the data file and script still prints 9.6%. The script also labels the MSK "~40%" as "(paper, abstract only)", while the report says (paper, full text). Both labels are true, but they disagree.
- Suggested replacement: change the FGFR1 entry in the script's `PUBLISHED` table to "8.7% (24 of 275 bone osteosarcomas; the paper's text prints 9.6%) by FISH, Amary 2014 (paper, full text; PMC4303166)", then regenerate the CSV.

**15. INCONSISTENCY: `SUMMARY.md` item 2 and `Ranked leads and research partners.md` line 84**
- Quotes:
  - SUMMARY: "about a quarter carry extra copies of the pills' target genes by a strict definition and nearly half by a looser one"
  - Ranked leads: "about a quarter (23.5%) … by a strict threshold"
- Problem: the copy-number report calls the 2× call its "main" call and reserves "strict" for ≥8 copies, which gives 21.0%.
- Suggested replacement (SUMMARY): "about a quarter carry extra copies of the pills' target genes by our main definition (at least twice the tumour's average copy number) and nearly half by a looser one".

**16. MINOR: `AUDIT_GUIDE.md`, claim 4**
- Quote: "CABONE's 12-month figure (9.5%) could not be verified by us (paywalled)"
- Problem: the open author manuscript PMC8763616 states "The 4-, 6-, 12- and 24-month PFS were 71.4% … 52.4% … 9.5% … and 9.5%". The copy-number report's label "(paper, full text)" is therefore correct, and the guide's caveat is out of date.
- Suggested replacement: "CABONE's 12-month figure (9.5%) is in the open author manuscript (PMC8763616); the journal version is paywalled."

## Checked and correct

**Copy-number report:**
- 81 patients. Age median 14.5 (3.6–32.4), 18 aged 18 or older. Ploidy median 3.3, with 55 of 81 at three or more. ERBB2 above 4 copies in 6 of 81 (7.4%).
- Every amplification, gain, high-copy and loss count and CI. 23.5% (15.6–33.8%) and 46.9%.
- The 4q12 patterns: 7 of 10 with all three genes, and no KDR amplification without PDGFRA. 8 of 10 at 2–3×.
- The 2×2 table, and Fisher p 0.0496 and 0.23. The fold levels in the overlapping tumours (VEGFA 4.3–5.2×, 4q12 2.2–3.0×). PTK2 with MYC, p = 0.0003.
- WGS cross-check: VEGFA 24 of 24 with 4 amplified on both, r 0.98; 4q12 23–24 of 24.
- The RNA table and the 1.8-fold VEGFA figure. CD276 median 196 TPM.
- All published comparisons: Suehara (24% of 59, 20% of 66, 15/18/15%, 14% MDM2 and CDK4, 22% CDKN2A, 8% CCNE1, "at least 40%", "with one exception"); Sayles (39, 33, 23, 11, 74, 64 and 56%); C-CAT (17% and 18%); Foundation Medicine (17%, 55%, CDK4 and MDM2 more often in young adults); Amary (8.7% in Table 4).
- PMID 37812025, as worded after the 20 November correction. PMID 41199591 figures.
- Trial counts: SARC024 22/20, crossover 11 in the registry and 10 in the abstract. REGOBONE 43 randomized, 38 evaluable (26 and 12), 10 crossovers. OLIE 40/41. OAIE 53/28. CABONE 45/42. ADVL1622 29. ITCC-050 2B 31; 3A and 3B 7 + 15 + 20.
- Pool sizes 309, 174, 135, 242 and 247. Events and patients 91/101/169, 122/136, 364/409, and 404–455. The power table, including 99.8, 97, 91, 96, 81, 69, 57, 38 and 30%.
- CABONE 9.5% at 12 months (full text). Wording rules: no AI or company named, nothing about John.

**Pooled control report:**
- All registry rows: eribulin 0/19; denosumab 1/15 and 10/38; glembatumumab 3/22; olaparib with ceralasertib 5/34, KM 15.8% in 38, and 4/10; ITCC-050 32.1% of 28 and 66.7% of 15; CABONE 33.3%; SARC024 3.6 against 1.7 months; avelumab 8.0 weeks; AOST1421 11/39; EURAMOS 74/77/55/53% with CIs; St Jude 57.5%; ADVL1622 35.2% and 14.7%; PAZOTOP 4.47 months; saracatinib 19.4 against 8.6 months, 38 enrolled and 37 analysed.
- Paper figures: OLIE (6.5 against 5.5 months, HR 0.54 (0.27–1.08), one-sided P = 0.04 against .025, 76.3% against 66.0%, OS 11.9 against 17.4 months with HR 1.28, final HR 0.93 (0.53–1.62) at the FDA's request); OAIE (5.5 against 3.4 months, HR 0.60, 65.8% against 41.6%, days 1–3 against 1–5, "exploratory"); CABONE KM 71.4% and 52.4%; ITCC-050 51% of 35, and 29.0% and 37.8% in 31; SARC024 HR 0.42.
- Lagmay 12% (6–19%) of 96, and AOST0221 20% (10–34%) of 42.
- Chou preprint: 99 patients, 22% (15–31%), 14–29%, 4.8 months, p = 0.009, "will require randomization".
- FOSTER review: 58 trials, 1,361 patients.
- Class pooling and sensitivity figures. Dataset counts: 117, 34, 147, 60, 27, and 332 + 68.
- Statuses: FOSTER NCT07871864 recruiting; NCT04055220 recruiting; CabOSTar terminated at 10 patients for "ongoing recruitment challenges".
- Wording rules.

## Verdict per file

- `Copy-number changes and the kinase-pill biomarker.md`: clean after fixes 2, 3, 6, 8, 9 and 13. Fix 14 is to its data file and script. Fix 15 is to SUMMARY.md and the ranked-leads report, which restate its result.
- `Osteosarcoma pooled control dataset.md`: clean after fixes 1, 4, 5, 7, 10, 11 and 12. Fix 1 also applies to the kinase-inhibitor and trials-landscape reports; fixes 10 and 12 also apply to SUMMARY.md and docs/index.html.
- Outside both files: fix 16 (AUDIT_GUIDE.md).

## Appendix M2: fixer report

### Fixes applied from audit record a2 (2 December 2026)

Files edited: `reports/Osteosarcoma pooled control dataset.md`, `reports/Copy-number changes and the kinase-pill biomarker.md`. No git, no build scripts run.

#### Live registry check (December 2, 2026; ClinicalTrials.gov API v2, data version 2026-12-01)

- NCT05691478 (AOST2032): overall status RECRUITING; last update submitted 2026-11-23, posted 2026-11-25, verified 2026-11. Randomized (feasibility phase, then a 4-arm efficacy phase), phase 2/3, 1,122 planned.
- Sites (205 in total): US 184, of which 3 are recruiting (Indianapolis IN, Williamsville NY, Providence RI), 180 are suspended and 1 is active, not recruiting. All 12 Canadian, 7 Australian and 2 New Zealand sites are suspended. That makes 201 of 205 suspended, which matches the kinase report.
- The record history endpoint returned 403. The registry therefore shows only that the update submitted on November 23 lists the trial as recruiting. It does not show the exact day the status changed. The project snapshot (`data/osteosarcoma_trials.csv`) has SUSPENDED as of the 2026-10-27 update.
- Open US osteosarcoma trials (83 records: recruiting, not yet recruiting, or enrolling by invitation; location United States). The only randomized trial with a kinase inhibitor is AOST2032. The other randomized trials are Onivyde with talazoparib or temozolomide (a PARP inhibitor, not a kinase inhibitor), DFMO with AMXT 1501, and non-drug studies. The claim "apart from AOST2032, no randomized kinase-inhibitor trial at a US site" holds.
- NCT07871864 is RECRUITING, NCT04055220 is RECRUITING, and NCT06341712 (CabOSTar) is TERMINATED with 10 patients. All unchanged.

#### Applied

- **1** (pooled report, AOST2032 bullet, refining today's earlier edit):
  - The bullet now says AOST2032 (NCT05691478) "was listed as suspended in October 2026". It adds that "A registry update submitted on November 23, 2026 lists it as recruiting again, but only 3 of its 184 US sites are marked recruiting; 180 are still marked suspended, as are all its sites in Canada, Australia and New Zealand (registry, checked December 2, 2026)".
  - The no-other-trial sentence is now dated "checked December 2, 2026" and says "open to osteosarcoma patients" instead of "in November 2026". I had checked the December 2 snapshot, not the whole of November.
  - The existing December 2 change-log entry was extended, not duplicated. I moved it to the top of the change log because this file's change log runs newest-first.
- **2** (copy-number, design step 6): added after the PMID 41199591 sentence: "In TARGET-OS, however, MYC amplification by our main call showed no link with survival under front-line chemotherapy (HR 1.18, 95% CI 0.54–2.56 …), which argues against an effect as large as HR 3.4." I checked this against `reports/Do the leads predict survival.md`, line 49 (the split HR) and line 93.
- **3** (copy-number, odds ratio): the text now reads "Odds ratio 4.59 (4.47 by conditional maximum likelihood), Fisher p = 0.0496". I verified this with scipy: conditional 4.472, sample 4.593, Haldane 4.555, p 0.04960. The 20 November change-log line was not rewritten. The new 2 December entry records that the earlier 4.55 was a 0.5-corrected estimate that had been wrongly called the conditional one.
- **4** (pooled report, Summary): "adding the pill delayed progression…" became "median progression-free survival was 1–2 months longer with the pill (statistically clear in OAIE, not in OLIE), and neither showed longer overall survival". I verified this against the OLIE abstract (PMID 39418029, "did not meet prespecified statistical significance") and the OAIE full text (PMC12647724).
- **5** (pooled report, "What this shows"): the claim now covers "the other single-agent classes in this table". I added ARTEMIS-011 (median PFS 5.5 against 1.4 months with chemotherapy; paper, abstract only), verified against the PMID 42933637 abstract.
- **6** (copy-number, Limits): "No outcomes" became "No pill outcomes". It now cites the later survival test: VEGFA or 4q12 amplification, HR 0.56 (0.20–1.63), from `reports/Do the leads predict survival.md` line 50. It adds that this cannot show who benefits from a pill.
- **7** (pooled report, APFAO): "clear activity" became "a high rate". I added "against 57% for apatinib alone in a separate trial" and the sentence "Because APFAO had no comparison arm, the rate cannot be credited to the PD-1 antibody." The 57% comes from dataset row Xie 2019: 56.76%, Kaplan–Meier, 37 patients.
- **8** (copy-number, design step 3): "any restarted AOST2032" became "FOSTER-CabOS and AOST2032". I added: "AOST2032 is listed as recruiting again in a registry update of 23 November 2026, though on 2 December only 3 of its US sites were marked recruiting and most were still marked suspended (registry)."
- **9** (copy-number, Limits): the limit now says cBioPortal "could not be reached when this report was written … (later engine cycles read MSK data from cBioPortal)". I confirmed this in Engine cycle 3, which read msk_impact_50k_2026 on November 24.
- **10** (pooled report, Summary and the third sensitivity bullet):
  - The Summary sentence now reads: "drugs other than VEGFR2-blocking kinase-inhibitor pills and IE chemotherapy leave about 14% … (15% leaving out the 96 patients behind the historical benchmark of 12%)".
  - The sensitivity bullet adds that the pool contains the 96 benchmark patients, and that without them the figure is 15.4% across 175 patients. I recomputed this by running `tools/pool_relapse_benchmarks.py` read-only.
- **11** (pooled report, OAIE): the table now reads "HR 1.48 (95% CI 0.76–2.89), not a significant difference". The bullet now reads "Overall survival was not better with the pill (HR 1.48, 95% CI 0.76–2.89)". The CI is verified in PMC12647724 (nominal P = 0.25).
- **12** (pooled report): the Summary range is now "41–53%". The sensitivity sentence now reads "between 41% and 53%, depending on which CABONE figure is used". I reproduced both 52.5% and 41.4%.
- **13** (copy-number, design step 6): added "In mice with MYC-driven tumours, cabozantinib-containing treatment still slowed tumour growth compared with no treatment (same preprint)". I verified this against the bioRxiv abstract (10.64898/2026.09.21.753033).
- **Change logs:**
  - Pooled report: the single December 2 entry, extended and placed newest-first.
  - Copy-number report: one "2 December 2026 (deep audit, …)" bullet, appended oldest-first.
  - Both cite `research_notes/Audit/audit_M_legacy_reports_2026-12-02.md`.

#### Not applied

- **14, 15, 16**: not in my assigned files. They are listed under Cross-file edits below.
- **3, second part** (rewriting the 20 November change-log line): I left the historical entry as it was and recorded the correction in the new 2 December entry instead, so the log stays a true history.

#### Cross-file edits

1. **`SUMMARY.md`, line 22** (findings 10 and 12)
   - Current: "In relapsed disease, VEGFR2-blocking pills keep roughly 40–50% of patients free of progression at four months, against about 14% for other single drugs, but the effect fades within months."
   - Replacement: "In relapsed disease, VEGFR2-blocking pills keep roughly 41–53% of patients free of progression at four months, against about 14% for the other drugs tested apart from standard relapse chemotherapy, but the effect fades within months."
   - Reason: 52.5% is the main pooled estimate and 41.4% the alternative, so the old range left out the main figure. The 14% group includes two combinations and leaves out IE, so "other single drugs" was inexact.

2. **`docs/index.html`, line 170** (findings 10 and 12; if this page is generated, change the source instead)
   - Current: "In relapse they keep 40 to 50% of patients free of progression at four months, against about 14% for other single drugs, though standard relapse chemotherapy reaches similar levels and no trial has shown longer survival."
   - Replacement: "In relapse they keep 41 to 53% of patients free of progression at four months, against about 14% for the other drugs tested apart from standard relapse chemotherapy, though standard relapse chemotherapy reaches similar levels and no trial has shown longer survival."
   - Reason: same as item 1.

3. **`SUMMARY.md`, line 23** (finding 15)
   - Current: "about a quarter carry extra copies of the pills' target genes by a strict definition and nearly half by a looser one"
   - Replacement: "about a quarter carry extra copies of the pills' target genes by our main definition (at least twice the tumour's average copy number) and nearly half by a looser one"
   - Reason: the copy-number report calls the 2× call its main call and reserves "strict" for 8 or more copies, which gives 21.0%.

4. **`reports/Ranked leads and research partners.md`, line 84** (finding 15)
   - Current: "about a quarter (23.5%) carried a clear amplification of VEGFA or the KDR/PDGFRA/KIT region by a strict threshold, and nearly half (46.9%) by a looser one"
   - Replacement: "about a quarter (23.5%) carried a clear amplification of VEGFA or the KDR/PDGFRA/KIT region by our main threshold (at least twice the tumour's average copy number), and nearly half (46.9%) by a looser one"
   - Reason: same as item 3. Line 300 is a change-log entry and should be left as it is.

5. **`tools/copy_number_map.py`, line 118** (finding 14), then regenerate `data/osteosarcoma_copy_number_frequencies.csv` (FGFR1 row, line 18)
   - Current: `"9.6% (24 of 275 bone osteosarcomas) by FISH, Amary 2014 (paper, full text; PMC4303166)"`
   - Replacement: `"8.7% (24 of 275 bone osteosarcomas; the paper's text prints 9.6%) by FISH, Amary 2014 (paper, full text; PMC4303166)"`
   - Reason: the report already quotes 8.7% (Table 4, 24/275). Optionally also change line 731, `"Published ~40% VEGFA or PDGFRA (paper, abstract only; PMID 31175097)"`, to `(paper, full text; PMID 31175097)` so it matches the report. Both labels are true, but they disagree.

6. **`AUDIT_GUIDE.md`, line 69, claim 4** (finding 16)
   - Current: "CABONE's 12-month figure (9.5%) could not be verified by us (paywalled)"
   - Replacement: "CABONE's 12-month figure (9.5%) is in the open author manuscript (PMC8763616); the journal version is paywalled."
   - Reason: the auditor read 71.4 / 52.4 / 9.5% in PMC8763616.

7. **Finding 1 in other files.** `reports/Why kinase-inhibitor pills work in osteosarcoma.md` (lines 196, 247 and 263) and `reports/Osteosarcoma clinical trials landscape.md` (lines 41 and 164) have already been updated by others today. Their site counts match the live record: 201 of 205 sites suspended. No further edit is required.
   - Optional precision: they say "recruiting again since November 23, 2026". November 23 is the date the registry update was submitted (it was posted November 25); the registry does not show the exact day the status changed. "listed as recruiting again in a registry update submitted November 23, 2026" would be exact. This is low priority.

---

## Appendix M3: audit record

### Legacy audit: reports/New surface targets for osteosarcoma.md (with research_notes/Surface targets/protein_check.md where the report relies on it)

Auditor: a3. Audit date: December 2, 2026. Report last updated November 20, 2026.

## Method

**Recomputed from the repository's own data (nothing in `/home/user/for_johnny` was modified; scripts were run from a scratch copy).**

- Rebuilt the tumour side from scratch with my own parser over the 88 cached GDC files in `data/surface_targets_raw/gdc_tsv/` (not from the script's `tumour_summary.json`): 88 files, all `Primary Tumor`, 88 distinct cases, all barcodes `-01A`, 19,962 protein-coding genes present in all 88. Confirms "88 ... every one a primary tumour" and the 19,962 figure in the working notes.
- Recomputed `median TPM`, `% of tumours ≥5 TPM`, `max vital normal`, `log2 window` and `window_score` for all 2,434 rows of `data/osteosarcoma_surface_target_candidates.csv`, using the 32-entry VITAL list in `tools/surface_targets.py` and the cached GTEx v8 medians. Every row agreed to within 0.005 of the published score (the residual comes from the script rounding the median to 3 dp and the %-expressing to 1 dp before scoring). Four symbols (SLC25A6, CD99, VAMP7, IL3RA) differ only because two GENCODE gene_ids share each symbol (pseudoautosomal duplicates); the script keys on gene_id and is right.
- Re-ranked the shortlist from the unrounded values: the published top-25 order (ranks 1–25, LRRC15 … PIGW) reproduces exactly.
- Re-ran `python3 tools/surface_targets.py sensitivity` on a copy: every number in the "How much the ranking depends on our choices" table reproduces exactly (including PTK7 64→551, CD248 98→1,230, ADAM12 →213).
- Checked the derived claims: LRRC15 122-fold as scored / 272-fold raw; PTK7 2.3-fold; B7-H3 rank 15 = top 0.62%; mean score −1.00 (so HER2, GD2 synthase, IL11RA, EGFR are indeed below average); the ±6 / ±10 point binomial intervals at n = 88; housekeeping and surface-tier flags; `hpa_reliability_if` empty in the published CSV.
- Trial counts "in the drug map" against `data/osteosarcoma_gene_evidence.csv`: GD2 22, CD276 13, ERBB2 7, EGFR 5, KDR (VEGFR2) 57, PDCD1 29, ALPL/EPHA2/IL11RA 0 trials, LRRC15 6 papers, IFITM5 9 papers; PTK7, CD109, ADAM12, MRC2, TMEM119 absent from the table (it only holds genes in ≥5 papers), which supports the "fewer than five papers" wording.

**Live sources fetched.**

- ClinicalTrials.gov API v2, December 2, 2026: all 22 NCT numbers quoted in the report, read individually, plus fresh `query.term` searches for LRRC15, PTK7, IFITM5, ADAM12, CD248, MRC2, TMEM119, CD109.
- PubMed E-utilities: esummary/efetch for PMIDs 31586757, 32902907, 29292843, 31034598, 29127533, 29084918, 36399638, 28574834, 41366685, 23490646, 33820780, 37343516, 41627173, 42399228, 42647168; and live counts for "LRRC15 AND osteosarcoma" (11, 7 from 2025–26), "PTK7 AND osteosarcoma" (1, PMID 18567798, 2008), "IFITM5 AND osteosarcoma" (8), "ADAM12 AND osteosarcoma" (3).
- Europe PMC full text: PMC13080327 (O'Reilly), PMC13470005 (Moquin-Beaudry), PMC13671662 (Mooney), PMC10314120 (Lee).
- Human Protein Atlas live JSON for 14 genes plus the per-antibody XML for ADAM12 (ENSG00000148848): the report's IHC/IF grades, the "IHC n/a" calls for LRRC15 and IFITM5, and the three-antibodies-disagree description all check out verbatim (HPA030866 trophoblast/haematopoietic; HPA030867 GI tract, renal glomeruli, CNS axons, muscle, hepatocytes; HPA030868 chondrocytes, spermatozoa).

**Not checked, and why.** The mifamurtide EMA record (not fetched; the 2009 EU approval for non-metastatic disease is standard and I found no contradiction). The Tanaka and Visser bioRxiv preprints (abstract-only claims; bioRxiv not queried). The Cui 2020 antibody and cut-offs (abstract genuinely does not give them — confirmed). The SOTIO/Zai Lab posters and company pages (the notes already say they were blocked and must not be quoted; the report correctly quotes none of them). DepMap/Cell Model Passports and the CSPA/SURFY and UniProt cross-checks the report says it could not reach (not re-attempted). Figure-level values inside the four full texts (text statements only).

## Findings

### 1. ERROR — a clinical MRC2 (uPARAP) ADC trial exists and is recruiting; the report says there is none

**File:** `reports/New surface targets for osteosarcoma.md`, line 371–372 (and the published mirror `docs/reports/new-surface-targets-for-osteosarcoma.html`, line 859).

**Quote:** "**MRC2** (Endo180/uPARAP; 436 TPM, 100% of tumours, `Enhanced` IHC) is a collagen-internalising receptor. It internalises by design, which is what an ADC needs. We found no clinical programme, but **preclinical MRC2 ADCs exist, including one developed for sarcoma**."

**Problem:** There is a first-in-human clinical programme against this exact target, in sarcoma, and it was already recruiting when the report was written. The screen missed it because `tools/surface_targets.py` has no alias for MRC2 (`ALIASES` lacks "uPARAP" and "Endo180") and the registry record never uses the symbol "MRC2". This is the strongest actionable statement in the "Also worth a look" section, and it is the opposite of the truth; it also makes "What would make this real" item 1 ("For MRC2, start from the published sarcoma staining") out of date.

**Evidence:** NCT06797999 (ClinicalTrials.gov API v2, read December 2, 2026): official title "A First-in-human, Phase 1/2, Multicenter, Open-label, Dose Escalation and Expansion Study to Evaluate the Safety, Pharmacokinetics, and Antitumor Activity of **ADCE-D01, a Humanized Anti-human uPARAP Antibody Linked to a Topoisomerase I Inhibitor**, in Patients With Metastatic and/or Unresectable Soft Tissue Sarcoma"; lead sponsor Adcendo ApS; status RECRUITING; start 2025-06-05; 270 planned; age ≥18; last update 2026-11-20. uPARAP = Endo180 = MRC2. The repository's own data already holds this record: `data/engine/cycle18/trials.csv` line 178 ("sarcoma,NCT06797999,First-in-Human Study of ADCE-D01 in Soft Tissue Sarcoma,RECRUITING,PHASE1/PHASE2,...").

**Suggested replacement:** "**MRC2** (Endo180/uPARAP; 436 TPM, 100% of tumours, `Enhanced` IHC) is a collagen-internalising receptor. It internalises by design, which is what an ADC needs — and an anti-uPARAP ADC is already in people: ADCE-D01 (Adcendo), a topoisomerase-I conjugate, is in a first-in-human phase 1/2 trial in metastatic or unresectable soft-tissue sarcoma in adults (NCT06797999, recruiting since June 2025; registry). Our trial search missed it because the record never uses the symbol MRC2." Add to item 1 of "What would make this real": "For MRC2, start from the published sarcoma staining (PMID 36399638) and ask Adcendo whether ADCE-D01 can be tested in osteosarcoma models."

### 2. STALE — the metastasis caveat and the IFITM5 section predate engine cycle 11, which tested exactly this question

**File:** `reports/New surface targets for osteosarcoma.md`, lines 424–427 and 278–300.

**Quote:** "Nothing here shows whether these targets are still expressed in relapsed, metastatic disease."

**Problem:** A newer report in the same repository does show something. Engine cycle 11 (November 25–26, 2026) compared 29 lung metastases with 51 primary tumours for LRRC15, CD276, ERBB2, GPNMB, B4GALNT1, **PTK7, ADAM12 and IFITM5**, and cycle 11 itself points back at this report ("It adds to the doubts about IFITM5 already listed in `reports/New surface targets for osteosarcoma.md`"). `reports/Ranked leads and research partners.md` was updated with cycle 11's LRRC15 result; this report was not. As it stands the surface report is the only place a reader is told that nothing is known, while the project's own newer result is one click away.

**Evidence:** `reports/Engine cycle 11 - do lung metastases keep the surface targets.md`: LRRC15 "Maintained" by the pre-registered rule but on an unstable measure (unadjusted −0.22, −0.70 to +0.27); IFITM5 "lower in tumour cells of the four metastases (−1.58, −2.91 to −0.26) ... a flag to check, not a finding"; PTK7 and ADAM12 inconclusive. `RESEARCH_QUEUE.md` row 22; `PREDICTIONS.md` P33.

**Suggested replacement (caveat):** "Nothing here shows whether these targets are still expressed in relapsed, metastatic disease. Our own later comparison of 29 lung metastases with 51 primary tumours found no clear drop in LRRC15 RNA and was inconclusive for PTK7 and ADAM12, while IFITM5 was lower in the tumour cells of four metastases — a flag, not a finding (see `reports/Engine cycle 11 - do lung metastases keep the surface targets.md`)." Add the IFITM5 sentence to the IFITM5 section beside the Tanaka preprint.

### 3. INCONSISTENCY — the project's own survival analysis of the same 88-patient cohort is not reflected

**File:** `reports/New surface targets for osteosarcoma.md`, lines 252–255 (LRRC15 protein evidence) and 384–386 (ROBO1).

**Quote:** "Higher LRRC15 went with more metastasis, chemoresistance and shorter survival."

**Problem:** That is Cui 2020's finding and is correctly attributed, but the repository's newer survival report tested LRRC15 RNA in the very TARGET-OS cohort this screen uses and found no link, and it names this lead explicitly. A reader of the surface report alone would take the prognostic claim as unopposed. The same analysis flagged ROBO1 (which this report lists under "Also worth a look") and IFITM5.

**Evidence:** `reports/Do the leads predict survival.md` (November 22, 2026), table rows: "LRRC15 RNA (per doubling) ... HR 0.97 (0.81–1.16)"; "5. LRRC15 surface target | LRRC15 RNA | No link with survival (HR 0.97, 0.81–1.16)"; exploratory screen of the surface top 25: "**ROBO1** (surface top 25): HR 1.80 (1.21–2.68), p = 0.004, q = 0.08"; "IFITM5 ... came next (HR 1.23, 1.04–1.47, q = 0.15)".

**Suggested replacement:** after the Cui sentence add "In the 88 TARGET-OS tumours of this screen, LRRC15 RNA showed no link with survival (HR 0.97, 0.81–1.16; our calculation, `reports/Do the leads predict survival.md`); a surface target does not have to be prognostic." And in the ROBO1 sentence add "and in our own exploratory survival screen higher ROBO1 went with worse survival (HR 1.80, 1.21–2.68, q = 0.08; our calculation)."

### 4. ERROR — the top-25 table is not "outside the comparison set"; its first row is a comparison gene

**File:** `reports/New surface targets for osteosarcoma.md`, lines 134 and 136–142.

**Quote:** "## Results: top 25 surface candidates outside the comparison set ... This is the `rank_shortlist` column in the CSV: genes outside the comparison set, with plasma-membrane support (high or medium tier), after dropping genes the HPA classes as housekeeping."

**Problem:** `rank_shortlist` excludes only the eight antigens flagged `already_in_os_trials`, not the eleven comparison genes. LRRC15 — a comparison gene the report says it chose itself — is row 1 of the table, and MMP14 and CDH11 are absent only because HPA puts them in the low surface tier, not because they are comparison genes. As written the heading implies the table is independent of the chosen comparison set, which is the report's own main caveat about weak validation.

**Evidence:** `tools/surface_targets.py` `stage_rank`: `novel = [r for r in rows if not r["already_in_os_trials"] and r["surface_strong"] is True]`, with `IN_TRIALS = ["CD276","ERBB2","B4GALNT1","GPNMB","EGFR","IL11RA","EPHA2","ALPL"]` and `CONTROLS = IN_TRIALS + ["LRRC15","MMP14","CDH11"]`. In the CSV, LRRC15 has `is_control=True` and `rank_shortlist=1`; MMP14 and CDH11 have `surface_confidence=low`.

**Suggested replacement:** "## Results: top 25 surface candidates, excluding the antigens already in osteosarcoma trials" and "This is the `rank_shortlist` column in the CSV: genes other than the eight antigens already in osteosarcoma trials, with plasma-membrane support (high or medium tier), after dropping genes the HPA classes as housekeeping. LRRC15 is in it even though we also used it as a comparison gene; MMP14 and CDH11 fall out only because HPA puts them in the low surface tier."

### 5. ERROR — ten, not eight, housekeeping-flagged genes fall in the first 30 places

**File:** `reports/New surface targets for osteosarcoma.md`, lines 398–400.

**Quote:** "Eight housekeeping-flagged genes fall within the first 30 places of the unfiltered list (NDC1 at 4, CYP20A1, TMEM50A, LAPTM4A at 13, MPZL1, CD320, TMEM65, NUS1)."

**Problem:** The count is wrong; two are missing.

**Evidence:** `data/osteosarcoma_surface_target_candidates.csv`, `rank_novel_surface` (the unfiltered list) 1–30, rows with `housekeeping=True`: NDC1 4, CYP20A1 6, TMEM50A 10, LAPTM4A 13, MPZL1 17, CD320 19, TMEM65 20, NUS1 22, **SLC39A6 28, SLC17A5 29** — ten genes (my recomputation, same file).

**Suggested replacement:** "Ten housekeeping-flagged genes fall within the first 30 places of the unfiltered list (NDC1 at 4, CYP20A1, TMEM50A, LAPTM4A at 13, MPZL1, CD320, TMEM65, NUS1, SLC39A6 and SLC17A5 at 29)."

### 6. OVERSTATEMENT — the PTK7 trials are adults-only, and the report's own notes say so

**File:** `reports/New surface targets for osteosarcoma.md`, lines 318–342 and 495–496.

**Quote:** "### 4. PTK7: the one you could test fastest ... **three PTK7-directed ADCs are in phase 1 now**: HWK-007 (NCT07444814), KIVU-107 (NCT07229313) and DAY301 (NCT06752681), all recruiting (registry)." and "**Ask whether PTK7 ADCs can be tested in osteosarcoma.** Three are in phase 1, plus the B7-H3 × PTK7 conjugate IDE034, and KIVU-107 already lists sarcoma. This needs no new molecule."

**Problem:** Every one of these trials enrols adults only. For a report read by families of children and teenagers, "the one you could test fastest ... this needs no new molecule" next to three recruiting trials invites the reading that a child could enter one. The protein check the report is built on states the fact ("all recruiting, adults only") and the report dropped it.

**Evidence:** ClinicalTrials.gov API v2, December 2, 2026, `minimumAge`: NCT07444814 18 Years; NCT07229313 18 Years ("Male or female ≥18 years of age"); NCT06752681 18 Years; NCT07503808 18 Years; NCT07046923 18 Years. `research_notes/Surface targets/protein_check.md` section 3: "HWK-007 (NCT07444814), KIVU-107 (NCT07229313) and DAY301 (NCT06752681) all recruiting, **adults only**."

**Suggested replacement:** add after the three NCT numbers: "All five PTK7 trials, including IDE034 and LY4175408, are open to adults only (18 and over), and none lists osteosarcoma, so testing in osteosarcoma would mean preclinical work or a new trial, not enrolling a child today (registry)."

### 7. MINOR — the one recruiting osteosarcoma LRRC15 trial starts in adults

**File:** `reports/New surface targets for osteosarcoma.md`, lines 229–230 and 493–494.

**Quote:** "**LNTH-2403** (Lantheus), a lutetium-177-labelled anti-LRRC15 antibody, in a phase 1/2 trial in **relapsed or refractory osteosarcoma** (NCT07357519): **recruiting** since February 2026."

**Problem:** The registry record admits patients from age 12, but only from the second phase-1 cohort onward; the first cohort is 18 and over, and there are two US sites. This is the single most hope-carrying trial in the report, and the age structure is the first thing a family would need. The protein check records it; the report does not.

**Evidence:** NCT07357519 eligibility (API v2, December 2, 2026): "Age: a. First Cohort in Phase 1: ≥ 18 years-of-age ... b. Second and subsequent cohorts, in Phase 1 and all participants in Phase 2: ≥12 years-of-age"; 55 planned, 2 US sites; no results posted.

**Suggested replacement:** "... (NCT07357519): **recruiting** since February 2026, 55 planned at two US sites; from age 12, except the first phase-1 cohort, which is 18 and over (registry)."

### 8. MINOR — "88 diagnostic biopsies" is more than the data say

**File:** `reports/New surface targets for osteosarcoma.md`, line 20 (Summary), against line 424 (Caveats).

**Quote:** "This is RNA, not protein, from 88 diagnostic biopsies, compared against adult tissue that contains no bone".

**Problem:** The GDC metadata behind the screen records only `Primary Tumor` (all barcodes `-01A`); it does not distinguish a pre-treatment diagnostic biopsy from a post-chemotherapy resection. The report's own caveat hedges to "nearly all diagnostic biopsies", so the Summary overstates what is known.

**Evidence:** my rebuild of `data/surface_targets_raw/gdc_manifest.json` and `gdc_samples.json`: 88 files, `{"Primary Tumor": 88}`, all sample barcodes ending `-01A`, no treatment or timepoint field.

**Suggested replacement:** "This is RNA, not protein, from 88 primary-tumour samples, compared against adult tissue that contains no bone".

### 9. MINOR — "no ClinicalTrials.gov study naming it" is wrong for IFITM5; no interventional trial is right

**File:** `reports/New surface targets for osteosarcoma.md`, line 283.

**Quote:** "We found no ClinicalTrials.gov study naming it (registry)".

**Problem:** A registry study does name IFITM5; the screen filtered to interventional studies, so the accurate claim is narrower.

**Evidence:** NCT02531087, "Urinary Biomarkers of OI Pathobiology" (observational, active not recruiting), names IFITM5 in both its eligibility criteria and an outcome measure. `tools/surface_targets.py` `ctgov_target`: "Interventional drug/biologic studies only".

**Suggested replacement:** "We found no interventional trial of any agent directed at it (registry); the only record naming IFITM5 is an observational study of osteogenesis imperfecta."

### 10. MINOR — PTK7 in cell lines was Western blot, not staining

**File:** `reports/New surface targets for osteosarcoma.md`, lines 335–337.

**Quote:** "two osteosarcoma xenografts (one from a relapse) and two cell lines stained positive".

**Problem:** In the cited paper the two xenografts were stained by IHC; the two cell lines (143B, MG-63) were shown by Western blot. "Stained" overstates the assay for half of the evidence. (The same wording appears in `reports/Ranked leads and research partners.md` line 163.)

**Evidence:** PMC10314120 (Lee et al., *Cell Rep Med* 2023): "Tissue of two osteosarcoma PDXs established in our laboratory ... were positive for PTK7 staining by IHC (Figure 7C)"; "(D) Western blot analysis of PTK7 expression in a panel of osteosarcoma (n = 2) and rhabdomyosarcoma (n = 1) cell lines". The paediatric normal-tissue array claim checks out: "all male and female pediatric organs were either negative for PTK7 expression or weakly positive".

**Suggested replacement:** "two osteosarcoma xenografts (one from a relapse) stained positive by immunohistochemistry and two cell lines were positive by Western blot".

### 11. MINOR — "evidence at protein level in HPA" is HPA's combined (UniProt) field, not HPA's own observation, for six of the 25

**File:** `reports/New surface targets for osteosarcoma.md`, lines 178–181.

**Quote:** "All 25 have 'evidence at protein level' in HPA, meaning the protein itself has been observed, not merely predicted from the transcript (registry)."

**Problem:** HPA carries two fields. The gene-level `Evidence` is "Evidence at protein level" for all 25, but HPA's own `HPA evidence` is "Evidence at transcript level" for LRRC15, VANGL1, LHFPL2, ITGA4, EMP3 and TMEM101 — i.e. the protein-level call for those six comes from UniProt, not from HPA's own antibody work. For LRRC15, the report's top hit, the report says elsewhere (correctly) that HPA has no tissue staining at all.

**Evidence:** live HPA JSON, December 2, 2026 (and the cached `data/surface_targets_raw/hpa_detail.json`): LRRC15 `Evidence: Evidence at protein level` / `HPA evidence: Evidence at transcript level`, `Reliability (IH): None`, `Reliability (IF): Approved`; same pattern for VANGL1, LHFPL2, ITGA4, EMP3, TMEM101.

**Suggested replacement:** "All 25 are listed by HPA as having 'evidence at protein level' (registry) — the protein has been observed somewhere, not merely predicted from the transcript. For six of them, including LRRC15, that call rests on UniProt rather than on HPA's own antibody work, where the gene is only transcript-level."

### 12. MINOR — "four registered trials" counts an imaging study in carcinomas as a trial of the target

**File:** `reports/New surface targets for osteosarcoma.md`, lines 18–19 and the comparison table, line 94.

**Quote:** "The top hit, LRRC15, already has four registered trials, two of them recruiting, including one specifically in relapsed osteosarcoma." / "4 registered trials: 2 recruiting (one in relapsed osteosarcoma), 2 not yet recruiting".

**Problem:** One of the four (NCT07272642) is a safety-and-imaging study in colorectal, head and neck, lung and breast cancer, which the report itself describes that way further down, and a fifth record (the completed one-patient Wuhan SPECT study) is excluded without saying so. `SUMMARY.md` counts it the other way: "three registered treatment trials target it (one only for relapsed osteosarcoma), plus an imaging study". The front pages and the report should count the same way.

**Evidence:** NCT07272642 (API v2): conditions "Imaging, Colorectal Cancer, Head and Neck Squamous Cell Carcinoma, Non-Small Cell Lung Cancer, Triple Negative Breast Cancer"; phase 1, 16 planned, 1 site (Australia). `SUMMARY.md` line 38.

**Suggested replacement:** "The top hit, LRRC15, already has three registered treatment trials, two of them recruiting, including one specifically in relapsed osteosarcoma, plus an imaging study in other cancers."

### 13. MINOR — "without detectable toxicity" needs the qualifier the paper gives

**File:** `reports/New surface targets for osteosarcoma.md`, lines 257–260.

**Quote:** "In mice, LRRC15 RNA was limited to hair follicles, marrow mesenchymal stem cells and osteoblasts, and LRRC15 CAR-T cells were active without detectable toxicity; tumours escaped by losing the antigen."

**Problem:** The no-toxicity statement applies to the mouse-and-human cross-reactive CAR in immunocompetent mice; the same paper reports that human LRRC15-CAR T cells caused xenogeneic graft-versus-host disease in some NSG mice, and antigen-loss escape was seen with two of three CAR designs. The protein check states both limits; the report's compressed sentence reads as a clean safety result for a modality with no human LRRC15 CAR data at all.

**Evidence:** PMC13080327 (O'Reilly et al., *Clin Cancer Res* 2026): "no toxicity associated with these tissues was identified"; "Human LRRC15-CAR T cells exhibited xenogeneic graft-versus-host disease in some NSG mice"; `research_notes/Surface targets/protein_check.md`: "Antigen-loss variants appeared in tumours that escaped two of the three CAR designs."

**Suggested replacement:** "In mice, LRRC15 RNA was limited to hair follicles, marrow mesenchymal stem cells and osteoblasts, and cross-reactive LRRC15 CAR-T cells were active in immunocompetent mice with no toxicity attributed to those tissues; tumours that escaped two of the three CAR designs had lost the antigen. There is no human LRRC15 CAR-T data."

### 14. MINOR — the SMO footnote understates which osteosarcomas that trial listed

**File:** `reports/New surface targets for osteosarcoma.md`, lines 173–176.

**Quote:** "SMO, a small-molecule drug target rather than an antibody antigen, was targeted by vismodegib in a completed NCI sarcoma trial that included extraskeletal osteosarcoma (NCT01154452)."

**Problem:** The record also lists metastatic osteosarcoma, recurrent osteosarcoma and unclassified pleomorphic sarcoma of bone, and it was adults-only (≥18) with results posted. As written it suggests conventional osteosarcoma was out of scope.

**Evidence:** NCT01154452 (API v2): conditions include "Adult Extraskeletal Osteosarcoma", "Metastatic Osteosarcoma", "Recurrent Osteosarcoma"; phase 1/2, 78 enrolled, minimum age 18, `hasResults: true`.

**Suggested replacement:** "SMO, a small-molecule drug target rather than an antibody antigen, was targeted by vismodegib in a completed adult NCI sarcoma trial whose eligible conditions included metastatic, recurrent and extraskeletal osteosarcoma (NCT01154452, results posted; registry)."

### 15. MINOR — two changes the protein check asked for were not carried over

**File:** `reports/New surface targets for osteosarcoma.md`, "Also worth a look" (lines 369–386) and the change log for November 19–20.

**Problem:** `research_notes/Surface targets/protein_check.md` section 8 lists what should change in this report. TMEM119 was carried over; the companion items were not: ROR2 (ranked 2/190 by the same PDX proteomics, virtually absent from 25 normal paediatric tissues by IHC, ADC-sensitive in vitro, shortlist rank 55 here, held back by 50 TPM in GTEx sigmoid colon) and CADM1 (a CADM1-tesirine ADC shrank all six CADM1-expressing osteosarcoma PDXs with three complete responses; shortlist rank 30 here). `reports/Whats new in osteosarcoma research.md` lists both as items for the surface report. Both are cases where protein data beat the RNA rank, which is the report's own stated lesson from TMEM119.

**Evidence:** `research_notes/Surface targets/protein_check.md` sections 6 and 8; PMC13671662 (Mooney, "ROR2 was favorably ranked (2/190)", "Virtually no expression of ROR2 was evident in any of the 25 normal pediatric tissues analyzed"); PMID 41517891 (Wang 2026, abstract); ranks and TPM from `data/osteosarcoma_surface_target_candidates.csv` (ROR2 shortlist 55, 38 TPM, 97.7%, worst vital 49.8 Colon_Sigmoid; CADM1 shortlist 30, 84 TPM, 98.9%).

**Suggested replacement:** add to "Also worth a look": "**ROR2** (shortlist rank 55 here, held back by 50 TPM in GTEx sigmoid colon) and **CADM1** (rank 30) both look better at protein level than their RNA ranks: ROR2 ranked 2nd of 190 in the 2026 PDX proteomics with virtually no staining in 25 normal paediatric tissues (paper, full text; PMID 42647168), and a CADM1-tesirine ADC shrank all six CADM1-expressing osteosarcoma PDXs, three completely (paper, abstract only; PMID 41517891)."

## Checked and correct (brief list)

- **Every number in the comparison-gene table** (tumour median, % expressing, worst vital tissue and value, score, rank) for all 11 genes, and **every number in the top-25 table** including worst-normal-overall, fibroblast TPM, log2 window and score — all reproduce from the cached GDC files and GTEx v8 medians; the top-25 order is unchanged when recomputed without the script's rounding.
- The whole **sensitivity table** reproduces exactly (`tools/surface_targets.py sensitivity`), including the PTK7, CD248 and ADAM12 collapses and "LRRC15 and IFITM5 stay in the top three under every variant".
- LRRC15 122-fold scored / 272-fold raw; PTK7 2.3-fold; B7-H3 top 1% (rank 15 = 0.62%); the four low-ranking antigens are all below the mean score (−1.00); the ±6/±10-point intervals at n = 88; the 32-entry vital list described as "12 brain regions and the cervical spinal cord"; LRRC15's `medium` tier, CD276's CD-marker rescue, MMP14 and CDH11 in the low tier; PANX3 and TMEM119 excluded as low-confidence; CD320 and MPZL1 dropped by the housekeeping filter; the `hpa_reliability_if` column being empty in the published CSV.
- 88 open TARGET-OS files, all primary tumour, 88 distinct patients, 19,962 protein-coding genes present in all 88.
- Drug-map counts: VEGFR2 57, PD-1 29, GD2 22, B7-H3 13, HER2 7, EGFR 5; no osteosarcoma trial for IL11RA, EPHA2 or ALPL; LRRC15 6 papers in the evidence table; IFITM5 9 papers; PTK7/CD109/ADAM12/MRC2 below the five-paper threshold.
- Live trial statuses, December 2, 2026, all as the report states: NCT07357519 recruiting, NCT07374848 recruiting, NCT07801222 not yet recruiting (planned start 2026-09-30, record not updated since 2026-09-03), NCT07272642 not yet recruiting and naming "LNTH-2403 (177Lu-DOTA-DUNP19)" so the earlier "NTH-2403 not confirmed" is indeed resolved, NCT07651020 completed with 1 patient, NCT07444814 / NCT07229313 / NCT06752681 / NCT07503808 recruiting, NCT07046923 active not recruiting with the PTK7-ADC exclusion criterion, NCT04189614 terminated for "Strategic considerations", NCT02222922 and NCT03243331 completed, NCT03811886 withdrawn, NCT03076372 unknown, the three ROBO1 CAR-NK studies all unknown from one sponsor, NCT01748721 completed, NCT02487979 completed. No LRRC15 trial has posted results; no new LRRC15 or PTK7 programme has appeared since November 19, 2026.
- PubMed counts today: 11 for "LRRC15 AND osteosarcoma" with 7 from 2025–26; 1 for "PTK7 AND osteosarcoma", from 2008; ADAM12's only osteosarcoma paper is the 2013 mouse model (PMID 23490646).
- Paper claims verified against source: Cui 2020 (63/69 = 91.3%, 25 + 26 = 51/69 = 74% at 2+/3+, no antibody or primary/metastasis split in the abstract); O'Reilly 2026 (n = 18 archived paediatric resections, clone EPR8188(2), median H-score 113.5, range 0–236, mouse ISH limited to hair follicles, marrow MSCs and osteoblasts); Moquin-Beaudry 2026 (26 samples from 19 patients, 9-gene signature holding at relapse, LRRC15 stained and matching RNA, no per-gene rates, IFITM5 not stainable for want of a validated antibody); Mooney 2026 (22 PDXs, TMEM119 4/190, "robust staining ... distinct surface staining", limited staining in 21/22 normal paediatric tissues with tonsil the exception); Lee 2023 normal paediatric array negative or weak in every organ; Kopp 2019 (22 patients, 1 partial response, did not proceed to stage II); Norris 2018 (27 patients aged 3–21, 12 mg/kg tolerated, dose-limiting bacteraemia and hyponatraemia in 2 of 10); Jones 2019 (209 patients, PFS 4.3 vs 5.6 months, HR 1.07); Evans 2023 (625 soft-tissue sarcomas, regression and reduced lung/liver/node spread).
- HPA live: ADAM12 `Enhanced` IHC resting on three antibodies whose patterns disagree, exactly as described; no tissue IHC for LRRC15 or IFITM5; the IHC/IF grades in the top-25 table for all ten genes I re-fetched (supporting the report's "spot-check of nine genes ... agreed"); CSF1R "immune cell enhanced" and CD84 "low immune cell specificity".
- Wording rules: no AI model or company named, no "not a scientist", nothing about John dying; evidence labels used consistently, including the new "(preprint, abstract only)" label and the explicit "(our inference)" marks.

## Verdict per file

- `reports/New surface targets for osteosarcoma.md`: **clean after fixes 1, 2, 3, 4, 5, 6** (substantive: one wrong claim, two stale against newer repository results, two definitional/count errors, one hope-raising omission), **plus 7–15** (accuracy and consistency improvements). The quantitative core of the report — every published number I could recompute — is correct and reproducible, and the same six fixes are needed in the published mirror `docs/reports/new-surface-targets-for-osteosarcoma.html` and, for fix 10, in `reports/Ranked leads and research partners.md` line 163.
- `research_notes/Surface targets/protein_check.md` (as relied on): **clean**. Every claim I traced to source held, including the per-antibody ADAM12 descriptions, the trial table, and the explicit refusal to quote the unread SOTIO poster number. The report under audit is, if anything, less careful than these notes: findings 6, 7, 10, 13 and 15 are all places where the notes are right and the report dropped or compressed what they said.

## Appendix M3: fixer report

### Fix record for audit a3: reports/New surface targets for osteosarcoma.md

Fixer pass, December 2, 2026. Only `reports/New surface targets for osteosarcoma.md` was edited. `research_notes/Surface targets/protein_check.md` was **not** edited, because no finding required a change to it. Every finding was re-verified first, against ClinicalTrials.gov API v2 (12 records re-read), PubMed E-utilities, Europe PMC full text (PMC13080327, PMC13671662), the repository CSV, `hpa_detail.json`, `tools/surface_targets.py` and the newer repository reports. One change-log entry was added (December 2, 2026, at the top of the log, following the latest entry's placement).

#### Applied (finding number → what you changed, one line each)

1. **MRC2 has a recruiting ADC trial.** "We found no clinical programme" is replaced with ADCE-D01 (Adcendo, anti-uPARAP topoisomerase-I ADC, phase 1/2, adults 18+, metastatic or unresectable soft-tissue sarcoma, NCT06797999, recruiting since June 2025, does not list osteosarcoma).
   - Says the search missed it because the record names the target only as uPARAP. I checked this: the record text contains "uPARAP" but never "MRC2" or "Endo180", so the auditor's "Endo180" wording was dropped.
   - Added the Adcendo ask to "What would make this real" item 1.
   - Added one sentence to the trial-search caveat.
2. **Engine cycle 11 results added.**
   - Metastasis caveat: no clear drop in LRRC15 (a modest drop not ruled out); PTK7 and ADAM12 inconclusive; IFITM5 lower in tumour cells of four metastases, which is a flag rather than a finding.
   - IFITM5 section: the −1.58 (−2.91 to −0.26) flag sits beside the Tanaka preprint.
3. **Survival results added.**
   - LRRC15: no survival link, HR 0.97 (0.81–1.16). I wrote "85 patients with survival data", not "the 88 tumours", because the survival table shows n = 85.
   - ROBO1: HR 1.80 (1.21–2.68), q = 0.08, exploratory.
   - Also added IFITM5: HR 1.23 (1.04–1.47), q = 0.15, said to be below the threshold. This number was checked in `reports/Do the leads predict survival.md`.
4. **Top-25 heading and description corrected.** The heading now reads "excluding the eight antigens with osteosarcoma programmes or proposals". I did not use the auditor's "already in osteosarcoma trials", because IL11RA, EPHA2 and ALPL have no trial. The description adds the notes on LRRC15, MMP14 and CDH11, and the "Outside the comparison set" sentence was reworded.
5. **Housekeeping count.** Eight → ten, adding SLC39A6 and SLC17A5 at 29 (verified in the CSV).
6. **PTK7 trials are adults only.** Added in bold: all current PTK7 trials, IDE034 and LY4175408 included, are 18+ and none names osteosarcoma.
   - Testing in children and teenagers would need laboratory work or a new trial (our inference).
   - "What would make this real" item 4 now says the same.
   - Related, verified fixes in the same paragraph:
     - LY4175408's official title now names PTK7, so "possibly PTK7-directed (inferred)" was resolved.
     - "KIVU-107 lists sarcoma among eligible tumours" became "lists sarcoma among its keywords and is open to adults with any advanced solid tumour". Its eligibility text never names sarcoma.
7. **LNTH-2403 trial (NCT07357519) ages added.** 55 planned at two US sites; from age 12, except the first phase-1 group, which is 18+. This is also in "What would make this real" item 3.
   - Also added: SOT106 starts with adults and admits patients 12+ only after the first adult dose levels; ZL-6201 is adults only.
   - Added a short "Who can join the trials named here" paragraph after the Summary for families.
8. **"88 diagnostic biopsies" replaced.** The Summary now says "88 primary-tumour samples". The caveat heading is now "small and all primary tumour", with a note that the open metadata do not give the before- or after-chemotherapy timing.
9. **IFITM5 registry wording.** Now says there is no interventional trial and the only record naming it is an observational osteogenesis imperfecta study (NCT02531087, verified).
10. **PTK7 assays.** Xenografts are now "by immunohistochemistry" and cell lines "by Western blot", in both the PTK7 section and the Summary.
11. **HPA protein-level evidence.** For six genes (LRRC15, VANGL1, LHFPL2, ITGA4, EMP3, TMEM101), HPA's own work is transcript-level only (verified in `hpa_detail.json`). I wrote that the call "comes from other databases HPA draws on" rather than naming UniProt alone.
12. **LRRC15 trial count.** Now "three registered treatment trials … plus an imaging study in other cancers", in the Summary, the comparison table and the LRRC15 section.
   - The status line is re-dated to December 2 (all unchanged, no results posted).
   - It now says observational records such as NCT07651020 are not counted.
13. **LRRC15 CAR-T sentence qualified.**
   - The no-toxicity finding applies to the cross-reactive CAR in mice with normal immune systems.
   - Human CAR-T cells caused graft-versus-host disease in some immunodeficient mice.
   - Tumours that escaped showed little or no LRRC15. I checked the full text and changed the auditor's "two of the three CAR designs": L1 and L2 tumours lost the antigen, and one L3 mouse did in the second model.
   - "We found no LRRC15 CAR-T trial in people (registry)" was added after a registry search.
14. **SMO footnote.** Now reads: an adult trial whose eligible conditions included metastatic, recurrent and extraskeletal osteosarcoma, with results posted.
15. **ROR2 and CADM1 added to "Also worth a look".**
   - ROR2 is rank 55 in our shortlist, held back by 49.8 TPM in sigmoid colon. In the proteomics study it ranked 2/190, with virtually no staining in 25 normal paediatric tissues (quote verified in PMC13671662).
   - CADM1 is rank 30. A tesirine ADC shrank all six CADM1-expressing osteosarcoma xenografts, with complete responses in three (abstract verified, PMID 41517891).

#### Not applied (finding number → why)

- All 15 findings were applied, some with corrections (see 1, 3, 4, 11 and 13 above).
- **Brief item not applied as worded: "the PTK7 and other ADC trials named are adults-only and do not list osteosarcoma".** This is true for the five PTK7 trials, ZL-6201 and ADCE-D01, and the report now says so, naming those trials. It is **false for SOT106** (NCT07801222), an LRRC15 ADC that lists osteosarcoma and admits patients 12+ after the first adult dose levels. The report states SOT106's ages separately.
- The completed GPNMB ADC trial NCT02487979 was in osteosarcoma, so "every ADC trial named" could not be used as a blanket statement.

#### Cross-file edits (file / exact current text / exact replacement / reason)

1. **SUMMARY.md, item 5 (line 38)**
   - Current: `   - Our screen of 88 tumours against 54 normal tissues ranked LRRC15 top; three studies have stained it as protein in patient tumours, and three registered treatment trials target it (one only for relapsed osteosarcoma), plus an imaging study.`
   - Replacement: `   - Our screen of 88 tumours against normal tissues ranked LRRC15 top; three studies have stained it as protein in patient tumours, and three registered treatment trials target it (one only for relapsed osteosarcoma, which takes patients from age 12 after a first, adults-only group), plus an imaging study.`
   - Reason: the published rank uses 32 vital tissues. Against all 54 GTEx tissues, LRRC15 ranks 3rd (sensitivity table). Also adds the age structure for families. The trial count already matches the corrected report.
2. **SUMMARY.md, item 5 (line 39)**
   - Current: `   - PTK7 ranked high too, but no series of patient tumours has been stained for it.`
   - Replacement: `   - PTK7 ranked high too, but no series of patient tumours has been stained for it, and its drug trials are for adults only and do not name osteosarcoma.`
   - Reason: finding 6, for families. All five current PTK7 trials have minimumAge 18 Years (registry, December 2, 2026).
3. **docs/index.html, line 172**
   - Current: `LRRC15, top of our screen, now has its own trial.`
   - Replacement: `LRRC15, top of our screen, is the target of three treatment trials, one only for relapsed osteosarcoma (open from age 12 after a first, adults-only group).`
   - Reason: "its own trial" undercounts the three treatment trials and says nothing about age. The new wording matches the corrected report and SUMMARY.md.
4. **reports/Ranked leads and research partners.md, line 162**
   - Current: `and Lilly's LY4175408 (NCT07046923) is possibly PTK7-directed (inferred: the record does not name a target but excludes prior PTK7 conjugates of the same payload class).`
   - Replacement: `and Lilly's LY4175408 (NCT07046923), whose record now describes it as a conjugate targeting PTK7-expressing tumour cells (registry, December 2, 2026). All of these PTK7 trials are for adults only (18 and over) and none names osteosarcoma (registry, December 2, 2026).`
   - Reason: the official title of NCT07046923 now names PTK7, and finding 6 (adults only).
5. **reports/Ranked leads and research partners.md, line 163**
   - Current: `two patient-derived xenografts (one from a relapse) and two cell lines stained positive, and a paediatric normal-tissue array`
   - Replacement: `two patient-derived xenografts (one from a relapse) stained positive by immunohistochemistry and two cell lines were positive by Western blot, and a paediatric normal-tissue array`
   - Reason: finding 10 (PMC10314120).
6. **docs/reports/new-surface-targets-for-osteosarcoma.html.** Regenerate from the edited Markdown with `tools/build_site.py`. This fixer did not run it, as the brief requires.
7. **tools/surface_targets.py, `ALIASES` (code; not edited).**
   - Add `"MRC2": ["uPARAP", "Endo180"]` so `ctgov_target` finds NCT06797999. A live `query.term` search for each alias returns it.
   - Optionally add `"IFITM5": ["BRIL"]`.
   - The trial search would then need re-running with `context`, and `data/` outputs regenerated.
8. **research_notes/Surface targets/protein_check.md, section 3 (optional; not edited).** The note "LY4175408 … suggests (our inference, not stated) that it is one" was correct on November 19. The record's official title now names PTK7. A dated one-line addendum would keep the notes current.

### Observations for the caller (not acted on)

- The live ClinicalTrials.gov `query.term=LRRC15` search also returns two observational records that the report does not name. They are excluded by the interventional filter, and the report now says observational records are not counted.
  - NCT07552467: LRRC15 PET imaging in China, recruiting, first posted April 2026.
  - NCT06776198: an observational Chinese osteosarcoma study, not yet recruiting, ages 8+. Its arm descriptions mention trying "LRRC15 ADC" after progression.
- If the project wants to tell families about NCT06776198, it needs a separate look.

---

## Appendix M4: audit record

### Legacy audit: reports/Stopping lung metastasis in osteosarcoma.md

Auditor a4. Audit run 2026-12-02. Working copy: `/tmp/claude-0/-home-user/f08cabaf-a7e0-5ade-8af3-ad70aa01bfdf/scratchpad/legacy_audit/work_a4/` (repo copy, PubMed abstracts, 27 ClinicalTrials.gov records, two full texts). Nothing in `/home/user/for_johnny` was modified.

## Method

**Recomputed (our calculation claims).** Copied `tools/` and `data/` to the scratch directory and ran `tools/lung_metastasis_map.py` unmodified. It reproduces every headline count in the report exactly: 33,242 unique PMIDs; 29,305 non-review non-retracted; 9,130 metastasis-focused; 3,579 lung; 1,093 in vivo metastasis (1,093/9,130 = 12.0%); 2005–09 94/728 = 12.9% and 2020–24 322/2,478 = 13.0%; 758 trials, 224 lung/metastasis/inhaled, 73 lung-directed. Every mechanism-table cell checks out (VEGF 867/106, mTOR 1,203/92, CSF1R 225/35, dormancy 234/32, integrins 267/32, FAK 119/24, CXCR4 139/24, inhaled 41/22, IL-6 259/20, ezrin 103/17, platelets 427/15, neutrophils 242/14, IL-8 89/11, CAF 121/8, IL-1 216/7, glutamine 69/5, DKK1 38/5, GM-CSF 37/0). Separately recomputed from `data/literature/osteosarcoma_pubtator.jsonl`: dormancy in title = 14 ✓; of the 10 most recent ezrin-titled records, exactly 5 are retractions or expressions of concern ✓ (PMIDs 41640460, 38376414, 37477177, 36324370, 35012433). VEGF 57 / mTOR 21 trial counts match `reports/Osteosarcoma literature map.md` (KDR 57, mTOR 21), as the footnote says.

**Sources fetched.** All 46 cited PMIDs via PubMed E-utilities (abstracts). All 23 cited NCT records plus 4 uncited ones via ClinicalTrials.gov API v2, live today. Full text of PMID 37013056 (PMC10066266) and PMID 40882022 (PMC12616249, via the Europe PMC REST full-text XML). The Chou et al. medRxiv preprint via Europe PMC (PPR1369655). NIH RePORTER for R37 CA303990. Re-ran the drug-by-drug registry search for all 25 drugs named in §1 and §4 (`query.cond=osteosarcoma` + `query.intr=<drug>`, and full-text `query.term`).

**Re-checked live registry (2026-12-02).** Every zero in §1 and §4 still holds: anakinra, canakinumab, rilonacept, siltuximab, sarilumab, SX-682, reparixin, ladarixin, navarixin, defactinib, DKN-01/sirexatamab, motixafortide, mavorixafor, pexidartinib, emactuzumab, telaglenastat, DRP-104, simtuzumab, maraviroc, nirogacestat, admilparant/BMS-986278 all return 0 osteosarcoma studies. Tocilizumab returns only NCT04616248 (adults 18+, primary outcomes AE incidence and MTD, conditions include "Bone Sarcoma") and defactinib only NCT02465060 (NCI-MATCH, adults 18+, 0 mentions of osteosarcoma in the record). Plerixafor returns only NCT03612466 (Mozobil "to help mobilize hematopoietic stem cells", WITHDRAWN, 0 enrolled). **SUMMARY.md item 3's claim "Approved IL-1 and IL-6 blockers have no registered efficacy trial in osteosarcoma on ClinicalTrials.gov" is correct as of today.** All trial statuses quoted in the report still match the registry (details in "Checked and correct").

**Could not check.** The OST-HER2 press figures (72.7% vs 45.8%): cancernetwork.com is blocked by the workspace proxy, so I could not open the cited page; the claim stays labelled "(press release only)" and I neither confirm nor dispute it. I confirmed there is still no PubMed publication for OST31-164/OST-HER2 and none for NCT01650090 or NCT01590069, so "no results posted and no publication found" is still true. Colorado State's canine defactinib web listing: not reachable, correctly labelled. Full text of the other 44 papers: not read (only abstracts), as the report itself says.

## Findings

### 1. ERROR — the report says no paper proposes what its top lead proposes; the paper it relies on does

File: `reports/Stopping lung metastasis in osteosarcoma.md`, §6 Limits.

Quote: "**Hypothesis 1 is our inference, not anyone's published claim.** No paper we found proposes IL-1 or IL-6 blockade in the post-surgical window; we are joining a dog trial's failure, its correlative cytokine data and two mouse mechanism papers".

Problem: PMID 40882022 — the paper the hypothesis is built on, cited six times in this report — proposes exactly that, in print, in its Discussion.

Evidence (PMID 40882022, full text, PMC12616249): "Because IL1-driven inflammatory signaling initiates metastasis progression and metastasis most often arises after primary tumor resection, the inclusion of anakinra in the adjuvant setting is reasonable but requires further study in orthotopic models combined with standard-of-care chemotherapy. Anakinra is FDA-approved and routinely used in children with inflammatory disorders. The use of anakinra in the adjuvant setting is attractive given the current agents used, such as receptor tyrosine kinase inhibitors, such as cabozantinib, which cause wound healing issues following primary tumor resection." The same paper also states that it "does not address when IL1 inhibition would be of most clinical benefit."

Suggested replacement: "**Hypothesis 1 is partly published, partly ours.** The authors of PMID 40882022 write that 'the inclusion of anakinra in the adjuvant setting is reasonable but requires further study', while noting their work 'does not address when IL1 inhibition would be of most clinical benefit'; what we add is the link to the dog trial's failure and its correlative cytokine data. That trial's plasma cytokines did not separate dogs who relapsed from those who did not, so this remains a lead to check, not a conclusion."

(The same wording should be corrected in `reports/Ranked leads and research partners.md` lead 1, which also labels PMID 40882022 "paper, abstract only" and calls the idea "our inference".)

### 2. OVERSTATEMENT — the one large randomized test of adjuvant IL-1 blockade after cancer surgery was negative, and the report never mentions it

File: §2 and §5 hypothesis 1.

Quote: "Three separate findings — the dog trial's failure, the lung cytokine circuit and the absence of any cytokine-blockade trial — point at the same unperformed experiment."

Problem: the experiment has been performed in another cancer, and it failed. CANOPY-A randomized 1,382 patients with completely resected non-small-cell lung cancer to adjuvant canakinumab (IL-1β antibody) or placebo after cisplatin-based chemotherapy and missed its primary endpoint. The report names canakinumab as an available drug for hypothesis 1 four times without this. PMID 40882022 itself cites CANOPY-A. A reader — including a parent — currently sees an untested idea with approved drugs and no discouraging precedent.

Evidence (PMID 37788412, J Clin Oncol 2024, abstract): "This study did not meet its primary end point. Median DFS was 35.0 months (canakinumab arm) and 29.7 months (placebo arm; hazard ratio, 0.94; 95% CI, 0.78 to 1.14; one-sided P = .258)." `grep -ri "canopy\|canakinumab" ` over the repo shows CANOPY-A appears nowhere in it.

Suggested replacement (add to hypothesis 1's evidence cell and to §2): "Against it: adjuvant IL-1beta blockade has been tried in another cancer and failed. CANOPY-A randomized 1,382 patients after complete resection of non-small-cell lung cancer to canakinumab or placebo and missed its primary endpoint (disease-free survival HR 0.94, 95% CI 0.78–1.14) (paper, abstract only; PMID 37788412)."

### 3. OVERSTATEMENT — the only published mouse efficacy result for the lead drug needed a dose ten times higher than the one that failed, and the report does not say so

File: §1 item 1 and §5 hypothesis 1.

Quotes: "disrupting IL-1 signalling genetically or with a drug 'significantly reduced metastatic progression' (… paper, abstract only; the abstract gives no effect size)" and, in hypothesis 1, "**anakinra, canakinumab** — approved, paediatric safety record, no osteosarcoma trial".

Problem: the full text (open access) gives the effect and a serious caveat the report omits. The drug used was anakinra, which is what the project proposes; a conventional mouse dose did not work, and only a 10-fold higher dose did. For a report whose top lead is a dog or human adjuvant anakinra study, that dose-translation problem is material.

Evidence (PMID 40882022, full text): "Our initial attempts to utilize dosing strategies based on published studies that have utilized anakinra in mouse inflammatory models were not successful at preventing metastasis (25 mg/kg BID …) nor at inhibiting IL1 signaling in the lung … so we proceeded to treat mice with high-dose anakinra (250 mg/kg twice a day). Two days after tail vein injection, mice began treatment … High-dose anakinra significantly decreased the number of lesions as well as the overall metastasis burden within the lung in a dose-dependent fashion … we repeated the anakinra study using the F420 experimental metastasis model. Similar to OS-17, high-dose anakinra significantly disrupted F420 lung metastasis."

Suggested replacement for §1 item 1: "disrupting IL-1 signalling, either by knocking out its receptor in the tumour cells or with the approved drug anakinra, reduced lung metastasis in an experimental metastasis model and in an immunocompetent model — but only at 250 mg/kg twice daily; 25 mg/kg twice daily, the usual mouse dose, did nothing (paper, full text; [PMID 40882022])." Add to hypothesis 1: "the only published drug result used a mouse dose far above the usual one, so the dose a dog or a child would need is unknown."

### 4. ERROR — a hazard ratio is attributed to the wrong patient group

File: §3, and repeated in the change log.

Quote: "bilateral disease worse in primary metastatic osteosarcoma (HR 1.56, 1.27–1.93; not significant in post-relapse disease)"; change log: "the bilateral-disease hazard ratio applies to primary metastatic disease".

Problem: in PMID 42036655 the abbreviation PMOS means post-metastasectomy overall survival, not primary metastatic osteosarcoma. The 1.56 applies to survival after metastasectomy, in the same patients.

Evidence (PMID 42036655, abstract): "Outcomes included post-relapse survival (PRS) and post-metastasectomy overall survival (PMOS). … Bilateral pulmonary metastases were associated with inferior PMOS (HR = 1.56, 95% CI: 1.27–1.93), whereas the association with PRS did not reach statistical significance (HR = 1.37, 95% CI: 0.92–2.04)."

Suggested replacement: "bilateral disease worse for survival after metastasectomy (HR 1.56, 1.27–1.93), with no clear effect on post-relapse survival (HR 1.37, 0.92–2.04)".

### 5. INCONSISTENCY — the section claims to list every such trial, and the project's own trial file holds some it does not list

File: §2 heading.

Quote: "## 2. The clinic: every lung-directed and resected-metastasis trial we could find".

Problem: `data/lung_metastasis_trials.csv`, written by this report's own script, contains interventional osteosarcoma trials in exactly these settings that neither table lists. The closest match, NCT03742193, is a trial of apatinib plus second-line chemotherapy in **resectable pulmonary metastasis of osteosarcoma** with 12-month progression-free rate as its primary outcome (n = 43, status UNKNOWN, start 2019-08-11) — the same setting as NCT06114225, which the report does list. Also missing: NCT03932071 "Zoledronic Acid in Decrease the Lung Metastatic Rate of Osteosarcoma" (phase 4, n = 150, UNKNOWN) and NCT06492954 "Atezolizumab in Combination With Stereotactic Body Radiation Therapy (SBRT) and Surgery for Relapsed Osteosarcoma" (pulmonary recurrence, RECRUITING in the live record).

Evidence: script output listing the 73 lung-directed trials (all three appear); live API records for each; `grep -c "NCT03742193\|NCT03932071\|NCT06492954"` on the report returns 0.

Suggested replacement: change the heading to "## 2. The clinic: the lung-directed and resected-metastasis trials with results or a published design" and add one line after the first table: "Three further osteosarcoma trials in these settings are registered without results and are not tabulated: apatinib with chemotherapy before resection of lung metastases ([NCT03742193], status unknown), zoledronic acid to lower the lung-metastasis rate ([NCT03932071], status unknown) and atezolizumab with SBRT and surgery at pulmonary relapse ([NCT06492954]) (registry)."

### 6. MINOR — a cited mouse paper is credited with a primary-tumour result it does not report

File: §2, aerosol gemcitabine row.

Quote: "Preclinically, aerosol gemcitabine inhibited primary tumour and lung metastases in mice, and starting it 48 hours after amputation inhibited lung metastases **without impairing wound healing** ([PMID 29610563], mice, paper, abstract only)".

Problem: PMID 29610563 is only the post-amputation study; the limb carrying the primary tumour was amputated before treatment, so the paper reports no primary-tumour effect.

Evidence (PMID 29610563, abstract): "Mice were injected intratibially with OS cells. Amputation was performed when the tumor reached 1.5 cm. … Aerosol GCB or PBS was initiated 48 hours after amputation … Aerosol GCB inhibited the growth of the lung metastases but had no effect on the 3 phases of wound healing."

Suggested replacement: "Preclinically, aerosol gemcitabine started 48 hours after amputation inhibited lung metastases without impairing wound healing ([PMID 29610563], mice, paper, abstract only)".

### 7. MINOR — "43 evaluable" should be "43 eligible", and the same trial appears with two denominators

File: §2 (GM-CSF row, "43 evaluable of 49 enrolled"; resected-setting table, n = 43) and the benchmark paragraph (42 evaluable).

Problem: the trial paper says 43 **eligible** patients received treatment; the benchmark paper counts 42 **evaluable** patients in the same trial (AOST0221 = NCT00066365). A reader comparing the two numbers in the same section cannot tell why they differ.

Evidence: PMID 20576718: "Forty-three eligible patients received inhaled GM-CSF"; registry enrollment 49 (actual); PMID 27400942: "The 12-month EFS for the 42 evaluable patients enrolled in AOST0221 was 20% (95% CI, 10% to 34%)."

Suggested replacement: "43 eligible patients treated of 49 enrolled (the 12-month benchmark below counts the 42 evaluable)".

### 8. MINOR — the mistletoe pilot figure reads as a 7-year survival rate

File: §2, mistletoe row.

Quote: "Based on a pilot of **9** patients with 55% post-relapse event-free survival at a median 84 months".

Evidence (PMID 41789811, abstract): "This includes a pilot study showing 55% PREFS in 9 pediatric, adolescent and young adult (AYA) patients with a median follow-up of 84 months", where the paper defines PREFS-12 as 12-month post-relapse event-free survival.

Suggested replacement: "Based on a pilot of **9** patients: 55% post-relapse event-free survival, with a median follow-up of 84 months".

### 9. MINOR — the IL-8-receptor drugs are not approved or in late-stage trials

File: §1 Summary.

Quote: "Drugs that block IL-1, IL-6 and the IL-8 receptor are approved or in late-stage trials for arthritis and other conditions".

Problem: §4 describes SX-682, reparixin, ladarixin and navarixin accurately as "clinical"; none is approved, and none is in late-stage trials for arthritis. The summary reads as more drug readiness than exists.

Suggested replacement: "IL-1 and IL-6 blockers are approved for arthritis and other conditions, and IL-8-receptor blockers are in clinical trials".

### 10. MINOR — "abolished metastasis" is stronger than the source, and omits that one form blocked the primary tumour too

File: §1, ezrin paragraph.

Quote: "Locking ezrin either open or closed abolished metastasis".

Evidence (PMID 22147261, abstract): "cells expressing open, active Ezrin could form neither primary orthotopic tumors nor lung metastases. In contrast, cells expressing closed, inactive Ezrin were also deficient in metastasis but were unaffected in their capacity for primary tumor growth."

Suggested replacement: "Cells locked open formed neither primary tumours nor lung metastases; cells locked closed were deficient in metastasis with normal primary growth".

### 11. MINOR — the K7M2 figure needs its denominator

File: §1, methodological finding.

Quote: "Lung metastases were present in 100% of mice within one week".

Evidence (PMID 29601385, abstract): "Intratibial injection of tumor cells led to intramedullary tumor formation in 93% of mice by 4 weeks and resulted in detectable pulmonary metastases in 100% of these mice as early as 1 week post-injection."

Suggested replacement: "Of the 93% of mice that formed a bone tumour, all had lung metastases within one week".

### 12. MINOR (stale record, not a wrong claim) — one "recruiting" row rests on a three-year-old registry entry

File: §2, resected-setting table, NCT06114225 row: "Recruiting, no results (registry)".

Evidence: live record — overall status RECRUITING, but last update posted 2023-11-02 and primary completion date 2026-09-15, now passed.

Suggested addition: "Recruiting, no results; the record has not been updated since November 2023 and its primary completion date has passed (registry)".

### 13. MINOR — a live-dog route to the proposed four-week readout may already exist, in a grant the report already cites

File: §5 hypotheses 1 and 7.

Quote: "it has only been measured at necropsy, so it would have to be shown to work in live dogs first".

Evidence: NIH RePORTER, R37 CA303990 (Colorado State, 2025-09-12 to 2030-08-31), the grant the report cites in hypothesis 4, states: "we will leverage bronchoalveolar lavage, a novel lung TME monitoring approach developed in our lab and uniquely employable in dogs". The statement about PMID 39526499 stays true, but the "would have to be shown" framing misses an existing programme.

Suggested addition: "the same Colorado State grant describes bronchoalveolar lavage as a lung-microenvironment readout already developed for living dogs, which is where to ask first (registry, R37 CA303990)".

### 14. MINOR — the pulmonary-suffusion programme is adults-only

File: §2, "Two delivery routes almost nobody discusses".

Problem: the report gives the aspirin trial's adult-only limit but not this one's, although osteosarcoma is mostly an adolescent disease and this is presented as the only programme aimed at lung minimal residual disease.

Evidence: NCT03965234 minimum age 18 years (standard ages ADULT, OLDER_ADULT); NCT02811523 takes 0–64 years.

Suggested addition: "NCT03965234 enrols adults 18 and over, so adolescents are not eligible; the in-vivo-perfusion study (NCT02811523) has no lower age limit."

## Checked and correct (brief list)

- Every "our calculation" number in the report reproduces exactly from the repo's own script and data (see Method). The limits section's description of the keyword method, the overlap warning and the GM-CSF worked example are all accurate; GM-CSF really does return 37 papers and 0 in vivo metastasis endpoints.
- Lung-niche biology: PMIDs 40882022, 30135299, 32079335, 34760697, 38302407, 38031171, 39526499, 41083282 all support the sentences built on them, including the "anti-IL-8 antibody reduced the effect" wording, the EFEMP1 depletion result, and the canine niche comparison (10 pre-metastatic vs 10 cancer-free dogs, CD11d+ cells lower once metastases were established).
- K7M2 model numbers: 0.9% → 40.3% burden, 36.4 vs 49.3 foci (p=0.18), 48.9% vs 40.9% after 30-minute amputation (p=0.819), and the quoted conclusion — all exact (PMID 29601385).
- Preprints: PMID 41648517 ("a more faithful model", more intense ECM signalling, FN1–integrin/syndecan) and PMID 42856637 (ERK-high cells at the tumour–lung interface, lysis-amplified FGFR–ERK, fexagratinib or pazopanib improving the MCL1 inhibitor ex vivo and in vivo) are quoted correctly and labelled as preprints.
- Clinical table: GM-CSF 3-year EFS 7.8% / OS 35.4% and the quoted conclusion; inhaled lipid cisplatin 19 patients, 11 bulky all progressing before cycle 7, 1 sustained PR and 2 stable-then-surgery; saracatinib 38 randomized / 37 analysed, 19.4 vs 8.6 months, p=0.47, "no apparent impact" on OS, DSMB termination wording verbatim from the registry, March 2009–December 2017; dinutuximab 11/39 (28%) against the pre-specified 16/39 (PMID 35809374, exact); denosumab cohort 2 10/38 (26%) from the registry results module (denominator 38, two excluded as ineligible); canine HER2 vaccine 118 dogs with no significant DFI or OS difference and the correct reading of the repeat-dose cytokine finding; inhaled IL-15 phase 1 (21 dogs, 18 evaluable, MTD 50 µg twice daily, 39% clinical benefit) and the doxorubicin combination (10 dogs, 8 evaluable, 30%/10%); BIO-11006 withdrawal reason verbatim.
- Benchmarks: AOST0221 20% (95% CI 10–34%) in 42 evaluable patients (PMID 27400942, exact); Chou et al. medRxiv — 99 patients, 12-month EFS 22% (15–31%), 14% to 29% across three trials, worse if relapse within two years, and the quoted conclusion that smaller effects "will require randomization" (Europe PMC PPR1369655, exact).
- Detection section: surveillance RCT numbers and both hazard ratios, including the correct statement that six-monthly was **not** shown non-inferior, and "almost 90% of local recurrences were identified by patients themselves"; 69 patients / 1,279 images / 9 relapses / PPV 0.5 / "abnormal findings … rarely represent relapse"; ctDNA phase 2 (18 patients, all with CTCs, 10 with ctDNA, all 8 MYC-amplified progressing, PFS-4 28%, 13–59%); 5-hmC sensitivity 65% / specificity 64% with the 262-gene signature; the 2026 review's quotes verbatim.
- Surgery section: metastasectomy HR 0.29 (0.18–0.46), complete resection HR 0.21 (0.12–0.38), VATS HR 1.69 (1.01–2.82); level IV framing of PMID 38375639; 463 patients with 34.0% / 29.7% survival and 42 of 138 (30.4%); the 159-patient series (229 procedures, 79 months' follow-up, 41.1% vs 0.0%, HR 0.22, p<0.001, 43.4% vs 6.8% occult lesions p=0.004 with no survival difference, 2–3 month window).
- SBRT: 24 patients / 71 lesions / 12-month local failure 13.6% (6.6–23.2) / no acute grade ≥3 / 17% parenchymal; 7 patients / 34 courses / 29% pulmonary or mediastinal / 88% local control / all four failures at BED ≤48 Gy / distant PFS 2.4 months; NCT02581384 terminated after 5 patients.
- Platelet axis: tissue factor in 73.6% of 53 biopsies with the knockdown and antibody results; LPAR1 knockout and oral ONO-7300243; humanized anti-podoplanin AP201 "without significant adverse events" via PDGFR — all three abstracts match.
- Hypothesis 4's defactinib result verified in the **full text** of PMID 37013056: 143B cells overexpressing LOX injected into the tibia of NOD/SCID mice, 6 per arm, oral defactinib (VS-6063) 50 µg/kg twice daily for 3 weeks from one week after injection, "two of six mice (33%) in the treatment group developed microscopic lung metastatic nodules, while all six mice from the control group (100%) developed lung metastases … P = 0.03" (Fisher's exact), with no significant primary-tumour weight difference (P = 0.108). The report's "unusually low" flag on the dose is right to be there.
- The FAK and DKK1 evidence behind SUMMARY.md item 4 ("blocking either reduced lung metastasis in small mouse studies") is supported: for FAK by PMID 37013056 above; for DKK1 chiefly by PMID 39805917 (DkkMo "inhibited metastases" in a PDX model) with PMID 27049730 (BHQ880) and PMID 39781890 (WAY262611) as the brief describes, and the brief's caveats (two laboratories, one shared model, the antibody result significant only after exclusions) are fair. One addition for whoever audits the brief: PMID 39805917 carries an erratum (Sci Rep 2025 Mar 4;15(1):7638) that the brief does not mention.
- Trial statuses, all re-verified live today: NCT01590069 ACTIVE_NOT_RECRUITING, start June 2012, completion April 2029, no results; NCT01650090 completed November 2018, 28 enrolled, no results posted; NCT03093909 recruiting since November 2017; NCT02811523 recruiting since February 2016; NCT03965234 recruiting since July 2020, 99 planned; NCT04974008 ACTIVE_NOT_RECRUITING with no posted results; NCT05726383 recruiting since May 2024, 32 planned; NCT05235165 recruiting since April 2022, completion March 2031, 62, thoracic EFS primary; NCT06526897 not yet recruiting, 1,582, overall survival primary, completion 2032, and its official title does say "Phase III"; NCT04751409 227 patients with Fear of Cancer Recurrence as primary outcome; NCT03244020 enrolling by invitation since February 2018, 2,868 planned, completion July 2028, VTE primary, adults only, with a genuine primary-bone-tumour stratum (Cohort B / "ASA for Primary Bone Tumor" arms); NCT07871864 FOSTER randomized, 530, recruiting since 2026-10-07; NCT04183062 and NCT03612466 withdrawn with 0 enrolled.
- "Is there an osteosarcoma surveillance trial? None found." still holds: today's registry search returns only a mifamurtide drug-safety surveillance study (NCT01194284) and unrelated observational work, no imaging-surveillance trial.
- Lead cross-references are right under the current ranking: IL-1/IL-6 = lead 1, FAK/DKK1 dog study = lead 4, ctDNA = lead 8 (`reports/Ranked leads and research partners.md` lines 35–43).
- Wording rules: no AI model or company named, no "not a scientist", nothing said about John; "frontier AI models" is not used in this file but nothing conflicts with it.
- Newer in-house work does not contradict the report. Engine cycle 13 (pet-dog tumour RNA, 59 dogs) found the inflammation score inconclusive (HR 1.24, 0.93–1.66) and DKK1 refuted as a prognostic marker, and says itself that tumour RNA before treatment does not measure inflammation after surgery; engine cycle 2 found CXCR4 inconclusive in human lung metastases, which the lung report does not claim either way. Adding one line to hypothesis 1 pointing at cycle 13 would be a courtesy to the reader, but nothing here is wrong.

## Verdict per file

`reports/Stopping lung metastasis in osteosarcoma.md`: **clean after fixes 1, 2, 3, 4, 5** (findings 6–14 are small accuracy and framing corrections worth making in the same pass). The report's arithmetic and its registry work are in excellent shape — every recomputable number and every trial status checked out. The weakness is all in one place: the evidence for its own top lead. The paper it rests on is open access, says more than the report reports, proposes the adjuvant trial the report calls unproposed, needed a 10-fold higher drug dose than the one that failed, and cites a 1,382-patient randomized trial of adjuvant IL-1beta blockade in another cancer that missed its endpoint and appears nowhere in this repository.

## Appendix M4: fixer report

### Fixes applied from audit record a4

File edited: `/home/user/for_johnny/reports/Stopping lung metastasis in osteosarcoma.md` (only this file).
Verification done independently before editing: full text of PMID 40882022 re-fetched via Europe PMC REST (PMC12616249); abstracts of PMIDs 37788412, 42036655, 29610563, 20576718, 27400942, 41789811, 22147261, 29601385 via PubMed E-utilities; live ClinicalTrials.gov API v2 records for NCT03742193, NCT03932071, NCT06492954, NCT06114225, NCT03965234, NCT02811523; NIH RePORTER for R37 CA303990 (Colorado State University, 2025-09-12 to 2030-08-31). Every finding below was confirmed at source.

#### Applied

1. **Finding 1** — §6 Limits: "Hypothesis 1 is our inference, not anyone's published claim" replaced by "Hypothesis 1 is partly published, partly ours", quoting the source paper's own proposal ("the inclusion of anakinra in the adjuvant setting is reasonable but requires further study") and its own limit ("does not address when IL1 inhibition would be of most clinical benefit"), keeping the dog-trial cytokine caveat and adding the CANOPY-A counter-evidence.
2. **Finding 2** — CANOPY-A added in four places: the Summary, the §2 hypothesis paragraph (1,382 patients, DFS 35.0 vs 29.7 months, HR 0.94, 95% CI 0.78–1.14, one-sided p=0.258, PMID 37788412), hypothesis 1's evidence cell ("Against it"), and the §4 IL-1 row. Each mention states the limit the source paper itself notes: canakinumab neutralizes IL-1beta, while the osteosarcoma circuit runs on lung-derived IL-1alpha.
3. **Finding 3** — §1 item 1 now reports what the full text shows: IL-1 receptor knockout or anakinra reduced lesion number and metastatic burden in a tail-vein model and again in an immunocompetent model, but only at 250 mg/kg twice daily; 25 mg/kg twice daily (the dose from published mouse inflammation studies) neither prevented metastasis nor switched off lung IL-1 signalling. Label changed to "paper, full text". Hypothesis 1's drug cell now says the dose a dog or a child would need is unknown and that canakinumab is probably the wrong drug.
4. **Finding 4** — §3: "bilateral disease worse in primary metastatic osteosarcoma (HR 1.56, 1.27–1.93; not significant in post-relapse disease)" → "bilateral disease worse for survival after metastasectomy (HR 1.56, 1.27–1.93), with no clear effect on post-relapse survival (HR 1.37, 0.92–2.04)". PMOS = post-metastasectomy overall survival, confirmed in the abstract.
5. **Finding 5** — §2 heading changed to "the lung-directed and resected-metastasis trials with results or a published design"; a note after the resected-setting table names the three untabulated registered trials (NCT03742193, NCT03932071, NCT06492954) with their planned size, status and last update. No other file links to the old heading text.
6. **Finding 6** — aerosol gemcitabine row: the primary-tumour claim removed; now "started 48 hours after amputation inhibited the growth of lung metastases without impairing wound healing".
7. **Finding 7** — GM-CSF row: "43 evaluable of 49 enrolled" → "43 eligible patients treated of 49 enrolled (the 12-month benchmark below counts the 42 evaluable)".
8. **Finding 8** — mistletoe row: "55% post-relapse event-free survival at a median 84 months" → "55% post-relapse event-free survival, with a median follow-up of 84 months".
9. **Finding 9** — Summary: "Drugs that block IL-1, IL-6 and the IL-8 receptor are approved or in late-stage trials for arthritis" → "IL-1 and IL-6 blockers are approved for arthritis and other conditions, IL-8-receptor blockers are in clinical trials".
10. **Finding 10** — ezrin paragraph: "Locking ezrin either open or closed abolished metastasis" → cells locked open formed neither primary tumours nor lung metastases; cells locked closed were deficient in metastasis with primary growth unaffected.
11. **Finding 11** — K7M2: "Lung metastases were present in 100% of mice within one week" → "Of the 93% of mice that formed a bone tumour, all had detectable lung metastases within one week".
12. **Finding 12** — NCT06114225 row now notes the record has not been updated since November 2023 and its primary completion date (September 2026) has passed.
13. **Finding 13** — bronchoalveolar lavage added to hypothesis 1's and hypothesis 7's cheapest-test cells, quoting R37 CA303990's "uniquely employable in dogs", without removing the true statement that the necropsy macrophage count has not been shown to work in living dogs.
14. **Finding 14** — §2 delivery-routes paragraph now states that the suffusion trial (NCT03965234) enrols adults 18 and over so adolescents are not eligible, and that the in-vivo-perfusion trial (NCT02811523) has no lower age limit.
15. **Consequential fix not in the record** — the Limits full-text note said two later additions carry full-text labels; it now names three, including the IL-1 paper read in full on December 2. The Summary's circuit sentence label was split accordingly ("paper, full text for the IL-1 step; paper, abstract only for the IL-6/IL-8 step") so it no longer contradicts §1.
16. **Change log** — one entry added, dated December 2, 2026, oldest-first to match the file, citing `research_notes/Audit/audit_M_legacy_reports_2026-12-02.md`, and correcting the November 14 entry's own wrong description of the bilateral hazard ratio.

#### Not applied

- **The record's "courtesy" suggestion** (end of the "Checked and correct" list) to add a line to hypothesis 1 pointing at engine cycle 13. Not applied: the record itself says nothing is wrong, hypothesis 1's row is already the longest in the table, and `reports/Ranked leads and research partners.md` lead 1 already carries that cycle-13 result under "Later result (no score changed)". Adding it here would duplicate, not inform.
- **The record's note that PMID 39805917 carries an erratum** is addressed to whoever audits `briefs/Brief - pet dog trial of FAK or DKK1 blockade.md`; that paper is not cited in this report, so there is nothing to change here.
- **The OST-HER2 press figures** (72.7% vs 45.8%) were left exactly as they are, labelled "(press release only)". The record could not reach the cited page and neither could I; the existing label is the honest one.

#### Cross-file edits

### 1. `/home/user/for_johnny/SUMMARY.md` — item 3

Reason: item 3 is the project's own statement of this hypothesis and currently gives only supporting evidence. The one large randomized test of the same approach in another cancer was negative, and a family reading the summary should see it there, not only in the report. SUMMARY.md uses no Greek letters anywhere, so the replacement spells the subtype out.

Exact current text (line 29):

```
   - Approved IL-1 and IL-6 blockers have no registered efficacy trial in osteosarcoma on ClinicalTrials.gov.
```

Exact replacement:

```
   - Approved IL-1 and IL-6 blockers have no registered efficacy trial in osteosarcoma on ClinicalTrials.gov.
   - Against the idea: a large trial of IL-1 beta blockade after surgery for lung cancer, in 1,382 patients, did not improve disease-free survival. The drug used there blocks IL-1 beta, not the IL-1 alpha that starts the osteosarcoma circuit, so it is not a direct test — but it is the biggest adjuvant test of this idea that has been run.
```

### 2. `/home/user/for_johnny/reports/Ranked leads and research partners.md` — lead 1, the labelling issue

Reason: PMID 40882022 is labelled "paper, abstract only" in lead 1, but its full text was read on December 2 (Europe PMC, PMC12616249), and it says more than the abstract: it proposes adjuvant anakinra itself, and its mouse result needed 250 mg/kg twice daily after 25 mg/kg twice daily failed. Two separate replacements in the same lead.

Exact current text (line 62):

```
- Lung tissue releases IL-1α, which drives osteosarcoma cells to make IL-6 and IL-8 and colonize the lung. Blocking IL-1, or IL-6 together with IL-8, reduced lung metastasis in mice (paper, abstract only; PMIDs 40882022, 30135299).
```

Exact replacement:

```
- Lung tissue releases IL-1α, which drives osteosarcoma cells to make IL-6 and IL-8 and colonize the lung. Blocking IL-1, or IL-6 together with IL-8, reduced lung metastasis in mice (paper, full text for PMID 40882022; paper, abstract only for PMID 30135299). The IL-1 result needed anakinra at 250 mg/kg twice daily in mice; 25 mg/kg twice daily, the dose from published mouse inflammation studies, did not work, so the dose a dog or a child would need is unknown.
```

Exact current text (line 64):

```
- That suggests the weeks after surgery may be the time to *block* inflammation, not stimulate it. This is our inference, not the trial authors' conclusion.
```

Exact replacement:

```
- That suggests the weeks after surgery may be the time to *block* inflammation, not stimulate it. The idea is partly published: the authors of PMID 40882022 write that "the inclusion of anakinra in the adjuvant setting is reasonable but requires further study", while saying their work "does not address when IL1 inhibition would be of most clinical benefit" (paper, full text). What this project adds is the link to the canine trial, which is our inference, not that trial's conclusion.
- Against the lead: adjuvant IL-1β blockade after cancer surgery has been tested in another disease and failed. CANOPY-A randomized 1,382 patients to canakinumab or placebo after complete resection of non-small-cell lung cancer and missed its primary endpoint (disease-free survival HR 0.94, 95% CI 0.78–1.14; paper, abstract only; PMID 37788412). Canakinumab blocks IL-1β, not the IL-1α that starts this circuit, so it is not a direct test — but it is the largest adjuvant test of IL-1 blockade after cancer surgery that has been run. Anakinra, which blocks the receptor and so both forms, is the drug this lead means.
```

---

## Appendix M5: audit record

### Legacy audit: reports/Why kinase-inhibitor pills work in osteosarcoma.md; briefs/Brief - pet dog trial of FAK or DKK1 blockade.md

Auditor: a5. Audit date: 2 December 2026. Repo read only. Scripts were run only in a scratch copy (`scratchpad/legacy_audit/work_a5/`).

## Method

**Recomputed from repo data (scratch copy)**
- Ran `tools/pool_relapse_benchmarks.py`. It reproduces every pooled figure behind SUMMARY item 2 and docs/index.html:
  - VEGFR2 pill alone: 52.5% (4 arms, 145 patients).
  - With CABONE's crude 6-month primary endpoint substituted: 41.4%.
  - All arms without a VEGFR2 pill or IE: 14.2% (8 arms, 271 patients).
  - IE alone: 56.1% (69 patients; arms 41.6% and 66.0%, hence "42–66%").
  - Pill + ADVL1622: 49.6% (174 patients).
- Re-summed the copy-number report's trial table that gives "about 309":
  - 22 + 26 + 40 + 53 + 45 + 29 + 31 + 42 = 288 patients on the pill by randomization or enrolment.
  - Plus 21 placebo crossovers (SARC024 11, REGOBONE 10) = 309.
  - Pill alone 174, with IE 135.
- Recounted FAK (PTK2) and DKK1 papers since 2010 from `data/osteosarcoma_paper_tags.csv`:
  - PTK2: 95 non-review papers, 1 retracted (PMID 31122179).
  - DKK1: 28 non-review papers, 2 retracted (PMIDs 35635031 and 36944905).
- Checked 603 interventional trials in `data/osteosarcoma_trials.csv` and 1,487 genes in `data/osteosarcoma_gene_evidence.csv`.

**Sources fetched**
- **PubMed abstracts (E-utilities):** 31013172, 30477937, 32078813, 30559126, 21527590, 34562750, 35692789, 41290609, 34580111, 37812025, 41199591, 25498219, 24861215, 31175097, 37013056, 28846700, 27049730, 39805917, 33753454, 32165755, 23845472, 39280613, 39781890, 28406574, 42520958.
- **PMC full texts (efetch):**
  - PMC8763616 (CABONE);
  - PMC11581622 (OLIE);
  - PMC12647724 (OAIE);
  - PMC7223462 (APFAO);
  - PMC5573209 (pFAK);
  - PMC5008272 (BHQ880);
  - PMC12048250 (WAY262611, the published paper; full text now in PMC).
- **ClinicalTrials.gov API v2:** NCT05691478, NCT06341712, NCT07871864, NCT04055220, NCT04351308, NCT04803877, NCT05019703, NCT05182164, NCT06156410, NCT03900793, NCT07619950, NCT02867592, NCT00464620, NCT01154816, NCT02048371, NCT04154189, NCT02432274, NCT02243605. I also searched for osteosarcoma trials of defactinib, DKN-01 and sirexatamab; there were 0 hits.
- **NIH RePORTER API:** R37 CA303990, R21 CA286523, R01 CA262802, U01 CA281905, U01 CA272268 (all fiscal years, with abstracts).
- **PubMed searches for canine work:**
  - FAK or defactinib in dog osteosarcoma: 1 hit (PMID 27045198, cell lines only).
  - DKK1 or DKN-01 in dogs: 7 hits, none in dog osteosarcoma.
  - Defactinib in dogs: 1 hit, about kidney disease.
- **Web searches:** the Colorado State defactinib listing, the Texas A&M cDkkMo programme, and the Break Through Cancer TeamLab.

**Could not check**
- **Colorado State Flint Animal Cancer Center listing** (csuanimalcancercenter.org/focal-adhesion-kinase-fak-inhibition/). The host is blocked from this workspace, so I confirmed only that the page exists. A search-engine snippet describes:
  - dogs with metastatic osteosarcoma;
  - oral losartan, defactinib and toceranib (Palladia);
  - blood sampling for 8 hours after the first defactinib dose.

  I could not see enrolment status or any results.
- **Cures Within Reach page:** blocked.
- **SARC024 full text** (PMC7799443): free on PMC but not in the open-access XML subset, and the PMC HTML page was bot-blocked.
- **Chen 2023 defactinib paper** (PMC10066266): PMC efetch returned front matter only, so "2 of 6 against 6 of 6" and "50 μg/kg" were not re-verified by me. The abstract does confirm that FAK inhibition reduced LOX-mediated metastasis.
- **Also not re-checked:** NCCN and ESMO wording, drug prices, Sayles 2019 and preclinical mechanism papers.

## Findings

### Kinase-inhibitor report

**1. STALE — Kinase report (line 196; also lines 208, 221 and 247, and Next steps 2).**
- **Quotes:**
  - "**Suspended.** Reason given: "Extend the observation period for current patients" (updated 27 October 2026)";
  - "The main US front-line trial is paused";
  - "and AOST2032 if it restarts".
- **Problem:** the registry now lists COG AOST2032 as recruiting.
- **Evidence:** ClinicalTrials.gov API for NCT05691478, fetched 2 December 2026:
  - overallStatus RECRUITING, statusVerifiedDate 2026-11, lastUpdatePostDate 2026-11-25, no whyStopped;
  - only 3 of 205 sites are listed RECRUITING (Indianapolis, Williamsville NY, Providence); 201 are still marked SUSPENDED, and 1 is active, not recruiting;
  - the feasibility arm is still "CLOSED TO ACCRUAL 05/09/2025".
- **Elsewhere:** the same stale status appears in:
  - `reports/Osteosarcoma clinical trials landscape.md` (line 41);
  - `AUDIT_GUIDE.md` (line 28);
  - `data/osteosarcoma_trials.csv`, `data/osteosarcoma_trials_flags.csv` and `data/lung_metastasis_trials.csv`;
  - `research_notes/Kinase inhibitors/notes.md`.
- **Suggested replacement (table cell):** "**Recruiting again** (registry update posted 25 November 2026), after a pause in October 2026 "to extend the observation period for current patients". On 2 December 2026, 3 of 205 listed sites were recruiting and the rest were still marked suspended. The dose-finding part closed in May 2025."
- **Suggested replacement (bullet at line 208):** "The main US front-line trial was paused in October–November 2026 and is only now reopening, and an industry maintenance trial could not recruit."
- **Lines 221 and 247 and Next steps 2:** drop "if it restarts"; ask COG what changed when it reopened.

**2. ERROR (small) — Kinase report line 225; SUMMARY.md item 2; Copy-number report line 127.**
- **Quote:** "Together these trials treated about 309 osteosarcoma patients with a pill (our calculation, copy-number report)."
- **Problem:** the count adds placebo crossovers for SARC024 and REGOBONE but misses OLIE's crossovers.
- **Evidence:**
  - OLIE full text (PMC11581622): "Fourteen patients (34.1%) had crossed over from the IE arm to receive LEN-IE".
  - The copy-number table lists OLIE crossovers as "—".
  - Counting OLIE's 14 gives about 323.
  - If REGOBONE is also counted by the 29 patients who actually received regorafenib, not the 26 efficacy-evaluable (PMID 30477937 abstract: safety population 29), the total is about 326.
- **Impact:** it does not change any conclusion; the power is only higher.
- **Suggested replacement:** "Together these trials gave a pill to about 320 osteosarcoma patients, counting placebo or chemotherapy patients who later crossed over to the pill (our calculation, copy-number report)." The SUMMARY wording would change the same way ("about 320").

**3. MINOR (omission) — Kinase report line 108, "Survival" section.**
- **Quote:** "**SARC024 and REGOBONE** let placebo patients switch to the drug on progression… Crossover hides any survival effect." The OLIE bullet then reads: "The authors note that more patients in the IE arm went on to surgery or later treatment."
- **Problem:** OLIE also allowed crossover, and its authors name crossover as a reason the survival results are hard to interpret. The report presents OLIE's HR 1.28 without this. Readers could take the HR as a sign that the pill shortens life.
- **Evidence:** PMC11581622:
  - "Patients randomized to IE could cross over to receive lenvatinib upon disease progression";
  - 14 of 41 crossed over;
  - "OS results were difficult to interpret due to the greater proportion of patients in the IE arm who underwent surgery or received subsequent anticancer therapy and crossed over from the IE arm."
- **Suggested replacement (OLIE bullet, last sentence):** "The authors note that more patients in the IE arm went on to surgery or later treatment, and 14 of 41 (34%) crossed over to lenvatinib, which makes survival hard to interpret (paper, full text)."

**4. INCONSISTENCY — Kinase report section 6, "Record MYC status as well".**
- **Quote:** "In 105 children and young adults, MYC amplification (more than 7 copies, 16% of patients) went with 3-year overall survival of 27% against 74% (adjusted HR 3.4)…"
- **Problem:** newer project results bear on this and are not mentioned:
  - `reports/Do the leads predict survival.md` (22 November) found no MYC effect in TARGET-OS: 26 of 79 amplified, 5-year OS 60% against 61%, HR 1.18 (0.54–2.56). It notes that the published HR of 3.4 lies outside its range.
  - Engine cycle 15 (26 November) found MYC RNA modestly linked to poor chemotherapy response (OR 1.58, 1.05–2.40). It would not survive correction for three tests.
- **Effect:** the paragraph's reasoning (record MYC as a covariate) still holds, but the survival claim reads as settled.
- **Suggested addition after the PMID 41199591 sentence:** "In our own test in 79 TARGET-OS patients, MYC amplification made no visible difference to survival (HR 1.18, 0.54–2.56; `reports/Do the leads predict survival.md`), so its prognostic weight is uncertain."

**5. OVERSTATEMENT — Kinase report line 48.**
- **Quote:** "So VEGFR2-blocking pills clearly beat other single agents, but in combination with IE they must be judged against IE, not against 12%."
- **Problem:** the comparison with other single agents is across trials (different eras, endpoints and patients). The only randomized single-agent evidence is against placebo (SARC024, REGOBONE). "Clearly beat" reads as a head-to-head result.
- **Evidence:** the pooled table mixes Kaplan–Meier estimates, crude counts, 18-week rates and disease-control endpoints. The pooled report itself calls it "approximate".
- **Suggested replacement:** "So VEGFR2-blocking pills sit well above other single agents across trials, and beat placebo in two randomized trials; in combination with IE they must be judged against IE's 42–66%, not against the 12–14% of other single agents." This also fixes finding 7.

**6. MINOR (possible misreading) — Kinase report lines 53 and 110, and the table at line 35.**
- **Quote:** "**OAIE.** Survival favoured IE alone (HR 1.48, 0.76–2.89) (paper, full text)."
- **Problem:** the difference was not statistically significant (nominal P = 0.25). A parent could read "favoured IE alone" as evidence that the pill is harmful. The OLIE bullet, by contrast, says "no difference".
- **Evidence:** PMC12647724: "HR, 1.48; 95% CI: 0.76, 2.89; nominal P = 0.2493"; 12-month OS was 70.3% against 82.2%.
- **Suggested replacement:** "**OAIE.** Survival was numerically longer with IE alone (HR 1.48, 0.76–2.89; not statistically significant) (paper, full text)."

**7. INCONSISTENCY — Kinase report line 48.**
- **Quote:** "…they must be judged against IE, not against 12%."
- **Problem:** the report never introduces a 12% figure; the sentence before it gives 14.2%. The 12% is the Lagmay 2016 benchmark, defined only in the pooled report.
- **Fix:** see the replacement in finding 5.

**8. MINOR — SUMMARY.md item 2, docs/index.html line 170, and kinase report line 48.**
- **Quotes:**
  - SUMMARY.md: "keep roughly 40–50% of patients free of progression at four months";
  - docs/index.html: "keep 40 to 50% of patients free of progression at four months".
- **Problem:** the lower bound (41.4%) puts CABONE's crude 6-month rate (33%) into a 4-month pool. Every actual 4-month figure gives about 52.5%, or about 54% if ITCC-050's own Kaplan–Meier 4-month value (37.8%; OLIE paper, PMC11581622) is used instead of its 29% crude count. The headline errs low, which is conservative and not harmful, but it is not strictly a four-month figure.
- **Evidence:**
  - Scratch run of `tools/pool_relapse_benchmarks.py`: 52.5% (44–61), and 41.4% with the 6-month substitute.
  - Hand recomputation: (35×46 + 37×56.76 + 31×37.8 + 42×71.4)/145 = 54.4%.
- **Suggested replacement (SUMMARY):** "keep about half of patients (roughly 40–55%, depending on how the cabozantinib trial is counted) free of progression at four months". Alternatively keep "40–50%" and add "(the lower figure uses one trial's 6-month result)".

**9. MINOR — SUMMARY.md item 2 and docs/index.html.**
- **Quote:** "against about 14% for other single drugs".
- **Problem:** the 271-patient pool is "arms without a VEGFR2 pill or IE". Not all are single drugs: it includes gemcitabine + nab-paclitaxel, olaparib + ceralasertib, and the COG 7-trial pool. Its endpoints are also mixed (disease control, clinical benefit, 18-week rate).
- **Evidence:** the scratch run lists the 8 arms.
- **Suggested replacement:** "against about 14% for other drugs given without ifosfamide–etoposide chemotherapy".

**10. MINOR (label/limits) — Kinase report line 100, the table at line 26, and line 108.**
- **Quotes:**
  - "We could not read the subgroup analyses of SARC024 or REGOBONE (no open full text)";
  - "10 of 20 and 10 of 12 did (paper, abstract only…)".
- **Problem:**
  - SARC024 is free to read on PMC (PMC7799443): pmc-status-released yes, embargo no, has PDF. It is not in the open-access XML subset.
  - The SARC024 abstract says only "Ten patients receiving placebo crossed over"; the 20 is derived.
  - REGOBONE randomized 14 to placebo (12 evaluable), so "10 of 12" uses the efficacy denominator.
- **Suggested replacement (line 100):** "We have not yet read the SARC024 full text (free on PMC, PMC7799443) or the REGOBONE full text for subgroup analyses."
- **Suggested replacement (line 108):** "10 placebo patients in each trial did (of 20 in SARC024 and 14 randomized to placebo in REGOBONE)".

**11. MINOR — Kinase report, table at line 63 and section 4.**
- **Quote:** "8p11 | FGFR1 | 18.5% of poor chemotherapy responders, none of the good responders (352 samples from 288 patients) (paper, abstract only)".
- **Problem:** the companion copy-number report read this paper in full (PMC4303166). It gives the overall frequency as 8.7% (24 of 275). Without that figure, "18.5%" can be read as the share of all patients.
- **Suggested replacement:** "8.7% overall (24 of 275), and 18.5% of poor chemotherapy responders against none of the good responders (paper, full text; PMID 24861215)".

**12. MINOR (consistency) — Kinase report Summary, line 7.**
- **Quote:** "…are the most consistently active drugs in relapsed osteosarcoma…"
- **Problem:** the claim is still defensible as being about consistency across trials. But the report never mentions the randomized phase 3 in which a B7-H3 antibody-drug conjugate beat chemotherapy in relapse (SUMMARY item 5; ARTEMIS-011, 5.5 against 1.4 months). A reader of this report alone gets an incomplete picture of what has worked in relapse.
- **Suggested addition (end of the Summary's second sentence):** "(a B7-H3 antibody-drug conjugate has since beaten chemotherapy in one randomized trial; see `reports/New surface targets for osteosarcoma.md`)".

### Dog brief

**13. ERROR — Dog brief line 75.**
- **Quote:** "Relapse chemotherapy (ifosfamide and etoposide) also does well over the first months, and the only randomized win in relapse so far is an antibody-drug conjugate against B7-H3 (ARTEMIS-011)."
- **Problem:** earlier randomized trials in relapse also met their primary endpoints:
  - SARC024 (regorafenib against placebo): "The study met its primary end point", PFS HR 0.42, P = .017 (PMID 31013172).
  - OAIE (apatinib + IE against IE): "The trial met its pre-specified primary endpoint", PFS HR 0.60, P = 0.040 (PMC12647724).
  - REGOBONE (regorafenib against placebo, non-comparative): 65% against 0% non-progression.

  The brief contradicts the kinase report it cites.
- **Suggested replacement:** "Relapse chemotherapy (ifosfamide and etoposide) also does well over the first months. In randomized trials in relapse, regorafenib (against placebo), apatinib added to chemotherapy, and a B7-H3 antibody-drug conjugate (against chemotherapy, ARTEMIS-011) delayed progression, but none has been shown to help patients live longer."

**14. OVERSTATEMENT — Dog brief line 27; also lines 49, 80–82 and 97.**
- **Quotes:**
  - "**DKK1** has more mouse evidence against metastasis, including in the implant-amputate-watch design a dog study would copy";
  - Line 49: WAY262611 "reduced metastasis in the antibody laboratory's own model (paper, abstract only…)".
- **Problem:** the proposed dog study gives the drug only *after* amputation. In every mouse study cited, the drug was given while the primary tumour was still in place:
  - BHQ880 started one week after implantation;
  - defactinib started one week after injection, with no amputation;
  - DkkMo was given in the PDX model before resection.

  The one test of post-amputation-only dosing (WAY262611 Cohort C) was not significant. The WAY262611 paper is now free in full on PMC, so the "abstract only" label and caveat are out of date.
- **Evidence:**
  - WAY262611: PMC12048250, the Mol Cancer Ther 2025 NIH author manuscript. Mean metastatic index 3.33 in controls; 1.00 with treatment before amputation (p = 0.005); 2.11 with treatment after amputation (p = 0.067). Figure legend: "reduces metastatic burden… when administered pre-amputation, but not when administered post-amputation". No effect on overall survival.
  - BHQ880: PMC5008272: "One week after implantation, mice w[ere treated]… limb was amputated… when the tumor reached… 1.5 cm".
- **Suggested replacement (line 27):** "**DKK1** has more mouse evidence against metastasis, from the implant-then-amputate design, but in those studies the drug was started before amputation. The one test of treatment begun only after amputation (WAY262611) did not reach significance (p = 0.067; paper, full text, PMC12048250)."
- **Other lines:**
  - Line 49 label → (paper, full text). Add: "only when given before amputation".
  - Line 97: drop 39781890 from the abstract-only caveat.
  - Caveats: add "No mouse study has shown that FAK or DKK1 blockade started after amputation reduces metastasis."

**15. STALE — Dog brief line 74 (and change log line 118).**
- **Quote:** "NIH funds osteosarcoma work on both targets: … DKK-1 at Albert Einstein College of Medicine (R01 CA262802, funded through June 2026)…"
- **Problem:** the grant's project period ended on 30 June 2026. RePORTER shows awards only for FY2021–FY2025, with none for FY2026, so "NIH funds" in the present tense is no longer accurate. A no-cost extension would not appear as a new award, so the brief should not assert current funding.
- **Evidence:** RePORTER API: 5R01CA262802-05, FY2025, project_end_date 2026-06-30, budget_end 2026-06-30; no FY2026 record.
- **Suggested replacement:** "NIH funds osteosarcoma work on both targets: FAK inhibition at Colorado State's veterinary school (R37 CA303990, to August 2030) and the canine DKK1 morpholino at Texas A&M (R21 CA286523, to December 2027); a DKK-1 grant at Albert Einstein College of Medicine (R01 CA262802) ran to June 2026 (registry)."

**16. INCONSISTENCY — Dog brief lines 63, 82 and 83.**
- **Quotes:**
  - "RNA levels could already be read from public canine osteosarcoma RNA sequencing";
  - "DKK1 in blood, would be measured to define who benefits";
  - "Before the dog study: … read their RNA levels from public canine data".
- **Problem:** the project has since done this.
  - Engine cycle 13 (26 November 2026), 59 dogs treated with amputation and chemotherapy:
    - tumour DKK1 RNA did not go with faster relapse: HR 0.92 (0.67–1.26), "refuted" by the pre-registered rule;
    - PTK2 (FAK) RNA was inconclusive: 1.08 (0.80–1.46);
    - prediction P40 was scored wrong.
  - `reports/Do the leads predict survival.md` (89 patients): neither PTK2 nor DKK1 RNA was convincingly linked to survival.

  The brief predates both results and still lists the RNA step as future work.
- **Suggested addition (after line 63):** "Our own check of public data from 59 dogs found that tumour DKK1 RNA did not go with faster relapse under standard treatment (HR 0.92, 0.67–1.26), and FAK RNA was inconclusive (1.08, 0.80–1.46) (our calculation; `reports/Engine cycle 13 - in pet dogs does tumour inflammation go with faster relapse.md`). This does not test whether blocking either target works."
- **Line 83:** delete "read their RNA levels from public canine data".

**17. OVERSTATEMENT / UNVERIFIED — Dog brief line 7; SUMMARY.md, "What we're asking for" item 3.**
- **Quotes:**
  - Brief: "work in dogs on both targets has already begun";
  - SUMMARY: "to share what the listed canine FAK studies have shown".
- **Problem:** neither programme can be shown to have treated a dog.
  - **FAK (Colorado State):** the listing exists (search result: "Focal Adhesion Kinase (FAK) Inhibition to Improve Losartan-Toceranib Immunotherapy in Canine Metastatic Osteosarcoma"). It describes dogs with metastatic osteosarcoma on losartan, defactinib and toceranib with pharmacokinetic sampling. I could not reach the page, and found no enrolment status, registry entry or publication; PubMed "defactinib AND dog" gives one unrelated kidney paper.
  - **DKK1 (Texas A&M):** the R21 abstract says cDkkMo "has been synthesized with the ultimate goal of performing veterinary clinical trials in client-owned dogs". Its aims are canine cell lines and canine tumours in mice; a public listing describes the project as early-stage and not enrolling.
  - The R37 grant only plans a canine FAK study (Aim 2a).
  - The SUMMARY's plural "studies" and "have shown" presume results exist.

  The brief's own body text ("status and results unconfirmed") is accurate.
- **Suggested replacement (brief line 7):** "Pet dogs get the same cancer naturally, and dog programmes on both targets are listed or planned: Colorado State University lists a study adding the approved FAK drug defactinib to treatment for dogs with metastatic osteosarcoma (status and results unconfirmed), and Texas A&M is testing a dog version of a DKK1-blocking drug in canine tumour cells and in mice, with the aim of later trials in pet dogs."
- **Suggested replacement (SUMMARY item 3):** "…and to say whether the listed canine FAK study has enrolled dogs and what it has found."

## Checked and correct

**Pooled figures**
- 52.5%, 41.4%, 14.2% (271 patients), 42–66% (41.6% and 66.0%), 49.6% with ADVL1622, and 1.9, 1.0 and 2.1-month median PFS gains all reproduce.
- 23.5% and 46.9% amplified match the copy-number report. MSK: VEGFA 14 of 59 (24%), 4q12 13 of 66 (20%), "at least 40%" (PMID 31175097).

**CABONE** (PMC8763616)
- Kaplan–Meier PFS 71.4%, 52.4% and 9.5% at 4, 6 and 12 months; median OS 10.6 months; 5 of 42 PR; 14 of 42 non-progression at 6 months.
- Pneumothorax in 12 of 90 (4 osteosarcoma, 8 Ewing), with cavitation in 7; grade 3–4 pneumothorax in 4 osteosarcoma patients (9%).
- PET partial metabolic response 64.5% (20 of 31); PFS 7.2 against 1.8 months; VEGF-A 13.2 against 8.2 months; sMET 7.8 against 5.4 months.

**SARC024**
- 3.6 against 1.7 months, HR 0.42.

**OLIE** (PMC11581622)
- PFS 6.5 against 5.5 months, HR 0.54; OS 11.9 against 17.4 months, HR 1.28 → 0.93 (0.53–1.62).
- 4-month PFS 76.3% against 66.0%; 12-month OS 49.2% against 72.1% (also in the registry).
- Pneumothorax 17.9% treatment-related, 28.2% from any cause.
- Subgroups: no prior ifosfamide 8.2 against 6.0 months; one prior line 6.9 against 5.5 months.
- ITCC-050 lenvatinib Kaplan–Meier 4-month PFS 37.8%.

**OAIE** (PMC12647724)
- PFS 5.5 against 3.4 months, HR 0.60; OS 18.1 against 22.9 months, HR 1.48.
- IE on days 1–3 against days 1–5; no further treatment 30.2% against 18.9%.
- 4-month PFS 65.8% against 41.6%.

**APFAO** (PMC7223462)
- 6-month PFS 50.9%, target 60%; musculoskeletal-only 2.1 against lung-only 6.9 months; lesion site the only multivariate factor.
- PD-L1 6 of 28, p = 0.004.

**Other trials (abstracts)**
- Apatinib (PMID 30559126): 43%, 4-month PFS 56.76%, median PFS 4.5 months, pneumothorax 16%, wound dehiscence 4 of 37.
- Sorafenib 46% (35 patients); anlotinib osteosarcoma median PFS 4.8 months.
- Losartan + toceranib: 28 dogs, 50% clinical benefit.
- MYC paper: 105 patients, 16%, 27% against 74%, HR 3.4.

**Registry**
- ADVL1622: 35.18%, PFS 14.71%, OS 35.86%.
- Dasatinib osteosarcoma: 5 of 46 (10.9%). Alisertib: 0 responses.
- CabOSTar: terminated after 10 patients; results posted 29 October 2026 with efficacy "not performed"; adverse events in 5 and 3 patients.
- FOSTER: recruiting since 7 October 2026; 530 planned; sites in 8 countries.
- NCT04055220: recruiting since March 2020, 168 planned. NCT04351308: status unknown since 2020.
- SARC038: active, not recruiting. NCT05019703, NCT05182164, NCT06156410 and NCT03900793: recruiting. NCT07619950: not yet recruiting.

**Dog brief**
- Literature and trial counts (1,487; 29,720; 33,242; 603) and FAK/DKK1 retraction counts match the data files.
- pFAK: 33 of 53 (62%); HR 2.32, P = 0.048 in 33 metastatic patients (PMC5573209).
- BHQ880: 6 of 18 against 4 of 27, P = 0.17; P = 0.03 after excluding 3 mice (PMC5008272).
- Morpholino lab at Texas A&M (PMID 39805917); XD23 independent study (PMID 39280613).
- Sirolimus trial: 324 dogs, median OS 282 days (PMID 33753454).
- Grants R37 CA303990 (Sep 2025 – Aug 2030; FAK inhibitor with platinum in dogs), R21 CA286523 (Jan 2025 – Dec 2027; the quote is verbatim), U01 CA281905 and U01 CA272268: all match RePORTER.
- No osteosarcoma trial of defactinib, DKN-01 or sirexatamab on ClinicalTrials.gov.
- No published report of FAK, activated FAK or DKK1 protein in dog osteosarcoma *tumours* (only FAK signalling in canine cell lines, PMID 27045198).
- Break Through Cancer TeamLab launched in September 2025, with canine trials planned.

**Wording rules:** no AI model or company named, no "not a scientist", and nothing said about John in either file.

## Verdict per file

- **Why kinase-inhibitor pills work in osteosarcoma.md:** clean after fixes 1–12. Fix 1 (AOST2032 now recruiting) and fix 2 (about 320, not 309, also on SUMMARY) are the priority. The SUMMARY/index numbers 40–50%, about 14% and 42–66% reproduce exactly from the repo; they need only the wording fixes in 8 and 9.
- **Brief - pet dog trial of FAK or DKK1 blockade.md:** clean after fixes 13–17. Fix 13 (false "only randomized win") and fix 14 (no mouse evidence for post-amputation dosing, which is the design the brief proposes) are the priority.

## Appendix M5: fixer report

### Fixes applied from audit a5 (2 December 2026)

Files edited:
- `reports/Why kinase-inhibitor pills work in osteosarcoma.md`
- `briefs/Brief - pet dog trial of FAK or DKK1 blockade.md`

Checked again today before editing:
- **ClinicalTrials.gov API v2, NCT05691478:** RECRUITING; lastUpdateSubmitDate 2026-11-23, posted 2026-11-25; of 205 sites, 201 SUSPENDED, 3 RECRUITING, 1 ACTIVE_NOT_RECRUITING.
- **NCT02048371 participant flow:** 22 on regorafenib, 9 on placebo only, 11 crossover. That makes 20 on placebo.
- **PMC full texts:**
  - PMC11581622 (OLIE): 14 (34.1%) of 41 crossed over, plus the authors' sentence that OS was "difficult to interpret".
  - PMC12647724 (OAIE): HR 1.48, nominal P = 0.2493.
  - PMC12048250 (WAY262611): metastatic index 3.33 vs 1.00 (p = 0.005) before amputation and 2.11 (p = 0.067) after; no survival effect.
  - PMC5008272 (BHQ880): treatment started before amputation.
  - PMC4303166 (Amary): 24 of 275 (8.7%) in Table 4.
- **PubMed abstracts:** 30477937 (REGOBONE: 14 on placebo, 12 evaluable, 10 crossed over), 31013172 and 24861215.
- **PMC esummary:** PMC7799443 (SARC024) is live on PMC.
- **NIH RePORTER R01 CA262802:** awards FY2021–FY2025 only; project end 2026-06-30.
- **Repo reports:**
  - Engine cycle 13: DKK1 0.92 (0.67–1.26), PTK2 1.08 (0.80–1.46).
  - Do the leads predict survival: MYC HR 1.18 (0.54–2.56) in 79 patients.
  - Landscape report: ARTEMIS-011.
- **Morpholino full text (PMC11730318) and repo notes:** the morpholino study had **no amputation step**. So the auditor's "DkkMo was given … before resection" is not quite right, and the brief now says the model had no amputation step.

#### Applied

### Kinase report

- **1 (AOST2032):** Building on today's earlier edit:
  - The status cell now adds "although on December 2 most of its sites (201 of 205) were still listed as suspended".
  - The "why the class is stuck" bullet now reads "was paused in October–November 2026 and is only now reopening".
  - Next steps 2 now asks COG why the trial was paused, what changed when it reopened, and about its ctDNA samples.
  - Lines 221 and 247 were already correct.
- **2:** "about 309" changed to "about 320 … counting placebo or chemotherapy patients who later crossed over to the pill (our calculation: the copy-number report's trial table plus OLIE's 14 crossovers)". The sum is 288 + 11 + 10 + 14 = 323.
- **3:** The OLIE survival bullet now adds "14 of 41 (34%) crossed over to lenvatinib, which makes survival hard to interpret (paper, full text)".
- **4:** Added our TARGET-OS MYC result (79 patients, HR 1.18, 0.54–2.56) after the PMID 41199591 sentence: "its prognostic weight is uncertain".
- **5 and 7:** "clearly beat other single agents … not against 12%" replaced with: "sit well above other single agents across trials (a rough cross-trial comparison), and did better than placebo in two randomized trials; but in combination with IE they must be judged against IE's 42–66%, not against the 14.2% of arms without either". I used 14.2% rather than the auditor's "12–14%", because 12% is not defined in this report.
- **6:** OAIE's HR 1.48 is now "numerically longer with IE alone … not statistically significant" in three places: the pooled bullet, the survival bullet and the combinations table.
- **10:**
  - Line 100 now says the SARC024 full text is free on PMC (PMC7799443) and has not yet been read.
  - The crossover sentence now reads "10 placebo patients in each trial did, of 20 in SARC024 and of 14 randomized to placebo in REGOBONE".
  - Next steps 4 was updated to match.
- **11:** The FGFR1 row now reads "8.7% overall (24 of 275), and 18.5% of poor chemotherapy responders against none of the good responders (paper, full text) | PMID 24861215 (PMC4303166)".
- **12:** Added one sentence to the Summary: "Separately, a B7-H3 antibody-drug conjugate has beaten chemotherapy in one randomized relapse trial (ARTEMIS-011; see `reports/Osteosarcoma research landscape and gaps.md`)". It points to the landscape report rather than the surface-targets report, which does not discuss ARTEMIS-011.
- **Change log:** Extended the existing December 2 entry rather than adding a second one. I also moved it to the top, because this file's change log is newest-first. It now has six bullets and cites the deep audit.

### Dog brief

- **13:** Replaced "the only randomized win in relapse so far is … ARTEMIS-011" with the auditor's sentence: regorafenib (against placebo), apatinib added to chemotherapy and the B7-H3 conjugate all delayed progression; none has been shown to help patients live longer.
- **14:**
  - The DKK1 bullet under "different strengths" now says that in the implant-then-amputate studies the drug was started before amputation, and that WAY262611 started after amputation fell short of significance (p = 0.067; paper, full text; PMC12048250).
  - The WAY262611 bullet is rewritten from the full text: 1.00 vs 3.33 (p = 0.005) before amputation; 2.11 (p = 0.067) after; no survival effect. Its label is now (paper, full text), and the "we have not yet done so" sentence is gone.
  - The morpholino bullet now says the model had no amputation step.
  - Caveats: added "No mouse study has shown that FAK or DKK1 blockade started only after amputation reduces metastasis…". The abstract-only caveat no longer lists 39781890 and is now general ("for example PMID 23845472; each is labelled above").
- **15:** The Einstein R01 CA262802 is now "a DKK-1 grant … ran to June 2026", no longer counted under "NIH funds".
- **16:**
  - Replaced "RNA levels could already be read from public canine … RNA sequencing" with our 59-dog result: DKK1 HR 0.92 (0.67–1.26), not linked to faster relapse; PTK2 1.08 (0.80–1.46), inconclusive. It cites the Engine cycle 13 report and adds "This does not test whether blocking either target works."
  - Removed "read their RNA levels from public canine data" from the "Before the dog study" step, and made that step say "protein".
- **17:**
  - The Summary now says dog programmes on both targets "are listed or planned": the Colorado State listing (status and results unconfirmed), and Texas A&M testing the dog DKK1 drug in canine cells and mice with the aim of later pet-dog trials.
  - "What we are asking" item 1 now asks whether the Colorado State study has enrolled dogs and what it has found. Before, it asked what the study "showed".
- **Change log:** One new December 2 entry at the top (newest-first, nested bullets), citing the deep audit.

#### Not applied

- **8 and 9:** Nothing to change in my files. The kinase report already gives both 52.5% and 41.4% and says what each uses. The wording issue is in SUMMARY.md and docs/index.html; see Cross-file edits.
- **16 (partial):** I left the design line "DKK1 in blood, would be measured to define who benefits" unchanged. The dog result is about tumour RNA as a prognostic marker under standard care. It does not test blood DKK1 as a marker of who benefits from blockade, and the line already says no canine assay exists.
- **1 (partial):** Lines 221 and 247 already read correctly after today's earlier edit, so I changed nothing there. The header line ("status on 14 November 2026") was kept; the AOST2032 cell now carries its own December 2 date.

#### Cross-file edits (not made; for the owner of each file)

1. **SUMMARY.md, line 22 (findings 8 and 9)**
   - **Current:** "In relapsed disease, VEGFR2-blocking pills keep roughly 40–50% of patients free of progression at four months, against about 14% for other single drugs, but the effect fades within months."
   - **Replacement:** "In relapsed disease, VEGFR2-blocking pills keep about half of patients (roughly 40–55%, depending on how the cabozantinib trial is counted) free of progression at four months, against about 14% for other drugs given without ifosfamide–etoposide chemotherapy, but the effect fades within months."
   - **Reason:** 41.4% uses CABONE's 6-month result. All true 4-month figures give 52.5% (about 54% with ITCC-050's Kaplan–Meier value). The 271-patient pool includes combinations, not only single drugs.

2. **docs/index.html, line 170 (findings 8 and 9)**
   - **Current:** "In relapse they keep 40 to 50% of patients free of progression at four months, against about 14% for other single drugs, though standard relapse chemotherapy reaches similar levels and no trial has shown longer survival."
   - **Replacement:** "In relapse they keep about half of patients (roughly 40 to 55%, depending on how one trial is counted) free of progression at four months, against about 14% for other drugs given without ifosfamide–etoposide chemotherapy, though standard relapse chemotherapy reaches similar levels and no trial has shown longer survival."
   - **Reason:** Same as item 1. If the site is generated, edit at the source.

3. **SUMMARY.md, line 24 (finding 2)**
   - **Current:** "Past trials treated about 309 patients with these pills,"
   - **Replacement:** "Past trials gave these pills to about 320 patients (counting those who crossed over from placebo or chemotherapy),"
   - **Reason:** OLIE's 14 crossovers were missed (PMC11581622). 309 + 14 = 323.

4. **SUMMARY.md, line 59 (finding 17)**
   - **Current:** "and to share what the listed canine FAK studies have shown."
   - **Replacement:** "and to say whether the listed canine FAK study has enrolled dogs and what it has found."
   - **Reason:** There is one listed study, with no confirmed enrolment or results.

5. **reports/Copy-number changes and the kinase-pill biomarker.md (finding 2)**
   - **Line 120, current:** "| OLIE | lenvatinib + IE | randomized vs IE | 40 | 41 | — | NCT04154189 (registry) |"
     **Replacement:** "| OLIE | lenvatinib + IE | randomized vs IE | 40 | 41 | 14 | NCT04154189 (registry); crossovers from PMC11581622 (paper, full text) |"
   - **Line 127, current:** "In all: **about 309 patients received a pill** (174 on the pill alone, 135 with IE chemotherapy)"
     **Replacement:** "In all: **about 323 patients received a pill** (174 on the pill alone, 149 with IE chemotherapy, counting OLIE's 14 crossovers to lenvatinib plus IE)"
   - **Line 7, current:** "and the existing trials hold about 309 such patients."
     **Replacement:** "and the existing trials hold about 320 such patients."
   - **Line 153 (power row "Everyone who got a pill | 309 | …"):** Re-run `tools/copy_number_map.py power` with 323 before changing it. The power figures can only rise.
   - **Note:** If REGOBONE is counted by its 29 patients given regorafenib rather than 26 evaluable, the total is about 326. The owner should pick one convention.

6. **reports/Ranked leads and research partners.md, line 89 (finding 2)**
   - **Current:** "Together they treated about 309 osteosarcoma patients with a pill."
   - **Replacement:** "Together they gave a pill to about 320 osteosarcoma patients, counting placebo or chemotherapy patients who later crossed over."

7. **AUDIT_GUIDE.md, line 78 (finding 2)**
   - **Current:** "About 309 patients across past pill trials;"
   - **Replacement:** "About 320 patients across past pill trials (counting crossovers, including OLIE's 14);"

8. **AOST2032 (finding 1) in other files**
   - **reports/Osteosarcoma clinical trials landscape.md, line 41** and **AUDIT_GUIDE.md, line 28** already say it is recruiting again since November 23, 2026.
     - Optional nuance for line 41. Current: "the registry has listed it as recruiting again since November 23, 2026, after this count was made". Replacement: "the registry has listed it as recruiting again since November 23, 2026 (on December 2, 201 of its 205 sites were still marked suspended), after this count was made".
   - **Still stale:**
     - `data/osteosarcoma_trials.csv` (row 594), `data/lung_metastasis_trials.csv` (row 184) and `data/osteosarcoma_trials_flags.csv` (row 151) still show SUSPENDED / "Other - Extend the observation period for current patients" / last update 2026-10-27. These should be refreshed from the registry by the data pipeline rather than hand-edited. The live record has overallStatus RECRUITING, no whyStopped, and lastUpdatePostDate 2026-11-25.
     - `research_notes/Kinase inhibitors/notes.md` lines 7, 134, 147 and 154 still say SUSPENDED or "AOST2032 restart". Add a dated note: "2 Dec 2026: registry RECRUITING again (update submitted 23 Nov, posted 25 Nov); 3 of 205 sites recruiting, 201 still suspended."

---

## Appendix M6: audit record

### Legacy audit: reports/Whats new in osteosarcoma research.md; reports/Osteosarcoma literature map.md

Auditor: a6. Audit date: December 2, 2026. Repository read-only; all reruns done in a scratch copy (`/tmp/claude-0/-home-user/f08cabaf-a7e0-5ade-8af3-ad70aa01bfdf/scratchpad/legacy_audit/work_a6/`).

## Method

**Recomputed from repository data**
- Re-ran `tools/literature_map.py` in the scratch copy against `data/literature/osteosarcoma_pubtator.jsonl`. The regenerated `osteosarcoma_gene_evidence.csv`, `osteosarcoma_paper_tags.csv` and `osteosarcoma_literature_periods.csv` are byte-identical to the committed files.
- From those outputs I checked every literature-map number: 33,242 papers and 29,720 non-review papers; 1,487 genes; 418 retracted papers (3 reviews, 4 research papers before 2010, 411 since 2010); 244/2,816 against 167/16,121 (Wilson 95% CI 7.7–9.8% and 0.9–1.2%; ratio 8.36); 2010–19 retraction rates of 12.6% against 1.2%; the period table; the weak-evidence list and the retraction-share list (both exact); 73 orphan genes; every row of both target tables (trials, papers, animal, patient and dog counts); CDK6 at 37% microRNA-type (19 of 51) and 44% since 2010 (19 of 43); 7,360 of 29,720 papers with no osteosarcoma, OS, sarcoma or bone in the title; 2 papers dated 2027; 603 interventional trials; MDM2 at 2.5% of 81 (`osteosarcoma_copy_number_frequencies.csv`).
- What's new: checked against `data/osteosarcoma_surface_target_candidates.csv` (LRRC15 rank 1; FOLR1 overall rank 1,924 of 2,434, 17.8 TPM, 77.3%; TMEM119 overall rank 5 with low surface confidence; ROR2 shortlist rank 55; MRC2, CD109, EPHB2, EPHA3 and EMP3 at shortlist ranks 4, 7, 8, 14 and 21; CADM1 at 30). Also checked against `osteosarcoma_relapse_benchmarks_published.csv` (ARTEMIS-011 HR 0.33, 0.20–0.55; AOST0221 20%, 10–34%, n = 42) and against the git history of `data/osteosarcoma_trials.csv`.

**Sources fetched**
- **PubMed (E-utilities), abstracts:**
  - What's new: 42933637 (ARTEMIS-011), 42131734, 41199591, 40138604, 42715501, 41372533, 41325874, 41591981, 42291138, 42588726, 41209004, 32902907, 33820780, 34083232, 41627173, 42399228, 42647168, 42613365, 41517891, 41941262, 41120731, 41066719, 41037662, 42086782, 42328720.
  - Literature map: 28988646, 31175097, 27238606, 28846700, 37013056, 27049730, 39805917.
  - Re-ran the counts "LRRC15 AND osteosarcoma" (11, of which 7 are from 2025–26: unchanged), IFITM5 (8), ADAM12 (4), PTK7 (9: no new osteosarcoma staining series) and the window query (2,709 today, against 2,665 and 2,670 in the report: normal indexing growth).
- **Europe PMC:**
  - Full-text XML of Moquin-Beaudry 2026 (PMC13470005): LRRC15 immunostaining with clone E4X8J, done on 21 of 26 samples, a cohort of 9 primaries plus 17 relapses.
  - Preprint records for the Kappa (MYC and cabozantinib), Sampaio-Ribeiro and Somnuake (Research Square) preprints, and the COG preprint.
- **bioRxiv/medRxiv API:** the COG benchmark (10.64898/2026.11.13.26368045), Tanaka (10.64898/2026.06.10.731352) and DKK1 (10.64898/2026.11.03.26367177) preprints. All are still version 1 with `published = NA`. PubMed searches by author found no journal versions of any preprint cited.
- **ClinicalTrials.gov API v2 (live, December 2, 2026):**
  - What's new trials: NCT07357519, NCT07374848, NCT07801222, NCT07272642, NCT07651020, NCT07503808, NCT07046923, NCT07227571, NCT07596693, NCT07774533, NCT07787429, NCT06341712 (including posted results), NCT04189614, NCT02565758.
  - Literature-map trials: NCT07743554, NCT05252416, NCT04616248, NCT05735080, NCT04855656.
  - Searches: MDM2-inhibitor sarcoma trials (12 interventional, none in osteosarcoma); DKN-01, defactinib, IL-6 and IL-1 blockers; HS-20093/risvutatug (ARTEMIS-011 itself is not on ClinicalTrials.gov); and new osteosarcoma interventional records since June 1, 2025 (49 to November 19: matches; one more since, NCT07960953, not relevant to the leads).
- **NIH RePORTER API:** R01CA262802, R21CA286523, R37CA303990.
- **Human Protein Atlas JSON:** LRRC15 and IFITM5 (no IHC reliability, IF only: confirmed).

**Could not check**
- Full texts other than Moquin-Beaudry. I did not re-read the O'Reilly and Mooney full texts; the specific numbers I took from the abstracts plus the repo's working notes.
- The FAK and DKK1 full-text figures in the literature map, such as BHQ880 4/27 against 6/18 and "about 12 of 105 papers block FAK". These rest on `research_notes/Osteosarcoma literature map/fak_dkk1_full_text_check.md` and earlier audits, and I spot-checked only the abstracts.
- The Colorado State canine defactinib web listing. Company pages were not opened.

## Findings

**1. OVERSTATEMENT. Whats new, Summary.**
- **Quote:** "The biggest news is a randomised phase 3 trial in relapsed osteosarcoma in which a drug aimed at B7-H3 held off progression for a median 5.5 months against 1.4 with chemotherapy, at the cost of heavier side effects."
- **Problem:** The report's most-read sentence leaves out four facts that change how a family reads it:
  - The trial was open-label and run only in China.
  - Patients had already had at least two earlier lines of treatment.
  - Overall survival is immature: HR 0.51, 95% CI 0.21–1.23, so no survival benefit is shown.
  - The comparator was gemcitabine–docetaxel.

  The table and SUMMARY.md do carry these caveats ("whether it helps people live longer is not yet known"). The report's own summary does not. The docs/index.html line ("beat chemotherapy on progression-free survival in a relapse trial") has the same gap, but it is at least explicit that the benefit was in progression-free survival.
- **Evidence:** PMID 42933637 abstract: "Chinese patients with R/R osteosarcoma after 2 or more prior lines"; "open-label"; "OS data were immature, with an HR of 0.51 (95% CI 0.21–1.23)"; grade ≥3 treatment-related events 93% against 83%.
- **Suggested replacement:** "The biggest news is a randomised, open-label phase 3 trial in China in which a drug aimed at B7-H3, given after at least two earlier treatments, held off progression for a median 5.5 months against 1.4 with gemcitabine–docetaxel, with heavier side effects; whether it helps patients live longer is not yet known."

**2. OVERSTATEMENT. Whats new, Summary.**
- **Quote:** "…adding to a 2020 staining study of 69 tumours, so the trials already testing it look well aimed."
- **Problem:**
  - The report's own Part A verdict is "**Strong** for primary tumours; **partial** for metastases, relapses and normal bone".
  - The LRRC15 trials (Lu-TARGO, ZL-6201, SOT106) treat relapsed or metastatic disease. That is exactly where the protein evidence is partial.
  - Engine cycle 11 later found LRRC15 "Maintained" in lung metastases only on a measure that "turned out to be unstable".
  - "Well aimed" reads as a judgement on the trials' prospects.
- **Evidence:**
  - Same report, Part A table.
  - `reports/Engine cycle 11 - do lung metastases keep the surface targets.md`, lines 9–11 and 52–57.
  - O'Reilly 2026 stained primaries only.
  - Moquin-Beaudry 2026 gives no per-gene positivity rates.
- **Suggested replacement:** "…adding to a 2020 staining study of 69 tumours. That supports the rationale for the LRRC15 trials, though protein in relapsed and metastatic tumours, which those trials treat, is less well measured."

**3. INCONSISTENCY. Whats new: Summary; table item 4; "What should change" item 6.**
- **Quotes:**
  - Summary: "New genetic work shows that MYC amplification predicts poor survival".
  - Item 6: "MYC amplification predicts poor survival and…".
- **Problem:** This is stated as established fact. The project's later survival test did not reproduce it, and the published effect lies outside that test's confidence interval. A reader of this report alone gets the opposite picture.
- **Evidence:**
  - PMID 41199591: 105 patients, adjusted HR 3.4. The abstract checks out.
  - `reports/Do the leads predict survival.md`, lines 7 and 89–93: in TARGET-OS, 26 of 79 amplified, 5-year OS 60% against 61%, HR 1.18 (0.54–2.56): "the published HR of 3.4 lies outside our range".
  - Engine cycle 15 did find MYC RNA modestly linked to poor chemotherapy response (OR 1.58, 1.05–2.40).
- **Suggested replacement (Summary):** "A 2025 study reports that MYC amplification predicts poor survival (not reproduced in this project's own test of 79 TARGET patients; see *Do the leads predict survival*), and a preprint reports that cell lines from MYC-driven mouse tumours resist cabozantinib in the laboratory…"

**4. OVERSTATEMENT (risk of misreading). Whats new, Summary.**
- **Quote:** "…reports, from 99 patients, that only about one in five stays relapse-free a year after lung metastases are removed". SUMMARY.md item 1 repeats this ("stays relapse-free a year after lung metastases are removed").
- **Problem:** The cohort is patients whose **first recurrence** was confined to the lungs and resected, and who then enrolled on COG phase 2 trials. A parent of a child with lung metastases at diagnosis could read the 1-in-5 figure as their child's odds.
- **Evidence:** medRxiv 10.64898/2026.11.13.26368045 v1 (API): "patients with pathologically confirmed LOOR-FSR [lung only osteosarcoma recurrence following surgical resection] enrolled on three Children's Oncology Group phase 2 single arm trials … Twelve-month EFS was 22% (15-31%)". It is still an unpublished preprint (published = NA), so the "(preprint)" label remains correct.
- **Suggested replacement:** "…reports, from 99 patients on its phase 2 trials, that only about one in five whose relapse was confined to the lungs and surgically removed stayed free of a further event a year later". SUMMARY.md item 1 needs the same change.

**5. ERROR. Whats new, "New trials".**
- **Quote:** "Of 49 new interventional ClinicalTrials.gov records … most were already in this repository's trial tables (registry). Four were not at the time of the scan (all four have since been added to `data/osteosarcoma_trials.csv`)".
- **Problem:** All four trials (NCT07227571, NCT07596693, NCT07774533, NCT07787429) were already in `data/osteosarcoma_trials.csv` before the November 19 scan. The file has not changed since November 14, so nothing was "since added". The scan notes say something different and correct: these four "do not appear in any report or note".
- **Evidence:**
  - `git log -- data/osteosarcoma_trials.csv` shows only df86ec5 and e6b15dd, both dated 2026-11-14.
  - `git show e6b15dd:data/osteosarcoma_trials.csv` and `git show df86ec5:…` each contain all 4 NCT IDs.
  - `research_notes/Whats new/scan_2025-06_to_now.md`: "Those that do not appear in any report or note".
- **Suggested replacement:** "…most were already discussed in this repository's reports. Four were in the trial data file but not discussed in any report:"

**6. INCONSISTENCY. Whats new, "Everything else" table, DKK1 row.**
- **Quote:** "Plasma DKK1 fell 12.4% per 30 days on treatment (34 patients); tumour DKK1 linked to worse OS (HR 1.35 per SD) | … | Lead 4 | Human support for DKK1".
- **Problem:** The preprint numbers are right. However, the project's own later tests did not find this link:
  - In TARGET-OS, DKK1 RNA gave HR 1.14 (0.96–1.35) per doubling and 1.72 (0.82–3.61) above against below the median, with no marker passing correction.
  - In 59 pet dogs, the pre-registered test was refuted: HR 0.92 (0.67–1.26).
- **Evidence:**
  - medRxiv 10.64898/2026.11.03.26367177 (API abstract).
  - `reports/Do the leads predict survival.md`, lines 57 and 105.
  - `reports/Engine cycle 13 - in pet dogs does tumour inflammation go with faster relapse.md`, line 13.
- **Suggested replacement (Effect column):** "Correlative support from one preprint; this project's own tests found no convincing link with survival in 85 TARGET patients and none with relapse in 59 dogs".

**7. MINOR. Whats new, "LRRC15 trials".**
- **Quote:** "NCT07272642 not yet recruiting. That last record now names its drug as 'LNTH-2403 (177Lu-DOTA-DUNP19)', so it is the same antibody as Lu-TARGO."
- **Problem:** The sentence does not say what the trial is. It is a first-in-human **imaging** study in adults with colorectal, head-and-neck, non-small-cell lung or triple-negative breast cancer, at one site in Australia, with no osteosarcoma. Listed among "LRRC15 trials", it reads as a fourth osteosarcoma option. SUMMARY.md counts it correctly ("three registered treatment trials … plus an imaging study").
- **Evidence:** NCT07272642 (live, December 2, 2026):
  - Title: "A Phase 1, Multicenter Imaging Study of LNTH-2403…"
  - Conditions: Imaging, CRC, HNSCC, NSCLC, TNBC; minimum age 18; sponsor Radiopharm Theranostics; status NOT_YET_RECRUITING.
- **Suggested replacement:** "NCT07272642, a first-in-human imaging study of the same antibody (LNTH-2403) in adults with four carcinomas and not osteosarcoma, is not yet recruiting."

**8. MINOR. Whats new, "Everything else" table.**
- **Quote:** "Dogs: inhaled IL-15 after amputation did worse than controls".
- **Problem:** The comparison was with historical controls, not a randomised control arm.
- **Evidence:** PMID 41209004: "statistically inferior … compared to a well-validated historical control cohort".
- **Suggested replacement:** "Dogs: inhaled IL-15 after amputation did worse than historical controls; trial halted for futility".

**9. MINOR. Whats new, "Everything else" table.**
- **Quote:** "SBRT plus checkpoint inhibitor: median PFS 5.68 months in 18 patients, pneumonitis 4/18".
- **Evidence:** PMID 41325874: "Common grade 3-4 toxicity of ICI+SBRT included pneumonitis (n = 4, 22.2%)".
- **Suggested replacement:** "… grade 3–4 pneumonitis 4/18".

**10. MINOR. Whats new, "Everything else" table.**
- **Quote:** "Dogs: palliative radiation + Listeria-HER2 helped 5 of 15 (no control)".
- **Problem:** "Helped" asserts a treatment effect that a single-arm study cannot show.
- **Evidence:** PMID 42291138: treatment "delayed primary tumor progression and prolonged overall survival in 5/15 dogs" in a single-arm pilot.
- **Suggested replacement:** "Dogs: palliative radiation + Listeria-HER2: authors report delayed progression and longer survival in 5 of 15 (single arm, no control)".

**11. MINOR. Whats new, Summary.**
- **Quote:** "PTK7 has been stained only in two patient-derived xenografts and two cell lines".
- **Problem:** The two cell lines were tested by western blot, not stained. The table correctly says "positive".
- **Evidence:** `research_notes/Surface targets/protein_check.md`, section 3 (Lee 2023, full text): "143B and MG-63 cell lines expressed it by Western blot".
- **Suggested replacement:** "PTK7 has been detected only in two patient-derived xenografts (by staining) and two cell lines".

**12. MINOR. Whats new, "New trials" table.**
- **Quote:** "NCT07596693 | KXV01, a TCR delivered by in-body lentivirus, solid tumours 'including osteosarcoma' | Recruiting".
- **Problem:** The table gives ages for FIERCe (1–75) but not here. This trial takes adults only and is at a single centre, and families scanning for options need to know that.
- **Evidence:** NCT07596693: minimum age 18, maximum 70; 1 site, China; RECRUITING.
- **Suggested replacement:** "… solid tumours 'including osteosarcoma', adults 18–70, one site in China | Recruiting".

**13. ERROR. Literature map, orphan-target table, cyclin E1 row.**
- **Quote:** "None in osteosarcoma; the one sarcoma-eligible trial (BLU-222, NCT05252416) was terminated".
- **Problem:** Other trials open to an osteosarcoma patient with CCNE1 amplification existed on November 14:
  - INX-315 (NCT05735080), a CDK2 inhibitor that the same row lists as a clinical-stage drug, has been recruiting since March 2023. One part takes "advanced or metastatic solid tumor with known amplification of CCNE-1" (adults).
  - Lunresertib (NCT04855656, PKMYT1 inhibitor) takes any advanced solid tumour with CCNE1 amplification from age 12.
  - Engine cycle 7 later found 8 such trials.

  Finding 1's "no registered human osteosarcoma trial" is literally true for osteosarcoma-specific trials, but this row is wrong.
- **Evidence:**
  - NCT05735080: RECRUITING, start 2023-03-28.
  - NCT04855656: RECRUITING, minimum age 12.
  - `reports/Engine cycle 7 - CCNE1 amplification at relapse and the trials open to it.md`, lines 9 and 57–58.
- **Suggested replacement:** "None specific to osteosarcoma; BLU-222 (NCT05252416) was terminated, but basket trials of INX-315 (NCT05735080, adults) and the PKMYT1 inhibitor lunresertib (NCT04855656, from age 12) accept any advanced solid tumour with CCNE1 amplification (see engine cycle 7)".

**14. STALE. Literature map, Finding 3 and DKK1 row.**
- **Quotes:**
  - "NIH funds osteosarcoma grants on FAK inhibition (Colorado State, R37) and on DKK-1 (Albert Einstein College of Medicine, R01; Texas A&M, R21)".
  - DKK1 row: "2: R01, Albert Einstein College of Medicine; R21, Texas A&M".
- **Problem:** The Einstein R01 ended June 30, 2026, and has no FY2026 award. The present tense is now wrong.
- **Evidence:** NIH RePORTER API (December 2, 2026):
  - R01CA262802: project end 2026-06-30, last award FY2025.
  - R21CA286523: FY2026 award, end 2027-12-31.
  - R37CA303990: FY2026 award, end 2030-08-31.
  - The pet-dog brief already says "funded through June 2026".
- **Suggested replacement:** "NIH funds osteosarcoma grants on FAK inhibition (Colorado State, R37, to 2030) and on DKK-1 (Texas A&M, R21, to December 2027); an Albert Einstein R01 on DKK-1 ran from 2021 to June 2026 (registry)."

**15. INCONSISTENCY. Literature map, "What this changes" and Finding 3.**
- **Quotes:**
  - "For DKK1, … we found no record of a dog receiving DKN-01. The cheapest high-value steps this map points to are … testing DKN-01 in dogs."
  - Finding 3: "We found no record of DKN-01 (sirexatamab), the anti-DKK1 antibody, being given to a dog."
- **Problem:** Two newer documents add context the map lacks:
  - The pet-dog brief and the ranked leads now say Texas A&M's R21 is developing a canine DKK1 morpholino, "with the ultimate goal of performing veterinary clinical trials in client-owned dogs". SUMMARY.md says dog programmes for both targets are "listed or planned".
  - Engine cycle 13 found tumour DKK1 RNA did not go with faster relapse in 59 dogs (refuted, HR 0.92).

  The map omits both, and so presents DKN-01-in-dogs as the only DKK1 route.
- **Evidence:**
  - `briefs/Brief - pet dog trial of FAK or DKK1 blockade.md`, lines 57–58.
  - `reports/Ranked leads and research partners.md`, lines 125 and 137.
  - Engine cycle 13, lines 13 and 22.
- **Suggested replacement (add after the DKN-01 sentence):** "Texas A&M's NIH-funded programme is developing a canine DKK1 morpholino intended for trials in pet dogs. In 59 dogs given standard treatment, tumour DKK1 RNA did not go with faster relapse (engine cycle 13), which does not test whether blocking DKK1 helps."

**16. MINOR. Literature map, orphan-target table, IL-6 row.**
- **Quote:** "One immunotherapy combination trial (NCT04616248) lists tocilizumab, apparently to manage side effects".
- **Problem:** The registry gives no reason. Tocilizumab is a scheduled drug in cohort B, alongside pembrolizumab. The trial is a phase 1 study in adults with several cancers, including bone sarcoma.
- **Evidence:** NCT04616248: "COHORT B: … Patients also receive pembrolizumab (IV), tocilizumab (SC)"; minimum age 18; ACTIVE_NOT_RECRUITING.
- **Suggested replacement:** "One phase 1 immunotherapy combination trial for adults with several cancers, including bone sarcoma (NCT04616248), gives tocilizumab in one cohort; the registry does not say why."

**17. OVERSTATEMENT (minor). Literature map, close-reading table, FAK verdict.**
- **Quote:** "Moderate; most immediately actionable".
- **Problem:** In oncology, "actionable" usually means a target with a drug a patient can be given. Defactinib is FDA-approved, as part of a co-pack, for an unrelated cancer. A parent could read this as "available to try now". What the text means is that FAK is the most immediately testable target in animals.
- **Evidence:** Same row: "the defactinib mouse result is small (6 mice per group), uses one engineered cell line and an unusual dose".
- **Suggested replacement:** "Moderate; the most immediately testable in animals".

## Checked and correct

**What's new**
- ARTEMIS-011 (PMID 42933637): 5.5 against 1.4 months; HR 0.33 (0.20–0.55); OS HR 0.51 (0.21–1.23) correctly attributed; 80 against 42; grade ≥3 events 93% against 83%; serious events 64% against 29%; ≥2 prior lines; label "(paper, abstract only)". These match SUMMARY.md item 5 and the benchmarks CSV.
- COG preprint: 99 patients, 22% (15–31%), median EFS 4.8 months, early relapse worse, authors' randomisation quote. Still an unpublished v1 preprint.
- LRRC15 protein evidence:
  - Cui 2020: 63/69 stained; 51/69 = 74% at 2+ or 3+.
  - O'Reilly 2026: 18 primaries, staining confirmed by IHC.
  - Moquin-Beaudry 2026: LRRC15 IHC with clone E4X8J on 21 of 26 samples, a cohort that includes relapses.
  - Mooney 2026: LRRC15 among the PDX proteomics hits.
  - Workshop: "LRRC15 … osteosarcoma-relevant payload".
  - ABBV-085: 85 patients, 4 confirmed partial responses in 20 with osteosarcoma or UPS.
  - "11 PubMed papers, 7 from 2025–26" still holds.
- LRRC15 trial statuses, unchanged on December 2:
  - Lu-TARGO: recruiting, 2 US sites.
  - ZL-6201: recruiting, 12 sites in China and the US, updated November 18.
  - SOT106: not yet recruiting; the September 30 start is still not updated.
  - NCT07272642: not yet recruiting.
  - None has posted results.
- Other trials:
  - IDE034: recruiting.
  - LY4175408: exclusion criteria as quoted.
  - Cofetuzumab NCT04189614: terminated for "strategic considerations".
  - CabOSTar: results posted October 29, 10 patients, "not collected and analyzed".
  - FIERCe: recruiting since January 16, 2026, ages 1–75.
  - NCT07774533: still "Recruiting", with an actual primary completion of August 5, 2026, exactly as the registry shows.
  - NCT07787429: randomised, high-risk osteosarcoma, 40 planned.
  - 49 new interventional records.
- Paper abstracts:
  - PEPN1924: 41/50 screened, 1/9 treated.
  - MYC: 16% of 105, 27% against 74%, HR 3.4.
  - MYC-driven cells: IC50 5.51 against 0.65 µM, about 8-fold; in mice, cabozantinib-containing regimens still delayed progression.
  - JCOG0905: 103 patients, HR 1.05 (0.55–1.98), jRCT-only.
  - TOGBONE: 4.4 months in osteosarcoma, 72 patients.
  - Umbrella pilot: 19 patients, 50 days.
  - AcSé-ESMART: ORR 9.1%, one osteosarcoma PR.
  - CADM1: 6/6 responses, 3 complete.
  - Vobramitamab: no B7-H3 level–response link.
  - SMARCAL1: 1.8–3%.
  - ctDNA: "positioned for clinical implementation".
  - KIF18A, Meflin and Cancer Discovery states: as described.
- Repository data: HPA shows no IHC for LRRC15 or IFITM5; all surface-screen ranks match.
- Wording rules: no AI model or company named, no "not a scientist", no "died".

**Literature map**
- Every number reproduced exactly by rerunning `tools/literature_map.py`. The regenerated outputs are identical to the committed files.
- Wilson CIs 7.7–9.8% and 0.9–1.2%; 8.4-fold.
- Other checks:
  - SARC028: 1 of 22.
  - MSK: MDM2 14% of 66.
  - PPTP excluded osteosarcoma xenografts for very low TP53.
  - pFAK: 33 of 53 (62%).
  - Defactinib accelerated approval: May 8, 2025, avutometinib co-pack.
  - NCT07743554: not yet recruiting.
  - NCT05252416: terminated.
  - About 10 MDM2-inhibitor trials in other sarcomas: 12 found, none in osteosarcoma.
  - No DKN-01, IL-6 or IL-1 blocker osteosarcoma efficacy trial.
- Consistent with SUMMARY.md items 4 and 6.
- Wording rules: clean.

## Verdict per file

- **reports/Whats new in osteosarcoma research.md:** clean after fixes 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12. Fixes 1–5 matter most. Fix 4 also applies to SUMMARY.md item 1.
- **reports/Osteosarcoma literature map.md:** clean after fixes 13, 14, 15, 16, 17. All its computed numbers reproduce exactly.

## Appendix M6: fixer report

### Fixes applied from audit a6 (December 2, 2026)

Files edited: `reports/Whats new in osteosarcoma research.md`, `reports/Osteosarcoma literature map.md`. One change-log entry was added to each, matching the oldest-first style. No git commands were run and no build scripts were run.

#### Applied

- **1** (Whats new, Summary). ARTEMIS-011 is now described as "randomised, open-label phase 3 trial in China … given after at least two earlier treatments … against 1.4 with gemcitabine–docetaxel, with heavier side effects; whether it helps patients live longer is not yet known." Verified against the PMID 42933637 abstract.
- **2** (Whats new, Summary). "so the trials already testing it look well aimed" is replaced by "That supports the rationale for the LRRC15 trials, though protein in relapsed and metastatic tumours, which those trials treat, is less well measured."
- **3** (Whats new, Summary and "What should change" item 6). MYC amplification is now "A 2025 study reports … (not reproduced in this project's own later test of 79 TARGET patients; see *Do the leads predict survival*)". Item 6 says the same. Table item 4 is left as it was, because it is already an attributed, sourced report of the study.
- **4** (Whats new, Summary). The sentence now reads: "of 99 patients whose relapse was confined to the lungs and surgically removed and who then joined its phase 2 trials, only about one in five stayed free of a further relapse or other event a year later. That is a figure for that trial group, not a prognosis for any individual child". Verified against the medRxiv API: LOOR-FSR, three COG phase 2 single-arm trials, 12-month EFS 22%, still v1 with published = NA. The auditor's word "first" recurrence was left out because the abstract does not clearly define the cohort that way.
- **5** (Whats new, New trials). The intro now says the four trials "were in the trial data file (`data/osteosarcoma_trials.csv`) but not discussed in any report or note at the time of the scan". This was verified without git: all 4 NCT IDs are in the file, the file was last modified on 2026-11-14 (before the November 19 scan), and the scan note says "do not appear in any report or note".
- **6** (Whats new, DKK1 row). The Effect column now reads: "Correlative support from one preprint; this project's own later tests found no convincing link with survival in 85 TARGET patients, and tumour DKK1 RNA did not go with faster relapse in 59 dogs". Verified against Do the leads predict survival (DKK1 RNA, n = 85) and engine cycle 13 (HR 0.92, refuted).
- **7** (Whats new, LRRC15 trials). NCT07272642 is now "an imaging study of the same antibody (LNTH-2403) in adults with four carcinomas and not osteosarcoma, is not yet recruiting". Verified live: conditions CRC/HNSCC/NSCLC/TNBC, age 18+, 1 site in Australia. "First-in-human" was left out to avoid confusion with Lu-TARGO.
- **8** (Whats new, IL-15 dogs). Now "did worse than historical controls, and the trial was halted for futility". Verified against PMID 41209004.
- **9** (Whats new, SBRT). Now "grade 3–4 pneumonitis 4/18". Verified against PMID 41325874.
- **10** (Whats new, Listeria-HER2). Now "authors report delayed progression and longer survival in 5 of 15 (single arm, no control)". Verified against PMID 42291138.
- **11** (Whats new, Summary). PTK7 is now "detected only in two patient-derived xenografts (by staining) and two cell lines". Verified against protein_check.md: the cell lines were tested by western blot.
- **12** (Whats new, NCT07596693). Added "adults 18–70, one site in China". Verified live.
- **13** (Lit map, cyclin E1 row). Now "None specific to osteosarcoma; BLU-222 (NCT05252416) was terminated, but basket trials of INX-315 (NCT05735080, adults) and the PKMYT1 inhibitor lunresertib (NCT04855656, from age 12) accept any advanced solid tumour with CCNE1 amplification (see engine cycle 7)". Verified live: both recruiting, with CCNE1-amplified any-solid-tumour eligibility; INX-315 is 18+ and started 2023-03-28, lunresertib is 12+.
- **14** (Lit map, Finding 3 and DKK1 grant cell). The Einstein R01 is now in the past tense ("ran from 2021 to June 2026"). Added R37 "to 2030" and R21 "to December 2027". The DKK1 grant cell is now "1 current: R21, Texas A&M (to December 2027); an Albert Einstein College of Medicine R01 ran 2021 to June 2026". Verified against RePORTER: R01CA262802 ends 2026-06-30 with last award FY2025; R21 ends 2027-12-31; R37 ends 2030-08-31.
- **15** (Lit map, Finding 3 and "What this changes"). Added the Texas A&M canine DKK1 morpholino intended for pet-dog trials (confirmed in the R21 abstract on RePORTER) and engine cycle 13's 59-dog result with its "does not test whether blocking DKK1 helps" caveat. The next step "testing DKN-01 in dogs" is now "testing a DKK1 blocker in dogs (DKN-01, or the canine morpholino once ready)", in line with the pet-dog brief.
- **16** (Lit map, IL-6 row). Now "One phase 1 immunotherapy combination trial for adults with several cancers, including bone sarcoma (NCT04616248), gives tocilizumab in one cohort; the registry does not say why". Verified live.
- **17** (Lit map, FAK verdict). "most immediately actionable" is now "the most immediately testable in animals".

#### Not applied

None.

#### Cross-file edits

- **File:** `SUMMARY.md`, item 1, line 19.
  - **Exact current text:** `   - A Children's Oncology Group preprint of 99 patients finds that only about 1 in 5 stays relapse-free a year after lung metastases are removed, and that modest gains will need randomized trials.`
  - **Exact replacement:** `   - A Children's Oncology Group preprint reports that, of 99 patients whose relapse was confined to the lungs and surgically removed and who then joined its phase 2 trials, only about 1 in 5 stayed free of a further relapse or other event a year later. This describes that trial group, not the outlook for any individual child. Its authors conclude that modest gains will need randomized trials.`
  - **Reason:** Finding 4. The figure applies only to patients whose relapse was confined to the lungs, was surgically removed, and who were enrolled on COG phase 2 trials (medRxiv 10.64898/2026.11.13.26368045 v1). As currently worded, a parent of a child with lung metastases at diagnosis could read it as their child's odds. The new wording also says "reports" rather than "finds", to match the preprint label.
- **Optional, from finding 1 (the auditor flagged it but gave no replacement):** `docs/index.html` contains the line "beat chemotherapy on progression-free survival in a relapse trial". The auditor judged that this line is at least explicit about PFS. No exact replacement is proposed here. If the owner wants it tightened, add "open-label, in China, after two or more earlier treatments; survival benefit not yet shown" to match the report.
