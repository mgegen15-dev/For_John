# Audit T: engine cycle 23 (9p21 loss and chemotherapy response, two European cohorts) and its integration

*December 8, 2026, branch `engine-cycle-23` at `55361b8`, checked in a separate scratch copy. An independent check by a different frontier AI model from the one that did the work. Read-only except for this record.*

## Scope

- **The plan:** `research_notes/Engine/cycle-23-9p21-response/` (pre-registration with its Deviations section, consultation, thresholds file, power simulation, annotation counts, manifest).
- **The code:** `tools/engine_cycle23_9p21_response.py`, `tools/engine_cycle23_fetch.py`, `tools/snp6_cel.py`, `tools/snp6cn.py`, `tools/engine_cycle23_manifest.json`.
- **The outputs:** `data/engine/cycle23/results.csv`, `summary.json`, `docs/figures/engine23_9p21_response.svg`, and the report `reports/Engine cycle 23 - in two European cohorts does 9p21 loss go with poor chemotherapy response.md`.
- **The integration** (`git diff 67cdfeb..HEAD`): `PREDICTIONS.md` (P60, P61, scorecard, change log), `RESEARCH_QUEUE.md` (question 35), `SUMMARY.md` item 8, `AUDIT_GUIDE.md`, `README.md`, `REPORTS.md`, `tools/build_manifest.py`, `DATA_MANIFEST.md`.

## Method

**1. Full re-run from raw files.**
- `python3 tools/engine_cycle23_9p21_response.py fetch`: about 4.5 minutes. All six small files matched the manifest.
- `python3 tools/engine_cycle23_9p21_response.py --dest /dev/shm/c23v --keep-signal`: all 79 CEL files downloaded, matched their SHA-256 and were processed in 645 seconds (three downloads needed one retry each). No array failed.
- The first run then stopped at the calibration step, because a clean checkout has no `data/engine/cycle01/raw/` (finding F7). I downloaded the three files it needs from GEO (`GSE33382_series_matrix.txt.gz`, `GSE21257_series_matrix.txt.gz`, `GPL10295.platform.txt`); all three matched the SHA-256 values in `data/raw_checksums.txt`. The analysis stage then ran in 49 seconds from the kept signal files.
- **Result: `results.csv`, `summary.json` and the SVG were byte-identical to the committed files** (`git status` clean; SHA-256 of the two data files equal to `DATA_MANIFEST.md`). Total time here about 16 minutes.
- `/dev/shm/c23v` and my scratch files were deleted afterwards. No CEL file or per-patient value touched the root disk or the repository.

**2. Independent recomputation, with separate code** (my own window, reference, re-centring and z-score code on the kept marker-signal files; `statsmodels` for the logistic fits; my own rank correlation). Nothing from the cycle's analysis script was imported.

| Quantity | Committed | Recomputed |
|---|---|---|
| Markers; autosomal; in the 9p21, MYC, CDKN2A, MTAP windows | 1,851,037; 1,756,096; 269, 152, 156, 233 | same |
| Patients with a response; poor (Leiden; Munich) | 66; 31 (30, 13; 36, 18) | same |
| Within-cohort SD of 9p21 loss, Leiden; Munich | 0.2785; 0.2930 | same |
| **H1 odds ratio (95% CI), p** | **1.5438 (0.8891–2.6807), 0.1230** | **1.5438 (0.8891–2.6807), 0.1230** |
| Leiden alone | 0.8956 (0.4278–1.8749) | same |
| Munich alone | 3.6756 (1.0721–12.6013) | same |
| Gate: Spearman, 9p21; MYC (32 arrays) | 0.9637; 0.9769 | same |
| Calibration, 29 patients: 9p21 RNA score against 9p21 loss | 0.6798 (0.3819–0.8497) | same |
| Calibration, 29 patients: MYC; MTAP; CDKN2A | 0.486; 0.523; 0.627 | same |
| Calibration, 11 patients (GSE21257): 9p21; MYC; MTAP; CDKN2A | 0.836; 0.373; 0.655; 0.864 | same |

