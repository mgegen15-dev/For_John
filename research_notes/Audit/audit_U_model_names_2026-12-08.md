# Audit U: the AI models are named in public text, and the different-model rule is dropped, December 8, 2026

*December 8, 2026, branch `name-models`. This record covers three decisions the owner made on December 8, 2026 and the changes that make them public. It replaces the protocol recorded in audit Q (December 7, 2026). The evidence, the plan, the second opinion on the plan and the changes were each produced by Claude Fable 5.2 [claude-fable-5-2], in separate sessions. The models were read from the session logs on December 8, 2026 at 08:08 UTC; the log of the session that made the changes was read again at 08:41 UTC, after it had ended (its last entry is at 08:11 UTC), and shows the same model on all 86 logged messages. The findings of the independent check were applied in a later session; its model is given with the check, at the end of this record. The independent check is recorded at the end of this record, from the reports of the sessions that made it.*

## Scope

- Where public text names the AI models, and in what words.
- The rule on which model does the checks: `PROCESS.md` rules 2 and 7, and the instructions for future sessions in `CLAUDE.md`.
- The gate's banned-term list.
- Statements about which model did what that were already inexact against the session logs.

Not in scope: any research finding, any number in a report, the For Families page and the briefs.

## The owner's decisions (December 8, 2026)

1. **Public text names the AI models.** This reverses the earlier rule that public text says only "frontier AI models" and never names a model or its maker.
2. **Which model does which job is not fixed.** Work and checks may each run on Claude Opus 5.5 or Claude Fable 5.2. Every independent check still runs in a separate session that has none of the author's context and redoes the work from the sources. The rule of December 7 that the checker must be a different model from the author is dropped, and so is the instruction not to publish when that could not be met.
3. **For now, work and checks both run on Claude Fable 5.2.**

The decisions were read from the owner's own messages in the working session's log (06:21, 06:49 and 06:51 UTC), not from a summary of them. Decision 2 rests on his message that which model does a job is not important, read with the reply he was given (the rule becomes: every check runs in a separate session that redoes the work), which he did not correct.

Unchanged: no medical advice; the wording rules about John and about the author; researcher names stay out of public reports; no human expert has reviewed the work, and every page that said so still says so.

## The evidence for which model did what

**Sources.**
- The working session's log and the logs of its sub-sessions. Each logged message records the model that served it. Up to the last merge before this change (December 8, 2026, 04:20 UTC) there are 107 sub-sessions with logs.
- The records of the two weekly-audit sessions (November 30 and December 7, 2026).
- The `Co-Authored-By` line on each commit, which names the working session's model at that commit. On this branch up to that merge (commit `af02495`, 224 commits): Claude Opus 5.5 on 196 commits, Claude Fable 5.2 on 23, Claude Opus 5 on 4; the owner's first commit has none.

The session logs are the owner's private files and are not in this repository. The scripts that count them are not committed either: they read those private files, and one of their outputs quotes the start of each brief. The method is simple enough to repeat from the logs: count the assistant messages in the working session's log and in every sub-session's log, by the model recorded on each message, up to a stated time. The commit lines are public, and they agree with the logs date by date.

**The models.** Claude Opus 5.5 [claude-opus-5-5], Claude Fable 5.2 [claude-fable-5-2], Claude Opus 5 [claude-opus-5], Claude Opus 4.8 [claude-opus-4-8] and Claude Haiku 5.5 [claude-haiku-5-5]. All are AI models made by Anthropic. No model from another maker appears in the logs.

**Logged messages up to December 8, 2026, 04:20 UTC** (the last change published before this record was written).

| | Claude Opus 5.5 | Claude Fable 5.2 | Claude Opus 5 | Claude Opus 4.8 | Claude Haiku 5.5 |
|---|---|---|---|---|---|
| Working session (3,807) | 3,139 | 428 | 240 | 0 | 0 |
| Sub-sessions (8,465) | 7,002 | 706 | 731 | 22 | 4 |
| All (12,272) | 10,141 | 1,134 | 971 | 22 | 4 |

That is about 83%, 9% and 8% for the first three. These are counts of messages, not of work: one message can be a one-line command or a whole report. The two weekly-audit sessions ran outside the working session and are not in this count. Their run records, as read by the independent check of this change, show 57 and 29 turns, so the shares do not change. Two other measures at the same cutoff give Claude Opus 5.5 83% (distinct responses) and 78% (output tokens), Claude Fable 5.2 9% and 12%, and Claude Opus 5 8% and 10%.

