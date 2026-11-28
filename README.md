# AD688 Group 1 — Product & Data Analytics Career Compass

**Course:** BU MET AD688 — Big Data and Cloud Analytics for Business  
**Industry:** 2022 NAICS **5132 — Software Publishers**  
**Career pathway:** **Product & Data Analytics**  
**Status:** M01 foundation; labor-market figures have **not** been validated.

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

Planned later pages: `data_preparation.qmd`, `market_baseline.qmd`, `skill_gap_analysis.qmd`, `career_evaluation.qmd`, `final_analytics.qmd`, `final_recommendations.qmd`, and `final_report.qmd`.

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

**Current progress:** a documented ten-company NAICS Association *candidate* shortlist has been added. Those profiles mostly date to 2022, and there is no verified 2026 ranking or Jobs_2026 match yet. **Next step:** reconnect EC2, inspect Jobs_2026, verify current classifications and company identifiers, and complete the employer match audit.
