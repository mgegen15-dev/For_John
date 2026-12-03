# Open pet-dog osteosarcoma data with outcomes: scan for "For John"

*Scanned December 3, 2026. Sources: NCBI E-utilities (GEO `db=gds`, SRA), GEO series-matrix headers (read up to `!series_matrix_table_begin`), Europe PMC REST (full-text XML and the `/supplementaryFiles` bundle), and the supplementary spreadsheets themselves. Every count below was recomputed from those sources unless a row says **search-only**. Nothing in the repository was changed.*

## Headline

The outcome data that the research queue (item 25) said could not be obtained **is openly available**. Per-dog disease-free interval (DFI) and survival for all 186 COTC021/022 dogs in GEO GSE238110 sit in the paper's Supplementary Data 1 (Mannheimer et al., *Commun Biol* 2023, PMID 37591946, PMC10435536).
- **Matching:** every one of the 186 IDs matches a GEO sample (supplement ID 102 = GEO `COTC022-0102`).
- **Events:** 143 relapses or metastases (DFI events) and 124 deaths.
- **Download route:** this session could not open the publisher's site or the PMC `/bin/` links (the latter return a reCAPTCHA page). The supplements download from Europe PMC's `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10435536/supplementaryFiles` endpoint.

A 2026 *Clin Cancer Res* paper (Garg et al., PMID 42018306, PMC13430567) goes further. It publishes **per-dog gene-level copy-number calls (KIT, PDGFRA, KDR, MYC and about 80 other genes) with DFI and survival** for the same dogs whose genomes the scope report found:
- 55 deep tumour–normal genomes (PRJNA1374203);
- 209 shallow genomes (PRJNA1367604).

It also gives DFI for the COTC026 and COTC030 dogs, which makes two more RNA-seq series usable (GSE318201, GSE304066).

## Table of sources checked

"Outcome n" means dogs in that dataset with a per-dog outcome we could verify in an open file. Event counts are DFI events (relapse or metastasis) unless stated.

