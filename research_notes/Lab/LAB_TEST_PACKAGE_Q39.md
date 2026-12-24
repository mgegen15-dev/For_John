# Lab test package — Research Queue question 39 (PDGFRA-amplified osteosarcoma lines and PDGFR-blocking compounds)

*Private working document for the For John project owner. Prepared December 12, 2026 for the December 15 planning session on funding and running a first laboratory experiment; revised December 12, 2026 after an independent reviewer's critique. Not for publication; a working draft for an expert to critique, not a protocol to run as written. Nothing here is medical advice, and nothing here says or implies that any of these compounds helps patients. No researcher is named. This document does not change any public file.*

Sources it is built from: `RESEARCH_QUEUE.md` (question 39, and 14 and 15); the cycle 26 report (`reports/Engine cycle 26 - in cancer cells in a dish are lines with PDGFRA or KIT gain more sensitive to compounds that block them.md`); its pre-registration (`research_notes/Engine/cycle-26-kinase-pill-cell-screens/PREREGISTRATION.md`); the osteosarcoma line table (`data/engine/cycle26/osteosarcoma_lines.csv`); and DepMap 24Q4 `Model.csv` for cell-line provenance (`data/engine/depmap/raw/Model.csv`). **Note (December 23, 2026): that `Model.csv` is not committed to this repository**, so the provenance column below — RRIDs, catalogue numbers and "academic-lab source" labels — cannot be reproduced from the repo and is marked "to confirm" throughout. Every copy-number, RNA and screen-membership value was re-checked against `data/engine/cycle26/osteosarcoma_lines.csv` and matches.

---

## 1. The question, and what cycle 26 did and did not show

**The question (queue 39).** Are the osteosarcoma cell lines that carry an amplified and switched-on PDGFRA gene (the queue names OS252, MG-63, HuO9 and OS384) more sensitive to compounds that block PDGFR than osteosarcoma lines without that gene change? This is the direct, osteosarcoma-specific test of the tumour-cell part of the project's lead 2. It follows cycle 26, which could only test cancer cell lines from other tissues. It needs a laboratory that grows osteosarcoma cell lines and research-grade PDGFR/KIT inhibitors; it cannot be answered from public data, which is why it sits under "Needs a partner".

**What cycle 26 showed (its own words, kept faithfully).** In cancer cells grown in a dish, mostly not osteosarcoma, lines with an amplified and switched-on PDGFRA or KIT gene were more sensitive to six PDGFR/KIT-blocking compounds: d = −1.47 standard deviations (95% CI −2.13 to −0.82), 9 lines with the change out of 466; the matching genetic (RNAi) test pointed the same way, d = −1.62 (−2.28 to −0.96). Read by its pre-registered rule, both hypotheses were **supported**.

**What cycle 26 did *not* show — carry every one of these into the lab plan:**

- **Supported but underpowered.** Each main test rests on only nine lines with the gene change; fewer than ten is "underpowered" by the project's own rule, whatever the result. The report states its own detection-rate simulation: at nine lines the test would *more often than not have missed even a textbook pair*, so a large observed effect is partly the luck that lets any effect pass. Both estimates **overstate the true effect** (a true effect of −0.5 would be reported as about −0.9 on average).
- **Specificity not shown.** It was not shown that the effect runs through PDGFR or KIT. Against fruquintinib (a VEGF-receptor–annotated inhibitor), the contrast was −0.63 (−1.40 to +0.14) — the interval includes zero. The nine lines also leaned towards sensitivity to compounds in general (the 2,000 random six-compound sets leaned the same way, median d −0.33).
- **A second laboratory did not see it.** In GDSC (largely the same cell lines, partly different compounds of the same class) the effect was −0.31 (−0.92 to +0.30) — not there.
- **The osteosarcoma lines themselves were not tested directly.** Of the four named lines, only MG-63 is in the PRISM drug screen; MG-63 and HuO9 are in GDSC; neither OS252 nor OS384 is in any screen. MG-63, the one osteosarcoma line with the change in the drug verdict panel, was deliberately left out of the cycle-26 verdict and reported beside it, because its sensitivity to the osteosarcoma-trial pills was already public.
- **No patients.** These are cells in a dish; no patient was studied. The blood-vessel part of lead 2 (KDR/VEGFA) is untested and cannot be tested in a dish — a dish has no blood vessels, and in the osteosarcoma lines KDR RNA is below 1 in 24 of the 25 lines with RNA data.
- **The genetic (RNAi) arm was not blind at project level** (cycle 8 had already looked at a related pair in the same data), and **only 2 of the 9 exposed lines reached the usual "need the gene" level** (a PDGFRA score of −0.5 or lower); one of those two is NCI-H1703, a line already known from published work to respond to PDGFR-blocking drugs.
- **A neighbour-gene control (GSX2, mostly silent) was also "detected"** in the genetic test, which means part of that signal may come from the amplified region or the reagents rather than from the cells needing the PDGFRA protein.
- **The textbook positive controls behaved unevenly.** MET gain with crizotinib was *not* detected at full size (−0.29, −0.76 to +0.19); nor were cabozantinib with MET gain or erlotinib with EGFR gain.
- **"Switched on" means RNA present, not an active receptor.** The plan notes that an unmutated receptor needs its ligand to signal, so a flat response in a dish may reflect the dish (serum/ligand conditions, growth rate) rather than the biology.
- **The compounds are noisy.** CP-673451 (a candidate primary tool, below) was among the noisiest compounds of its PRISM batch, as were GTP-14564 and quizartinib.

