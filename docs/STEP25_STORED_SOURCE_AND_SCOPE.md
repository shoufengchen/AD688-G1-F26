# M02 Step 25 - Stored salary-source reconciliation and bounded descriptive scope

> Historical evidence at this step. The current main 91-record source QA and reviewed experience results are in [Step 29](STEP29_EXPANDED_SOURCE_QA.md).

**Source:** Jobs_2026 US V3, 20 Parquet parts; exact employer NAICS 513210; strict Full-time work-type and prior career-duty filters. This is a dataset audit, not a fresh verification of live employer pages.

## Evidence findings

| Check | Result |
|---|---:|
| Direct career source posting records | 28 |
| Canonical job-link groups (sensitivity only) | 23 |
| Adjacent career candidates (separate sensitivity population) | 63 |
| Structurally eligible salary records matching original stored text | 16 |
| Salary evidence matched to original BODY | 4 |
| Salary evidence matched to original SALARIES text | 12 |
| Links with any reconciled salary / latest-only links | 15 / 14 |
| General relevant-experience years explicitly identified in descriptions | 22 |
| Reviewed general experience lower bound or stated years of at least three | 19 |
| Experience years not established in reviewed text | 6 |

The source scan independently reloads BODY and SALARIES by the private source identifiers. A salary option must match the normalized low, midpoint and high, USD annual unchanged status, absence of review flags, and the stored source text. Only aggregate flags are exported. This confirms recorded advertised amounts within the dataset, not live employer authenticity, geography-specific pay, base versus total compensation or wages actually paid. The 12 structured-text matches are less direct evidence than the four ad-body matches. The other 12 records remain excluded from this pay gate.

Experience was manually reviewed against the saved description: general relevant experience rather than benefit vesting, company age or individual software-tool tenure. One 2+ year statement is explicitly conditional on a master's degree and one 1-3 year range describes an ideal candidate. These are not uniformly mandatory eligibility thresholds. Six records have no general numeric years established by this review, not zero experience. No entry-level share can be inferred.

## Concentration and scope decision

Roblox accounts for 11 of 28 records and Strava for 6 (17 combined); the same two employers account for 13 of the 16 reconciled salary records. The 28 direct records comprise 21 product/growth, 5 business data/BI and 2 advanced experimentation records. Employer concentration, duplicate/repost ambiguity and missing state fields prohibit generalizing the salary distribution to the software-publishing industry.

For subsequent **bounded descriptive** work, fix the operational snapshot at 28 direct posting records (main analysis) and 63 adjacent candidate records (separate sensitivity scope). Keep the 23 canonical-link groups as an alternative denominator; do not claim these are independent vacancies. This fixes the dataset snapshot and filtering rules, not a fully verified population of distinct openings or an entry-level cohort. The adjacent records still require separate field-level QA before their metrics are compared. Never pool the 63 into the 28 without reporting the changed scope.

The next stage is descriptive Market Baseline, starting with denominator-aware employer/role counts and skill-field coverage; salary summaries, if used, must distinguish source support, pay concentration and compensation limitations. Do not run sector-wide salary regression, state-level maps or infer entry-level eligibility from missing values.

## Reproducibility

- archive/python/step25_source_evidence_audit.py
- outputs/step25_source_evidence_flags.csv (28 public-safe flags)
- outputs/step25_source_evidence_summary.json
- docs/AD688_5132_Research_Evidence_Register.xlsx (Step 25 tabs)

No raw source identifiers, job URLs, full job descriptions or row-level salary amounts are published.
