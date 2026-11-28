# Classroom Step 19.2 — Embed Saved SVG in Data Preparation QMD

**Teacher demonstration:** after the Plotly HTML, PNG, and SVG exports are generated, add a Markdown cell with an image pointing into the output directory, render the site, and verify the figure appears. Interactive charts may become static when embedded as SVG.

## Changes

- Added `## 5. Full-source NAICS code coverage` to `data_preparation.qmd`.
- Included the previously generated `outputs/figures/naics5132_coverage.svg` image using Markdown.
- Included an accompanying four-stage source/NAICS coverage table and methodological interpretation.
- Linked back to the reproducible Python exporter and aggregate CSV/metadata.
- Explicitly distinguished these **industry-code coverage counts** from a Product & Data Analytics job-market conclusion.

## Verification

- `quarto render` succeeded for **all five** pages.
- Rendered `data_preparation.html` contains the SVG reference and the four confirmed counts: 815,193 / 135,970 / 3,036 / 2,825.
- `_site/outputs/figures/naics5132_coverage.svg` was physically copied and measured **16,759 bytes**.
- The public site uses static SVG to avoid runtime access to EC2 or a Plotly/Jupyter kernel.

## Next

Commit and push, confirm Actions successful and live data-preparation SVG visible. Then proceed to the course-required career filter and market baseline, retaining clear warnings about missing NAICS codes.
