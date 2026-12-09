# Audit W: usability fixes from the TheySaid test

*December 9, 2026, branch `usability-fixes`. Read-only checks except for this record.*

## Models (from the session logs)

| Stage | Model |
|---|---|
| Usability test | TheySaid AI testers (five simulated visitors; TheySaid's own models, not named by the service). They read the live site; they did not write or check any public text. |
| Fixes and their integration | Claude Opus 5.5 [claude-opus-5-5] (main session) |
| **Independent check** | **Claude Opus 5.5 [claude-opus-5-5]** (one separate session, 34 logged messages, all on this model) |
| Re-check of the fixes | Claude Opus 5.5 [claude-opus-5-5] (one separate session, 8 logged messages, all on this model) |

The checks were meant to run on Claude Fable 5.2, which the model protocol prefers for checks. It was at its usage limit until December 11, 2026, so they ran on the session's model, in separate sessions with written briefs and none of the author's context, as `CLAUDE.md` allows. This check therefore does not have the added protection of a different model.

## What changed and why

The TheySaid test of the live site (December 8–9, 2026; five AI testers; mean trust rating 4 of 5; no tester read anything as medical advice) raised six issues. Five changes were made:

1. **Home page, findings.** The label definitions moved from the end of the intro into a key above the findings (`<aside>` with a definition list), opening "None of them means a treatment is proven to help." Definitions unchanged. TheySaid's suggested wording ("Confirmed = proven by research") was not used: it is wrong.
2. **`FAMILIES.md`.** The opening note (written by a family member, not a doctor, not yet reviewed, not medical advice) is now bold.
3. **`FAMILIES.md`, Finding trials.** Shorter sentences; EU registries on their own line; care-team line rewritten (see findings).
4. **`REPORTS.md`.** Research-engine results listed newest first, with "Newest first." added.
5. **Home page status line.** 13 px to 15 px; date updated to December 9, 2026. TheySaid's suggestion to darken the text was not used: the existing colour on navy has a contrast of about 9:1, and dark grey on navy would be unreadable.

Not taken: replacing "frontier AI models" (the owner's wording rule), replacing registry names with "ask your doctor", and the Families page "left margin" (it is the page's table of contents).

Layout checked at 1440 px and 390 px.

## Findings and what was done

| # | Finding | Severity | Done |
|---|---|---|---|
| 1 | "ClinicalTrials.gov is the official US list" could read as US-only trials | should-fix | Now "the US government's list of clinical trials. It includes trials in many countries, not only the US." |
| 2 | "In Europe" overstates the EU registries' coverage (UK, Switzerland not included) | should-fix | Now "In the European Union … Older EU trials …" |
| 3 | "Your care team can search these lists with you" promises what a team may not do | should-fix | Now "They may also be able to search these lists with you." |
| 4 | `aria-label` on a plain `div` is ignored | should-fix | Now `<aside aria-labelledby>` |
| 5 | Label and definition run together without CSS | nit | Now `<dl>`/`<dt>`/`<dd>` |
| 6 | Home status date December 8 after a December 9 change | nit | Updated |
| 7 | "November 2026" in the families note | nit | Left: it dates the page's writing; the crumb gives the last change |

**Re-check** (fixes 1–6): registry facts accurate; label key valid and its definitions word for word unchanged; date correct. One minor should-fix: "can contact trial sites for you" was still a flat promise; now "can often contact trial sites for you". Nits left: CTIS also covers Norway, Iceland and Liechtenstein ("In the European Union" is narrow but not wrong); since January 31, 2025 still-running older trials have moved to CTIS (the sentence does not claim otherwise).
