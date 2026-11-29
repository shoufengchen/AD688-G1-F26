# M02 Step 21.28 — Quarto Deployment and Public Website Acceptance

**Date checked:** November 28, 2026  
**Project:** AD688-G1-F26 — NAICS 5132 / Product & Data Analytics

## Verified publication chain

- Source commit containing the new `data_preparation.qmd` Section 7: [`9401a88`](https://github.com/shoufengchen/AD688-G1-F26/commit/9401a88).
- [Quarto Publish Actions run 46168053316](https://github.com/shoufengchen/AD688-G1-F26/actions/runs/46168053316): **completed, SUCCESS**.
- [GitHub Pages deployment run 46168097802](https://github.com/shoufengchen/AD688-G1-F26/actions/runs/46168097802): **completed, SUCCESS**.
- [Public Data Preparation page](https://shoufengchen.github.io/AD688-G1-F26/data_preparation.html): **HTTP 200**; inspected the actual HTML and confirmed the new heading `Executed record-level career sample`, **36** provisional primary and **95** sensitivity candidate indicators are visible.
- Original five-page Quarto site remains intact, as does the earlier NAICS SVG visualization.

The public page explicitly distinguishes the **initial 41 title-based candidates** from the **36 current record-level duty-gated provisional candidates** and warns that neither represents a verified count of distinct open jobs. The page includes evidence and limitation links to GitHub scripts, CSVs, and the master Excel.

## Methodological acceptance (not final project completion)

The classroom demonstration of data preparation, static visualization and publishing is complete. The M02 formal sample selection is **not frozen**. The next work requires source-job-repetition assessment beyond exact text, salary extraction/range validation, seniority and required-experience checks, and a final approved Primary vs Sensitivity cohort definition.

## Audit trail

- Primary/adjacent initial code: `archive/python/step21_23_provisional_record_level_filter.py`.
- Exact-content repeat and salary quality: `archive/python/step21_25_primary_data_quality.py`.
- Excel master: `docs/AD688_5132_Research_Evidence_Register.xlsx`.
- This release check is archived under `docs/STEP21_28_PUBLIC_RELEASE_QA.md`.
