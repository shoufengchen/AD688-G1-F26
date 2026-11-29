# Classroom Step 19.1 — Export Plotly HTML, PNG and SVG from Jobs_2026

**Lecture sequence:** after Data Preparation and the Jupyter/QMD decision, the instructor replaced `fig.show()` with `fig.write_html(...)`, `fig.write_image(...png)` and `fig.write_image(...svg)`, and saved assets to an output directory. The Palmer Penguins chart was a demonstration only.

## Implemented with project data

- Reproducible file: `archive/python/step19_export_naics_coverage.py`.
- Source: all **20 Jobs_2026 U.S. V3 Parquet** files, scanned over `V3_EMPLOYER_NAICS_CODE` and `IS_DUPLICATE`.
- Only summary counts were exported; no employer names, individual posting IDs or raw descriptions.
- Chart: `NAICS 5132 Source-Coverage Funnel` using **logarithmic x-axis** because of large differences in stage size.

| Data preparation stage | Count |
|---|---:|
| All source postings | 815,193 |
| Non-missing V3 employer NAICS | 135,970 |
| NAICS 513210 software publishers | 3,036 |
| 513210 not flagged duplicate | 2,825 |

## Export files, all verified nonempty

- `outputs/figures/naics5132_coverage.html` (8,391 bytes; interactive Plotly using CDN script)
- `outputs/figures/naics5132_coverage.png` (159,976 bytes)
- `outputs/figures/naics5132_coverage.svg` (16,759 bytes)
- `outputs/figures/naics5132_coverage_counts.csv` and `naics5132_coverage_metadata.json`.

**Static image method:** `fig.write_image()` via installed Plotly 7.1.0 and Kaleido 1.5.0; both PNG and SVG succeeded. A Matplotlib fallback is coded for environments missing compatible Chrome, but **was not needed** in this run.

## Critical interpretation

These counts describe **coverage of industry codes in the source dataset**. They are NOT counts of Product & Data Analytics jobs and cannot be treated as a reliable census of employment in Software Publishers. Among all postings, most lack a nonempty V3 NAICS field.

**Next classroom step:** insert the already saved SVG or PNG as a Markdown image into `data_preparation.qmd`, then render/publish the page; do not execute the full data scan on GitHub Actions.
