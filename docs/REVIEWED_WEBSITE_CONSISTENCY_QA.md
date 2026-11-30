> Historical QA for the superseded 81-record site. The current website uses the restored 91-record outputs and scripts/refresh_expanded_site.py.

# Reviewed-cohort website consistency

Analysis baseline: `b4cd5cd` on `merge/ec2-02-review-20261129`; website integration branch: `codex/reviewed-cohort-site`. Date: 2026-11-29.

## Scope and provenance

The current public website consumes `reviewed_legacy_81_v1`: 81 retained records, 33 direct and 48 adjacent; 70 skill-covered records; 69 canonical links. The original 91 records are retained only as the historical screening pool. Ten were excluded and five retained records promoted to direct. Four additional sampled adjacent candidates remain pending and outside the cohort. This AI-assisted review of a historical subset is not a full industry census.

The original Wix-reference design, images, stylesheet and navigation are retained. Updates are limited to evidence, analytical explanations and data-driven page sections. Reviewed figures and notebooks come from the analysis branch. This update does not rerun the underlying private-source notebooks or publish private EC2 panels, descriptions, original assessment forms or notes. Existing approved pseudonymous assessment data remain public.

## What changed

- Homepage snapshot, field-coverage bars and JavaScript cohort switch, employer concentration and pay caveats.
- Data Preparation's current audit, with legacy figures explicitly separated in a historical disclosure.
- Market Baseline's family, employer, salary, mode, location, experience and coverage results.
- Skill benchmark denominators and stratum counts, employer/link sensitivity, team weights and recalculated direct-pathway gaps.
- Scorecard criteria: strict short-required-experience signal divided by all segment records; fixed opportunity anchor of 20 links. Six/three/one segments are scoreable in combined/link/employer-exclusion views. Business Data/BI is now scored; People/Workforce and Risk/Compliance are not.
- Static score tables, contribution decomposition, all 27 interactive score rows, weight scenarios, current within-view rank agreement, and recommendations.
- Scope statements in Introduction and Methodology; shared report excerpts now contain reviewed website evidence. The standalone Word report was not regenerated in this website task.

## Verification on EC2

Worktree: `/home/ubuntu/ad688-reviewed-site`.

- `python scripts/refresh_reviewed_site.py`: validates cohort reconciliation, all eligible score dot products, accessibility/opportunity formulas and 33 confirmed assessment ratings; generates public includes and browser payloads from source outputs.
- `quarto render`: all 10 website pages.
- `python scripts/check_reviewed_site.py`: 486 local links/assets/fragments, zero missing targets; verifies each browser score value and status against CSV, homepage denominators and separation of historical/current text. The check specifically rejects stale homepage concentration/pay text.
- `python -m unittest discover -s tests -q`: 19 tests passed.
- Browser tests: default score is Product/Growth 56.9; default/link/employer-exclusion views show 6/3/1 scoreable groups. The homepage retains the established design with 81/33/48 and direct field coverage 28/33, 20/33 and 13/33. Combined switching displays 70/81 skills, 53/81 salaries, 39/81 modes; adjacent switching displays 42/48, 33/48 and 26/48. Homepage pay/concentration text shows $241,340 across 53 and 43/81 records. A browser-detected coverage event-binding generation bug was corrected and the actual switches retested. JavaScript syntax is checked with Node when available.

Builds run `refresh_reviewed_site.py` automatically before rendering. Generated includes are tracked because Quarto resolves include filenames during project discovery. `check_reviewed_site.py` can be rerun after rendering to catch stale browser payloads and page evidence.
