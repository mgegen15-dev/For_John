# Audit Y: usability follow-ups from the TheySaid re-run

*December 12, 2026, branch `usability-fixes-2`. Read-only checks except for this record. (Audit X is used by the separate, unmerged `osteobites-search` branch.)*

## Models (from the session logs)

| Stage | Model |
|---|---|
| Usability re-run | TheySaid AI testers (three simulated visitors, December 9, 2026; the service's own models, not named). They read the live site; they wrote and checked no public text. |
| Fixes and their integration | Claude Opus 5.5 [claude-opus-5-5] (main session) |
| **Independent check** | **Claude Fable 5.2 [claude-fable-5-2]** (one separate session, 11 logged messages, all on this model) |
| Re-check of the fixes | Claude Fable 5.2 [claude-fable-5-2] (one separate session, 7 logged messages, all on this model) |

## What changed and why

The TheySaid re-run after audit W (trust 4 of 5; earlier complaints not repeated) raised four issues. Three changes were made:

1. **Home page.** "Not medical advice" and "Not yet reviewed by a human expert" moved out of the small status line into a line of their own, larger, in full-contrast text with a gold rule (raised in both runs). Status date updated to December 12, 2026. A red or yellow alert box, as TheySaid suggested, was not used.
2. **`RESEARCH_QUEUE.md`.** A "Newest result" line at the top points to cycle 26 (question 38), says question numbers are not cycle numbers, and links to All Reports, which lists every cycle newest first.
3. **`HOW_THIS_WAS_MADE.md`, Re-running the analyses.** A plainly labelled link to the GitHub repository and to the auditor's guide.

Not done: naming the author in full (the owner's decision, not yet made).

Layout checked at 1440 px and 390 px.

## Findings and what was done

| # | Finding | Severity | Done |
|---|---|---|---|
| 1a | "All the code, data and records are public on GitHub" overclaims: some raw downloads are not in git | should-fix | Now "The code, the results and the audit records are public on GitHub … Some raw downloads are not stored there" |
| 1b | "An outside expert can check any result there" too strong | should-fix | Now "can check the work from there" |
| 1c | Queue's "Last updated December 8" beside a December 12 page date; no change-log entry | nit | Now "Questions and results last updated December 8, 2026"; change-log entry added |
| 1d | The "Newest result" line is hand-kept and will go stale at cycle 27 | nit | Noted: update it when a cycle is published |
| 2a | Status line's "checked" now reads apart from "not yet reviewed by a human expert" | nit | Left: the caveat line sits directly above it |
| 3 | Whole caveat paragraph in `<strong>` | nit | Left |

All contrast passes (caveat text about 13.6:1 light, 16:1 dark).

**Re-check** (1a–1c): accurate; no must-fix or should-fix. One nit: "as described below" pointed only to scattered table cells; now "the table below and the data manifest say which".
