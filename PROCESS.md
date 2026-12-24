# How work is checked before it is published

*The rules every change to For John follows. Adopted November 28, 2026, after independent checks in one week each found errors in published work. Amended December 7, 2026 and again December 8, 2026 (the rule on which AI model does the checks: rules 2 and 7), and December 23, 2026 (which AI models may be used: rule 2). The aim: nothing reaches a family, researcher or funder until a separate review session that did not write it has checked it.*

**Who does the checking.** The reviews described here are run by separate frontier-AI review sessions, not by people. A review session may run on the same AI model that did the work (rule 2). No human expert has yet reviewed this work; clinician and researcher review is being sought.

## The rules

1. **Plan before data.** Every new test is written down, with the result that would count against it, and committed to git before its analysis is run (`research_notes/Engine/cycle-NN-*/PREREGISTRATION.md`). Any data downloaded or read before the plan is disclosed in the report. Changes after that are listed under "Deviations".
2. **Independent check before publishing.** Every new or changed public file is checked by a separate frontier-AI review session that did not write it. In this project "independent" means that separate session: not a person, and not necessarily a different AI model. The reviewer does not share the author's session: it starts from a written brief prepared by the working session and from the repository, and reads the file, its data and its sources fresh. It may read the project's working notes. The rule on which AI model does the checks has changed three times; the dated account is below. The reviewer checks:
   - every number against the data;
   - every claim against its source;
   - every sentence for overstatement.

   The full review is saved in `research_notes/Audit/`. Its findings are fixed or answered, and the fixes themselves are checked. Only then is the file stamped as checked: `python3 tools/check_site.py --record "<check>" <audit record> <file>...` stores a fingerprint of the exact content reviewed in `data/review_log.csv`. Any later change to the file, however small, makes it due again.

   **Which AI model does the checks.** All the models named here are AI models made by Anthropic.
   - **Before the change of December 7, 2026 (audits A to P).** No rule said which model must do the checks. The independent checks recorded in audits A to P (November 14 to December 7, 2026) ran in separate sessions of Claude Opus 5.5, the model that had also done most of the work. In one of them, audit M, the service switched two of the six auditors to Claude Opus 5 part-way through their sessions. Some of the work checked was another model's: engine cycles 2 to 8, run and written up by Claude Fable 5.2, were checked on November 27, 2026 by Claude Opus 5.5. Audit P is dated December 7 but came before the change: engine cycles 21 and 22 were written by Claude Opus 5.5 and checked by separate sessions of Claude Opus 5.5.
   - **December 7 to 8, 2026 (audits Q to T).** The rule was that the checker must be a different model from the one that did the work. On December 7, 2026, after engine cycles 21 and 22 had been published, Claude Fable 5.2 became the model for independent checks and for second opinions on plans. The checks recorded in audits Q, R, S and T (December 7 and 8, 2026) all ran on Claude Fable 5.2, in sessions separate from the ones that did the work. Most of the work they checked was by Claude Opus 5.5. Some was not: parts of some of the files checked had first been written by Claude Fable 5.2 (for example, the entries for engine cycles 2 to 8 in the predictions log), so for that text the checker was the same model as the first author. These cases, and those where the text was first written in a session of Claude Opus 5, are listed in `research_notes/Audit/audit_U_model_names_2026-12-08.md`.
   - **From December 8, 2026 (after audit T).** The owner dropped the different-model rule. Work and checks may each run on Claude Opus 5.5 or Claude Fable 5.2. On December 8, 2026 the owner first set new work and its checks to run on Claude Fable 5.2, then switched the working session back to Claude Opus 5.5; engine cycles 25 and 26 were planned on Claude Fable 5.2 (the last changes to the cycle 25 plan, worded by its Claude Fable 5.2 re-check, were applied on Claude Opus 5.5 when the plans were committed), and run, written up and first checked on Claude Opus 5.5 (the models for each cycle are listed in `HOW_THIS_WAS_MADE.md`). The dropped rule had been adopted so that a check would be less likely to share the author's blind spots. New checks do not have that added protection: like most checks before the change of December 7, 2026, they can be made by the same model that did the work. What has not changed: every check runs in a separate session, as described above; every new test is written down and committed before its analysis is run (rule 1); and corrections are logged in the open (rule 4). Each audit record from audit U on names the model that did the work and the model that did the check.
   - **From December 23, 2026 (audit Z).** The owner made the rule neutral between makers: work and checks run on frontier AI models chosen for capability, and a model from any maker may do either. A model from a maker other than Anthropic works only from a clean copy of the public repository, never from the project's working folder, and is named in `HOW_THIS_WAS_MADE.md` from its first contribution; none is listed there so far. This does not bring back the different-model rule: a check may still be made by the same model that did the work, always in a separate session.

   Where a page or record dated December 7 or 8, 2026 says that a check, a reading or a second opinion was done by "the second model", "a second frontier AI model" or "a different frontier AI model", or calls it "second-model", that model is Claude Fable 5.2. The model it is set against is Claude Opus 5.5, which had done the work being checked, with the exceptions listed in audit U.
