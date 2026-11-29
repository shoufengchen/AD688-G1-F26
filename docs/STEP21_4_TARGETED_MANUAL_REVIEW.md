# M02 Step 21.4 — Targeted Manual Review of Ambiguous Roles

**Status:** Partial, evidence-based review. **NOT the final Product & Data Analytics cohort.**

## Procedure

Using the `BODY` text field, `V3_SOURCE_SOC_NAME`, and the title-level classifications, we examined responsibility-centered excerpts for **15 targeted job-title variants covering 36 postings** among the previously flagged review set. Some variants contain incomplete job-description coverage; a title's observed responsibilities must **not** be assumed to apply to every posting with the same title.

- Private review script: `archive/python/step21_4_private_title_review.py`.
- Documented title-level decisions: `research/step21_4_targeted_manual_review.csv`.
- No actual job descriptions or individual postings were committed; only paraphrased evidence and aggregated posting counts appear in the audit log.

## Key evidence and decisions

- **Potential additions to expanded Product & Data Analytics:** family-experience data scientists, social product data scientist, and core-data scientist whose job descriptions explicitly describe feature evaluation, experiments or causal inference. Some same-title postings lack the original description, so those remain unverified.
- **A broader Data Analytics sensitivity sample may include:** a Business Analyst I position emphasizing KPI definitions and business data requirements; marketing growth analysts emphasizing retention and metrics. These are **not automatically** included in the strict product-analytics base cohort.
- **Kept outside strict Product Analytics:** finance data science, people/HR analytics, revenue operations analytics, Data Platform Product Manager, and director-level BI management. Technical data platform and engine-telemetry science are tracked as adjacency rather than automatic Product Analyst roles.
- **Unresolved:** some social/marketing/finance Data Scientist postings have no usable `BODY` content; no description-based job-duty classification can be claimed for them.

## Scope discipline

The initial taxonomy's **41 provisional core postings and 123 review postings remain unchanged** by this *qualitative audit*. The CSV records evidence for potential revisions, not a reclassified census. Only after reviewing the remaining relevant records and setting a transparent final role inclusion rule can we calculate market salaries, skills, and recommendations.

## Validation

- Reviewed title variants: 15.
- Source posting counts represented by these title variants: 36.
- Manually examined up to two nonempty description excerpts per title.
- SOC labels checked alongside the excerpt.
- Fields used: `TITLE_RAW`, `BODY`, `HTML_DESCRIPTION_TEXT`, `V3_SOURCE_SOC_NAME`.
