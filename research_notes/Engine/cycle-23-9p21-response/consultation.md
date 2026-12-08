# Engine cycle 23: second-model consultation on the plan (December 8, 2026)

*Under the model protocol, the second frontier AI model reviewed the draft pre-registration before it was committed and before any copy-number value was compared with response. Its advice, relayed by the coordinating session, and what was done about each point follow.*

## Recommendation

Run the cycle, with the required changes below.

## Required changes and what was done

| # | Advice | Done |
|---|---|---|
| 1 | Make built-in check 1 a gate: if the 9p21-window Spearman against the Leiden authors' per-marker log2 ratios is below 0.8, cap H1 at "Inconclusive" | Done. "Built-in checks" and "Verdict rules" say so; the gate is also recorded in `thresholds_fixed_before_processing.txt`. |
| 2 | "Refuted" must also hold without the near-flat (low-purity) arrays; any refutation worded "as measured" | Done. Verdict table and its notes. |
| 3a | Focal measure: minimum of a 25-marker running median within CDKN2A ±100 kb | Added as part of secondary analysis 7 (156 markers in the window). |
| 3b | Flat-array status against response | Added as secondary analysis 11 (2 × 2 per cohort, Fisher, Mantel–Haenszel). |
| 3c | 9p21 window SD in flat arrays as a noise floor | Added as secondary analysis 12, for the region value and the focal measure. |
| 4a | Disclose that the Munich abstract (PMID 25848766) names CDKN2A as possibly prognostic in this cohort (already in `data/literature/osteosarcoma_pubtator.jsonl`) | Done. Both abstracts were read from that file and are disclosed in the plan's header. The Munich abstract lists "EZR, CDKN2A, MAP3K5" as genes "with possible prognostic significance in OS for further investigation". Neither abstract reports copy number against chemotherapy response. |
| 4b | Disclose that the Leiden abstract reports that genomic instability predicts metastasis-free survival | Done; plan header. Secondary analysis 8 already adjusts for genome-wide copy-number spread. |
| 4c | Disclose that 29 Leiden patients are in GSE42352 | Done; "Overlap with cohorts already used". |
| 4d | Say that the meta-analysis with cycle 22 pools unlike SD scales | Done; secondary analysis 2 now calls the pooled estimate descriptive. |
| 4e | Say that Munich has no built-in validation | Done; after the built-in checks. |
| 5 | State the rule for non-convergence or separation | Done; "Effect and model". The trigger is no convergence in 100 iterations, or any |coefficient| or SE above 10. The fallback is Firth's penalised likelihood with profile intervals. If Firth also fails: not estimable, and "Inconclusive". |
| 6 | Disk: CEL and signal files to `/dev/shm` via `--dest`; `fetch.py` fails if the manifest is missing and removes `.part` files | Done and tested. Without `--dest`, CEL commands stop. With the manifest absent, the script stops. A file that is missing from the manifest or does not match it is deleted and the script stops. `.part` files are removed on success or failure. |

## Predictions

| | First set | Consultant's view | Final | Changed? |
|---|---|---|---|---|
| P60 (H1 supported) | 30% | Slightly high; would say 25% | **25%** | Yes |
| P61 (9p21 RNA score tracks 9p21 copy-number loss, ρ ≥ 0.5) | 40% | Would say 30%, because CDKN2A RNA follows RB1 status | **30%** | Yes |

**Reasons for accepting both.**
- **P60.** Cycle 22's 2.56 is probably inflated, and the new gate adds a second way to miss "Supported".
- **P61.** Tumours that have lost RB1 can express CDKN2A highly without any 9p21 change (general knowledge). Half of the RNA score is CDKN2A, so the score can track copy number poorly even if MTAP RNA tracks it well. The first estimate did not weigh this.