3. **The gate must pass.** `python3 tools/check_site.py` is run by hand before every push, and runs automatically on GitHub after every push to the published branch (`main`), on every pull request into it, and once a week. It fails if:
   - a public file's content differs from the content last stamped as independently checked. Files whose last check is dated before November 27, 2026, before fingerprints were recorded, count as "legacy" if they were not committed after the day of that check. Edits made on the check day itself cannot be detected, so the weekly audit re-checks legacy files, oldest first;
   - an internal website link or a link to a repository file is broken. External links, links inside the Markdown files and links built by the explorer's JavaScript are not checked;
   - a page built by `tools/build_site.py` is out of date with its Markdown source, or the build fails. The gate re-runs the build, so it can rewrite pages under `docs/`;
   - the predictions scorecard does not add up;
   - a commit cited in a report, pre-registration or public Markdown file (written as the word "commit" followed by a commit ID in code formatting, or as a 7–40 character commit ID in code formatting containing at least one letter and one digit) does not exist;
   - an engine plan was committed after its analysis script. Data opened before the plan cannot be detected this way;
   - public text uses a banned term (the list is `BANNED` in `tools/check_site.py`).

   The gate cannot judge whether a sentence is true or reads as medical advice. Only the reviews do that.
4. **Fix, log, re-check.** A correction is made in the source file and noted in that file's change log with the date and reason. If the correction changes a number or a claim, the file is checked again.
5. **Periodic audits.**
   - **Weekly:** a scheduled frontier-AI review session runs on Mondays. It is set up in the owner's account, not in this repository. It reviews every public file the gate reports as due, the three oldest "legacy" files, and five older claims chosen at random and checked from scratch. It also runs `python3 tools/check_trials.py`, which looks up the live registry status of every trial named in the text of a public page (the explorer's data file is not scanned) and lists any whose status has changed since the last recorded snapshot, so that those pages are re-read. It saves its record on a separate branch and never edits public files.
   - **Before every frozen release:** a full independent audit of every public file, split among separate reviewers, with all findings fixed before the release is tagged.
6. **Family-facing text gets the most care.**
   - The For Families page and the briefs give no medical advice.
   - They carry no statistics a family could misread as a personal prognosis.
   - They say where each fact comes from.
   - Clinician review is sought before wider outreach.
7. **A second opinion at decision points.** Before a new research cycle is planned, or a major change to the site is made, the plan is reviewed by a separate AI session that did not draft it, which says what it would do differently. That session may run on the same AI model as the one that drafted the plan. Its advice, what was done about it and, since the amendment of December 8, 2026, the model that gave it are recorded with the plan: for a research cycle, in or beside its pre-registration; for a site change, in its audit record in `research_notes/Audit/`.
8. **When in doubt, say less.** If a claim cannot be checked, it is labelled "unverified" or removed.

## What a public file is

**The list:**
- every file under `reports/` and `briefs/`;
- `FAMILIES.md`, `SUMMARY.md`, `REPORTS.md`, `README.md`, `HOW_THIS_WAS_MADE.md`, `AUDIT_GUIDE.md`, `PREDICTIONS.md`, `RESEARCH_QUEUE.md` and this file;
- `docs/index.html`, `docs/explorer.html` and `docs/osteobites.html` (added December 9, 2026).
- The one-page PDF of the teen-access brief (`docs/briefs/For-John-brief-trial-access-for-teenagers.pdf`) is re-exported and compared with the brief's Markdown whenever the brief changes; the gate does not check it.

**How the website is made from them:**
- Most pages under `docs/` are built from the Markdown files by `tools/build_site.py`.
- `docs/index.html`, `docs/explorer.html` and `docs/osteobites.html` are maintained by hand.
- The OsteoBites search data, `docs/data/osteobites.json`, is built by `tools/osteobites_build.py` from the transcript folder kept off the repository, with the spelling fixes in `data/osteobites_corrections.tsv`.
- The explorer's data, `docs/data/explorer.json`, is built by `tools/build_explorer_data.py`. It was built on November 22, 2026, with its survival field names corrected by hand on November 28; the page says it covers what the project had gathered by November 22.

## Running the gate

```bash
python3 tools/check_site.py
```

```bash
python3 tools/check_site.py --list
```

The first runs every check. The second lists each public file as ok, legacy or due, with the date it was last independently checked.