- A bootstrap interval for the 0.68 (5,000 resamples) gave 0.35–0.88, close to the planned Fisher-z interval.
- The calibration probes were re-chosen from the platform table by cycle 1's rule and are the three in `summary.json`.
- The plan's power table was re-run (`power_sim.py`, 15 seconds) and reproduces exactly, including the 35% chance of "Refuted" under no effect.

**3. Labels and matching, checked from the source files.**
- GEO series matrix: Huvos 1 (8), 2 (4), "1 or 2" (1), 3 (10), 4 (6), "3 or 4" (1), unknown (2). Poor 13, good 17. Sex M 25, F 4, unknown 3. 29 arrays flagged as having matching expression data.
- SDRF: good responder 18, poor responder 18, not available 8; 44 distinct sources; every sample "taken before clinical treatment". The IDF protocol text says Salzer-Kuntschik grades 1 to 3 are good and 4 to 6 (more than 10% viable tumour) are poor. Arrays are matched to labels by the "Array Data File" column.
- The authors' value used in the gate is the "Log2Ratio" column of the GEO sample table (third column; header checked on GSM820994).

**4. Pipeline against the plan.** Every item below was read in the code and matches the plan or the thresholds file: per-cohort tumour-median reference over all 32 and 44 arrays; re-centring on the autosomal median; gene ±100 kb windows on GRCh37 with the same coordinates as cycle 22's script; 9p21 region from MTAP start to CDKN2A end; z-score within cohort across the patients with a response (n − 1); cohort indicator (Munich = 1); Newton–Raphson with the stated Firth trigger (not triggered); Wald 95% interval; gate at Spearman 0.8 on uncentred values; flat rule at 0.08; verdict mapping.

**5. Order.** `67cdfeb` (plan, consultation, thresholds, predictions P60 and P61; 03:23:27 UTC) precedes `8dbf6e1` (script, outputs, report; 03:56:01 UTC). Since `67cdfeb` the only change in the planning folder is the Deviations section of the plan (`None yet.` replaced by the dated entry). The manifest in `tools/` is identical to the planning copy.

**Not done.** I did not run `tools/check_site.py`, because it rebuilds pages and I was asked to change no file but this one.

**A slip of mine, corrected.** While cleaning up my downloads I removed the worktree's `data/engine/cycle01/` folder, which holds six tracked files. I restored each one byte-for-byte from `HEAD`; `git status` is clean. The ignored folder `data/engine/cycle23/raw/` (from the `fetch` step) is still in the scratch copy.

## Findings

### Must-fix

**F1. Leiden's upper limit is mis-rounded (report, Summary bullet and secondary table).**
- Text: "Leiden alone: 0.90 (0.43–1.88)" and the table row "| 4 | Leiden alone | 30 (13) | 0.90 (0.43–1.88) | 0.77 |".
- The value is 1.8749, which rounds to 1.87. The figure already shows 1.87, so text and figure disagree.
- Replace with: "Leiden alone: 0.90 (0.43–1.87)" and "| 4 | Leiden alone | 30 (13) | 0.90 (0.43–1.87) | 0.77 |".

**F2. The upper limit without the flat arrays is mis-rounded (report, Results bullet and secondary table).**
- Text: "and so is the upper end without the flat arrays (2.56)" and "| 5 | Without the 5 flat arrays | 61 (31) | 1.45 (0.82–2.56) | 0.20 |".
- The value is 2.5549, which rounds to 2.55. The figure shows 2.55.
- Replace with: "and so is the upper end without the flat arrays (2.55)" and "| 5 | Without the 5 flat arrays | 61 (31) | 1.45 (0.82–2.55) | 0.20 |".

