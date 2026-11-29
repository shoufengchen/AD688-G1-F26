# Classroom Step 16.1 — First Parquet / Spark Preview

**Sequence:** Following the instructor's M02 code-reuse demonstration, create and execute an isolated, reproducible data-loading preview. The large dataset already resides on EC2 and is **not re-downloaded**.

## Code and environment

- Script: `archive/python/step16_parquet_sample_audit.py`
- EC2 Python: `/home/ubuntu/688-f26-a1-m03-a-shoufengchen/.venv/bin/python` (Python 3.12 environment with PySpark).
- Source directory: `/home/ubuntu/Jobs_2026`.
- Data files found: **20** Parquet parts.
- File read for the small preview: `jobs_2026_part_00001.parquet`.
- Spark read: `spark.read.parquet(first_part.as_uri()).limit(1000)`.
- Preview rows actually computed: **1,000**.
- Schema columns: **217**; all eight inspected key field names exist.

## Sample-only non-null checks

| Field | Present values out of first 1,000 rows |
|---|---:|
| ID | 1,000 |
| COMPANY_NAME | 1,000 |
| TITLE_RAW | 1,000 |
| V3_EMPLOYER_NAICS_CODE | 26 |
| NORMALIZED_SALARY | 69 |
| SKILLS_NAME | 1,000 |
| REQUIRED_EXPERIENCE_MIN_YEARS | 12 |
| IS_DUPLICATE | 994 |

**Important limitations:**

- The first 1,000 rows from the first Parquet part are **not** a probability sample, so these fractions cannot be treated as population-wide field completeness, let alone as NAICS 5132 data quality.
- For array-type `SKILLS_NAME`, non-null is **not necessarily non-empty**: later analysis must check actual skill list contents.
- `IS_DUPLICATE` non-null means the field exists; it says nothing about the **number of duplicate postings**. A separate `IS_DUPLICATE == True` calculation would be required.
- PySpark raised a *compatibility warning* about pandas >= 3.0 in the legacy EC2 virtual environment; the preview succeeded without using pandas. Existing project `requirements.txt` intentionally constrains pandas to <3.

## Files generated

- `outputs/step16_sample_schema.csv` — names, Spark dtypes and nullability for all 217 columns; **no posting-level records**.
- `outputs/step16_sample_field_coverage.csv` — eight fields' exploratory completeness.
- `outputs/step16_sample_metadata.json` — source paths, sample approach, scope and warnings.

## Acceptance and next step

The teacher's preview has been **executed**, not just drafted. The next incremental step will display a subset of these verified results on `data_preparation.qmd` as static text/tables and show a reproducible **nonexecuting** code cell, so GitHub Actions can publish without the raw dataset.
