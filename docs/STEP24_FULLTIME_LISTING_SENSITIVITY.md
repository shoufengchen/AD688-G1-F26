# M02 Step 24 — Full-time Listing-Link Sensitivity and Salary/Experience Quality

> Historical evidence at this step. The current main 91-record source QA and reviewed experience results are in [Step 29](STEP29_EXPANDED_SOURCE_QA.md).

**Scope:** Jobs_2026 (20 Parquet files), NAICS 513210 software publishers, strict `JOB_TYPES = Full-time`, source `IS_DUPLICATE is not True`, reviewed direct Product/Data Analytics job duties.

**Status:** A verified *sensitivity analysis* comparing **posting records** with **canonical job-link groups**. The final distinct-vacancy and salary-analysis populations are **not frozen**.

## Why this check matters

The baseline includes **28 Full-time provisional primary posting records**; these represent **23 canonical job URLs**. A total of **9 posting records** belong to **four URL-reuse groups**. All four groups have consistent company/title labels. Three groups have two different posting dates; one Roblox Senior Data Scientist – Consumer Frontend URL has three same-date records with two distinct body signatures.

A URL group is a useful *listing-level unit*, but **not proof of one unique position**. An employer may advertise multiple geographic vacancies behind one URL, and different URLs can also refer to the same position. The job-state field is absent on all 28 records, so locations cannot resolve this ambiguity. We preserve both 28-record and 23-link perspectives.

## Verified salary coverage, now accounting for link reuse

| Audit definition | Count |
|---|---:|
| Full-time provisional primary source records | **28** |
| Canonicalized job links | **23** |
| Numeric USD annual-unchanged `NORMALIZED_SALARY` records with valid range order | **16** |
| Distinct links with at least one such salary record | **15** |
| Most-recent-record-per-link selection retaining such a salary | **14** |
| Link groups with two different numerical annual USD salary values | **0** |

**Important bias:** The **15-link any-evidence method** benefits from collecting multiple source records, whereas the **14-link latest-only method** uses a defensible record-selection rule but loses annual salary metadata for at least one link. Neither method proves that 15 or 14 salaries represent distinct vacancies or that all compensation packages are comparable. The 16 numeric candidate source ranges satisfy the arithmetic constraint `0 < low <= midpoint <= high`, but the underlying employer salary range, geographic pay rules and extraction evidence need additional validation before any mean, median or regression.

A particularly revealing example is that several repeated job links have **mixed salary-extraction completeness**: the same URL has one source record with an annual salary and another with no supported numeric amount. This difference is data-pipeline evidence, not a labor-market wage change.

## Experience and entry-level claims require extra care

Of the **28** source posting records:
- **19** have an advanced title indicator (Senior/Lead/Staff/Founding/Principal, etc.).
- **9** have **no determinable seniority from the title**; that does **not** establish entry-level eligibility.
- **3** have a positive extracted `MIN_YEARS_EXPERIENCE` value.
- **5** have a `MIN_YEARS_EXPERIENCE = 0` extraction value, but no confirmed statement that zero experience is required.
- **20** lack an extracted value entirely.
- **2** records also have explicit years expressions in the `EXPERIENCE_REQUIRED` context field. This shows the single numeric field is not a comprehensive indicator of requirements.

**Rule for the project:** Treat an extracted 0.0 as **unverified**, *not as a genuine entry-level / zero-experience requirement*. For roles without structured experience data, inspect the original responsibilities and qualifications rather than imputing zero.

## Policy for future analysis

- Retain both the **source-posting-level** and **canonical-link-level** views as sensitivity comparisons; never silently delete duplicates or describe the smaller unit as confirmed vacancies.
- In repeat groups, keep evidence of missing/conflicting salary extraction and explicitly state the latest-record tie-breaker. Do not choose the highest-paying observation by default.
- For pay analytics, first verify range extraction, annual USD period and geographic relevance of pay; **do not average these 16 records at this stage**.
- Report any final career opportunities separately by documented seniority; the high proportion of advanced roles makes all-roles entry-level claims unsound.
- Since `V3_JOB_STATE` is absent for all 28, **no state-level vacancy heatmap** may be supported by these records.

## Evidence saved

| File | Purpose |
|---|---|
| `scripts/step23_fulltime_source_qa.py` | Private source-level work-type/job-duty, pay and repeat audit |
| `archive/python/step24_fulltime_link_salary_audit.py` | One-record-per-URL sensitivity with original salary/extracted-experience QA |
| `outputs/step24_fulltime_link_level_sensitivity.csv` | Public-safe 23-link comparison, latest-ref selection and pay-coverage flags |
| `outputs/step24_fulltime_salary_experience_flags.csv` | 28 pseudonymous source records; valid ranges, extraction and experience evidence |
| `outputs/step24_fulltime_link_level_summary.json` | Reconciled totals and limitations |

No source job IDs, complete descriptions, exact job URLs, salary amounts, salary fingerprints or contact details are published by these new outputs.

**Next:** Review original employer salary ranges for the limited pay-eligible subset, reconcile job URL reuse and seniority before a transparent **cohort freeze decision**. If the cohort remains small and dominated by senior positions, prioritize a bounded descriptive case study over regression modeling.
