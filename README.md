# SaaS Retention Economics: LatticeNorth

**Synthetic / Simulated Decision-Science Benchmark.** Which accounts should Customer Success contact when it can afford 75 calls, and at what intervention effect does that queue pay for itself?

## Decision

| Measure | Result |
|---|---:|
| Contact budget used | 75 accounts / $7,125 |
| Fixed-list break-even effect | 9.9% economics vs. 22.6% highest risk |
| Base modeled net contribution (18% effect) | $5,827 economics; $2,138 revenue exposure; −$1,448 highest risk |
| Operational scoring population | 644 eligible accounts of 1,185 paying accounts |

**Use the economics list as an experimental queue, not a proven intervention.** At the 6% low-effect scenario, the policy selects no accounts; at 18%, its modeled contribution exceeds spend. The fixed-list break-even effect is the fraction of would-be churners saved among accounts with a qualifying review trigger. It is not a cancellation probability reduction on every contacted account. Rankings may change when assumptions change. Under a uniform effect across actionable accounts, the expected saves equivalent at break-even is 0.85 for the economics list and 1.76 for the highest-risk list; account-specific values differ, so these are not guaranteed integer cancellation targets.

![Modeled net contribution by policy at 18% effect](figures/net.png)

![Break-even effect required for each fixed outreach list](figures/break_even.png)

## Why this approach matters
- The 90-day churn scores are from a chronological holdout. The forest's average precision was 13.5% vs. 8.0% churn prevalence (49/614), and its mean probability was 10.3%; the separation and calibration are modest.
- The policy ranks expected discounted contribution net of contact cost rather than treating risk or revenue at risk as avoidable losses.
- Budget, contact capacity, actionability and scenario assumptions are consistent across policies. A randomized pilot would estimate effect; historical predictions cannot identify incremental retention.

## Data schema overview
Seven raw relational tables contain 81,308 records. Across the 23 CSVs there are 93,852 rows, including repeated account snapshots and summary tables. Monetary amounts are USD. Original source documents and exact CSVs are preserved.

| File | Rows | Grain |
|---|---:|---|
| `data/processed/active_paying_accounts.csv` | 1,185 | One paying account as of score date |
| `data/processed/calibration_curve.csv` | 19 | One method × probability bin |
| `data/processed/commercial_history.csv` | 45 | One calendar month-end |
| `data/processed/evaluation_curves.csv` | 1,436 | One method × curve point |
| `data/processed/feature_importance.csv` | 25 | One model feature |
| `data/processed/historical_snapshots.csv` | 7,678 | One eligible account × historical snapshot |
| `data/processed/test_predictions.csv` | 614 | One holdout account |
| `data/processed/test_segments.csv` | 8 | One selected-model evaluation segment |
| `data/processed/top_k.csv` | 9 | One method × review capacity K |
| `data/raw/accounts.csv` | 1,700 | One fictional company account |
| `data/raw/invoices.csv` | 18,035 | One invoice |
| `data/raw/monthly_usage.csv` | 33,496 | One account × reporting month |
| `data/raw/retention_interactions.csv` | 2,080 | One logged customer-success contact |
| `data/raw/subscription_events.csv` | 4,206 | One contract lifecycle event |
| `data/raw/subscriptions.csv` | 3,221 | One paid contract version |
| `data/raw/support_tickets.csv` | 18,570 | One support ticket |
| `data/scoring/customer_risk_scores.csv` | 644 | One operationally eligible scored account |
| `data/scoring/effect_scenarios.csv` | 9 | One policy × assumed effect case |
| `data/scoring/highest_revenue_exposure.csv` | 75 | One account selected on gross revenue risk |
| `data/scoring/highest_risk.csv` | 75 | One account selected on churn risk |
| `data/scoring/operational_features.csv` | 644 | One eligible account at scoring date |
| `data/scoring/priority_accounts.csv` | 75 | One account selected using modeled net contribution |
| `data/scoring/strategy_comparison.csv` | 3 | One default outreach policy |

Source: [Reason & Result case study](https://reasonandresult.com/case-studies/latticenorth-customer-retention/) and [original downloadable ZIP](https://reasonandresult.com/wp-content/uploads/rr-evidence/latticenorth/latticenorth-retention-data.zip). The corpus describes a fictional company generated for reproducible methods. The historical decision was evaluated at 2026-06-30; the forward-looking queue was scored at 2026-09-30. This notebook re-evaluates supplied predictions rather than refitting the churn model. The modeling sources and assumptions are documented in the source ZIP.

## Reproduce

From the repository root in Python 3.12:

```bash
python -m pip install -r requirements.txt
python src/run_notebook.py
```

Open the source notebook in Jupyter or run it on Kaggle with the matching dataset attached. All core economics are recomputed from CSV data, with results checked against the published policy table. No saved model binary is loaded.

## Licensing
Original portfolio analysis code only: MIT, copyright 2026 Farinam Foghi ([LICENSE](LICENSE)). Source documents, source data, notebook prose, outputs, figures and third-party material are not licensed by that notice. The original synthetic CSVs are dedicated to the public domain by their owner under [CC0 1.0 Universal](data/DATA_LICENSE.md). Dependencies, including Farinam Lab, retain their own licenses.

## Links
[Interactive case study](https://reasonandresult.com/case-studies/latticenorth-customer-retention/) · [Farinam Lab on PyPI](https://pypi.org/project/farinam-lab/)

[Kaggle dataset (CC0 1.0)](https://www.kaggle.com/datasets/farinamfoghi/saas-retention-economics). [Executed notebook on Kaggle](https://www.kaggle.com/code/farinamfoghi/saas-retention-economics-outreach-policy) is now public and displays its saved successful hosted run. The complete data and analysis are available in this repository.
