# Weekly independent audit, 2026-12-07

*A scheduled frontier-AI review session that wrote none of the files it checked. It follows `PROCESS.md` rule 5 (weekly). No public file and no line of `data/review_log.csv` was changed. This record is the only file committed, on branch `audit/2026-12-07`.*

## Scope

1. **Gate.** `python3 tools/check_site.py` and `python3 tools/check_site.py --list` at `main` commit `ee2f678`, on Python 3.13.18 after `pip install -r requirements.txt` (which succeeded). All seven gate checks passed: review, links, built, score, commits, order, wording.
2. **Files listed as DUE:** none.
3. **Files listed as "legacy":** none. All 51 public files are listed as ok, each with a fingerprinted check dated 2026-11-28 or later. So there were no legacy files to re-check this week.
4. **Five random claims** from files listed as ok, drawn from `reports/`, `briefs/`, `FAMILIES.md` and `docs/index.html`. Method as in the 2026-11-30 weekly audit: the ok files in those places were sorted by path; `random.Random("2026-12-07")` drew 5 files with `sample`, then for each file one line containing a digit and more than 40 characters with `choice` (HTML stripped of tags, scripts and styles first). The script is reproduced at the end of this record.

Because items 2 and 3 were empty, the five claims were checked more deeply than a single number each: where the raw public data could be downloaded, the result was recomputed from it with code written for this audit, not with the project's scripts.

## Method

- **Claim 1 (cycle 22).** The GSE154540 series matrix and the GPL5477 platform table were downloaded with the project's `fetch` command (SHA-256 of both matched the recorded values). The analysis was then redone with separate code: response labels from the sample titles, each array re-centred on its autosomal median, the median of probes within MTAP start to CDKN2A end ±100 kb (GRCh37), z-score, unadjusted logistic regression fitted by maximum likelihood, Wald intervals at 98.33% and 95%. MYC, CDKN2A alone, the ±500 kb window and the two binary 9p21 calls were recomputed the same way. The downloaded raw files were deleted afterwards.
- **Claim 2 (For Families).** The link target was checked in `docs/reports/`. The sentence around it ("the registry records on the day they were made (November 24, 2026)") was checked against the run dates of cycles 4 and 7. The counts in the cycle 4 report were compared with `data/engine/cycle04/summary.json` and `trials_classified.csv`. Every trial in group A of cycle 4 (25) and every counted, open trial in cycle 7 (8, plus one not counted) was then looked up on ClinicalTrials.gov (API v2, today) for status, minimum age and United States sites, to see whether the lists a family is pointed to have gone stale.
- **Claim 3 (survival report).** The PubMed abstract of PMID 39814020 was fetched (E-utilities, today) and compared with the sentence.
- **Claim 4 (cycle 16).** `data/engine/cycle12/set_b.csv` holds no start dates, so the start date, age limits and lead-sponsor class of all 1,434 trials were fetched from ClinicalTrials.gov today and the counts recomputed. The "accepts teenagers" flag was also re-derived from the saved minimum and maximum ages.
- **Claim 5 (cycle 1).** The PubMed abstract of PMID 37796823 was fetched. The GSE39055 series matrix was downloaded from GEO and the RAMP1 hazard ratio recomputed with a Cox model written for this audit (probe ILMN_1764754, z-scored, recurrence-free survival, 37 patients). The GEO record of GSE39058 was read to see how it relates to GSE39055.
- **Consistency.** The figures behind the five claims were compared with `docs/index.html`, `PREDICTIONS.md` (P15, P19, P46, P58, P59), `RESEARCH_QUEUE.md` (questions 1, 28 and 35) and the teen-access brief. The front page's "Of 33 trials ... two accepted patients under 18 (both from age 12)" was recounted from the cycle 4 and cycle 7 tables.
- **Wording rules.** A case-insensitive search of every public file for the names of AI models and their makers and for "not a scientist" found nothing; the gate's wording check also passed.

## Findings

One finding, class MINOR. No ERROR, OVERSTATEMENT or INCONSISTENCY was found.

### 1. MINOR: the cycle 1 report names GSE39055 as a cohort of the 2023 RAMP1 paper, but the paper's abstract names GSE39058 (random claim 5)

