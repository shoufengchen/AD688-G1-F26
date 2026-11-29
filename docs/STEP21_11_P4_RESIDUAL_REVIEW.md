# M02 Step 21.11 — P4 Residual Role Review

**Status:** Final priority-group duty review before false-negative audit. Final career membership is **not yet frozen**.

## Evidence checked

- **11 title variants / 15 source postings** among P4.
- **7** postings have readable BODY/HTML_DESCRIPTION_TEXT and were checked.
- **8** lack a usable description, including potentially relevant `Data Scientist, Social` titles. They **remain unverified**; matching another title or source company is not enough.

## Described-posting findings

| Provisional classification | Described records | Typical duties |
|---|---:|---|
| Other professional track | **6** | SEC/accounting reporting, financial content consultancy, product roadmap management |
| Adjacent operations analytics | **1** | Revenue operations reporting and GTM data pipelines |
| Core Product & Data Analytics | **0** | No sufficiently direct product measurement duties established in the seven described records |
| Missing descriptions | **8** | Not assigned |

A title such as `Product Manager (Data Platform)` operates a roadmap rather than performing the same role as a Product Analyst; `Senior Analyst, SEC Reporting & Technical Accounting` is accounting rather than analytics. Conversely `Data Scientist, Social` could be relevant but no direct posting description was available, so it remains **unknown**, not forcibly included or excluded based on a different similarly named role.

## Evidence saved

- `research/step21_11_p4_review_decisions.csv` — rationale for all eleven titles.
- `outputs/step21_11_p4_evidence_summary.csv` / `outputs/step21_11_p4_evidence_summary_metadata.json`.
- `archive/python/step21_10_review_summary.py` performs validation for P3/P4 without storing job-ad text.

## Next gate

The four priority groups P1–P4 have now been examined, but this **does not** prove the original title classifier had no false negatives. Check the initial **2,661 excluded** postings for hidden analytics-related titles and inspect the **41 originally core** posting descriptions before defining final primary/sensitivity career cohorts.
