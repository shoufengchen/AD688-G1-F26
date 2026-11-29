# M02 Step 21.19 — Reassess the Original 41 "Core" Job-Title Matches

**Research scope:** Software Publishers (2022 NAICS 5132 / U.S. 513210), Product & Data Analytics career pathway.  
**Status:** Completed **private job-duty review** of original title-based core candidates. **No final career cohort has been frozen.**

## Verified source and coverage

We inspected the actual `BODY` / `HTML_DESCRIPTION_TEXT` of the original **41** non-duplicate-flagged NAICS 513210 postings previously classified `core` by title. The source has **25 distinct title strings**. All the available job descriptions were viewed privately on EC2, and the role-group outcomes were documented with paraphrased evidence. No original job-ad text, posting IDs or personal contact data were pushed.

| Evidence category | Posting records |
|---|---:|
| Original title-matched core records | **41** |
| Readable job descriptions | **29** |
| Missing descriptions — **unverified** | **12** |

## Role-duty findings among the 29 described postings

| Provisional role group | Described records | Examples |
|---|---:|---|
| Direct **product/user measurement and experimentation** | **13** | Product Analyst, Growth Data Scientist, consumer navigation/retention metrics, game usage telemetry |
| Direct **business/data analytics or BI** | **6** | Data Analyst, BI Analyst, subscription metrics and client-facing dashboards |
| Adjacent **product ML, recommendation, platform, infrastructure or trust/safety science** | **10** | Discovery ranking recommender ML, creator reputation/abuse modeling, data-as-a-product/ETL infrastructure |
| **Total with readable description** | **29** | |
| No usable description | **12** | No duties-based inclusion claim |
| **Source total** | **41** | |

**Methodological correction:** The original 41 title matches are **not** all direct Product & Data Analytics jobs. For example, `Senior / Principal Data Scientist - Discovery` combines recommendation ranking ML with causal inference; its dominant role is different from a Product Analyst measuring user funnels. `Data Scientist, Product` and `Senior Data Scientist - Growth Measurement` have no readable descriptions for their source records, so the title-only evidence remains insufficient even though similarly titled work elsewhere is known.

**Seniority and career-accessibility note:** Even among the 19 described jobs with product or BI analyst duties, a number of titles are **Senior/Staff/Principal**. They must remain distinguishable from early-career jobs and internships in any future career evaluation.

## Evidence and reproducibility

- `archive/python/step21_19_private_core_review.py` — EC2 viewer checking original postings privately; console text stays on EC2 under `/tmp`.
- `research/step21_19_original_core_duty_decisions.csv` — title-level qualitative judgments, with paraphrased observed duties and seniority caveats.
- `archive/python/step21_19_original_core_summary.py` — validates coverage for 25 title values / 41 postings and requires **29 described + 12 missing**, with internal group totals.
- `outputs/step21_19_original_core_duty_summary.csv` and `outputs/step21_19_original_core_duty_metadata.json` — aggregate audit.

## Next required gate

Finish remaining **R2/R3** analyst false-negative review, and then define/execute a **record-level** role inclusion rule for primary and sensitivity groups. Ensure source posting counts, missing descriptions, candidate seniority and overlapping/duplicate postings reconcile **before** any Market Baseline, skill-gap analysis or salary modeling.
