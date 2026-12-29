# For John: one-page summary

*Updated December 29, 2026. An open, independent analysis of osteosarcoma research, built from public data by a family member working with frontier AI models, then checked claim by claim by separate frontier-AI review passes. The AI models were mainly Claude Opus 5.5 and Claude Fable 5.2, made by Anthropic; each has done both work and checks, and a check may run on the same model that did the work. No human expert has reviewed it yet; it is not peer-reviewed, and not medical advice. Methods and limits: [HOW_THIS_WAS_MADE.md](HOW_THIS_WAS_MADE.md).*

## Why this exists

Survival for osteosarcoma that has spread or come back has barely changed since the 1980s. A great deal of research exists, but it is scattered across papers, trial registries and grant records. We connected them to look for what has been missed.

## What we found

**Labels:**
- **Confirmed:** checked against original sources and recomputed from data.
- **Lead:** supported by evidence, but needs a scientist to test it.
- **Hypothesis:** a reasoned idea, not yet tested.

1. **Trials mostly fail to finish, not to work.** *Confirmed.*
   - Of 14 osteosarcoma-only trials that had stopped or paused early by mid-November 2026, 10 or 11 did so mainly for poor recruitment and only 1 or 2 for lack of efficacy. Across all 99 stopped trials that include osteosarcoma, most of them testing drugs in several cancers, it was 44 against about 5–9.
   - About four decades of ClinicalTrials.gov records hold 27 randomized trials devoted to osteosarcoma alone.
   - A Children's Oncology Group preprint of 99 patients whose lung-only relapse was surgically removed concludes that only randomized trials will be able to show modest gains in that setting. Its figures are in the [research landscape report](reports/Osteosarcoma%20research%20landscape%20and%20gaps.md).
   - [Trials report](reports/Osteosarcoma%20clinical%20trials%20landscape.md)
2. **Kinase-inhibitor pills: active, but briefly.** *Confirmed; who benefits is a Lead.*
   - In relapsed disease, VEGFR2-blocking pills keep about half of patients (41–53%, depending on how one trial is counted) free of progression at four months, against about 14% for the other drugs tested apart from standard relapse chemotherapy, but the effect fades within months. Standard relapse chemotherapy also reaches 42–66%.
   - In open data from 81 tumours at diagnosis, about a quarter carry extra copies of the pills' target genes by our main definition (at least twice the tumour's average copy number) and nearly half by a looser one (one US cancer-centre cohort reports at least 40%). No study has checked whether those patients are the ones who benefit.
   - Past trials gave these pills to about 320 patients (counting those who crossed over from placebo or chemotherapy), enough to test whether amplified tumours stay controlled longer on the pill; proving the pill is what helps would need more randomized patients than exist.
   - [Kinase-inhibitor report](reports/Why%20kinase-inhibitor%20pills%20work%20in%20osteosarcoma.md) · [Copy-number report](reports/Copy-number%20changes%20and%20the%20kinase-pill%20biomarker.md)
3. **The weeks after surgery may be the moment to block inflammation, not boost immunity.** *Hypothesis.*
   - In mice, lung tissue triggers IL-1, IL-6 and IL-8 signals that help osteosarcoma colonize the lung, and blocking them reduced metastasis.
   - A canine trial that instead boosted immunity after amputation did worse than historical controls.
   - Approved IL-1 and IL-6 blockers have no registered efficacy trial in osteosarcoma on ClinicalTrials.gov.
   - Against the idea: a large trial of IL-1 beta blockade after surgery for lung cancer, in 1,382 patients, did not improve disease-free survival. That drug blocks IL-1 beta, not the IL-1 alpha that starts the osteosarcoma circuit, so it is not a direct test, but it is the biggest test of this approach after cancer surgery so far.
   - In 186 pet dogs, tumour inflammation RNA did not go with faster relapse ([cycle 21](reports/Engine%20cycle%2021%20-%20in%20186%20more%20pet%20dogs%20do%20the%20leads%20go%20with%20faster%20relapse.md)). This tested the tumour, not inflammation after surgery.
   - [Lung metastasis report](reports/Stopping%20lung%20metastasis%20in%20osteosarcoma.md)
4. **FAK and DKK1 are the best-supported untested drug targets.** *Lead.*
   - Blocking either reduced lung metastasis in small mouse studies.
   - Dog programmes for both are listed or planned; their results are not yet public. In two groups of pet dogs (59 and 186), neither gene's tumour RNA marked faster relapse (cycles 13 and 21); this does not test whether blocking either helps.
   - A screen of 2,400 approved and late-stage drugs adds two weaker ideas: AKT blockers, two of which slowed all six osteosarcoma mouse models tested but shrank none, and CXCR4 blockers, whose mouse results are mixed and whose patient studies disagree on direction.
   - [Brief](briefs/Brief%20-%20pet%20dog%20trial%20of%20FAK%20or%20DKK1%20blockade.md) · [Approved drugs](reports/Approved%20drugs%20worth%20testing%20in%20osteosarcoma.md)
