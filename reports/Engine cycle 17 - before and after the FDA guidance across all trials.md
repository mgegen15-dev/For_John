# Engine cycle 17: before and after the FDA's 2019 guidance, across all trials

*Run November 26, 2026. The seventeenth cycle of the For John research engine. Pre-registration: `research_notes/Engine/cycle-17-fda-guidance-all-trials/PREREGISTRATION.md`, committed at commit `c2841de` before the registry was searched. Script: `tools/engine_cycle17_fda_all_trials.py`. Results: `data/engine/cycle17/`. Based on ClinicalTrials.gov records read on November 26, 2026. Corrected December 29, 2026 (see the change log).*

## Summary

In March 2019 the US Food and Drug Administration recommended including 12- to 17-year-olds in adult cancer trials relevant to them. Cycle 16 compared trials recruiting today and could not judge the period before the guidance fairly. This cycle counts every early-phase "solid tumour" drug trial that started in 2014–2018 or 2020–2024, whatever its status now: 2,933 trials.

- **The worldwide share accepting teenagers fell; it did not rise.**
  - 2014–2018: 99 of 905 trials (10.9%).
  - 2020–2024: 102 of 2,028 (5.0%).
  - Odds ratio 0.43 (95% CI 0.32–0.58). By the pre-registered rule, an increase is **refuted**.
- **Most of the fall is a change in which trials were run** (not planned in advance).
  - Trials open to children under 12 (minimum age under 12, or none stated) fell from 8% to 3% of the total: 76 of 905, then 66 of 2,028. Nearly all of them count as accepting teenagers (141 of 142), so a smaller share of them lowers the total almost by arithmetic.
  - Trials that list no US site rose from 32% to 55%, and company-led trials from 66% to 79%. Both kinds accept teenagers less often.
  - The number of trials accepting teenagers was about the same in both periods (99 and 102), while the total number of trials more than doubled.
  - A fall is still seen within company-led trials (4.8% to 2.9%), within trials with a US site (13.0% to 7.6%), and after allowing for sponsor and US site together (odds ratio 0.66, 0.48–0.89). But those groups still include the trials open to under-12s. After allowing for those and for US site, no clear fall remains (0.76, 0.45–1.29).
- **Adult trials did not clearly change.**
  - Among trials with a stated minimum age of 12 or over, 2.8% accepted teenagers before and 1.9% after (odds ratio 0.67, 0.40–1.14). Among those with a US site it was 2.9% in both periods (0.98, 0.52–1.85). These two counts were not planned in advance.
  - The planned count, as the run coded it, also takes in trials with no stated minimum age. It gave 4.6% and 2.9% (0.61, 0.40–0.93). But all 36 trials with no stated minimum count as accepting teenagers under the rule used here, and half of them (18) have a maximum age of 30 or under, so they are trials for children or young adults.
- **Company-led adult trials stayed at about 2%:** 1.7% and 1.6% with a stated minimum age of 12 or over (0.92, 0.44–1.93; not planned in advance). The guidance has not visibly opened them.
- **Predictions:** P47 (an increase) was wrong. P48 (under 5% of company-led trials in 2020–2024 accept teenagers: 2.9%) was right.

**How to read the labels.** Every number here is **(our calculation)** from **(registry)** records, except those under "What was already known", which come from published papers.

## What was counted

- **Search:** the registry's condition search for "solid tumor", interventional trials with a start date in 2014–2018 (before) or 2020–2024 (after), every status. 2019 was left out.
  - 144 withdrawn records in the raw search (before the filters below) were excluded.
- **Same filters as cycle 12's Set B:**
  - a condition reading "solid tumor", "solid tumour" or "solid neoplasm";
  - phase 1, 1/2, early phase 1 or 2 (15 phase 2/3 trials also entered; see Deviations);
  - a drug, biological or genetic intervention.
- **Accepts teenagers:** the minimum age is 17 or younger (or none is given) and any maximum age is 12 or older.

## Results

![Share accepting anyone aged 12–17, by the year the trial started](../docs/figures/engine17_years.svg)

| Group | 2014–2018 | 2020–2024 | Odds ratio (95% CI) |
|---|---|---|---|
| **All trials (H1)** | **99 of 905 (10.9%)** | **102 of 2,028 (5.0%)** | **0.43 (0.32–0.58)** |
| Company-led (planned) | 29 of 600 (4.8%) | 46 of 1,593 (2.9%) | 0.59 (0.36–0.94) |
| Led by universities, hospitals or others (unplanned) | 70 of 305 (23%) | 56 of 435 (13%) | 0.50 (0.34–0.73) |
| Minimum age 12 or over, or none stated (planned, as the run coded it) | 39 of 845 (4.6%) | 57 of 1,982 (2.9%) | 0.61 (0.40–0.93) |
| Company-led, minimum age 12 or over, or none stated (unplanned) | 15 of 586 (2.6%) | 32 of 1,578 (2.0%) | 0.79 (0.42–1.47) |
| Stated minimum age 12 or over (unplanned) | 23 of 829 (2.8%) | 37 of 1,962 (1.9%) | 0.67 (0.40–1.14) |
| Company-led, stated minimum age 12 or over (unplanned) | 10 of 581 (1.7%) | 25 of 1,571 (1.6%) | 0.92 (0.44–1.93) |
| US site, all (unplanned) | 80 of 615 (13.0%) | 70 of 922 (7.6%) | 0.55 (0.39–0.77) |
| US site, stated minimum age 12 or over (unplanned) | 16 of 551 (2.9%) | 25 of 877 (2.9%) | 0.98 (0.52–1.85) |

The rows marked "unplanned" were not in the pre-registration. They can qualify the main result; they are not findings in their own right.

