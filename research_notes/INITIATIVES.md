# For John — Initiatives and promising leads (focus tracker)

*A short, living list of the big bets and the leads with real promise, so we spend effort on those and not on busywork. Owner's rule: quality over quantity. Last updated December 23, 2026.*

**How we use this:** reviewed at the start of a work session; anything not on it should justify its time against something that is. "Decisions waiting" is the owner's list. Status tags: ACTIVE (being worked), READY (waiting on a decision), PARKED (deliberately set aside).

---

## Big initiatives (the bets)

1. **Lab experiment + crowdfunding** — the headline initiative.
   - **Why it matters:** moves the project from reading public data to generating new evidence of its own.
   - **Where it stands:** cycle 26 gave it a concrete first experiment — test PDGFR-blocking drugs on the osteosarcoma cell lines that carry the PDGFRA change (queue question 39). A full lab-test package is written and checked twice: `research_notes/Lab/LAB_TEST_PACKAGE_Q39.md`, on branch `lab-test-package`.
   - **December 15 planning session:** passed without decisions; the owner's answer was that this is not figured out yet. No deadline attached to it — the date was a self-set reminder, not an outside commitment.
   - **Next concrete step:** get one real price. A draft quote request and a shortlist of labs exist (see "Where the documents live"). Everything else — crowdfunding target, which labs, whether to approach the trial groups — follows from a quote, so it comes first.
   - **Known snag:** two of the four osteosarcoma lines carrying the PDGFRA change (OS252, OS384) are not sold by any catalogue; they come from academic paediatric-cancer labs, so using them needs an agreement. The quote request asks each lab which lines it can source.
   - **Open defect in the package:** its cell-line provenance (RRIDs, catalogue numbers, "academic-lab source" labels) cites `data/engine/depmap/raw/Model.csv`, which is not in the repo. Those details are UNVERIFIED and must be marked as such before the package goes to anyone outside. Every other number in the package was checked against `data/engine/cycle26/osteosarcoma_lines.csv` and matches.
   - Status: ACTIVE, waiting on the owner.

2. **The research engine** — pre-registered public tests of osteosarcoma questions, posted whatever they show.
   - **Where it stands:** 26 cycles published; scorecard 23 right / 19 wrong. Two drafts held unrun on their branches: cycle 27 (PTEN/FERMT2, overlapped cycle 9) and cycle 28 (aneuploidy to KIF18A; a consultant found it well-powered but low-novelty — a replication of a clinical-stage finding, mostly non-osteosarcoma cells, with no genuinely independent arm).
   - **Why paused:** the next cheap, well-powered dry-lab questions are replications, not new signal. Effort redirected to the lab initiative and the leads below. Resume when a genuinely new, answerable question appears.
   - **Focus rule:** prefer well-powered, genuinely new questions over thin re-runs. A new patient-data question that can reach a clear answer is scarce (public cohorts are small and overlapping) — flag it if one appears.
   - Status: PAUSED (deliberately).

3. **Public site and its trustworthiness** — the family- and researcher-facing site.
   - **Where it stands:** live; two rounds of usability testing done (trust 4/5 both rounds, no tester read anything as medical advice); model-naming and caveat improvements shipped (audits U, W, Y).
   - Status: ACTIVE but low-churn.

