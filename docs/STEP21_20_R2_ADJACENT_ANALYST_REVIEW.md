# M02 Step 21.20 — Review of R2 Adjacent Analyst Duties

**Scope:** Twenty-two previously excluded job-title variants, **25** NAICS 513210 postings not flagged duplicate, prioritized R2 in the false-negative audit.

## Source-based review

All R2 titles were checked using actual Jobs_2026 `BODY` / `HTML_DESCRIPTION_TEXT` on EC2, recording a paraphrase rather than copying job advertisements to GitHub. **20** source records had readable job text; **5** were missing descriptions and remain unverified.

Among **20 described** postings:

| Evidence classification | Described postings | Example boundary |
|---|---:|---|
| Operations/finance/revenue/supply-chain/business-systems analytics (sensitivity) | **11** | Financial forecasts, support-staff capacity SQL, sales operations or forecasting software internship |
| Software support, business-system administration/implementation (other track) | **7** | Salesforce support, revenue-system UAT, technical client troubleshooting |
| Insufficient direct duties evidence | **2** | Generic source descriptions without verified analysis tasks |
| **Total described** | **20** | |
| **Missing source job description** | **5** | Cannot inherit a similarly titled posting’s tasks |
| **All R2 records** | **25** | |

The R2 group contains **no directly confirmed new Product/User Data Analytics practitioner**. Some roles are genuinely analytical but operate in finance, supply chain, support operations or GTM systems rather than product metrics. The supply-chain analyst internship is retained as an **adjacent career**, not automatically mixed with the product-data internship results.

**No final inclusion decision** was assigned. The R2 categories are provisional job-duty dispositions, and all fields/record-level overlap must be validated before analysis denominators are frozen.

## Evidence

- Private source viewer: `archive/python/step21_20_private_analyst_boundary_viewer.py`.
- Manual classification: `research/step21_20_r2_review_decisions.csv`.
- Validator: `archive/python/step21_20_analyst_review_validator.py`.
- Verified output: `outputs/step21_20_r2_review_summary.csv` and `outputs/step21_20_r2_review_summary_metadata.json`.

**Next:** Review R3 remaining 40 postings, which mostly represent security/compliance/accounting/support analysts. Do not claim these are Product Analysts merely because the title contains the term Analyst.
