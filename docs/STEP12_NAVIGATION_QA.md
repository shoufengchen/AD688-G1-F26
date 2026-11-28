# Classroom Step 12 — Website Top Navigation

**Lecture order:** After the first GitHub Pages workflow is active, modify `_quarto.yml` to define a top navigation bar and then render and push it.

## Current project state

The existing `_quarto.yml` already contains a `website.navbar.left` section for four pages, so we **verified and accepted** it without recreating or replacing functioning code.

| Navbar label | Source QMD | Rendered HTML |
|---|---|---|
| Home | `index.qmd` | `_site/index.html` |
| Scope & Rationale | `introduction.qmd` | `_site/introduction.html` |
| Methodology | `methodology.qmd` | `_site/methodology.html` |
| Employer Research | `employer_research.qmd` | `_site/employer_research.html` |

## Verification

- All four source QMD files exist.
- All four rendered HTML pages exist.
- All four navigation `href` entries are defined in `_quarto.yml`.
- The generated index page contains links to all four HTML pages.
- No new Data Preparation link was added prematurely; according to the classroom demonstration, the teacher creates `data_preparation.qmd` and adds its navigation entry **later**.

**Acceptance:** Navigation is correctly implemented and tested. The next teacher step is the SCSS theme file.
