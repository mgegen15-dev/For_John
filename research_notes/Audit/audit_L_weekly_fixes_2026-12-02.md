# Audit L: applying the weekly audit of November 30, and a site review's safety fixes

*December 2, 2026, branch `weekly-audit-2026-11-30`. Three independent frontier-AI verification passes, all read-only, recomputed from the data.*

## What was applied

**The weekly audit (`audit_weekly_2026-11-30.md`), all 8 findings:**
- **Finding 1, the 99 stopped trials.** 83 of them test drugs in several cancers. They are now described as trials that include osteosarcoma, with the osteosarcoma-only figures beside them and the patients split by trial type. Changed in the trials report, the homepage, SUMMARY, the AUDIT_GUIDE claims table, the research-landscape report and the ranked-leads report.
- **Finding 2, the five largest trials.** "The five largest" is now "the five largest whose status is unknown".
- **Finding 3, the efficacy range.** "About 7 to 9" is now "about 5 to 9", and "five to six times" is now "five to nine times".
- **Finding 4, the NIH topic table.** Three figures were regrouped by core project number.
- **Finding 5, IL-6.** The base of the IL-6 share is now stated.
- **Finding 6, unknown status.** 6 of the 23 trials have unknown status.
- **Finding 7, cycle 4.** NCT07382544's eligibility is described correctly.
- **Finding 8, Python version.** `requirements.txt` now states Python 3.12 or newer.

**From a separate review of the site as a family would read it:**
- The homepage findings list now explains its labels ("Confirmed" means checked against sources, not that a treatment is proven to help).
- "Kinase-inhibitor pills work, briefly" became "active, but briefly", as on SUMMARY.
- HOW_THIS_WAS_MADE now says "after osteosarcoma took John".
- FAMILIES dates its two trial lists (November 24, 2026).

## Verification

- **Pass L1.** It recomputed every new figure from `data/osteosarcoma_trials.csv`, the NIH project file and the paper tags, and all matched. It found 5 problems, all fixed:
  - one osteosarcoma-only trial (NCT00752206) cites futility as well as recruitment, so lack of efficacy is "1 or 2", matching the range used for all 99;
  - the homepage's "same pattern" for multi-cancer trials was overstated and is replaced by the counts;
  - the legend now explains "Our count";
  - the cycle 4 change-log wording is fixed;
  - "stopped" is now "stopped or paused", because one of the 14 trials is suspended.
- **Pass L2.** It confirmed the L1 fixes. It found 1 more: the multi-cancer efficacy count needed the same range reading, "4 to 7", not 6. The reviewer's wording was applied, and the three trials it rests on were confirmed as multi-cancer in the data.
- **Pass L3.** This was this record's own check of that last change against the data. No public sentence was changed after it.

**Files found clean and stamped:**
- reports: "Osteosarcoma clinical trials landscape", "NIH funding for osteosarcoma", "Evidence risk flags for osteosarcoma genes", "Engine cycle 4", "Osteosarcoma research landscape and gaps", "Ranked leads and research partners";
- SUMMARY.md, FAMILIES.md, HOW_THIS_WAS_MADE.md, AUDIT_GUIDE.md, docs/index.html.

**The scheduled weekly audit's own push failed** (the scheduled session has no write access). Its record was recovered from the session's transcript. The scheduled prompt now puts the whole record in its final message whenever a push fails.
