# Career Compass website refresh

Date: 2026-11-29

## Scope

Update the existing Quarto/GitHub Pages site using Wix template 3866 (General Accountant Modern) as a visual reference. Retain the repository's research pages, source artifacts and GitHub Pages workflow. The implementation uses original HTML/CSS, local Unsplash images and the existing aggregate evidence; it does not depend on Wix hosting or code.

- Centered large typography, white background, staggered architecture images, thin outlines and restrained lavender sections.
- Grouped Research and Findings menus, direct access to the scorecard and recommendations.
- Homepage coverage switch for Direct (28), Adjacent (63) and Combined (91). Counts agree with the Market Baseline coverage table.
- Shared article typography, mobile table scrolling and responsive scorecard controls.
- Repair damaged operators, ranges and missing-value symbols in published website pages.

## Review context incorporated

The Codex chat “Check AD688-G1-F26 analytics work” identified role-selection bias, direct/adjacent mixture, repeat postings, employer concentration, salary comparability and mixed experience semantics. The homepage highlights these interpretation limits; methodological review notes distinguish completed source QA from unresolved validation work. Employer-alias evidence and the exact six-digit NAICS comparison are documented as follow-ups. No analytical notebooks or computed outputs were changed, and the original raw data were not rerun locally. During integration, upstream commits d2ea137 and ed55c05 completed the private preliminary three-member assessment. These commits were retained; public completion text was synchronized without reading or publishing assessment values.

## Validation

- `quarto render`: all 10 website pages built successfully.
- Rendered HTML audit: 483 local links/assets/fragments checked, no missing targets.
- `git diff --check`: passed.
- Browser at desktop width: visually checked hero, architecture ribbon and coverage section; Research dropdown opened.
- Homepage coverage switch: Adjacent displays 53/63 skills, 41/63 pay and 33/63 known work arrangements; Combined displays 76/91, 57/91 and 45/91; Direct restores 23/28, 16/28 and 12/28.
- Following the final mobile heading refinement, the hero fits in two lines.
- Browser at 390 × 844: checked homepage and scorecard; mobile menu opened and navigated to the scorecard. Home and scorecard document widths equal the 390px viewport after the table-overflow fix.
- Scorecard: default 50/30/20 and 7 scoreable segments; Latest link 6; employer-exclusion view 1 and an explicit no-comparison message. All six weights set to zero produces “Choose at least one positive weight.” Reset restores the default.

Source image provenance: `assets/IMAGE_CREDITS.md`.