**F3. The report says when the flat-array rule was fixed more strongly than the plan does (report, Deviations, "Flat arrays").**
- Text: "under a rule fixed in the script before any array was processed".
- The plan's Deviations entry says "Rule fixed in the script before processing finished". The rule's own reason (flat arrays read 0.07–0.08 against a tumour-median reference) could only be known after arrays had been processed. Git cannot show either statement: the script was first committed together with the results.
- The verdict does not depend on this. "Refuted" was never in play (the primary upper limit is 2.68), and the two versions of the flat rule give 1.45 and 1.48.
- Replace the bullet with: "**Flat arrays.** The plan's per-cohort reference was used, under a rule written into the script before processing finished and without reference to response: keep it unless it misclassified one of the five arrays whose status the feasibility run had fixed. It did not. Against a tumour-median reference, a nearly normal array shows the mirror image of its cohort's common changes, so flat arrays read 0.07–0.08 rather than 0.03–0.04, close to the 0.08 cut-off. The version against the normal controls is reported as an unplanned check. The verdict does not depend on this choice."
- In the plan's Deviations entry, the lead sentence ("fixed … before any per-array value was computed") conflicts with its own flat-rule bullet. Add at the end of the lead sentence: "(except the flat-rule reference, fixed before processing finished; see below)".

### Should-fix

**F4. The sentence on cycle 15 generalises from one cohort (report, "What this means").**
- Text: "**For cycle 15:** its 9p21 RNA score tracked 9p21 copy number well in Leiden (0.68). Its inconclusive RNA result (1.29 per SD) was therefore a reasonable, if indirect, test of the same idea."
- Cycle 15's 1.29 pools three cohorts on three RNA platforms (GSE21257, GSE14827, TARGET-OS). The calibration covers Leiden tumours on GSE21257's platform only, none with a called loss.
- Replace with: "**For cycle 15:** in Leiden, on the RNA platform of one of cycle 15's three cohorts, its 9p21 RNA score tracked 9p21 copy number well (0.68). In that cohort its RNA result was therefore a reasonable, if indirect, test of the same idea. The RNA measures of cycle 15's other two cohorts were not checked, so this does not cover its pooled result (1.29 per SD) as a whole."

**F5. Low call frequencies are explained as fact, and one stated cause is left out (report, analyses 9 and 10).**
- Text (analysis 10): "These reflect the array's compressed ratios, not true rarity." Text (analysis 9): "SNP 6.0 ratios are compressed and diluted by normal cells, so these cut-offs under-call here."
- The plan named a further cause in advance (the tumour-median reference under-calls common losses), and the explanation is an inference, not a measurement.
- Replace the analysis 10 sentence with: "These low shares most likely reflect how the values were made, not true rarity (our inference): ratios are compressed on this array, diluted by normal cells, and measured against a tumour-median reference, which the plan said would under-call common losses."
- Replace the analysis 9 sentence with: "For the same reasons as in analysis 10, these cut-offs most likely under-call here (our inference)."

**F6. "They all" is wrong for two arrays (report, Limits).**
- Text: "In Munich they all came from good responders, which could bias the comparison either way."
- Seven Munich arrays were flat; only five have a response.
- Replace with: "In Munich, the 5 with a response all came from good responders, which could bias the comparison either way."

**F7. The re-running instructions do not work from a clean checkout, and the time is overstated (report, "Re-running"; `HOW_THIS_WAS_MADE.md`).**
- The calibration reads `data/engine/cycle01/raw/GSE33382_series_matrix.txt.gz`, `GSE21257_series_matrix.txt.gz` and `GPL10295.platform.txt`. Without them the script stops after all 79 arrays have been downloaded and processed. The report does not say they are needed.
- The run took about 16 minutes here, not "about an hour".
- Add this bullet after the first one: "The outcome-free calibration also needs three of cycle 1's downloads in `data/engine/cycle01/raw/` (`GSE33382_series_matrix.txt.gz`, `GSE21257_series_matrix.txt.gz`, `GPL10295.platform.txt`, from NCBI GEO; checksums in `data/raw_checksums.txt`), and cycle 22's committed `summary.json`. Without them the script stops after processing the arrays; with `--keep-signal` a second run resumes from the kept signal files."
- Replace "It takes about an hour, almost all of it downloading the Munich files." with: "It takes between about 15 minutes and an hour, depending on the connection; almost all of it is downloading the Munich files."
- `HOW_THIS_WAS_MADE.md` lists each engine script up to cycle 22. Add a row for cycle 23: "| `tools/engine_cycle23_9p21_response.py` (`fetch`, then no argument or `--dest DIR`) | engine cycle 23: `data/engine/cycle23/` results and one figure | GEO GSE33153 and ArrayExpress E-MTAB-3034 annotations, the SNP 6.0 library file, marker positions and the Leiden authors' values (about 90 MB), then 79 raw array files (4.2 GB) streamed to a RAM disk and not kept; needs three of cycle 1's downloads | 15 minutes to an hour |". Cycle 24 has no row either (outside this check).