5. **One antibody-drug conjugate slowed relapsed osteosarcoma in a randomized trial, and LRRC15 is now confirmed as protein.** *Lead.*
   - A B7-H3 conjugate beat chemotherapy in a randomized phase 3 in relapse (5.5 against 1.4 months without progression), with heavier side effects. It was one open-label trial in China; whether it helps people live longer is not yet known.
   - Our screen of 88 tumours against normal tissues ranked LRRC15 top; three studies have stained it as protein in patient tumours, and three registered treatment trials target it (one only for relapsed osteosarcoma, which takes patients from age 12 after a first, adults-only group), plus an imaging study.
   - PTK7 ranked high too, but no series of patient tumours has been stained for it, and its drug trials are for adults only and do not name osteosarcoma.
   - [Surface targets](reports/New%20surface%20targets%20for%20osteosarcoma.md) · [What's new](reports/Whats%20new%20in%20osteosarcoma%20research.md)
6. **Part of the literature is unreliable.** *Confirmed.*
   - Since 2010, 8.7% of microRNA-type osteosarcoma papers have been retracted, against 1.0% of other papers.
   - We flag which genes' evidence leans on that kind of paper.
   - [Risk flags](reports/Evidence%20risk%20flags%20for%20osteosarcoma%20genes.md)
7. **Funding is thin.** *Confirmed.*
   - NIH spent about $18 million on osteosarcoma-focused grants in 2025. Over 2015–2025 it spent about half as much on osteosarcoma ($108 million) as on neuroblastoma ($212–227 million).
   - The areas flagged above as gaps get the least.
   - [Funding report](reports/NIH%20funding%20for%20osteosarcoma.md)
8. **Testing ideas against data.** *Results.*
   - Since November 24 the project has run 26 research-engine cycles, each planned in writing and committed before its analysis was run. Most were inconclusive or refuted. Of the biological questions, five results met their "Supported" rule. One is MYC and chemotherapy response (cycle 15), modestly; a direct test of MYC copy number in 50 new patients (cycle 22) and a test of MYC RNA in 18 new patients (cycle 24) were both inconclusive, so it is still unreplicated. An independent test of 9p21 loss, the strongest lean in cycle 22, in 66 patients from two European cohorts (cycle 23) was also inconclusive: it pointed the same way, more weakly, and the two cohorts disagreed. Two more come from 186 pet dogs (cycle 21): tumours with more macrophage or T-cell signal went with slower relapse, a pattern the source paper had already reported, so these were not blind tests; this says nothing about treatment. In the same dogs, the tumour inflammation score linked to item 3 was refuted, though it measured the tumour, not inflammation after surgery. The last two come from cancer cells grown in a dish, mostly not osteosarcoma (cycle 26, a re-analysis of screens that other laboratories ran; both underpowered by the project's rule, with estimates that overstate the true effect): in two overlapping groups of nine lines, mostly lung and brain, lines with an amplified and switched-on PDGFRA or KIT gene were more sensitive to compounds that block those proteins (not the VEGF-receptor-blocking pills of osteosarcoma trials; one of them, imatinib, was tried in osteosarcoma and did not work), and lines with an amplified and switched-on PDGFRA had a lower RNAi score for PDGFRA (a test not blind at project level, since cycle 8 had looked at a related pair). But specificity was not shown, a second laboratory did not see the drug effect, and only two of the nine lines in the RNAi test reached the usual level for needing the gene; no patient was studied, so this is a reason for a direct experiment in osteosarcoma lines, not a finding about patients. LRRC15 (cycle 11) met its "Maintained" rule on a measure that proved unstable. A single-cell look at which cells carry the RNA for target genes (cycle 25) could not tell whether LRRC15 or CD276 RNA is higher in tumour cells or in the surrounding connective-tissue cells (10 patients; inconclusive), but found VEGFR2 RNA in blood-vessel cells and not above background in tumour cells. The trial counts (cycles 4, 7, 12 and 16–19) are listed in the Research Queue.
   - Early trials of new cancer drugs rarely take teenagers: 78 of 1,434 early-phase solid-tumour trials recruiting or about to recruit accept 12- to 17-year-olds. Across trials of all statuses worldwide, 5% of those started in 2020–2024 accepted teenagers, against 11% of those started in 2014–2018. The number accepting teenagers was about the same (99 and 102); the total more than doubled. Among adult trials with a US site (stated minimum age 12 or over) the share was 2.9% in both periods (16 of 551, then 25 of 877; too few to rule out a real change; not planned in advance).
   - None of the markers behind the leads was convincingly linked to survival in 89 young patients, in a small study that could miss modest links.
   - [Research Queue](RESEARCH_QUEUE.md) · [Survival test](reports/Do%20the%20leads%20predict%20survival.md)

## What we're asking for

1. **A sarcoma scientist to review this work** and tell us what is wrong or useful.
2. **Groups holding stored samples** from relapsed-osteosarcoma kinase-inhibitor trials (SARC024, REGOBONE, OLIE, OAIE, CABONE, ADVL1622, ITCC-050), to test whether gene amplifications predict benefit.
3. **Comparative oncology groups,** to discuss a post-amputation pet-dog study of IL-1 or IL-6 blockade, and to say whether the listed canine FAK study has enrolled dogs and what it has found.
4. **Groups with osteosarcoma tissue arrays,** to stain paired primaries, lung metastases and relapses for LRRC15 and PTK7, and LRRC15 trial sponsors, to publish their screening data.
5. **Trial sponsors** with unreported osteosarcoma trials, to make their results public.
6. **Consortia such as FOSTER and COG,** to use, correct and extend the pooled control dataset.

**Contact:** [open an issue on GitHub](https://github.com/mgegen15-dev/For_John/issues).

**Full ranking of leads:** [Ranked leads and research partners](reports/Ranked%20leads%20and%20research%20partners.md)

*In memory of my little brother and best friend, John.*
