# Plan: add an OsteoBites transcript search to the For John site

*Drafted December 9, 2026 by the working session (Claude Opus 5.5). Owner's request: put the searchable OsteoBites transcript database online, on a real home (GitHub Pages), credit MIB Agents, and merge it with For John so findings can be compared.*

## What OsteoBites is
OsteoBites is the osteosarcoma research webinar series of MIB Agents Osteosarcoma Alliance (206 videos on its YouTube playlist, 2020-2026, mostly hour-long talks by researchers and clinicians). Transcripts were taken from YouTube captions on the owner's PC: at drafting, 203 of 206 talks (200 auto-generated, 3 human-made), with two Spanish-language talks and one private video missing. *(Update, December 9: the two Spanish talks were added from their Spanish auto-captions, so 205 of 206 talks and 20,187 passages; only the private video remains. Counts below are from the draft.)*

## What is added
1. `docs/osteobites.html` (hand-maintained page, styled with `site.css`): a search over ~20,000 passages of about 30 seconds. Results grouped by talk, each with a link that plays that moment on YouTube; exact phrases, exclusions, either-or spellings, year filter, full transcript view, copy results. "Similar spellings" suggestions because captions misspell drug and gene names.
2. `docs/data/osteobites.json` (~10 MB): talk list (number, YouTube ID, title, upload date, length) and passages (talk, start second, text).
3. `data/osteobites_corrections.tsv`: 384 word fixes and 7 phrase fixes applied to the captions (e.g. "osteocaroma" -> osteosarcoma, "tegaviben" -> tegavivint). Built from a glossary (For John drug lists, trial interventions, talk titles, a hand list of clinical terms), candidate pairs found by edit distance among caption words that are not common English, and every pair reviewed by hand; uncertain pairs were left out. 2,391 of 19,990 passages change.
4. `tools/osteobites_build.py`: the script that builds the data from the transcript folder (the folder itself, with raw captions, stays off the repository).
5. Explorer link: each gene's "Read More" list gains "OsteoBites talks mentioning <gene>", linking to the search; a small `docs/data/osteobites_mentions.json` gives counts so the link shows how many talks mention the gene (gene symbols matched case-sensitively as whole words; symbols that are common English words skipped).
6. Links from the home page and README.

## Wording on the page
- Credit: OsteoBites is a series by MIB Agents Osteosarcoma Alliance; links to their YouTube playlist and website. The talks and their content belong to MIB Agents and the speakers; the transcripts are not covered by the site's CC BY 4.0 licence.
- Captions are machine-made with automated spelling fixes; they contain errors; check the video before quoting.
- Not medical advice. Talks reflect each speaker's view at the time they were given; some are years old.
- No claims about findings are made on the page; it is a search tool.

## Open questions for the owner
- Permission from MIB Agents to republish full transcripts (owner says he told them he would host it).
- The owner's rule "Researcher names stay out of public reports": talk titles and transcripts name the speakers. The page is not a report, and the names are in MIB Agents' own public titles, but this needs the owner's word.

## Checks
Second opinion on this plan (rule 7); independent check of every changed public file (rule 2); gate; desktop and phone look.
