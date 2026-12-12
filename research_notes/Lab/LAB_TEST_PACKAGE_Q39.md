# Lab test package — Research Queue question 39 (PDGFRA-amplified osteosarcoma lines and PDGFR-blocking compounds)

*Private working document for the For John project owner. Prepared December 12, 2026 for the December 15 planning session on funding and running a first laboratory experiment. Not for publication; a working draft for an expert to critique, not a protocol to run as written. Nothing here is medical advice, and nothing here says or implies that any of these compounds helps patients. No researcher is named. This document does not change any public file.*

Sources it is built from: `RESEARCH_QUEUE.md` (question 39, and 14 and 15); the cycle 26 report (`reports/Engine cycle 26 - in cancer cells in a dish are lines with PDGFRA or KIT gain more sensitive to compounds that block them.md`); its pre-registration (`research_notes/Engine/cycle-26-kinase-pill-cell-screens/PREREGISTRATION.md`); the osteosarcoma line table (`data/engine/cycle26/osteosarcoma_lines.csv`); and DepMap 24Q4 `Model.csv` for cell-line provenance (`data/engine/depmap/raw/Model.csv`).

---

## 1. The question, and what cycle 26 did and did not show

**The question (queue 39).** Are the osteosarcoma cell lines that carry an amplified and switched-on PDGFRA gene (the queue names OS252, MG-63, HuO9 and OS384) more sensitive to compounds that block PDGFR than osteosarcoma lines without that gene change? This is the direct, osteosarcoma-specific test of the tumour-cell part of the project's lead 2. It follows cycle 26, which could only test cancer cell lines from other tissues. It needs a laboratory that grows osteosarcoma cell lines and research-grade PDGFR/KIT inhibitors; it cannot be answered from public data, which is why it sits under "Needs a partner".

**What cycle 26 showed (its own words, kept faithfully).** In cancer cells grown in a dish, mostly not osteosarcoma, lines with an amplified and switched-on PDGFRA or KIT gene were more sensitive to six PDGFR/KIT-blocking compounds: d = −1.47 standard deviations (95% CI −2.13 to −0.82), 9 lines with the change out of 466; the matching genetic (RNAi) test pointed the same way, d = −1.62 (−2.28 to −0.96). Read by its pre-registered rule, both hypotheses were **supported**.

**What cycle 26 did *not* show — carry every one of these into the lab plan:**

- **Supported but underpowered.** Each main test rests on only nine lines with the gene change; fewer than ten is "underpowered" by the project's own rule, whatever the result. The report states its own detection-rate simulation: at nine lines the test would *more often than not have missed even a textbook pair*, so a large observed effect is partly the luck that lets any effect pass. Both estimates **overstate the true effect** (a true effect of −0.5 would be reported as about −0.9 on average).
- **Specificity not shown.** It was not shown that the effect runs through PDGFR or KIT. Against fruquintinib, a VEGF-receptor blocker that does not target PDGFR or KIT, the contrast was −0.63 (−1.40 to +0.14) — the interval includes zero. The nine lines also leaned towards sensitivity to compounds in general.
- **A second laboratory did not see it.** In GDSC (largely the same cell lines, partly different compounds of the same class) the effect was −0.31 (−0.92 to +0.30) — not there.
- **No osteosarcoma lines were tested.** The nine lines are mostly lung and brain; the one osteosarcoma line with the change in the drug screen (MG-63) was deliberately left out of the verdict and reported beside it, because its sensitivity to the osteosarcoma-trial pills was already public.
- **No patients.** These are cells in a dish; no patient was studied. The blood-vessel part of lead 2 (KDR/VEGFA) is untested and cannot be tested in a dish — a dish has no blood vessels, and in the osteosarcoma lines KDR RNA is near zero.
- A neighbour-gene control (GSX2, mostly silent) was also "detected" in the genetic test, which means part of that signal may come from the amplified region or the reagents rather than from the cells needing the PDGFRA protein.

**So the experiment below is a reasonable next step, not a conclusion.** It is proposed to test directly, in osteosarcoma cells, the one thing cycle 26 could not: whether the gene change makes osteosarcoma lines more sensitive, and whether that sensitivity is specific to blocking PDGFR.

---

## 2. Draft experimental protocol — FOR EXPERT CRITIQUE, NOT TO RUN AS WRITTEN

