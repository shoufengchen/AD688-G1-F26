# Step 34 ? Jupyter Notebook migration

> Historical conversion stage; the six current entry points are in [notebooks](../notebooks/README.md). Inventory and receipt paths describe the earlier layout.

## Purpose

Move the research implementation into the requested .ipynb format while preserving the established data scope, formulas, analytical results and Quarto website. Each existing analytical Python source is represented by a notebook with English Markdown explanations, sequential code cells, repository-path configuration and the original computation. The original scripts remain supporting dependencies, testable implementations and audit history.

## Verification

- 48 notebooks and 278 code cells, including the runtime configuration cells.
- All 48 notebook files validated against Jupyter notebook format on EC2.
- All code cells compile; original analytical code reconstructs exactly from the notebook cells after configuration.
- Executed Step 28 expanded scope, Step 29 source QA, Step 29 skill sensitivity, Step 31 graduate MCDA and Step 33 final Option C using the real EC2 Jupyter kernel.
- Six Step 28/29/31 aggregate files and three Step 33 aggregate files match previous SHA-256 hashes exactly.
- Private/raw-source notebook outputs cleared. Step 33 retains public aggregate output. Other notebooks have not been individually re-executed during migration; team skill-gap analysis still requires consented member ratings.

The active sample is unchanged: 91 Full-time records, comprising 28 core and 63 adjacent. The six-criterion graduate-first scorecard remains the current model. No raw course data or private team ratings were added to the public repository.

## Artifacts

- [Historical split notebook directory](../archive/notebooks/README.md)
- [Notebook inventory](../outputs/step34_notebook_inventory.csv)
- [Execution receipt](../outputs/step34_ec2_notebook_execution.json)
- [Reproducible notebook builder](../archive/python/build_notebooks.py)

Do not regenerate executed notebooks casually: the builder recreates clean notebook sources, and the execution receipts must be refreshed after any substantive code change.
