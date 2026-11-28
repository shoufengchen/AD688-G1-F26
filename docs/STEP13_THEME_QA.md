# Classroom Step 13 — Theme SCSS Compilation QA

**Source sequence:** After adding the website navbar, the instructor creates `styles/theme.scss` (the transcript mentions theme CSS/SCSS) and tests the theme by rendering and publishing again.

## Verified source files

- `styles/theme.scss` exists and declares `/*-- scss:defaults --*/` variables, including primary `#204b6b`.
- `_quarto.yml` links `styles/theme.scss` in the HTML theme list following `cosmo`.
- The QMD pages render without SCSS file errors.
- The built `_site/site_libs/bootstrap/bootstrap-f53452debab4e0795a110acb60bf3178.min.css` contains the configured `#204b6b` primary color.
- The generated CSS is bundled using a hashed filename; absence of the literal string `bootstrap.min.css` in HTML is **not** a missing-stylesheet error.

## Decision

The previously authored SCSS is already compiled into the site, so it was not rewritten or restyled unnecessarily.

**Next classroom step:** create `data_preparation.qmd`, link it in the top navigation, and only then start importing the existing Parquet processing logic from the prior assignment.