A cell-biology lab should expect to change most of this. Doses, timings, replicate counts, line choices and the success rule are first-draft proposals chosen to match cycle 26's logic; each is flagged where it is a judgement call.

### 2a. Cell lines

**Test group — osteosarcoma lines with the gene change (the four named in queue 39).** Copy-number and RNA values are from `data/engine/cycle26/osteosarcoma_lines.csv`; provenance is from DepMap 24Q4 `Model.csv`. "Relative copy number" is relative to the line's average; "RNA" is log2(TPM+1), where ≥1 was cycle 26's "switched on".

| Line | DepMap ID | PDGFRA copy no. / RNA | KIT copy no. / RNA | Public cell bank? (to confirm with the vendor) |
|---|---|---|---|---|
| MG-63 | ACH-000359 | 4.04 / 5.64 | 0.69 / 0.44 (KIT not amplified) | ATCC CRL-1428 (RRID CVCL_0426). Widely available. In both public screens. |
| HuO9 | ACH-001526 | 2.72 / 5.99 | 2.72 / 0.10 (amplified, silent) | JCRB0427 (RRID CVCL_1298), Japanese collection. Availability/import and any MTA **to confirm**. |
| OS252 | ACH-001814 | 10.0 / 6.94 | 10.0 / 2.76 | **Not in a public cell bank.** DepMap source is an academic lab (RRID CVCL_WU66); researcher name omitted per project rules. Availability, provenance and an MTA **to confirm**. |
| OS384 | ACH-002834 | 2.12 / 4.10 | 2.18 / 4.98 | **Not in a public cell bank.** DepMap source is an academic lab (RRID CVCL_C8FU); name omitted. Availability, provenance and an MTA **to confirm**. |

