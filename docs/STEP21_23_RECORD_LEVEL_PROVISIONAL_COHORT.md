# M02 Step 21.23 — First Executable, Record-Level Career-Pathway Rule

**Research:** Jobs_2026 U.S. V3 · 2022 NAICS 5132 / U.S. code `513210` · Product & Data Analytics  
**Status:** **PROVISIONAL SAMPLE QA ONLY** — the first record-level selection logic has been executed successfully, but the final analytic cohort has **not** been approved or frozen.

## Reproducible dataset decision

The script `archive/python/step21_23_provisional_record_level_filter.py` scanned the 20 available Parquet parts and evaluated **every** job record where the V3 employer NAICS was exactly `513210` and `IS_DUPLICATE is not True`.

It uses reviewed title-to-career mappings (**189** distinct title values), actual per-posting nonempty `BODY` or `HTML_DESCRIPTION_TEXT`, two conservative analytic/product duty keyword checks, and explicit seniority/internship/PhD flags. A posting lacking its own description remains **unverified**, even when another posting with the same title has been reviewed. Unreviewed titles are left out of the target sample. Outcomes are **mutually exclusive**.

The program confirmed **2,825 distinct non-null job IDs** and successfully reconciled all 2,825 records to a single provisional disposition.

## Current first-pass result

| Provisional record-level disposition | Source posting records |
|---|---:|
| Direct product/user measurement, experimentation or product data analysis | **23** |
| Business data analytics / BI practitioner | **6** |
| Advanced experimentation Data Science individual contributor | **2** |
| Product/Data Science internship (non-PhD label) | **4** |
| PhD-specific product/user research internship | **1** |
| **Total provisional primary Product & Data Analytics candidates** | **36** |
| Adjacent analytics / ML / research / specialty opportunities (sensitivity candidates) | **95** |
| Description missing — **unverified** | **54** |
| Description present but responsibilities insufficient to decide | **17** |
| Reviewed and out of direct career scope | **64** |
| Unreviewed title outside selected direct career path | **2,559** |
| **All non-duplicate-flagged industry-coded source postings** | **2,825** |

**This is not 36 unique job openings** and does not prove that every candidate is accessible to an entry-level applicant. The source may include repostings, and some title-level review evidence may not resolve all posting-specific duty nuances.

## Seniority and candidate data availability

Among the **36 provisional primary** posting records:
- **20** have clear Senior/Staff/Principal/Lead/Founding title-level markers.
- **10** have no reliable seniority marker from the title alone; this **does not** mean they are entry-level.
- **4** are labeled internships.
- **1** is a PhD-only internship; **1** other title contains a PhD-specific qualification label.
- Only **16** have a numeric normalized salary with `SALARY_CURRENCY = USD`; salary period/status and annualization are **not yet verified**.
- **29** have a populated skills field and **17** have populated remote-type data, before skill normalization.

These constraints mean a salary regression, entry-level opportunity ranking or generalized NAICS 5132 salary claim would be premature.

## Source trace and audit design

- Actual executable code: `archive/python/step21_23_provisional_record_level_filter.py`.
- Aggregated by title, source reviewer and mutually exclusive status: `outputs/step21_23_record_level_cohort_qa.csv`.
- Machine-readable verified counts and caveats: `outputs/step21_23_record_level_cohort_metadata.json`.
- Manual duty decisions and source reviewer IDs: `research/step21_8_p1_review_decisions.csv` to `research/step21_22_generic_keyword_decisions.csv` and original core Step 21.19.
- Source job IDs, full descriptions and private raw records have **not** been pushed to GitHub.

## Next mandatory checks

1. Independently audit which 36 preliminary primary records might be false positives, and verify any important exclusions as false negatives.
2. Validate one-record-one-group accounting, source employer duplicates/repostings, and title seniority/PhD/internship flags.
3. Validate the salary period, USD normalization statuses and selected field completeness.
4. Document how the 95 adjacent records are used as a sensitivity comparison **without treating all adjacent domains as the same career**.
5. Only then freeze the analytical population and advance to **Market Baseline**.