- **File:** `reports/Engine cycle 1 - does RAMP1 predict relapse.md`, "What was tested" and "What this means".
- **Quote:** "GSE39055 is one of the cohorts used by a 2023 paper reporting RAMP1 as a poor-prognosis marker (paper, abstract only; PMID 37796823)." And: "We did not see the association in GSE39055's recurrence data. That paper may have used a different end point or a high/low cut-off rather than a continuous measure; we read only its abstract, so we do not claim it is wrong."
- **Problem:** the abstract says "The prognostic value was analyzed using the GSE39058 and TARGET datasets." It does not mention GSE39055. GSE39058 is the combined series of that study; GSE39055 is its mRNA part (GEO lists GSE39058 as "SuperSeries of" GSE39040, GSE39052, GSE39055 and GSE39057). The identification is reasonable, and the pre-registration explains it (note added 2026-11-27), but the public report does not. A reader who checks the claim against its cited source, as the label "(paper, abstract only)" invites, will not find GSE39055 there. Nothing in the report's numbers or conclusions is affected.
- **Also, in the report's favour:** the abstract states "High RAMP1 expression correlated with poor prognosis relative to low RAMP1 expression (p < 0.05)", so a high/low comparison is what the abstract reports. The report's "may have used ... a high/low cut-off" is, if anything, more cautious than needed. The abstract does not say which end point was used.
- **Evidence:** PubMed abstract of PMID 37796823 (Xie et al., *PLoS One* 2023), read 2026-12-07; GEO record GSE39058, read 2026-12-07; `research_notes/Engine/cycle-01-ramp1/PREREGISTRATION.md` line 69.
- **Suggested fix:** "GSE39055 is the mRNA series of GSE39058, one of the two datasets used by a 2023 paper reporting RAMP1 as a poor-prognosis marker (paper, abstract only; PMID 37796823)." Optionally, in "What this means": "Its abstract compares high with low RAMP1 and does not name the end point; we used a continuous measure and recurrence."

## Five random claims, checked from scratch

| # | File | Claim | Result |
|---|---|---|---|
| 1 | `reports/Engine cycle 22 - does MYC copy number go with poor chemotherapy response.md` | "H3: 9p21 loss, 2.56, 0.98–6.71, 1.16–5.63, 0.020, Inconclusive" | **Correct, recomputed from the raw GEO files.** 50 arrays, 43,072 probes, no missing values, 21 poor responders; 12 probes in the region. Odds ratio per SD of loss 2.558; 98.33% CI 0.976–6.705; 95% CI 1.162–5.632; p = 0.0197. The lower end of the verdict interval is below 1, so "Inconclusive" follows from the pre-registered rule. One SD = 0.631 log2 units (report: 0.63). Also reproduced: MYC 1.186 (0.593–2.371; 95% 0.673–2.092; p = 0.555), 5 probes, SD 0.453; CDKN2A alone 2.606 (0.991–6.849; 95% 1.181–5.750), 8 probes; ±500 kb window 2.564 (0.863–7.620); binary calls 9 of 11 and 5 of 6 with a poor response. |
| 2 | `FAMILIES.md` | "[trials for tumours missing the MTAP gene](reports/engine-cycle-4-mtap-selected-trials-open-to-osteosarcoma.html)" | **Correct.** The page exists in `docs/reports/`. Cycles 4 and 7 were both run on November 24, 2026, as the sentence above the link says. The cycle 4 report's counts (97 found, 60 counted, 25 in group A, 1 naming bone sarcoma, 24 requiring MTAP loss, 12 with a US site, 1 from age 12 in China) match `data/engine/cycle04/`. **Registry drift check, today:** all 25 group A trials of cycle 4 and all 9 open-to-osteosarcoma trials of cycle 7 still have the same status, the same minimum age and the same US-site flag as in the saved tables. The lists are not stale. |
| 3 | `reports/Do the leads predict survival.md` | "fraction with loss of heterozygosity (LOH ...), the measure a 2025 *Cell* paper found prognostic (paper, abstract only; PMID 39814020)" | **Correct.** PMID 39814020 is Espejo Valle-Inclan et al., *Cell* 2025;188(2):352–370. Its abstract ends: "we identify the level of genome-wide loss of heterozygosity as a strong prognostic indicator for high-grade osteosarcoma." The paper used whole-genome sequencing, which the report's next sentence ("Ours comes from SNP arrays, not whole genomes") reflects. |
| 4 | `reports/Engine cycle 16 - since the FDA guidance are new trials more open to teenagers.md` | "Of 1,083 company-led early-phase solid-tumour trials that started in 2020 or later and are recruiting or about to, 26 (2.4%) accept 12- to 17-year-olds. Prediction P46 (under 5%) was right." | **Correct.** With start dates and sponsor class fetched from ClinicalTrials.gov today for the 1,434 trials of cycle 12's Set B: company-led, started 2020 or later, 26 of 1,083 (2.40%); started earlier, 3 of 14; all trials, 72 of 1,406 and 6 of 28. The same counts result from today's age limits and from the saved ones. The "accepts teenagers" flag re-derived from the saved ages matches for all 1,434 rows. P46 in `PREDICTIONS.md` (lines 58 and 108) says the same. "About 1 in 40" is a fair rounding of 2.4%. |
| 5 | `reports/Engine cycle 1 - does RAMP1 predict relapse.md` | "The 2023 paper. We did not see the association in GSE39055's recurrence data. That paper may have used a different end point or a high/low cut-off rather than a continuous measure; we read only its abstract, so we do not claim it is wrong." | **Correct, with the nuance in finding 1.** Recomputed from the GSE39055 series matrix: 37 patients, 18 recurrences, RAMP1 hazard ratio per SD 0.890 (95% CI 0.545–1.454), as the report's table says (0.89, 0.55–1.45). The paper exists and reports high RAMP1 as a poor-prognosis marker. The sentence is suitably cautious. |

