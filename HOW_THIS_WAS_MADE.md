# How this was made

*For John is an open, independent project. This page explains who built it, how, from what, how claims were checked, and what its limits are, so that anyone can judge how much to trust it.*

## Who

For John was started in November 2026 by John Gegen's older brother, after osteosarcoma took John. The research was carried out with frontier AI models working as research assistants. The AI searched databases, read papers, wrote and ran analysis code, and drafted the reports. A person directed the work, chose what to pursue, and decided what to publish.

No scientist has reviewed this work yet. Getting that review is the project's next step.

## Which AI models did the work and the checks

So far (to December 8, 2026), the research, analysis, report writing and checking in this project were done mainly with two AI models made by Anthropic: Claude Opus 5.5 and Claude Fable 5.2. Each has done both work and checks. Most of the work so far was done by Claude Opus 5.5. Claude Fable 5.2 did a smaller share of the work and most of the independent checks of December 7 and 8, 2026; the checks of engine cycles 25 and 26 ran on Claude Opus 5.5.

By a rough count of the messages the models wrote, work and checks together, up to the last change published before this section was written (December 8, 2026), more than three quarters came from Claude Opus 5.5, and most of the rest from Claude Fable 5.2 and Claude Opus 5. Message counts are only a rough guide to who did how much. The count comes from the project's session logs, which are private; the count and its limits are set out in `research_notes/Audit/audit_U_model_names_2026-12-08.md`.

**The work**

- Claude Opus 5.5 planned, ran and wrote up research-engine cycles 1 and 9 to 24. Claude Opus 5.5 drafted the slate of ideas behind cycles 25 and 26, and Claude Fable 5.2 gave the second opinion on it. Claude Fable 5.2 then wrote the plans for cycles 25 and 26 and made the reviews of them before they were committed; the last changes to the cycle 25 plan and its planning notes (two rounded figures in each, and the record of the re-check that asked for them), worded by a Claude Fable 5.2 re-check, were applied on Claude Opus 5.5 when the plans were committed. Claude Opus 5.5 ran both cycles and wrote them up. For cycles 23 and 24, Claude Fable 5.2 gave second opinions on the plans before they were committed, and the plans were changed to follow them. Claude Fable 5.2 planned, ran and wrote up cycles 3 to 8. Cycle 2 was shared: Claude Opus 5.5 wrote its plan; Claude Fable 5.2 added the dataset choices and predictions before reading the expression data, then ran it and wrote it up.
- Claude Opus 5, a different model from Claude Opus 5.5, did a smaller share. It was not chosen: the service switched to it automatically in some sessions. Its work included the first versions of the surface-targets and lung-metastasis reports, a redesign of the website on November 23, 2026, and part of the audit of older reports on December 2, 2026.
- Two other models from the same maker made very small contributions: Claude Opus 4.8 wrote part of one early set of research notes, and Claude Haiku 5.5 was used once to look up a public contact address.
- The account above runs to December 8, 2026. Claude Opus 5.6, also made by Anthropic, first contributed on December 23, 2026: it wrote the change to the project's rule on which AI models may be used, including the part of this section on models from other makers. Commits of December 2026 to working notes and the licence file also name Claude Opus 5 and Claude Opus 4.8.

**The checks**

- Each check runs in a separate session that does not share the author's conversation. It is given a written brief and the repository, and checks numbers against the data and claims against their sources.
- Until a rule change on December 7, 2026, most checks were made in separate sessions of the same model that did the work. That change required the checker to be a different model from the author; the requirement was dropped on December 8, 2026. Which model made the checks in each period, with the exceptions, is set out in [PROCESS.md](PROCESS.md), rule 2.
- The first weekly audit (November 30, 2026) ran on Claude Opus 5.5. The second (December 7, 2026) ran on Claude Fable 5.2. Each ran as a scheduled session separate from the working session.
- Since December 8, 2026 (decided after engine cycles 23 and 24, which are also dated December 8, were published), new work may be checked by the same model that did it, in a separate session. For engine cycles 25 and 26, the plans were reviewed before they were committed by Claude Fable 5.2, the model that wrote them; the analyses and reports were first checked by Claude Opus 5.5, the model that wrote them; the check before publication was also made by Claude Opus 5.5, in separate sessions, because Claude Fable 5.2 had reached its usage limit (`research_notes/Audit/audit_V_cycles_25_26_2026-12-08.md`).
- These checks were run by AI models, not by people.

**Models from other makers**

Since December 23, 2026, the project's rule is to choose frontier AI models for what they can do, not for who makes them. A model from a maker other than Anthropic may do any of the work or the checks, on two conditions:

- It works only from a clean copy of the public repository, never from the project's working folder, which also holds raw downloads and per-patient tables, built from public datasets, that are not in the repository's current files.
- It is named in this section from its first contribution, with its maker, the date and what it did.

None is listed here so far.

## From what

Everything comes from public sources:

| Source | What we used | Size |
|---|---|---|
| PubMed, with NCBI PubTator3 annotations | Every paper with "osteosarcoma" in the title or abstract, with genes and chemicals tagged automatically | 33,242 papers |
| ClinicalTrials.gov | Every study listing osteosarcoma as a condition, plus posted results | 758 studies |
| Europe PMC and PubMed Central | Full texts of open-access papers, used to check claims | — |
| NIH RePORTER | NIH grants naming osteosarcoma or neuroblastoma, fiscal years 2015–2025 | about 2,700 osteosarcoma grant records (most only mention osteosarcoma in passing) |
| NCI Genomic Data Commons (TARGET-OS) | Tumour RNA sequencing from 88 patients; open copy-number files (SNP-array gene-level and segment calls, with whole-genome calls as a check) from 81 patients | 189 copy-number files |
| GTEx v8 and the Human Protein Atlas | Normal-tissue expression and protein location | 54 tissues |
| NCBI Sequence Read Archive | Metadata on canine osteosarcoma genomes | 747 runs |
| ChEMBL | Approved and phase 3 drugs and their protein targets, for the repurposing screen | 2,400 drugs on 1,141 genes |
| bioRxiv, medRxiv and Research Square | Preprints from June 2025 to November 2026, for the new-evidence scan (labelled as preprints) | about 100 titles screened |

Nothing here uses private patient data.

## How claims were checked

1. **Primary sources first.** Numbers were taken from the original paper, registry record or database wherever possible, not from reviews or press coverage.
2. **Separate audit passes.** Before release, every headline claim in every report was re-checked by a separate review pass that did not see the original reasoning. These passes were run by AI models, not by independent people. The eleven earlier reports were audited on November 14, 2026; the three newest (approved drugs, copy number, what's new) on November 20, 2026, when a repo-wide consistency check was also run and both sets of findings were applied (`research_notes/Audit/`). The research-engine reports (cycles 1 to 20), the teen-access brief and the public pages were re-checked by separate AI review passes on November 25 to 28, and their findings were applied (see each report's change log). The reviewers checked trial registries, PubMed and NIH records directly, and recomputed statistics from the data files. Of about 690 claims checked across the November 14 and 20 rounds, most were confirmed as written. The rest were wrong, overstated, out of date or unverifiable, and were corrected or labelled.

   **These audits were run by frontier AI models working as independent reviewers, not by people.** The models are named above, in the section on which AI models did the work and the checks. The audits were rigorous and caught real errors, but they are not a substitute for review by independent scientists. No person outside the project has yet checked this work. A third-party audit is welcome: start with [AUDIT_GUIDE.md](AUDIT_GUIDE.md).
3. **Corrections are shown, not hidden.** Each report ends with a change log listing what changed and why. Several early conclusions were overturned by later checking, and the reports say so.
4. **Confidence labels.** Key numbers carry a label for where they came from:
   - **(registry):** posted on ClinicalTrials.gov.
   - **(paper, full text):** read in the full published paper.
   - **(paper, abstract only):** only the abstract could be read.
   - **(press release only):** no peer-reviewed source found.
   - **(our calculation):** computed by this project from the data files.
   - **(preprint, abstract only):** only the abstract of a preprint, which has not been peer-reviewed, was read.

## What the AI did well, and where it went wrong

The AI was fast at reading and cross-referencing at a scale no single person could manage, and at writing code to count things exactly. It also made real mistakes, which checking caught:
- trial IDs that did not exist;
- a benchmark applied where it did not fit;
- a paper counted twice;
- "unpublished" trials that had in fact been published;
- genes mislabelled by automated text mining;
- drug results that turned out not to be osteosarcoma data.

The lesson built into this project is that every AI-generated claim needs checking against its source, and that some errors almost certainly remain. Please report any you find.

## Limits

- **Not peer-reviewed.** Findings are leads for researchers to test, not conclusions.
- **Abstracts, not always full texts.** Many papers could be read only as abstracts, because some publishers block automated access.
- **Automated tagging is approximate.** Paper types, gene names and trial scopes were assigned by software, with known error rates documented in each report.
- **Registries are incomplete.** ClinicalTrials.gov misses trials registered only in Europe or China, and many trials never post results.
- **English-language sources.** Chinese-language databases could not be searched, although about a fifth of new osteosarcoma trials now run in China.
- **Not medical advice.** Nothing here is a recommendation about any patient's care.