| Source / accession | What it is | Dogs (n) | Data type | Outcome available (type; n with known outcome) | Overlap with data already used | Access | URL checked |
|---|---|---|---|---|---|---|---|
| **GEO GSE238110** + Mannheimer 2023 Suppl. Data 1 (also Patkar 2024 *Clin Cancer Res* Table S10; Garg 2026 Table S2) | COTC021 (sirolimus arm; 93 dogs) and COTC022 (standard care; 93) treatment-naive primary tumours | 186 (counts file also has 12 metastasis columns) | Bulk mRNA-seq; raw count matrix (6.2 MB, about 37,950 genes; DKK1, PTK2, IL1A, IL1B, IL6, CXCL8, VEGFA, KDR, PDGFRA, KIT, CD68, CD163, CD3E and CD8A all present) | DFI + censor, overall survival + censor, arm, ALP; **186/186** (143 DFI events, 124 deaths). DFI values are identical across all three papers for all 186 dogs (our check) | None with GSE180303. Same dogs as the scoped genomes: 34 in PRJNA1374203, 121 in PRJNA1367604 (155 of 186 in either) | Open | ftp.ncbi.nlm.nih.gov/geo/series/GSE238nnn/GSE238110; europepmc …/PMC10435536/supplementaryFiles |
| **Garg 2026 *Clin Cancer Res*** Tables S2, S3, S8 (PMC13430567) | Multiomic COTC021/022/026/030 study: copy number from WGS, WGBS, RNA | 299 trial dogs in S2 (plus 4 control bones); S3 = 55 discovery dogs; S8 = 209 expansion dogs | Per-dog gene-level CNV/SNV/SV calls (S3: 92 genes; S8: 82 genes incl. KIT, PDGFRA, KDR, MYC, CCNE1, MTAP; **not VEGFA**); purity and ploidy (S3); blood monocyte count; TME subtype | DFI + censor and survival + censor. S2: 295 dogs with DFI. S3: 55/55 (49 DFI events). S8: 208/209 DFI-evaluable (160 events) | Same dogs as PRJNA1374203 and PRJNA1367604, but the calls and the outcome link are new. 186 of S2 = GSE238110 | Open (CC-BY supplement) | europepmc …/PMC13430567/supplementaryFiles |
| **GEO GSE318201** (COTC026) | Standard care then Listeria HER2 vaccine (ADXS31-164); primary tumours | 69 | mRNA-seq; raw counts (2.8 MB) | DFI via Garg S2: **61/69** (50 events). Trial paper PMC11997493 is not open as full-text XML | 61 dogs also in PRJNA1367604 | Open | ftp…/GSE318nnn/GSE318201 |
| **GEO GSE304066** (COTC030) | Inhaled IL-15 + amputation + carboplatin; primary tumours | 26 | mRNA-seq; raw counts (1.0 MB) | DFI via Garg S2: **24/26** (19 events). Trial paper (PMID 41209004) says data are available on request | 24 dogs also in PRJNA1367604 | Open | ftp…/GSE304nnn/GSE304066 |
| GEO GSE313593 | NanoString Canine IO panel; COTC021/022 primary tumours and metastases at necropsy | 39 (114 samples: 91 metastasis, 23 primary) | Targeted immune RNA panel | DFI via Garg S2: 30/39 (29 events) | 20 dogs in GSE238110 | Open | ftp…/GSE313nnn/GSE313593 |
| GEO GSE311005 | WGBS of COTC021/022 primary tumours | 57 tumours + 4 normal bones | DNA methylation | DFI via Garg S2: 57/57 (50 events) | 50 dogs in GSE238110; 29 in PRJNA1374203 | Open | ftp…/GSE311nnn/GSE311005 |
| **SRA PRJNA613479** + Das 2021 *Commun Biol* Suppl. Data 2 (PMC8505454) | Colorado State tumour WES (normals in PRJNA503860) | 26 (27 WXS runs) | WES; the paper's supplement gives SNVs and GISTIC CNV | DFI (days), metastasis date, survival, final status, ALP, monocytes: **26/26** (22 died of disease) | Not in the scope report (it covered WGS only). The same supplement also covers the GSE180303 trial dogs (already used) | Open | eutils SRA runinfo; europepmc …/PMC8505454/supplementaryFiles |
| GEO GSE24251 + Das 2021 Suppl. Data 2 | Colorado State archive, Affymetrix Canine 2.0 (same platform as GSE180303) | 15 | Expression array | GEO titles give DFI <100 vs >300 days; Das gives exact DFI for **15/15** (all died of disease) | IDs differ from GSE180303 and GSE76127 | Open | ftp…/GSE24nnn/GSE24251 |
| GEO GSE76127 (COS33) | Colorado State archive tumours (COXEN validation set), Affymetrix Canine 2.0 | 33 | Expression array | GEO says "available clinical outcome data", but none is in the matrix. Das S Data 2 IDs do not match the GEO patient numbers; **0 verified** | Separate from GSE180303 | Open data; outcome not open | ftp…/GSE76nnn/GSE76127 |
| GEO GSE14033 | Utrecht, 1996–2003; cDNA two-colour array, 20,313 genes | 32 | Expression array | Survival time in days in characteristics: **32/32** (16 short <6 months, 16 long); censoring not stated | None. The repository already found no IL1B, IL6 or CXCL8 probes on this platform | Open | ftp…/GSE14nnn/GSE14033 |
| GEO GSE27217 | Colorado State cell lines plus tissues | 6 tumour tissues (28 cell lines excluded) | Expression array | Survival (months) on most samples, mostly cell lines | None | Open | ftp…/GSE27nnn/GSE27217 |
| GEO GSE240033 (VIGOR) + GSE239948 (CCOGC) | Neoadjuvant oncolytic VSV trial; CCOGC tumour bank | 23 dog IDs (34 OS tissues; cell lines and skin excluded); 43 | mRNA-seq | Paper (PMC10641240) states per-dog survival in Table S2 (PDF) and progression-free survival for 23 CCOGC dogs (Fig. S8). **Not verified:** Europe PMC supplement endpoint returned HTTP 500 | None | Open RNA; outcome in PDF | ftp…/GSE240033, GSE239948 |
| GEO GSE295311 | GeoMx spatial TMA, trial-linked | 16 dogs (8 high DFI, 8 low DFI) | Spatial RNA (FFPE) | DFI tertile groups only | Unclear | Open | GEO acc.cgi text |
| GEO GSE299494 | Visium spatial | 11 dogs (14 sections) | Spatial RNA | Paper (PMC13421649) has 7 supplemental data files; not opened | None | Open | ftp…/GSE299494 |
| GEO GSE87649 / SRA PRJNA345482; GSE199489; GSE155646; GSE252470; GSE111637/8; GSE118130; GSE16087; GSE63476; GSE309676 | Small tumour RNA, array CGH, single-cell or non-tumour sets | 3–33 each | Various | None in GEO characteristics (GSE63476 has only serum ALP group) | None | Open | ftp series-matrix headers |
| GEO GSE52147 (and sub-series) | Germline SNP arrays: greyhound, rottweiler, Irish wolfhound | 570 | Germline genotypes | Case/control only | None | Open | ftp…/GSE52147 |
| ICDC (caninecommons.cancer.gov): COTC022, OSA01, OSA03 | NCI Integrated Canine Data Commons | **Search-only:** OSA01 = 59 dogs (WGS 24, WXS 13, RNA 54); COTC022 = trial clinical data; OSA03 = WGBS | Clinical, WGS/WXS, RNA, WGBS | **Search-only:** COTC022 clinical data are cited as on ICDC by Patkar 2024 | OSA01 = PRJNA525883 (already scoped); COTC022 overlaps everything above | **Search-only:** "all data in the ICDC are open-access" | **Blocked** (proxy 403); WebSearch summaries only |