**So the experiment below is a reasonable next step, not a conclusion.** It is proposed to test directly, in osteosarcoma cells, the one thing cycle 26 could not: whether the gene change makes osteosarcoma lines more sensitive, and whether that sensitivity is specific to blocking PDGFR.

---

## 2. Draft experimental protocol — FOR EXPERT CRITIQUE, NOT TO RUN AS WRITTEN

A cell-biology lab should expect to change most of this. Doses, timings, replicate counts, line choices, the statistic and the verdict rule are first-draft proposals chosen to match cycle 26's logic; each is flagged where it is a judgement call. The central honest difficulty, stated up front in §2g, is that four test lines is a very small experiment: the design leans at least as much on *within-line* evidence (potency in the on-target dose range, target engagement, genetic knockdown) as on the amplified-vs-not comparison.

### 2a. Cell lines

**Test group — osteosarcoma lines with the gene change (the four named in queue 39).** Copy-number and RNA values are from `data/engine/cycle26/osteosarcoma_lines.csv`; provenance is from DepMap 24Q4 `Model.csv`. "Relative copy number" is relative to the line's average; "RNA" is log2(TPM+1), where ≥1 was cycle 26's "switched on"; the amplification threshold was ≥2.

| Line | DepMap ID | PDGFRA cn / RNA | KIT cn / RNA | Public cell bank? (to confirm on the vendor page) |
|---|---|---|---|---|
| MG-63 | ACH-000359 | 4.04 / 5.64 | 0.69 / 0.44 (KIT not amplified) | ATCC **CRL-1427** (RRID CVCL_0426) — to confirm (DepMap lists CRL-1428, which appears to be a transcription error; ATCC's MG-63 is CRL-1427). Widely available. In PRISM and GDSC. |
| HuO9 | ACH-001526 | 2.72 / 5.99 | 2.72 / 0.10 (amplified but silent) | JCRB0427 (RRID CVCL_1298), Japanese collection. Availability/import and any MTA **to confirm**. In GDSC only. |
| OS252 | ACH-001814 | 10.0 / 6.94 | 10.0 / 2.76 | **Not in a public cell bank (per DepMap's source field; unverified).** DepMap source is an academic lab (RRID CVCL_WU66); researcher name omitted per project rules. Availability, provenance and MTA **to confirm**. In no screen. |
| OS384 | ACH-002834 | 2.12 / 4.10 | 2.18 / 4.98 | **Not in a public cell bank (per DepMap's source field; unverified).** Academic lab (RRID CVCL_C8FU); name omitted. Availability, provenance and MTA **to confirm**. In no screen. |

Notes for the lab: MG-63's qualifying gene is PDGFRA only (KIT not amplified). HuO9 is **PDGFRA-only (KIT amplified but silent)** — it is not shown to be PDGFRA-driven, only that PDGFRA is the amplified-and-expressed gene. OS252 and OS384 carry both PDGFRA and KIT amplified and expressed; **OS384's PDGFRA is 2.12, barely over the amplification threshold of 2**. OS252's amplification is very high (~10×); MG-63 is moderate (~4×); HuO9 and OS384 are low (~2–3×). This matters because the textbook cases of an amplified-kinase dependency usually involve higher levels (cycle 26's own caveat). The four span the range, which is the point of including all of them.

**Comparison group — osteosarcoma lines *without* the change.** How they were chosen: from the same repo table, lines with `meets_definition = False`. Cycle 26's warning is that a difference could reflect PDGFRA *expression* rather than *amplification*, so the comparators are split into two deliberately chosen tiers. Values from the repo CSV; provenance from `Model.csv`.

*Tier A — PDGFRA expressed at a level close to the test lines (RNA ≈ 5–7.5), so a sensitivity difference cannot be explained by expression alone. This is the key control cycle 26 lacked.*

| Line | DepMap ID | PDGFRA cn / RNA | KIT cn / RNA | Public bank? (to confirm) |
|---|---|---|---|---|
| G-292 (clone A141B1) | ACH-000082 | 1.11 / 6.03 | 1.11 / 0.43 | ATCC CRL-1423 (CVCL_2909). Standard, widely available; its PDGFRA RNA (6.03) is high, so it is a Tier-A (RNA-matched) comparator despite being near-diploid. |
| Hs 860.T | ACH-001712 | 1.00 / 7.50 | 1.00 / 4.26 | DepMap obtained it from an academic lab (RRID CVCL_0957; name omitted); ATCC may list it (CRL-7519, **to confirm**). High KIT RNA — flag for any KIT/imatinib arm. |
| C396 | ACH-001818 | 1.00 / 6.77 | 1.00 / 0.63 | Academic-lab source per DepMap (CVCL_A1UX; name omitted); not in a public bank (per DepMap; unverified) — **to confirm**. |
| HS-Os-1 | ACH-002069 | 1.14 / 5.95 | 1.14 / 0.16 | RIKEN (RRID CVCL_8716); RCB number and availability **to confirm**. |
| OSA 1777 | ACH-001275 | 1.09 / 5.85 | 1.09 / 0.42 | Academic-lab source per DepMap (CVCL_ZV94; name omitted); not in a public bank (per DepMap; unverified) — **to confirm**. In RNAi. |
| CAL-72 | ACH-001715 | 1.48 / 5.02 | 1.48 / 1.23 | **DSMZ ACC 439** (RRID CVCL_1113). In GDSC. |

*Tier B — standard, widely available ATCC lines with lower PDGFRA RNA (2.0–3.9). All are near-diploid for PDGFRA but NOT at copy number ≈ 1 (note the real values below); keep them as a second comparator tier, not the primary contrast.*

| Line | DepMap ID | PDGFRA cn / RNA | KIT cn / RNA | Public bank? (to confirm) |
|---|---|---|---|---|
| SJSA-1 | ACH-000748 | 1.01 / 3.94 | 1.01 / 0.01 | ATCC CRL-2098 (CVCL_1697). |
| 143B | ACH-001001 | 1.25 / 3.23 | 1.25 / 1.52 | ATCC CRL-8303 (CVCL_2270). (Also the MTAP add-on line, §3.) |
| Saos-2 | ACH-000410 | 1.36 / 2.75 | 1.36 / **6.09** | ATCC HTB-85 (CVCL_0548). **Highest KIT RNA of any line here — flag or drop for any KIT/imatinib arm.** |
| U-2 OS | ACH-000364 | 1.39 / 2.05 | 1.39 / 0.00 | ATCC HTB-96 (CVCL_0042). Lower PDGFRA RNA. |
| HOS | ACH-000613 | 0.97 / 2.28 | 0.97 / 1.23 | ATCC CRL-1543 (CVCL_0312). Parental line of 143B — pick one, not both, to keep lines independent. |

Draft recommendation: weight the comparison group towards **Tier A** (RNA-matched) so expression is controlled, with a couple of Tier-B lines for breadth. Given the power limits in §2g, use as many comparators as the lab can run (six or more), not four.

**Positive-control line (assay validation).** Include **NCI-H1703** (lung; PDGFRA-amplified; ATCC **CRL-5889**, RRID CVCL_1490 — catalogue to confirm), a line reported in the literature to respond to PDGFR-blocking drugs. Without a line known to depend on PDGFRA, a null result cannot be told apart from an assay that simply cannot detect PDGFRA dependence — cycle 26 had no line known to respond *outside* the group it was testing, so it could not validate its assay this way. **Caveat:** NCI-H1703 was one of cycle 26's nine verdict lines, so the experiment is *not blind* for it; use it to validate the assay, not as evidence for the hypothesis.

**Provenance / identity, to settle before any dosing (flagged uncertainties):**
- Authenticate every received vial by STR profiling against the published RRID. (Osteosarcoma lines are a known source of mix-ups.)
- OS252, OS384 and several Tier-A comparators (Hs 860.T, C396, OSA 1777) are academic-lab lines per DepMap's source field, not catalogue lines; their acquisition, provenance and MTA terms are **unverified and to confirm**, and may pace the whole experiment. HS-Os-1 and NOS-1 are RIKEN lines; HuO9 is JCRB — import and MTA **to confirm**.
- If the academic-lab test lines (OS252, OS384) cannot be obtained, the experiment can still run on **MG-63 + HuO9** versus comparators — but by the pre-specified rule (§2g) a two-test-line design is **reported as descriptive only**, because the leave-one-out check would leave a single test line and the test group has essentially no between-line variance to estimate. Flag this to the owner as a real possibility.

### 2b. Compounds

Research-grade PDGFR/KIT inhibitors, chosen so the design can separate "blocks PDGFR" from "general sensitivity / off-target killing". All are **laboratory compounds for this experiment**; this is not a statement that any of them treats osteosarcoma, and imatinib specifically was tried in osteosarcoma trials and did not work. All three PDGFR tool compounds below (CP-673451, crenolanib, imatinib) also inhibit **PDGFRB**. PDGFRB copy number and expression are **not in the project table and must be measured per line** (added to §2f item 1); PDGFRB is a confounder for these three compounds, so a response cannot be attributed to PDGFRA without the knockdown/rescue arm.

- **Primary on-target tool (name one): CP-673451** — a preclinical PDGFRα/β-selective inhibitor; one of cycle 26's set-S compounds. The primary analysis (§2g) is specified on this one compound. *Caveat: it was among the noisiest compounds of its PRISM batch, so pilot its signal window carefully.*
- **A second selective PDGFR compound (confirmatory): crenolanib** (PDGFR/FLT3), to guard against one compound's idiosyncrasies.
- **A less-selective compound: imatinib** (ABL/KIT/PDGFRα/β), clinically familiar, broad, and directly comparable to cycle 26 and to the osteosarcoma-trial experience (where it failed).
- **Specificity control — a VEGFR-annotated inhibitor: fruquintinib.** *Important limit (do not overstate):* fruquintinib is **not annotated with, and is much weaker on, PDGFR and KIT** — it is not strictly "no activity", it has weak KIT activity. More importantly, its main target (VEGFR2/KDR) is barely expressed in these lines (KDR RNA below 1 in 24 of 25), so its curves may be flat regardless, and a "specificity" test against it could pass by default. Treat it as **one** comparator, not the whole specificity story.
- **Unrelated-mechanism compounds, full dose–response (NOT just a kill well): doxorubicin, plus one or two others of unrelated mechanism** (e.g., a standard cytotoxic and/or a kinase inhibitor with no PDGFR/KIT/VEGFR activity). These measure each line's *general* drug sensitivity, so a difference specific to PDGFR compounds can be distinguished from amplified lines simply being more drug-sensitive overall. This is the specificity backbone, given fruquintinib's weakness above.
- **Assay controls:** DMSO vehicle (normalisation) and a positive-kill agent (e.g., staurosporine) on every plate, to show the plate and readout detect killing (QC, not a specificity control).

Record lot, catalogue number, purity (expect ≥98%) and solvent for every compound; cap stock DMSO so final well DMSO is constant and ≤0.2%.

**KIT arm (optional):** OS252 and OS384 co-amplify and express KIT. There is **no clean KIT-selective-versus-PDGFR tool in set S** — quizartinib and pexidartinib both also inhibit PDGFR-family kinases, so they cannot separate KIT from PDGFRA. If a KIT arm is wanted, a genuinely KIT-selective compound is needed, and Saos-2 (very high KIT RNA) and Hs 860.T (high KIT RNA) should be handled carefully as they could confound a KIT contrast.

### 2c. Dose–response design

- **8–9 concentrations**, half-log (≈3.16-fold) dilutions, draft range **1 nM to 10 µM** (fit the full curve to 10 µM to estimate IC50/AUC).
- **The on-target window is ~1 µM and below.** Cycle 26's secondary analysis found the effect held at ≤1 µM and at ≈0.6 µM and below, "where these compounds are more likely to act through their intended targets." So specify a **low-dose (≤1 µM) read as a primary or co-primary endpoint**, not only the whole-curve AUC: potency within the on-target range is the within-line evidence the small sample must lean on.
- Each line × each compound × full curve. Fit to derive **IC50/GI50 and area under the curve (AUC)**, plus growth-rate–corrected metrics (§2d).

### 2d. Readout

- **Cell viability by ATP content (e.g., CellTiter-Glo)** or equivalent, but a **fixed-endpoint ATP readout is confounded by growth rate** (fast-growing lines look more "killed"). Therefore:
  - Include a **time-zero plate** (readout at the moment of dosing) and report **growth-rate–corrected metrics (GR50, GRmax)** alongside raw viability, so differences are not just differences in doubling time (which cycle 26 did not adjust for).
  - **Pre-specify serum/ligand conditions.** 10% serum supplies PDGF ligand; consider a **low-serum ± PDGF-AA/BB arm** so receptor signalling is actually engaged (an unmutated receptor needs its ligand — §1). Note that the DepMap lines use **different base media**; standardise per line and record it.
  - Because PDGFR blockade is usually **cytostatic, not cytotoxic**, add a **longer assay (7–10 day regrowth or clonogenic)** for a subset of lines; a 72–120 h ATP endpoint may miss a growth-slowing effect.

### 2e. Replicates

- **≥3 technical replicates per concentration per plate** and **≥3 independent biological replicates** (separate passages/days). **Technical replicates are not the unit of inference** — the unit is the cell line (and the biological replicate within it); analyse accordingly (§2g).
- Randomise or balance line/compound placement across plates to avoid edge/plate effects; include vehicle, positive-kill and time-zero wells on every plate; report Z′ or signal window.

### 2f. Controls — identity, amplification/expression, and target engagement

These are what make the experiment interpretable, and are the part cycle 26 could not do:

1. **Confirm the gene change in the actual vials.** Measure PDGFRA (and KIT) **copy number** (FISH or qPCR/ddPCR) and **expression** (total PDGFRA by immunoblot or qPCR) in every line as grown. Amplification/expression can drift with passage. **Also measure PDGFRB copy number and expression** per line — it is not in the project table and is a confounder for CP-673451, crenolanib and imatinib (§2b).
2. **Confirm target engagement.** In the amplified lines, show a PDGFR compound actually inhibits the receptor: **phospho-PDGFRA** (e.g., pY849/pY754) by immunoblot or ELISA, with total PDGFRA, after a short exposure (≈1–4 h) across several doses, ideally after PDGF-ligand stimulation; and downstream **pAKT / pERK**. **Match the phospho-PDGFRA IC50 to the viability IC50** — if viability falls only at doses far above where the receptor is actually blocked, the killing is off-target. This directly addresses cycle 26's gap. (Note for interpretation: in GDSC the in-pathway control lines *did* respond — eight of the nine BCR::ABL1 lines ranked between 2nd and 11th of 402 for imatinib, the ninth ~178th — so these compounds can reach their targets in a dish; what cycle 26 lacked was a line known to depend on *PDGFRA* outside the group it was testing.)
3. **Genetic arm (required to attribute any effect to PDGFRA).** Knock down PDGFRA with **≥2 independent siRNA/shRNA or CRISPRi reagents** in amplified vs non-amplified lines and read viability/growth. **Do not use cutting (nuclease) CRISPR for this**, because cycle 26 flagged an amplified-region artefact (the silent neighbour GSX2 scored as "dependent"), and cutting many copies in an amplicon causes copy-number/DNA-damage toxicity that mimics dependence. Ideally add a **rescue** with an inhibitor-resistant PDGFRA (e.g., the gatekeeper mutant T674I): if a resistant receptor restores growth under the inhibitor, the effect is on-target.
4. **Specificity controls** (VEGFR-annotated fruquintinib, with its limits; unrelated-mechanism cytotoxics as full curves) as in §2b.
5. **Assay-quality controls** (vehicle, positive kill, time-zero, positive-control line NCI-H1703) as above.

### 2g. Power, the statistic, and the pre-specified verdict rule (draft — finalise with the lab and an independent reviewer *before* any dosing)

**Power, stated plainly.** The unit of inference is the **cell line**. With **4 test vs 4 comparator lines**, a two-group comparison's 95% interval can exclude zero only if the observed difference is about **1.7 between-line SD** or larger (≈2 SD if one line is dropped in the leave-one-out check). So the amplified-vs-not comparison alone can reach "supported" only for a very large, textbook-sized effect — exactly cycle 26's warning at nine lines, worse here at four. A **reduced two-test-line design (MG-63 + HuO9 only) is, by the pre-specified rule below, descriptive only** — not because 2v6 can never exclude zero (arithmetically it can, near a 2 SD difference), but because the leave-one-out condition would leave a single test line and the test group has essentially no between-line variance to estimate, so the verdict rule cannot be applied honestly. Therefore the design must lean on **within-line evidence**: potency in the on-target range (≤1 µM), a phospho-PDGFRA IC50 matched to the viability IC50, and the genetic knockdown/rescue. Run more comparators if possible to improve the between-line arm.

**Primary analysis (specify exactly, in the pre-registration):**
- **One primary compound:** CP-673451. **One primary statistic:** a line-level linear model on the ≤1 µM potency summary (e.g., log GR50 or low-dose AUC), each line contributing one value per biological-replicate set, testing the mean difference between amplified and comparator lines, with a 95% CI; biological replicates nested within line.
- **Specificity as a pre-specified interaction contrast:** (amplified − comparator) difference for the PDGFR compound **minus** the same difference for the unrelated-mechanism compound(s) and the VEGFR-annotated control. A positive call needs the amplified-specific effect to be carried by the PDGFR compound, *not* shared with the general-sensitivity controls.
- **Co-primary / within-line:** target engagement (phospho-PDGFRA IC50 ≤ viability IC50 in amplified lines) and the genetic arm (knockdown reduces growth more in amplified lines; rescue restores it).

**Four pre-specified outcomes (matching cycle 26's rules; the assay-failed checks are read FIRST, as cycle 26's Step 0 is, before the group comparison is looked at):**
- **Assay failed (read first):** the positive-control line (NCI-H1703) is not sensitive to the on-target compound, OR no target engagement is detectable (phospho-PDGFRA not reduced), OR QC (Z′, signal window) fails. If any of these fires the result is not interpretable and no verdict is given. **No target engagement is an assay failure, not a negative result.**
- **Supported:** the group difference (amplified minus comparator) is **at least the pre-stated meaningful margin AND the whole 95% interval is on the more-sensitive side of zero**, AND the specificity interaction (PDGFR compound vs the general-sensitivity controls) favours the amplified lines, AND target engagement is confirmed, AND it holds under leave-one-out. Realistically reachable only with a large effect and enough comparator lines.
- **Refuted:** the **whole 95% interval lies on the no-effect side of the margin** — the meaningful effect is ruled out at the stated size.
- **Inconclusive:** anything else — explicitly including a group difference whose interval excludes zero but where the specificity interaction, the genetic arm, or the leave-one-out condition fails. **With 4v4 lines this is the most likely honest outcome and must be labelled as such, not spun as negative.**

State the meaningful-effect margin, the exact statistic and the model in advance; pre-register before any data are analysed (§5).

---

## 3. Optional add-ons the same lab could run (queue 14 and 15)

Same dish-based viability platform and readout, so the extra work over the main experiment is mostly cell lines and compounds (not a claim about price — §4).

- **Queue 14 — MTAP-selective PRMT5 inhibitor.** Does an MTAP-selective PRMT5 inhibitor kill MTAP-lost osteosarcoma lines more than MTAP-intact ones? **Caveat on feasibility (from cycle 5):** cycle 5 found **three** MTAP-lost osteosarcoma lines — **143B, HOS and HSOS1 (HS-Os-1)** — but **143B is derived from HOS (same patient)**, so there are in effect only **two independent MTAP-lost models** (143B/HOS, and HS-Os-1). This is a very small arm; say so rather than promising three to four lines each side. Needs an MTAP-selective PRMT5 inhibitor, and **MTAP loss re-confirmed in the vials** (copy number and protein) since it can drift. Follows cycle 5.
- **Queue 15 — PKMYT1 inhibitor.** Does a PKMYT1 inhibitor kill CCNE1-amplified osteosarcoma lines (OS526, OS457, OS186, NOS1) more than low-CCNE1 ones? Needs lunresertib or a research-grade PKMYT1 inhibitor and CCNE1 copy-number confirmation. Follows cycle 6. Note OS457, OS186, OS526 provenance is **to confirm** (academic-lab OS### lines, like OS252/OS384); NOS-1 is a RIKEN line.

Both are "propose only if the main experiment is already being set up" — they share equipment and protocol but each needs its own pre-registered verdict rule and its own power note. They are independent questions, not controls for question 39.

---

## 4. What kind of lab is needed; cost and time

**Capabilities (not names):**
- Routine mammalian cell culture for osteosarcoma lines at **BSL-2** (human tumour lines), with capacity for ~10 or more lines in parallel.
- **STR authentication** of received lines (in-house or outsourced).
- **Copy-number confirmation** (FISH or qPCR/ddPCR) and **expression** (immunoblot/qPCR).
- **Automated dose–response** with time-zero and growth-rate–corrected metrics: liquid handling, luminescence/absorbance plate reader, curve-fitting software; capacity for a longer-term (clonogenic/regrowth) assay.
- **Target-engagement** work: quantitative immunoblotting or phospho-ELISA for phospho-PDGFRA and downstream markers.
- **Genetic knockdown** (siRNA/shRNA or CRISPRi) and, ideally, a rescue construct — explicitly *not* nuclease-CRISPR knockout for the amplicon (§2f).
- Biostatistics for the pre-specified line-level analysis.
- Ability to handle academic-lab and foreign-bank lines under MTA.

This is within reach of a standard academic cancer cell-biology lab or a contract research organisation; it does not need animals, patients or specialist imaging.

**Cost and time — I cannot give a defensible price, so I will not invent one.** A credible figure needs a quote from the lab that would run it. **Cost drivers** to put in a request for a quote:
- Cell-line acquisition and MTAs (catalogue lines are routine; the academic-lab and foreign-bank lines may carry MTA negotiation time and cost that are **to confirm** and could dominate the schedule).
- Compounds (several research-grade inhibitors at purity and quantity for full curves across many lines).
- Consumables: assay plates and luminescent reagents (these scale with lines × compounds × doses × replicates × biological repeats, and the extra time-zero, low-serum ± ligand, and longer-assay arms add plates).
- Target-engagement reagents: validated phospho-PDGFRA and total-PDGFRA antibodies; immunoblot/ELISA consumables.
- Genetic-arm reagents (validated siRNA/shRNA or CRISPRi; rescue construct).
- STR authentication and copy-number/expression confirmation per line.
- Personnel time (usually the largest driver): protocol development, pilots (seeding density, dose range, serum conditions), the main runs, the genetic and target-engagement work, analysis and write-up.

**Time (a process-based estimate, not a quote):** once lines and reagents are in hand and authenticated, the dose-response plus target-engagement plus genetic work across ~10 lines and a handful of compounds is a matter of **weeks to a few months** of bench work (pilots → main biological replicates → confirmation). The realistic **critical path is acquiring and authenticating the lines**, especially the academic-lab and foreign-bank lines under MTA, which can take longer than the experiment itself. These ranges are judgement about the work, not quotes; treat a lab's written quote as the real number.

---

## 5. How the result would be published on the project's site

Follow the research engine's existing rules (see `PROCESS.md`, `RESEARCH_QUEUE.md`, and the cycle pre-registration pattern):

1. **Pre-register before the experiment runs.** Write a pre-registration (hypothesis; exact lines; compounds; dose design; readout and GR metrics; serum/ligand conditions; replicate plan; the power note, the primary compound and statistic, the specificity interaction, and the four-outcome verdict rule of §2g; the genetic and target-engagement criteria). Commit it, with the written-down predictions, to git **before** any data are analysed. **Note on the gate:** the quality gate checks the *commit order* of files, but it cannot see when bench data were actually read; so the pre-registration's commit order is the record, and the lab should **timestamp its raw data files** (and ideally deposit a hash) so the order is auditable in fact, not just in git.
2. **Independent review at the decision point** (the consultant rule): have a separate session / independent reviewer critique the plan before the lab is engaged, and record the advice and what was done about it beside the plan.
3. **Post the result whatever it shows** — supported, refuted, inconclusive, or assay-failed — as an engine-cycle-style report, with every cycle-26 caveat still visible and the new limits stated. Update queue question 39 to the result status. No result is buried.
4. **Data handling:** cell-line dose-response, target-engagement and knockdown data carry no patient information, so the aggregate results and per-line curves can be committed and published (unlike the registry/patient rules that bar per-patient tables). Confirm the lab is content to share raw per-line data.
5. **Family-facing text:** state plainly that this is cells in a dish, that it says nothing about any patient's treatment, and that none of these compounds is shown to help patients. Keep the osteosarcoma-line composite ranks (the exploratory per-line ranks disclosed privately in §6) **out of family-facing and home-page text**, as cycle 26's wording rule 11 requires. Name AI models only where the project's model-naming rule allows.

---

## 6. Exploratory per-line ranks (PRIVATE — for planning only; keep out of public/family text)

From `data/engine/cycle26/osteosarcoma_lines.csv`, labelled "one line, exploratory" there (PRISM set-S composite and GDSC set-S composite; lower rank = more sensitive). These are single-line readings from the public screens, not a test; the experiment is **not blind** for any line that already has a rank. The table below lists **every planned line that has a rank** (all the planned lines not listed — OS252, OS384, C396, Hs 860.T, HS-Os-1, OSA 1777, NCI-H1703 within this osteosarcoma table — have no entry in it).

| Line (role) | PRISM (of 467) | GDSC (of 664) |
|---|---|---|
| MG-63 (test) | **1** | **640** |
| HuO9 (test) | — | 60 |
| G-292 (comparator) | 92 | 565 |
| SJSA-1 (comparator) | 256 | 120 |
| U-2 OS (comparator) | 305 | 553 |
| HOS (comparator) | 72 | 651 |
| Saos-2 (comparator) | — | 644 |
| CAL-72 (comparator) | — | 327 |
| NOS-1 (queue-15 comparator) | — | 5 |

Two things to carry into planning:
- **The two screens disagree sharply for the same line.** MG-63 is 1/467 in PRISM but 640/664 in GDSC; G-292 is 92 vs 565; HOS is 72 vs 651. A single-screen rank is therefore a weak prior, which is exactly why the experiment exists.
- Ranks exist for lines on **both** sides of the contrast (some test, some comparator), so no rank should be read as pre-evidence for the hypothesis. The pre-specified, target-engagement-anchored, within-line design of §2 matters more than any one rank.

---

## 7. Open questions for the owner

1. **Funding:** what budget is available, and from where? The cost cannot be pinned without a lab's quote — is the plan to send this package out for quotes first?
2. **Lab:** approach an academic cancer cell-biology lab, or a contract research organisation? (Capabilities in §4; researcher names stay out of public text, so any named lab stays in private correspondence.)
3. **The academic-lab / foreign-bank lines (OS252, OS384, and several Tier-A comparators):** try to obtain them under MTA, accept the likely delay, or run a reduced design — accepting that a two-test-line design (MG-63 + HuO9) is reported as descriptive only by the §2g rule?
4. **Scope:** question 39 alone, or bundle the queue-14 (PRMT5) and queue-15 (PKMYT1) add-ons into one engagement to share setup?
5. **KIT arm:** include a genuinely KIT-selective compound (OS252/OS384 co-express KIT), or keep the experiment PDGFR-only for a cleaner read, given that set S has no clean KIT-vs-PDGFR tool?
6. **Who drafts and who reviews the pre-registration**, and does the independent-reviewer step happen before the lab is engaged?
7. **Timeline vs the December 15 session:** leave the session with a package ready to send for quotes, or with a chosen lab?
8. **How many comparator lines** to fund, given the power note (§2g) that four-versus-four can only detect a very large effect?

---

*Status: draft for expert critique. Cell-line numbers are from the repository's DepMap-derived table and `Model.csv`; catalogue numbers, provenance and availability marked "to confirm" are not yet verified with the vendors or source labs. No prices are stated because none can be defended without a quote.*