**How the mix was allowed for.** The odds ratios that allow for two things together are Mantel–Haenszel estimates over the four groups those two things make. The changed-mix figure applies each group's 2014–2018 share accepting teenagers to the number of trials in that group in 2020–2024.

**By start year,** the share accepting teenagers was:
- 8% to 15% in each year from 2014 to 2018;
- 7% in 2020 and 5% to 6% in each of 2021–2023;
- 2% in 2024 (8 of 420). These are the newest trials, and their age limits can still be changed.

The full table is in `data/engine/cycle17/by_year.csv`.

## What this means

- **Seven years on, the guidance has not shown up in the registry.**
  - Worldwide, the share of early-phase solid-tumour trials that take teenagers is half what it was. Most of that reflects relatively fewer trials open to children under 12. If each kind of trial had accepted teenagers as often as in 2014–2018, the changed mix of trials (open to under-12s or not, US site or not) would by itself have taken the total from 10.9% to 5.9%. The US-site shift adds almost nothing to that (not planned in advance).
  - Adult trials with a US site are the closest this data gets to the kind the guidance addressed. Of these, 2.9% took teenagers in both periods. The counts are small (16 of 551, then 25 of 877): the interval runs from about half to nearly double, so a real change in either direction is not ruled out.
- **This cycle shows no increase. It does not show that the guidance made things worse.**
- **For the brief:** this supports its request with a registry-wide count that shows no improvement, not only the 33 trials it counted.

## What was already known

Published work had already counted how many cancer trials are open to under-18s, and whether that is changing. Only the second paper covers the years after the guidance. The first version of this report cited neither.

- **Trials started from 2007 to mid-2018, ten cancers that matter for teenagers and young adults** (2,176 trials): 20% were open to a 17-year-old and 95% to an 18-year-old, "with no improvement over the last decade". For osteosarcoma, 151 of 191 trials (79%) were open at 17 (paper, full text; *JNCI Cancer Spectrum* 2019, [PMID 32337483](https://pubmed.ncbi.nlm.nih.gov/32337483/)).
- **US cancer drug trials from 2005 to 2025** (23,756 trials): 14.3% were open to both adults and under-18s. That share "did not show a consistent change over the study period", including in a separate look at germ cell tumours, Hodgkin lymphoma and sarcomas (paper, abstract only; *Pediatric Blood & Cancer* 2026, [PMID 42544874](https://pubmed.ncbi.nlm.nih.gov/42544874/)).

Neither found an increase, and nor does this cycle. The sets differ: this cycle counts only early-phase "solid tumour" trials, worldwide.

## Limits and checks

- **The count is worldwide; the guidance is a US recommendation.** The table records only whether a trial lists a US site, which is not the same as FDA oversight.
- **Open to teenagers is not the same as enrolling them.** This cycle counts entry rules only. The second paper above reports that, even where the age limit allowed it, "most trials did not enroll adolescents" (paper, abstract only).
- **The registry shows each trial's current age limits.** If older trials were later amended to admit teenagers, the "before" share may be inflated.
- **Many 2020–2024 trials are still running** and could still be amended to include teenagers. Then the "after" share would rise.
- **A condition labelled "solid tumor" is a registry convention** that may have changed over time.
- **One search on one day, one registry.**

## Deviations

- **Phase filter.** As in cycle 12, the code kept any trial with an early phase among its phases, so 15 phase 2/3 trials entered. Without them the odds ratio is 0.41; no conclusion changes.
- **Trials with no stated minimum age.** The plan left out trials "whose minimum age is under 12" from the adult-type group and did not say how to treat a trial with no minimum. The run kept those 36 trials in the group. The count without them was added on December 29, 2026.
- **Rows not in the plan.** "Led by universities, hospitals or others" and "Company-led, minimum age 12 or over, or none stated" were added in the run and were not marked as additions until December 29, 2026. The US-site and stated-minimum-age counts, and the calculations that allow for the changed mix, were added on December 29, 2026 after an independent check.

## Files and reproduction

- `python3 tools/engine_cycle17_fda_all_trials.py added` recomputes the counts added on December 29, 2026 from the committed `trials.csv`; they are under `added_2026_12_29` in `results.json`.
- `python3 tools/engine_cycle17_fda_all_trials.py fetch` searches ClinicalTrials.gov. Raw records go to `data/engine/cycle17/raw/`, which is not in git because they include staff contact details.
- `python3 tools/engine_cycle17_fda_all_trials.py` builds the outputs:
  - `data/engine/cycle17/trials.csv`, `results.json` and `by_year.csv`;
  - `docs/figures/engine17_years.svg`.

**Data source.** ClinicalTrials.gov API v2 (US National Library of Medicine). FDA, *Considerations for the Inclusion of Adolescent Patients in Adult Oncology Clinical Trials*, guidance for industry, March 2019.

## Change log

- 2026-12-29: corrected after an independent re-check (`research_notes/Audit/audit_AA_cycle_17_recheck_2026-12-29.md`). The published counts and the verdict stand. Withdrawn: the statements that the fall held "within each group" and for "trials built for adults". That group had included trials for children, and among adult trials with a US site the share was the same in both periods. Two table rows are now marked as not planned in advance, new unplanned rows are added, and the report now says that the count is worldwide and cites earlier published work.
- 2026-11-26: after an independent check, the phase 2/3 inclusion declared as a deviation, and three descriptions made exact (adult-type trials include those with no stated minimum age; the 144 withdrawn records; "company-led" rather than "first-in-human").
- 2026-11-26: cycle run and reported. H1 refuted: the share fell. P47 wrong, P48 right. No deviations.