The share moves with the cutoff. Counting everything logged up to 08:01 UTC on December 8, which adds unpublished work and this change's own sessions, all on Claude Fable 5.2, Claude Opus 5.5 has 76% of messages and 65% of output tokens, and Claude Fable 5.2 has 17% and 27%. Public text therefore fixes the cutoff at the last published change, says "more than three quarters" and "most of the rest", gives no percentage, and calls the count rough.

**Who did the work.**
- Claude Opus 5.5: most of the reports, both briefs, the website, the process and the gate, and engine cycles 1 and 9 to 24 (for cycles 23 and 24, with second opinions from Claude Fable 5.2 that set the design of cycle 23 and suggested the test that became cycle 24).
- Claude Fable 5.2: engine cycles 3 to 8. For cycle 2, the dataset choices and predictions added to the plan before any expression value was read (commit `b324482`, six minutes after Claude Opus 5.5 committed the plan), then the run and the report. Site work on November 23 and 24. It was the working session's model on November 13 when the first research notes and the first report were committed.
- Claude Opus 5: the first versions of the surface-targets and lung-metastasis reports (November 14), a redesign of the website (November 23), and parts of the December 2 audit. It was never requested. The service switched to it.
- Claude Opus 4.8: 22 messages, most of them in one early set of research notes. Claude Haiku 5.5: 4 messages, one lookup of a public contact address.

**Who did the checks.**

| Record | Date | Check done by | Work checked was by |
|---|---|---|---|
| Audits A to D | Nov 14 | Claude Opus 5.5 | Mostly Claude Opus 5.5. Two reports were first written by Claude Opus 5. The first report was first drafted on November 13 while the working session ran on Claude Fable 5.2, by a sub-session whose log does not survive |
| Audit E and the consistency check | Nov 20 | Claude Opus 5.5 | Claude Opus 5.5 |
| Audit F | Nov 26 to 27 | Claude Opus 5.5 | Cycles 1 and 9 to 20, the brief and the public pages: Claude Opus 5.5. Cycles 2 to 8 (pass F2, November 27): Claude Fable 5.2 |
| Audits G to K | Nov 28 to 29 | Claude Opus 5.5 | Claude Opus 5.5, with older pages as above |
| Weekly audit | Nov 30 | Claude Opus 5.5 (scheduled session) | Mostly Claude Opus 5.5. Three of its five sampled claims were in the reports of engine cycles 4, 5 and 6, which Claude Fable 5.2 had run |
| Audits L and N | Dec 2 | Claude Opus 5.5 | Claude Opus 5.5 (one fixer switched to Claude Opus 5 part-way: 60 of 69 logged messages) |
| Audit M | Dec 2 | Six auditors: four on Claude Opus 5.5; two switched to Claude Opus 5 part-way through (107 of 122 and 55 of 102 logged messages) | Claude Opus 5.5; two reports first written by Claude Opus 5 |
| Audit O | Dec 3 | No separate check (layout only; the record says so) | Claude Opus 5.5 |
| Audit P (cycles 21 and 22) | Dec 7, 01:23 UTC | Claude Opus 5.5 | Claude Opus 5.5 |
| Audit Q | Dec 7, 02:54 UTC | Claude Fable 5.2 | Claude Opus 5.5 |
| Weekly audit | Dec 7 | Claude Fable 5.2 (scheduled session) | Claude Opus 5.5, with one exception below |
| Audit R | Dec 8 | Claude Fable 5.2 | The script and the fixes: Claude Opus 5.5. The trial sentences re-read: mostly Claude Opus 5.5, with one exception below |
| Audit S | Dec 8 | Claude Fable 5.2 | Mostly Claude Opus 5.5, with the exceptions below |
| Audit T (cycle 23) | Dec 8 | Claude Fable 5.2 | Claude Opus 5.5 |

By a tally of the logged check sub-sessions up to the last merge (49, or 50 if one session of November 19 that also gathered new evidence is counted), all but three ran wholly on Claude Opus 5.5 or Claude Fable 5.2. One ran wholly on Claude Opus 5 (a November 14 verification of two leads against full papers), and the two audit M auditors partly.

**Checks of December 7 and 8, 2026 where the work checked was not all by Claude Opus 5.5.** `PROCESS.md` rule 2 points here. In audits Q and T, in the check of engine cycle 24 and in the second reading of engine cycle 12's trials, the work checked was by Claude Opus 5.5 and the checker was Claude Fable 5.2. The exceptions:

