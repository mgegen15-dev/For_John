# Correction record: engine cycle 12 Set A classification, 2026-12-08

Blind second reading of the 72 Set A trials (second_reader.csv) gave 8 disagreements. Adjudicated against data/engine/cycle12/raw/set_A.json (searched 2026-11-26):

- NCT04616560 (PEPN1924, trastuzumab deruxtecan): eligibility requires "histologic verification of Wilms tumor or desmoplastic small round cell tumor"; no osteosarcoma criterion. Relapse-eligible changed from yes to no.
- NCT07602049 (cryoablation + camrelizumab, China only): eligibility requires "Pathologically diagnosed as soft tissue sarcomas". Relapse-eligible changed from yes to no.
- NCT06714383 (trilaciclib, purpose PREVENTION, marrow protection) and NCT07560826 (CATSINDO, purpose SUPPORTIVE_CARE): treatment_trial changed from yes to no. Relapse-eligible is "no" in both readings, so no count changes.
- NCT06041490 and NCT06239272: left as they were (relapse "no", treatment "no"). The second reader marked them as treatment trials, but the trials are for liver cancer and soft-tissue sarcoma, not osteosarcoma. They are excluded either way.
- NCT06645808 (phase 0 imaging study): treatment "no" in both readings, so it is excluded either way.
- NCT07787429: kept "no" (maintenance in remission). Excluded either way.

How the scripts use the columns: only tools/engine_cycle19_trial_geography.py reads hand_classification.csv. It needs hand_relapse_eligible == yes AND treatment_trial == yes. The cycle 12 report counts use the same pair of columns, together with set_a.csv. That was checked with a recomputation script, scratchpad/reclass/tools/hand_counts.py, which reproduces the old 58/44/32/19/14/59 exactly. engine_cycle12_teen_access.py, the cycle 16 script and the cycle 17 and 18 scripts do not read the hand classification. Cycle 16 reads only set_a.csv IDs to exclude them from Set B.

## Re-runs (old outputs saved in scratchpad/reclass/before/)

- engine_cycle12_teen_access.py (analysis only): set_a.csv, set_b.csv, hand_check_sample.csv, summary.json and docs/figures/engine12_ages.svg are byte-identical. They use only the text rule.
- engine_cycle16_fda_guidance.py: results.json, by_year.csv and engine16_years.svg are byte-identical.
- engine_cycle17 and engine_cycle18 were not re-run. They do not read set_a or the hand classification.
- engine_cycle19_trial_geography.py: results.json, states.csv and trials.csv changed (see below).

## Numbers that changed (old → new)

Cycle 12, by reading each record. These are in the cycle 12 report, plus wherever else listed:
- Relapse-eligible treatment trials: 58 → 56. Also in: cycle 18 report, brief, README, AUDIT_GUIDE E8, RESEARCH_QUEUE q23, PREDICTIONS P36 note.
- Accepting 12–17: 44 → 42. Share 76% (63–85%) → 75% (62–84%). Same files.
- Accepting teens with a US site: 32 → 31. Share 55% → 55%. Also in: cycle 18 report, RESEARCH_QUEUE q23, cycle 19 report.
- Osteosarcoma in the title: 19 → 18 (cycle 12 report).
- Text rule agrees with the reading: 59 → 57 of 72 (cycle 12 report). The sample figure is unchanged: 23 of 30.
- Headline shift from the reading: "about one point (77% to 76%)" → "about two points (77% to 75%)" (cycle 12 report).
- Company-led share of these trials: 17% (10/58) → 18% (10/56) (cycle 18 report).
- Unchanged: 14 trials starting at 18+ (5 company, 9 academic); Set B; P35–P37 rule results; the figure.

Cycle 19 (data/engine/cycle19/results.json, states.csv, trials.csv). These are in the cycle 19 report, RESEARCH_QUEUE q32, README, REPORTS.md and PREDICTIONS:
- Trials: 32 → 31. trials_with_open_us_site: 32 → 31.
- Trials in 5+ states: 7 → 6.
- Widest trial: 21 states + DC (22 of 51) → 18 states. max_states_and_dc_one_trial: 22 → 18. trials_20_plus_states_and_dc: 1 → 0.
- Trials in 1–2 states: 20 of 32 → 20 of 31.
- States with the most trials: Texas 13 → 12, California 9 → 8, New York and Tennessee 8 → 7, Ohio and Pennsylvania 7 → 6. Other states.csv rows also fell by one where NCT04616560 had a site.
- P53: right → wrong.
- Unchanged: 33 states + DC (34 of 51), 66 cities, 17 states without a site, P52 wrong.

