# Legacy audit: `reports/Ranked leads and research partners.md`, `reports/Osteosarcoma clinical trials landscape.md`

Auditor: f2 (second-model re-check, PROCESS.md rule 2). Date: December 8, 2026. Nothing in the repo was edited; scripts were run only on a scratch copy.

## Method

**Recomputed from the repo's data**

- `data/osteosarcoma_trials.csv`, `data/osteosarcoma_trials_flags.csv`, `data/osteosarcoma_trials_publications.csv`, `data/osteosarcoma_posted_outcomes.csv`, with an independent pandas pass and by re-running `tools/trial_analysis.py` on a scratch copy (its regenerated flags file is identical to the committed one).
- Every count in the trials report was reproduced: 758 studies / 603 interventional; 98 osteosarcoma-only, 10 bone-sarcoma, 495 basket; 27 randomized osteosarcoma-only; 99 stopped (65 / 26 / 8; 83 / 14 / 2 by scope); the stop-reason table (44, 20, 9, 8, 7, 7, 2, 2); osteosarcoma-only 11 / 1 / 2; multi-cancer 31 against 6 flagged (4 to 7 by the text's reading); patients 1,967 = 1,853 + 108 + 6, 1,813 actual in 63 trials + 154 estimated in 2; suspended 1,521 (1,122 AOST2032); the whole period table; China 0 of 64 and US 131 of 384; endpoints 79 trials (40 / 20 / 16 / 4 / 14; overall survival sole endpoint in 2; the four NCT numbers); 23 trials / 949 patients, 6 with unknown status, 21 / 806 after removing the two found published; 45 US trials / 4 without results; 147 with results, 92 completed, 117 with efficacy outcomes; 400 + 362 + 160 + 158 = 1,080.
- Cross-report numbers quoted in the leads report were checked against the report they cite: pooled control dataset (52.5%, 41.4%, about 14%, IE 42–66%), copy-number report (23.5%, 46.9%, MYC 26 of 81, MDM2 2 of 81, about 320 patients, 97% power, 242), survival report (MYC HR 1.18 and 1.45, AKT2 q = 0.20, LOH), repurposing screen (45.9, 84.4, 69.3 / 68.2 / 61.7), risk flags (IL-6 6 of 178, 8%; IL6R high; AKT1 elevated), dog-genome scope (743 / 747 / 91 / 55), engine cycles 2, 11, 13, 15, 21 and 22.

**Fetched from sources (December 8, 2026)**

- ClinicalTrials.gov API v2: all 36 NCT numbers named in the two files (status, dates, enrolment, ages, sponsor, why-stopped, results flag), plus searches for PTK7, LRRC15, and osteosarcoma with anakinra, tocilizumab, canakinumab, siltuximab, capivasertib, mavorixafor, plerixafor, SX-682, reparixin, ladarixin, navarixin, defactinib, DKN-01, caplacizumab, abciximab and eflornithine/DFMO.
- PubMed E-utilities: abstracts of all 52 PMIDs cited in the two files, plus searches for newer publications of the "unreported" trials (ZKAB001/socazolimab, lithium, Endostar, GLATO2017, inhaled lipid cisplatin), LEOPARD osteosarcoma results, the COG 99-patient benchmark, and the dated PubMed counts. Europe PMC for the unreported trials' NCT numbers (two of six queries returned before the service stopped answering; PubMed searches cover the rest).
- NIH RePORTER API: the grants named as partners.

**Could not check, and why**

- Numbers labelled (paper, full text) that are not in the abstract: anakinra mouse doses (PMID 40882022), DKK1 2 of 10 against 7 of 9 (PMID 39805917), defactinib 2 of 6 against 6 of 6 (PMID 37013056), PTK7 xenograft staining (PMID 37343516), O'Reilly H-score 113.5, OAIE/OLIE survival figures, the quotes from PMID 40882022. Full texts were not fetched; the abstracts are consistent with each claim, and earlier audits (B, M) record full-text checks for OAIE and OLIE.
- The MYC mouse preprint (bioRxiv 2026, no identifier given in the report) and the socazolimab cervical-cancer approval.
- Colorado State web listings (press-release level; the report already says status not confirmed).
- ARTEMIS-011 "in measurable disease": not stated in the abstract, which is the only text the label claims.
- "21 mTOR trials": my keyword count of the trials file gives 20; the exact drug list behind 21 is in the repurposing report's script, so I treat this as agreement within method.

## Findings

**1. STALE — Ranked leads, lead 4, Partners.**
Quote: "Albert Einstein College of Medicine's DKK-1 metastasis programme (NIH R01 CA262802, funded through June 2026; registry)."
Problem: the page lists this as a current NIH-funded partner, but the grant has ended. NIH RePORTER (December 8, 2026) gives project end date June 30, 2026, latest award fiscal year 2025, `is_active: false`.
Suggested: "Albert Einstein College of Medicine's DKK-1 metastasis programme (its NIH grant, R01 CA262802, ended in June 2026; registry)."

**2. ERROR (small) — Ranked leads, lead 1.**
Quote: "tocilizumab appears only in an adult sarcoma immunotherapy combination trial (NCT04616248) whose endpoints are safety and dose (registry)."
Problem: NCT04616248 is not a sarcoma trial. Its official title is "…in Patients With Unresectable and Metastatic Solid Tumors With Injectable Palpable Disease"; its conditions are breast cancer, melanoma, cutaneous squamous-cell, Merkel-cell and basal-cell carcinoma, and soft-tissue and bone sarcoma. Tocilizumab is given only in Cohort B. The rest of the sentence is right (adults, phase 1, primary outcomes adverse events and maximum tolerated dose; active, not recruiting; the only osteosarcoma-condition hit for tocilizumab, and anakinra has none).
Suggested: "tocilizumab appears only in an adult phase 1 immunotherapy combination trial in several solid tumours, bone sarcoma among them (NCT04616248), whose endpoints are safety and dose (registry)."

**3. OVERSTATEMENT — Ranked leads, lead 1.**
Quote: "The drugs are approved and inexpensive: anakinra (IL-1) and tocilizumab (IL-6), the latter available as biosimilars."
Problem: a parent can read "approved" as approved for this use; neither is approved for osteosarcoma or any cancer. "Inexpensive" carries no source or label, and neither biologic is cheap in absolute terms.
Suggested: "Both drugs are approved for other diseases, not for osteosarcoma: anakinra (IL-1) and tocilizumab (IL-6), the latter also sold as biosimilars."

**4. OVERSTATEMENT (mild) — Ranked leads, leads 2 and 7 (ARTEMIS-011).**
Quotes: lead 2, "a B7-H3 conjugate beat chemotherapy in a randomized trial (ARTEMIS-011, lead 7)"; lead 7, "A randomized phase 3 has now shown benefit in relapse and is published".
Problem: the benefit shown is progression-free survival only. The abstract (PMID 42933637) says overall survival data were immature (HR 0.51, 95% CI 0.21–1.23) at a median follow-up of 7.1 months, in patients after two or more prior lines, with grade 3 or worse treatment-related events in 93% against 83%. The PFS and serious-event figures in lead 7 are correct. Lead 7 also says the trial was "in measurable disease", which the abstract does not state (label: abstract only).
Suggested, lead 2: "a B7-H3 conjugate lengthened progression-free survival against chemotherapy in a randomized trial (ARTEMIS-011, lead 7)".
Suggested, lead 7: "A randomized phase 3 has now shown longer progression-free survival in relapse and is published: … HR 0.33 (95% CI 0.20–0.55); overall survival data were not yet mature (HR 0.51, 0.21–1.23); serious treatment-related events in 64% against 29% (paper, abstract only; …). It was open-label, run only in China, in patients with two or more prior lines of treatment, but it shows…" (drop "in measurable disease" unless read in the full text).

**5. INCONSISTENCY — Ranked leads, lead 11.**
Quote: "Beyond these, about 21 finished trials with about 810 patients have no results we could find".
Problem: the trials report was corrected on December 2 to say these trials "ended, or were due to end", because 6 have unknown status. All 6 are among the remaining 21 (recomputed: 10 completed, 5 terminated, 6 unknown; 806 patients).
Suggested: "Beyond these, about 21 trials that ended, or were due to end, with about 810 patients have no results we could find".

**6. STALE — Ranked leads, Suggested order, item 1.**
Quote: "pull osteosarcoma results out of sarcoma "basket" trials to enlarge it;"
Problem: listed under "Do now", but already done. The pooled control dataset says it was "extended with … osteosarcoma cohorts pulled out of basket trials" (33 rows, 16 basket trials, about 400 patients), and lead 3 of this same report describes the dataset as holding "osteosarcoma arms from basket trials".
Suggested: delete the line.

**7. STALE — Trials landscape, Next steps, item 3.**
Quote: "Step 2 of the plan: extract claims from the osteosarcoma literature and link them to these trials and to the NIH grants."
Problem: done. `reports/Osteosarcoma literature map.md` opens "Step 2 of the For John dot-connecting plan" and links each gene to the 603 trials and the NIH grants.
Suggested: "Step 2 of the plan is done: `reports/Osteosarcoma literature map.md`."

**8. MINOR — both files, header dates.**
Quotes: trials report, "Last revised November 14, 2026, after an independent audit; JCOG0905 note added November 19, 2026."; leads report header ends "…and on November 28, 2026 with later research-engine and survival-test results after an independent check."
Problem: both change logs record later changes to numbers and claims (trials report: December 2; leads report: December 2 and December 7). A reader takes the header as the date the facts were last checked.
Suggested: add "; updated December 2, 2026" (trials) and "; updated December 2 and 7, 2026" (leads).

**9. MINOR — Ranked leads, change log, December 2 (weekly audit).**
Quote: "The stopped-trial figure in lead 13's context now says the trials include osteosarcoma".
Problem: that figure is in lead 7 (the randomized-trial lead). Lead 13 is AKT blockers and has no stopped-trial figure.
Suggested: "The stopped-trial figure in lead 7 now says…".

**Notes that need no change** (dated statements that have moved, as expected)

- "PubMed returns 11 papers for "LRRC15 AND osteosarcoma" (registry, November 19, 2026)": 12 on December 8. The new one (PMID 43125421) is a mouse study of an LRRC15 radio-antibody; it changes no claim. "PTK7 AND osteosarcoma" is still 1; capivasertib/AZD5363 with osteosarcoma still 0.
- K08 CA201638 "2016–2020": those are its funded fiscal years; RePORTER's project end date is June 2022. Fine as written.
- AOST2032 (NCT05691478): overall status RECRUITING, last update posted November 25, 2026; 201 of 205 sites still marked suspended on December 8. The trials report's note is still accurate.
- NCT07046923 (LY4175408) is now "active, not recruiting"; the report states no status for it, and the record does describe a conjugate targeting PTK7-expressing cells.
- An observational Peking University study (NCT06776198, not yet recruiting, record untouched since January 2025) mentions trying "LRRC15 ADC" after progression. It is not a treatment trial of a named LRRC15 drug, so "three treatment trials" stands.

## Checked and correct

**Trials landscape**

- Every count listed under Method.
- Registry facts: CabOSTar (10 patients, "ongoing recruitment challenges"); robatumumab (219, "strategic reasons", has results); Iovance TIL (5 patients, why-stopped quote); NCT00752206, NCT01313884, NCT03468075, NCT01258634 stop reasons; the five unknown-status trials (enrolment, start, last update, sponsors, none with results; ZKAB001 last updated April 2020); thiotepa (44, completed 2018), intra-arterial cisplatin (99, completed 2019), GLU 1 (34, terminated 2015), OsteoREC2015 (7, terminated 2019); FOSTER platform (recruiting, started October 2026, 530); three DFMO trials open to osteosarcoma are recruiting.
- Papers (abstracts): GLATO 2006 (296 randomized, 61% against 64%, P = 0.395; age 30 or under); thiotepa (66.7% against 50.0%, HR 0.83, P = 0.61); intra-arterial cisplatin (48 against 51, P = 0.34 and 0.17, retrospective); ZKAB001 phase 1/2 (21 patients, 71.4% at 24 months); JCOG0905 (51 / 52, HR 1.05 and 1.48 with the stated intervals, 9 against 0, jRCTs031180126).
- No newer publication found for the four "unreported" randomized trials or the inhaled lipid cisplatin phase 2.

**Ranked leads**

- Trial statuses and ages: Lu-TARGO (recruiting since February 2026; age 12 except first, adult-only cohort); SOT106 (not yet recruiting; age 12 after first adult dose levels); ZL-6201 (recruiting, adults); NCT07272642 (not yet recruiting, Radiopharm Theranostics, "LNTH-2403 (177Lu-DOTA-DUNP19)"); three active PTK7 conjugates (HWK-007, KIVU-107, DAY301), IDE034 recruiting, all adults-only, none naming osteosarcoma; cofetuzumab NCT04189614 terminated; CabOSTar results posted October 29, 2026 with the "not performed" wording; saracatinib dates and 38 enrolled; LEOPARD primary completion January 2027; NCT03244020 (2,868, enrolling by invitation, completion July 2028, adults, pelvic or lower-limb surgery, primary bone sarcoma cohort); admilparant phase 3 trials; NCT03612466 withdrawn with 0 enrolled; NCT01650090 (28, completed 2018, no results); NCT01748721 (27).
- No registered osteosarcoma trial of anakinra, capivasertib, mavorixafor, SX-682, reparixin, ladarixin, defactinib or DKN-01.
- Papers (abstracts): COTC030; CANOPY-A (1,382; HR 0.94, 0.78–1.14); canine necropsy study (15 dogs); MSK cohort (66 patients, MDM2 9, "at least 40%", VEGFA 14); MYC (105 patients, 27% against 74%, HR 3.4); COG benchmark (12% of 96; 20%, 10–34%, of 42); Chou preprint (99 patients, 22%, 15–31%, 14–29%, both quotes; still a preprint); denosumab 10 of 38 and dinutuximab 11 of 39; ARTEMIS-011 PFS and serious-event figures; saracatinib (37 analysed, 19.4 against 8.6 months, P = 0.47); Shulman 2018 (57%); LEOPARD/COG validation in Ewing sarcoma only; Cui 2020 (63 of 69; 51 of 69 = 74% at 2+ or 3+); workshop statement on LRRC15; cofetuzumab neutropenia 25%; AKT xenograft panels (6 of 6, no objective responses); p53 dependence; CXCR4 papers (63% of 47; 33% against 67% in 30; 50% reduction only with pre-treatment; 223-tumour study pointing the other way; K7M2 amputation at 30 minutes); platelet-axis papers; MORAb-004 papers.
- NIH RePORTER: R01 CA260178, U01 CA199221, R37 CA303990 (to August 2030), R21 CA286523 (to December 2027), R37 CA244355 and K08 CA290061 are as described.
- Consistency with SUMMARY.md, README.md, RESEARCH_QUEUE.md and the engine-cycle and survival reports: no conflict found beyond finding 5. Later results from cycles 2, 11, 13, 15, 21, 22 and the survival test are quoted correctly, and each is framed as not changing the lead's score.
- Wording rules: no AI model or company named, no "not a scientist", no "died". No researcher is named as a partner (paper citations give first-author surnames only).
- Evidence labels match what could be checked; the summary states "none is a treatment recommendation".

## Verdict per file

- `reports/Ranked leads and research partners.md`: **clean after fixes 1, 2, 3, 4, 5, 6** (8 and 9 are housekeeping). No headline number is wrong.
- `reports/Osteosarcoma clinical trials landscape.md`: **clean after fix 7** (and the header date in 8). Every number reproduces and every named trial's status is current.
