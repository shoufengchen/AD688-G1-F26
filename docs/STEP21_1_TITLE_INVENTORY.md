# M02 Step 21.1 — NAICS 513210 Job-Title Inventory (Before Career Filtering)

**Scope:** Jobs_2026 US V3 / Software Publishers employer industry code 513210.  
**Method:** All 20 Parquet files; exact `V3_EMPLOYER_NAICS_CODE == "513210"`; exclude postings with `IS_DUPLICATE is True`.

## Executed, verified results

| Audit metric | Count |
|---|---:|
| All Jobs_2026 records inspected | 815,193 |
| NAICS 513210 raw postings | 3,036 |
| Duplicate-flagged 513210 records excluded | 211 |
| Retained records (not flagged duplicate) | 2,825 |
| Distinct non-null posting IDs in retained set | 2,825 |
| Distinct literal job titles | 2,004 |
| Distinct non-empty employer names | 281 |
| Blank job titles | 0 |

Among frequent titles are **Product Manager (27)**, **Enterprise Account Executive (19)**, **Account Executive (15)**, **Senior Product Manager (12)**, **Data Engineer (7)**, and **Director, Business Intelligence & Analytics (6)**. These counts show why the whole NAICS cohort is NOT an analytics career sample: many titles are sales, engineering, marketing and broad product management.

## Evidence

- Source code: `archive/python/step21_1_naics5132_title_inventory.py`.
- Aggregate frequency inventory: `outputs/step21_1_naics5132_title_inventory.csv`.
- Metadata and top titles: `outputs/step21_1_naics5132_title_inventory_metadata.json`.

**No title has yet been classified as in/out of Product & Data Analytics.** Counts are a reproducible V3 industry-coded subset, not necessarily representative of all software publishers because the dataset has widespread missing NAICS.

## Gate for Step 21.2

Define a transparent role taxonomy with accepted titles, exclusions and manual-review gray zones. Test the rules against the real inventory, quantify sample size and false-positive risks, and save results before drawing Market Baseline conclusions.
