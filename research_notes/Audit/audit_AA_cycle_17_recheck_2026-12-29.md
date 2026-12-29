# Audit AA: engine cycle 17 re-checked and corrected

*December 24 to 29, 2026 (UTC), branch `claude/cycle17-corrections`. Covers the cycle 17 report and pre-registration, the teen-access brief and its PDF, `RESEARCH_QUEUE.md` (question 30), `SUMMARY.md`, `REPORTS.md`, `docs/index.html`, and the cycle 17 script and `results.json`.*

## Models

| Stage | Model |
|---|---|
| Re-check of the published report, December 24, 2026 | Claude Fable 5.2 [claude-fable-5-2], as that session reported itself. Its log was not available here, so this is not confirmed from the log |
| The corrections, the fixes and this record | Claude Opus 5.6 [claude-opus-5-6] (main session, every logged message up to this record on this model) |
| **Independent check of the corrections** | **Claude Fable 5.2 [claude-fable-5-2]** (one separate session, all 81 logged messages on this model, counting the re-check) |
| **Re-check of the fixes** | Claude Fable 5.2 [claude-fable-5-2] (the session that made the check, continued) |

The December 24 record was handed over by the owner and is summarised here; its full text is not committed, because the owner had not decided that. It includes counts by country that cannot be reproduced from `trials.csv`, which are left out here and on the public pages.

## What the December 24 re-check found

Every published figure and the verdict (H1 refuted; P47 wrong, P48 right) reproduced from `data/engine/cycle17/trials.csv` with separate code. Three things did not hold:

1. **"The share fell within each group" and "for trials built for adults".** That group was "minimum age 12 or over, or none stated". All 36 trials with no stated minimum count as accepting teenagers, and many are trials for children. With a stated minimum of 12 or over: 23 of 829 (2.8%) and 37 of 1,962 (1.9%), odds ratio 0.67 (0.40–1.14).
2. **The mix of trials changed and the report did not say so.** Trials with a US site fell from 68% to 45% of the set. Among those with a stated minimum of 12 or over the share was 2.9% in both periods (0.98, 0.52–1.85).
3. **Two table rows were not in the plan** and were not marked as additions.

It also noted that no published work was cited, although two registry studies had already asked much the same question.

## What changed

- **Withdrawn:** the two statements in item 1, and "half as often" on the short pages.
- **Added:** the US-site and stated-minimum counts, the figures that allow for the changed mix, the limit that a US site is not the same as FDA oversight, the "not planned" labels, the deviations, and the two papers (PMID 32337483, PMID 42544874).
- **Code:** the new counts come from `python3 tools/engine_cycle17_fda_all_trials.py added`, which reads the committed `trials.csv`. The older keys of `results.json` are unchanged.
- **Not changed:** `README.md`, `AUDIT_GUIDE.md` E12 and `PREDICTIONS.md`, which state only the counts that stand.

**Where the wording departs from the December 24 record,** and why:
- It listed trials run outside the United States first among the causes. Standardising the 2020–2024 mix to 2014–2018 rates gives 5.94% for the stated-minimum split alone, 9.49% for US site alone and 5.86% for both, so trials open to under-12s are named first and alone on the short pages.
- It said the 36 trials with no stated minimum "are open to children". That rested on the registry's age tags, which are set to include children when the field is blank. The check found two whose entry text requires age 18 or over (NCT04957615, NCT04983745), confirmed by the working session. The sentence was replaced.
- "The share did not change" became the share and its counts, with the statement that they are too few to rule out a real change.

## Findings of the independent check, and what was done

Every number was recomputed with separate code and matched.

| # | Finding | Severity | Done |
|---|---|---|---|
| 1 | "The 36 trials … are open to children" is false for at least two | must-fix | Replaced: all 36 count as accepting teenagers under the rule; 18 have a maximum age of 30 or under |
| 2 | "Children's trials" is wrong for "minimum age under 12, or none stated": 39 of the 142 have no upper limit or one above 30 | must-fix | Now "trials open to children under 12", defined in the report |
| 3 | "The fall is still there" after adjustment left out the factor that explains most of it; the number of trials accepting teenagers did not fall | must-fix | Bullet rewritten; 99 and 102 stated; odds ratio allowing for stated minimum and US site added (0.76, 0.45–1.29) |
| 4 | The US-site shift was given equal billing | should-fix | Reworded in the report, brief and queue |
| 5 | "2.9% in both periods" read as a precise finding of no change | should-fix | Counts and "too few to rule out a real change" added (in `REPORTS.md`, the words without the counts) |
| 6 | Brief: "all early-phase solid-tumour drug trials worldwide" is broader than what was counted | should-fix | Now "'solid tumour' drug trials on ClinicalTrials.gov, in any country" |
| 7 | What the two papers show was blurred (dates; "took" against "open to"); entry rules are not enrolment | should-fix | Reworded; limit added |
| 8 | The plan did not say how to treat a blank minimum age | should-fix | Table label and both Deviations lists say so |
| 9 | Methods for the adjusted figures not named | should-fix | Added under the table |
| 10 | "The data record only…" could be read as "no better field exists" | should-fix | Now "The table records only". The registry's FDA-regulated-drug field is not discussed on the page |
| 11 | This record did not exist | must exist before publishing | Written |
| 12, 13, 15 | Row labels, a stray blank line, the link name "Trend" | nit | Fixed |
| 16 | The manifest's date and checksum rows | nit | The two changed rows updated after stamping, with a note. The full rebuild was not used: without the raw downloads it would have deleted their checksums |
| 14, 17, 18, 19 | Fisher's p not in the report; the `added` mode not in two method tables; the PDF's small type; one registry units error | nit | Not changed |

## Re-check of the fixes

The same checking session read the fixes at `b794ae4`: pass on every file, with every new number recomputed and no error brought in. It offered two optional edits, both made in its wording:

- `SUMMARY.md` and `docs/index.html` now also say that the number of trials accepting teenagers was about the same (99 and 102) while the total more than doubled.
- The brief's sentence on adult trials with a US site was reworded, and the PDF re-exported.

It then read those edits at `6f3cb69`: pass on all three files, and the PDF matches the brief. The files were stamped at that content.

## Not settled

- Whether the registry search ran only after the plan was committed. The order of the commits is right (`c2841de`, then `68efb96`), but they are three minutes apart, and commit times cannot show when the search ran.
- The search and inclusion filters were not re-run on the November 26 records, which are not in git.
- The full text of PMID 42544874 was not read; only its abstract.
- Cycles 12, 16 and 18 also cite no earlier published work. They were outside this correction.
