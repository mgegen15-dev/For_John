# Weekly independent audit, 2026-11-30

*A scheduled frontier-AI review session that wrote none of the files it checked. It follows `PROCESS.md` rule 5 (weekly). No public file and no line of `data/review_log.csv` was changed. This record is the only file committed, on branch `audit/2026-11-30`.*

## Scope

1. **Gate.** `python3 tools/check_site.py` and `python3 tools/check_site.py --list` at `main` commit `0f26b2f`.
2. **Files listed as DUE:** none.
3. **The three oldest "legacy" files.** All 14 legacy files share the same `last_checked` date (2026-11-20) in `data/review_log.csv`, so the tie was broken by the date of each file's last commit, oldest first:
   - `reports/NIH funding for osteosarcoma.md` (last commit 2026-11-14 19:06 UTC)
   - `reports/Evidence risk flags for osteosarcoma genes.md` (2026-11-14 19:08 UTC)
   - `reports/Osteosarcoma clinical trials landscape.md` (2026-11-19 03:35 UTC)
4. **Five random claims** from files listed as ok, drawn from `reports/`, `briefs/`, `FAMILIES.md` and `docs/index.html`. Method: the ok files in those places were sorted by path; `random.Random("2026-11-30")` drew 5 files with `sample`, then for each file one line containing a digit and more than 40 characters with `choice` (HTML stripped of tags, scripts and styles first). The script is reproduced at the end of this record.

## Method