## Re-running the analyses

The code, the results and the audit records are public on GitHub: [see the code and data on GitHub](https://github.com/mgegen15-dev/For_John). Some raw downloads are not stored there; the table below and the [data manifest](DATA_MANIFEST.md) say which. An outside expert can check the work from there, and the [auditor's guide](AUDIT_GUIDE.md) gives a short route through it.

A frozen version of everything described here is tagged `v1.1` in git (November 27, 2026, after the history rewrite described in the auditor's guide); `v1.0` (November 23) is the original review without the research engine. [DATA_MANIFEST.md](DATA_MANIFEST.md) lists every data file with its checksum and retrieval date, and `requirements.txt` pins the software versions.

Most analyses can be rebuilt from public data with the scripts in `tools/`. A few counts (registry spot checks, some PubMed searches, and the new-evidence scan) were made with one-off database queries described in the report concerned.

**Requirements:** Python 3.10 or newer, internet access, and the pinned packages in `requirements.txt`. Run every script from the repository root.

```bash
pip install -r requirements.txt
```

| Script | What it builds | Network | Time |
|---|---|---|---|
| `tools/nih_funding_tracker.py` | `data/nih_*_projects.csv` (NIH funding) | NIH RePORTER | a few minutes |
| `tools/trial_miner.py` | `data/osteosarcoma_trials.csv` (all registered trials) | ClinicalTrials.gov | about a minute |
| `tools/retag_trial_scope.py` | re-tags trial scope in the trials CSV | none | seconds |
| `tools/trial_analysis.py` | stop reasons, design trends, `data/osteosarcoma_trials_flags.csv` | none | seconds |
| `tools/trial_publication_check.py` | `data/osteosarcoma_trials_publications.csv` (publication check) | Europe PMC | a few minutes |
| `tools/pooled_controls.py` | `data/osteosarcoma_posted_outcomes.csv` (posted trial results) | ClinicalTrials.gov | a few minutes |
| `tools/pool_relapse_benchmarks.py` | the drug-class comparison table (prints it) | none | seconds |
| `tools/literature_fetch.py` | `data/literature/` (33,000 PubMed records; large, not stored in git) | PubMed, PubTator3 | about 30 minutes |
| `tools/literature_map.py` | `data/osteosarcoma_gene_evidence.csv`, `data/osteosarcoma_paper_tags.csv` | none (needs the fetch above) | about a minute |
| `tools/paper_mill_flag.py` | `data/osteosarcoma_evidence_risk_*.csv` | none (needs the map above) | seconds |
| `tools/surface_targets.py` | `data/osteosarcoma_surface_target_candidates.csv` | NCI GDC, GTEx, Human Protein Atlas | about 30 minutes (downloads 370 MB) |
| `tools/lung_metastasis_map.py` | `data/lung_metastasis_*.csv` | none (needs the literature fetch) | about a minute |
| `tools/copy_number_map.py` | `data/osteosarcoma_copy_number_frequencies.csv` and the biomarker sample-size figures (`python3 tools/copy_number_map.py all`) | NCI GDC (downloads 189 open files, about 274 MB); reuses the RNA files from `tools/surface_targets.py` | several minutes |
| `tools/repurposing_screen.py` | `data/osteosarcoma_repurposing_candidates.csv` (stages `chembl`, `build`, `pubmed`, `ctgov`, `score`) | ChEMBL, PubMed, ClinicalTrials.gov; needs the RNA summary from `tools/surface_targets.py` | about an hour (the PubMed stage takes about 40 minutes) |
| `tools/survival_analysis.py` | `data/osteosarcoma_survival_results.csv` (lead markers against survival) | NCI GDC (open TARGET-OS clinical files, downloaded to `data/survival_raw/`, not stored in git); reuses copy-number and RNA files | a few minutes |
| `tools/knowledge_graph.py` | `data/osteosarcoma_knowledge_graph_edges.csv`, `_contradictions.csv`, `_hidden_links.csv` (`fetch`, `build`, `abc`) | PubTator3, ChEMBL; needs the literature fetch | about an hour first time; under a minute from cache |
| `tools/build_explorer_data.py` | `docs/data/explorer.json` (the evidence explorer) | none | seconds |
| `tools/engine_cycle01_ramp1.py` | engine cycle 1: `data/engine/cycle01/results.csv`, `summary.json` and the forest plot | NCBI GEO (three series matrices and platform tables, about 200 MB); reuses the TARGET-OS files (run `tools/survival_analysis.py fetch` and `build` first; `build` needs `tools/copy_number_map.py`'s files) | a few minutes |
| `tools/engine_cycle02_fetch.sh`, then `tools/engine_cycle02_cxcr4.py` | engine cycle 2: `data/engine/cycle02/results.csv`, `summary.json`, `sample_values.csv` and two forest plots | NCBI GEO (nine datasets, about 1.5 GB) | about ten minutes to download, one minute to run |
| `tools/engine_cycle03_9p21.py` (`fetch`, then no argument) | engine cycle 3: `data/engine/cycle03/results.csv`, `summary.json` and one figure (a per-patient table is written to `raw/` and kept out of git) | cBioPortal public API (five studies, a few megabytes) | a minute |
| `tools/engine_cycle04_mtap_trials.py` (`fetch`, then no argument) | engine cycle 4: `data/engine/cycle04/trials.csv`, `trials_classified.csv`, `summary.json`; the hand classification is `classification.csv` | ClinicalTrials.gov (results change as the registry changes) | a minute |
| `tools/engine_cycle05_06_depmap.py` (`fetch`, then no argument) | engine cycles 5 and 6: `data/engine/cycle05/` and `cycle06/` results, line tables and two figures | DepMap public releases on Figshare (six files, about 2.5 GB) | several minutes to download, under a minute to run |
| `tools/engine_cycle07_ccne1.py` (`fetch`, then no argument) | engine cycle 7: `data/engine/cycle07/` results, trial tables and one figure (a per-patient table is written to `raw/` and kept out of git) | cBioPortal and ClinicalTrials.gov; needs cycle 3's fetch | a minute |
| `tools/engine_cycle08_scan.py` | engine cycle 8: `data/engine/cycle08/alterations.csv`, `hits.csv`, `summary.json` and one figure | none new; needs the downloads of cycles 3, 5 and 7 | about two minutes |
| `tools/engine_cycle09_suppressor_scan.py` (`fetch`, then no argument) | engine cycle 9: `data/engine/cycle09/` loss calls, checks, hits, patient frequencies and one figure | DepMap Figshare (three files, about 150 MB) and cBioPortal; needs the downloads of cycles 3, 5 and 8 | about a minute |
| `tools/engine_cycle10_prism.py` (`fetch`, then no argument) | engine cycle 10: `data/engine/cycle10/` results, osteosarcoma line table and one figure | PRISM Repurposing 20Q2 on Figshare (six files, about 340 MB); needs the DepMap downloads of cycles 5 and 9 | a few minutes to download, about a minute to run |
| `tools/engine_cycle11_targets.py` | engine cycle 11: `data/engine/cycle11/` results, tumour-cell table and one figure | none new; needs cycle 2's downloads | a few minutes |
| `tools/engine_cycle12_teen_access.py` (`fetch`, then no argument) | engine cycle 12: `data/engine/cycle12/` trial tables, counts and one figure; the hand classification is in `hand_classification.csv` | ClinicalTrials.gov API (about 2,300 records; raw records not in git) | a minute |
| `tools/engine_cycle13_dog_inflammation.py` (`fetch`, then no argument) | engine cycle 13: `data/engine/cycle13/` results and one figure | NCBI GEO GSE180303 and the GPL3738 annotation (about 23 MB) | seconds |
| `tools/engine_cycle14_macrophages.py` | engine cycle 14: `data/engine/cycle14/` results and one figure | none new; needs cycle 1's downloads and the TARGET-OS files (`tools/survival_analysis.py fetch` and `build`) | under a minute |
| `tools/engine_cycle15_chemo_response.py` | engine cycle 15: `data/engine/cycle15/` results and one figure | the GPL570 annotation from GEO (about 8 MB); needs cycle 1's downloads and the TARGET-OS files (`tools/survival_analysis.py fetch` and `build`) | under a minute |
| `tools/engine_cycle16_fda_guidance.py` | engine cycle 16: `data/engine/cycle16/` counts and one figure | none new; needs cycle 12's registry download | seconds |
| `tools/engine_cycle17_fda_all_trials.py` (`fetch`, then no argument) | engine cycle 17: `data/engine/cycle17/` trial table, counts and one figure | ClinicalTrials.gov API (about 4,600 records; raw records not in git) | a minute |
| `tools/engine_cycle18_sarcoma_teen_access.py` (`fetch`, then no argument) | engine cycle 18: `data/engine/cycle18/` trial table and counts | ClinicalTrials.gov API (about 640 records; raw records not in git) | a minute |
| `tools/engine_cycle19_trial_geography.py` | engine cycle 19: `data/engine/cycle19/` states and trials tables | none new; needs cycle 12's registry download | seconds |
| `tools/engine_cycle20_immune_response.py` (`fetch`, then no argument) | engine cycle 20: `data/engine/cycle20/` results and one figure | NCBI GEO GSE289059 (under 1 MB); needs cycle 1's downloads and the TARGET-OS files (`tools/survival_analysis.py fetch` and `build`) | seconds |
| `tools/engine_cycle21_dog_replication.py` (`fetch`, then no argument) | engine cycle 21: `data/engine/cycle21/` results and one figure | NCBI GEO GSE238110 (counts and series matrix), Mannheimer et al. 2023 Supplementary Data 1 from the publisher's file host and Garg et al. 2026 Table S2 from Europe PMC (four files, about 6.4 MB); needs cycle 13's `data/engine/cycle13/summary.json` (in git) | under a minute |
| `tools/engine_cycle22_copy_number_response.py` (`fetch`, then no argument) | engine cycle 22: `data/engine/cycle22/` results and one figure | NCBI GEO GSE154540 series matrix and the GPL5477 platform table (about 19 MB); imports cycle 15's script, no download from it | seconds |
| `tools/engine_cycle23_9p21_response.py` (`fetch`, then no argument or `--dest DIR`) | engine cycle 23: `data/engine/cycle23/` results and one figure | GEO GSE33153 and ArrayExpress E-MTAB-3034 annotations, the SNP 6.0 library file, marker positions and the Leiden authors' values (about 90 MB), then 79 raw array files (4.2 GB) streamed to a RAM disk and not kept; needs three of cycle 1's downloads | 15 minutes to an hour |
| `tools/engine_cycle24_myc_rna_replication.py` (`fetch`, then no argument) | engine cycle 24: `data/engine/cycle24/` results and one figure | NCBI GEO GSE87437 series matrix and GPL570 annotation, plus the GSE21257 files used only for the overlap check (about 30 MB); imports cycle 1's and cycle 15's scripts, no download from them | seconds |
| `tools/engine_cycle25_single_cell_targets.py` (`fetch`, then `stage1`, `controls`, `panel`, or no argument for all three) | engine cycle 25: `data/engine/cycle25/` controls, results and two figures | NCBI GEO GSE152048, GSE162454, GSE299023, GSE318840 and GSE270231 single-cell counts, GEO records and GENCODE v32 (about 2.4 GB); stage 1 needs infercnvpy 0.7.0 and runs the committed cell-calling code in the plan's `pipeline/` folder | about 15 minutes on 4 cores, plus the download |
| `tools/engine_cycle26_kinase_pill_cells.py` (`fetch`, then `step0` or no argument) | engine cycle 26: `data/engine/cycle26/` results, Step 0 record, reference percentiles, the osteosarcoma cell-line table and one figure | GDSC release 8.5, the Sanger model list, Project Score CRISPR release 2, PRISM's per-dose file and three DepMap 24Q4 files (about 1.05 GB, via `tools/engine_cycle26_fetch.py`, which checks every file's SHA-256); needs the shared DepMap, DEMETER2 and PRISM files of cycles 5–10 | under three minutes |
| `tools/check_site.py` | runs the quality gate in [PROCESS.md](PROCESS.md): review status (content fingerprints), internal links, built pages, scorecard, cited commits, plan-before-script order, banned terms. It re-runs `tools/build_site.py`, so it can rewrite pages under `docs/` | none | under a minute |
| `tools/build_manifest.py` | `DATA_MANIFEST.md` and `data/raw_checksums.txt` (checksums of every data file and raw download; rewrites both) | none | a few minutes, for the checksums of large raw files |
| `tools/build_site.py` | the website's report pages (`docs/reports/*.html` and the other document pages) from the Markdown sources, with `markdown-it-py` | none | seconds |

Three hand-curated files are not produced by a script:
- `data/drug_targets_curated.json`, the drug-to-target map;
- the published and basket-trial benchmark tables, `data/osteosarcoma_relapse_benchmarks_published.csv` and `data/osteosarcoma_relapse_benchmarks_basket.csv`.

Each row in the two benchmark tables records its source.

Live databases change, so a re-run will give slightly different numbers from the dates stamped in each report.

## Contact and corrections

Please [open an issue on GitHub](https://github.com/mgegen15-dev/For_John/issues). Corrections are as valuable as confirmations.
