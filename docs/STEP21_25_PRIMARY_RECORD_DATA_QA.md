# M02 Step 21.25 — Reposting, Salary and Experience Quality Audit

**Status:** Dataset-quality assessment on the **36 provisional primary** Product & Data Analytics posting records; not the final cohort or independent job-opening count.

## Exact source reconstruction

Using the twenty Jobs_2026 U.S. V3 Parquet files, the script reconstructed the **36** posting records previously grouped as provisional primary in Step 21.23 (29 title variants). It verified that each title's available job-description count exactly matched the independently saved Step 21.23 group count. The source population remains employer NAICS **513210** and `IS_DUPLICATE is not True`.

## Content-repeat indicators

| Diagnostic | Result |
|---|---:|
| Provisional primary **posting records** | **36** |
| Distinct employer names in those records | **13** |
| Distinct exact company + title + cleaned BODY signatures | **31** |
| Repeated exact-content signature groups | **5** |
| Postings belonging to repeated-content groups | **10** |

This means some IDs contain exactly the same employer, job title and job-body text. **Neither 36 nor 31 is a verified count of distinct open vacancies.** Exact template repeats could be geographically separate legitimate openings, while non-identical ads could refer to the same opening. A more advanced company/title/location/date check would be needed to claim a vacancy count.

Only aggregate repeat counts were published; individual IDs, exact hashes and job descriptions remain private on EC2.

## Salary quality

- Only **16/36** provisional primary postings have both numeric `NORMALIZED_SALARY` and `SALARY_CURRENCY=USD`.
- All those 16 have `SALARY_NORMALIZATION_STATUS=annual_unchanged` in this extraction.
- Across all 36 records, normalization states are: `annual_unchanged` **18**, `unknown_period` **9**, `multiple_offers_or_conflicts` **4**, and `no_supported_salary` **5**.
- Only **18** of the 36 show `ORIGINAL_PAY_PERIOD=year`; the other 18 have missing pay period.

**Interpretation:** The 16 numeric USD annual-unchanged entries are a candidate pay-analysis subset, but original salary evidence, the nature of range/offer and repeated-content groups must be checked before calculating comparative medians or building a regression. No mean or median salary is reported at this stage.

## Experience fields: important correction

The first data-quality audit inspected `REQUIRED_EXPERIENCE_MIN_YEARS`, which was empty for all original core-41 title-matched postings. This further audit confirms the **alternate** field `MIN_YEARS_EXPERIENCE` is populated on **13 of the 36 provisional primary postings** (4 business BI, 6 product analytics, 3 internships), while the `REQUIRED_EXPERIENCE_MIN_YEARS` field remains empty for all 36. Two product-analytics records have an `EXPERIENCE_REQUIRED` text field.

These are **field coverage** counts only. Experience-year values may refer to different extraction methods and require validation before "entry-level" conclusions. No missing value was converted to zero.

## Reproducibility

- `archive/python/step21_25_primary_data_quality.py` — reads the source and the first-pass provisional primary titles; validates 36 records, 16 USD numeric salaries, exact-content repeat signals and alternate experience-field coverage.
- `outputs/step21_25_primary_candidate_data_qa.csv` — category-level fields.
- `outputs/step21_25_primary_candidate_data_qa_metadata.json` — aggregate content-repeat counts, salary normalization statuses and caveats.

**Next gate:** independent negative/positive spot checks, repeated listing resolution by company/role/date/region and source salary evidence. Freeze the primary and sensitivity cohorts only once all sample limitations are understood and documented.
