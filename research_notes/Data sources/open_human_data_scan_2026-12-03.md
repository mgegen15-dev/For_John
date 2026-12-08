# Open human osteosarcoma datasets not yet used by For John: scan of 3 December 2026

**Scope.** This scan looks for open-access human osteosarcoma tumour data that the project does not already use. It wants RNA or copy number, plus an outcome: survival, event-free survival, or histologic response to chemotherapy before surgery (Huvos grade, or good versus poor response).

**Method.** Every count below was read from the source in this session: GEO series-matrix headers (`!Sample_characteristics_ch1`), the GEO/NCBI E-utilities, the cBioPortal public API, the GDC API, BioStudies/ArrayExpress study JSON, EBI BioSamples records, and Europe PMC full-text XML or supplement files. The repo was treated as read-only.

**Already-used exclusion list.** This is the 218 GEO series that the brief's grep returns from `research_notes` and `data/engine`. It includes GSE21257, GSE14827, GSE42352, GSE33382/3, GSE16091, GSE39055, GSE87624, GSE32981 and GSE14359. Also excluded are TARGET-OS (GDC) and the cBioPortal studies used in cycles 3, 7, 8 and 9.

## 1. Table

"Tumours (n)" counts distinct patients where the patient can be identified. "Outcome n" counts patients with a known value.

### 1a. New and usable: RNA or copy number, plus an outcome

