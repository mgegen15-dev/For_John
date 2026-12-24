# Check record: lab-test package for queue question 39

*December 12, 2026, branch `lab-test-package`. This is a private planning document under `research_notes/Lab/`, not a public page, so it is not stamped by `check_site.py`. This record follows the project's model protocol for independent checks.*

## Models (from the session logs)

| Stage | Model |
|---|---|
| Drafting and both revisions | Claude Opus 5.5 [claude-opus-5-5] and Claude Opus 4.8 [claude-opus-4-8] (one working session that ran on both models during the work; the service switched models part-way) |
| First independent check | Claude Fable 5.2 [claude-fable-5-2] (separate session) |
| Re-check after the first revision | Claude Fable 5.2 [claude-fable-5-2] (separate session) |

Each check ran in a separate session with no access to the drafting session's context, given a written brief and the repository, and verified every number against `data/engine/cycle26/` and the cycle 26 and cycle 5 reports.

## What the checks changed

The first check (12+ findings) and the re-check (4 must-fix, several should-fix) together corrected, among others: the result rule (now four distinct outcomes — assay-failed read first, then supported / refuted / inconclusive — matching cycle 26, where the first draft had worded "supported" and "refuted" the same); the honest power statement (the cell line is the unit; 4-vs-4 needs about 1.7 SD; the two-line fallback is descriptive only by rule); a genetic knock-down arm and a positive-control line added; comparison lines re-matched on expression with real copy-number values shown; one wrong cell-line ID (C396 is ACH-001818); one wrong screen-membership claim (MG-63 is in both PRISM and GDSC); removal of an unsourced PDGFRB claim; and the per-line exploratory ranks disclosed in the private section with a rule-11 keep-out-of-public note.

Items left open and marked "to confirm" in the document: vendor catalogue numbers against live vendor pages, and the real-world availability and transfer terms of the academic-lab, RIKEN and JCRB cell lines.
