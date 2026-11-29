# Step 35 ? Consolidation into six main notebooks

## Scope and decision

The six course-facing notebooks replace the earlier 48 split files as the primary analytical entry points. Preserve the 91-record reviewed panel (28 core, 63 adjacent), 77-link sensitivity view, and six-criterion 50/30/20 MCDA. No changes to the research questions, model weights, or substantive results.

The original 48 notebooks and 47 standalone Python source/utility snapshots are retained in archive. Three active Python dependencies remain for source-quality and employment-policy code reused by the notebooks. PowerShell files remain evidence workbook maintenance utilities. Historic scripts may assume the earlier paths; use the six main notebooks for current reproduction.

## Execution and QA

All six primary notebooks ran successfully using the authorized EC2 Jupyter kernel m03-venv. The fifth notebook ran its pending/disabled branch only; no private skill-gap results were computed. A presentation-cell newline syntax error was corrected in Notebooks 04 and 06; both subsequently ran successfully. The final review cells retain only public-safe aggregates and charts; intermediate outputs were cleared. The six main notebooks have 108 code cells.

All nine recorded Step 28/29/31/33 output SHA-256 hashes match the existing outputs byte-for-byte. All 18 unit tests pass. All ten Quarto site pages render. The site now links directly to the main notebooks. Existing report content and data are unchanged.

## Files

- [Main notebook index](../notebooks/README.md)
- [Inventory](../outputs/step35_main_notebook_inventory.csv)
- [Execution receipt and exact aggregate hashes](../outputs/step35_consolidated_execution.json)
- [Historical archive](../archive/README.md)

Actual consented member assessments remain pending. The report is still a working draft until those are supplied and reviewed.
