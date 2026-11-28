# Classroom Step 14 — Data Preparation QMD Framework

**Order in the instructor's class demo:** after navbar and theme work, create the second content page `data_preparation.qmd` and add its page link to the Quarto navbar. Only then reopen the old assignment to copy and adjust Parquet import logic.

## Changes

- Created `data_preparation.qmd` with product purpose, dataset provenance, NAICS/career scope, planned workflow, and an honest "framework only" status.
- Added `data_preparation.qmd` to `project.render` in `_quarto.yml`.
- Added `Data Preparation` to the `website.navbar.left` menu, after `Employer Research`.
- Did not prematurely add model results, job market chart claims, or a dynamic Spark execution block.

## Validation

- `quarto render` ran successfully for **five pages**.
- Generated `_site/data_preparation.html` of 31,744 bytes.
- The generated homepage includes the `data_preparation.html` navigation link.
- Source Jobs_2026 dataset stays on EC2 and has not been committed.

## Next mandatory substep

Reopen M02/previous assignment's Parquet-loading code and document the exact reusable source, before adding one small, testable data loading cell.
