# Classroom Step 16.2 — Publish Verified Spark Preview as Static Quarto Content

**Instructor order:** execute data loading first in the computer/EC2 environment, save results, then turn off runtime evaluation before committing to GitHub Pages.

## Static results now displayed in data_preparation.qmd

- Explains source: first of 20 Jobs_2026 Parquet files, preview limited to 1,000 rows.
- Displays actual result: 217 schema fields and eight selected non-null counts.
- Includes the Python/Spark loading snippet, linking to the fully executed script.
- Links to committed full schema CSV, field coverage CSV and execution metadata.
- Explicitly warns that this is a first-file preview only, not a population sample and not the NAICS 5132 career subset.

## Render failure found and fixed before publishing

Initial render **failed**: `ModuleNotFoundError: No module named 'nbformat'`, despite the `{python}` chunk having `#| eval: false`. This occurs because Quarto initializes the notebook execution engine when it detects an executable Python cell.

**Verified fix:** Convert the illustrative block to an ordinary `python` fenced code example, keep `#| eval: false` visibly in the snippet for pedagogical continuity, and rely on the previously executed `.py` script on EC2 for actual results. This avoids both a missing Jupyter dependency and access to unavailable raw Parquet files during the public site build.

Quarto reference: https://quarto.org/docs/computations/execution-options.html

## QA performed

- `quarto render` successfully generated all five website pages.
- `_site/data_preparation.html` generated (41,948 bytes).
- Rendered content includes the 217-field schema mention, preview scope warning, and Spark loading example.
- No dataset files or private individual posting records copied into the public repo.

**Acceptance:** safe, reproducible static data-preparation preview is ready. Next, track the evidence workbook and cross-check the automatic publish status before creating any full-sample skill/salary charts.