## Checked and correct (no finding)

**Consistency of the five claims with other public files:**

- `RESEARCH_QUEUE.md` questions 28 and 35 give the cycle 22 figures as the report does (MYC 1.19, 0.59–2.37; CCNE1 0.86, 0.42–1.77; 9p21 loss 2.56, 0.98–6.71, "just missing the rule", "one cohort of 50").
- `PREDICTIONS.md` P58 (wrong) and P59 (right) match the cycle 22 report, including both intervals.
- `docs/index.html`, "Cycles 15, 22": "a first repeat, measuring MYC copy number in 50 new patients, was inconclusive". Matches. The front page does not promote the 9p21 result, which fits the report's own caution.
- `RESEARCH_QUEUE.md` question 1 (RAMP1: 0.99, 0.74–1.32, 53 events, against 2.30) matches the cycle 1 report.
- `docs/index.html`: "Of 33 trials an osteosarcoma patient with MTAP or CCNE1 changes could join on paper, two accepted patients under 18 (both from age 12)". Recounted: 25 (cycle 4) + 8 (cycle 7), no trial in both lists; one from age 12 in each (NCT06796699, NCT04855656). Both still take patients from 12 today.
- `docs/index.html`: "Of 1,434 early-phase solid-tumour trials recruiting or about to (November 26), 78 accept 12- to 17-year-olds". Matches Set B (78 of 1,434).

**Statements about families in the files read:**

- `FAMILIES.md` was read in full. It gives no medical advice, carries no statistic that could be read as a personal prognosis, says the trial lists are "research documents, not recommendations", dates them, and tells the reader to check with ClinicalTrials.gov and the care team. It says "frontier AI models" and "not by a doctor".
- The "For families" paragraph of the cycle 22 report ("nothing here changes care ... A poor response is a sign of risk; it does not mean a different treatment would help") and the "Not medical advice" notes of cycles 4 and 7 were read and found suitably worded.

**Files found clean** (for the parts examined; only the cycle 1 report has a finding):

- `FAMILIES.md` (read in full)
- `reports/Engine cycle 22 - does MYC copy number go with poor chemotherapy response.md` (read in full; primary results, CDKN2A, ±500 kb and binary 9p21 rows recomputed from raw data)
- `reports/Engine cycle 16 - since the FDA guidance are new trials more open to teenagers.md` (read in full; main table's first two rows recomputed)
- `reports/Engine cycle 4 - MTAP-selected trials open to osteosarcoma.md` (read in full; counts checked against its data; registry status re-checked today)
- `reports/Do the leads predict survival.md` (the sampled claim only)
- `docs/index.html`, `PREDICTIONS.md`, `RESEARCH_QUEUE.md` (the lines listed above only)

## Not checked

- No file was DUE or legacy, so no file received a complete line-by-line review this week. The parts examined are listed above.
- Cycle 22's built-in CDK4 check, the remaining sensitivity rows and the power figures were not recomputed.
- Cycle 16's odds ratios and intervals, the by-year table and the Deviations figures were not recomputed; the four counts that feed the first two table rows were.
- The cycle 16 and cycle 4 checks use today's registry records. They agree with the saved snapshots, but a registry record can change without changing these fields.
- The full text of the two cited papers was not read; both claims are labelled "abstract only" in the reports and were checked against the abstracts.

## The random-draw script

```python
import random, subprocess, re
out = subprocess.run(["python3","tools/check_site.py","--list"],capture_output=True,text=True).stdout
ok=[re.sub(r"^ok\s+checked \S+\s+","",l).strip() for l in out.splitlines() if l.startswith("ok")]
ok=[f for f in ok if f.startswith(("reports/","briefs/")) or f in ("FAMILIES.md","docs/index.html")]
ok.sort()
rng=random.Random("2026-12-07")
files=rng.sample(ok,5)
for f in files:
    txt=open(f,encoding="utf-8").read()
    if f.endswith(".html"):
        txt=re.sub(r"<script.*?</script>|<style.*?</style>","",txt,flags=re.S)
        txt=re.sub(r"<[^>]+>","\n",txt)
    lines=[l.strip() for l in txt.splitlines() if re.search(r"\d",l) and len(l.strip())>40 and not l.strip().startswith(("|---","http"))]
    print(f, rng.choice(lines))
```