## Ranked shortlist

1. **GSE238110 with per-dog DFI and survival** (Mannheimer 2023 Supplementary Data 1; the same values are in Patkar 2024 Table S10 and Garg 2026 Table S2).
   - **Size:** 186 dogs, 143 DFI events, about 2.4 times cycle 13's 59 dogs and 47 events.
   - **Leads it tests:** the IL1B, IL6 and CXCL8 inflammation score (direct replication of queue item 25); DKK1; PTK2 (FAK); macrophage and T-cell scores (CD68, CD163, CD3E, CD8A).
   - **Adjustments:** arm (sirolimus or standard care) and ALP are included.
   - **Overlap:** none with GSE180303, so it is a true second cohort.
2. **Garg 2026 Tables S3 and S8: per-dog copy-number calls plus outcome.**
   - **Size:** 55 + 209 = 264 dogs, 209 DFI events (49 + 160).
   - **Leads it tests:** KIT, PDGFRA and KDR gain and MYC against DFI and survival, with no compute needed. Our count of dogs called amplified: KDR 102 of 209 in S8 and 22 of 55 in S3; KIT and PDGFRA are almost the same.
   - **Caveat:** the three genes are called nearly together, so they act as a single amplicon.
   - **Gap:** VEGFA is not in the gene list, so VEGFA copy number still needs the WGS re-analysis.
   - **Cross-reference:** gives the cycle 15 MYC question a dog copy-number arm.
3. **GSE318201 (COTC026; 61 dogs with DFI) and GSE304066 (COTC030; 24 dogs with DFI), outcomes from Garg S2.**
   - **Use:** independent validation of any RNA signal from item 1, about 85 dogs in all.
   - **Caveat:** these dogs also got a vaccine or IL-15, so each trial should be analysed separately.
4. **PRJNA613479 WES (26 dogs) and GSE24251 (15 dogs) with exact DFI from Das 2021 Supplementary Data 2.**
   - **Use:** a small Colorado State cohort, separate from COTC.
   - **GSE24251:** same array platform as cycle 13, so the cycle 13 scores carry over directly, but n is only 15.
   - **WES:** gives tumour-only copy number with outcome.

## Blocked hosts

- **Refused by the proxy (403, "no rule or network setting allows this host"):**
  - NCI and CRDC: caninecommons.cancer.gov (also fails DNS through WebFetch), datacommons.cancer.gov, hub.datacommons.cancer.gov, caninecommons-dev.cancer.gov, ccdi.cancer.gov, www.cancergenomicscloud.org.
  - Repositories: zenodo.org, figshare.com.
  - Publishers: academic.oup.com, www.frontiersin.org, www.cell.com.
- **Reachable but unusable:**
  - pmc.ncbi.nlm.nih.gov `/bin/` supplement links return a reCAPTCHA page.
  - Europe PMC `/supplementaryFiles` for PMC10641240 returned HTTP 500.
  - www.biorxiv.org returned 429.
- **Reachable:** eutils.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov, ftp.ncbi.nlm.nih.gov, www.ebi.ac.uk (Europe PMC), aacrjournals.org, api.figshare.com.

## Notes and caveats

- **Arm labels disagree.**
  - Mannheimer labels all 93 COTC021 RNA-seq dogs "Rapa".
  - Garg S2 lists COTC021 as 53 "SOC + Sirolimus" and 44 "SOC".
  - Check the arm before adjusting for it.
- **Censor coding:** 1 = event in all three COTC tables (consistent between Mannheimer and Patkar for 186/186). Garg's DFI is defined as "sx to off study".
- **Gene IDs:** GSE238110, GSE318201 and GSE304066 counts use gene symbol plus a numeric suffix (e.g. `DKK1_3`). GSE238110's count file has 198 sample columns: 186 tumours plus 12 metastases.
- **Supplement files read in this scan:**
  - Mannheimer MOESM4 (sheet "Figure S1");
  - Garg Tables S2, S3 and S8;
  - Patkar Table S10;
  - Das MOESM4 ("S Data 2").
  - All are under `/tmp/claude-0/-home-user/f08cabaf-a7e0-5ade-8af3-ad70aa01bfdf/scratchpad/supp2/`.
