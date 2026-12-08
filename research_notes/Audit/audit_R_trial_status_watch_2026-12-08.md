# Audit R: the trial-status watch, December 8, 2026

*Trials pause, reopen and close every week, and a page that names one can go out of date without anyone noticing. That is how AOST2032 was described as suspended on four pages after it reopened. This record covers a new check against that, and the one-time sweep made before it started. All checks below ran on the second frontier AI model (PROCESS.md rule 2).*

## The new check

`tools/check_trials.py` collects every ClinicalTrials.gov ID named in the text of a public page (148 trials in 20 files). It looks each one up in the live registry and compares its overall status with `data/trial_status_snapshot.csv`, listing any trial whose status changed, any trial new to the snapshot, and any trial not found, together with the pages that name it. The weekly audit runs it and records findings for those pages. After the pages are reviewed and fixed, a working session runs it with `--update` to record the new snapshot. It compares overall status only; changes to ages, sites or titles are not detected.

## One-time sweep before the first snapshot

- **131 of the 148 trials** have a status recorded in the project's data files from when the pages were written. All still match the live registry except AOST2032 (NCT05691478), whose pages had already been corrected on December 2.
- **The other 17** were checked one by one against the live registry. Two findings:
  - "Stopping lung metastasis" described NCT06526897 (ECOG-ACRIN EA7201, a phase 3 surveillance trial) as not yet recruiting. It was withdrawn for lack of funding before enrolling anyone (registry update December 3, 2026). The row was corrected and re-dated.
  - "New surface targets" said three CAR-NK trials "started in 2019". The registry gives only estimated start dates, so the text now says "registered in 2019".
- **The script was reviewed:** 6 findings, all fixed. The docstring now says only status is compared; `--update` refuses to run while any trial is missing; a network failure exits 2, not 1; unknown arguments are rejected; the ID pattern has word boundaries; files are read as UTF-8.
- **Re-check of the fixes:** 2 wording findings, both fixed with the reviewer's wording. PROCESS.md now says the explorer's data file is not scanned and that the comparison is with the last snapshot. The lung report's change log is complete.
- **The first snapshot** (148 trials, December 8, 2026) was written after this sweep.

**Files found clean and stamped:** "Stopping lung metastasis in osteosarcoma", "New surface targets for osteosarcoma", PROCESS.md.
