# M02 Step 21.10 — P3 Management and Advanced Specialist Review

**Status:** P3 job-duty evidence review. This stage does **not** alter the final career sample.

## Scope

- **22 title variants**, representing **34** NAICS 513210 non-duplicate-flagged postings.
- **30** had available role text for private EC2 inspection, **4** lacked descriptions.
- We reviewed role responsibilities and SOC classifications before distinguishing **analytics individual contributors** from **managers of analytics-related teams**.
- No raw text or contact information was pushed.

## Provisional disposition of 30 described records

| Career-boundary classification | Records | Why |
|---|---:|---|
| Senior management / leadership context | **17** | Director/manager ownership of staff, strategic roadmaps, business intelligence governance and analytics organizations |
| Advanced **Product/Data Analytics individual contributor candidate** | **2** | *Lead Data Scientist (Experimentation Platform)* explicitly describes an individual-contributor job implementing product experiments |
| Other technical/program/product management roles | **6** | Technical Program Manager, analytics product roadmap manager, program implementation |
| Adjacent specialist analytics | **3** | Recruiting analytics and advanced analytics transformation/engineering |
| More evidence needed | **2** | One role's visible text covered onboarding/privacy, another salary terms rather than actual duties |
| **Total with usable description** | **30** | |
| Description unavailable — unverified | **4** | |
| **P3 total** | **34** | |

**Important:** `Lead Data Scientist` does not necessarily mean people manager. The two described *Lead Data Scientist (Experimentation Platform)* records are specifically classified as advanced individual-contributor **candidates**, not entry-level jobs. Conversely, the two distinct *Senior Product Manager, Analytics* roles own a product feature roadmap and are not automatically Product Analysts.

## Artifacts

- `research/step21_10_p3_review_decisions.csv` — 22 role variants with paraphrased duty evidence and role boundary.
- `archive/python/step21_10_review_summary.py` — verifies complete title coverage and 34/30/4 counts.
- `outputs/step21_10_p3_evidence_summary.csv` and `outputs/step21_10_p3_evidence_summary_metadata.json`.

## Follow-up gate

P4 residual review must still be conducted. Prior to freezing the career sample, evaluate whether clear analytic roles were accidentally excluded from the first title taxonomy, and validate selected jobs at record level, particularly when descriptions are missing.
