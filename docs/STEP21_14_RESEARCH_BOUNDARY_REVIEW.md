# M02 Step 21.14 — Product/User Research False-Negative Boundary Review

**Scope:** Eleven excluded title variants / **12** NAICS 513210 postings, identified in the Step 21.12 title-recall audit.

## Evidence status

- **10** postings with readable job descriptions inspected privately on EC2.
- **2** `Researcher, Core Product Strategy` postings have no usable descriptions; no duties were assumed.
- Only title counts, paraphrased evidence and scope decisions were saved. No original job-ad text or job IDs were pushed.

## Provisional decisions among the 10 described postings

| Decision | Count | Example |
|---|---:|---|
| Adjacent UX / user research | **3** | User interviews, usability tests, feature discovery |
| Adjacent AI evaluation research | **2** | Notion AI-product rubrics, studies and evaluation operations |
| Senior research management | **1** | Manages a UX research team and strategy |
| Product design, not data-analysis practitioner | **1** | Senior Product Designer for AI research tools |
| Requires deeper duty evidence | **3** | Available excerpt focused on employer description rather than actual tasks |
| **Described total** | **10** | |
| Missing job descriptions | **2** | Not classified |
| **All 12 records** | **12** | |

**Decision:** These occupations should **not** automatically enter the strict **Product & Data Analytics** sample. UX Research, User Research and AI Evaluations are useful adjacent pathways, but the core must remain focused on product/user data measurement and analytical methods. Their results can be reported separately if a broader research-sensitivity cohort is warranted.

The `V3_SOURCE_SOC_NAME` value for one User Researcher (AI Evaluations) entry says "Data Scientists", showing why SOC labeling alone cannot replace actual duty review.

## Saved evidence

- Private reviewer: `archive/python/step21_14_private_research_review.py`.
- Decision audit: `research/step21_14_user_research_decisions.csv`.
- Reconciliation script: `archive/python/step21_14_user_research_summary.py`.
- Summary JSON: `outputs/step21_14_user_research_summary.json`.

## Next validation gate

The original excluded population still contains other domain-specific Analyst titles. Before final freeze, review the high-risk subset of the **73** adjacent analyst-domain postings, then make the primary and sensitivity selection code explicit and rerun all count/coverage checks.
