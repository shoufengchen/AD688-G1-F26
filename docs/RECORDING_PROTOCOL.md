# AD688 Group 1 — Evidence & Submission Protocol

**Research:** NAICS 5132 / Product & Data Analytics  
**Team repo:** https://github.com/shoufengchen/AD688-G1-F26  
**Master record:** `docs/AD688_5132_Research_Evidence_Register.xlsx`

## Non-negotiable ordering

Follow the instructor's demonstration and project instructions in sequence. A step cannot be marked complete merely because an extra audit or alternative method was run. Supplementary analysis is labeled separately and must not replace a required step.

## Every step needs a traceable record

1. **VS Code / EC2 technical work:** save the exact `.py`, `.qmd`, config or query to the team repo. Run and verify it, then commit and push to `main` (or a reviewed branch). Record the commit SHA and output location in the Excel `Step Tracker`.
2. **Google/TinyFish/company/literature research:** update `Step04 Top10`, `Sources`, or the relevant Excel worksheet. Record the title, publisher, source URL, source/report date, and the specific fact supported. Preserve historical-vs-current qualifications.
3. **Dataset queries and quality reviews:** export only public-safe aggregate results into `outputs/`; update the workbook's step-specific worksheet and `Step Tracker` with dataset version, record-count checks, match rules, limitations and next verification.
4. **Formal narratives / reports when appropriate:** draft a separate Word/Quarto report, using the same evidence already registered; do not let the Word/Quarto text contradict the Excel or computed outputs.
5. **Acceptance gate:** mark Done only after source links, rerunnable code (where applicable), data outputs and the published or committed artifact all exist and agree.

## Source and data hygiene

Never invent company rankings, treat a 2022 employer directory as a 2026 hiring ranking, mix employer NAICS with job titles, or automatically merge parents with subsidiaries. Preserve missing/unmatched outcomes. Do not commit `.env`, credentials, private student assessments, or raw restricted job data.

## Current evidence

- Step 04: ten historical NAICS Association profiles from July 1, 2022; recorded in Excel and `research/employer_research_verified.csv`.
- Step 05: employer name matching across 815,193 Jobs_2026 US V3 records; reproducible script `archive/python/step05_employer_lookup.py`; results `outputs/step05_*.csv` and `.json`; seven source employers found by reviewed aliases, three not found; **manual NAICS/alias review still open**.

## Updating the master workbook

Open the workbook in the team repo, record each new step on the correct worksheet, save it, and commit/push the workbook along with code or the corresponding source/aggregate record. If another team member edited the file, pull first and reconcile changes; do not silently overwrite their work.

## Verified execution log for Steps 08-16
The team workbook docs/STEP08_16_EXECUTION_LOG.xlsx records each classroom step, its individual GitHub commit, Spark-preview QC, and successful Actions/Pages checks. It supplements (rather than replaces) the historical top-ten employer master workbook.
