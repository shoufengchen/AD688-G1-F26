# AD688 Group 1 — Evaluating Personal Job Market Prospects in 2026

**Course:** BU MET AD688 — Big Data and Cloud Analytics for Business  
**Industry:** 2022 NAICS **5132 — Software Publishers**  
**Career pathway:** **Product & Data Analytics**  
**Status:** M02 data-preparation, source audit and **strict Full-time-only** employment cleaning completed. The final Product & Data Analytics career cohort and labor-market conclusions are **not yet validated**.

## Product question

For graduate students targeting product and data analytics careers within U.S. software publishing, which roles, locations, skills, and employers present more accessible and attractive opportunities?

## Research scope and safeguards

- One industry: NAICS 5132 (the four-digit industry group; U.S. six-digit 513210).
- One pathway: product and data analytics related roles; exact title/occupation filter will be verified against Jobs_2026.
- External employer research is a discovery and validation aid, **not** proof of job-market coverage or the industry's definitive top-ten ranking.
- Industry identifiers describe an **employer's activity**, not a job title.
- All metrics must be computed from a documented Jobs_2026 snapshot, and missing data must be reported.
- No invented employer rankings, counts, salary statistics, or model performance.

## Repository organization

| Path | Purpose |
| --- | --- |
| `index.qmd` | Product overview and status |
| `introduction.qmd` | Scope, rationale, preliminary source-supported literature review |
| `methodology.qmd` | Industry → employer → postings → career filter workflow |
| `employer_research.qmd` | Employer verification and matching plan |
| `research/employer_research_template.csv` | Employer/source/match audit template |
| `research/source_log.csv` | Source provenance |
| `docs/TEAM_WORKPLAN.md` | Module deliverables and team coordination |
| `references.bib` | Verified official references |

Current data preparation page: `data_preparation.qmd`. Planned later pages: `market_baseline.qmd`, `skill_gap_analysis.qmd`, `career_evaluation.qmd`, `final_analytics.qmd`, `final_recommendations.qmd`, and `final_report.qmd`.

## Render the initial website

```bash
quarto render
quarto preview
```

All data-intensive PySpark processing should be done in the approved EC2 environment. Save reviewed, publication-safe aggregate outputs for Quarto; avoid executing the full Jobs_2026 workflow in GitHub Actions.

## Data access and confidentiality

Never commit `.env`, API keys, credentials, private student assessments, or bulky raw job postings. `data/raw/` and `data/interim/` are ignored. `research/*` records should contain source citations, not secrets.

## Source notes

