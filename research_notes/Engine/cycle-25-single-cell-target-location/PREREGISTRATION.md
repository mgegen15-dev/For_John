# Engine cycle 25: in osteosarcoma tumours profiled one cell at a time, is the RNA for the project's drug targets found mainly in the malignant cells or in the normal cells around them?

*Pre-registered December 8, 2026. Before this file was committed, only the following was read or done:*
- *Earlier public results of this project about these genes in two of these datasets (cycles 2 and 11, which used GSE152048 and GSE318840 with a "tumour cells only" measure that could not tell tumour cells from fibroblasts). So this cycle is not blind for those genes in those samples:*
  - *Cycle 2 (CXCR4): "Between 2% and 15% of tumour-classed cells in primary tumours carried any CXCR4 RNA, against 3%, 10%, 17% and 34% in the four lung metastases." Exploratory: "immune cells held 24%, 45%, 53% and 67% of all CXCR4 RNA in the four lung metastases, and a median of 21% in the eleven primary tumours (range 5% to 86%)." The public file `data/engine/cycle02/summary.json` gives, for each of the 15 samples, the split of CXCR4 reads between immune, tumour-classed and other cells.*
  - *Cycle 11 (LRRC15, CD276, GPNMB, PTK7 and four other genes): in tumour-classed cells, metastasis against primary, the standardised differences were LRRC15 −0.25, CD276 −0.12, GPNMB −0.56, PTK7 +0.65, all with wide intervals. "The median share of tumour cells with any LRRC15 reads was 12% in four metastases and 7% in eleven primaries"; for CD276, 28% and 20%. The public file `data/engine/cycle11/tumour_cells.csv` gives these per sample.*
  - *"Tumour-classed" in both cycles (cycle 11 reused cycle 2's rule) meant: not immune, not endothelial, not lung epithelium, not osteoclast, and at least two of a fixed list of bone and cartilage genes. Fibroblasts pass that rule. Neither cycle separated malignant cells from fibroblasts, and neither compared cell types for LRRC15, CD276, GPNMB or PTK7.*
  - *Cycle 11's report says of CD276: "If B7-H3 is lower in lung metastases, the difference may lie in the tissue around the tumour rather than in the tumour cells."*
  - *The report "New surface targets for osteosarcoma" compares bulk tumour RNA with cultured normal fibroblasts from another dataset (for example LRRC15 220 against 3.1 TPM; PTK7 72 TPM in fibroblasts) and says that single-cell data "would resolve this and were not used".*
  - *The same report, and lead 5 of "Ranked leads and research partners", give protein evidence for LRRC15 in osteosarcoma: 63 of 69 tumours stained on a tissue array (PMID 32902907, abstract only); 18 paediatric primary tumours stained (PMID 41627173); staining that matched RNA in a spatial study (PMID 42399228); and LRRC15 among the top hits in the surface proteome of 22 patient-derived xenografts (PMID 42647168). The report also says that in mice LRRC15 RNA was limited to hair follicles, marrow mesenchymal stem cells and osteoblasts. This is what the reason for prediction P64 refers to. None of these four papers is in the planning folder; the plan rests on the project's reports of them.*
  - *"Stopping lung metastasis in osteosarcoma" says that lung lining cells release IL-1alpha, which switches on a small subpopulation of tumour cells to make IL-6 and IL-8. This bears on the descriptive genes IL1A, IL6 and CXCL8.*
  - *The planning notes say that four other project reports were read and do not name them. To cover them whichever they were, the project's reports were searched during the revision of this plan for statements about which cells make a panel gene. Beyond those above, the search found:*
    - *"Approved drugs worth testing in osteosarcoma": "CXCR4 and CSF1R are made by infiltrating immune cells as well as tumour cells";*
    - *"Copy-number changes and the kinase-pill biomarker": KDR "is expressed in blood vessels";*
    - *"Do the leads predict survival": "For IL-6, IL-1, CXCL8 and CXCR4 in particular, much of the signal may come from non-cancer cells";*
    - *"Whats new in osteosarcoma research" lists two preprints (abstracts only) under the heading "Lung fibroblasts build an inflammatory niche; doxorubicin switches on an IL-1β/COX-2 loop".*
- *The GEO records (series and sample text, file lists) of GSE152048, GSE162454, GSE299023, GSE318840, GSE270231, GSE198896, GSE237070, GSE234187 and GSE342958.*
- *The second-opinion consultation (`research_notes/Consultations/consult_2026-12-08_creative_slate.md`), in full. It records its own looks at local data. One bears on this cycle: in cell-line RNA, KDR is essentially zero in all 17 osteosarcoma lines with expression data, PDGFRA is expressed in most and KIT in a few. Its outcome look at DepMap CRISPR dependency, and its note that the cell line MG-63 is already unblinded, concern engine cycle 26 and are recorded in that plan. The consultation reports no look at any single-cell count.*
- *From the open-access full texts of four cohort papers (PMIDs 33303760, 34367994, 40647416, 39540841): only sentences found by keyword searches, each cut to 600 characters. The searches covered patients, treatment, metastasis, fibroblasts and copy-number inference. For the GSE162454 paper the pattern was `patient|chemotherap|treat|naive|fibroblast|infercnv|metasta`; it reproduces the one saved output exactly. The patterns used for the other three papers were not saved. The integrity review applied the same pattern to those three papers to see what such a search prints. Some of the sentences found are from results sections. The downloaded files contain no tables, so no patient table was read. Among the sentences printed:*
  - *the GSE152048 paper says all its patients had chemotherapy before surgery, names its own copy-number result ("1p gain, 1q gain, 2q gain, 17q gain and 21q gain were the mostly noticed"), and names fibroblast and stem-cell-like clusters;*
  - *the GSE270231 paper describes a macrophage population in lung metastases by a gene list that includes GPNMB, and mentions that one kinase pill blocks VEGFR2 and MET;*
  - *the GSE299023 paper mentions an earlier mouse study of an antibody against the IL-6 receptor;*
  - *under the same pattern the GSE152048 paper also names COL1A1 as a marker of its osteoblastic tumour cells and as a general fibroblast marker (COL1A1 is one of this plan's floor genes). One of those sentences also names "TOP2, PCNA, and MKI67" as markers of the paper's dividing tumour cells (MKI67 and TOP2A are the two genes of control C7);*
  - *under the same pattern the GSE270231 paper also says that PDGFR pathway activity was higher in the core of lung metastases and FGFR activity at their border; it describes dividing lung-lining cells in metastatic lung by Mki67 RNA and by Ki67 staining (not tumour cells or fibroblasts); and its funding statement names a patent on IL-8 inhibitors.*
  - *The integrity review found no printed sentence that compares the level of a panel gene between malignant cells and fibroblasts. Beyond these searches, the results sections of the four papers must not be read before the run, because they may report panel genes by cell type.*
- *A feasibility run on all 38 libraries (`pipeline/survey.py`): cells and genes per library, reads per cell, whether each panel gene is in each file's gene list, and, for each panel gene and for PTPRC, PECAM1 and COL1A1, the total number of reads in the whole library with no split by cell type. Median library totals: LRRC15 673, CD276 2,907, GPNMB 3,660, PTK7 1,625, KDR 447, PDGFRA 1,505, PDGFRB 2,063, KIT 87, VEGFA 5,843, MET 320, CXCR4 2,546, IL1A 16, IL1B 771, IL6 140, CXCL8 2,089, DKK1 110, PTK2 1,747.*
- *Runs of the cell-calling stage (`pipeline/c25_stage1.py`): development runs on six libraries, then two runs on all 38 libraries, the second with the rules of the first draft of this plan. Between the two full runs the copy-number thresholds were changed from percentiles of the calibration cells to their median and spread, and the stromal-cluster rule from 50% to 70% non-malignant. The number of patients with both compartments was in view each time (11, then 10). After the reviews (next bullet) the stage was changed in two ways (a skeletal-muscle class; the right row for the marker gene RGS5) and run three more times on all 38 libraries; the number of patients with both compartments stayed 10. These runs gave: cell classes from marker genes, the copy-number calls by both methods, and the number of cells per compartment. Seen: cell counts; copy-number statistics (the correlation values, their thresholds, the agreement between methods, the share of held-out normal cells called malignant, one fixed arm-level summary, and the slope b of control C3b); summed counts of the marker sets per cluster. The thresholds of this stage were chosen while looking at these numbers. They are fixed below.*
- *Three reviews of the draft plan before the commit (statistics, integrity, assay validity), the revisions that followed, and three re-checks of those revisions computed or read the following. All of it is outcome-free:*
  - *The assay review computed, from the saved cell calls of the 10 measurable libraries and one lung library: cells and median reads per cell in each compartment; the summed CPM of five marker sets that hold no panel or control gene (skeletal muscle, fat cell, nerve-sheath cell, plasma cell, mesothelial cell) per compartment and per stromal cluster; the slope of each compartment's average copy-number profile on the malignant cells' profile; and control value G with and without histone genes. It read the whole-library totals of the two rows named RGS5 in three libraries, and recomputed the cluster classes with the other row in 14 libraries.*
  - *The statistics review read the whole-library read totals of LRRC15, CD276, PTPRC and PECAM1 for the ten candidate patients (no split by cell type) and per-cluster copy-number statistics, and ran power simulations from compartment sizes and those totals.*
  - *The integrity review read cell counts and copy-number statistics, and applied the keyword pattern to the paper files (see above).*
  - *The revision ran the stage-1 runs named above. For every library that passes control C1 it computed the cells, the total reads over all genes and the median reads per cell in each compartment. For the libraries with both compartments it computed the number of genes that would enter control C6. That number uses each gene's reads summed over the two compartments together; no gene's reads were split between the compartments and no ratio was computed. For every library it checked which of the genes this plan names (panel, floor, C5, C7 and marker genes) are missing from, or repeated in, the file's gene list, and which kinds of rows the file lists (gene expression only, or chromatin peaks as well). It also computed, from whole-library totals, the smallest read count that can pass the ambient floor, and ran two simulations that use no data (power; counting noise in control C6).*
  - *The limits of control C3b (0.25), of the muscle class (2,000 CPM) and of control C6 (100 reads, 20 expected reads, 200 genes) were set after seeing these numbers.*
  - *A re-check of the revision (a further session of the same model) re-derived the numbers this plan quotes from the saved outputs of the runs above, recomputed the file hashes, and ran the keyword pattern given above on the four paper files again, printing only the sentences that name a panel, floor or control gene. It also ran the single word "chemotherap" on the GSE152048 paper; every sentence that word finds is among those the pattern prints. It opened no count file and computed nothing new from count data. The session that then applied the re-check's points read saved outputs of the runs above and ran the pattern on the four paper files again in the same way, to check the quotations in this header against the files. It also counted, without printing them, the printed sentences that match looser spellings of the gene names; that found no further sentence. It too opened no count file and computed nothing from count data. A second re-check (a further session of the same model) read the plan, its code and the saved outputs of the runs and checks above again, and looked up the quotations in this header in the project's reports, the consultation and the saved GEO records. It took the totals now given under "Pin" from the saved pin file. It ran nothing on the paper files, opened no count file and computed nothing from count data. The session that applied its two points summed those totals again from the saved pin file before writing them in, and found them the same. In the saved outputs of the three runs of the final rules (cell counts per cluster class) it checked that the last of those totals, the cells that are not used, is the cells of mixed and red-cell clusters. Beyond these two checks it made text edits only. It too ran nothing on the paper files, opened no count file and computed nothing from count data. A third re-check (a further session of the same model) read the plan and its code again, re-derived the feasibility numbers this plan quotes from the saved outputs of the runs and checks above, recomputed the file hashes, and looked up quotations of this header in the project's reports. From the saved cell calls of the last run before the commit it recomputed, for every library, the share of held-out reference cells called malignant and the agreement between the two methods, without the rounding of the saved summary. Two figures under "Assay controls" had been rounded twice and were corrected (18.5% in C1, 0.55% in C2). It ran nothing on the paper files, opened no count file and computed nothing from count data. The session that applied its points made text edits only.*
  - *No review and no step of the revision read, in the count data, a panel gene, PTPRC, PECAM1, COL1A1, a C5 gene, MKI67 or TOP2A by cell type, cluster or compartment, or computed L for any gene. What the printed paper sentences say about these genes is listed above.*
- *Not read or computed at any point: the count of any panel gene, or of PTPRC, PECAM1 or COL1A1 as single genes, in any cell type, cluster or compartment. While the marker rules were being developed, the summed marker sets included PTPRC, PECAM1 and COL1A1; they were then removed from the sets, and the final run does not use them. Cycle 11's public file gives per-sample values for LRRC15 and CD276 for 5 of the 10 patients the primary test is expected to rest on. No saved script, log or note compares those values, or cycle 2's, across samples with the compartment cell counts of these runs, and the reviews and the revision made no such comparison.*
- *General knowledge the planner already had, stated because it bears on the predictions: in carcinomas LRRC15 is known as a marker of a fibroblast type; CD276 is reported on tumour cells, tumour blood vessels and fibroblasts; VEGFR2 (KDR) is classically an endothelial gene; CXCR4 is high on lymphocytes; IL1B and CXCL8 are classically made by myeloid cells.*

*This file is committed to git before the analysis reads any panel gene by cell type; its commit time is the evidence of order. Any change after that commit is listed under "Deviations" with a reason.*

## Why this question

Several of the project's leads rest on genes measured in whole pieces of tumour (bulk RNA). A piece of tumour is a mixture: malignant cells, fibroblasts, blood-vessel cells, immune cells, osteoclasts. Bulk RNA cannot say which of them makes a gene's RNA.

- **Lead 5 (LRRC15) and lead 6 (PTK7), with CD276 and GPNMB:** antibody-drug conjugates and cell therapies are aimed at these surface proteins. Whether the RNA sits in malignant cells, in the tumour's fibroblasts, or in both changes how such a drug could act and which experiment a laboratory should run.
- **Lead 2 (kinase pills; KDR, PDGFRA, PDGFRB, KIT, VEGFA, MET):** is VEGFR2 RNA in blood-vessel cells only? This informs how engine cycle 26 (cell-line screens, which contain no blood vessels) should be read; KDR is a descriptive gene here and carries no verdict.
- **Lead 14 and Research Queue row 8 (CXCR4):** cycle 2 could not tell tumour cells from fibroblasts and found much of the CXCR4 RNA in immune cells.
- **Leads 1 and 9 (IL1A, IL1B, IL6, CXCL8):** which cells make these signals.
- **Lead 4 (DKK1, PTK2).**

A laboratory would answer this by staining tissue slides. This cycle does the nearest thing possible with public data: it reads RNA in single dissociated cells from patients' tumours. It is not staining: it measures RNA, not protein, and dissociation loses some cell types more than others (see "Wording rules").

A second-opinion review of the slate of ideas (`research_notes/Consultations/consult_2026-12-08_creative_slate.md`, item E2) called this the best first experiment on that slate and set most of the design below. That review was made by a different frontier AI model from the one that drafted the slate. This plan was then written on the reviewing model. What was done with each point, and who checked this plan, is under "Second-model consultation".

**One correction to the consultation, and one change to its rule.**
- It lists the cytokine genes under "lead 3". In `reports/Ranked leads and research partners.md` they belong to lead 1 (IL-1 and IL-6 after surgery) and lead 9 (the IL-8 receptor).
- Its rule "fewer than 2% of immune and endothelial cells called malignant" is not applied to each library. This is a change made after seeing the feasibility run: the median library had 0.5%, but 7 of 32 libraries had 2% or more (up to 6.8% among those kept), and applying the rule per library would drop 6 of the 31 passing libraries. Cells captured two at a time (a tumour cell with an immune cell) are the likely reason. The rule is kept for the median library, and a looser limit is set per library (controls C1 and C2).

## Data

All count files are public, on GEO. Gene positions come from GENCODE release 32 (EBI FTP site). If that site cannot be reached, `fetch.py` can take an NCBI gene table instead; that would be recorded under "Deviations". `fetch.py` (to become `tools/engine_cycle25_fetch.py`) downloads the files and checks sizes and SHA-256 values against its manifest. Counts are raw UMI counts per gene and cell.

| Cohort | Patients | Lesions | Chemotherapy, from the cohort's own record | Method | Libraries | Cells in files | Cells passing quality control |
|---|---|---|---|---|---|---|---|
| GSE152048 (PMID 33303760) | 11 | 7 primary (BC2, BC3, BC5, BC6, BC16, BC21, BC22), 2 recurrences (BC11, BC20), 2 lung metastases (BC10, BC17); the lesion of each sample is from the paper | yes, all, before sampling (stated in the paper) | whole cells, 3' RNA; matrices already filtered by the authors | 11 | 130,761 | 107,109 |
| GSE162454 (PMID 34367994) | 6 | 6 primary | none (stated in the paper) | whole cells, 3' RNA | 6 | 52,489 | 42,762 |
| GSE299023 (PMID 40647416) | 6 | 6 primary biopsies | none (GEO series record: treatment-naive) | whole cells, 3' RNA | 6 | 29,780 | 23,231 |
| GSE318840 | 8 | 2 untreated primary, 2 treated primary, 2 soft-tissue recurrences, 2 lung metastases | from the GEO sample field "treatment": "Surgery" for the 2 untreated primaries; "Chemotherapy, surgery" for the other 6 (2 treated primaries, 2 recurrences, 2 lung metastases). The field gives no dates. The series record calls the 2 treated primaries "post-chemotherapy". For the 2 recurrences and 2 metastases the record does not say whether the chemotherapy came before this sample | whole cells, fixed RNA (probe-based, 18,129 genes) | 8 | 60,089 | 36,119 |
| GSE270231 (PMID 39540841) | 5 | 7 lung tumour samples from 5 patients; two patients have two samples each, from different lung lobes | not stated | 2 whole-cell 3' libraries (one patient); 2 libraries that GEO describes as 3' single-cell RNA and whose files also list chromatin peaks (one patient; cells or nuclei not established); 3 single-nucleus libraries whose files also list chromatin peaks | 7 | 34,401 | 25,032 |
| **All** | **36** | 27 patients with a primary tumour or a recurrence; 9 patients with lung metastases (11 samples) | | | **38** | **307,520** | **234,253** |

- **One value per patient.** Two GSE270231 patients each have two samples, taken from different lung lobes; their counts are pooled per patient.
- **No overlap of patients between cohorts is known.** The cohorts come from different hospitals.
- **GSE299023 was not on the consultation's list.** It was found through cycle 2's list of excluded datasets and verified here.
- **Checked and not used:** GSE237070 (its only supplementary file is a microscope image; no counts), GSE198896 (sorted immune cells and blood only), GSE234187 (one sample, site unclear, record names a mouse genome), GSE342958 (bulk RNA).
- **Every panel gene, PTPRC, PECAM1, COL1A1, the eleven genes of control C5, MKI67 and TOP2A is in the gene list of every library, once.** IL1A has fewer than 10 reads in 18 of 38 whole libraries, so it will mostly be reported as "not measurable".

**Analysis sets.**
- **Primary set:** patients whose lesion is a primary tumour or a recurrence (27 patients; none is a lung metastasis).
- **Lung metastases (9 patients):** descriptive only. Their fibroblasts are lung fibroblasts, and there are too few patients for any rule.
- **Never-used patients (sensitivity analysis):** GSE162454, GSE299023, GSE270231, and the four recurrences that cycles 2 and 11 left out (BC11, BC20, Recurrent1, Recurrent2).

## Processing: cell classes and malignant-cell calls

This stage reads no panel gene. The 17 panel genes and PTPRC, PECAM1 and COL1A1 are removed from every gene list it uses. The code is `c25lib.py`, `c25cells.py`, `c25calls.py` and `c25_stage1.py` (in the planning folder's `pipeline/`; to be committed with this plan, and their SHA-256 values are under "Files for the run"). It was written and run on all libraries before this file was committed (see the header), and is used unchanged. Each library is processed on its own.

- **Random seeds.** Every random step in this stage derives from seed 25 as written in the code: 25 for the k-means clusters and for the reference split, 26 for method A's split of the consensus cells, 126 for method B's.
- **Versions.** Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pandas 2.3.3; infercnvpy 0.7.0 with scanpy 1.12.6, anndata 0.14.0 and numba 0.68.1.
- **Pin.** `c25_pin.py` writes the result of a run in one canonical form: for every library, the number of cells passing quality control, whether it passes control C1, the reason if it was dropped, the number of reference classes, and the number of cells in every compartment. For the last run before the commit, the SHA-256 of that file (`stage1_pin.json`) is `209e5219013b64ae2f52ec9aca2278e056f33de160fae8ffe45b371250653f3e`. Three runs before the commit (default threads, a single thread, default threads again) gave the same file. The file has one row per library, so it is not committed (see "Files for the run"); this plan gives its totals. In the 31 libraries that pass control C1, 221,978 cells pass quality control: 59,337 malignant cells, 5,679 stromal fibroblasts, 3,670 mural cells, 100 muscle-class cells, 9,034 endothelial cells, 50,040 myeloid cells, 14,629 osteoclasts, 20,652 lymphoid cells, 1,045 epithelial cells, 40,417 ambiguous cells, 6,545 unassigned cells, and 10,830 cells in mixed or red-cell clusters, which are not used. The analysis runs the stage again with the versions above and must reproduce the file exactly. If it does not, the difference is listed under "Deviations" before any panel gene is read (how many libraries differ, and by how many cells in which compartments), the new run is used as it is, and no rule is changed.

**1. Cell quality control.** A cell is kept if it has at least 1,000 reads (UMIs), at least 500 genes detected, and at most 20% of reads from mitochondrial genes. A library with fewer than 500 kept cells is dropped.

**2. Expression clusters.** Counts are scaled to 10,000 per cell and log-transformed. Genes detected in at least 1% of cells are ranked by variance (mitochondrial and ribosomal-protein genes left out); the top 2,000 are reduced to 30 principal components, and the cells are split into 40 clusters by k-means (20 clusters if the library has fewer than 4,000 cells).

**3. Cell class of each cluster,** from the summed counts per million (CPM) of fixed marker sets in the whole cluster:
- pan-immune: LAPTM5, CORO1A, CD52, CD37, CD53, LCP1, TYROBP, FCER1G
- lymphoid: CD3D, CD3E, CD2, CD7, NKG7, CD79A, MS4A1, MZB1
- myeloid: LYZ, CD14, CD68, CSF1R, C1QA, C1QB, FCGR3A, AIF1, S100A8, S100A9, TPSAB1, CPA3
- osteoclast: ACP5, CTSK, MMP9, ATP6V0D2
- endothelial: VWF, CDH5, CLDN5, EMCN, PLVAP, ESAM
- epithelial (lung): EPCAM, KRT8, KRT18, KRT19, SFTPC, SFTPB, SFTPA1, AGER, SCGB1A1, NAPSA
- red cells: HBB, HBA1, HBA2
- mural (pericytes and smooth muscle): RGS5, MYH11, MCAM, NOTCH3, KCNJ8, HIGD1B, NDUFA4L2
- skeletal muscle: ACTA1, MYL1, MYLPF, TNNT1, TNNT3, DES, CKM, MYF5, MYF6, MYOD1, MYOG, PAX7, TTN, MB
- mesenchymal: COL1A2, COL3A1, COL5A1, COL5A2, COL6A1, COL6A2, SPARC, LUM, DCN

Genes are matched by symbol. Where a symbol occurs more than once in a gene list (RGS5, in 16 libraries), the row whose Ensembl ID carries that symbol in GENCODE v32 is used (ENSG00000143248). A marker gene that is not in a library's gene list is skipped. The probe-based list (GSE318840) lacks HBA1, TPSAB1 and MYLPF.

Rules, in this order:
- A cluster is **immune** if its pan-immune CPM is at least 25% of the highest cluster's and at least 1,000. **Endothelial:** the same rule with the endothelial set (floor 1,000). **Epithelial:** the same with the epithelial set (floor 2,000). **Red cells:** at least 100,000 CPM.
- A cluster that meets more than one of these is **mixed** and is not used. So is a cluster that meets none of them but whose immune, endothelial or epithelial CPM is above 10% of the highest cluster's (counted only when the highest cluster reaches the floor).
- An immune cluster is **lymphoid** if its lymphoid CPM exceeds its myeloid CPM; otherwise **osteoclast** if its osteoclast CPM exceeds its myeloid CPM; otherwise **myeloid**.
- Every other cluster is a **query** cluster, labelled **mural** (mural CPM at least 1,500 and at least 25% of the highest cluster's), else **muscle** (skeletal-muscle CPM at least 2,000), else **mesenchymal** (mesenchymal CPM at least 2,000), else **other**.
- The muscle class was added after the assay review found two muscle-rich clusters in the comparator. Its limit of 2,000 CPM was set after seeing the values: the two stromal clusters it removes have about 5,500 and 27,000 CPM, and every other stromal cluster has about 1,300 or less. The class matters only for stromal clusters (step 9); a malignant cell is malignant whatever its cluster's class.

**4. Reference cells.** Lymphoid, myeloid, osteoclast and endothelial cells are the normal reference. Within each class, 80% of cells (chosen at random) form the baseline, 10% are calibration cells and 10% are test cells. A class with fewer than 20 baseline cells is not used. A library with fewer than 200 baseline cells in all, or fewer than 50 query cells, is dropped. Calibration and test cells are treated exactly like query cells by both methods; they show what a normal cell looks like to the method. The number of reference classes is reported for each library. With one class, step 6d has no range, and only the reference mean is removed. At feasibility 2 of the 31 passing libraries have one class: a recurrence that is among the 10 candidates for the primary test, and one lung library.

**5. Genes for copy-number inference.** Autosomal genes with a position in GENCODE v32 and a mean count of at least 0.1 per cell in the library, in genome order. Left out: the panel genes, PTPRC, PECAM1, COL1A1, all marker genes above, the MHC region (chr6:28,510,120–33,480,577), and immunoglobulin and T-cell-receptor segments.

**6. Method A (written for this cycle; numpy only).**
- a. For each cell and gene: x = log2(1 + 10,000 × count / the cell's total count).
- b. Subtract the gene's reference level: the unweighted mean, over reference classes, of the class's mean x in baseline cells. Clip to ±3.
- c. Smooth along each chromosome with a moving average over 101 neighbouring genes (shorter at chromosome ends). Subtract the cell's median.
- d. For each gene, take the lowest and highest of the reference classes' mean smoothed values. A cell's value inside that range is set to 0; outside it, the distance to the nearer bound is kept. The result is the cell's profile.
- e. **Consensus profile of the library's malignant cells.** First pass: the mean profile of the 10% of query cells (at least 50) with the largest mean squared profile. R is the Pearson correlation, across genes, between a cell's profile and the consensus. Second pass: if at least 50 query cells have R above the first-pass malignant threshold (f), the consensus becomes their mean profile and R is recomputed. A cell that helps define a consensus is scored against the random half of the defining cells that it is not in.
- f. **Thresholds from the calibration cells.** Let m be the median of R in the calibration cells and s be 1.4826 times their median absolute deviation. A cell is **malignant by this method** if R > m + 3s, **non-malignant** if R ≤ m + 1.645s, and **ambiguous** otherwise.

**7. Method B (the public package infercnvpy, version 0.7.0).** The same cells, genes and baseline cells go to the package's `infercnv` function (reference classes as categories, window 100 genes, step 10, clip 3, noise filter 1.5 with the reference as noise model). The package uses its own normalisation, reference handling, windows and noise filter. Steps e and f are then applied to the package's matrix, with its own consensus and its own thresholds.

**8. Final call of a query cell.** Malignant if both methods say malignant. Non-malignant if both say non-malignant. Otherwise ambiguous. Ambiguous cells are counted and reported, and are in no compartment.

**9. Compartments.**
- **Malignant cells:** query cells with a final call of malignant.
- **Stromal clusters:** a query cluster is stromal if at least 70% of its query cells are non-malignant and at most 10% are malignant.
- **Stromal fibroblasts (the comparator):** non-malignant cells in stromal clusters of the mesenchymal class. This compartment is defined by exclusion: cells without the tumour's copy-number changes, in clusters that are not immune, endothelial, epithelial, mural or muscle, and that make collagen. It holds fibroblasts and any other normal connective-tissue cell (bone-lining cells, stem-cell-like stromal cells), from the tumour and from normal tissue removed with it. Non-malignant cells that sit in a cluster with tumour cells are not in it, so fibroblasts that most resemble tumour cells are under-represented.
- **Mural cells:** non-malignant cells in stromal clusters of the mural class.
- **Muscle:** non-malignant cells in stromal clusters of the muscle class. Not used, except in one sensitivity analysis. At feasibility: 100 cells in two libraries.
- **Unassigned:** non-malignant query cells anywhere else (for example a normal-looking cell inside a cluster of malignant cells). Not used.
- **Endothelial, myeloid, osteoclast, lymphoid:** all cells of that class, except any called malignant by both methods (likely two cells captured together), which become ambiguous.
- **Epithelial (lung samples):** cells of the epithelial class.

**10. Pooling.** Within a patient, counts are summed per compartment over that patient's libraries that pass control C1.

## Measures

For patient p, gene g and compartment c: k is the number of reads of g in the compartment's cells, N the number of all reads in those cells. CPM = 1,000,000 × k / N. No per-cell normalisation is involved.

**Primary measure (per gene, per patient):** the log2 ratio of malignant cells to stromal fibroblasts,

L = log2[(k_mal + 0.5) / N_mal] − log2[(k_fib + 0.5) / N_fib].

L = +1 means that the gene's share of all reads is twice as high in the patient's malignant cells as in the same sample's stromal fibroblasts. L compares shares of RNA, not amounts per cell (see secondary analysis 12 and "Wording rules").

**A patient has both compartments** if, after pooling: at least 50 malignant cells and at least 50 stromal fibroblasts; the fibroblast compartment passes the purity limit of control C3b in each of the patient's libraries where it is computed; and the patient is not excluded by control C4. **Such a patient is measurable for a gene** if k_mal + k_fib ≥ 10. The 10-read rule keeps a patient more easily when the gene is higher in that patient's larger compartment, which is the malignant one in 8 of the 10 candidates; a sensitivity analysis drops the rule.

**Within-patient variance of L:** the larger of (i) the variance over 500 bootstrap resamples of cells, drawn with replacement within each compartment of each library, and (ii) the counting-noise approximation [1/(k_mal + 0.5) + 1/(k_fib + 0.5)] / (ln 2)².

**Random numbers in the statistics stage.** The bootstrap for a patient and gene uses numpy's default generator seeded with the list [25, i, j], where i is the row of the patient's first library in the sample table of `c25lib.py` and j is the gene's row in that library's gene list. The thinning in secondary analysis 5 uses [25, i, j, 5]. A comparison of malignant cells with another compartment uses [25, i, j, 100 + c], with c = 1 for mural cells, 2 endothelial, 3 myeloid, 4 osteoclast, 5 lymphoid, 6 fibroblasts and mural cells pooled, 7 fibroblasts with muscle-class cells added back. The summed gene of control C7 uses MKI67's row.

**Ambient floor.** Burst cells release RNA that ends up in every droplet. For each compartment of each library, a contamination fraction ρ is estimated from genes the compartment should not make:
- malignant cells, stromal fibroblasts and mural cells: PTPRC and PECAM1;
- myeloid, osteoclast and lymphoid cells: COL1A1;
- endothelial cells: PTPRC.

For a floor gene f, ρ_f = (U_f / N) / (the whole file's share of reads from f, all barcodes), where U_f is the upper one-sided 95% Poisson limit for the number of reads of f in the compartment (3.0 when no read of f is seen). ρ is the larger of the available values, capped at 1; each value is recorded. The ambient-expected count of gene g in the compartment is λ = ρ × N × (the whole file's share of reads from g). For a patient with more than one library, ρ and λ are computed per library and λ is summed. **A gene is above the ambient floor in a compartment** if k ≥ 2λ and the Poisson probability of k or more reads given λ is below 0.01.

- This floor is conservative on purpose: a small compartment will often be "not above background". That is the right side to err on.
- The floor genes measure RNA that comes from immune and endothelial cells. They do not measure tumour-cell RNA in fibroblast droplets; controls C3b and C6 bound that.
- The files hold cells only, not empty droplets, so the whole file stands in for the ambient profile; this is an approximation.

**Panel (fixed):**
- **Primary genes:** LRRC15, CD276.
- **Descriptive genes:** GPNMB, PTK7; KDR, PDGFRA, PDGFRB, KIT, VEGFA, MET; CXCR4; IL1A, IL1B, IL6, CXCL8; DKK1, PTK2.

**Why LRRC15 and CD276 are the two primary genes.** This departs from the consultation, which put all four surface genes (LRRC15, CD276, GPNMB, PTK7) in the primary panel. LRRC15 is lead 5, and treatment trials against it are open in osteosarcoma. CD276 (B7-H3) is not one of the project's ranked leads. It is a surface target with 13 osteosarcoma trials in the project's drug map, and cycle 11 was framed around drugs against these two proteins. Drugs have also been made against PTK7 (lead 6) and GPNMB, so having a drug does not separate the four. PTK7 and GPNMB are descriptive only to keep the number of primary tests at two. That is a choice about multiple testing, not a finding about those genes. It was made after the whole-library read totals, cycle 11's results and the GPNMB sentence in the header had been seen, and before any count by cell type was read. Both primary genes have enough reads (median library totals 673 and 2,907). The other 15 genes are reported in full but carry no verdict.

## Effect and model

For each gene, the patients' L values are pooled with a random-effects model: between-patient variance by the DerSimonian–Laird estimate, and a Hartung–Knapp interval (t distribution on k − 1 degrees of freedom, never narrower than the ordinary random-effects interval). The code is `pipeline/c25stats.py`.

- **The patient is the unit.** No test or interval is computed over cells.
- **Multiplicity:** two primary genes, Bonferroni. Their intervals are 97.5% intervals. Descriptive genes get 95% intervals, uncorrected, and are labelled descriptive.
- **Primary analysis:** the primary set (primary tumours and recurrences), malignant cells against stromal fibroblasts.

## Assay controls (read and written to a file before any panel gene is read)

The controls file (C1 to C7; aggregate numbers only) is committed to git before the script reads any panel gene. That commit is the evidence of order.

C1, C2, C3 and C3b were already computed before this plan was committed, with this code and this seed, and their limits were set with those numbers in view. They check that the run reproduces. Only C4, C5, C6 and C7 have results that were not known when this plan was written.

- **C1. Library gate.** A library is used only if: the two methods give a firm call (malignant or non-malignant) to at least 100 query cells; they agree on at least 85% of those; and at most 10% of its held-out reference cells (calibration and test) are called malignant by both methods. Feasibility: 31 of 38 libraries pass. Two have too few cells, four have too few reference cells, and one lung library has 18.5% of held-out reference cells called malignant. The two methods share one decision rule (steps e and f) and differ only in how the copy-number matrix is built. In the feasibility run they agreed on 88% to 100% of firmly called cells in every passing library, so the 85% limit, set after that was seen, is a weak check. The stromal-cluster rule, C3 and C3b carry more of the weight.
- **C2. Specificity.** Across passing libraries, the median share of held-out reference cells called malignant by both methods is below 2%. Feasibility: 0.5% across the 31 passing libraries (0.46%; 0.55% across all 32 libraries with a value).
- **C3. Malignant cells carry copy-number changes known from osteosarcoma.** For each library, G is the mean of the malignant cells' average method-A profile over chromosome arms 1q, 6p and 8q (commonly gained in osteosarcoma) minus its mean over 6q, 10q and 13q (commonly lost). An arm with fewer than 20 usable genes is left out. C3 passes if G > 0 in at least two-thirds of passing libraries with at least 50 malignant cells. Feasibility (already seen): G > 0 in 27 of 30 libraries, median +0.13. Reported with C3, not part of the rule: G of the stromal fibroblasts (between −0.04 and +0.03 in 14 libraries).
- **C3b. Purity of the fibroblast compartment.** For each passing library with at least 50 malignant cells and at least 50 stromal fibroblasts, T is the mean method-A profile (step 6d) of the malignant cells and F that of the stromal fibroblasts, over the copy-number genes. b = Σ(F × T) / Σ(T × T). b is near 1 if the fibroblast compartment carries the tumour's copy-number changes, and near 0 if it does not.
  - **Per patient:** a patient has both compartments only if b ≤ 0.25 in each of its libraries where b is computed.
  - **C3b passes** if b ≤ 0.25 in at least 80% of these libraries in the primary set. Lung libraries are reported and do not count towards the gate.
  - b is partly built in: cells are called non-malignant by a low correlation with a profile of the same kind. It still detects tumour signal in cells called non-malignant, as the unassigned cells show.
  - Seen before the commit: b between −0.09 and +0.11 in the 10 candidate libraries of the primary set and between −0.12 and +0.10 in three lung libraries. For comparison: 0.97 to 1.01 for one half of the malignant cells against the other half (assay review); 0.08 to 0.78 for ambiguous query cells and 0.02 to 0.41 for unassigned cells (last run).
- **C4. Marker confinement (PTPRC and PECAM1 not yet read as single genes).** During development, summed counts of marker sets that then included PTPRC and PECAM1 were seen per expression cluster, before any malignant call, and the 10% and 25% limits below were set after that. Counts are pooled per patient over libraries that pass C1. For every patient (any lesion) with at least 50 malignant cells:
  - PTPRC ratio: CPM in malignant cells divided by CPM in immune cells (myeloid, osteoclast and lymphoid pooled). Evaluated only if the patient has at least 50 immune cells with at least one PTPRC read among them. It holds if the ratio is at most 0.10.
  - PECAM1 ratio: CPM in malignant cells divided by CPM in endothelial cells. Evaluated only if the patient has at least 20 endothelial cells with at least one PECAM1 read among them. It holds if the ratio is at most 0.10.
  - The same two ratios are computed and reported for the stromal fibroblasts and for the mural cells of every patient with at least 50 of them.
  - **C4 passes** if each malignant-cell ratio holds in at least 75% of the primary-set patients in whom it can be evaluated. At feasibility those are 22 patients for PTPRC and 21 for PECAM1 (one recurrence has no endothelial cells). Patients with lung metastases are reported and do not count towards the gate.
  - **Exclusions.** A patient with a malignant-cell ratio above 0.25 is excluded from all panel-gene analyses. A patient with a fibroblast ratio above 0.25 is excluded from every analysis that uses stromal fibroblasts, and a patient with a mural-cell ratio above 0.25 from every analysis that uses mural cells. A ratio that cannot be evaluated excludes no one.
  - Reported with C4, not a gate: COL1A1 CPM in immune cells as a share of COL1A1 CPM in malignant cells (the leak the other way).
- **C5. Negative control (not yet read).** Eleven genes from a published set of housekeeping genes for RNA sequencing (C1orf43, CHMP2A, EMC7, GPI, PSMB2, PSMB4, RAB7A, REEP5, SNRPD3, VCP, VPS29; these eleven were chosen because all of them are in every library's gene list, the probe-based one included, before any of them was read by cell type) go through the primary analysis. C5 passes if the pooled L is within ±1 for at least 8 of the 11 and the median of the 11 pooled L values is within ±0.5. The 11 values and their median are reported beside the verdicts. The second condition is there because CPM is a share of all reads: if one compartment spends more of its reads on a few very abundant genes, every other gene's L shifts by the same amount. Two of the eleven genes (C1orf43 and PSMB4) lie on chromosome arm 1q, which is commonly gained in osteosarcoma, so gene dosage alone puts them slightly above 0.
- **C6. Dynamic range of the measure (not yet read).** A share f of tumour RNA in the fibroblast compartment caps L at log2(1/f) for every gene, and fibroblast RNA in the malignant compartment limits L from below in the same way. So genes with L of +2 or more show that f is below 25%, and genes with L of −2 or less show the same the other way.
  - Before any panel gene is read, L is computed, for each primary-set patient who has both compartments, for every gene that is not a panel gene, is not PTPRC, PECAM1 or COL1A1, and meets two conditions: (i) k_mal + k_fib ≥ 100; (ii) at least 20 reads would be expected in each compartment if the gene had the same share of reads in both, that is (k_mal + k_fib) × N_c / (N_mal + N_fib) ≥ 20 for both compartments c.
  - Condition (ii) was added in the revision. Without it, counting noise in the smaller compartment can give 4-fold ratios with no true difference. In a simulation of two compartments with identical composition (planning notes), the 99th percentile passed +2 in every simulated patient with very unequal compartments under condition (i) alone, and in none under (i) and (ii).
  - Only the number of such genes and the 1st, 50th and 99th percentiles of L are written; no gene names.
  - C6 **holds in a patient** if the 99th percentile is +2 or higher and the 1st percentile is −2 or lower. A patient with fewer than 200 such genes cannot be evaluated. At feasibility the 10 candidates have between 1,965 and 13,112 such genes.
  - C6 **passes** if at least 8 patients can be evaluated and it holds in at least 75% of them. The three percentiles are reported beside the verdicts as the median and range across patients.
  - If C6 fails, no gene is classed "both" (see "Verdict rules"). C6 does not gate the cycle.
  - The limits +2 and −2 come from the reasoning above, not from data: L was not computed for any gene.
- **C7. Positive control for the contrast (not yet read).** The reads of MKI67 and TOP2A are summed and go through the primary analysis as one gene (dividing cells; expected higher in malignant cells than in fibroblasts), with the 97.5% interval and the ambient-floor condition (its share of the file's reads is the sum of the two genes' shares). C7 passes if the class is "mainly tumour cells". C7 does not gate the cycle. If C7 fails, or has fewer than 8 measurable patients, the contrast has not shown that it can detect a known difference, and a class of "both" for a primary gene counts as "Inconclusive", not "Refuted". C7 is a weak control in one respect: dividing cells tend to cluster together whatever their type, so a dividing normal cell may sit in a cluster of malignant cells and be left "unassigned". That favours a pass. One sentence of the GSE152048 paper, printed by the keyword search, names "TOP2" and MKI67 as markers of its dividing tumour cells (see the header).

**The cycle is declared uninformative, and no class is given to any gene, if** C2, C3, C3b or C4 fails, **or** fewer than 8 patients of the primary set pass quality control (at least one passing library, at least 50 malignant cells, not excluded by a malignant-cell ratio of C4). Feasibility: 22 of 27 patients have a passing library and at least 50 malignant cells; C4 is not yet known.

If only C5 fails, the classes are reported, and H1 and H2 are capped at "Inconclusive".

The analysis is not run without method B. If infercnvpy 0.7.0 cannot be installed, that is fixed first.

## Verdict rules, fixed now

For each primary gene, with k measurable patients in the primary set, pooled mean M and 97.5% interval (lo, hi):

| Class | Rule |
|---|---|
| **mainly tumour cells** | k ≥ 8; M ≥ +1 (a pooled estimate of 2-fold or more); lo > 0; L > 0 in at least 75% of measurable patients; and the gene is above the ambient floor in malignant cells in at least 75% of measurable patients |
| **mainly stromal fibroblasts** | k ≥ 8; M ≤ −1; hi < 0; L < 0 in at least 75% of measurable patients; and the gene is above the ambient floor in stromal fibroblasts in at least 75% of measurable patients |
| **both** | k ≥ 8; the whole interval lies between −1 and +1; the gene is above the ambient floor in both compartments in at least 75% of measurable patients; and control C6 passes |
| **undetermined** | anything else, including k < 8 |

- A gene that meets every other condition of a "mainly" row but not its ambient-floor condition is "undetermined", and the report says it was not above background in that compartment.
- If C6 fails, no gene is classed "both"; such a gene is "undetermined". The other classes stand, because mixing can only pull L towards 0.

**What a class means.** Each class compares malignant cells with the same tumour sample's stromal fibroblast compartment, and with nothing else. "Mainly tumour cells" means a pooled estimate of at least twice the level in malignant cells as in that compartment, with an interval that excludes equal levels. It does not mean that the true ratio is at least 2-fold, and it does not mean that malignant cells have the highest level of any cell type in the tumour.

**Extra condition for the public sentence.** For a gene classed "mainly tumour cells", the report writes "more in tumour cells than in the sample's non-malignant connective-tissue cells (fibroblasts and similar cells)" and names the compartment with the highest level in the most patients (secondary analysis 3). It may write "mainly in tumour cells, among the cell types measured" only if both of these hold:
- secondary analysis 3 names malignant cells as the compartment with the highest CPM in the most patients;
- the pooled L of malignant cells against each other compartment (mural, endothelial, myeloid, osteoclast, lymphoid; secondary analysis 2) is above 0 in every one of these comparisons that has at least 8 measurable patients, and at least three of the five have that many.

The class, and the scoring of P64 and P65, do not depend on this condition.

- **H1:** the level of LRRC15 RNA is higher in malignant cells than in the same sample's stromal fibroblasts, by the rule for the class "mainly tumour cells".
- **H2:** the same for CD276.
- **Supported:** class "mainly tumour cells", with C5 passed. **Refuted:** with C5 passed, class "mainly stromal fibroblasts", or class "both" with C7 passed. **Inconclusive:** every other case: "undetermined"; "both" with C7 failed; any class with C5 failed; or the cycle is uninformative.
- "Refuted" is worded "as measured in RNA from dissociated tumours", never as a statement about protein or about a drug.

**Known bias towards "both".** If some malignant cells are miscalled and land in the fibroblast compartment, or the reverse, L is pulled towards 0. Mixing therefore favours the class "both", which counts as "Refuted". Controls C3b, C6 and C7 are there to catch this. The report says it beside any "both" or "Refuted" result.

## Power, stated before looking

**How many patients.** In the feasibility run, 10 patients of the primary set have at least 50 malignant cells and at least 50 stromal fibroblasts: 8 primary tumours (4 sampled after chemotherapy, 4 from patients who had none) and 2 recurrences (one sampled after chemotherapy; the other has chemotherapy in its record, timing not stated). They come from three cohorts (4, 3 and 3 patients); none is from GSE299023. In the other 12 patients with malignant cells, no cluster of non-malignant fibroblasts was found. Three patients with lung metastases also have both compartments. Some of the 10 may still fail the read-count rule, C3b or C4, so the primary test will have 8 to 10 patients, or fewer than 8 (then "undetermined").

**The never-used patients.** Five of the 10 are patients whose samples no earlier cycle used. Five is below the minimum of 8, so the never-used analysis (secondary analysis 9) cannot give a class. It is reported as an estimate with its interval only. For the other five patients, cycle 11's per-sample values for LRRC15 and CD276 in "tumour-classed" cells are public.

**Chance of each class** (`power_sim.py`; 20,000 simulated cycles per row; within-patient standard errors between 0.2 and 0.8):

| Patients | True mean L | Between-patient SD | mainly tumour cells | both | undetermined |
|---|---|---|---|---|---|
| 10 | 0 | 0.75 | 0% | 53% | 47% |
| 10 | +1 | 0.75 | 47% | 1% | 51% |
| 10 | +1.5 | 0.75 | 95% | 0% | 5% |
| 10 | +2 | 0.75 | 100% | 0% | 0% |
| 10 | 0 | 1.5 | 1% | 3% | 96% |
| 10 | +1 | 1.5 | 25% | 0% | 75% |
| 10 | +1.5 | 1.5 | 57% | 0% | 43% |
| 10 | +2 | 1.5 | 83% | 0% | 17% |
| 10 | +3 | 1.5 | 99% | 0% | 1% |
| 9 | 0 | 0.75 | 0% | 44% | 56% |
| 9 | +1 | 0.75 | 46% | 1% | 53% |
| 9 | +1.5 | 0.75 | 93% | 0% | 7% |
| 9 | 0 | 1.5 | 1% | 2% | 96% |
| 9 | +1 | 1.5 | 22% | 1% | 77% |
| 9 | +1.5 | 1.5 | 51% | 0% | 49% |
| 9 | +2 | 1.5 | 79% | 0% | 21% |
| 9 | +3 | 1.5 | 99% | 0% | 1% |
| 8 | 0 | 0.75 | 0% | 34% | 66% |
| 8 | +1 | 0.75 | 44% | 1% | 55% |
| 8 | +1.5 | 0.75 | 90% | 0% | 10% |
| 8 | +1 | 1.5 | 19% | 0% | 80% |
| 8 | +2 | 1.5 | 70% | 0% | 30% |
| 8 | +3 | 1.5 | 97% | 0% | 3% |

(Where a row does not add up to 100%, the rest is rounding or, at a true mean of 0 with an SD of 1.5, a 1% chance of "mainly stromal fibroblasts".)

- A true 3-fold difference or more is found most of the time if patients are fairly alike (between-patient SD 0.75). If they vary widely (SD 1.5), a 4-fold difference is found about four times in five with 10 patients and about seven times in ten with 8.
- A true 2-fold difference is found about half the time if patients are fairly alike, and about one time in four or five if they vary widely.
- "Both" can be shown only if patients are alike. If they vary widely, a gene that truly sits in both compartments will come out "undetermined".
- **The table is the best case.** It assumes that every control passes, that the ambient-floor conditions hold, and that 8, 9 or 10 patients stay measurable. For LRRC15 the realistic maximum is 9: one candidate's whole library holds 40 LRRC15 reads, and its malignant cells and fibroblasts are about 6% of the cells in its file, so it will probably miss the 10-read minimum. Losing two more patients to C3b, C4 or the read-count rule gives "undetermined".
- **The ambient floor is strict in small compartments.** From whole-library totals of the 10 candidates: with no read of either floor gene seen in a compartment, the compartment still needs between 2 and 16 LRRC15 reads, or between 5 and 39 CD276 reads, to count as above the floor.
- Unless the true difference is about 3-fold or more, "undetermined" is the most likely single result in every row but one (10 patients, no true difference, patients alike: "both" at 53%).
- The table is symmetric: the chances of "mainly stromal fibroblasts" at a negative true mean are those shown for "mainly tumour cells" at the positive one.
- **A ceiling from an impure fibroblast compartment.** If a share f of the reads in the fibroblast compartment came from malignant cells miscalled as normal, L could not exceed log2(1/f), even for a gene made only by malignant cells: 2.3 at f = 20%, 1.0 at f = 50%. Impurity pulls every gene towards "both".
- **A selection caveat:** the measurable patients are those whose samples contained fibroblasts. They may differ from the others (more stroma, more often after chemotherapy).

## Secondary analyses (reported, not used for the verdict)

1. **All 17 genes, malignant cells against stromal fibroblasts:** pooled L with 95% interval, number of measurable patients, and the class the rule would give with the 95% interval in place of the 97.5% interval, labelled descriptive. A gene that is above the ambient floor in neither compartment in at least 75% of measurable patients gets no class and is reported as "not above background in malignant cells or fibroblasts". A gene with fewer than 8 measurable patients is "not measurable".
2. **All 17 genes, malignant cells against each other compartment** (mural, endothelial, myeloid, osteoclast, lymphoid): the same log ratio and model, with the same cell and read minimums (20 cells for endothelial) and the exclusions of C4. This answers, descriptively, the lead-2 question (KDR in endothelial against malignant cells), the CXCR4 question (malignant against lymphoid and myeloid cells) and the cytokine question. At feasibility, of the 22 primary-set patients with malignant cells, 11 have at least 50 mural cells, 21 at least 20 endothelial cells, 22 at least 50 myeloid cells, 17 at least 50 osteoclasts and 13 at least 50 lymphoid cells.

   **Pre-set reading for lead 2 (descriptive, no verdict).** In the primary set, with malignant cells against endothelial cells:
   - The report says "VEGFR2 (KDR) RNA was found in blood-vessel cells and was not above background in malignant cells" only if at least 8 patients are measurable, the pooled L is −3 or lower (8-fold) with the whole 95% interval below −1, KDR is above the ambient floor in endothelial cells in at least 75% of those patients, and KDR is above the ambient floor in malignant cells in fewer than 25% of them.
   - It says "KDR RNA was also found in malignant cells" only if at least 8 patients are measurable and KDR is above the ambient floor in malignant cells in at least 75% of them.
   - Otherwise it says these data do not settle the question. Cycle 26 is read accordingly.
3. **Which compartment has the highest CPM,** per gene: the number of patients in whom each compartment ranks first, among compartments with at least 50 cells.
4. **Share of all reads of a gene by compartment,** per patient. Reported with the caveat that it depends on which cells survive dissociation; never used for a class.
5. **Share of malignant cells with any read, at equal depth.** Each malignant cell's counts are thinned at random to 1,000 reads; the share of cells with at least one read of the gene is compared with the share expected from ambient RNA alone, 1 − exp(−ρ × 1,000 × the file's share of reads from the gene).
6. **Heterogeneity across cells,** with the dropout caveat. Per patient: the share of malignant cells with no read of the gene, beside the share expected if every malignant cell made the gene at the compartment's average level (the mean over cells of exp(−the cell's reads × k_mal / N_mal)). Reported: the number of patients in whom the observed share exceeds the expected share by more than 20 percentage points.
7. **Heterogeneity across patients:** the between-patient SD and the range of L.
8. **By group, descriptive:** lesion type (primary, recurrence, lung metastasis), chemotherapy, cohort, and method. Lung metastases are described as a group (number of patients and range).
   - Chemotherapy groups, fixed now: before sampling (GSE152048; Treated1, Treated2); none (GSE162454, GSE299023; Naive1, Naive2); in the record, timing not stated (Recurrent1, Recurrent2, Metastasis1, Metastasis2); not stated (GSE270231).
   - Method groups, fixed now: whole cells, 3' RNA (GSE152048, GSE162454, GSE299023 and the two GSE270231 libraries without chromatin peaks); whole cells, probe-based (GSE318840); libraries whose files also list chromatin peaks (five in GSE270231: three described by GEO as single nuclei, two as single cells).
9. **Sensitivity analyses of H1 and H2.** No sensitivity analysis changes a verdict. One with fewer than 8 patients reports the pooled L and its interval without a class. That is certain for never-used patients only (5 at most) and for leaving out GSE152048, GSE162454 or GSE318840 (6 or 7 remain), and likely for LRRC15 in primary tumours only (8 at most; 7 if the candidate with 40 LRRC15 reads is not measurable). Leaving out GSE299023 changes nothing, because it has no patient with fibroblasts.
   - never-used patients only;
   - all lesions, lung metastases included;
   - primary tumours only;
   - method A calls alone, and method B calls alone;
   - stromal fibroblasts and mural cells pooled as one stromal compartment;
   - stromal fibroblasts with the muscle-class cells added back;
   - ambient-corrected L (ambient-expected counts subtracted from each compartment, not below zero);
   - leaving out one cohort at a time (leaving out GSE318840 is also leaving out the probe-based method);
   - leaving out patients whose library has fewer than two reference classes (one of the 10 candidates);
   - without the 10-read minimum (every patient who has both compartments);
   - L re-centred per patient by subtracting that patient's median L over the 11 control genes of C5;
   - for a class of "both": the smallest share f of the fibroblast compartment's reads that would have to come from malignant cells for the corrected interval to leave ±1, where corrected fibroblast CPM = (observed fibroblast CPM − f × malignant CPM) / (1 − f);
   - an unweighted one-sample t-test of L and a sign test.
10. **Context:** where each panel gene's pooled L falls among all genes with at least 8 measurable patients (percentile).
11. **Cell counts:** per library, cells in every class and compartment, ambiguous and unassigned cells included, and the median reads per cell of each compartment.
12. **Reads per cell.** For each primary gene and patient, the mean number of reads of the gene per cell in malignant cells and in stromal fibroblasts, beside L. Descriptive; it depends on how many reads each cell gave.

Analyses 4, 6, 11 and 12 are computed per patient or per library and reported as the number of patients and the range (see "Files for the run").

## Wording rules for the report (from the consultation's list of overclaiming risks, and from the reviews)

**What the result may be called**
- Write "RNA for the target was found more in tumour cells than in the sample's non-malignant connective-tissue cells (fibroblasts and similar cells)" (or the reverse, or "at similar levels in both"), and name in the same or the next sentence the compartment with the highest level (secondary analysis 3). Write "mainly in tumour cells" only under the extra condition in "Verdict rules", and never without "among the cell types measured".
- Give the pooled ratio and its interval with every class. Do not write "at least 2-fold": the data rule out ratios below the interval's lower end, not ratios below 2-fold.
- Never write "the target is on…" or "the target is expressed by…" as a statement about protein. RNA is not surface protein, and the drugs bind protein.
- Call the comparator "the sample's non-malignant connective-tissue cells (fibroblasts and similar cells)". Do not call them "cancer-associated fibroblasts", and do not write "the tumour's own fibroblasts" without this definition in the same paragraph. Say that fibroblasts which resemble tumour cells may have been left out, and that this could make a fibroblast gene look more tumour-specific than it is.
- L compares shares of a cell's RNA. Do not write "twice as much per cell". Say that tumour cells gave more reads per cell than the fibroblast-like cells (give the range), and that cells with few reads were more often left uncalled.
- A class "both", and a "Refuted" that rests on it, is reported with the caveat that mixing of the two compartments pulls the ratio towards 1-fold.
- The 15 descriptive genes carry no verdict. The report does not write "Supported", "Refuted" or "shown" for them, and no lead's score changes on a descriptive result alone.
- Do not call the result "immunostaining", "lab-grade" or "like a lab would run" without saying in the same sentence that it is RNA from dissociated cells in public data.

**What the result rests on**
- Say how many patients each statement rests on (8 to 10 for the primary test), and how many of them have chemotherapy on record, taken from each cohort's own record and not from sample names. In the feasibility run that is 10 of the 22 patients with malignant cells and 6 of the 10 with both compartments; for 9 and 5 of them the record says it came before the sample, and for one, a recurrence, the record lists chemotherapy without dates. Say that patients without recoverable fibroblasts could not be measured.
- The report says that this is a re-analysis of data that other laboratories produced. The project did not test a drug, stain tissue or study a patient.
- The patients come from three laboratories and are treated as independent. The report says so in one line and points to the leave-one-cohort-out analyses.
- A cell with no reads for a gene is not a negative cell. Every per-cell share carries this caveat.
- Shares of expression depend on which cells survive dissociation. Matrix-embedded tumour cells are under-recovered and immune cells over-recovered.
- Lung metastases: descriptive only.

**What the controls show**
- The report says that controls C1, C2, C3 and C3b were already seen to pass when the plan was written, with their limits set while those numbers were in view, and that only C4, C5, C6 and C7 were checks whose result was not known.
- Passing the assay controls does not show that the test had power. The power table is given beside the verdict.
- Do not call the two copy-number methods independent. Say that they share a decision rule.
- The copy-number call is calibrated on immune and blood-vessel cells. Its error rate on normal connective-tissue cells cannot be measured in these data; control C3b is the nearest check.
- Copy-number inference from RNA cannot see small amplifications such as 4q12. No link between amplification and expression is drawn from these data.

**What the result does not mean**
- **No view on any trial.** "LRRC15 RNA is mainly in stroma" does not mean a drug against LRRC15 will not work: a conjugate can act through neighbouring cells. "More in tumour cells" does not mean it will work. The report states both, and gives no view on any trial or treatment. No medical advice.
- Where a drug or a trial is named, the same section says that nothing here is a reason to ask for, change or stop a treatment.
- If this cycle is used in any fundraising text, that text reports the result whatever it is, including "inconclusive" or "uninformative".
- The risks on the consultation's list that concern cell-line screens ("respond more to the pills", a null in the cell screen, "two-screen result") and MYC are rules of engine cycle 26's plan, not of this one.

**House rules**
- Public text says "frontier AI models" and names no researcher. The report says, as this plan does, that the plan and its checks ran on one model.
- No table or figure with one row or point per patient, sample or library (see "Files for the run").

## Predictions, recorded before the data

In `PREDICTIONS.md`:
- **P64:** H1 is "Supported": LRRC15 is classed "mainly tumour cells" and no control caps the verdict (25%).
- **P65:** H2 is "Supported": the same for CD276 (15%).

Reasons for the low values: the rule needs a pooled estimate of 2-fold or more that holds across patients; there will be at most 10 patients, and probably at most 9 for LRRC15; and fibroblasts in other cancers make both genes. LRRC15 is set higher because bulk osteosarcoma RNA is far above cultured normal fibroblasts, and because of the protein evidence for LRRC15 in osteosarcoma that the project's reports cite (see the header).

## Second-model consultation (December 8, 2026)

Under `PROCESS.md` rule 7, the slate of ideas was reviewed, before this plan was written, by a different frontier AI model from the one that drafted the slate (`research_notes/Consultations/consult_2026-12-08_creative_slate.md`, item E2).

**Who wrote and who checked this plan.** By the owner's decision for this cycle, all of the cycle's work runs on one frontier AI model, the one that made that review. It wrote this plan. The reviews of the plan before the commit ran on it too, in separate sessions that did not share the planner's context. So for this plan the author and the checkers are the same model. This departs from `PROCESS.md` rules 2 and 7, which say that the check and the second opinion come from a different model from the one that did the work. The report will say the same.

The consultation's advice, and what was done:

| Advice | What was done |
|---|---|
| The patient is the unit, not the cell | Adopted. All intervals and rules are per patient. |
| Primary measure: malignant against fibroblast pseudobulk log ratio, pooled with a random-effects model; not "share of expression" | Adopted. Share of expression is secondary analysis 4, with its caveat. |
| Malignant calling by inferred copy number (one named method), immune and endothelial reference, a second method as a concordance check, ambiguous cells never forced | Adopted in part. Stricter in one way: a cell is called only if both methods agree. Weaker in another: method A was written for this cycle and is not a published method, and the second method uses a public package for the copy-number matrix but the same decision rule, so the concordance check tests the matrix and not the decision rule. A fully different decision rule (unsupervised clustering in copy-number space) was tried in the feasibility run and failed on libraries with few reads per cell. |
| Fewer than 2% of immune and endothelial cells called malignant | Changed: see "One correction to the consultation, and one change to its rule" above. Median library below 2% (C2); each library at most 10% (C1). |
| The two methods agree on a pre-set share of cells | Adopted: 85% (C1), set after the agreement in every library (88% to 100%) had been seen. |
| PTPRC and PECAM1 in malignant cells give the ambient floor; COL1A1 in immune cells the leak the other way | Adopted. The three genes are also kept out of cell typing, so that C4 is an independent check. The floor is estimated on the cautious side (the larger of the two values, each at its upper limit). |
| Exclude a tumour with fewer than about 50 malignant and 50 fibroblast cells; uninformative if fewer than 8 patients pass | Changed. The 50-and-50 rule defines a patient who has both compartments. The cycle is uninformative if fewer than 8 patients have at least 50 malignant cells (22 already do). If fewer than 8 patients are measurable for a gene, that gene is "undetermined" and its hypothesis "Inconclusive"; the comparisons with the other compartments are still reported. |
| Pre-set categories with a consistency rule | Adopted: four classes, 75% consistency. |
| Heterogeneity across cells, with the dropout caveat | Adopted: secondary analyses 5 and 6. |
| Widen the panel to every lead; the four surface genes as the primary panel | Changed: 17 genes as advised, but two primary instead of four (see "Why LRRC15 and CD276 are the two primary genes"). Lead numbers corrected. |
| Verify GSE198896, GSE237070 and GSE270231 | Done. Only GSE270231 is usable. GSE299023 was added. |
| Record treatment status per sample from the source; lung metastases descriptive only; no link from amplification to expression | Adopted. Treatment status is taken from each cohort's paper or GEO record. |
| Feasibility check first: the method runs within memory on the largest sample and passes the immune-cell control | Done: at most 34 seconds (one thread) and 2.7 GB per library; all 38 libraries, two at a time, in 6 to 11 minutes. |
| Every overclaiming risk becomes a wording rule | Adopted for the risks that apply to this cycle; the cell-screen and MYC risks are left to cycle 26's plan. See "Wording rules". |

**Reviews of this written plan before the commit.** Three reviews (statistics, integrity, assay validity) were made in separate sessions of the same frontier AI model as the planner (see above), and a further session of that model revised the plan. Round 1 found 14 points that had to be fixed and 28 that should be. All 42 were applied. The main changes:
- The two "mainly" classes now need the gene to be above the ambient floor in the compartment named, and the floor is estimated on the cautious side.
- Control C4 says which patients it counts and now covers the comparator. The fibroblast clause of C3 was replaced by a purity control (C3b). The negative control C5 was tightened. Two controls were added (C6, C7), so that a class "both" cannot come from mixed compartments without a control failing.
- A skeletal-muscle class keeps muscle-rich clusters out of the comparator, and one marker gene is now read from the right row. The comparator is described as what it is: non-malignant connective-tissue cells.
- Chemotherapy status is taken from the GEO field, and the lesion and method descriptions of one cohort were corrected.
- The header's list of what was read was completed, the reason for the two primary genes was corrected, and three departures from the consultation are marked as changes.
- Power is stated for 8, 9 and 10 patients with its best-case assumptions.
- The prediction rows are keyed on the verdict.
- Committed outputs are aggregate only, and the code hashes and the fingerprint of the cell-calling run are in this plan.

A re-check of the revision, in a further session of the same model, found all 42 points applied. It asked for one more disclosure (what the printed paper sentences say about the two genes of control C7), a fuller account of what the revision computed, a record of the re-check itself, and clearer wording of the verdict bullet and of one lead-2 sentence. All five points were applied, in another session of the same model. No threshold or number changed. The verdict bullet now says in one place what "Assay controls" and the code already said. The second lead-2 sentence now states the 8-patient minimum itself; before, it took it from the sentence above through the words "those patients".

A second re-check, in a further session of the same model, found the five points applied correctly and found no rule, threshold, number, gene list or file hash wrong. It asked for two additions. The plan said that it gave the totals of the pin file and did not give the cells per compartment; they are now under "Pin". And the second re-check itself was not yet recorded; it now is, in the header and here. Both were applied in a further session of the same model, which summed the totals again from the saved pin file before writing them in. No rule or threshold changed. The only new numbers are those totals, which come from the saved pin file of the last run before the commit.

A third re-check, in a further session of the same model, found the two additions applied correctly and found no rule, threshold, gene list or file hash wrong. It recomputed the feasibility figures of controls C1 and C2 from the saved cell calls, without the rounding of the saved summary. Two of them were off by one in the last digit, because they had been rounded from values that were already rounded. The lung library that fails C1 has 18.5% of held-out reference cells called malignant (23 of 124); the plan said 18.6%. The median share across all 32 libraries with a value is 0.55%; the plan said 0.54%. Both were corrected in a further session (text edits only), with two figures of the same kind in the planning notes. No rule, threshold or control result changed.

A later pass before the commit is recorded here if it asks for a change, opens a count file, reads or runs anything on the paper files, or uses a source that the header of this plan does not list. A pass that does none of these is not recorded.

## Files for the run

- `tools/engine_cycle25_fetch.py` and its manifest (drafted as `fetch.py` and `fetch_manifest.json`): download into `data/engine/cycle25/raw/`, which is not in git, and check sizes and SHA-256 values. The script stops if a GEO text record comes back empty.
- Committed with this plan, unchanged from the planning folder (SHA-256):
  - `c25lib.py`: `06a18053810780d1b970b70a789a0ac0fb0b9ba27ff44e39e41d357686424277`
  - `c25cells.py`: `10543cc4b4e0fff8130e718966395e53f490771b703b94d7acf45bbcab0ad9e8`
  - `c25calls.py`: `80da26e03444a44865d75c9d2b66fa0d4a7a0af4e714b06b538e0904b7375897`
  - `c25_stage1.py`: `d0ecdbecb305709184f6c14d8a6b8bbebdd186dccd65818d60e31bfb8a3a50e4`
  - `c25_pin.py`: `af9fc4fa9637d9911b5c72724de25d1b99602f92d886b01cbd51f530f6323c4a`
  - `c25stats.py`: `579ebd0512ea98c54cbb7fbb80da3ef0189ed1dec84e9475a774938fd840d196`
  - `survey.py`: `50be4e7578e8aa17fe32792a3aad0c25dd8a211bd95d37213d00e9a45e96cc4f`
  - `power_sim.py`: `623019c93ca512db8b4cf6abeb0a287b82a08d430e8c2b19128ee3eac2104898`
  - `fetch.py`: `0cde3e6c92deb797c86bcae567acde968373b784ec16be72b9fc7ae393122c1b`
  - `fetch_manifest.json`: `3ca43319fbb6e4fb3db5faf3d23b9fb0dc4aa209c23c39e40b4f726516640cc1`
- Committed with this plan: the planning notes on how the calling rules were reached and what the analyst should know (`planning_notes_public.md`; text only, no table with one row per library).
- The fingerprint of the last cell-calling run before the commit is under "Processing" ("Pin").
- The script that reads the panel genes is written after this commit.
- **Outputs.** Committed outputs are aggregate only: pooled estimates, intervals, numbers of patients, and ranges. No table with one row per patient, sample or library is committed or shown in the report. Per-patient and per-library values (cell counts, counts per million by compartment, L values, the pin file) are written to `data/engine/cycle25/raw/`, which is not in git. Where a secondary analysis says "per patient" or "per library" (4, 6, 8, 11, 12), the report gives the number of patients and the range, without sample labels.
- **Not committed:** the GEO text records (they carry submitters' contact details and each sample's age and sex), the per-library feasibility tables, and the full planning notes, which hold such a table.

## Deviations

- **2026-12-08, order of the controls file.** The plan says the controls file is committed to git before any panel gene is read. The analyst who ran the cycle could not make commits (the coordinator commits for both cycles running in this checkout). Instead, `data/engine/cycle25/controls.json` was written by the script's `controls` stage, which reads no panel gene, and its SHA-256 (`83b0e1abadeb493378e3cede4ff669d0b438fab48ad2a418f551d1c19f6de13e`) was recorded here before the `panel` stage was run. The `panel` stage refuses to run without that file and does not rewrite it. The coordinator commits it with the rest. Result of the controls, as written then: not uninformative; C2, C3, C3b, C4, C5 and C6 pass; C7 fails (class "undetermined"), so a class "both" for a primary gene would count as "Inconclusive".
- **2026-12-08, pin.** Stage 1 was re-run on all 38 libraries with the plan's versions and reproduced the pin exactly (SHA-256 `209e5219013b64ae2f52ec9aca2278e056f33de160fae8ffe45b371250653f3e`). No deviation.
- **2026-12-08, details the plan left open, fixed in the script (`tools/engine_cycle25_single_cell_targets.py`) before the panel genes were read; none affects H1, H2, a control or a verdict.**
  - Bootstrap: the variance over the 500 resamples uses n − 1; in each library the malignant cells are drawn before the comparator; libraries in sample-table order. The sensitivity analyses use the same seeds as the analysis they vary.
  - Pooled comparators (fibroblasts with mural cells; fibroblasts with muscle-class cells): ρ is estimated on the pooled cells with PTPRC and PECAM1. Patients enter if they have at least 50 pooled cells, pass C3b and are not excluded by C4 for any part of the pool.
  - Method A alone and method B alone: the compartments are rebuilt from the stored calls with the plan's step-9 rules (the same code gives back the stored compartments exactly from the final calls; checked for every library). C3b and C4 are taken from the main run.
  - Ambient-corrected L: the within-patient variance is the larger of the main variance and the counting-noise approximation on the corrected counts.
  - Secondary analysis 3: a patient counts for a gene if the compartments compared (at least 50 cells each; the fibroblast and mural compartments only where C3b and C4 allow them) hold at least 10 reads of it in all. Secondary analysis 4: shares are of all the gene's reads in cells passing quality control in the patient's passing libraries.
  - Secondary analysis 8: a group of fewer than 3 patients is reported by its number only, so that no single patient's value is shown.
  - Secondary analysis 10: the pooled L of every gene uses the counting-noise variance (not the bootstrap), the 10-read rule and 95% intervals; panel genes are placed by the same calculation.
- **2026-12-08, after the independent check (round 1).**
  - **Correction to the third entry above.** Its clause "fixed in the script before the panel genes were read; none affects H1, H2, a control or a verdict" is replaced by: fixed in the script before the controls stage was run (the current script reproduces controls.json exactly); they enter the within-patient variances of H1, H2, C5 and C7 and the sensitivity analyses, but change no rule, threshold or class.
  - **A script edit after the first panel run.** After the first panel run the script was edited (the subtitle text of the first figure, `engine25_target_location.svg`, only: a sentence on intervals cut at the axis edge was added and then shortened); summary.json was byte-identical before and after (results.csv, written from the same numbers, was not separately compared then), and controls.json reproduces its recorded hash.
  - **Secondary analysis 8.** The first version wrote n, median, minimum and maximum for groups of 3 or more patients; with 3 patients that is each patient's value. As the plan says ("number of patients and range"), each group now gives the number of patients and the range only, with no median; a group of fewer than 3 gives the number only. This replaces the earlier sub-entry on secondary analysis 8. Secondary analysis 8 is run for the two primary genes only, against the fibroblast compartment, over every lesion (lung metastases included), so its chemotherapy and cohort groups include the lung metastases; secondary analyses 3 and 4 count only primary-set patients who pass quality control. These scope choices were made before the panel genes were read and do not depend on the outcome.
  - **Secondary analysis 11** was incomplete (totals, the 10 patients' malignant and fibroblast cell ranges, and the malignant-over-fibroblast ratio of median reads per cell only). The panel stage now also writes, for every compartment, the cell count per passing library and the median reads per cell per library, as the number of libraries and the range (a median only with 4 or more libraries, the number only with fewer than 3). The panel stage was re-run: controls.json kept its hash, and results.csv and both figures were byte-identical; only secondary analyses 8 and 11 in summary.json changed.

- **2026-12-08, models (added before publication, after the independent check).** "Second-model consultation" says that, by the owner's decision, all of the cycle's work runs on one frontier AI model, the one that made the review of the slate, and the planning notes say that the plan's revisions all ran on that model. Before this plan was committed, the planning model reached its usage limit and the owner moved the work back to the other model. The plan, its three reviews, its three rounds of revisions and its three re-checks ran on the model that made the review of the slate. The points of the third re-check (18.5% in C1, 0.55% in C2, two figures in the planning notes, and the record of that re-check), applied as it worded them, were applied on the other model when the plan was committed. The run, the report, the first independent checks and the check before publication ran on the other model. No rule, threshold, control or verdict is affected. The models are named in `HOW_THIS_WAS_MADE.md`. Also: the docstring of `tools/engine_cycle25_fetch.py` names this folder by a working title (`cycle-25-target-compartments`); the script is hash-listed in this plan and was not changed. The same name in P64's source cell in `PREDICTIONS.md` was corrected when the outcomes were recorded.
