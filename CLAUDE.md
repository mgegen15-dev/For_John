# Working on For John

For John is a public osteosarcoma research project and website (`docs/`, built by `tools/build_site.py`, published by GitHub Pages from `main`). It is read by families of patients, researchers and funders. Read `PROCESS.md` before changing anything public.

## The owner's rules

- Never tell families anything wrong. A wrong claim is worse than none. When in doubt, say less.
- No medical advice in family-facing text.
- Public text names the AI models (owner's decision, December 8, 2026; it replaces the earlier rule that public text never names a model or company). Working rules for doing that, from audit U:
  - Name them where the text describes how the work was made and checked: `PROCESS.md`, `HOW_THIS_WAS_MADE.md`, `AUDIT_GUIDE.md`, the header line of `SUMMARY.md` and the home page's status line. Other pages keep the generic "frontier AI models" unless the owner asks for more, because a byline can be wrong for a single page.
  - Use the official names exactly: Claude Opus 5.6, Claude Opus 5.5, Claude Fable 5.2, Claude Opus 5, Claude Opus 4.8, Claude Haiku 5.5, all AI models made by Anthropic. Name a model from another maker by the official name its service reports, with its maker. Model IDs such as `claude-fable-5-2` belong in audit records, not in public text.
  - Never write that only these models, or only one maker's models, did the work, and never present message counts as more than a rough guide.
  - Never write or imply that a check was made by a different model from the author unless its audit record shows that, that an AI check is an expert review, or that one model is better than another.
  - The evidence, and the wording it supports, are in `research_notes/Audit/audit_U_model_names_2026-12-08.md`.
- Public text never says the author is "not a scientist".
- Say "osteosarcoma took John", never "died".
- Researcher names stay out of public reports.
- Raw registry records with staff contact details, and per-patient tables, are not committed.
- Quality over quantity. No redundant suggestions or busywork.
- "Calendar" means the owner's Google Calendar.

## Model protocol (standard; set by the owner, December 8, 2026; it replaces the protocol of December 7, 2026; the rule on which models may be used changed December 23, 2026)

- **Which model.** The project uses frontier AI models chosen for capability, not for their maker: a model from any maker may do the work or the checks (owner's decision, December 2026; it replaces "work and checks may run on either Claude Opus 5.5 or Claude Fable 5.2"). Among Claude models, use Claude Opus 5.5 or newer, or Claude Fable 5.2; Claude Opus 5 and Claude Opus 4.8 do not qualify. A model from another maker qualifies when the owner has chosen it for the job. Which model does which job is not fixed: work runs on whichever qualifying model the owner has set for the session. Checks prefer Claude Fable 5.2 (`model: "fable"` in the Agent tool) when it is available; when it is not (for example at its usage limit), they run on the session's model, still in separate sessions, and the audit record says why (owner's decision, December 8, 2026). The rule that the checker must be a different model from the author is dropped, and so is the "do not publish" fallback that went with it. Using a model from another maker does not bring that rule back, and public text must not say or imply that it does.
- **A model from another maker works from public data only** (owner's decision, December 2026). "Another maker" means any maker other than Anthropic. Such a model works only from a clean clone of the public GitHub repository, never from the working folder, which holds uncommitted raw data and per-patient tables. Give it nothing that is not already public in the repository: no session logs, scratch notes or emails. Its written brief says only what to do and points to public files; anything it is to review is pushed to a public branch first.
- **Every independent check runs in a separate session** that has none of the author's context: not its conversation, its reasoning or its scratch notes. Start it with a written brief that says what to check and where the sources are, not what the answer should be. It redoes the work from the sources: numbers from the data, claims from what they cite. That covers verification passes, pre-publication reviews, deep audits and re-checks of fixes.
- **Every audit record names the models.** State the model that did the work and the model that did the check, by official name with the model ID in brackets, for example "Claude Fable 5.2 [claude-fable-5-2]". Take both from the session logs after the sessions end (the model recorded on each logged message; for a scheduled run, the run's session record), not from what was requested or from what a session says about itself: the service can switch models part-way, as it did in audit M. If a session ran on more than one model, say so. When an engine cycle is published, add it, with the model that planned, ran and wrote it up, to the cycle list in `HOW_THIS_WAS_MADE.md`.
- **Consultant at decision points.** Before planning a new research-engine cycle, or making a major change to the site, ask a separate session that did not draft the plan to review it and say what it would do differently. Record its advice, what was done about it, and the model that gave it, with the plan (for a cycle, in the pre-registration or a note beside it; for a site change, in its audit record in `research_notes/Audit/`).
- **The weekly audit** (a scheduled task in the owner's account) runs on Claude Fable 5.2.
- **Record every new model from its first contribution.** If a model not yet named in `HOW_THIS_WAS_MADE.md` contributes (as author, checker or consultant), name it there from the date it first contributes, with what it did and, for a model from another maker, who makes it. Then re-read every public sentence that says which models, or whose models, did the work. This includes outside writing tools: do not pass public text through one unless the owner asks for it, and if one is used, record it in the audit record and in `HOW_THIS_WAS_MADE.md`.

The owner decided which models may be used, the public-data condition, that every check runs in a separate session and that a model from another maker is recorded from its first contribution, and had already set the consultant rule and the weekly audit. The rest (how a check is briefed, what a record names, how a new model is recorded, who chooses a model from another maker and what it may be given beyond the public clone) are working rules written with audits U and Z to carry his decisions out; his word replaces them.

## How changes are made

1. Work on a branch, not on `main`.
2. Engine cycles: commit the pre-registration and the predictions before the analysis is run. The gate checks this order.
3. Check each changed public file independently, in a separate session (see the model protocol). Save the record in `research_notes/Audit/`, naming the model that did the work and the model that did the check. Fix the findings, and re-check any fix that changes a number or a claim.
4. Stamp the checked files: `python3 tools/check_site.py --record "<check>" <audit record> <file>...`. In `<check>`, name the checking model, for example `"independent AI review on Claude Fable 5.2 (audit U)"`. Do not write "second model": there is no second model now.
5. Rebuild (`python3 tools/build_site.py`, and `python3 tools/build_manifest.py` if data changed). Commit, then run `python3 tools/check_site.py`, which must pass all checks. Note that the gate re-runs the build, so it can rewrite `CORRECTIONS.md` and pages under `docs/`; commit those too.
6. Merge to `main` and push. Confirm that the GitHub "Quality gate" run passes.
7. Look at layout changes at both desktop (1440 px) and phone (390 px) widths before publishing.
8. Trial statuses: `python3 tools/check_trials.py` lists trials named on public pages whose registry status changed since `data/trial_status_snapshot.csv`. Re-read and fix the pages for each CHANGED or NEW trial (checked in a separate session), then run it with `--update` and commit the snapshot.