- **Environment.** The container has Python 3.11. `pip install -r requirements.txt` fails there, because `numpy==2.5.3` needs Python 3.12 or newer, and the first gate run failed its `built` check ("needs markdown-it-py"). After installing the unpinned current packages for Python 3.11 (`python3 -m pip install markdown-it-py mdit-py-plugins pandas numpy scipy matplotlib h5py`), all seven gate checks passed (review, links, built, score, commits, order, wording). See finding 8.
- **NIH report.** Every number in the summary, the tier table, the by-year table, the funder and grant-type lists, the topic table and the gap bullets was recomputed from `data/nih_osteosarcoma_projects.csv` and `data/nih_neuroblastoma_projects.csv` with pandas, and the topic table with `python3 tools/nih_funding_tracker.py --topics`. "Largest single programme" was re-derived by grouping on core project number. The NCI budget and the alternative-rule neuroblastoma totals ($226.8M, $30.4M) need the parent award records, which are not in the CSV, and were not recomputed.
- **Evidence risk report.** The headline comparison, intervals (Wilson), 2010–2019 rates, the narrow-template comparison, the 418/411/7 breakdown and the IL-6 cell-only share were recomputed from `data/osteosarcoma_paper_tags.csv`. The gene counts, flag rules, fragility count, every row of the targets table and every named high-risk gene were checked in `data/osteosarcoma_evidence_risk_genes.csv`, and the journal list in `data/osteosarcoma_evidence_risk_journals.csv`. The 11 retracted PMIDs named in the text were looked up in PubMed (E-utilities, today): titles and "Retracted Publication" status match the descriptions. The CDK4/6 (14) and DNMT1 (4) trial counts were recounted in `data/osteosarcoma_trials.csv` with the drug patterns in `data/drug_targets_curated.json`.
- **Trials report.** `python3 tools/trial_analysis.py` was re-run, and the main counts were recomputed independently from `data/osteosarcoma_trials.csv`, `data/osteosarcoma_trials_flags.csv` and `data/osteosarcoma_trials_publications.csv` (scope, status, allocation, sites, posted results, enrolment, the 23/949 and 21/~810 lists). The stop reasons of the six named trials were read in the CSV. The five PubMed abstracts cited (PMIDs 28263383, 31838406, 31447583, 40138604, 36469563) were fetched and every figure quoted from them compared.
- **Consistency.** The three reports' headline numbers were compared with `docs/index.html`, `SUMMARY.md`, `PREDICTIONS.md`, `RESEARCH_QUEUE.md` and the other reports that quote them (grep for each number).
- **Wording rules.** No use of the AI model's or its maker's name and no "not a scientist" in the three files (grep; the gate's wording check also passed).

## Findings

### 1. OVERSTATEMENT: most of the "99 stopped osteosarcoma trials" and nearly all of the "1,970 patients" are multi-cancer basket trials

- **File:** `reports/Osteosarcoma clinical trials landscape.md`, Summary and "Why trials stop". Repeated in `docs/index.html` (findings list, "Trials fail for lack of patients"), `SUMMARY.md` line 17, `reports/Osteosarcoma research landscape and gaps.md` line 113 and `reports/Ranked leads and research partners.md` line 180.
- **Quote:** "Osteosarcoma trials mostly fail to finish rather than fail to work. Of the 99 interventional trials that were terminated, withdrawn or suspended, 44 stopped mainly for poor recruitment ... the 65 terminated trials had enrolled about 1,970 patients before they stopped." SUMMARY.md: "Of 99 osteosarcoma trials that stopped early". Research landscape: "Across registered osteosarcoma trials ... the 65 terminated trials had enrolled about 1,970 patients".
- **Problem:** the 99 are every interventional trial that lists osteosarcoma among its conditions. 83 of them are basket trials of many cancers, 14 are osteosarcoma-only and 2 bone-sarcoma. Of the 1,967 patients in terminated trials, 1,853 were in basket trials, 108 in the 11 terminated osteosarcoma-only trials and 6 in bone-sarcoma trials. Most of those patients did not have osteosarcoma. A reader, including a family, will read "osteosarcoma trials ... enrolled about 1,970 patients" as about 1,970 osteosarcoma patients. The reports never say that the stop-reason and patient counts are mostly basket trials.
- **Evidence:** `data/osteosarcoma_trials.csv`, interventional trials with status TERMINATED, WITHDRAWN or SUSPENDED: scope basket 83, os_only 14, bone_sarcoma 2. Terminated enrolment by scope: basket 52 trials / 1,853; os_only 11 / 108; bone_sarcoma 2 / 6. Stop reason by scope (flags file): osteosarcoma-only, 11 poor recruitment, 1 lack of efficacy, 2 other; basket, 31 recruitment, 20 business, 6 efficacy, 9 none given, and the rest.
- **The main conclusion survives.** In the 14 osteosarcoma-only trials, recruitment (11) outnumbers lack of efficacy (1) by even more.
- **Suggested fix:** say "trials that include osteosarcoma (83 of the 99 are multi-cancer trials)"; give the osteosarcoma-only figures alongside (14 stopped: 11 for poor recruitment, 1 for lack of efficacy; 11 terminated with 108 patients); and say that the ~1,970 patients were in trials of several cancers, most not osteosarcoma. Apply the same wording to the index line, SUMMARY.md, Research landscape line 113 and Ranked leads line 180.

### 2. ERROR: "the five largest have not updated their records in years"

- **File:** `reports/Osteosarcoma clinical trials landscape.md`, Summary.
- **Quote:** "we count 27 randomized trials devoted to osteosarcoma alone across about four decades, and the five largest have not updated their records in years."
- **Problem:** the five largest of the 27 randomized osteosarcoma-only trials include recently updated records:
  - NCT00134030 (EURAMOS-1, completed, results posted, updated 2023-06-07);
  - NCT05691478 (AOST2032, updated 2026-10-27);
  - NCT07871864 (FOSTER, updated 2026-10-26).
  The sentence seems to mean the five large randomized trials with status "unknown" (738, 400, 362, 160, 158 planned), which the body describes correctly.
- **Evidence:** `data/osteosarcoma_trials.csv`, os_only, INTERVENTIONAL, RANDOMIZED, sorted by enrolment: 1,334 (NCT00134030), 1,122 (NCT05691478), 738 (NCT02273583, updated 2016), 530 (NCT07871864), 400 (NCT01669369, updated 2016).
- **Suggested fix:** "and the five largest whose status is 'unknown' have not updated their records in years."

### 3. INCONSISTENCY: the "about 7 to 9" efficacy range leaves out the reading the text itself sets up

- **File:** `reports/Osteosarcoma clinical trials landscape.md`, "Why trials stop", Summary and "What this connects to". The figures are repeated in `docs/index.html`, `SUMMARY.md` line 17, Research landscape line 113 and Ranked leads line 180.
- **Quote:** "So **about 7 to 9 trials stopped for lack of efficacy**, depending on how these mixed reasons are read ... Poor recruitment ended roughly five to six times as many trials."
- **Problem:** the text names two trials grouped under efficacy that may not belong there (NCT06566092, a company decision; NCT03468075, "stopping rules met"). It also names two trials grouped under recruitment that also cite futility or a missed objective. Read strictly, efficacy is 7 − 2 = 5; read broadly, 7 + 2 = 9. So the range the text's own reasoning supports is 5 to 9, not 7 to 9. The ratio is then about 5 to 9 times (44/9 ≈ 4.9; 44/5 ≈ 8.8), not "five to six".
- **Effect:** this understates the report's point rather than overstating it, but the stated range does not follow from the stated reasoning.
- **Evidence:** `data/osteosarcoma_trials_flags.csv`, `why_stopped` in `data/osteosarcoma_trials.csv`; the 7 efficacy-grouped trials are NCT00788125, NCT01189253, NCT03013127, NCT03458728, NCT03468075, NCT04861948, NCT06566092.
- **Suggested fix:** "about 5 to 9", with "Poor recruitment ended roughly five to nine times as many trials". Or keep 7 to 9 and explain why the two efficacy-grouped trials are kept. Update the index, SUMMARY and the two other reports to match.

### 4. ERROR: three "largest single programme" figures in the NIH topic table are split by title changes

- **File:** `reports/NIH funding for osteosarcoma.md`, "By topic" table, last column.
- **Quotes and problems:**
  - "Immunotherapy and the immune system ... NCI in-house immune-evasion project, $4.9M (19%)". The project ZIABC012056 received $6.41M in this topic over FY2021–2025 (24%). Its FY2022 record's title has extra spaces ("osteosarcoma␣␣␣␣␣␣microenvironment"), so a title-based grouping drops that $1.46M year.
  - "Laboratory models ... MD Anderson PDX U01, $2.0M (20%)". U01CA199221 ("Osteosarcoma: Patient Derived Xenograft Preclinical Testing", renewed in 2021 as "Genomically informed agent selection and testing in osteosarcoma patient-derived xenograft models") has $3.60M in this topic (36%), $3.08M of it at MD Anderson (2017–2025) and $0.52M at Albert Einstein (2015–2016). $2.0M is only the post-2021 renewal title.
  - "Dogs and comparative oncology ... NCI Comparative Oncology Program laboratory, $13.6M (48%)". Project ZIABC011692 has $14.57M (51%) in this topic. Its FY2016 record is titled "COP Laboratory" ($0.93M) and was left out. The gap bullet's "$15.3M ... (54%)", which also counts ZIGBC011619, is consistent with the data.
- **Evidence:** `data/nih_osteosarcoma_projects.csv`, focused + substantial tiers, 2015–2025, topic regexes from `tools/nih_funding_tracker.py`, grouped by `core_project_num`. All other topic-table cells were reproduced exactly: DKK-1 $3.3M (7%, 14%); genome project $20.4M (54%); Genetic Modifiers $13.7M (93%); testicular R01 $3.2M (67.6%, shown as 68%); liquid-biopsy R37 $2.8M (85%).
- **Suggested fix:** group by core project number. Immune: "NCI in-house immune-evasion project, $6.4M (24%)". Laboratory models: "Patient-derived xenograft U01 (Albert Einstein, then MD Anderson), $3.6M (36%)". Dogs: "$14.6M (51%)". No headline number changes.

### 5. MINOR: IL-6 "34% cell-line-only" uses a different base from the rest of the section

- **File:** `reports/Evidence risk flags for osteosarcoma genes.md`, "What this means for the leads".
- **Quote:** "For IL-6, 34% of all its osteosarcoma papers are cell-line-only (our calculation)."
- **Problem:** 34% (93 of 270) is the share among non-review IL-6 papers of all years. The table directly above, and the rest of the report, use non-review papers since 2010 (178 for IL-6), where the cell-line-only share is 25% (44 of 178). Over all 284 IL-6 papers including reviews it is 33%. The number is defensible but its base is not stated and differs from the table's.
- **Evidence:** `data/osteosarcoma_paper_tags.csv`, papers whose `genes` include IL6.
- **Suggested fix:** "34% of its non-review osteosarcoma papers of all years (25% of those since 2010) are cell-line-only".

### 6. MINOR: "finished trials" includes six with unknown status

- **File:** `reports/Osteosarcoma clinical trials landscape.md`, "Finished trials with no posted results and no paper citing their registry number".
- **Quote:** "Among interventional trials that ended between 2010 and 2023, the automated check found 23, covering 949 patients."
- **Problem:** 6 of the 23 have status UNKNOWN. Their completion date is the sponsor's expected date, so they are not known to have ended. The other 17 are completed (12) or terminated (5).
- **Evidence:** `data/osteosarcoma_trials_publications.csv` joined to `data/osteosarcoma_trials.csv`: interventional, no posted results, `papers_citing_nct` 0, completion 2010–2023 gives COMPLETED 12, UNKNOWN 6, TERMINATED 5 (949 patients).
- **Suggested fix:** "trials that ended, or were due to end, between 2010 and 2023 (6 of the 23 have unknown status)".

### 7. MINOR: the cycle 4 row for NCT07382544 says "any solid tumour", which applies only to dose escalation (random claim 4)

- **File:** `reports/Engine cycle 4 - MTAP-selected trials open to osteosarcoma.md`, table of the twelve trials with a US site.
- **Quote:** "| NCT07382544 | Navlimetostat with olaparib | M.D. Anderson Cancer Center | 1 | Any solid tumour with MTAP loss |"
- **Problem:** drug, sponsor, phase and recruiting status are correct; BMS-986504 and MRTX1719 are both named for navlimetostat in the report. But the eligibility criteria read: "For the dose escalation, any solid tumor is eligible, but enrollment will be enriched for CCA and pancreatic cancer. For the pharmacodynamic expansion, patients must have ... CCA or pancreatic cancer." A family reading this table could overestimate the chance of a place.
- **Evidence:** ClinicalTrials.gov API v2 record NCT07382544, read 2026-11-30. Minimum age 18, which matches the table's header.
- **Suggested fix:** "Any solid tumour with MTAP loss in the dose-escalation part only, enriched for bile-duct and pancreatic cancer; the expansion part is limited to those".

### 8. MINOR (process; not a public file): `requirements.txt` says Python 3.10+ works, but its pins need 3.12+

- **File:** `requirements.txt`. It is not on the public-file list.
- **Quote:** "Python 3.13.18 was used; any Python 3.10 or newer should work."
- **Problem:** `numpy==2.5.3` needs Python 3.12 or newer, so `pip install -r requirements.txt` fails on 3.10 and 3.11, and installs nothing. On a fresh machine the gate then fails its `built` check until markdown-it-py is installed by hand. The scheduled weekly session ran into this today.
- **Suggested fix:** "Python 3.12 or newer is needed for the pinned versions".

## Five random claims, checked from scratch

| # | File | Claim | Result |
|---|---|---|---|
| 1 | `reports/Engine cycle 5 - do osteosarcoma cells without MTAP depend on PRMT5.md` | "PRMT5's partner WDR77, knockout: −0.37 across all cancers (−0.43 to −0.30); in osteosarcoma −0.52 (−2.13 to +1.09), two lines." | **Correct.** Osteosarcoma recomputed from `data/engine/cycle05/lines.csv` (Welch t-test, 2 MTAP-lost against 15 intact lines): −0.518 (−2.126 to +1.091). All-cancer figure matches `data/engine/cycle05/summary.json` (−0.368, −0.433 to −0.302); the raw all-cancer DepMap files (about 2.5 GB, not in git) were not downloaded. "Two lines" means the two MTAP-lost lines. |
| 2 | `reports/Engine cycle 6 - do osteosarcoma cells with more CCNE1 depend on PKMYT1.md` | "As for cycle 5: `python3 tools/engine_cycle05_06_depmap.py fetch`, then `python3 tools/engine_cycle05_06_depmap.py`." | **Correct.** The script exists and handles the `fetch` argument (`tools/engine_cycle05_06_depmap.py` lines 35, 316–317). The download was not run. |
| 3 | `reports/Engine cycle 10 - do the gene-change weaknesses hold up with real drugs.md` | "T1, Adavosertib (WEE1), CCNE1 amplified, 631 (16), −0.21 (−0.73 to +0.30), Inconclusive" | **Matches `data/engine/cycle10/results.csv`** (n 631, 16 altered, d −0.2136, −0.7261 to 0.2989, Inconclusive). The raw drug-screen files are not in git, so the effect was not recomputed from raw data. |
| 4 | `reports/Engine cycle 4 - MTAP-selected trials open to osteosarcoma.md` | "NCT07382544, Navlimetostat with olaparib, M.D. Anderson Cancer Center, 1, Any solid tumour with MTAP loss" | **Correct, with the nuance in finding 7.** |
| 5 | `reports/Engine cycle 12 - how often can a teenager with osteosarcoma get into a drug trial.md` | "accept teenagers, 78, 5.4% (4.4–6.7%)" | **Correct.** Recomputed from `data/engine/cycle12/set_b.csv` minimum and maximum ages under the pre-registered definition: 78 of 1,434; Wilson 95% interval 4.38–6.74%. |

## Checked and correct (no finding)

**NIH funding report:**
- FY2025 tiers: 30 / $18.0M; 8 / $7.4M; 205 / $109.9M.
- Every cell of the by-year table, including the 2018 and 2024 upper bounds and the decade totals ($108.3M, $166.6M, $211.8M).
- Four-fold growth since 2015; the quarter of one percent; NB 2.0–2.1 times.
- In-house share 33.8%; NCI $101.3M (94%); every grant-type figure; K and F total $4.8M.
- Substantial tier $58.3M, of which $55.3M (95%) is multi-cancer; the named programme sums.
- 86% genomics concentration; the canine U01s $7.2M, and $1.26M in FY2025.
- ctDNA: R37 $814K and K08 $254K in FY2025; all ctDNA money since FY2020, all at Dana-Farber.
- Sarcoma SPORE Project 3, $478K, focused.

**Evidence risk report:**
- 18,937 papers; 2,816 (14.9%) / 244 / 8.7% (7.7–9.8%); 16,121 / 167 / 1.0% (0.9–1.2%); 8.4-fold.
- 2010–2019: 12.6% against 1.2%, 10.5-fold. Narrow template: 96/1,115 against 148/1,701; 14.7% against 11.4%.
- 418 = 411 + 3 reviews + 4 pre-2010. 362 genes: 75 / 100 / 187. 52 fragile.
- Every row of the targets table and every named high-risk gene with its counts.
- All eight journal counts. CDK4/6 14 trials; DNMT1 4 trials.
- Every retracted-paper description, against PubMed.

**Trials landscape report:**
- 758 / 603; stop-reason table; terminated 1,813 + 154; suspended 1,521 (1,122 AOST2032); withdrawn 0.
- Every cell of the period table; 98 / 27 / 10 / 495.
- China 64 trials with 0 results posted; US 131 of 384.
- 79 trials and the endpoint table; the four OS-primary trials.
- 147 trials with posted results, 92 of them completed; 45 trials, 4 without results.
- The unknown-status table's enrolments and NCT04359550's April 2020 update; 1,080 planned.
- 23/949 and 21/~810.
- Every figure quoted from GLATO 2006, OSII-TTP, the intra-arterial cisplatin study, JCOG0905 and the socazolimab phase 1/2 abstracts.
- CabOSTar 10, robatumumab 219, Iovance TIL 5, and their quoted reasons.
- The FOSTER start date and size.

**Consistency:** the NIH figures in `SUMMARY.md` line 46, the 8.7% / 1.0% on `docs/index.html` and `SUMMARY.md` line 42, and "27 randomized" in `SUMMARY.md` line 18 match their reports. `PREDICTIONS.md` P13 and `RESEARCH_QUEUE.md` do not conflict with these reports. The issues that carry into other files are listed under findings 1 and 3.

## Files found clean

- **None of the three legacy files reviewed is fully clean.**
  - `reports/Evidence risk flags for osteosarcoma genes.md` has one MINOR finding (5) and is otherwise correct. Once finding 5 is fixed or answered it can be stamped: `python3 tools/check_site.py --record "weekly audit 2026-11-30" research_notes/Audit/audit_weekly_2026-11-30.md "reports/Evidence risk flags for osteosarcoma genes.md"`.
  - `reports/NIH funding for osteosarcoma.md` needs finding 4.
  - `reports/Osteosarcoma clinical trials landscape.md` needs findings 1, 2, 3 and 6.
- The random claims in four of the five sampled files were correct as stated (cycles 5, 6, 10 and 12). Those files are already stamped ok, so nothing needs stamping. The cycle 4 file has MINOR finding 7.
- Fixing findings 1 and 3 changes `docs/index.html`, `SUMMARY.md`, `reports/Osteosarcoma research landscape and gaps.md` and `reports/Ranked leads and research partners.md`. These then become due, and need an independent re-check before they are stamped again.

## Sampling script

```python
import random, subprocess, re
out = subprocess.run(["python3","tools/check_site.py","--list"],capture_output=True,text=True).stdout
ok=[re.sub(r"^ok\s+checked \S+\s+","",l).strip() for l in out.splitlines() if l.startswith("ok")]
ok=[f for f in ok if f.startswith(("reports/","briefs/")) or f in ("FAMILIES.md","docs/index.html")]
ok.sort()
rng=random.Random("2026-11-30")
files=rng.sample(ok,5)
for f in files:
    txt=open(f,encoding="utf-8").read()
    if f.endswith(".html"):
        txt=re.sub(r"<script.*?</script>|<style.*?</style>","",txt,flags=re.S)
        txt=re.sub(r"<[^>]+>","\n",txt)
    lines=[l.strip() for l in txt.splitlines() if re.search(r"\d",l) and len(l.strip())>40 and not l.strip().startswith(("|---","http"))]
    print(f, rng.choice(lines))
```
