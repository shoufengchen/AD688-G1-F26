# M02 Step 21.5 — Field Availability Before Freezing Career Cohorts

**Status:** Data feasibility audit, not final Market Baseline. Source: all 20 Jobs_2026 US V3 Parquet parts filtered to employer code 513210; exclude `IS_DUPLICATE is True`. Role classes are still **provisional title-only**.

## Field coverage by preliminary decision

| Field availability | Core candidate | Manual review | Excluded |
|---|---:|---:|---:|
| Posting records | **41** | **123** | **2,661** |
| Distinct employer names | 11 | 40 | 275 |
| `NORMALIZED_SALARY` numeric | 31 | 71 | 1,230 |
| Numeric salary and `SALARY_CURRENCY=USD` | **29** | **63** | 1,075 |
| Nonempty `SKILLS_NAME` string | **25** | **82** | 1,246 |
| `REQUIRED_EXPERIENCE_MIN_YEARS` numeric | **0** | **1** | 37 |
| Nonempty `REMOTE_TYPES` | **15** | **53** | 1,309 |
| `V3_SOURCE_SOC_NAME` present | **27** | **81** | 1,295 |

## Why these findings matter

1. Even the provisional **41-posting** core has at most **29 USD normalized-salary entries** before validating pay period and extraction status. A regression would need a larger, better-validated sample and careful model evaluation; we should not claim it is already suitable.
2. Only **25 core postings** have a nonempty skills string, which limits how detailed a data-driven skill frequency analysis can be. Empty or vague strings need review.
3. **0/41** have a numeric `REQUIRED_EXPERIENCE_MIN_YEARS`. This is a **structured extraction coverage problem**, not evidence that software-publisher Product & Data Analytics roles demand zero experience. The source has other experience fields and `BODY`; inspect these before experience analysis.
4. `REMOTE_TYPES` and `V3_SOURCE_SOC_NAME` are missing for several postings. Denominators must be stated for every chart.
5. The 41/123/2661 cohort split remains **preliminary** until manual review and inclusion rules are frozen.

## Artifacts and verification

- `archive/python/step21_5_field_feasibility.py` reruns the coverage audit on EC2 using the title-classification CSV.
- `outputs/step21_5_field_feasibility.csv` and `outputs/step21_5_field_feasibility_summary.json` contain grouped evidence, including salary normalization status.
- Group totals reconcile to **2,825** not-flagged-duplicate NAICS 513210 postings.
- No original job rows, salary amounts, or descriptions were included in public files.

**Next gate:** revisit the alternate experience variables, finish role-boundary decisions, and select an analytical track appropriate for the verified cohort size.