- [U.S. Census Bureau — NAICS 2022, Software Publishers](https://www.census.gov/naics/?chart=2022&details=513210&input=513210)
- [BLS — AI, IT and Employment, 2024–34](https://www.bls.gov/opub/ted/2026/artificial-intelligence-information-technology-and-employment-2024-34.htm)
- [Quarto — Publishing to GitHub Pages](https://quarto.org/docs/publishing/github-pages.html)

**Verified progress (November 27, 2026):**

- The team Quarto site now has five rendered pages, including [Data Preparation](https://shoufengchen.github.io/AD688-G1-F26/data_preparation.html).
- Ten historical NAICS Association employer profiles have been checked; seven employer names matched in Jobs_2026 (three did not). Historical 2022 labels conflict with much of the V3 industry coding.
- The course **Jobs_2026 US V3** release contains **815,193 postings in 20 Parquet parts**. A first-file 1,000-row Spark preview showed 217 columns; that preview is not representative.
- Full-source data **code coverage**, not career demand: 135,970 records have non-missing employer NAICS; 3,036 are coded 513210; 2,825 of those are not flagged as duplicate.
- Plotly HTML, PNG and SVG exports were saved in `outputs/figures/` and the static SVG was embedded in the website.
- GitHub Actions [Step 19.2 deployment run 46101242045](https://github.com/shoufengchen/AD688-G1-F26/actions/runs/46101242045) **passed**; the public Data Preparation page and SVG both returned HTTP 200.
- Source/evidence: `docs/STEP20_LIVE_DEPLOYMENT_QA.md`, `docs/STEP08_16_EXECUTION_LOG.xlsx`, and `docs/AD688_5132_Research_Evidence_Register.xlsx`.

**M02 research update (November 28, 2026):**

- Completed the initial P1–P4 manual role-duty audit (123 records) and additional internship, product/user research, finance/operations, and Analyst title-recall reviews.
- The originally **41 title-matched core postings** do not all perform the same job: among **29 with readable descriptions**, 13 primarily concerned product measurement/experiments, 6 business analytics/BI, and 10 adjacent ML/platform work; 12 were missing descriptions.
- Executed a mutually exclusive, record-level **PROVISIONAL** filter on the 2,825 posting records coded `513210` and not flagged duplicate: **36 primary Product/Data Analytics candidates**, **95 adjacent/sensitivity candidates**, **54 unverified due to missing descriptions**, and other out-of-scope/insufficient groups. These are **posting records, not verified independent vacancies**.
- The 36 provisional primary postings include senior and PhD-only roles. There are 31 exact company-title-body signatures, with 10 postings in 5 repeated-content groups; **only 16** numeric USD annual-unchanged salary records.
- The master [Excel Evidence Register](docs/AD688_5132_Research_Evidence_Register.xlsx) now archives role-review decisions, preliminary cohort counts, source salary/reposting QA and step-level GitHub commits.
- The [public Data Preparation page](https://shoufengchen.github.io/AD688-G1-F26/data_preparation.html) includes the preliminary cohort and limitations. Both Quarto Actions and GitHub Pages deployment were verified successful (see `docs/STEP21_28_PUBLIC_RELEASE_QA.md`).

**Current Full-time data-cleaning update (November 28, 2026 — supersedes the pre-employment-filter sample above):**

- Active analytical scope requires source `JOB_TYPES` **only `Full-time`**, with no conflicting `WORK_TYPE_EVIDENCE` or clearly non-permanent title. Mixed Full-time/Contract, Full-time/Internship, Temporary, Part-time and unknown employment types are **excluded**. `REMOTE_TYPES` is not used as a proxy for employment type.
- Exact employer NAICS `513210`: **3,036** source postings, **2,825** not flagged duplicate, **1,980 strictly Full-time** after removing 845 records for absent/other/mixed/conflicting employment classification.
- The active Full-time occupation and description filter finds **28 provisional direct Product & Data Analytics posting records** (21 product/growth, 5 data/BI, 2 advanced experimentation) and **63 adjacent candidate records**; **49** have missing descriptions and **7** have insufficient duty evidence. **No internships** are included in the current sample.
- Of the 28 primary candidates, **16** have numeric USD salaries marked annual-unchanged; **8** are populated in `MIN_YEARS_EXPERIENCE`. Eight records fall in four duplicate-content signature groups, which are *not* verified as duplicate vacancies.
- Current audit: `docs/STEP22_STRICT_FULL_TIME_CLEANING.md`; executable code: `scripts/full_time_policy.py`, `scripts/step22_2_full_time_cohort.py` and `archive/python/step22_3_full_time_primary_data_qa.py`. Updated Quarto Data Preparation and the team's master evidence Excel contain the same current scope.
- The historical **36 primary / 95 adjacent / 2,825** figures in older audit artifacts are explicitly **pre-Full-time-filter** results and must **not** be used as the active sample.

**Step 23 source QA (November 28, 2026):** The 28 provisional Full-time primary posting records resolve to **23 canonical job URLs**; 9 records appear in four reused-URL groups, while 8 records appear in four exact-body-repeat groups. Of 28 records, 16 have structurally comparable annual-USD salary metadata, 8 have extracted minimum experience years, and 19 carry advanced title markers. All 28 lack a usable V3_JOB_STATE; therefore no reliable state-level map is supported. Details: [Step 23 audit](docs/STEP23_FULLTIME_PRIMARY_SOURCE_QA.md). No ads were silently deleted and no unique-vacancy or salary-model claim was made.

**Step 24 — listing-link and salary/experience sensitivity:** A full EC2 audit of the 28 provisional Full-time primary posting records reconciled them to **23 canonical job URLs**, of which **15** have some structurally valid annual USD salary evidence. Selecting only the newest source record per link leaves **14** such observations. Of 28, **19** have advanced title markers; experience extraction gives **3 positive-year values, 5 zero values that do not prove zero required experience, and 20 missing values**. These are link-level sensitivity counts, not verified vacancies or a final salary population. [Methods](docs/STEP24_FULLTIME_LISTING_SENSITIVITY.md) · [23-link audit](outputs/step24_fulltime_link_level_sensitivity.csv) · [team Excel register](docs/AD688_5132_Research_Evidence_Register.xlsx).

**Next research gate:** validate employer salary evidence and reposting at the link level, then freeze a properly bounded Full-time Primary and Sensitivity population. Do not compute broad market salary regressions or claim a distinct-opening count before these checks.
**Step 25 - stored source reconciliation and bounded descriptive scope:** All 16 structurally eligible annual USD pay records match stored source text (4 BODY, 12 SALARIES). Manual review identifies general relevant-experience years in 22 of 28 descriptions; 19 have a stated value or lower bound of at least three years. Roblox and Strava supply 17 of the 28 postings and 13 of the 16 pay records. Use the fixed 28-record operational direct snapshot, with 63 adjacent candidates separate and 23 canonical links only as denominator sensitivity. Unique vacancies, live employer pay, and entry-level eligibility are not verified. [Audit and scope](docs/STEP25_STORED_SOURCE_AND_SCOPE.md). Next: bounded descriptive Market Baseline and field coverage.


**Step 26 - Market Baseline:** Exported the restricted 91-row career_market_panel.csv on EC2 (28 primary, 63 adjacent), documented its variables, and added the Market Baseline navigation and seven figures. The descriptive EDA covers posting volume, salary midpoint sensitivity, employer concentration, observed month, experience, work arrangement and unverified location labels. See [Market Baseline](market_baseline.qmd) and [data dictionary](docs/STEP26_DATA_DICTIONARY.md). Next: skill-gap analysis and actual team self-assessments.


**Step 27 - Skill demand and team assessment protocol:** 23/28 direct and 53/63 adjacent records have extracted skill labels. SQL and Python remain frequent under link and employer sensitivity; the curated benchmark, three figures and blank self-assessment are available in [Skill Gap Analysis](skill_gap_analysis.qmd). Actual member ratings and heatmap are pending consented submissions. No private team scores are committed.


**Step 28 - Expanded career scope (current):** Main descriptive analysis includes 91 strict Full-time records (28 direct + 63 adjacent), with 77 canonical-link sensitivity units and one missing link. Reconciled salary n=57; skills n=76. Combined baseline and skill benchmark are now the default; direct and adjacent strata remain distinct for comparison. Private expanded panel is on EC2; team gap weights use the combined benchmark. Actual team assessments remain pending; adjacent experience review was completed in Step 29.


**Step 29 - Complete 91-record retrospective QA (current):** All source records replayed, 72 numeric experience statements reviewed, 59 advanced title markers, 84 exact content signatures, 77 canonical links, 57 source-reconciled salaries. Current data dictionary, Home, Methodology, Data Preparation, Market Baseline and Skill Gap pages are synchronized. Use the reviewed private panel for future career evaluation. The earlier 28-record audits are historical subgroup evidence.

**Step 30 - Preliminary career scorecard:** nine segments, seven evidence-eligible on the combined 91-record sample. Three normalized dimensions, four weight scenarios and three sample views. Segment skill benchmarks are separate; actual team ratings remain pending. See [Career Scorecard](career_scorecard.qmd).

**Step 31 - Graduate-first MCDA (current):** six evidence-derived criteria, 50/30/20 group allocation, 91/77/48 sample views, fixed evidence gates, cosine skill-transfer proxy, missing-field bounds and interactive preferences. Step 30 is historical. No future growth, promotion or hiring prediction.

**Step 32 - M04 technical checkpoint:** frozen core/adjacent scope, 18 passing tests, four exact EC2 output hashes, and market-based recommendations draft. Full readiness remains pending actual consented team assessments and contribution/access confirmation. See [checkpoint](docs/STEP32_M04_CHECKPOINT.md).

**Step 33 - M05 final market analytics and report draft:** Option C decomposition, pair-order agreement, limited unknown-data comparisons and English Quarto Word working report. See [Final Analytics](final_analytics.qmd) and [research record](docs/STEP33_M05_FINAL_ANALYTICS.md). Final submission remains pending actual team assessments and confirmed contributions.

**Step 34 - Jupyter Notebook migration:** 48 analytical notebooks with English Markdown and sequential Python cells. All notebook formats validated; five core notebooks executed on EC2 with nine exact output hashes. See [historical notebook index](archive/notebooks/README.md), [inventory](outputs/step34_notebook_inventory.csv) and [migration record](docs/STEP34_JUPYTER_NOTEBOOK_MIGRATION.md). The original scripts remain supporting helpers; Quarto remains the website and report format.

**Step 35 - Main notebook organization:** [Six primary research notebooks](notebooks/README.md) replace the previous 48 split files as the coursework entry point. Historical code is preserved in [archive](archive/README.md); three Python dependencies remain under scripts. See [consolidation record](docs/STEP35_NOTEBOOK_CONSOLIDATION.md).
