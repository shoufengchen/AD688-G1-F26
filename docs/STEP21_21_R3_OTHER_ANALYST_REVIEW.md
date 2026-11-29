# M02 Step 21.21 — R3 Other Analyst-Title Boundaries

**Stage:** Full title-variant and available `BODY` duties audit of the last R3 false-negative group. This is **not** a final Product/Data Analytics cohort.

## Checked scope

- **30** R3 title strings, representing **40** NAICS 513210 postings not flagged duplicate.
- **35** have readable descriptions, **5** have no usable job text. We read descriptions privately on EC2 and only saved paraphrased evidence and counts.
- Roles were classified conservatively into security/GRC, HR/compensation, business/operations, technical support, account/payroll, or still-undetermined categories.

| Preliminary disposition among described postings | Records |
|---|---:|
| Security/GRC risk/compliance (adjacent specialty) | **13** |
| HR/pay/compensation analytics (adjacent specialty) | **4** |
| Operations SLA/policy analytics (adjacent specialty) | **2** |
| Technical or client support / QA testing | **6** |
| Deal desk, proposal or other nonanalytics professions | **4** |
| Accounting/payroll operations | **3** |
| Insufficient job-specific duty evidence | **3** |
| **Descriptions reviewed** | **35** |
| Missing descriptions — remain unverified | **5** |
| **R3 source postings** | **40** |

**Conclusion:** No additional job in this group has adequate evidence for direct product measurement, product experiments, or BI/Data Analyst work within our strict defined career path. Analytical work in `Senior Compensation Analyst` and `Service Command Analyst` is real, but the occupational domain differs from Product & Data Analytics. Title-based SOC labels sometimes conflict with actual responsibilities and are not sufficient to overrule `BODY`.

**Methodological limitation:** A title-level summary of available descriptions must not be assigned to a same-title posting lacking text. Job posting count does not prove distinct active vacancies.

## Evidence

- Private EC2 viewer shared with R2: `archive/python/step21_20_private_analyst_boundary_viewer.py`.
- Manual title dispositions: `research/step21_21_r3_review_decisions.csv`.
- Reconciliation script shared with R2: `archive/python/step21_20_analyst_review_validator.py`.
- `outputs/step21_21_r3_review_summary.csv` and `outputs/step21_21_r3_review_summary_metadata.json`.

## Next gate

The **R1 (8) + R2 (25) + R3 (40) = 73** excluded Analyst-title candidates have now received a traceable duties review (or explicit unavailable-text status). Together with P1–P4, internships and Product/User Research, we can construct a **record-level** primary-vs-sensitivity rule, validate contradictions, consider source duplication and record-level missing text, then freeze the analytical sample.
