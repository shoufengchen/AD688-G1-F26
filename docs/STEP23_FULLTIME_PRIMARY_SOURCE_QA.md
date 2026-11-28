# M02 Step 23 — Full-time Primary Job-Advertisement Evidence QA

> Historical evidence at this step. The current main 91-record source QA and reviewed experience results are in [Step 29](STEP29_EXPANDED_SOURCE_QA.md).

**Research:** NAICS 513210 Software Publishers × Product & Data Analytics, Jobs_2026 V3  
**Status:** Completed record-level audit of the **28 provisional Full-time primary job-posting records**. This is **not a final job-opening census** or approved salary sample.

## Scope and reproducibility

The EC2 script `scripts/step23_fulltime_source_qa.py` scans all 20 source Parquet files and reuses the existing `step22_2_full_time_cohort.py` occupation rule. Every posting must have employer NAICS `513210`, not be flagged duplicate, satisfy the strict `JOB_TYPES = ['Full-time']` evidence policy, and have a reviewed primary Product/Data Analytics duties signal. Reconstructed count is exactly **28** unique source IDs, distributed across **23 title strings and 10 employer name values**.

The public audit uses synthetic `FT-001`…`FT-028` references, not source IDs. Raw descriptions, exact source URLs, hash fingerprints, email addresses and contacts are **not** committed.

## Stronger posting-reuse evidence

| Check | Verified result |
|---|---:|
| Source Full-time primary postings | **28** |
| Nonempty, canonicalized job URLs | **28** |
| Distinct canonical job URLs | **23** |
| Canonical URL groups reused | **4** |
| Records in reused URL groups | **9** |
| Distinct exact employer + title + cleaned description signatures | **24** |
| Exact-body repeat groups | **4** |
| Records in exact-body repeat groups | **8** |
| Posting dates present | **28** |
| `V3_JOB_STATE` present | **0** |

The four URL-reuse groups are traceable in `outputs/step23_fulltime_reused_url_groups.csv`. All repeated-URL groups have a single employer and title. Three have two records (with two different posting dates but equal exact job text); one has **three same-date Roblox Senior Data Scientist - Consumer Frontend records** and two distinct ad-text signatures. **A reused job URL is stronger evidence of the same listing than a repeated text template**, but without authoritative posting IDs and geographic evidence, we do **not** silently remove records or assert that the 23 URLs represent 23 distinct open vacancies.

Importantly, all 28 rows have missing values in `V3_JOB_STATE`; the dataset therefore does **not support state-level maps, metro comparisons or a claim that identical templates refer to different states**. Full-time status is distinct from remote/hybrid/onsite status.

## Salary and experience evidence

| Source-data status | Posting records |
|---|---:|
| Numeric salary, USD, annual source period, selected extraction and `annual_unchanged` | **16** |
| Other numeric salaries needing source/pay-period review | **2** |
| Missing supported normalized salary | **10** |
| `MIN_YEARS_EXPERIENCE` extracted within plausibility interval | **8** |
| Experience years unavailable (not 0 years) | **20** |
| Advanced/senior/lead/staff/founding title marker | **19** |
| Title does not reliably reveal seniority | **9** |

**Data limitations:** A numeric salary marked USD/year is **structurally comparable**, but salary extraction from job descriptions, amount ranges, job URL reuse and differences between employer-paid positions still require review. Accordingly, **no mean/median salary, salary regression, skill gap or count of unique openings is claimed**. Titles without advanced markers should **not** be classified as entry-level merely from their wording.

## Evidence files

- `scripts/step23_fulltime_source_qa.py` — complete source scan and QA logic.
- `outputs/step23_fulltime_primary_posting_qa.csv` — 28 public-safe pseudonymous records with category, employer, title, date, salary-status, seniority and experience coverage.
- `outputs/step23_fulltime_repeat_groups.csv` — four exact-text groups and whether date and canonical link values vary.
- `outputs/step23_fulltime_reused_url_groups.csv` — four canonical URL-reuse groups with pseudonymous record refs and location/date/content consistency checks.
- `outputs/step23_fulltime_primary_qa_summary.json` — machine-readable counts and research limits.
- `docs/AD688_5132_Research_Evidence_Register.xlsx` — historical master workbook with Step22 Full-time population; Step23 audit evidence is archived as CSV/Markdown and a separate summary workbook for review.

## Remaining sample-freeze gate

1. Examine source URL reuse and employment dates further (especially the Roblox 3-record group) and choose an explicit **posting-level** versus **listing-URL-level** estimator, without presenting either as verified vacancies.
2. Check original salary amount extraction/range validity and how repeated canonical URLs influence the 16 salary candidates.
3. Validate seniority and experience requirements in the actual advertisements; 19/28 have advanced title markers, 20/28 lack normalized minimum experience.
4. Decide whether the 28 provisional primary posting records support a meaningful Market Baseline, or whether conclusions need to be framed as a limited descriptive case sample instead of broad industry representation.

**No final career cohort freeze or predictive salary model has been executed.**
