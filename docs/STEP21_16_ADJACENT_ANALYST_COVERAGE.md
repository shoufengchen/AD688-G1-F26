# M02 Step 21.16 — Adjacent Analyst False-Negative Coverage Audit

**Stage:** Recall-quality audit following the P1–P4 duty review and the internship/user-research exclusions check. **NOT final occupation selection**.

## Verified full-dataset results

From the original `2,661` postings excluded by the provisional occupation taxonomy, Step 21.12 flagged `73` postings (57 title variants) with **Analyst/Intelligence**-related wording outside the initial rules. We rechecked their exact title frequencies and job-description availability in all 20 Jobs_2026 Parquet parts.

| Item | Actual count |
|---|---:|
| Candidate Analyst title variants | **57** |
| Matching NAICS 513210, not-duplicate-flagged postings | **73** |
| Available descriptions (`BODY` fallback) | **62** |
| Missing descriptions | **11** |
| R1: specific high-priority occupational boundary cases | **8** |
| R2: domain-specific / revenue / finance analyst boundaries | **25** |
| R3: other title boundaries (including security, IT and support) | **40** |

The **R1 set** is five title variants and eight postings: 2027 graduate Client Solutions Analyst (2), Competitive Intelligence in Product Marketing (2), Child Safety Intelligence Analyst (2; one has a description), and two individually named Product/GTM Finance Analyst variants (1 each). These must be evaluated by actual responsibilities; the word "product" in a finance analyst title does not establish Product Analytics duties.

## Evidence files

- `archive/python/step21_16_adjacent_analyst_coverage.py` — full Parquet scan, description and SOC coverage.
- `outputs/step21_16_adjacent_analyst_coverage.csv` — 57 title-level rows with exact counts and review priority.
- `outputs/step21_16_adjacent_analyst_metadata.json` — checks and limitations.

**Next:** Privately inspect all eight R1 postings and document evidence-based dispositions. Do not add anything to the core career sample before the record-level inclusion rule has been tested.