4. **Codex for Open Source application** — an application for frontier-model access for the open-source toolchain. *Added December 2026.*
   - **Where it stands:** a full draft is written, independently checked, and corrected (the check found four real errors, including an inflated commit count and a line that breaks the owner's "never say only one maker's models" rule). The owner has confirmed the final decisions: pitch all uses including writing code; make the model rule brand-neutral; keep the audit U condition that a model from another maker works only from a clean clone of the PUBLIC repo; record any such model in `HOW_THIS_WAS_MADE.md` from its first contribution.
   - **Not yet done:** apply the approved wording, change the `CLAUDE.md` rule, add the `HOW_THIS_WAS_MADE.md` note, check it in a separate session. The owner submits the form himself.
   - **Honest odds:** the program favours widely-adopted developer tools and the project meets none of those adoption criteria (0 stars, 0 forks). The case rests on rigor, openness and mission. A prior independent review put it under 10%. Worth the few minutes; not worth counting on.
   - Status: READY, waiting on the owner to submit.

---

## Most promising science leads

- **Surface targets for a drug (B7-H3, LRRC15).** Both are being drugged in or near the clinic for osteosarcoma. *Promise: high.* The cell-of-origin question cycle 25 could not settle is now largely answered by other groups' 2026 work:
  - *B7-H3: on osteosarcoma tumour-cell membrane in 91.8% of 61 tumours (PMID 23940627); normal bone negative. CAR-T in the clinic. Not a standout in the 2026 spatial atlas. The opportunity is connecting with the CAR-T groups, not generating new data.*
  - *LRRC15: the 2026 spatial atlas (PMID 42399228, 26 samples / 19 patients) puts LRRC15 in the cancer compartment and in a validated 9-gene surface signature, low in normal tissue including lung. A 2026 LRRC15 CAR-T paper (PMID 41627173) adds protein confirmation and a working preclinical therapy. Caveats: the target is patchy (antigen escape), and the atlas cohort is mostly relapse.*
  - *Reframe: a fresh prevalence study would DUPLICATE 2026 work. The real openings are (a) connecting with the atlas and CAR-T groups; (b) the heterogeneity and antigen-escape problem; (c) one additive sub-question — is LRRC15 cancer-compartment enrichment also true in PRIMARY, pre-chemotherapy osteosarcoma? Do NOT re-run a cycle-25-style test.*
  - *Trials, checked on ClinicalTrials.gov: B7-H3 CAR-T phase 2 NCT07428993 plus phase 1 NCT04897321 and NCT07222735 (St. Jude), NCT06500819 (Stanford), all recruiting; SOT106 phase 1/2 NCT07801222 not yet recruiting. The atlas authors themselves call for whole-section staining in larger cohorts, which is the additive partner study.*
  - *One claim is not citable: a 2026 conference abstract reporting little LRRC15 staining is not on PubMed.*
  - *A public-data co-occurrence analysis (which targets appear together across patients) was deferred: single-cell dropout makes it unreliable, and it would most likely come back inconclusive. Worth doing only if a trial group says it would help them.*
  - Status: research STOPPED pending the owner's call on outreach. No one has been contacted.
- **Kinase-pill biomarker (queue 5).** Do extra copies of the pill-target genes predict who benefits? *Needs stored tumour samples from past pill trials — a partner ask.*
- **PDGFRA in osteosarcoma (queue 39).** The lab initiative's first experiment, above.

---

## Partner-needed wet-lab questions (queue "Needs a partner")

Q5 (kinase-pill biomarker samples), Q6 (lung-metastasis slides), Q7 (dog IL-15 trial records), Q8 (CXCR4 protein in matched metastases), Q11 (MTAP protein in relapse), Q14 and Q15 (MTAP–PRMT5 and CCNE1–PKMYT1 drug tests in osteosarcoma lines), Q19 (FOCAD/HBS1L–PELO), Q39 (PDGFRA, the lab initiative's experiment). *These wait on a lab or an archive; they are the outreach pipeline, not dry-lab work.*

---

## Decisions waiting on the owner

- **Lab initiative:** which lab type, cell-line sourcing, crowdfunding target. Blocks the headline bet.
- **Licence fix:** branch `license-detect-fix` strips an explanatory paragraph from `LICENSE` so GitHub detects it as MIT (it currently reads "Other"). The full quality gate passed. Pushed, not merged — needs an OK.
- **Full name on the public site?** A usability tester asked who made it.
- **Delete the old merged branches on GitHub** (only the owner can).
- **OsteoBites talk-search branch** — another session is working it; publish when ready.

---

## Working practice

- **Model rule (owner, December 2026):** work and checks run on Claude Opus 5.5 or newer, or on Claude Fable 5.2, which this project treats as an equal peer. Older models (Claude Opus 4.8, Claude Opus 5) do not count, and work produced on them is redone. Verify the model that actually served a session from the session record, not from what was requested — the service substitutes models without saying so, and has done repeatedly.
- **Session hygiene:** one session per piece of work, finishing in days rather than weeks. Once a conversation has been summarized, it is working from a condensed account, and errors creep in; the inflated commit count in the Codex draft came from exactly that. Anything worth keeping goes in the repo, not in a session.

---

## Where the documents live

- **Surface targets:** `research_notes/Surface targets/surface_target_brief_2026-12.md` (the brief, six papers checked against full text) and `surface_target_programs_2026-12.md` (who is running which trial).
- **Lab initiative:** `research_notes/Lab/LAB_SHORTLIST.md` (where to get the experiment run) and `research_notes/Lab/QUOTE_REQUEST_Q39.md` (the draft request, not sent to anyone). The lab-test package itself is `research_notes/Lab/LAB_TEST_PACKAGE_Q39.md`, still on branch `lab-test-package` and not yet merged.
- **Elsewhere:** audit records in `research_notes/Audit/`; cycle pre-registrations in `research_notes/Engine/`.
- Note on what these are: internal working documents, not family-facing pages. They have not each had the separate-session check that `CLAUDE.md` requires of public site files.

---

## Parked / low priority (deliberately)

- Gemini as a consultant — on hold.
- Short web address — nice-to-have.
- Weekly audit runs itself on Mondays; next December 28.

---

*Maintenance: update this whenever a cycle publishes, a decision is made, or a lead changes status. Keep it short — if it grows past a page or two, cut the stale lines.*
