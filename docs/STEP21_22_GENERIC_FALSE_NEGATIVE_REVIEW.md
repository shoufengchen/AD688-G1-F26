# M02 Step 21.22 — Generic-Keyword False-Negative Boundary Review

**Status:** Final targeted recall check of nine miscellaneous "Data/Research/Metrics" title values that the initial strict Product & Data Analytics title filter excluded.

## Source and conclusions

- **9 title variants, 11 NAICS 513210 posting records**, all with private EC2-readable `BODY` text.
- None had sufficient direct responsibilities in **product/user KPI measurement, A/B experiment analysis, SQL/BI decision support, or causal product evaluation** to warrant immediate acceptance into the strict Product & Data Analytics career cohort.

| Provisional occupational category | Posting records |
|---|---:|
| Applied AI/clinical research | 2 |
| Client data implementation/consulting | 3 |
| Data operations transformation | 1 |
| Product/UX rapid research | 1 |
| Sales, tax/accounting, asset operations, or executive product management | 4 |
| **All** | **11** |

For example, `Researcher - Rapid Research` appears to be an adjacent product discovery research role, while `General Application — Research & Science` is applied graph/clinical AI research. `Data Solutions Consultant` involves customer portfolio ETL/migration rather than direct product metric analysis. `Protein Metrics` in an Account Executive title is a brand/product name, not evidence of analytics responsibility.

## Evidence

- Private EC2 viewer: `archive/python/step21_22_private_generic_title_review.py` (raw snippets not committed).
- Title-level decisions: `research/step21_22_generic_keyword_decisions.csv`.
- Validator: `archive/python/step21_22_generic_keyword_summary.py`.
- Summary: `outputs/step21_22_generic_keyword_summary.json`.

**Remaining limitation:** The engineering and broad management title families (90 + 17 keyword-flagged postings in the initial excluded set) were filtered out by explicit career-function scope rather than every job being individually read. Those groups are not silently included.

**Next:** Prepare and test an **executable record-level** Primary Career / Adjacent Sensitivity / Unverified selection rule. Confirm all 2,825 industry-coded records reconcile and that postings with missing job duties are not inadvertently counted as fully verified analyst jobs. Keep internship/PhD/senior entry requirements separate for the final Career Evaluation.