| Source / accession | What it is | Tumours (n) | Data type | Outcome available (type, n known) | Overlap with data already used | Access | URL checked |
|---|---|---|---|---|---|---|---|
| **GEO GSE154540** (Chiba Cancer Center, Japan; PMID 34036394) | Pre-therapeutic biopsies; "CDK4 overexpression predicts resistance to chemotherapy" | **50** (50 distinct chOS IDs) | **Copy number**: array CGH, Agilent 4x44K (GPL5477). Processed log2 ratios are in the 9.9 MB series matrix; raw files are a 441 MB tar | **Chemo response: good 29 / poor 21** (n=50). No survival | None found. Not in the used list; Japanese cohort | Open | ftp.ncbi.nlm.nih.gov/geo/series/GSE154nnn/GSE154540/matrix/ |
| **GEO GSE87437** (Rizzoli IOR samples, M. Serra; submitted via Amsterdam UMC/ITCC; PMID 27898692) | High-grade extremity primary osteosarcomas | **21** (21 distinct itcc IDs) | **RNA**, Affymetrix U133 Plus 2.0 (GPL570); 2.2 MB processed matrix, 88 MB CEL | **Huvos grade for 21: grade 1 = 6, 2 = 6, 3 = 8, 4 = 1; response good 10 / poor 11.** No survival | **Possible overlap:** GSE21257 (used) contains IOR-### Rizzoli samples. The ID schemes differ, so overlap cannot be checked by ID | Open | ftp.ncbi.nlm.nih.gov/geo/series/GSE87nnn/GSE87437/matrix/ |
| **GEO GSE81892** (caArray lau-00212, Baylor/NCI; PMID 16166288) | Osteosarcoma biopsies and resections; "expression profiles that predict response to chemotherapy" | **28 patients** in 34 arrays: 14 patients have a pre-chemo biopsy, 20 arrays are from definitive surgery | **RNA**, spotted cDNA UniGem10K (GPL21943, about 10k genes). **Raw per-sample files only** (125 MB tar); the platform has no data rows | **Response: good 10 / poor 18. Survival: died of disease 12, no evidence of disease 15, alive with disease 1, all with follow-up months (6–60). Metastatic at diagnosis 5/28.** Among the 14 pre-chemo biopsies: good 6 / poor 8 | None found | Open | ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81892/ |
| **GEO GSE253548** (PathWest/Murdoch, Australia; PMID 38966281) | FFPE osteosarcoma with matched normal bone | **47 patients** with tumour RNA (50 tumour and 40 normal samples, 48 patients) | **RNA-seq**, NovaSeq (GPL24676); normalized Salmon counts as an xlsx | **Vital status only, no follow-up time: alive 28 / deceased 19 (n=47).** Treatment field: chemo 24, chemo plus surgery 19, none 4. Ages 10–78 | None found | Open | ftp.ncbi.nlm.nih.gov/geo/series/GSE253nnn/GSE253548/ |
| **ArrayExpress E-MTAB-3034** (Münster/Munich, Poos 2015, PLoS One, PMC4388529) | Pre-treatment biopsies | **44** | **Copy number**, Affymetrix SNP 6.0 (A-AFFY-142). **CEL files only** | **Response (Salzer-Kuntschik grade): good 18 / poor 18 / not available 8** (BioSamples SAMEG187799) | 40 of 44 IDs (OS###) also appear in E-MTAB-4815 (same Smida/Munich group); no overlap with used data | Open, but files are on ftp.ebi.ac.uk (blocked here) | www.ebi.ac.uk/biostudies/api/v1/studies/E-MTAB-3034; www.ebi.ac.uk/biosamples/samples/SAMEG187799 |
| **GEO GSE33153** (Leiden/EuroBoNeT, Kuijjer/Pansuriya; PMID 22454324) | Pre-chemo high-grade biopsies | 32 | **Copy number**, Affymetrix SNP 6.0 (GPL6801); 11 MB processed matrix, 1.0 GB CEL tar | **Huvos for 30: grade 1 = 8, 2 = 4, 3 = 10, 4 = 6, "1 or 2" = 1, "3 or 4" = 1, unknown 2.** Metastasis-free survival can be reached through the linked expression series | **Same patients as used series:** 29 of 32 L-IDs are in GSE42352 (used; "metastasis within 5 yrs" yes 34 / no 19) and 11 are in GSE21257 (used). The new content is **real copy number** for patients already used, not new patients | Open | ftp.ncbi.nlm.nih.gov/geo/series/GSE33nnn/GSE33153/matrix/ |
| GEO GSE8079 (PMID 21691740) | PRAME study | 6 patients, 12 arrays | RNA, Codelink Uniset Human 1 (GPL5380) | 5-year status: dead 5 / alive 1 | None | Open | GEO GSE8079 matrix |

### 1b. New, open, with copy number or RNA but no outcome in the metadata (useful for frequency estimates)

| Source / accession | What it is | Tumours (n) | Data type | Outcome | Overlap | Access | URL checked |
|---|---|---|---|---|---|---|---|
| **ArrayExpress E-MTAB-4815** (Smida 2017, Int J Cancer, PMID 28494505) + **E-MTAB-3998** (Kovac 2015, Nat Commun) | Munich pre-therapeutic biopsies | 160 + 113 individuals; **176 distinct** (97 shared) | Copy number, Affymetrix CytoScan HD. **CEL files only, about 69 MB each (about 11 GB for 160)** | None in the metadata (BioSamples: age, sex, "pre-therapeutic biopsy"). Smida 2017 is not in PMC. The Kovac 2015 supplements hold only summary-level copy number, checked | E-MTAB-3034 shares 40 IDs; no overlap with used data | Open, but files are on ftp.ebi.ac.uk (blocked here) | biosamples SAMEG326846, SAMEG306518; biostudies API |
| ArrayExpress E-MEXP-2688 (Smida 2010, "Prognostic relevance of genomic alterations…") | Pre-therapeutic biopsies, paediatric and adult | 45 (23 CEL files listed) | Affymetrix 10K SNP | The paper reports necrosis and follow-up; the metadata hold only age, sex and histology | Probably the same Munich programme | Open (ftp.ebi.ac.uk) | biosamples SAMEG14957 |
| GEO GSE317512 (PMID 42147718) | Age-stratified primary osteosarcoma | 70 | RNA-seq FPKM (8.1 MB); raw data stated unavailable | None. The matrix has no age or clinical fields; column codes OSBR/OSPR/OSRR are unexplained | None | Open | GEO GSE317512 suppl/ |
| E-MTAB-15886 | Primary osteosarcoma RNA-seq matrix | 30 tumours + 10 non-sarcoma | RNA-seq counts (matrix.txt, 4.8 MB) | None | Unknown | Open (ftp.ebi.ac.uk) | biostudies API |
| GEO GSE12789 / GSE12805 / GSE12512 / GSE12788 (same submitter series) | aCGH and expression | 40 tumours by aCGH (Agilent 105A); 25 tumours by expression (GPL7192); 8 by HD aCGH | Copy number + RNA | None | Probably the same tumours across the four series | Open | GEO matrices |
| E-MEXP-1219 (LSAMP paper, Oslo) | aCGH of osteosarcomas | 36 (+2 normal); sites include lung 9 | BAC aCGH | None | Unknown | Open (ftp.ebi.ac.uk) | biosamples SAMEG12010 |
| E-MTAB-11747 / E-MTAB-11743 (Marseille, ALT/ATRX) | Localized, untreated paediatric high-grade osteosarcoma | 22 (aCGH, Agilent 180K); 12 of them with RNA (HuGene 2.0 ST) | Copy number + RNA | None seen (SDRF blocked) | None | Open (ftp.ebi.ac.uk) | biostudies API |
| GEO GSE99671 | Tumour/normal pairs + FFPE tumours | 33 (18 paired + 15 FFPE) | RNA-seq (SOLiD 5500xl) | None (chemotherapy yes/no for the FFPE set) | None | Open | GEO matrix |
| GEO GSE218035 (PMID 40393983) | Long-read transcriptome | 23 (+13 adjacent normal) | Nanopore RNA (PromethION) | None | None | Open | GEO matrix |
| GEO GSE126209 / GSE337651 / GSE161407 / GSE9654 / GSE12885 (= GSE12830) / GSE218037 / GSE87021 | Small series | 12 / 7 / 10 (methylation 450K) / 10 (aCGH) / 6–7 / 5 patients pre/post chemo / 2 (Paget) | Various | None | None | Open | GEO matrices |
| E-MTAB-9875 (RNOH, Lyskjær 2021) | Methylation arrays for sarcoma classification | 986 tumours of all types; osteosarcoma n **not verified** | 450K/EPIC (copy number can be derived) | None | None | Open (ftp.ebi.ac.uk) | biostudies API |
| E-MEXP-353 | Mesenchymal tumour profiling | 11 osteosarcomas among 96 tumours | RNA, Affymetrix | None | None | Open | biosamples SAMEG10762 |

### 1c. Portals and other sources

| Source | Finding | Access | URL checked |
|---|---|---|---|
| **UCSC Treehouse public compendium** | **Not verifiable: all Treehouse hosts are blocked** by the proxy (403 CONNECT): xena.treehouse.gi.ucsc.edu, treehousegenomics.soe.ucsc.edu and treehouse.gi.ucsc.edu. The osteosarcoma count, data types, outcome fields and TARGET overlap were **not** established. When reachable, check the compendium clinical TSV for `TARGET-40-*` IDs; those duplicate TARGET-OS. Treehouse is RNA-only (TPM) by design and is not known to carry outcomes (unverified) | Open (by repute) | the three hosts above |
| **PedcBioPortal** | **Not verifiable: pedcbioportal.kidsfirstdrc.org is blocked** (403). Study names, counts and outcomes were not established. When reachable, query `/api/studies?keyword=osteosarcoma`, then each study's `clinical-attributes`, and compare patient IDs against `TARGET-40-*`, `os_target_gdc` and `msk_impact_50k_2026` | Open + login tiers | pedcbioportal.kidsfirstdrc.org/api/studies |
| cBioPortal public studies not used in cycles 3/7/8/9 | `sarcoma_msk_2022`: **485 osteosarcoma samples** (460 osteosarcoma + 25 extraskeletal), **mutations + structural variants only, no copy number, no RNA, no outcome**; anonymized IDs (`sarcoma_msk_2022-N`), so overlap with `msk_impact_50k_2026` cannot be checked (same institution, probably large). `pediatric_dkfz_2017` 42, `msk_ch_ped_2021` 59, `sarcoma_ucla_2024` 16: mutations only, no outcome. `mixed_pipseq_2017` 6 patients (OS status 5 deceased / 1 living; mutations only). `pog570_bcgsc_2020` 5 (RNA + copy number + OS, all deceased) | Open | www.cbioportal.org/api |
| NCI GDC | Cases with an osteosarcoma diagnosis: TARGET-OS 305; HCMI-CMDC 1; MATCH-R 1; MP2PRT-ALL 1; TCGA-ACC 1. **Nothing new** | Open | api.gdc.cancer.gov/cases |
| Wu et al. 2020, Nat Commun (MD Anderson; PMC7035358) | The open supplement (Suppl. Data 1) lists 54 patients: vital status dead 37 / alive 17; necrosis % for 48; specimen type metastasis 27 / primary 14 / local recurrence 13; RNA-seq for 52. **Per-patient genomics are controlled** (EGAS00001003247); only summary associations are open | Clinical table open; data controlled | Europe PMC supplementaryFiles |
| Kovac et al. 2015, Nat Commun (PMC4686819) | Supplements hold summary copy-number tables (focal events, GISTIC-type regions) and per-sample mutations; no per-patient copy number or outcome | Open (summary only) | Europe PMC supplementaryFiles |

**Excluded as cell lines, xenografts or models (checked in the matrix):** GSE124768 (PDX), GSE318841, GSE319124 and GSE330883 (model series), GSE197158, GSE241103/GSE241106, GSE305936/GSE305938, GSE307240 (PDX), GSE349980, GSE200529 (PDX), GSE132233, GSE250566, GSE134603/GSE134605, GSE28424/GSE28425, GSE70415, GSE118488, GSE259286, GSE312026 and GSE231852 (mouse). GSE65071 is plasma miRNA. Searches of mixed paediatric and sarcoma series (GSE197147, GSE43209, GSE296487, GSE71118/9/21, GSE293805) found no osteosarcoma.

**Controlled (application needed; not counted).** These holdings come from the repo's own notes and were not re-verified: ega-archive.org and stjude.cloud are blocked, and dbGaP pages return reCAPTCHA.
- dbGaP phs000468: TARGET controlled tier (reads and germline).
- dbGaP phs000699: osteosarcoma genomics, tumour/normal exome/WGS, including Latin American cases.
- dbGaP phs001714: Kids First osteosarcoma treatment-failure series, serial WGS + RNA.
- dbGaP phs002790: CCDI Molecular Characterization Initiative (panel, methylation, fusion RNA).
- EGA EGAS00001000196: Sanger, Behjati 2017, WGS.
- EGA EGAS00001003247: MD Anderson, Wu 2020, WGS/RNA/RPPA.
- EGA EGAS00001003201: paediatric primaries + PDX, WGS/RNA.
- St. Jude Cloud: PCGP osteosarcoma WGS/RNA.

## 2. Ranked shortlist

1. **GSE154540: 50 pre-therapeutic biopsies, copy number (aCGH, processed log-ratios), good 29 / poor 21 response.** This is the best direct test of **cycle 15 and P2/P43**: MYC gain, CCNE1 gain and 9p21 loss against chemo response. Cycle 15 had to use RNA as a stand-in for copy number; this set has real copy number. It also gives at-diagnosis frequencies for **VEGFA/4q12 amplification (P1, kinase-pill lead)** and **CDKN2A/MTAP deletion (cycles 3–5)**. 44K probes is coarse, so focal calls need care.
2. **GSE87437: 21 tumours, U133 Plus 2.0 RNA, Huvos grade + good/poor response.** This is an independent replication of the **MYC-RNA response result (cycle 15)**. It can also test immune and macrophage scores against response (**cycles 14 and 20**) and **LRRC15/PTK7** expression. Possible overlap with the Rizzoli samples in GSE21257 should be checked before pooling.
3. **The Munich copy-number cohort: E-MTAB-3034 (44, SNP6, response good 18 / poor 18) inside E-MTAB-4815/3998 (176 distinct pre-therapeutic biopsies, CytoScan HD).** This is the largest open set of copy number at diagnosis outside TARGET. It suits **frequency estimates for 9p21/MTAP, CCNE1, MYC and VEGFA/KDR/PDGFRA/KIT**, and a second copy-number-versus-response test (n=36). The cost: raw CEL files only, about 11 GB, on ftp.ebi.ac.uk (blocked in this session).
4. **GSE81892: 28 patients, cDNA RNA, response (good 10 / poor 18) and disease-specific survival with follow-up (12 deaths).** This is the only new open set with both response and time-to-death. It can test **"Do the leads predict survival"** and the MYC/response lead. The weaknesses: an old 10k-gene spotted array, only raw per-sample files, and a mix of pre- and post-chemo samples (only 14 pre-chemo biopsies).
5. **GSE253548: 47 patients, FFPE RNA-seq with matched normal bone, vital status (28 alive / 19 deceased).** This is the largest new RNA set with any outcome. It supports a crude dead/alive test of **LRRC15, PTK7, MYC and immune scores**, plus tumour-versus-normal ranking for the **surface-target screen**. It has no follow-up time, so it gives logistic analysis only, not survival curves.

Also worth noting: **GSE33153** adds real SNP6 copy number and Huvos grade for 29–32 Leiden patients who are already in GSE42352 and GSE21257 (used). These are not new patients, but they turn the project's RNA stand-ins into copy-number calls for an existing response and metastasis cohort.

## 3. Blocked hosts (proxy 403 on CONNECT, exact names)

- xena.treehouse.gi.ucsc.edu
- treehousegenomics.soe.ucsc.edu
- treehouse.gi.ucsc.edu
- treehousegenomics.ucsc.edu
- pedcbioportal.kidsfirstdrc.org
- pedcbioportal.org
- www.pedcbioportal.org
- portal.kidsfirstdrc.org
- kidsfirstdrc.org
- ftp.ebi.ac.uk (this blocks ArrayExpress SDRF and data files)
- ega-archive.org
- metadata.ega-archive.org
- zenodo.org
- xenabrowser.net
- toil.xenahubs.net
- tcga.xenahubs.net
- gdc.xenahubs.net
- hgserver1.amc.nl
- r2.amc.nl
- www.stjude.cloud
- pecan.stjude.cloud
- ccdi.cancer.gov
- moleculartargets.ccdi.cancer.gov
- pedtargetsdev.ccdi.cancer.gov
- www.cancer.gov
- datahub.assets.cbioportal.org
- data.mendeley.com
- ngdc.cncb.ac.cn
- www.omicsdi.org

Not proxy-blocked but unusable:
- pmc.ncbi.nlm.nih.gov and dbGaP `study.cgi` pages return a reCAPTCHA page (Europe PMC worked instead).
- cbioportal-datahub.s3.amazonaws.com returned 403 from S3.
- GitHub API organisation and search endpoints are restricted to this session's repos.
- E-utilities `db=gap` esummary returned 429.

**Note, December 8, 2026 (engine cycle 24 planning).** GSE87437 is not fully independent of data already used. An outcome-blind check during cycle 24's planning compared characteristics and cross-platform expression (`research_notes/Engine/cycle-24-myc-rna-replication/identity_check.py`). It found that 3 of its 21 tumours are very likely the same patients as GSE21257's Rizzoli biopsies IOR-001, IOR-008 and IOR-015, all used in engine cycle 15: itcc0486 (GSM2331347), itcc0078 (GSM2331338) and itcc0503 (GSM2331353). The third is a weaker match. Cycle 24 excludes all three, leaving 18 new patients (10 poor and 8 good responders by Huvos grade). The other four Rizzoli samples in GSE21257 have no match in GSE87437.
