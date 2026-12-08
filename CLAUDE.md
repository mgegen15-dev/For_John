# Working on For John

For John is a public osteosarcoma research project and website (`docs/`, built by `tools/build_site.py`, published by GitHub Pages from `main`). It is read by families of patients, researchers and funders. Read `PROCESS.md` before changing anything public.

## The owner's rules

- Never tell families anything wrong. A wrong claim is worse than none. When in doubt, say less.
- No medical advice in family-facing text.
- Public text says "frontier AI models". It never names a specific AI model or company, and never says the author is "not a scientist". (This file is tooling, not site text, so it names models below.)
- Say "osteosarcoma took John", never "died".
- Researcher names stay out of public reports.
- Raw registry records with staff contact details, and per-patient tables, are not committed.
- Quality over quantity. No redundant suggestions or busywork.
- "Calendar" means the owner's Google Calendar.

## Model protocol (standard; set by the owner, December 7, 2026)

- **The work** (writing, analysis, fixes) runs on the session's default model.
- **Every independent check runs on Fable** (`model: "fable"` in the Agent tool). That covers verification passes, pre-publication reviews, deep audits and re-checks of fixes. The checker must be a different model from the one that did the work.
- **Fable as consultant at decision points.** Before planning a new research-engine cycle, or making a major change to the site, ask a Fable agent to review the plan and say what it would do differently. Record its advice, and what was done about it, with the plan (for a cycle, in the pre-registration or a note beside it; for a site change, in its audit record in `research_notes/Audit/`).
- **The weekly audit** (a scheduled task in the owner's account) runs on Fable.
- **Fallback.** If the session's default model is Fable, do the work on another model so that checker and author differ. If that is not possible, do not publish; tell the owner.

## How changes are made

1. Work on a branch, not on `main`.
2. Engine cycles: commit the pre-registration and the predictions before the analysis is run. The gate checks this order.
3. Check each changed public file independently, on Fable. Save the record in `research_notes/Audit/`, fix the findings, and re-check any fix that changes a number or a claim.
4. Stamp the checked files: `python3 tools/check_site.py --record "<check>" <audit record> <file>...`
5. Rebuild (`python3 tools/build_site.py`, and `python3 tools/build_manifest.py` if data changed). Commit, then run `python3 tools/check_site.py`, which must pass all checks. Note that the gate re-runs the build, so it can rewrite `CORRECTIONS.md` and pages under `docs/`; commit those too.
6. Merge to `main` and push. Confirm that the GitHub "Quality gate" run passes.
7. Look at layout changes at both desktop (1440 px) and phone (390 px) widths before publishing.
8. Trial statuses: `python3 tools/check_trials.py` lists trials named on public pages whose registry status changed since `data/trial_status_snapshot.csv`. Re-read and fix the pages for each CHANGED or NEW trial (checked on Fable), then run it with `--update` and commit the snapshot.
