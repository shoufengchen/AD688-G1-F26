# AD688 Group 1 — Product & Data Analytics Career Compass

**Course:** BU MET AD688 — Big Data and Cloud Analytics for Business  
**Industry:** 2022 NAICS **5132 — Software Publishers**  
**Career pathway:** **Product & Data Analytics**  
**Status:** M01 foundation and first M02 data-preparation/visualization milestones complete. The final Product & Data Analytics career sample and career-market conclusions are **not yet validated**.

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

**Next substantive research gate:** validate postings/reposts and salary extraction, define final mutually exclusive Primary vs Sensitivity inclusion, and only then publish the Market Baseline and attempt any predictive model.