# Classroom Step 11 — GitHub Actions / publish.yml

**Classroom order:** After Pages branch setup, the professor adds `.github/workflows/publish.yml`, emphasizes Python **3.12 rather than 3.14**, and checks the new GitHub Actions run and published URL.

## Our workflow implementation

The repository already had a successful Quarto `publish.yml` workflow. This step improves reproducibility and aligns the version mentioned in the lecture:

- Keep `actions/checkout@v4`, `quarto-dev/quarto-actions/setup@v2`, `quarto-dev/quarto-actions/publish@v2`.
- Explicitly set up **Python 3.12** via `actions/setup-python@v5`.
- Install the initial, narrowly-scoped `requirements.txt` using pip.
- Preserve `target: gh-pages` and `GITHUB_TOKEN` publishing environment.
- Heavy Spark processing remains on EC2. **Do not** execute 2.8 GB Jobs_2026 parquet files on GitHub Actions.
- Verify that `publish.yml` is in `.github/workflows` and the Actions run completes.

## Validation

1. YAML configuration check locally.
2. Commit and push exactly this workflow update.
3. Confirm GitHub Actions run for that commit finished successfully; where an older run is pending, explicitly report pending rather than claiming success.
4. Verify the published website still returns HTTP 200.

**Next classroom step:** revisit the `_quarto.yml` top navbar and confirm the theme SCSS is present and renders. These are separate verification commits, preserving the recorded demonstration order.
