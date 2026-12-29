# Audit X: OsteoBites talk search

*December 9, 2026, branch `osteobites-search`. Plan: [research_notes/OsteoBites/PLAN.md](../OsteoBites/PLAN.md).*

## Models

| Stage | Model |
|---|---|
| Plan, page, data, spelling-fix list, fixes | Claude Opus 5.5 [claude-opus-5-5] (main session) |
| Second opinion on the plan (rule 7) | Claude Opus 5.5 [claude-opus-5-5] (one separate session) |
| **Independent check** | **Claude Opus 5.5 [claude-opus-5-5]** (one separate session) |
| Re-check of the fixes | Claude Opus 5.5 [claude-opus-5-5] (one separate session) |

Models are as reported by each session's environment; the separate sessions were started with written briefs and none of the author's context. The second opinion was first started on Claude Fable 5.2, which the protocol prefers for checks; the service refused it (usage limit until December 11, 2026), so it and both checks ran on the session's model, as `CLAUDE.md` allows.

## What changed

- New hand-maintained page `docs/osteobites.html`: a search over 19,990 passages (about 30 seconds each) of 203 of the 206 OsteoBites talks of MIB Agents Osteosarcoma Alliance, with links to each moment on YouTube. Added to the gate's public files (`tools/check_site.py`, `PROCESS.md`).
- Data `docs/data/osteobites.json` (about 10 MB, one passage per line), built by `tools/osteobites_build.py` from the owner's transcript folder (YouTube captions; not committed).
- `data/osteobites_corrections.tsv`: 380 spelling fixes (373 words, 7 phrases) applied to the captions; 2,371 passages change. Corrected words are marked on the page and show the caption's own words on tap.
- Evidence Explorer: two "Read More" links per gene to the search (gene symbol; best repurposing drug). No counts.
- Licence: footers (all pages, via `tools/build_site.py`) and `README.md` now exclude the transcripts from CC BY 4.0.
- `CORRECTIONS.md` page table names the new page.

## Second opinion (rule 7) and what was done

1. Written permission from MIB Agents before publishing; hold back the full transcript view until then. **Open: owner's decision** (below).
2. Licence exception in footer, README, data manifest and the JSON. **Done** (footer, README, a `note` inside the JSON; the data manifest lists `data/` sources only and was not changed).
3. Owner's ruling on "researcher names stay out of public reports". **Open: owner's decision.**
4. Privacy scan of Q&A and patient talks; removal route; exclude list. **Partly done:** removal via GitHub issues stated on the page; `exclude.tsv` support in the build. The scan's results (finding 8 below) are for the owner.
5. Add the page to the gate. **Done.**
6. Mark corrected words; check a sample against audio; no local paths. **Done except audio:** the checks read text around each fix and could not hear the audio; doubtful fixes were removed. The script has no local paths.
7. Lighter data loading. **Not done:** the page loads one file (about 10 MB raw, compressed in transit by GitHub Pages) and the explorer never loads it.
8. Limit repository growth. **Done:** one passage per line; rebuild in batches.
9. Careful explorer wording; no counts. **Done** (counts dropped).
10. Dates on results, note on old talks, no embeds, searches stay in the browser. **Done.**
11. Cut copy and similar spellings from the first release. **Not taken:** the owner asked for help with misspellings; both are checked.
12. Name the missing talks. **Done** (greyed out under All talks).

## Independent check: findings and what was done

