# AD688 Group 1 ? Main Jupyter notebooks

The six notebooks below are the **primary research implementation** for NAICS 513210 and Product & Data Analytics. The 91-record panel and 50/30/20 scorecard remain unchanged. Each notebook contains English Markdown explanations, the validated Python computation, evidence checks, and an aggregate-only result section.

| Order | Notebook | Purpose |
|---:|---|---|
| 1 | [Employer Research](01_Employer_Research.ipynb) | Historical employer shortlist, exact name matching, source industry reconciliation |
| 2 | [Data Preparation](02_Data_Preparation.ipynb) | Spark schema inspection, strict Full-time cleaning, occupation screening and source evidence QA |
| 3 | [Market Baseline](03_Market_Baseline.ipynb) | Expanded market evidence, 91-record QA, compensation, experience and arrangement |
| 4 | [Market Skills](04_Market_Skills.ipynb) | Eleven mapped competencies and sensitivity to links/employer concentration |
| 5 | [Team Skill Gap](05_Team_Skill_Gap.ipynb) | Confirmed anonymized ratings, individual and team skill gaps, direct-core sensitivity and learning recommendations |
| 6 | [Final Analytics](06_Final_Analytics.ipynb) | Six-criterion MCDA, contribution decomposition, sensitivity and interpretation |

## Execution

Open the repository through VS Code Remote SSH and select the authorized EC2 Python environment. Run 01?04 in order, then 06. Notebook 05 uses the approved pseudonymous ratings and does not affect the market scorecard. Each notebook locates the repository automatically. Jobs_2026 and private data/interim panels are not tracked. Do not publish personal or raw source outputs. Notebook 05 retains approved pseudonymous results; other notebooks retain public-safe aggregate displays.

The [three supporting Python files](../scripts/README.md) preserve the tested shared filtering and source-quality logic. The [archive](../archive/README.md) retains all historical sources and the earlier 48 split notebooks; it is not the current coursework entry point. The existing Quarto website and final report remain unchanged in format.

See [current inventory](../outputs/step35_main_notebook_inventory.csv) and [execution record](../docs/STEP35_NOTEBOOK_CONSOLIDATION.md).

### VS Code Remote SSH: Run All

Open the **EC2** copy of the repository, not the local Windows clone. Use the authorized course Python 3.12 virtual environment; the verified environment is the M03 kernel. Do not select the EC2 system Python (`/usr/bin/python3`), which does not contain the required analysis packages. The workspace default is `.venv/bin/python`; on EC2 this may be a symlink to an existing course virtual environment. If VS Code has cached another kernel, use **Select Kernel > Jupyter Kernel** and choose the authorized course kernel. Restart the notebook kernel before Run All. On a separate EC2 environment, install the notebook dependencies into an authorized virtual environment using `requirements-notebooks.txt` if necessary, and ensure Spark has a compatible Java runtime.

Run 01, 02, 03, 04, and 06 in order, allowing each to finish. Notebook 02 performs Spark and multiple source checks; a running cell is not an error. Notebook 05 runs on the confirmed pseudonymous rating input without needing raw assessment forms. Do not commit raw-source or personal execution outputs. The **Problems** counter may also include static editor/linter diagnostics; inspect actual Jupyter cell exceptions separately.

[Notebook environment troubleshooting and repair](../docs/STEP36_VSCODE_RUN_ALL.md).
