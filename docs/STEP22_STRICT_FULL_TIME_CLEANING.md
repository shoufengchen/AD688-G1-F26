# M02 — Strict Full-Time Employment Cleaning and Career-Sample Recalculation

**Active rule:** For the 2022 NAICS 5132 (U.S. `513210`) software publishing research, include **only job postings explicitly classified as Full-time employment**, with no competing work types or evidence of a fixed-term/internship arrangement.

## Source data and inclusion decisions

Job data: `Jobs_2026` V3, 20 Parquet parts. The source-level filters are evaluated in this order:

1. Employer NAICS `V3_EMPLOYER_NAICS_CODE == "513210"`.
2. Exclude records where `IS_DUPLICATE is True`. This leaves **2,825** from **3,036** NAICS-coded source records.
3. Require `JOB_TYPES` to be **exclusively** `["Full-time"]` (normalized case/punctuation); **do not** interpret `REMOTE_TYPES` as employment type. Cross-check `WORK_TYPE_EVIDENCE.employment` when present for contradictory type claims.
4. Exclude obvious non-permanent title conflicts (e.g., a six-month fixed-term position even when JOB_TYPES says Full-time).
5. Apply the existing evidence-reviewed Product & Data Analytics role-duty rule and keep its primary, adjacent, unverified and excluded categories **mutually exclusive**.

This is a **high-precision policy**. Missing `JOB_TYPES` is **unknown** and excluded rather than assumed Full-time. Mixed classifications `Full-time + Contract/Internship/Temporary/Part-time` are excluded, including nominally full-time internships, as requested.

### Employment-type coverage

| Stage or exclusion reason | Source posting records |
|---|---:|
| NAICS 513210 raw source | 3,036 |
| After original dataset duplicate flag | **2,825** |
| Employment type absent | 481 excluded |
| Explicitly non-Full-time category | 295 excluded |
| Mixed Full-time and another employment type | 67 excluded |
| Full-time type but clearly fixed-term title | 2 excluded |
| **Full-time eligible records** | **1,980** |

The `JOB_TYPES` field alone lists exactly `['Full-time']` for **1,982** records; **two** of these say `6 Month Fixed-Term` in the title and are deliberately excluded. No positive evidence from job-ad prose is used to override missing or mixed job-type metadata.

### New exclusive full-time career-pathway preview

| Provisional career selection | Full-time posting records |
|---|---:|
| Product / Growth Analytics | 21 |
| Business Data / BI Analytics | 5 |
| Advanced Experimentation Data Scientist (IC) | 2 |
| **Primary Product & Data Analytics — provisional** | **28** |
| Adjacent analytical occupations — sensitivity candidates | 63 |
| Job description missing: cannot verify career duties | 49 |
| Duties available but insufficient evidence | 7 |
| Reviewed, outside direct career scope | 42 |
| Unreviewed title outside selected direct pathway | 1,791 |
| **Total Full-time source population** | **1,980** |

The earlier **36 provisional primary + 95 adjacent** figures came from the **2,825 pre-employment-filter posting records** and are now **superseded for the active full-time analysis**. The earlier results are preserved for audit, not used as current career estimates. The full-time sample contains **no internships**.

### Quality audit within the 28 provisional full-time primary postings

- **23** distinct title strings, **10** employer-name values.
- **24** distinct exact `company + title + cleaned job description` content signatures; **8** posting records occur in four repeated-content signature groups. This is *not* a verified distinct-vacancy count.
- **16** numeric USD salaries with `SALARY_NORMALIZATION_STATUS = annual_unchanged`; no population-level salary statistic is inferred.
- `MIN_YEARS_EXPERIENCE` is present in **8/28** (5 product analytics, 3 business/BI), but `REQUIRED_EXPERIENCE_MIN_YEARS` is empty and missing values are not zero requirements.
- Some primary titles remain Senior/Lead/Founding or otherwise advanced. Nothing in this clean subset warrants presenting all 28 as entry-level jobs.

## Reproducibility and handoff

- Work-type classification code: `scripts/full_time_policy.py`
- Full-NAICS work-type audit: `archive/python/step22_1_full_time_coverage.py`
- New mutually exclusive full-time career cohort: `scripts/step22_2_full_time_cohort.py`
- Source-level primary salary/experience/reposting checks: `archive/python/step22_3_full_time_primary_data_qa.py`
- Aggregate evidence: `outputs/step22_1_full_time_cleaning_metadata.json`, `outputs/step22_2_full_time_record_level_cohort_metadata.json`, `outputs/step22_3_full_time_primary_data_qa_metadata.json`.

No job-ad descriptions, individual identifiers or sensitive data were added to GitHub. The raw Jobs_2026 files remain on authorized EC2.

**Not yet frozen:** Repeated offers, job-specific seniority/qualifications and salary extraction/ranges need further validation before the Market Baseline, salary statistics or predictive modeling.
