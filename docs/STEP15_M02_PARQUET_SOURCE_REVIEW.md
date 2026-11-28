# Classroom Step 15 — Recover the prior M02 Parquet-loading code

**Teacher demonstration order:** After creating `data_preparation.qmd` and its navbar entry, the instructor reopens the prior assignment, finds the Parquet loader, and copies only the reusable elements instead of re-downloading a large dataset.

## Exact prior code located on the connected EC2 instance

**M02 personal assignment**  
`/home/ubuntu/688-f26-a1-m02-a-shoufengchen/M02-A-shoufengchen.qmd`, approximately lines **104–147**:

- Import `os`, `sys`, `pathlib.Path` and `pyspark.sql.SparkSession`.
- Set `PYSPARK_PYTHON` and `PYSPARK_DRIVER_PYTHON` to the active Python executable.
- Start a local Spark session with a stable application name and local host.
- Locate `/home/ubuntu/Jobs_2026`, discover Parquet files and read with `spark.read.parquet(...)`.
- For exploration, `USE_SAMPLE = True` selects **the first Parquet file**, **not** 1,000 rows.
- Convert columns to lowercase, register `job_postings` view, print schema and show five records.

**M03 personal assignment**  
`/home/ubuntu/688-f26-a1-m03-a-shoufengchen/M03-A-Shoufeng.qmd`, approximately lines **240–264**:

- Uses `Path('../Jobs_2026').resolve()` and all sorted Parquet paths.
- Reads into Spark and registers `job_postings`; it does **not** use the M02 first-file sample option.

## Adaptation decisions for the team project

- **Reuse**: EC2 Python/Spark initialization, Parquet discovery, real schema inspection, small and reproducible test sample, SQL temp view after validation.
- **Do not copy**: personal workbook validation cells, obsolete assignment-only tables, personally named paths, or any unreviewed transformations.
- **Do not blindly assume** legacy `naics_2022_6` and present `V3_EMPLOYER_NAICS_CODE` have identical coverage/semantics. Inspect the actual 2026 V3 schema before selecting the industry.
- **Do not upload** all 20 private data Parquet parts to the public website. The course dataset already exists on EC2, so the professor's download step can be safely skipped as a *redundant download*, not as a skipped data-loading/validation step.

## Step status

The requested source code has been located and read on EC2. **This step is complete.**  
The next step creates and executes one small test cell of schema/dataset loading in the team repo, then exports a safe, static inspection artifact for `data_preparation.qmd`.
