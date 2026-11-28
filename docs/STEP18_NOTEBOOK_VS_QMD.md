# Classroom Step 18 — Choose QMD vs Jupyter Notebook Publication

**Recording sequence:** After creating Data Preparation, the instructor demonstrated that the team can either present a QMD page with controlled code execution or use a rendered Jupyter notebook (`.ipynb`). Palmer Penguins was introduced to illustrate the *notebook and graphics export mechanics*, not as a required project dataset.

## Decision for our final product

**Chosen method:** `data_preparation.qmd` with the heavy Python/Spark analysis executed separately as versioned `.py` scripts on the approved EC2 instance. Results are exported as public-safe aggregate tables and figures and then embedded as ordinary Markdown in the website.

**Why:** This preserves:
1. a readable, multi-section Quarto website,
2. separate tested data processing steps and code evidence,
3. reliable GitHub Actions deployment without requiring the full course dataset or a Jupyter kernel,
4. the instructor's point that code and results must be visible and reproducible.

**Jupyter option:** Not used as the primary public page. If a dedicated interactive exploratory notebook is needed later, it will be kept separate from the website build and exported only after execution has been verified. The lecture's Palmer Penguins files are teaching examples and will not be submitted as our NAICS 5132 career study.

## What comes next in the classroom

The instructor comments out `fig.show()`, uses `fig.write_html()` and `fig.write_image()` to save **HTML, PNG and SVG**, creates a dedicated outputs folder, and embeds the SVG in Markdown.

We will follow this exact sequence on a carefully labeled **Jobs_2026 NAICS coverage chart**; the visual will be a data-preparation diagnostic, **not a salary or career-opportunity conclusion**.

**Acceptance:** Technology decision and rationale are documented; no user-supplied or course data modified.
