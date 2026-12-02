# Audit N: final verification of the deep-audit fixes and the new trust features

*December 2, 2026, branch `trust-and-access`. Independent frontier-AI verification passes, all read-only, checking every changed sentence against its source: ClinicalTrials.gov API v2, PubMed, full texts in PMC, NIH RePORTER, and the repository's data and scripts.*

## What was verified

- **The fixes from Audit M** (`audit_M_legacy_reports_2026-12-02.md`) to the ten older reports, and the cross-file edits they required to SUMMARY, the home page, the auditor's guide and the ranked leads.
- **The new trust features:**
  - every page now shows when it was last independently checked and links to the record, and says that no human expert has reviewed it yet;
  - a generated corrections page (`CORRECTIONS.md`) indexes the audit records, each report's change log, and the pages corrected in place;
  - a "30 minutes? Three checks, no download needed" box opens the auditor's guide;
  - the home page has a "What Would Help" section and a status line saying the work has been checked by frontier AI models, not yet by a human expert.

## Passes

- **N0 (trust features).** 6 findings, all fixed:
  - AOST2032 was listed as recruiting again, so four pages that called it suspended were corrected;
  - one of the 11 "poor recruitment" trials stopped after its lead investigator left, so the count became "10 or 11";
  - the corrections page overclaimed that every correction is in a change log, and now lists pages corrected in place with their git history;
  - the date parser missed day-first dates;
  - entry counts now include dated entries only;
  - a page with no review record now says "Not yet independently checked".
- **N1 (shared pages and the trials reports).** Every quick-check trial ID, PubMed ID and commit, and every changed trial age and status, matched its source. 8 findings, all fixed:
  - regenerated pages were stale;
  - two sentences each lacked an "it";
  - nested parentheses in a quick-check row;
  - the trial that cites both slow accrual and futility is now said to count in both ranges;
  - LRRC15 trial ages were added to the ranked leads;
  - a repetitive home-page sentence was rewritten;
  - the B7-H3 home-page line now says the trial was open-label, in China, and that a survival benefit is not shown;
  - this record was written before publishing.
- **N2 (the kinase, copy-number, pooled-control, approved-drug and dog reports).**
  - It recomputed 323 pill-treated patients and the power row (99.9%, 97%, 92%).
  - It confirmed that the pooled benchmarks reproduce (52.5%, 41.4%, 14.2%; 15.4% without the 96 benchmark patients).
  - It re-read the OLIE full text and the live trial records.
  - It made 3 optional wording points, all applied.
- **N3 (the surface-target, lung-metastasis, literature-map and what's-new reports).**
  - It confirmed against their sources the CANOPY-A figures, the anakinra doses and the source paper's adjuvant proposal (full text), and every trial age.
  - It made 3 findings in what's new, all fixed: the phase 3 sentence now names osteosarcoma; LY4175408 is named as PTK7-directed; the Lu-TARGO age rule is given.
- **N4 (the final round of wording).** 1 finding, fixed: OLIE's 14 crossovers are described as the paper reports them (to lenvatinib plus IE).

**Files found clean and stamped:**
- the reports: Approved drugs; Copy-number changes; Dog genome scope; New surface targets; Osteosarcoma clinical trials landscape; Literature map; Pooled control dataset; Research landscape and gaps; Ranked leads; Stopping lung metastasis; What's new; Why kinase-inhibitor pills work;
- the pet-dog FAK/DKK1 brief;
- SUMMARY.md, AUDIT_GUIDE.md and docs/index.html.

**Known limits, not fixed here:**
- The trial data files (`data/osteosarcoma_trials.csv` and related) are a snapshot from November 14, 2026 and still record AOST2032 as suspended. The reports now say so where it matters. The registry should be re-downloaded rather than the files hand-edited.
- `tools/surface_targets.py` has no alias for MRC2's other names (uPARAP, Endo180), which is why the screen missed ADCE-D01. The report now names that trial.
- No human expert has reviewed any of this.
