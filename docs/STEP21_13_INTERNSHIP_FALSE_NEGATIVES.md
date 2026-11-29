# M02 Step 21.13 — Data Science Internship False-Negative Verification

**Stage:** Targeted examination of roles mistakenly excluded from the preliminary NAICS 513210 × Product & Data Analytics classifier.

## The source and the mistake

The original title filter mainly recognized **Data Scientist**, missing job titles containing **Data Science Intern**. Step 21.12 found **six source records across four title variants** that had been incorrectly excluded without checking duties. All six have readable descriptions in the `BODY` field and were privately inspected on EC2.

## Role-duty evidence and provisional outcome

| Job-title variant | Records | Observed duty evidence | Provisional outcome |
|---|---:|---|---|
| Data Science Intern (Winter 2027), Notion | 3 | Product/business insights, SQL analysis, growth metrics and dashboards | Primary Product & Data Analytics internship candidates |
| Data Science Intern (2027), Figma | 1 | User behavior, product metrics, data analysis and experiments | Primary internship candidate, but project assignment may involve infrastructure |
| PhD Intern, Data Science (2027), Figma | 1 | Product/user behavior research, causal inference, new measurement methods | Advanced primary research candidate; **PhD-specific eligibility** |
| Data Science - Intern (Summer 2027), C3 AI | 1 | Applied industrial ML and agentic AI system implementation | Adjacent applied AI/ML track, not strict product analytics |
| **Total** | **6** | | |

**Result:** **5/6** records provide evidence for product/user analytical work, although one is PhD-specific; **1/6** focuses on industrial AI implementation. The three Notion posting records are **not independently verified distinct open positions**.

## Method

- Source: `Jobs_2026` V3 NAICS code `513210`, with `IS_DUPLICATE is not True`.
- Fields inspected: `TITLE_RAW`, `BODY`, `HTML_DESCRIPTION_TEXT`, `V3_SOURCE_SOC_NAME`.
- Checked all six descriptions privately; source job-ad text was **not** committed to public GitHub.
- Programmatically validated the four observed title variants and six source records against Step 21.12.
- Decision summaries remain **provisional**, because the full primary and sensitivity cohort rules have not yet been frozen.

## Files

- `archive/python/step21_13_private_internship_check.py` — private EC2 inspection script.
- `research/step21_13_internship_role_decisions.csv` — paraphrased duty and eligibility audit.
- `archive/python/step21_13_internship_review_summary.py` — checks the six-record reconciliation.
- `outputs/step21_13_internship_review_summary.json` — reproducible summary.

## Next stage

Review the user/product research false-negative titles separately, then validate a fully documented **record-level Product & Data Analytics inclusion filter**, including how internships, non-PhD early-career opportunities and senior roles differ. **Do not simply add five to the current core-41 figure until the comprehensive filter has been tested.**
