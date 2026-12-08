# Engine cycle 19: where in the United States can a teenager with relapsed osteosarcoma reach a trial?

*Run November 27, 2026. The nineteenth cycle of the For John research engine. Pre-registration: `research_notes/Engine/cycle-19-trial-geography/PREREGISTRATION.md`, committed at commit `1b53b9a` before any site location was read. Script: `tools/engine_cycle19_trial_geography.py`. Results: `data/engine/cycle19/`. Uses the ClinicalTrials.gov records saved by engine cycle 12 on November 26, 2026. A description for families and advocates to discuss with care teams; not a guide to any trial, and not medical advice.*

> **Corrected December 8, 2026:** a blind second reading of cycle 12's trials found two trials counted in error as open to relapsed or refractory osteosarcoma. One of them, NCT04616560 (trastuzumab deruxtecan, the PEPN1924 trial), was in this cycle's set: its record lists osteosarcoma, but its entry rules require Wilms tumour or desmoplastic small round cell tumour. It was the trial with the widest reach, and the only one with sites in 20 or more states. Without it, this cycle covers 31 trials (not 32). The count of states is unchanged (33 states and DC), but no trial now has sites in 20 or more states: the widest has sites in 18. Prediction P53 is therefore wrong, not right as first recorded. The other trial, NCT07602049, has no US site and was not in this cycle.

## Summary

Cycle 12, as corrected on December 8, 2026, found 31 recruiting or soon-to-recruit drug trials that list osteosarcoma, take relapsed disease, accept 12- to 17-year-olds and have a US site. Which trials take relapsed osteosarcoma comes from cycle 12's reading of each registry record. That classification was double-read, the second time blind and by a different frontier AI model, with the disagreements adjudicated against the saved records. This cycle counted where those sites are, using only the state and city of each site that is not marked closed.

- **33 states and DC (34 of 51) have at least one site** (66 cities). The count includes sites the registry marks as suspended or not recruiting; only withdrawn, completed and terminated sites were left out, as planned.
- **17 states have none:** Alaska, Delaware, Idaho, Iowa, Louisiana, Maine, Mississippi, Montana, Nebraska, Nevada, New Hampshire, New Mexico, North Dakota, South Dakota, Vermont, West Virginia and Wyoming. Teenagers in those states would have to travel to another state for any of these trials.
- **Most trials are in few places.** 20 of the 31 have sites in only one or two states. 6 have sites in five or more. No trial has sites in 20 or more states; the widest has sites in 18.
- **The states with the most of these trials:**
  - Texas: 12 of the 31;
  - California: 8;
  - New York and Tennessee: 7 each;
  - Ohio and Pennsylvania: 6 each.
- **Predictions:** P52 (25 or fewer states) was wrong, since 33 states and DC (34 of 51) have a site. P53 (at least one trial in 20 or more states) is wrong: no trial has sites in 20 or more states. It was first recorded as right, because the one trial that met the rule, NCT04616560, had been counted in error (see the correction note above).

**How to read the labels.** Every number here is **(our calculation)** from **(registry)** records.

## What this means

- **For families:** relapse trials that take teenagers exist in most states, but each trial is usually at one or a few hospitals. The registry's location list and the care team are the place to check. Children's cancer centres can often refer patients across state lines (general knowledge).
- **For advocates:** no trial reaches 20 states, and the widest reaches 18. Trials run at one or two centres concentrate access in a few cities. Travel cost is a real barrier for families, and help with it is an advocacy question.

## Limits

- Registry site lists can be out of date, and a listed site may not be taking new patients.
- States are a rough stand-in for travel distance.
- Each trial has its own further entry rules.
- Only ClinicalTrials.gov was searched, on one day.

## Files and reproduction

- `python3 tools/engine_cycle19_trial_geography.py` runs in seconds after cycle 12's registry download.
- Outputs:
  - `data/engine/cycle19/states.csv` (trials per state);
  - `data/engine/cycle19/trials.csv` (states per trial);
  - `data/engine/cycle19/results.json`.
- No contact details are read or published.

**Data source.** ClinicalTrials.gov API v2 (US National Library of Medicine).

## Change log

- 2026-12-08: corrected after a blind second reading of cycle 12's trials by a different frontier AI model, with each disagreement adjudicated against the saved records. NCT04616560 (PEPN1924) removed, because its entry rules take Wilms tumour or desmoplastic small round cell tumour, not osteosarcoma. Now 31 trials (was 32); 6 with sites in five or more states (was 7); Texas 12, California 8, New York and Tennessee 7 each, Ohio and Pennsylvania 6 each (was 13, 9, 8 and 7); the widest trial reaches 18 states (was 21 states and DC). The counts of states (33 and DC), cities (66) and trials in one or two states (20) are unchanged. P53 changed from right to wrong. The trial list now rests on a double-read classification, with disagreements adjudicated against the saved records.
- 2026-12-08: after a second-model re-check (`research_notes/Audit/audit_S_second_model_recheck_2026-12-08.md`), noted that the widest trial, NCT04616560 (PEPN1924), did not go beyond its first stage in osteosarcoma (PMID 42131734), and that without it the widest trial reaches 18 states. No count or verdict changed.
- 2026-11-28: after a second independent check, the 22-state count corrected to 21 states and DC, and the recruiting count to 16 states and DC.
- 2026-11-27: after an independent check, suspended and not-recruiting sites made explicit; the 22-state trial recruits in 17.
- 2026-11-27: cycle run and reported. P52 wrong, P53 right. No deviations.
