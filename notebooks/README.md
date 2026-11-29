# AD688 Group 1 ? Main Jupyter notebooks

The six notebooks below are the **primary research implementation** for NAICS 513210 and Product & Data Analytics. The 91-record panel and 50/30/20 scorecard remain unchanged. Each notebook contains English Markdown explanations, the validated Python computation, evidence checks, and an aggregate-only result section.

| Order | Notebook | Purpose |
|---:|---|---|
| 1 | [Employer Research](01_Employer_Research.ipynb) | Historical employer shortlist, exact name matching, source industry reconciliation |
| 2 | [Data Preparation](02_Data_Preparation.ipynb) | Spark schema inspection, strict Full-time cleaning, occupation screening and source evidence QA |
| 3 | [Market Baseline](03_Market_Baseline.ipynb) | Expanded market evidence, 91-record QA, compensation, experience and arrangement |
| 4 | [Market Skills](04_Market_Skills.ipynb) | Eleven mapped competencies and sensitivity to links/employer concentration |
| 5 | [Team Skill Gap](05_Team_Skill_Gap.ipynb) | Consented assessment validation; private execution disabled by default pending real ratings |
| 6 | [Final Analytics](06_Final_Analytics.ipynb) | Six-criterion MCDA, contribution decomposition, sensitivity and interpretation |

## Execution

Open the repository through VS Code Remote SSH and select the authorized EC2 Python environment. Run 01?04 in order, then 06. Notebook 05 can remain pending until real team ratings are collected; it does not affect the market scorecard. Each notebook locates the repository automatically. Jobs_2026 and private data/interim panels are not tracked. Do not publish personal or raw source outputs. Only the final public aggregate display cells retain output.

The [three supporting Python files](../scripts/README.md) preserve the tested shared filtering and source-quality logic. The [archive](../archive/README.md) retains all historical sources and the earlier 48 split notebooks; it is not the current coursework entry point. The existing Quarto website and final report remain unchanged in format.

See [current inventory](../outputs/step35_main_notebook_inventory.csv) and [execution record](../docs/STEP35_NOTEBOOK_CONSOLIDATION.md).
