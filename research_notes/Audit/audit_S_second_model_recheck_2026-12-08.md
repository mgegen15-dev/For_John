# Audit S: second-model re-check of the most-read pages, a trial reclassification, and engine cycle 24

*December 8, 2026, branch `fable-recheck`. This was the first large check under PROCESS.md rule 2 as amended on December 7. Every review, verification and re-reading below ran on a different frontier AI model from the one that wrote the pages. The full audit records, the fixers' reports and the correction record are in `audit_S_records/`.*

*Note added December 8, 2026 (audit U). The model that ran every check in this record was Claude Fable 5.2. Two statements here are not exact. "A different frontier AI model from the one that wrote the pages" is true of most of the text checked, which Claude Opus 5.5 had written, but not all: some had first been written by Claude Fable 5.2 in earlier sessions, for example the entries for engine cycles 2 to 8 in the predictions log and the research queue, and the engine cycle 6 report. And that text had been checked in November by Claude Opus 5.5, so it had not been checked "only by separate sessions of the same model". The dated account is in `PROCESS.md`, rule 2; the exceptions are listed in `audit_U_model_names_2026-12-08.md`.*

## 1. Re-check of the ten most-read pages

These pages had been checked before December 7 only by separate sessions of the same model. Four second-model audits (f1 to f4) found about 50 problems and no error in any headline number. The main ones:
- **Home page:** said targeted drugs were in trials for 9p21 (CDKN2A) loss. They select for MTAP loss, which a CDKN2A result does not settle. Corrected.
- **Summary:** "AKT blockers slowed every mouse model" became "slowed all six osteosarcoma mouse models tested but shrank none".
- **Kinase-inhibitor report:** cited a preprint as a mechanism of resistance to the pills. That preprint studied escape from a different drug, and a VEGFR2-blocking pill suppressed that escape. The report also overstated two other leads.
- **Ranked leads:** the IL-1/IL-6 drugs are now described as approved for other diseases, not for osteosarcoma. The B7-H3 conjugate's benefit is described as progression-free survival only. An ended NIH grant is described as ended.
- **Research landscape:** the OLIE result, a stale trial status and a transfer-table row were corrected.
- **Teen-access brief:** the frequency base is now 179 patients, a trial is described as closed to new patients, and a limit is stated exactly.
- **Smaller corrections** were made in the pooled control dataset, the copy-number report, the trials report, the research queue and the predictions log.

The fixes were applied after each was checked at its source, then verified on the second model. Its findings are below.

**Not applied:**
- **Cabozantinib's dosage forms.** Every drug-label site is blocked from this environment, so the finding could not be confirmed.
- **Surnames in literature citations.** This is for the owner to decide.
- **The "1 in 5" relapse-free figure on the Summary.** The owner decided to move it off the Summary; it remains in the research reports.

## 2. Reclassification of cycle 12's trials

**The error.** The verification found that NCT04616560 (PEPN1924) admits only Wilms tumour and desmoplastic small round cell tumour, even though its title names osteosarcoma. This was already true in the record saved on November 26. It was the second error found in cycle 12's single-reader classification of 72 trials.

**The second reading.** All 72 records were read again by the second model, blind to the first labels. It disagreed on 8. On adjudication against the saved records, two trials had been counted in error as open to relapsed osteosarcoma:
- NCT04616560 (above);
- NCT07602049, whose eligibility names soft-tissue sarcoma only.

The other six disagreements change no count.

**What changed after re-running cycles 12, 18 and 19:**
- **Cycle 12:** 58 → 56 trials, 44 → 42 accepting 12- to 17-year-olds, 32 → 31 with a US site.
- **Cycle 19:** 32 → 31 trials; the widest trial now reaches 18 states, not 21 and DC.
- **Cycle 18:** a share moves from 17% to 18%.
- **Prediction P53:** "a trial reaches 20 or more states" was first recorded as Right and is now Wrong, with the correction shown openly. P35–P37 and P52 are unchanged under their rules.

**Where the correction appears:** the corrected numbers are on every page that quoted them. The teen-access brief's PDF was re-exported and checked to match.

## 3. Engine cycle 24

**Before the plan.** The plan was reviewed by the second model at the decision point (`research_notes/Engine/cycle-24-myc-rna-replication/consultation.md`). It was reframed as look 1 of a new-patients-only MYC replication pool, and a per-patient table was removed before the plan was committed.

**After the run.** The second model re-ran the analysis: the outputs were byte-identical, and an independent recomputation gave the same odds ratio. Four findings were fixed:
- the per-patient sample ID was removed from the outputs;
- an unplanned rescale is now declared;
- a repeated section was removed;
- the prediction outcomes were recorded.

## 4. Final verification

Two final second-model passes covered the correction and the cycle 24 integration. Every number reproduced. Six small findings were fixed with the reviewers' own wording:
- P53's correction is now bold;
- the change log states the final scorecard (21 right, 15 wrong);
- an unclear trial's exclusion is explained;
- the audit guide's cycle count is updated;
- the cycle 6 relapse frequency wording is corrected;
- the README wording is corrected.

## Files found clean and stamped

**Reports:**
- Copy-number changes
- Engine cycles 6, 12, 18, 19 and 24
- Osteosarcoma clinical trials landscape
- Pooled control dataset
- Research landscape and gaps
- Ranked leads
- Why kinase-inhibitor pills work

**Briefs:** both.

**Other pages:** SUMMARY.md, REPORTS.md, README.md, AUDIT_GUIDE.md, PREDICTIONS.md, RESEARCH_QUEUE.md, docs/index.html.
