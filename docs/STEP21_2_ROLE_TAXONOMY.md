# M02 Step 21.2 — Provisional Product & Data Analytics Role Taxonomy

**Status:** Preliminary title-only classification; NOT the final approved job cohort.

## Reproducible inputs and outputs

- Source population: all 2,825 postings coded `V3_EMPLOYER_NAICS_CODE == 513210` and not flagged as duplicates.
- Input aggregation: `outputs/step21_1_naics5132_title_inventory.csv`.
- Rules (with precedence and rationale): `research/step21_2_role_taxonomy.csv`.
- Reproducible script: `archive/python/step21_2_provisional_role_classification.py`.
- Results: `outputs/step21_2_preliminary_title_classification.csv` and `outputs/step21_2_preliminary_title_classification_summary.json`.

## Preliminary results — title text only

| Decision | Posting records | What this means |
|---|---:|---|
| **Core — provisional** | **41** | Direct Product Analyst, Data Analyst, BI Analyst, or explicitly product-linked Data Scientist titles |
| **Manual review** | **123** | General Data Scientist, analytical managers, analytics engineering, domain-specific analyst, ambiguous insights and related roles |
| **Exclude from direct pathway** | **2,661** | Sales, nonanalytics general management, software engineering, ML engineering and other unrelated titles |
| **Total** | **2,825** | Fully reconciled to the source inventory |

The 41 preliminary core records are **not** a final count of Product & Data Analytics job opportunities. Even a matching title may have mismatched duties. The 123 review records must be tested before any inclusion choice. Note that the review category includes potentially relevant Data Scientist and Business Analyst titles, as well as some higher-level management roles.

## Audit decisions

- Ordinary `Product Manager` is **not** automatically treated as `Product Analyst`.
- `Software Engineer`, `Data Engineer` and `Machine Learning Engineer` are outside this target pathway by default.
- Analytics managers are reviewed separately because senior leadership requirements may distort early-career opportunity analysis.
- Marketing/finance/clinical analysts require checking actual analytical and product responsibilities.
- `Data Scientist` is provisional core **only when product/growth/consumer/experiment-related title clues exist**; generic Data Scientist is sent to manual review.
- The first rule draft over-classified manager/engineer titles as review; it was tightened **before this Commit**. Final recorded results: 41 core / 123 review / 2,661 excluded.

## Next gate

Inspect representative titles and descriptions for core and reviewed categories inside the authorized EC2 environment, identify false positives/false negatives, then publish a defensible final filter and its sample statistics. No raw job descriptions, personal information, or full job rows should go into the public repository.