## Predictions re-judged

- P35 (Set B under 10%): unchanged, Right. Set B is not affected.
- P36 (at least half of relapse-eligible Set A accept teens): unchanged, Right. It is judged by the rule: 53/69, unchanged. The reading now gives 42/56 = 75%. A dated note was added.
- P37 (company share lower among teen-accepting Set B trials): unchanged, Right.
- P52 (25 or fewer states): unchanged, Wrong. Still 34 of 51. A dated note was added.
- P53 (at least one trial in 20+ states): Right → **Wrong**. The table cell now reads "**Wrong** (corrected 2026-12-08; first recorded as Right; see Outcomes)". The earlier 12-08 PEPN1924 note was replaced by a correction that says the earlier note is superseded.
- Scorecard: 34 resolved, 21 right / 13 wrong → 20 right / 14 wrong, 27 unresolved. Checked with check_score's logic: the table gives 20 **Right** and 14 **Wrong** across 61 rows.
- Also checked, not affected: P45–P48 (cycles 16/17) and P49–P51 (cycle 18).

## Files edited

Data:
- data/engine/cycle12/hand_classification.csv (4 rows: 2 relapse corrections, 2 treatment-label alignments, each with a dated note)
- data/engine/cycle12/second_reading_2026-12-08.csv (new; copy of second_reader.csv)
- data/engine/cycle19/results.json, states.csv, trials.csv (regenerated)
- Regenerated but byte-identical: data/engine/cycle12/{set_a,set_b,hand_check_sample}.csv, summary.json; data/engine/cycle16/*; docs/figures/engine12_ages.svg, engine16_years.svg

Public:
- reports/Engine cycle 12 - how often can a teenager with osteosarcoma get into a drug trial.md: note, summary, method (double-read), table, hand check, deviations, files, change log
- reports/Engine cycle 19 - where in the US can a teenager with relapsed osteosarcoma reach a trial.md: note, summary, method sentence, predictions, advocates line, change log
- reports/Engine cycle 18 - do sarcoma trials take teenagers and who leaves them out.md: note, comparison row, 17% → 18%, change log
- PREDICTIONS.md: P53 cell, P36/P52 notes, P53 correction, scorecard, change log
- briefs/Brief - trial access for teenagers with osteosarcoma.md: 42 of 56, change log
- RESEARCH_QUEUE.md: q23, q32, change log
- README.md: cycle 12 and 19 lines (no change log in file)
- REPORTS.md: cycle 19 line (no change log in file)
- AUDIT_GUIDE.md: E8 row (double-read), "one reader" limits paragraph (no change log in file)

Not public:
- research_notes/Engine/cycle-12-teen-access/PREREGISTRATION.md: deviation 3 added
- research_notes/Engine/cycle-19-trial-geography/PREREGISTRATION.md: deviation 1 added

Checked, no change needed: docs/index.html, FAMILIES.md, SUMMARY.md and HOW_THIS_WAS_MADE.md quote none of the changed numbers.

## Still to do (not done here, per instructions)

- Independent second-model checks of every changed public file. Save audit records, then stamp with check_site.py --record.
- Run build_site.py (this rebuilds docs/ pages, including predictions.html and CORRECTIONS.md) and build_manifest.py (data changed: DATA_MANIFEST rows for cycle12 hand_classification, the new second_reading file, and the cycle19 files). Then run check_site.py.
- Re-export the brief PDF, docs/briefs/For-John-brief-trial-access-for-teenagers.pdf. It still says "of 58 relapse trials ... 44 do".
- Possible follow-up: data/osteosarcoma_trials.csv (the landscape data) tags NCT07602049 as an osteosarcoma "basket" trial, from its registry conditions. This is outside this correction; it may be worth a look.
