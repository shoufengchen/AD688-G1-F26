# Classroom Step 08 — First Website Render & Published Page QA

**Project:** AD688 Group 1 / NAICS 5132 / Product & Data Analytics  
**Source:** instructor class transcript, approx. lines 104–120, following research rationale / BibTeX.

## Instructor action

After adding introduction references, render the Quarto project to HTML, commit the changes, and check the page is visible in the published website.

## Verified actions (2026-11-27)

- **Quarto installed on the connected Windows machine:** 1.11.9.
- **Quarto render:** passed; `_site/index.html` generated.
- **Four site pages checked locally and through GitHub Pages:** `index`, `introduction`, `methodology`, `employer_research`.
- **Public HTTP responses:** all four returned **200**.
- **Content sanity:** each generated HTML page contains the project identifier AD688; current publication was confirmed to contain the same page sizes as locally rendered pages.

| Page | Local HTML length (characters) | GitHub Pages HTTP | Published HTML length |
|---|---:|---:|---:|
| index | 31,083 | 200 | 31,083 |
| introduction | 44,157 | 200 | 44,157 |
| methodology | 33,976 | 200 | 33,976 |
| employer_research | 33,914 | 200 | 33,914 |

**Project URL:** https://shoufengchen.github.io/AD688-G1-F26/

This check confirms a working four-page prototype, **not** the completion of the final analysis product. Step 09 next examines the required Python dependency manifest shown in the lecture.