**F8. The figure's cycle 22 row can be misread (report, under the figure).**
- The figure is labelled "95% CI" and shows cycle 22 as 2.56 (1.16–5.63), an interval clear of 1. Cycle 22's own rule used a 98.33% interval (0.98–6.71), under which it was inconclusive. Munich's interval is cut at the axis limit with no mark.
- Add under the figure, before the table: "In the figure, the cycle 22 row shows its 95% interval; cycle 22's own rule used a 98.33% interval (0.98–6.71), under which it was inconclusive. Munich's interval runs past the right edge of the axis, to 12.60."
- This avoids regenerating the figure. If the figure is regenerated later, the row label could read "Cycle 22: 9p21 loss, 50 patients in Japan (95% CI; its rule used 98.33%)".

**F9. The research queue drops the "in 29 Leiden patients" from the calibration (`RESEARCH_QUEUE.md`, question 35).**
- Text: "Cycle 15's 9p21 RNA score tracks 9p21 copy number well (0.68)."
- Replace with: "In the 29 Leiden patients with both, cycle 15's 9p21 RNA score tracked 9p21 copy number well (Spearman 0.68)."

**F10. "The other two" now follows a sentence about two cohorts (`SUMMARY.md`, item 8).**
- Text: "…and the two cohorts disagreed. The other two come from 186 pet dogs (cycle 21)…"
- "The other two" means the other two supported results, but it now reads at first as the two cohorts.
- Replace "The other two come from 186 pet dogs (cycle 21)" with "The other two supported results come from 186 pet dogs (cycle 21)".

**F11. An ambiguous phrase about the refutation rule (report, Summary).**
- Text: "It is not refuted: the upper end, 2.68, is far above the 1.5 needed."
- Replace with: "It is not refuted: a refutation needed the upper end to be below 1.5, and it is 2.68."

### Notes (no change required)

- **N1. What git shows about order.** The plan precedes the outputs by 33 minutes. The analysis script was committed with the results, so git shows that the plan preceded the script and outputs, not when the script's open details were settled. The report and `AUDIT_GUIDE.md` already say git cannot show when data were first looked at.
- **N2. Named arrays in `summary.json`.** `qc.flat_rule.feasibility_arrays` names five arrays (already named in the plan) with a genome-wide flatness value each. No gene value and no response is attached, and there is no per-patient table. Acceptable.
- **N3. The flat cut-off is close to the values it divides.** The two feasibility arrays read 0.074 and 0.075 against the 0.08 cut-off, and the one flat Leiden array reads 0.0799. The report's unplanned check (1.48 with the other definition) covers this, and the verdict does not depend on it.
- **N4. How steady the Munich estimate is (my own descriptive checks, not in the plan).** Leave-one-out gives 2.96 to 4.63. Without its two largest-loss tumours (both poor responders): 2.29 (0.97–5.42). Rank-based within Munich: 2.54 (1.11–5.84). Leiden stays near or below 1 in each. The report's wording ("The pooled lean rests on Munich"; "a secondary analysis") is accurate as it stands.
- **N5. Planned rows that are in `results.csv` but not in the report text:** deep-deletion calls and frequencies (1 of 44 in Munich, none in Leiden) and MYC lenient gain. The csv is complete; adding them is optional.
- **N6. Cycle 22's report has no forward pointer.** Its "fair next step" has now been run. A dated line there pointing to cycle 23 would help readers; optional.
- **N7. Figure layout.** The figure renders correctly at 980 px; the title fits on one line. The sub-rows' leading spaces collapse, so "Leiden alone" and the rows below it are not indented. Cosmetic.
- **N8. Method names.** The report uses the names of methods and grading scales (Huvos, Salzer-Kuntschik, Spearman, Fisher, Firth, Cochran). These are not researcher names in the sense of the site rule, and earlier reports use them.

