# Latest-table website update — EC2 verification

Date: 2026-11-29. Baseline: GitHub main `8511540` (M05 Final Check).

The existing Wix-reference layout is retained: white background, large centered heading, staggered architecture photographs, outline buttons, grouped navigation and the existing shared stylesheet. Recent module handoffs had replaced the homepage and navigation with the older document-style versions; this update reconnects the template to the latest research content.

## Data integration

- Preserve all latest M03/M04/M05 outputs, approved pseudonymous downloads, charts, notebooks and shared report excerpts.
- Show the confirmed three-member assessment status, 33 ratings and 11 competencies.
- Populate the homepage's three leading team priorities and the shared 11-row team table directly from the committed CSV outputs.
- Validate respondent means, below-target counts, mean positive gaps, combined/direct weights, weighted gaps and tie-aware ranks against the published ratings and competency benchmark before rendering.
- Fail a build on inconsistent tables, missing/duplicate ratings, or missing confirmation/consent. The generated include is committed because Quarto discovers includes before running pre-render commands.
- Preserve the 91/28/63 market scope and 50/30/20 market-only model. Assessment gaps remain a separate learning analysis.
- Repair reintroduced formula/range/missing-value encoding and retain the scorecard deep link.

## Execution and checks

All arithmetic validation and website rendering were run on EC2 in `/home/ubuntu/ad688-site-update-20261129`, isolated from the user's active VS Code checkout and its 01/02 review branch.

- `/home/ubuntu/.venv/bin/python scripts/refresh_site_tables.py`: validated 33 confirmed ratings, 11 team rows and both market weighting schemes.
- `/home/ubuntu/.local/bin/quarto render`: generated all 10 pages; the pre-render validation also passed.
- EC2 rendered HTML audit: 493 local links, assets and fragments checked; zero missing targets.
- The forwarded EC2 preview returned HTTP 200. Browser inspection verified the restored homepage, new team-priority section, 11-row results table and latest charts. At the observed 576px narrow viewport, the results page's document width remained 576px.
- No raw Jobs_2026 extraction or market notebook rerun was needed: this update consumes the existing reviewed public tables. No original ratings or market model outputs were changed.

Future table updates: run `python3 scripts/refresh_site_tables.py` and `quarto render` from the repository root on EC2. Quarto also runs the validation automatically during normal builds.