1. Gate failed on JavaScript template links. **Fixed** (single-quoted attribute).
2. A shallow clone re-dated old audit records in `CORRECTIONS.md`. **Fixed** (rebuilt from full history; re-check confirmed dates against `git log`).
3. Page said 391 fixes, list had 392. **Fixed** (now 380 after removals; the page computes it from the list).
4. `cytopine → cytokine` wrong (#132, 2302 s: "gem cytopine" is gemcitabine). **Removed.**
5. Doubtful fixes `metastatis`, `mistletoin`, `oleclimab`, `chemother`, and real-word fixes `interferent`, `colonal`, `autotoxicity`, `fibroplastic`, `biomarket`, `macrophase`, `siroma`. **Removed.** `myoid` (45 cases read, all right) and `osteio` kept.
6. Sample of 45 distinct fixes: 41 clearly right, 3 plausible, 1 doubtful (removed). No change needed.
7. Researcher names. **For the owner.**
8. Privacy: named children and patients with diagnoses or outcomes, mostly self-disclosed in public videos (clearest: #3 172 s, #6 2513 s, #8 2851 s, #9 2710 s, #21 173 s, #29 2046 s, #36 737–1098 s, #43 271 s, #60 1828–1929 s, #72 269 s, #126 2913 s, #138 407 s, #146 246 s and 381–415 s, #158 0 s; most intros name a child who died). **For the owner**, with MIB Agents.
9. Highlighting broke on overlapping terms or escapes. **Fixed** (single pass).
10. Talk 206 shown as "Video 206". **Fixed** ("Private video (no transcript)").
11. Tabs not keyboard-reachable; pop-up focus. **Fixed** (tabs are buttons; focus moves to Close and back).
12. Checked and correct: counts, dates, disclaimers, licence wording. Lede widened to "researchers, clinicians, patients and families".
13. No hashchange handler; noisy suggestions; stale comment. **Fixed.**
14. Build script needed files not in the repository. **Fixed** (template optional).

## Re-check of the fixes

All findings above confirmed fixed; numbers and claims on the page confirmed (206 talks, 203 with text, 19,990 passages, 1.8M words, 380 fixes, "about 30 seconds" with a median gap of 33 s). New low-severity issues, fixed after the re-check (none changes a number or claim, so not re-checked under rule 4): keyboard access to talk titles, "context" links and suggestion chips; a malformed `#q=` hash stopped the page loading; invalid `role="tablist"`; focus not returned on closing the transcript; suggestions listing very common words. Known and left: a highlight is not drawn when a phrase runs across the edge of a corrected word.

## Update: two Spanish talks added (December 9)

Talks #42 and #84, both in Spanish, were transcribed from their Spanish auto-captions and added to `docs/data/osteobites.json`: now 205 of 206 talks with text, 20,187 passages, 2,377 with spelling fixes, 1.8M words (the corrections list is unchanged at 380). `docs/osteobites.html` gained one sentence saying two talks are in Spanish. Work: Claude Opus 5.5 [claude-opus-5-5] (main session). **Independent check: Claude Opus 5.5 [claude-opus-5-5]** (one separate session, written brief, none of the author's context). It was first started on Claude Fable 5.2, which the service refused (usage limit until December 11, 2026), so it ran on the session's model.

The check recounted every number from the data, confirmed both talks are Spanish, belong to the right talk and have sound timings, that all 19,990 earlier passages are unchanged, and that the 8 spelling fixes in the Spanish talks are right. Findings, all low:

1. Whole-word and short-word searches failed for words with accented letters (sí, qué, así), and the "similar spellings" list split accented words. **Fixed**: word boundaries and the word list now use Unicode letters; checked in a browser (sí, qué, así now found; English searches unchanged; no console errors). This fix changes no number or claim on the page, so it was not re-checked under rule 4.
2. The plan's paragraph still gave the draft counts without saying so. **Fixed**.
3. The changed files need a new stamp. **Done**.

## Open for the owner before publishing

1. Written permission from MIB Agents to republish full transcripts.
2. Whether the rule on researcher names applies to this page.
3. Whether to leave out any of the personal passages listed in finding 8 (`exclude.tsv`).

Layout checked at 1440 px and 390 px (no horizontal overflow).

## Merge with main (December 12)

`main` gained audit Y (usability follow-ups), which also changed `docs/index.html`. After merging `main` into this branch, the only difference between the merged `docs/index.html` and its audit-Y-checked version on `main` is the two footer lines this branch added (OsteoBites link and licence exception), which were checked above. No new wording, so the merged file was re-stamped against this record without a new check. `CORRECTIONS.md` and `docs/corrections.html` were taken from `main` and rebuilt.

## Second merge with main (December 24)

`main` gained audit Z (maker-neutral model rule), which also changed `PROCESS.md`. After merging, the only difference between the merged `PROCESS.md` and its audit-Z-checked version on `main` is this branch's lines adding `docs/osteobites.html` and its data to the list of public and hand-made files, checked above. No new wording, so the merged file was re-stamped against this record without a new check.

## Third merge with main (December 29)

`main` gained audit AA (cycle 17 corrections), which also changed `docs/index.html`. After merging, the only difference between the merged `docs/index.html` and its audit-AA-checked version on `main` is still this branch's two footer lines, checked above, so it was re-stamped against this record without a new check. `CORRECTIONS.md`, `docs/corrections.html` and `data/review_log.csv` were taken from `main`, with this branch's own stamps kept.
