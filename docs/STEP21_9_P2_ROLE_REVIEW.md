# M02 Step 21.9 — P2 Ambiguous Analytics/Business Role Review

**Status:** Qualitative review of P2 job-duty evidence. **Not a final cohort definition.**

## Scope

- Input: 26 P2 job-title variants representing **33** NAICS 513210 postings not flagged as duplicates.
- Private EC2 inspection of actual BODY/HTML_DESCRIPTION_TEXT and source occupation labels.
- **31** postings had nonempty text available for review; **2** postings had no text, so they are **not automatically classified**.
- No original job descriptions, individual posting identifiers or recruiter contacts were pushed.

## Preliminary conclusions for 31 described postings

| Role-duty disposition | Described postings | Interpretation |
|---|---:|---|
| Potential **primary product/data analytics** | **1** | Business Operations Analyst with ad-product economics, user segmentation and monetization analysis |
| Adjacent **sensitivity analysis** | **22** | Automotive KPI/reporting, marketing/growth measurement, HR, sales/revenue operations, data modeling/analytics engineering or healthcare analytics |
| Other track / not directly analytics practitioner | **4** | Product requirements/QA coordination, admin operations, accounting operations or SAP platform DevOps |
| More duties evidence needed | **4** | Some descriptions mainly showed company background or compensation rather than job tasks |
| **All available described postings** | **31** | |
| **Missing descriptions** | **2** | Cannot inherit another posting's duties |
| **P2 total** | **33** | |

The *Business Operations Analyst* is the one new direct product-analytics **candidate**, because the visible job responsibilities include modeling ad-product economic value, user segmentation and product monetization. This is evidence-based but remains provisional until the executable record-level filter is tested.

## Critical distinctions

- Product analytics and marketing growth analytics overlap, but a marketing-focused role is **not silently counted** as a Product Analyst.
- People Analytics / Finance Analytics / Clinical Data Analyst are real analytics careers but different domains; they belong, if relevant, in a clearly labeled **sensitivity cohort**, not the strict product-focused sample.
- Data infrastructure / Analytics Engineer roles may support product measurement without performing the same occupational function.
- A job containing the word "analytics" can be a DevOps engineer or purely administrative position.

## Files

- `research/step21_9_p2_review_decisions.csv` — all 26 titles, paraphrased evidence and role boundary.
- `archive/python/step21_9_p2_review_summary.py` — validates record counts, available text and disposition totals.
- `outputs/step21_9_p2_evidence_summary.csv` / `outputs/step21_9_p2_evidence_metadata.json` — aggregate evidence.
- `archive/python/step21_8_private_role_viewer.py` — shared private EC2 inspection mechanism (no raw output committed).

**Next:** P3/P4 residuals, then evaluate false-negative title exclusions. The preliminary 41/123/2661 title split remains unchanged until final inclusion rules are approved.