Notes for the lab: MG-63's qualifying gene is PDGFRA only; OS252 and OS384 carry both PDGFRA and KIT amplified and expressed; HuO9 has KIT amplified but silent, so it is a PDGFRA-driven case. OS252's amplification is very high (~10×); the others are low-to-moderate (~2–4×), which matters because the textbook cases of an amplified-kinase dependency usually involve higher levels (cycle 26's own caveat). MG-63 and OS252/OS384 are needed to span the amplification range; HuO9 adds a PDGFRA-only, KIT-silent case.

**Comparison group — osteosarcoma lines *without* the change.** How they were chosen: from the same repo table, I took lines with `meets_definition = False` (PDGFRA/KIT near-diploid, relative copy number ≈ 1) that still carry PDGFRA RNA, so the contrast isolates *amplification* rather than merely *expression of the gene*. All are standard ATCC/DSMZ lines with good availability. Prioritised comparators (PDGFRA expressed, not amplified):

| Line | DepMap ID | PDGFRA copy no. / RNA | Public cell bank? (to confirm) |
|---|---|---|---|
| G-292 (clone A141B1) | ACH-000082 | 1.11 / 6.03 | ATCC CRL-1423 (CVCL_2909). Expresses PDGFRA highly without amplification — a key comparator. |
| 143B | ACH-001001 | 1.25 / 3.23 | ATCC CRL-8303 (CVCL_2270). (Also the MTAP add-on line, §3.) |
| SJSA-1 | ACH-000748 | 1.01 / 3.94 | ATCC CRL-2098 (CVCL_1697). |
| U-2 OS | ACH-000364 | 1.39 / 2.05 | ATCC HTB-96 (CVCL_0042). Lower PDGFRA RNA. |
| Saos-2 | ACH-000410 | 1.36 / 2.75 | ATCC HTB-85 (CVCL_0548). |
| HOS | ACH-000613 | 0.97 / 2.28 | ATCC CRL-1543 (CVCL_0312). Parental line of 143B — pick one, not both, to keep lines independent. |

Draft recommendation: run the four test lines against **at least four** comparison lines, weighting the ones that express PDGFRA without amplifying it (G-292, 143B, SJSA-1) so a sensitivity difference cannot be explained by expression alone. More comparators are better given cycle 26's power warning; the lab should say how many it can handle. The full 28-line DepMap osteosarcoma table is in the repo for the lab to choose from.

**Provenance / identity, to settle before any dosing (flagged uncertainties):**
- Authenticate every received vial by STR profiling against the published RRID. (Osteosarcoma lines are a known source of mix-ups.)
- OS252 and OS384 are academic-lab lines, not catalogue lines; their acquisition, provenance and MTA terms are **to confirm**, and may be the pacing item for the whole experiment. If they cannot be obtained, the experiment can still run on MG-63 + HuO9 versus comparators, but it then spans less of the amplification range — note this to the owner.
- HuO9 is a JCRB line; obtaining it outside Japan and any MTA is **to confirm**.

### 2b. Compounds

Research-grade PDGFR/KIT inhibitors, chosen so the design can separate "blocks PDGFR" from "general toxicity / off-target". All are **laboratory compounds for this experiment**; this is not a statement that any of them treats osteosarcoma, and imatinib specifically was tried in osteosarcoma trials and did not work.

- **A more-selective PDGFR tool compound: CP-673451** (a preclinical PDGFRα/β-selective inhibitor; one of cycle 26's set-S compounds). Rationale: the cleanest read on PDGFR itself. *An alternative/second selective compound: crenolanib (PDGFR/FLT3).* Running two selective compounds guards against one compound's idiosyncrasies.
- **A less-selective compound: imatinib** (ABL/KIT/PDGFR). Rationale: clinically familiar, broad, and directly comparable to cycle 26 and to the osteosarcoma-trial experience (where it failed). If a KIT-focused arm is wanted, quizartinib or pexidartinib (KIT/FLT3/CSF1R) could stand in.
- **A non-PDGFR specificity control: fruquintinib** (a VEGFR1/2/3-selective inhibitor with no PDGFR or KIT activity). Rationale: this is the key control — it is the same contrast cycle 26 used to test specificity. If the amplified lines are more sensitive to the PDGFR compounds but *equally* sensitive to fruquintinib, the effect is not specific to PDGFR.
- **Assay controls (not specificity controls):** DMSO vehicle (negative/normalisation) and a cytotoxic such as doxorubicin or staurosporine (positive kill control, to show the plate and readout detect killing). These tell you the assay worked; they do not test the hypothesis.

Record lot, catalogue number, purity (expect ≥98%) and solvent for every compound; cap stock DMSO so final well DMSO is constant and ≤0.2%.

### 2c. Dose–response design

- **8–9 concentrations**, half-log (≈3.16-fold) dilutions, draft range **1 nM to 10 µM**. Keep the top at ≤10 µM: cycle 26 noted that killing above ~10–20 µM leans off-target, and GDSC's wider range was one reason it may have seen less. The lab should set the exact range per compound from pilot data.
- Each line × each compound × full curve. Fit to derive **IC50/GI50 and area under the curve (AUC)**; AUC is the primary scale so that one flat line does not dominate, matching cycle 26.

### 2d. Readout

- **Cell viability by ATP content (e.g., CellTiter-Glo)** or an equivalent validated assay, at a **fixed endpoint of 72–120 h** (draft 96 h; PRISM used ~5 days). Normalise each well to vehicle on the same plate.
- Seed each line at a density giving log-phase growth across the window (lab to titrate per line; growth rate differs between these lines and was *not* adjusted for in cycle 26 — a known limit to improve on here).

### 2e. Replicates

- **≥3 technical replicates per concentration per plate**, and **≥3 independent biological replicates** (separate passages/days). Randomise or at least balance line/compound placement across plates to avoid edge and plate effects; include vehicle and positive-kill wells on every plate.

### 2f. Controls — identity, amplification/expression, and target engagement

These are what make the experiment interpretable, and are the part cycle 26 could not do:

1. **Confirm the gene change in the actual vials.** Measure PDGFRA (and KIT) **copy number** (FISH or qPCR/ddPCR) and **expression** (total PDGFRA by immunoblot or qPCR) in every line as grown, not just from DepMap. Amplification/expression can drift with passage.
2. **Confirm pathway inhibition (target engagement).** In the amplified lines, show that a PDGFR compound actually inhibits the receptor: **phospho-PDGFRA** (e.g., pY849/pY754) by immunoblot or ELISA, with total PDGFRA, after a short compound exposure (e.g., 1–4 h) across a few doses; and downstream **pAKT / pERK**. Ideally stimulate with a PDGF ligand first where the line needs it. This directly addresses cycle 26's biggest gap — there, no line could confirm the reagents/compounds reached the target.
3. **Specificity control** (fruquintinib) as in §2b.
4. **Assay-quality controls** (vehicle, positive kill) as in §2b; report Z′ or signal window.

### 2g. Pre-specified success rule (draft — the lab and an independent reviewer should finalise *before* any dosing)

Commit, in a pre-registration, before the first viability plate is read:

- **Primary:** the amplified lines (MG-63, HuO9, OS252, OS384) have a lower mean AUC for the PDGFR-selective compound(s) than the comparison lines, by a pre-specified margin (e.g., a mean AUC/log-IC50 difference of at least a stated effect size with the 95% CI excluding no effect). State the exact statistic and margin in advance.
- **Specificity (required for a positive call):** the same difference is **not** seen, or is clearly smaller, for the non-PDGFR control (fruquintinib) — i.e., the PDGFR-vs-VEGFR contrast favours the amplified lines. Without this, a difference is not attributed to PDGFR.
- **Target engagement (required for a positive call):** the PDGFR compound reduces phospho-PDGFRA in the amplified lines at concentrations near its viability effect.
- **Robustness:** the result holds with any one amplified line left out (leave-one-out), echoing cycle 26's rule, given the small line count.

### 2h. What would count as a negative result (pre-specify, and publish it either way)

- Amplified lines **no more sensitive** than comparators (CI spans no effect); **or**
- A sensitivity difference that is **not specific** — the amplified lines are just as sensitive to the VEGFR-selective control (fruquintinib), pointing to general toxicity or off-target killing rather than PDGFR; **or**
- **No target engagement** — the compound does not lower phospho-PDGFRA, so any viability effect is not through PDGFR.

Any of these is a clean, publishable negative (or specificity failure) and is reported as such. Given cycle 26's power warning, an **underpowered/inconclusive** outcome (too few lines, wide intervals) is also a likely honest result and should be labelled as such, not spun.

---

## 3. Optional add-ons the same lab could run cheaply (queue 14 and 15)

Same dish-based viability platform, same readout, so marginal cost over the main experiment is mostly cell lines and compounds.

- **Queue 14 — MTAP-selective PRMT5 inhibitor.** Does an MTAP-selective PRMT5 inhibitor kill MTAP-lost osteosarcoma lines (143B or HOS; HSOS1) more than MTAP-intact ones? Needs an MTAP-selective PRMT5 inhibitor (research-grade or a trial-drug equivalent) and MTAP copy-number/protein confirmation per line. Follows cycle 5, where the gene screens had too few lines. Three to four lines each arm; same dose-response design.
- **Queue 15 — PKMYT1 inhibitor.** Does a PKMYT1 inhibitor kill CCNE1-amplified osteosarcoma lines (OS526, OS457, OS186, NOS1) more than low-CCNE1 ones? Needs lunresertib or a research-grade PKMYT1 inhibitor and CCNE1 copy-number confirmation. Follows cycle 6. Note OS457, OS186, OS526, NOS1 provenance is **to confirm** (several are OS### academic-lab lines, like OS252/OS384).

Both are "propose only if the main experiment is already being set up" — they share equipment and protocol but each needs its own pre-registered success rule. They are independent questions, not controls for question 39.

---

## 4. What kind of lab is needed; cost and time

**Capabilities (not names):**
- Routine mammalian cell culture for osteosarcoma lines (BSL-1/2), with capacity for ~8–10 lines in parallel.
- **STR authentication** of received lines (in-house or outsourced).
- **Copy-number confirmation** (FISH or qPCR/ddPCR) and **expression** (immunoblot/qPCR).
- **Automated dose–response viability** assays: multichannel/liquid handling, luminescence/absorbance plate reader, curve-fitting software.
- **Target-engagement** work: quantitative immunoblotting or phospho-ELISA for phospho-PDGFRA and downstream markers.
- Basic biostatistics for the pre-specified analysis.
- Ability to handle academic-lab lines under MTA (OS252, OS384), and to source research-grade kinase inhibitors.

This is within reach of a standard academic cancer cell-biology lab or a contract research organisation; it does not need animals, patients or specialist imaging.

**Cost and time — I cannot give a defensible price, so I will not invent one.** A credible figure needs a quote from the lab that would run it. The main **cost drivers** to put in a request for a quote:
- Cell-line acquisition and MTAs (catalogue lines are modest; the academic-lab lines OS252/OS384 may carry MTA negotiation time and cost that are **to confirm**).
- Compounds (several research-grade inhibitors, at purity and quantity for full curves across many lines).
- Consumables: assay plates, luminescent reagents (per-plate cost adds up quickly across lines × compounds × doses × replicates × biological repeats).
- Target-engagement reagents: validated phospho-PDGFRA and total-PDGFRA antibodies, immunoblot or ELISA consumables.
- STR authentication and copy-number/expression confirmation per line.
- Personnel time (the largest driver): protocol development, pilots to set seeding density and dose range, the main runs, target-engagement work, analysis and write-up.

**Time (a defensible process-based estimate, not a price):** once lines and reagents are in hand and authenticated, the dose-response plus target-engagement work across ~8–10 lines and ~4–5 compounds is a matter of **weeks to a few months** of bench work (pilots → main biological replicates → confirmation). The realistic **critical path is acquiring and authenticating the lines**, especially the two academic-lab lines under MTA, which can take longer than the experiment itself. These ranges are judgement about the work, not quotes; the owner should treat a lab's written quote as the real number.

---

## 5. How the result would be published on the project's site

Follow the research engine's existing rules (see `PROCESS.md`, `RESEARCH_QUEUE.md` rules, and the cycle pre-registration pattern):

1. **Pre-register before the experiment runs.** Write a pre-registration (hypothesis; exact lines; compounds; dose design; readout; replicate plan; the success rule of §2g; the negative/inconclusive rules of §2h; the analysis and statistic). Commit it, with the written-down predictions, to git **before** any viability or target-engagement data are analysed — the quality gate checks that order, exactly as it does for a computational cycle.
2. **Have a separate session / independent reviewer critique the plan at the decision point** (the consultant rule), and record the advice and what was done about it beside the plan.
3. **Post the result whatever it shows** — supported, refuted, specificity-failed, or underpowered/inconclusive — as an engine-cycle-style report, with every cycle-26 caveat still visible and the new limits stated. Update queue question 39 to the result status. No result is buried.
4. **Data handling:** cell-line dose-response and target-engagement data carry no patient information, so the aggregate results and per-line curves can be committed and published (unlike the registry/patient rules that bar per-patient tables). Confirm the lab is content to share raw per-line data.
5. **Family-facing text:** state plainly that this is cells in a dish, that it says nothing about any patient's treatment, and that none of these compounds is shown to help patients. Name AI models only where the project's model-naming rule allows (how the work was made and checked), and keep the osteosarcoma-line composite ranks out of family-facing and home-page text, as cycle 26's wording rules require.

---

## 6. Open questions for the owner

1. **Funding:** what budget is available, and from where? The cost cannot be pinned without a lab's quote — is the plan to send this package out for quotes first?
2. **Lab:** approach an academic cancer cell-biology lab, or a contract research organisation? (Capabilities in §4; the project does not put researcher names in public text, so any named lab stays in private correspondence.)
3. **The two academic-lab lines (OS252, OS384):** try to obtain them under MTA, accept the likely delay, or run a reduced design on MG-63 + HuO9 + comparators and say so? This is probably the single biggest scheduling decision.
4. **Scope:** question 39 alone, or bundle the queue-14 (PRMT5) and queue-15 (PKMYT1) add-ons into one laboratory engagement to share setup cost?
5. **KIT arm:** include a KIT-focused compound/analysis (OS252 and OS384 co-amplify and express KIT), or keep the experiment PDGFR-only for a cleaner read?
6. **Who drafts and who reviews the pre-registration**, and does the independent-reviewer (consultant) step happen before the lab is engaged?
7. **Timeline vs the December 15 session:** is the aim to leave the session with a package ready to send for quotes, or with a chosen lab?
8. **Does the owner want the comparison-line count raised** beyond four, given cycle 26's explicit power warning that small groups miss even textbook effects?

---

*Status: draft for expert critique. Numbers for cell lines are from the repository's DepMap-derived table and `Model.csv`; provenance and availability marked "to confirm" are not yet verified with the vendors or source labs. No prices are stated because none can be defended without a quote.*