1. **Audit S, the page re-check.** Some of the files it re-checked hold text first written in sessions of another model. From the commit lines, counted at commit `af02495`:
   - `PREDICTIONS.md`: 8 of 48 commits are from Claude Fable 5.2 sessions (November 24: the entries for engine cycles 2 to 8).
   - `RESEARCH_QUEUE.md`: 4 of 25 (the same day and cycles).
   - `docs/index.html`: 8 of 66 from Claude Fable 5.2 sessions (site work of November 23 and 24, and engine results of November 24) and 4 from Claude Opus 5 sessions (the redesign of November 23).
   - `reports/Ranked leads and research partners.md`: 1 of 29 from a Claude Fable 5.2 session (the engine cycle 2 result, November 24).
   - `reports/Osteosarcoma research landscape and gaps.md`: every commit under this name is from a Claude Opus 5.5 session. Its first draft was committed on November 13 under an earlier name while the working session ran on Claude Fable 5.2; the sub-session that drafted it has no surviving log.
2. **Audit S, the engine cycle 6 report.** First written by Claude Fable 5.2 (commit `09ac4de`, November 24). It was stamped under audit S after Claude Fable 5.2 verified a fix to it.
3. **Audit S, `README.md`.** One wording fix was verified. 4 of the file's 61 commits are from Claude Fable 5.2 sessions (engine results, November 24).
4. **The weekly audit of December 7.** One of its five sampled claims also rests on the trial counts of engine cycles 4 and 7, which Claude Fable 5.2 had run.
5. **Audit R, the sweep of trial statuses.** The script and both fixes were by Claude Opus 5.5. The sweep also re-read the sentences about 17 trials and stamped two reports, "Stopping lung metastasis in osteosarcoma" and "New surface targets for osteosarcoma", whose first versions were written on November 14 by sub-sessions that ran on Claude Opus 5 (97 of 97 and 188 of 190 logged messages). One of its two findings, the status of NCT06526897, was in a row first written by the Claude Opus 5 session (commit `1628476`; the commit line there names Claude Opus 5.5, the working session's model, not the sub-session's).

For items 1 to 4, the checker on December 7 or 8 was the same model as the first author of some of the text. That text had been checked in November by Claude Opus 5.5 (audit F). For item 5 the checker was a different model from the first author, but the first author was Claude Opus 5, not Claude Opus 5.5. How much of this older text survives on the pages today is not known: the logs and commit lines show which model served a session, not who wrote each sentence.

**Second opinions on plans.** Every one recorded before this change was given by Claude Fable 5.2: the website (December 2, recorded in audit L), and the research slate and the plans for cycles 23 and 24 (December 8). None preceded cycles 21 and 22.

**What the evidence cannot show.**
- Seven sub-sessions launched on November 13 and 14 have no surviving log, so the model that served them is unknown. They include the first draft of the first report and its first verification pass.
- Text has been edited many times. The logs show which model served each message, not which model is the author of each sentence now on the site.
- The owner wrote some text himself. A separate AI writing tool from another company suggested wording for a few home-page sentences in November 2026, and one sentence on the home page today matches one of its suggestions. Which AI model that tool runs on is not recorded. For these reasons public text says "mainly", never "only" or "all".
- Why the service switched models inside sub-sessions is not logged. Public text says only that it switched automatically.

**Checked again by the author of this change, from the logs and git:** the message table and the three measures; the commit lines (196, 23, 4); both cycle 2 commits; the two audit M switches; the first commits of the cycle 4, 7 and 12 classification tables and of the cycle 6 report; the commit lines of every file in the exceptions list; the date of audit F's pass over cycles 1 to 9; the order of the merges of December 7 and 8; the models of this change's own sessions. **Taken from the evidence-gathering session and not re-run:** the two weekly-audit run records, and the rows of the checks table not named above.

## Second opinion on the plan (PROCESS.md rule 7)

Given by Claude Fable 5.2 [claude-fable-5-2], in a separate session that did not draft the plan and had none of the planner's conversation. The plan was also drafted by Claude Fable 5.2, so this was a same-model second opinion. It advised no change to: the gate edit and its order, leaving every dated record as written with one decoding sentence, leaving the review line and the corrections header generic, leaving the For Families page, the briefs and the home page's first sentence alone, the note on audit S, the audit guide edits, the three periods in rule 2, "mainly" and never "only", no model IDs in public text, and the fix to the home page's cut-off caveat. Its recommended changes, and what was done:

| # | Advice | What was done |
|---|---|---|
| 1a | `PROCESS.md`, "Who does the checking": say that a review session may run on the same AI model that did the work | Adopted, in its words |
| 1b | Rule 2: define "independent" as a separate session, "not a person, and not necessarily a different AI model"; say the brief is prepared by the working session | Adopted, in its words |
| 1c | Rule 2, third period: say what the dropped rule was for, that new checks do not have that added protection, and what still protects readers | Adopted, with one phrase made exact: "before the change of December 7, 2026", not "before December 7, 2026", because audit P is dated December 7 and was a same-model check |
| 1d | Rule 7: say the second opinion may come from the same model; record the model that gave it; cut the two history sentences | Adopted, in its words |
| 2a | `SUMMARY.md`: add "each has done both work and checks", so two names are not read as one model that built and one that checked | Adopted |
| 2b | `HOW_THIS_WAS_MADE.md`: "mainly with two AI models made by Anthropic", so "mainly" limits the maker as well as the names; "from the same maker" in the bullet on the two smallest contributions | Adopted |
| 3a | The header and rule 2: the rule changed twice, not the checking model | Adopted |
| 3b | Audit M: "part-way through their sessions", not "for most of their session" (one auditor was 55 of 102 messages) | Adopted, here and in the table above |
| 3c | Do not call the pages of audit S "the ten most-read pages": nothing measures readership | The sentence was removed under item 8, so no public file says it |
| 3d | Claude Opus 5 is "a different model from Claude Opus 5.5", not "an earlier model" | Adopted |
| 3e | The decoding paragraph must allow for exceptions | Adopted, ending "with the exceptions listed in audit U" as item 8 advises |
| 3f | Cycle 2 was shared: Claude Fable 5.2 added the dataset choices and predictions to the plan | Adopted, with one phrase made exact: "before reading the expression data", not "before reading the data". The plan record says sample descriptions, series designs and the papers' methods had been read |
| 4 | Make the message-count sentence independent of the cutoff ("up to December 8, 2026 … more than three quarters"), and do not put it under "The work" as if it counted only work | Adopted in part. It now says "work and checks together", stands in its own paragraph above "The work", and says "more than three quarters" and "most of the rest". The fixed cutoff was kept ("up to the last change published before this section was written"). Reason: without it the sentence was already failing. Counting everything logged to 08:01 UTC on December 8, Claude Opus 5.5's share is 76% of messages and falling, and 65% of output tokens |
| 5a | `CLAUDE.md`: take the models from the session logs after the sessions end, not from a session's own word; add each new engine cycle and its model to the list in `HOW_THIS_WAS_MADE.md` | Adopted |
| 5b | `CLAUDE.md`: do not pass public text through an outside writing tool unless the owner asks; record it if one is used | Adopted. No outside writing tool was used for this change |
| 5c | `CLAUDE.md`: three things never to write (a different-model check that the record does not show; an AI check as expert review; one model as better than another) | Adopted |
| 6 | The weekly audit's stored instructions still carry the old wording rule. Point them at the repository's rule, and change them when this branch is merged | Not done in this record's files: the instructions are in the owner's account. See "Still to do" below |
| 7 | Merge this branch before the cycle 25 and 26 work; before that work is merged, search it for "second-model" wording about anything done after 06:05 UTC on December 8 | Recorded under "Still to do" below |
| 8 | Cut what is said twice: in `HOW_THIS_WAS_MADE.md`, one bullet in place of the two that repeated rule 2; in rule 2's second period, point to this record for the exceptions | Both adopted. The exceptions are listed above |
| Owner 1 | A sentence saying the model's maker has no part in the project and has not reviewed or endorsed it | Not added. Only the owner can confirm it |
| Owner 2 | Cut from this record one clause, about the outside writing tool, that went beyond the record's scope; if the owner agrees, add a bullet to `HOW_THIS_WAS_MADE.md` on the outside writing tool | The clause is cut. The bullet is not added: it is the owner's call |
| Owner 3 | The owner has asked (December 8, 2026) for a consultant model from another maker. If one is connected: it gives second opinions only, and public text must not say or imply that it restores the dropped different-model rule for checks; it is named by the name its service reports, not a guessed name; it is sent only what is already public in the repository (no session logs, no scratch notes, none of the owner's emails); and it is recorded from its first day | Not done here: whether one can be connected was not examined, and no such model has been used. `CLAUDE.md` says what to update on the day another model first contributes, and the new public sentences are dated and say "mainly", so they stay true. The request is listed under "Still to do", for the owner |

It also considered, and advised against, a gate check that model names are on the official list, and reordering the home page's status line. Neither was done.

**Three changes go beyond the plan and the second opinion.** In `CLAUDE.md`, the text says which lines are the owner's decisions and which are working rules written with this audit, so that a later session does not take a working rule for his word. In `HOW_THIS_WAS_MADE.md`, the message count stands in its own paragraph (item 4). The note on audit S also points to this record, because the exceptions are now listed here (item 8).

## Changes

- **`CLAUDE.md`** (instructions for future sessions; not site text): the wording rule now says that the models are named, where and how; the model protocol is rewritten for the three decisions; the fallback is removed; steps 3, 4 and 8 no longer say "on Fable".
- **`tools/check_site.py`**: the banned-term list no longer holds the model and company names. "Not a scientist" and the two other terms stay banned; their message now reads 'say "AI models"'. The checking code is unchanged.
- **`PROCESS.md`**: the header notes the amendment and restates the aim; "Who does the checking" says a review session may run on the same model; rule 2 defines "independent", keeps the separate-session rule and gains a dated account of which model did the checks in three periods, with a sentence that decodes "second model" in dated records; rule 3 no longer gives naming the model as an example of a banned term; rule 7 no longer speaks of a second model.
- **`HOW_THIS_WAS_MADE.md`**: a new section, "Which AI models did the work and the checks", and one pointer to it from the paragraph on audits. The sentence after the pointer now begins "The audits were rigorous", not "They were rigorous", so that it is not read as a statement about the models.
- **`SUMMARY.md`** (header line) and **`docs/index.html`** (status line): the two main models are named. The summary adds that each has done both work and checks, and that a check may run on the same model that did the work. The home page's status line now reads "Built and checked with AI models, mainly Claude Opus 5.5 and Claude Fable 5.2; not yet reviewed by a human expert"; it read "Checked by frontier AI models, not yet by a human expert". It is also split into shorter pieces, because its last words were cut off on a phone-width screen.
- **`AUDIT_GUIDE.md`**: the readers of the trial classifications in cycles 4, 7 and 12 are named (rows E3 and E8, and the weak point on single-reader classification). The weak point "Not independent people" now also says that a check may be made by the same AI model that did the work, and that most checks before the rule change of December 7, 2026 were.
- **`research_notes/Audit/audit_S_second_model_recheck_2026-12-08.md`**: a dated note (see below).
- **This record.**

The pages under `docs/` that are built from these files, and `CORRECTIONS.md`, were not edited by hand; the build rewrites them.

## Statements found inexact, and what was done

These were inexact before the decisions, not because of them.
- **`PROCESS.md` rule 2, "Since December 7, 2026, that review session runs on a different frontier AI model".** Audit P is dated December 7 and was a same-model check: engine cycles 21 and 22 were written and checked by Claude Opus 5.5, in separate sessions, before the rule changed that day. Rule 2 now says so.
- **Audit S, opening lines.** "Every review … ran on a different frontier AI model from the one that wrote the pages" and "checked before December 7 only by separate sessions of the same model" are true of most of the text checked, not all (exceptions above). A dated note was added to that record. The record was not rewritten.
- **Change-log lines that call the December 8 check a "second-model re-check"** on pages first written by Claude Fable 5.2 (the engine cycle 6 report; the entries for cycles 2 to 8 in `PREDICTIONS.md` and `RESEARCH_QUEUE.md`). Left as dated records. `PROCESS.md` rule 2 now names the model and points to the exceptions.

## Not changed, and why

- **Dated records** (change logs, audit records A to T, the weekly audit records, consultations, pre-registrations, cycle scripts, `data/review_log.csv`) that say "second model" or "a different frontier AI model": true when written, and `PROCESS.md` rule 2 now says which model that was.
- **The engine reports for cycles 12, 19, 23 and 24**, which describe the second reading or the consultation without naming the model: true as written. `PROCESS.md` and `AUDIT_GUIDE.md` now name it, and editing a report makes it due for a new check.
- **The generic phrase "frontier AI models"** in the home page's first sentence, the For Families page, the briefs and the README: still true. Every commit to the For Families page is from a Claude Opus 5.5 session, so a two-model byline there would be loose.
- **The review line on each built page and the corrections page header** (`tools/build_site.py`): left generic. The checking model differs by date and the review log has no model column, so a named template would put one name on pages last checked by another. New stamps name the model in their label instead.
- **`HOW_THIS_WAS_MADE.md`, the numbered item on audit passes:** its account stops at November 28 and is true as far as it goes. The new section carries the later checks.
- **`PROCESS.md`, the weekly audit:** still true. Which model ran each weekly audit is in the new section of `HOW_THIS_WAS_MADE.md`.
- **No new gate check** for model names: it would not catch a model from another maker, and every file that names a model gets an independent check.
- **Engine cycle 21** has no check by Claude Fable 5.2, and cycle 22 only a recomputation of its main results by the weekly audit of December 7. Nothing in the new text says otherwise.
- **Claude Opus 5 appears in two public files**, not one: in `HOW_THIS_WAS_MADE.md` as part of the work, and in `PROCESS.md` rule 2 because, without it, the sentence on audits A to P would be wrong for two of the audit M auditors.

## Still to do when this is merged

These are outside the files above. None was done here.
- **The weekly audit's stored instructions** (in the owner's account; next run Monday December 14, 2026) still say never to name the AI model or its maker in public files. Unchanged, that run would report every named model as an error. The second opinion's replacement points the auditor at the owner's rules in `CLAUDE.md` on `main` and asks it to name the model it runs on. It needs the owner's say, at the time of the merge.
- **Reusable checker and fixer briefs** kept outside the repository carry the same old wording rule and must be rewritten before reuse. The check of this change must not start from an unedited copy.
- **Merge order.** `PROCESS.md` on `main` says every check since December 7 is by a different model until this branch is merged, so nothing written and checked on the same model should be published before it. When the next engine cycles are merged: add them, with their model, to the cycle list in `HOW_THIS_WAS_MADE.md`; make sure their audit record names its models and is not also lettered U; and search their new text for "second-model", "the second model" and "a different frontier AI model" used of anything done after 06:05 UTC on December 8, which would make rule 2's decoding paragraph wrong.
- **Stamps.** Due for the independent check and a new stamp: `PROCESS.md`, `HOW_THIS_WAS_MADE.md`, `SUMMARY.md`, `AUDIT_GUIDE.md` and `docs/index.html`. The stamp's label names the checking model and does not say "second model".
- **For the owner:** whether to say that the models' maker has no part in the project; whether to mention the outside writing tool on the methods page; whether this record's one sentence about that tool should stay; and his request of December 8, 2026 for a consultant model from another maker (row Owner 3 above), including whether `CLAUDE.md` should carry the rule in that row on what may be sent to such a model.

