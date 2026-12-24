# Audit Z: the model rule becomes neutral between makers

*December 23 to 24, 2026 (UTC), branch `claude/admiring-euler-ih2ssf`. Covers `CLAUDE.md`, `HOW_THIS_WAS_MADE.md` and `PROCESS.md`. It follows audit U (December 8, 2026), whose row "Owner 3" recorded the owner's interest in a model from another maker and the condition that it sees only what is already public.*

## Models (from the session logs)

| Stage | Model |
|---|---|
| The change, the fixes and this record | Claude Opus 5.6 [claude-opus-5-6] (main session). The session's first turn ran on Claude Opus 5 [claude-opus-5] (4 logged messages); it only looked up which model was serving, changed nothing and stopped. The owner then switched the model. |
| **Independent check** | **Claude Fable 5.2 [claude-fable-5-2]** (one separate session, 66 logged messages, all on this model) |
| Re-check of the fixes | Claude Fable 5.2 [claude-fable-5-2] (one separate session, 63 logged messages over two passes, all on this model) |

## The owner's decisions (December 2026; given to this session December 23, 2026)

1. The project wants frontier models chosen for capability, not one maker's models. Any maker's model may do the work or the checks.
2. A model from another maker works only from a clean clone of the public repository, never the working folder, which holds uncommitted raw data and per-patient tables.
3. Any such model is recorded in `HOW_THIS_WAS_MADE.md` from its first contribution.
4. Among Claude models, work runs on Claude Opus 5.5 or newer, or on Claude Fable 5.2. Claude Opus 5 and Claude Opus 4.8 are not accepted.

## What changed

- **`CLAUDE.md`.** The "Which model" rule is rewritten; the public-data condition is a rule of its own; the recording rule covers every new model; the list of official names gains Claude Opus 5.6.
- **`HOW_THIS_WAS_MADE.md`.** Claude Opus 5.6 is named, with the date and what it did. A short part, "Models from other makers", gives the rule and its two conditions and is where such a model will be named. None is listed.
- **`PROCESS.md`.** Rule 2 gains a dated entry, because the public page would otherwise contradict `CLAUDE.md`. The owner's request named only the other two files; this edit was the working session's addition.

No finding, number or report changed. No layout changed.

## Findings on these files, and what was done

| # | Finding | Severity | Done |
|---|---|---|---|
| 1 | This record did not exist; the two public files were not stamped and the site not rebuilt | must-fix before merging | Record written; files stamped and site rebuilt after the re-check |
| 7 | `CLAUDE.md`: "nothing that is not already public" would, read literally, forbid giving such a model a written brief | should-fix | Sentence added: the brief says only what to do and points to public files; anything to be reviewed is pushed to a public branch first |
| 8 | `HOW_THIS_WAS_MADE.md`: "that the project does not publish" is not exact, because one per-patient table is still in the `v1.0` and `v1.1` releases | should-fix | Now "that are not in the repository's current files" |
| 9 | `CLAUDE.md`: nothing says who decides that another maker's model is capable enough | should-fix | "A model from another maker qualifies when the owner has chosen it for the job." A working rule, not the owner's words |
| 10 | Commits on `main` of December 23 name Claude Opus 5, and commits first made on two other branches name Claude Opus 4.8, models the rule does not accept | for the owner | Not changed here. They touch working notes and the licence file, not the public pages |
| 12 | `PROCESS.md` does not say that no such model has been used | nit | "None is listed there so far" added. "None has been used" was not written: audit U notes that an outside writing tool, whose model is not known, suggested some home-page wording in November |
| 13 | `CLAUDE.md`: the heading dropped "it replaces the protocol of December 7, 2026" | nit | Restored |

The numbers are the check's own; its other findings were about a private draft that is not in this repository. The check found that the three files agree with each other, that nothing from audit U's rules was lost, and that no other public file contradicts the change.

## Re-check of the fixes

Rows 7, 8, 9, 12 and 13 were confirmed in the files. The re-check raised these further points:

| Finding | Severity | Done |
|---|---|---|
| `CLAUDE.md` counted as the owner's decisions three sentences that are working rules (rows 7 and 9, and "nothing that is not already public") | should-fix | The closing paragraph now lists them as working rules |
| `CLAUDE.md` and this record dated the owner's decisions to December 23; he had confirmed the first three by December 17 | should-fix | Now "December 2026". The public pages keep December 23, 2026, the date the rule was written |
| `HOW_THIS_WAS_MADE.md`: beside the new Claude Opus 5.6 entry, the list read as complete to December 23 | should-fix | The entry now says the account runs to December 8, and that December commits to working notes and the licence file also name Claude Opus 5 and Claude Opus 4.8. This rests on the commit lines; the logs of those sessions were not read |
| `CLAUDE.md`: "whose models the project has run on so far" could be read as "only" Anthropic's | nit | Clause removed |
| `CLAUDE.md`: no rule on what a session does when it is served a model that does not qualify, or on recording more work by a model already named | should-fix | Not added: beyond what the owner asked for |

A final pass by the same session on the text as it now stands: pass on all three files, with no untrue or overstated sentence found.