## Checked and found correct

- **Re-run:** byte-identical outputs; all 85 downloaded files matched their recorded SHA-256.
- **Counts:** 66 patients with a response, 31 poor (Leiden 30 with 13 poor; Munich 36 with 18 poor); 76 tumour arrays processed, 10 without a response; 11 Leiden patients also in GSE21257; 29 with RNA in GSE33382.
- **Verdict.** Lower limit 0.89 is below 1, so not "Supported". Upper limit 2.68 is not below 1.5, so not "Refuted" (and 2.55 without the flat arrays). The gate passed (0.96, threshold 0.8). "Inconclusive" follows from the plan's rule.
- **P60 "Wrong".** Its wording requires "Supported"; the falsifier is "anything other than Supported". **P61 "Right".** Its wording requires a Spearman of 0.5 or more in the 29 Leiden patients; the value is 0.68.
- **Scorecard.** Counting the last cells of the 63 table rows: 22 right, 16 wrong (15 plus P53's corrected status), 14 open, 9 unresolved, 2 ambiguous. That is 38 resolved, 22 right, 16 wrong, 25 not resolved, as stated. The change-log line agrees.
- **Every other number in the report** against `summary.json` at full precision: the headline, p values, per-halving figures (4.76 and 4.40, with their intervals), the check tables, the calibration table, all secondary rows except F1 and F2, I² 73%, Cochran's Q 3.71 (p = 0.054), random effects 1.66 (0.42–6.54), the pool with cycle 22 (1.82, 1.16–2.86, I² 5%; MYC 1.17, 0.81–1.71), binary calls, frequencies with Wilson intervals, the flat-array table (0 of 5 against 18 of 31, p = 0.046), the noise floor (0.05 against 0.29; 0.07 against 0.37), and the unplanned check (1.48, 0.82–2.66).
- **Statements about earlier cycles.** Cycle 22: 50 patients, 21 poor, 2.56, 95% CI 1.16–5.63, 98.33% CI 0.98–6.71, p = 0.020, inconclusive, SD 0.63, stated next step. Cycle 15: 9p21 RNA score 1.29 per SD (0.85–1.97), inconclusive. The TARGET-OS shares (48% and 32%) match cycle 22's script. The report makes no statement about cycles 3 or 7; `SUMMARY.md`'s mention of cycle 7 is unchanged.
- **Cross-page consistency.** The summary, research queue, predictions, README, REPORTS list and report agree on 66 patients, 31 poor, 1.54 (0.89–2.68), inconclusive, Munich 3.68, Leiden 0.90, gate 0.96 and calibration 0.68. `SUMMARY.md` and `AUDIT_GUIDE.md` say 24 cycles; there are 24 plan folders and 24 engine reports. No page still says cycle 23 is being planned.
- **Figure against text.** All ten rows match `summary.json`; they match the report except where F1 and F2 apply.
- **Wording for families.** The report says "Research only; not about any patient's treatment", "nothing here changes care", and that a link, if it held, would not show that MTAP-selected drugs help. No sentence says 9p21 loss predicts response. No medical advice found.
- **Site rules.** No AI model or company is named in any added line; "died" does not appear; no researcher is named in the report (institutions and paper titles only); no per-patient table is committed; `data/engine/cycle23/` holds only `results.csv` and `summary.json` in git; `data/engine/*/raw/` is ignored, so the series matrix and IDF (which carry submitter contact fields) are not committed.
- **Plan integrity.** Thresholds, window coordinates, verdict rules and predictions are unchanged since `67cdfeb`. Each listed deviation is outcome-free or descriptive, and none bears on the verdict (subject to F3's wording).

## Verdict

**Ready to publish after the three must-fix items (F1, F2, F3).** None changes a result, the verdict or a prediction score: F1 and F2 are last-digit rounding errors that disagree with the figure, and F3 is a statement about timing that the plan itself contradicts. The should-fix items (F4 to F11) are wording, completeness and re-run instructions; F4, F5 and F6 are worth making before the merge, because each currently says slightly more than the data support. F1 and F2 change numbers, so the corrected lines should be re-checked against `summary.json` before the files are stamped.

## Re-check of fixes (2026-12-08)

*The fixes in commit `f72b357` (branch `engine-cycle-23`) were read with `git show` and checked against this record, `summary.json` and `results.csv`. Read-only.*

**1. F1 to F11: all applied as written, and correct.**
- **F1:** "0.43–1.87" in the Summary bullet and the secondary table (value 1.8749). No "1.88" remains in the report, its built page or any integrated page.
- **F2:** "2.55" in the Results bullet and the secondary table (value 2.5549). Every remaining "2.56" is cycle 22's estimate, which is correct.
- **F3:** the report's flat-array bullet is replaced with the suggested text.
- **F4, F5, F6, F11:** replaced with the suggested text.
- **F7:** the calibration dependency and the new time are in "Re-running"; the `HOW_THIS_WAS_MADE.md` row is added.
- **F8:** the sentence under the figure is added; 0.98–6.71 matches cycle 22's `summary.json` (0.9756–6.7075) and 12.60 matches Munich's upper limit (12.6013).
- **F9, F10:** `RESEARCH_QUEUE.md` and `SUMMARY.md` carry the suggested text; the built pages match.

**2. The plan.** The only change to the planning folder in `f72b357` is the added clause in the Deviations lead sentence ("(except the flat-rule reference, fixed before processing finished; see below)"). Since `67cdfeb`, the plan still differs only in its Deviations section.

**3. The two new rows in `HOW_THIS_WAS_MADE.md`.**
- **Cycle 23:** as suggested.
- **Cycle 24:** correct. `tools/engine_cycle24_myc_rna_replication.py` takes `fetch` (which runs `tools/engine_cycle24_fetch.py`) and then no argument, imports cycle 1's and cycle 15's scripts, and writes one figure. The fetch script downloads the GSE87437 series matrix, the GPL570 annotation, and the GSE21257 series matrix and GPL10295 table for the overlap check only. `data/engine/cycle24/raw` holds those four files and is 30 MB.
- Both rows have the same column count as the rows around them.

**4. Nothing new introduced.** No overclaim, no site-rule breach and no broken markdown in the changed lines. Outputs and figure are unchanged by the commit.

**One new finding.**

**F12 (should-fix). The report's change log does not record the corrections.** Other reports add a dated line when numbers are corrected after an independent check (for example cycle 15's, 2026-11-28). Add to the report's change log:

"- 2026-12-08: after an independent check by a different frontier AI model (`research_notes/Audit/audit_T_cycle_23_2026-12-08.md`), two upper limits corrected in the last digit (Leiden alone 1.88 to 1.87; without the flat arrays 2.56 to 2.55), the timing of the flat-array rule restated, and wording tightened on cycle 15, the call frequencies, the flat Munich arrays and re-running. No result, verdict or prediction score changed."

**Verdict of the re-check: all eleven fixes confirmed; ready to publish.** F12 is a one-line record-keeping addition.

*Clean-up: the ignored `data/engine/cycle23/raw/` folder in the scratch copy was deleted.*

## Coordinator note (2026-12-08)

F12 applied verbatim as the suggested change-log line. All findings F1–F12 applied; no open items.