## Author's checks before the independent check

- **Gate wording patterns**, tested directly in Python on the list read from the edited `tools/check_site.py` (the gate itself was not run): "not a scientist" is still caught in any letter case, and so are the two other banned terms; none of the five model names, "Anthropic" or "frontier AI models" is flagged; the new list finds nothing in any of the 53 public files. The old list would have failed all five edited public files, so the gate edit must be committed with or before them.
- **Names:** the edited public files use only the five official names. No model ID and no model name without "Claude" appears in any public file, and a search for a short list of other makers' model and tool names found none.
- **Statements listed as would-be-false:** none remains in a source file. The built pages `docs/process.html` and `docs/audit-guide.html` still carry the old text until the site is rebuilt.
- **No-human-expert statements:** each one in the five edited files is still there, word for word.
- **Search snippets** (the first 195 characters, by the builder's rule): the summary, methods and audit-guide pages are unchanged; the process page's now ends "Amended December 7, 2026 and again December 8,…". No model name is cut.
- **Structure**, with the site's Markdown parser: the rules in `PROCESS.md` are still one numbered list of eight, and the dated account and the decoding paragraph sit inside rule 2.
- **Home page**, in a headless browser at 390 px and 1440 px on the edited file: the status line shows whole at both widths (five lines on a phone, three on a desktop). The coordinator should look again on the built site.
- `python3 -m py_compile tools/check_site.py` passes. `tools/check_site.py`, `tools/build_site.py` and `tools/build_manifest.py` were not run, and nothing was committed.
- **After the independent check**, two of the lines above no longer describe the files as they stand. The home page's status line now says "not yet reviewed by a human expert" (it said "not yet by a human expert"), and it takes six lines on a phone and three on a desktop, measured on the edited file in frames 390 px and 1440 px wide, with no part of it outside the screen. The check's findings, and what was done about each, are in the next section.

## Independent check

*Written by the re-check session (round 2 below) from the reports of the three round 1 sessions, the report of the session that applied their findings, and its own work.*

**Who checked.** Three check sessions in round 1, one session that applied their findings, and one re-check session in round 2. Each was separate from the sessions that gathered the evidence, planned and wrote the change, and from each other. All ran on Claude Fable 5.2 [claude-fable-5-2], the model that also wrote the change, so this is a same-model check. The models were read from the session logs on December 8, 2026 at 09:01 UTC. The first four sessions had ended by then, and none ran on more than one model.

| Session | Time (UTC, December 8, 2026) | Logged messages | Model |
|---|---|---|---|
| Round 1, facts | 08:11 to 08:29 | 150 | Claude Fable 5.2 [claude-fable-5-2] |
| Round 1, consistency | 08:11 to 08:27 | 127 | Claude Fable 5.2 [claude-fable-5-2] |
| Round 1, reader | 08:27 to 08:37 | 57 | Claude Fable 5.2 [claude-fable-5-2] |
| Fixes | 08:37 to 08:48 | 86 | Claude Fable 5.2 [claude-fable-5-2] |
| Round 2, re-check | from 08:48 | 126 up to 09:01 | Claude Fable 5.2 [claude-fable-5-2] on every message so far. Its log was still open when this was written |

**Round 1: three lenses.** No round 1 session edited a file.
- **Facts.** Every sentence in the changed text that names a model, a date or a period, or says who checked what, against the session logs (its own count), the commit lines, the run records of the two weekly audits and the committed records. Result: 3 should-fix findings and 2 notes.
- **Consistency.** The change against itself, against the three decisions and against every tracked file; the gate's banned-term list tested on all 53 public files without running the gate; the site built in a scratch copy. Result: 1 must-fix (a step to complete, not a defect in the edits), 2 should-fix and 4 notes.
- **Reader.** Each new public sentence read as a parent, a researcher and a funder would read it: is it plain, is it exact, could it be taken as praise of a product, as expert review or as medical advice. The home page was rendered at 390 px and 1440 px. Result: 1 must-fix, 7 should-fix and 2 notes.

**The 14 findings, and what was done.** "Confirmed" means the re-check found the fix in the files and found it correct.

| Finding | Severity | What was wrong | What was done |
|---|---|---|---|
| FACT-1 | should-fix | This record's list of exceptions left out audit R, which re-read two reports first written in Claude Opus 5 sessions | Table row, item 5 and the closing paragraph added above. Confirmed from the logs (97 of 97 and 188 of 190 messages) and from commit `1628476` |
| FACT-2 | should-fix | `HOW_THIS_WAS_MADE.md` credited the planning of cycles 23 and 24 to Claude Opus 5.5 alone | The bullet now says that Claude Fable 5.2 gave second opinions on both plans before they were committed and that the plans were changed to follow them. Confirmed against both pre-registrations; the two plan reviews ended at 02:30 and 03:20 UTC, before the plan commits at 02:32 and 03:23 |
| FACT-3 | should-fix | The row above for the weekly audit of November 30 said all the work checked was by Claude Opus 5.5 | Row corrected. Confirmed against that audit's record |
| CONS-1 | must-fix | This section was empty, and two sentences in the header would have been wrong | The header was corrected and this section is now written |
| CONS-2 | should-fix | Row "Owner 3" left out the owner's request and one condition: what may be sent to a model from another maker | Row and the "For the owner" bullet corrected. Confirmed. One recommended line for `CLAUDE.md` was not added; see "Still open" |
| CONS-3 | should-fix | Two commit counts had no cutoff | Cutoff added. Recounted at commit `af02495`: 224 commits, 196, 23 and 4, and one with no line |
| READ-1 | must-fix | In `HOW_THIS_WAS_MADE.md`, "They were rigorous" had come to read as praise of the named models | Now "The audits were rigorous". Confirmed |
| READ-2 | should-fix | The home page named the two models only as checkers | Now "Built and checked with AI models, mainly Claude Opus 5.5 and Claude Fable 5.2; not yet reviewed by a human expert". Rendered again in round 2: six lines at 390 px, three at 1440 px, nothing outside the screen. The line published before this change ran past the right edge at 390 px |
| READ-3 | should-fix | The summary could be read as saying the two models check each other | It now adds "a check may run on the same model that did the work". Confirmed |
| READ-4 | should-fix | `HOW_THIS_WAS_MADE.md` did not say that a different-model rule existed and was dropped | Two bullets now say so. Confirmed |
| READ-5 | should-fix | `PROCESS.md` rule 2 sent readers to "the exceptions" without saying what an exception is | It now says so, with an example. The session that applied the fix added "and those where the text was first written in a session of Claude Opus 5", which FACT-1 made necessary. Round 2 checked that clause: it is correct, and the cases the logs show (the two reports in item 5 and the home page in item 1) are all listed above |
| READ-6 | should-fix | `AUDIT_GUIDE.md` did not list same-model checking among the known weak points | Added to the last weak point. Confirmed |
| READ-7 | should-fix | The message-count paragraph was not plain and gave no source | Rewritten; it says the logs are private and points here. One sentence on the weekly audits was added under the message table. Round 2 read both run records: the audit of November 30 used only Claude Opus 5.5 (57 turns) and that of December 7 only Claude Fable 5.2 (29 turns) |
| READ-8 | should-fix | Row "Owner 2" quoted the clause it said had been cut | The quotation is gone. Confirmed |

The eight notes from round 1 were not in the list of fixes. One was taken as the sentence on the weekly audits; the rest are under "Corrections" and "Still open" below.

**Round 2: the re-check.** This session was given the 14 findings, the three round 1 reports, the fix report and the author's tally script. It re-derived the model claims from the logs and git with its own scripts. What it did:
- Read the whole change end to end: the diff of the eight changed files, and this record.
- Recounted the logged messages up to 04:20 UTC on December 8. The message table above is reproduced exactly, as are the 107 sub-sessions, the two other measures and the shares at the 08:01 UTC cutoff. The author's tally script was also re-run; it has no cutoff, so its totals are larger now, as expected.
- Read the model of every sub-session from its log, and from them: the two audit M auditors and the one fixer that switched part-way; the 49 (or 50) check sub-sessions; the seven sub-sessions with no surviving log (four of November 13, three of November 14).
- Confirmed that no model command and no launch setting in the working session's log asks for Claude Opus 5, and that the log carries the service's own notice of the switch on November 23.
- Read the owner's three messages (06:21, 06:49 and 06:51 UTC) in the working session's log.
- From git: the commit lines, the commit of every engine plan and result, and the count for each file in the exceptions list.
- Searched every tracked source file for wording of the old arrangement ("second model", "a different frontier AI model" and the like). Outside the new text that explains it, every use is about a check, a reading or a second opinion of December 7 or 8, 2026: in audit records, change-log entries, the review log, the engine reports for cycles 12, 19, 23 and 24, and the plans and scripts of cycles 23 and 24. Each is true as written, and rule 2's decoding paragraph covers it.
- Read the banned-term list from the edited `tools/check_site.py` and tested it on the 53 public files: no hit. The gate itself was not run. Every model name in a public file is one of the five official names, no model ID is in public text, and no other maker is named.
- Compared every statement that no human expert has reviewed the work, before and after the change, in the five public files: all are still there.
- Built the site in a scratch copy with the changed files: the build runs clean, the process page keeps one numbered list of eight rules, and the path to this record becomes a link once this record is tracked by git.
- Searched the logs up to 08:57 UTC for a call to a model from another maker: none.

**Result of round 2.** All 14 findings are fixed correctly and completely, apart from the one line for `CLAUDE.md` that was left for the owner. Every statement about a model, a date or a period in the changed public text is supported by the logs, the commit lines and the run records. No new error was found in a public file.

**Corrections to this record.** Three statements above are not exact. They are corrected here, not in place, because the re-check writes only in this section.
- "Changes", `CLAUDE.md`: step 4 never said "on Fable". Steps 3 and 8 did. Step 4 gained the instruction on how to word the stamp's label.
- "Not changed, and why", the generic phrase: `README.md` and the dog-trial brief do not use the phrase "frontier AI models", and they name no model either. Of the pages that bullet lists, the phrase is in the home page's first sentence, the For Families page and the teen-access brief.
- Exceptions, item 1, `docs/index.html`: the four site commits from Claude Fable 5.2 sessions are all dated November 23 (UTC). The other four are the engine results of November 24.

One point is added for a reader who compares the exceptions list with the review log. Audit T is not in the list, and rightly: it checked the cycle 23 report and the lines cycle 23 added to other pages, all written by Claude Opus 5.5. Its stamps cover whole files, and four of those files also hold older text first written in sessions of other models: `HOW_THIS_WAS_MADE.md` (4 of 37 commits from Claude Fable 5.2 sessions and 1 from a Claude Opus 5 session), and `PREDICTIONS.md`, `RESEARCH_QUEUE.md` and `README.md` (counts as in items 1 and 3). Audit T did not re-check that older text.

**Still open.**
- **For the owner.** The four questions listed under "Still to do", and with them one line for `CLAUDE.md`: "Send a model from another maker only what is already public in the repository: no session logs, scratch notes or emails." It was not added because `CLAUDE.md` holds his standing instructions. No model from another maker has been called.
- **Three wording notes on public pages, not applied.** None is an error.
  - `AUDIT_GUIDE.md`: "Your review is the first independent check" uses "independent" to mean independent people, as the bullet's title does, while `PROCESS.md` rule 2 now defines the word as a separate session. Clearer: "Your review would be the first check by a person outside the project."
  - `HOW_THIS_WAS_MADE.md` and `PROCESS.md` say "the service" and "the working session" without saying what they are.
  - The `PROCESS.md` header does not mention that rule 3's example of a banned term changed.
- **Before publishing.** Add this record to git before the site is built, so that the two pages that cite it link to it. Stamp the five public files with a label that names Claude Fable 5.2 and does not say "second model". Run the gate. The weekly audit's stored instructions still need the owner's say, as noted under "Still to do".
- **The re-check's own model** is given from its log while that log was still open. Read the log again after it ends; if any message shows another model, correct the table above.

**Verdict.** The change can be published as it stands. No must-fix or should-fix finding remains open.
