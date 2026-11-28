# Classroom Step 10 — GitHub Pages Publication Source QA

**Teacher's sequence:** After the initial `requirements.txt` file, configure `Settings → Pages`, choose a branch-based publishing source, save, then check the public site.

## Our project's established publishing mode

This repository has an automated Quarto workflow that publishes its rendered site to the **`gh-pages`** branch. In the lecture the professor temporarily selected `main` during setup; our project instead keeps authored `.qmd` on `main` and finished HTML on `gh-pages` to avoid serving raw source files. This is an intentional, documented implementation distinction.

## Verification

- `git ls-remote --heads origin gh-pages main`: both branches are present.
- At verification, remote `gh-pages` commit: `1e555a6f22152fc3d87972d8bd1f768954b3d6d1`.
- Public homepage: https://shoufengchen.github.io/AD688-G1-F26/ returned **HTTP 200**, title `Product & Data Analytics Careers in Software Publishing`.
- The generated `index.html` can also be accessed from `gh-pages` through GitHub raw, returning **HTTP 200** and 31,083 bytes.

**Access limitation:** The unauthenticated GitHub Pages settings API returned HTTP 404 for the configuration endpoint, so the actual UI selection under `Settings → Pages` was **not independently read**. The successful public URL, published `gh-pages` branch, and existing workflow confirm that the publishing path works.

## Acceptance

The public site works and `gh-pages` contains the built site. Do not switch to the source `main` branch without a reason. The next classroom step is to validate the `.github/workflows/publish.yml` Actions workflow and its deployment logs.
