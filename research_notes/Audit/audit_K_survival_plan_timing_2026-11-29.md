# Audit K: when the survival analysis plan was committed

*November 29, 2026, branch `survival-plan-timing`. One independent frontier-AI review pass, read-only, made while fact-checking a request for expert review.*

## Finding

The survival report said its analysis plan was written before any marker was compared with outcome. Git cannot confirm that. The plan (`research_notes/Survival/notes.md`) was first committed in `8cdb0dc`, the same commit as the script and the per-patient data, including outcomes. The results followed six minutes later in `787dea1`. The research-engine plans, by contrast, were each committed on their own before their analysis.

## Changes

- "Do the leads predict survival" (header, and a change-log entry): now says the plan entered git with the script and data, so the history cannot confirm the order.
- `research_notes/Survival/notes.md`: the same note under the plan's heading.
- README: "a pre-registered test" changed to "a test of 20 lead-related markers, chosen in advance". The reviewer suggested this wording, and it was checked against the diff.

**Confirmed by the reviewer:**
- the commit facts above;
- the new wording is accurate, and the built page matches it;
- no other public page claims the survival plan was pre-registered.

**Files found clean and stamped:** "Do the leads predict survival", README.md.
