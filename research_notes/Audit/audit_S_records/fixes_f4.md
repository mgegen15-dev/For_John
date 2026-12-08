# Fixes applied from audit record f4 (December 8, 2026)

Files edited: RESEARCH_QUEUE.md; PREDICTIONS.md; reports/Osteosarcoma research landscape and gaps.md; reports/Engine cycle 19 - where in the US can a teenager with relapsed osteosarcoma reach a trial.md. Each has one change-log entry for December 8, 2026 citing research_notes/Audit/audit_S_second_model_recheck_2026-12-08.md. No git, build or stamp commands were run.

**Correction to the brief and the auditor (finding 1).** Without NCT04616560, the widest trial reaches **18 states, not "18 states and DC"**. In data/engine/cycle19/trials.csv the next trial, NCT06541262, has states_and_dc_with_site = 18 and its list has no District of Columbia (Alabama, Arizona, California, Connecticut, Florida, Hawaii, Kentucky, Michigan, Missouri, New Jersey, Pennsylvania, Rhode Island, South Carolina, Tennessee, Texas, Utah, Virginia, Wisconsin). Every edit says "18 states". I also re-checked that the overall count without NCT04616560 is still 34 of 51.

## Applied
- **1 (P53 / PEPN1924):** I checked both facts first. PMID 42131734 says the trial (NCT04616560) "did not meet criteria to progress to stage II" (1 of 9 with stable disease past 24 weeks). The cycle 19 trials.csv shows the next widest trial has 18 states, and the overall count is unchanged. I also checked the live registry: the trial is RECRUITING (updated 2026-11-17) and still lists osteosarcoma. Changes:
  - PREDICTIONS.md: a dated note (2026-12-08) was added to the P53 outcome bullet. The status is unchanged.
  - RESEARCH_QUEUE.md row 32: the same caveat was added.
  - Cycle 19 report: the caveat was added to the summary bullet about the trial, to the Predictions bullet and to the "For advocates" line.
- **2 (OLIE):** "delayed progression but missed its primary endpoint" now reads "did not significantly lengthen progression-free survival, its primary endpoint (median 6.5 against 5.5 months; HR 0.54, 95% CI 0.27–1.08)". This was verified in the PMC11581622 full text.
- **3 (Sarcome-13 / gap 5):** The trial is now described as "a small randomized phase 2 … closed to recruitment; its listed primary completion date was September 2026, and no results had been posted by December 8, 2026 (registry). At that size it is unlikely to settle the question on its own." Gap 5 status changed from "Under way" to "Small trial awaiting results", and its evidence cell was updated. The registry confirms ACTIVE_NOT_RECRUITING, 60 patients, an EFS primary outcome, no masking and primary completion 2026-09.
- **4 (dates):** The header now reads "Last revised December 8, 2026 (see the change log)". I used December 8, not the auditor's December 2, because this revision is dated today. The status line now reads "as of November 14, 2026, with later updates noted in the change log".
- **5 (IL-1/IL-6 transfer row):** The basis cell now notes the 186-dog cycle 21 result (an indirect test) and the lung-cancer IL-1 beta trial (see SUMMARY.md). This matches cycle21/results.csv H1 1.025 (0.888–1.184), Refuted, and SUMMARY.md item 3.
- **6 (P16 / queue row 2):** PREDICTIONS.md has a dated note under P16 giving both adjusted results. Queue row 2 was changed in place to "+0.06 (−0.36 to +0.47) for immune cells alone, +0.60 (−0.20 to +1.40) for lung and immune tissue together". Both match cycle02/results.csv (0.058, −0.356 to 0.473; 0.599, −0.200 to 1.399).
- **7 (queue row 34):** I added "though that one is fragile (0.88, 0.74–1.04 in the planned adjusted model)". This matches cycle21/results.csv (0.878, 0.739–1.043) and the cycle 21 report.
- **8 (MAPAC):** The text now says the trial was "designed to add"; its record has not been updated since May 2020 (status now "unknown"). Gap 11's "separates" was changed to "was designed to separate" to match. The registry confirms UNKNOWN, lastKnownStatus RECRUITING and last update 2020-05-15.
- **9 (named laboratory):** I removed "from the Jacks lab" and added "(preprint, abstract only; doi 10.64898/2026.04.27.721100)". The DOI was found in research_notes, and the bioRxiv API confirms it: a mouse osteosarcoma whole-genome study posted 2026-04-28. Its abstract does not mention the shattering mechanism (LTA), so "still unclear" stays.
- **10 (repurposing item):** It now reads "A drug-repurposing screen. Part is done: engine cycles 8 to 10 scanned DepMap and PRISM, and reports/Approved drugs worth testing in osteosarcoma.md reviews approved drugs. LINCS has not been used." A grep confirms that LINCS appears nowhere else in the reports or tools.
- **11 (citation scope):** In both places, the dog survival text now reads "metastatic disease within about a year". The source abstract says "within 1 year". "Disulfiram and" was dropped because PMID 36503300 is about ivermectin only.
- **12 (causal wording):** The growth-risk figures are now worded as associations ("went with about 10% higher risk", "with about 35% higher risk"), matching the abstracts of PMID 30311632 and 21465145.

## Not applied
- None.

## Cross-file edits
These are the same issues as findings 6 and 11, found in files I may not edit:

1. **File:** reports/Ranked leads and research partners.md (line 266)
   - **Current:** "but the lean disappeared once immune cells in the sample were accounted for (+0.06), and four patients with both tumours showed no difference."
   - **Replacement:** "but it was not firm after adjustment (+0.06, −0.36 to +0.47, for immune cells alone; +0.60, −0.20 to +1.40, for lung and immune tissue together), and four patients with both tumours showed no difference."
   - **Reason:** finding 6. The figure quoted is the immune-only adjustment, not the adjustment named in the prediction. Values are from data/engine/cycle02/results.csv.

2. **File:** briefs/Brief - pet dog trial of FAK or DKK1 blockade.md (line 68)
   - **Current:** "Most dogs die of lung metastases within a year or two even with chemotherapy (review, PMID 32165755)."
   - **Replacement:** "Most dogs die of metastatic disease within about a year even with chemotherapy (review, PMID 32165755)."
   - **Reason:** finding 11. The source abstract says "most dogs succumb to metastatic disease within 1 year of diagnosis".

For finding 1, no other public markdown file names NCT04616560 or the widest trial. docs/predictions.html and the cycle 19 page under docs/ will pick up the change on rebuild.
