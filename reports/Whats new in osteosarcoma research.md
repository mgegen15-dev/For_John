# What's new in osteosarcoma research

*A scan of papers, preprints and trials from June 1, 2025 to November 19, 2026, checked against
this project's reports and leads, plus a protein-level check of the new surface targets. Built
November 19, 2026 from PubMed, Europe PMC, bioRxiv/medRxiv, ClinicalTrials.gov API v2 and the
Human Protein Atlas. Working notes: `research_notes/Whats new/scan_2025-06_to_now.md` and
`research_notes/Surface targets/protein_check.md`.*

## Summary

The biggest news is a randomised, open-label phase 3 trial in China, in relapsed or refractory osteosarcoma, in which a drug aimed at
B7-H3, given after at least two earlier treatments, held off progression for a median 5.5 months against 1.4 with
gemcitabine–docetaxel, with heavier side effects; whether it helps patients live longer is not yet known. A preprint
(not yet peer-reviewed) from the Children's Oncology Group reports that, of 99 patients whose relapse was confined to
the lungs and surgically removed and who then joined its phase 2 trials, only about one in five stayed free of a
further relapse or other event a year later. That is a figure for that trial group, not a prognosis for any individual child, and its
authors conclude that only randomised trials can detect modest gains. LRRC15, the top hit in our surface-target
screen, now has protein evidence from three independent 2026 studies (two in patient tumours, one in
patient-derived xenografts), adding to a 2020 staining study of 69 tumours. That supports the rationale for the
LRRC15 trials, though protein in relapsed and metastatic tumours, which those trials treat, is less well measured.
The other RNA leads are weaker than they looked: PTK7 has been detected only in two patient-derived xenografts
(by staining) and two cell lines, and in no series of patient tumours, and we found no published measurement of IFITM5 or ADAM12
protein in human osteosarcoma tissue (PubMed, November 2026). A 2025 study reports that MYC amplification predicts poor
survival (not reproduced in this project's own later test of 79 TARGET patients; see *Do the leads predict survival*),
and a preprint reports that cell lines from MYC-driven mouse tumours resist cabozantinib in the laboratory, which any test of our kinase-pill lead
needs to account for.

**How to read the labels.** Key numbers carry one of these tags:
- **(registry)**: read directly from an official registry or database (ClinicalTrials.gov, PubMed
  counts, Human Protein Atlas).
- **(paper, full text)**: we read the full paper.
- **(paper, abstract only)**: we read only the abstract. Preprints are marked **(preprint, abstract
  only)** and are not peer-reviewed.
- **(press release only)**: the only source is a company or press page.
- **(our calculation)**: computed by us from the sources or this repository's data.

## The five items most likely to change what this project says

| # | Item | Source | Label | Affects | Effect |
|---|---|---|---|---|---|
| 1 | **ARTEMIS-011.** B7-H3 ADC risvutatug rezetecan vs gemcitabine–docetaxel after ≥2 prior lines, 80 vs 42 patients: median PFS **5.5 vs 1.4 months, HR 0.33**; grade ≥3 treatment-related events 93% vs 83%, serious 64% vs 29%; overall survival immature | Ann Oncol, Oct 2026, PMID 42933637 | (paper, abstract only) | Landscape and gaps report (says "no journal paper yet"); pooled controls; trials landscape; leads 5 and 6 (antigen-directed drugs) and lead 7 (randomising in relapse) | **Strengthens** the antigen-directed route and randomising in relapse. Open-label, run only in China |
| 2 | **COG resected lung-only relapse benchmark.** 99 patients from three phase 2 trials: 12-month event-free **22% (95% CI 15–31%)**, median EFS 4.8 months; early relapse (within 2 years) worse | medRxiv, Nov 16, 2026 | (preprint, abstract only) | Landscape report and pooled controls (quote AOST0221's 20%, 10–34%, n = 42); lead 7 | **Strengthens** lead 7: the authors themselves say smaller effects "will require randomization" |
| 3 | **LRRC15 protein confirmed** in 18 paediatric primaries (median H-score 113.5), across a spatial cohort that includes relapses, and in 22 PDXs by mass spec; expert workshop names an LRRC15 ADC with an osteosarcoma-suited payload as promising | Clin Cancer Res 2026; Nat Commun 2026; Cell Rep 2026; Br J Cancer 2026 | (paper, full text) ×3; workshop (paper, abstract only) | Surface report; lead 5 (LRRC15) | **Strengthens** LRRC15 |
| 4 | **MYC.** Amplification in 16% of 105 patients, 3-year survival 27% vs 74% (adjusted HR 3.4); MYC-driven mouse osteosarcoma cells about 8-fold more resistant to cabozantinib in vitro | Cancer 2025, PMID 41199591; bioRxiv Sep 2026 | (paper, abstract only); (preprint, abstract only); fold change (our calculation) | Kinase-pill report; lead 2 | **Complicates** lead 2: amplification studies of pill benefit should record MYC |
| 5 | **PEPN1924 published.** T-DXd: 41 of 50 relapsed tumours passed a lenient HER2 IHC screen, 1 of 9 treated had stable disease past 24 weeks | JCO Oncol Adv 2025, PMID 42131734 | (paper, abstract only) | Landscape report, which cites the preclinical paper (PMID 40911899) for this result | **Strengthens** the surface report's view of HER2; citation fix |

## Everything else worth knowing, by lead

"In repo" means the source already appears somewhere in this repository; "new" means it does not.

| Item | Source | Label | Lead or report | Effect | In repo? |
|---|---|---|---|---|---|
| JCOG0905: adding ifosfamide for poor responders did not help (103 randomised; DFS HR 1.05, 95% CI 0.55–1.98) | JCO 2025, PMID 40138604 | (paper, abstract only) | Trials landscape (randomised-trial count) | Confirms EURAMOS-1 | Data tables only |
| CabOSTar cabozantinib maintenance: results posted, 10 patients, efficacy "not collected and analyzed" | NCT06341712 | (registry) | Kinase-pill report; lead 2 | No usable efficacy data | Termination noted; results posting new |
| Real-world TKIs in Turkey: median PFS 4.4 months in osteosarcoma (72 bone-sarcoma patients) | JCO Glob Oncol 2026, PMID 42715501 | (paper, abstract only) | Kinase-pill report | Consistent with "works briefly" | Data tables only |
| Genomic-subtype umbrella pilot: 19 patients, median PFS 50 days | NPJ Precis Oncol 2025, PMID 41372533 | (paper, abstract only) | Lead 2, gaps report | Feasibility only | Data tables only |
| SBRT plus checkpoint inhibitor: median PFS 5.68 months in 18 patients, grade 3–4 pneumonitis 4/18 | Int J Radiat Oncol Biol Phys 2026, PMID 41325874 | (paper, abstract only) | Landscape (immunotherapy) | Retrospective, non-randomised comparison | Data tables only |
| Olaparib + irinotecan, AcSé-ESMART: ORR 9.1% in 70; one osteosarcoma partial response | Clin Cancer Res 2026, PMID 41591981 | (paper, abstract only) | Landscape (DNA repair) | Minor | Data tables only |
| Dogs: palliative radiation + Listeria-HER2: authors report delayed progression and longer survival in 5 of 15 (single arm, no control) | Mol Ther Oncol 2026, PMID 42291138 | (paper, abstract only) | Landscape (OST-HER2 paragraph) | Small, uncontrolled signal | Data tables only |
| Dogs: histotripsy ablation caused immune activation; "a subset" outlived expectations | Cancers 2026, PMID 42588726 | (paper, abstract only) | Dog genome / comparative work | Context | Data tables only |
| Dogs: inhaled IL-15 after amputation did worse than historical controls, and the trial was halted for futility; IL-6 rose after surgery | Front Immunol 2025, PMID 41209004 | (paper, abstract only) | Lead 1 | Supports lead 1 | Discussed |
| PDX surface proteomics: ROR2 and TMEM119 nearly absent from 25 and 22 normal paediatric tissues by IHC | Cell Rep 2026, PMID 42647168 | (paper, full text) | Surface report | New targets; our filter wrongly dropped TMEM119 | Data tables only |
| CADM1 ADC: all six CADM1-positive PDXs responded, three completely | Mol Cancer Ther 2026, PMID 41517891 | (paper, abstract only) | Surface report | New target with a drug | Data tables only |
| B7-H3 ADC vobramitamab: active in paediatric xenografts, response not linked to B7-H3 level | Clin Cancer Res 2026, PMID 41941262 | (paper, abstract only) | Surface report | Caution: antigen level may not predict ADC benefit | Data tables only |
| Meflin (ISLR) ADC in recurrent-like osteosarcoma models | Oncogene 2025, PMID 41120731 | (paper, abstract only) | Surface report | Context | Data tables only |
| Workshop priorities: LRRC15 ADC, SMARCAL1, KIF18A, eIF4A1, RUNX2, MYC | Br J Cancer 2026, PMID 42613365 | (paper, abstract only) | Lead 5 (LRRC15); landscape | Independent support for LRRC15 | Data tables only |
| SMARCAL1 germline variants in 1.8–3% of osteosarcoma patients across four cohorts | JCO 2025, PMID 41066719 | (paper, abstract only) | Landscape (biology) | New predisposition gene and target | Not discussed |
| Early vs late osteoblast-like epigenetic states with different drug responses | Cancer Discov 2026, PMID 41037662 | (paper, abstract only) | Literature map; surface report | Context | Data tables only |
| Metastases and treated tumours lose the osteoblastic cell state (24 tumours) | bioRxiv Jun 2026 | (preprint, abstract only) | Surface report (IFITM5); lung report | Weakens IFITM5 for metastatic disease (our inference) | New |
| International working group: pre-treatment ctDNA "positioned for clinical implementation" | NPJ Precis Oncol 2026, PMID 42086782 | (paper, abstract only) | Lead 8 | Supports lead 8 | Data tables only |
| Plasma DKK1 fell 12.4% per 30 days on treatment (34 patients); tumour DKK1 linked to worse OS (HR 1.35 per SD) | medRxiv Nov 2026 | (preprint, abstract only) | Lead 4 | Correlative support from one preprint; this project's own later tests found no convincing link with survival in 85 TARGET patients, and tumour DKK1 RNA did not go with faster relapse in 59 dogs | New |
| Lung fibroblasts build an inflammatory niche; doxorubicin switches on an IL-1β/COX-2 loop | Research Square, Jul 2025 (doi 10.21203/rs.3.rs-7037095/v1) and Aug 2026 (doi 10.21203/rs.3.rs-10122129/v1) | (preprint, abstract only) | Lead 1 | Mechanistic support | New |
| KIF18A inhibitor active in genome-doubled osteosarcoma cells and xenografts | Cancer Biol Ther 2026, PMID 42328720 | (paper, abstract only) | Landscape (new targets) | Matches workshop priority | Data tables only |

## New trials

Of 49 new interventional ClinicalTrials.gov records naming osteosarcoma since June 1, 2025, most
were already discussed in this repository's reports or notes (registry). Four were in the trial data file
(`data/osteosarcoma_trials.csv`) but not discussed in any report or note at the time of the scan:

| Trial | What | Status (registry, November 19, 2026) |
|---|---|---|
| FIERCe, NCT07227571 | FOLR1 CAR-T cells for relapsed or refractory osteosarcoma (Fred Hutch), ages 1–75 | Recruiting since January 2026 |
| NCT07596693 | KXV01, a TCR delivered by in-body lentivirus, solid tumours "including osteosarcoma", adults 18–70, one site in China | Recruiting |
| NCT07774533 | B7-H3 nanobody PET scan in osteosarcoma (Peking University First Hospital) | Recruiting; primary completion August 2026 |
| NCT07787429 | Mifamurtide vs sorafenib in high-risk osteosarcoma (Poland), 40 planned | Recruiting |

FOLR1 ranks 1,924th of 2,434 in our RNA screen (17.8 TPM, 77% of tumours; our calculation), so
FIERCe will be a real-world test of whether a low RNA rank rules a target out.

## Part A: do the surface targets exist as protein?

Our screen ranked targets from RNA. We checked each lead against the Human Protein Atlas and the
published staining literature. HPA has no sarcoma tissue, so it speaks only to normal tissue, and
it has **no tissue staining at all for LRRC15 or IFITM5** (registry). (HPA does list LRRC15 as "tissue enriched: skin", apparently from non-staining data, so it has some protein-level annotation, but no staining.)

| Target | Protein in osteosarcoma | Normal-tissue safety picture | Verdict | Cheapest next experiment |
|---|---|---|---|---|
| **LRRC15** | 63 of 69 tumours stained, 51 (74%) at 2+ or 3+ (paper, abstract only; percentage our calculation); 18 paediatric primaries, median H-score 113.5 (paper, full text); seen by staining across a spatial cohort that includes relapses, and by mass spec in 22 PDXs (paper, full text) | Mouse tissue: only hair follicles, marrow stem cells and osteoblasts, none in brain, heart, lung, liver or kidney (paper, full text). In 85 adults the earlier LRRC15 ADC, ABBV-085, caused payload-type side effects (fatigue, nausea, poor appetite); 4 partial responses among 20 osteosarcoma or UPS patients (paper, abstract only) | **Strong** for primary tumours; **partial** for metastases, relapses and normal bone | Stain paired primary, lung metastasis and relapse samples plus children's growth plate and marrow. First ask the SOT106 and Lu-TARGO sponsors to publish their screening data |
| **PTK7** | Two PDXs (one from a relapse) and two cell lines positive, four models in all (paper, full text); named in the PDX mass-spec ranking (paper, full text). **No series of patient tumours** | Children's normal-tissue array negative or weak in every organ (paper, full text); adult HPA staining weak to moderate in most tissues, which HPA rates as poorly matching RNA (registry). The PTK7 ADC cofetuzumab caused grade ≥3 neutropenia in 25%, plus hair loss and nausea (paper, abstract only) | **Partial** | Stain an osteosarcoma tissue array with the PTK7 test and cut-off used in the lung-cancer trials |
| **IFITM5** | **No published measurement** in human osteosarcoma tissue (PubMed, November 2026; the only protein data are a western blot of transfected SaOS-2 cells); one group could not find a validated antibody (paper, full text) | Unknown; bone is missing from GTEx and HPA, and it is an osteoblast protein. A preprint finds metastases lose the osteoblast state (preprint, abstract only) | **Absent** | RNA in-situ staining of tumours, metastases and children's growth plate, since no antibody is ready |
| **ADAM12** | **No published measurement** in human osteosarcoma tissue (PubMed, November 2026; mouse model only, paper, abstract only) | HPA's three antibodies disagree; one stains brain, gut and kidney strongly; a shed form circulates (registry) | **Absent** | Two antibodies side by side on a tissue array, plus a serum ADAM12 measurement |

Two other proteins look better at protein level than our RNA list suggested. **TMEM119** ranks 5th
overall by RNA but was dropped because HPA gives it low surface confidence (our calculation); a
2026 study shows surface staining in osteosarcoma and little in 21 of 22 normal children's tissues
(paper, full text). **ROR2** (our shortlist rank 55) was nearly absent from 25 normal children's
tissues (paper, full text). Five of our top 25 RNA candidates (MRC2, CD109, EPHB2, EPHA3, EMP3)
were independently found enriched as protein in the PDX study (our calculation from the paper's
text).

**One tissue array would settle most of this:** osteosarcoma primaries with paired lung metastases
and relapses, plus normal growth plate, stained for LRRC15, PTK7, TMEM119 and CD109, with IFITM5 by
RNA in-situ staining. COG's and St. Jude's osteosarcoma arrays already exist.

**LRRC15 trials (registry, November 19, 2026).** Lu-TARGO (LNTH-2403, NCT07357519) recruiting at 2
US sites, from age 12 except its first, adults-only group (registry, December 2, 2026); ZL-6201 (NCT07374848) recruiting at 12 sites in China and the US, record updated
November 18; SOT106 (NCT07801222) still "not yet recruiting", its planned September 30 start not
yet updated. NCT07272642, an imaging study of the same antibody (LNTH-2403) in adults with four carcinomas
and not osteosarcoma, is not yet recruiting. None has posted results.
Company news about SOT106 designations and posters was seen only in search summaries, because the
pages were blocked here, so we do not quote it. Two PTK7 drugs were missing from our surface
report: IDE034, a B7-H3 × PTK7 ADC (NCT07503808, recruiting), and Lilly's LY4175408
(NCT07046923), whose official title now describes it as an ADC targeting PTK7-expressing tumour
cells (registry, December 2, 2026).

## What should change in existing reports

These are the corrections and updates we found. They were applied to the named reports on
November 19, 2026; each report's change log records what changed.

1. **Osteosarcoma research landscape and gaps.** ARTEMIS-011 is now a journal paper (Ann Oncol 2026,
   PMID 42933637); replace "no journal paper yet (press release only)". *Corrected November 19:*
   there is no CI conflict. The abstract gives the progression hazard ratio as 0.33 (95% CI
   0.20–0.55), matching `data/osteosarcoma_relapse_benchmarks_published.csv`; the 0.21–1.23
   interval belongs to the immature overall-survival hazard ratio (0.51).
2. **Same report.** The PEPN1924 result is cited to PMID 40911899, a preclinical paper. Cite the
   trial paper, PMID 42131734 (1 of 9 with stable disease past 24 weeks).
3. **Same report and the pooled control dataset.** The resected lung-relapse benchmark (20%, 95% CI
   10–34%, n = 42, AOST0221) has a larger update: 22% (15–31%), n = 99 (preprint, abstract only).
4. **New surface targets** and **Ranked leads.** NCT07272642 is LNTH-2403, the same antibody as
   Lu-TARGO; drop "could not confirm". Add the LRRC15 protein data; state that IFITM5 and ADAM12
   have no human protein data; note that ADAM12's "Enhanced" HPA grade rests on antibodies that
   disagree; add IDE034 and LY4175408; note cofetuzumab's NCT04189614 was terminated. The "6
   osteosarcoma papers name LRRC15" figure is out of date: PubMed returns 11 for "LRRC15 AND
   osteosarcoma", 7 of them from 2025–26 (registry).
5. **New surface targets.** The HPA surface filter excluded TMEM119, which now has surface staining
   in patient tumours. Consider re-running the shortlist with TMEM119 admitted.
6. **Why kinase-inhibitor pills work.** Add MYC status to the proposed amplification test (lead 2):
   a 2025 study reports that MYC amplification predicts poor survival (this project's later test in 79
   TARGET patients did not reproduce it; see *Do the leads predict survival*), and a preprint reports, in
   cell lines from MYC-driven mouse tumours, cabozantinib resistance (in the mice themselves, cabozantinib-containing regimens still delayed
   progression). CabOSTar's posted results contain no efficacy data.
7. **Osteosarcoma clinical trials landscape.** JCOG0905 (randomised, negative) is one more
   osteosarcoma-only randomised trial to check against the count of 27. *Checked November 19:* it
   is registered only in jRCT (jRCTs031180126), so it is outside ClinicalTrials.gov and not among
   the 27.

## Limits

- Most items were read as abstracts only. We read the full text of four papers: Mooney 2026,
  O'Reilly 2026, Moquin-Beaudry 2026 and Lee 2023.
- About 450 PubMed titles, 100 preprint titles and 63 trial records were screened, out of 2,665
  PubMed osteosarcoma records in the window (query `osteosarcoma[tiab]`, publication dates June 1, 2025
  to November 19, 2026; the same query returned 2,670 on November 20). Single-gene laboratory papers and herbal-compound
  studies were skipped on purpose, so a relevant laboratory paper could have been missed.
- We did not search conference abstract books (ASCO, ESMO, CTOS) directly. Company and trade-press
  pages were blocked from this environment, so the SOT106, ZL-6201 and LNTH-2403 company updates
  were not read.
- The Human Protein Atlas has no sarcoma or bone tissue, and no tissue staining for LRRC15 or
  IFITM5. Its normal-tissue maps are from adults.
- Preprints are not peer-reviewed.
- Counts of "new" vs "in repo" depend on PMID and NCT matching against this repository's files.

## Change log

- **November 19, 2026.** First version. Part B scan of June 1, 2025 to November 19, 2026; Part A
  protein check of LRRC15, PTK7, IFITM5 and ADAM12, with MRC2, CD109, CD248 and B7-H3 for context.
- **November 19, 2026 (later).** The recommended changes were applied to the other reports. Item 1
  corrected: the ARTEMIS-011 abstract's "0.21–1.23" is the overall-survival interval (HR 0.51), not
  the progression one, so the abstract and the data table agree (0.33, 95% CI 0.20–0.55). Item 7
  resolved: JCOG0905 is registered only in jRCT.
- **November 20, 2026 (audit corrections and re-ranking).** The COG 99-patient benchmark is now
  described in the summary as a preprint that "reports", not "confirms". LRRC15 study count and
  PTK7 model count made consistent (PTK7: two PDXs and two cell lines). IFITM5 and ADAM12: "never
  measured" softened to "no published measurement in human osteosarcoma tissue (PubMed, November
  2026)". MYC/cabozantinib resistance described as shown in cell lines; in mice cabozantinib still
  delayed progression. SBRT plus checkpoint-inhibitor series described as retrospective and
  non-randomised. ARTEMIS-011 noted as open-label and China-only. Research Square DOIs added. PubMed
  query stated. Lead numbers updated after the ranked-leads split and re-ranking: ARTEMIS-011 now
  maps to leads 5, 6 and 7 (was lead 5); the COG benchmark to lead 7 (was 6); ctDNA is lead 8 (was 7).
- **December 2, 2026 (deep audit, `research_notes/Audit/audit_M_legacy_reports_2026-12-02.md`).**
  - Summary: ARTEMIS-011 now says open-label, China-only, after at least two earlier treatments,
    against gemcitabine–docetaxel, with survival benefit not yet known. The COG figure is now limited
    to patients whose relapse was confined to the lungs and surgically removed and who joined COG
    phase 2 trials, and is stated not to be a prognosis for any individual child.
  - Summary: "the trials … look well aimed" replaced, since LRRC15 protein in relapses and metastases
    is less well measured. MYC amplification (also in "What should change" item 6) is now a reported
    finding that this project's own survival test did not reproduce. PTK7 cell lines were detected,
    not stained.
  - New trials: the four trials were already in the trial data file, not "since added"; KXV01 ages
    and site added; NCT07272642 described as an imaging study in adult carcinomas, not osteosarcoma.
  - Table: DKK1 preprint effect now notes this project's negative tests; IL-15 dogs compared with
    historical controls; SBRT pneumonitis is grade 3–4; Listeria-HER2 result attributed to the authors.
