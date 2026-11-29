# AD688 Group 1 ? Jupyter notebooks

The analytical implementation is available as Jupyter notebooks (.ipynb), with Markdown explanations and sequential code cells. The original scripts remain as tested supporting helpers and audit lineage. The Quarto website and Word report remain the presentation and reporting artifacts, respectively.

## Execution guide

Open the repository in VS Code or Jupyter. Select the authorized EC2 Python kernel (the verified runtime is `m03-venv`), then run the current stages in order. Raw Jobs_2026 data and private panels are not in the public repository. Do not publish raw identifiers, job descriptions, credentials, or team self-assessments. The private review notebooks require explicit opt-in and the team skill-gap notebook requires actual consented ratings. Historical notebooks document past research and are not the current source of conclusions.

## Current model and reproducibility

91 Full-time source records (28 core, 63 adjacent), 77 canonical-link sensitivity units and the six-criterion 50/30/20 graduate-first MCDA. Five core notebooks were executed in an actual Jupyter kernel on EC2. Nine output hashes match the prior results exactly. Public aggregates and figures are available under `outputs/` and `figures/`. Raw-source notebook execution outputs were cleared before publication; Step 33 retains only public aggregate summaries. Other converted notebooks have been schema-validated and code-cell-compiled, but were not individually re-executed in this conversion.

## Notebook index

### Shared validation helpers

| Notebook | Code cells | Execution status |
| --- | ---: | --- |
| [Strict Full-time policy functions](00_helpers/full_time_policy.ipynb) | 6 | Converted; not re-executed |

### Employer research

| Notebook | Code cells | Execution status |
| --- | ---: | --- |
| [Employer name lookup against Jobs_2026](01_employer_research/step05_employer_lookup.ipynb) | 6 | Converted; not re-executed |
| [Reconcile employer lookup and NAICS codes](01_employer_research/step05_naics_discrepancy_audit.ipynb) | 5 | Converted; not re-executed |
| [Audit unmatched employer names](01_employer_research/step05_unmatched_name_audit.ipynb) | 6 | Converted; not re-executed |

### Data preparation

| Notebook | Code cells | Execution status |
| --- | ---: | --- |
| [Inspect Parquet schema and sample with Spark](02_data_preparation/step16_parquet_sample_audit.ipynb) | 4 | Converted; not re-executed |
| [Audit strict Full-time coverage](02_data_preparation/step22_1_full_time_coverage.ipynb) | 4 | Converted; not re-executed |
| [Select reviewed core and adjacent Full-time records](02_data_preparation/step22_2_full_time_cohort.ipynb) | 5 | Converted; not re-executed |
| [Audit primary cohort source fields](02_data_preparation/step22_3_full_time_primary_data_qa.ipynb) | 9 | Converted; not re-executed |
| [Canonical links and source quality](02_data_preparation/step23_fulltime_source_qa.ipynb) | 12 | Converted; not re-executed |
| [Reconcile stored-source salary and experience](02_data_preparation/step25_source_evidence_audit.ipynb) | 9 | Converted; not re-executed |
| [Build private career panel; historical direct EDA](02_data_preparation/step26_market_baseline.ipynb) | 6 | Converted; not re-executed |

### Market baseline and skill analysis

| Notebook | Code cells | Execution status |
| --- | ---: | --- |
| [Consented team skill gaps (await actual assessments)](03_market_and_skills/step27_team_skill_gap.ipynb) | 4 | Pending team ratings / restricted |
| [Build expanded 91-record market and skill baseline](03_market_and_skills/step28_expanded_scope.ipynb) | 7 | PASS ? EC2 |
| [Skill demand under alternative sample views](03_market_and_skills/step29_expanded_skill_sensitivity.ipynb) | 4 | PASS ? EC2 |
| [Re-audit all 91 records and deduplication sensitivity](03_market_and_skills/step29_expanded_source_qa.ipynb) | 7 | PASS ? EC2 |

### Final analytics

| Notebook | Code cells | Execution status |
| --- | ---: | --- |
| [Six-criterion graduate-first scorecard](04_final_analytics/step31_graduate_mcda.ipynb) | 8 | PASS ? EC2 |
| [Score contributions and rank robustness](04_final_analytics/step33_final_option_c.ipynb) | 6 | PASS ? EC2 |
| [Prepare six Word-compatible figures](04_final_analytics/step33_report_figures.ipynb) | 2 | Converted; not re-executed |

### Historical audit (not current conclusions)

| Notebook | Code cells | Execution status |
| --- | ---: | --- |
| [Step19 Export Naics Coverage](90_historical_audit/step19_export_naics_coverage.ipynb) | 6 | Converted; not re-executed |
| [Step21 10 Review Summary](90_historical_audit/step21_10_review_summary.ipynb) | 4 | Converted; not re-executed |
| [Step21 12 False Negative Inventory](90_historical_audit/step21_12_false_negative_inventory.ipynb) | 5 | Converted; not re-executed |
| [Step21 13 Internship Review Summary](90_historical_audit/step21_13_internship_review_summary.ipynb) | 4 | Converted; not re-executed |
| [Step21 13 Private Internship Check](90_historical_audit/step21_13_private_internship_check.ipynb) | 4 | Converted; not re-executed |
| [Step21 14 Private Research Review](90_historical_audit/step21_14_private_research_review.ipynb) | 4 | Converted; not re-executed |
| [Step21 14 User Research Summary](90_historical_audit/step21_14_user_research_summary.ipynb) | 4 | Converted; not re-executed |
| [Step21 16 Adjacent Analyst Coverage](90_historical_audit/step21_16_adjacent_analyst_coverage.ipynb) | 5 | Converted; not re-executed |
| [Step21 17 Private R1 Review](90_historical_audit/step21_17_private_r1_review.ipynb) | 4 | Converted; not re-executed |
| [Step21 17 R1 Audit Summary](90_historical_audit/step21_17_r1_audit_summary.ipynb) | 3 | Converted; not re-executed |
| [Step21 19 Original Core Summary](90_historical_audit/step21_19_original_core_summary.ipynb) | 5 | Converted; not re-executed |
| [Step21 19 Private Core Review](90_historical_audit/step21_19_private_core_review.ipynb) | 4 | Converted; not re-executed |
| [Step21 1 Naics5132 Title Inventory](90_historical_audit/step21_1_naics5132_title_inventory.ipynb) | 4 | Converted; not re-executed |
| [Step21 20 Analyst Review Validator](90_historical_audit/step21_20_analyst_review_validator.ipynb) | 4 | Converted; not re-executed |
| [Step21 20 Private Analyst Boundary Viewer](90_historical_audit/step21_20_private_analyst_boundary_viewer.ipynb) | 4 | Converted; not re-executed |
| [Step21 22 Generic Keyword Summary](90_historical_audit/step21_22_generic_keyword_summary.ipynb) | 3 | Converted; not re-executed |
| [Step21 22 Private Generic Title Review](90_historical_audit/step21_22_private_generic_title_review.ipynb) | 4 | Converted; not re-executed |
| [Step21 23 Provisional Record Level Filter](90_historical_audit/step21_23_provisional_record_level_filter.ipynb) | 12 | Converted; not re-executed |
| [Step21 25 Primary Data Quality](90_historical_audit/step21_25_primary_data_quality.ipynb) | 9 | Converted; not re-executed |
| [Step21 2 Provisional Role Classification](90_historical_audit/step21_2_provisional_role_classification.ipynb) | 4 | Converted; not re-executed |
| [Step21 3 Description Signal Audit](90_historical_audit/step21_3_description_signal_audit.ipynb) | 4 | Converted; not re-executed |
| [Step21 4 Private Title Review](90_historical_audit/step21_4_private_title_review.ipynb) | 5 | Converted; not re-executed |
| [Step21 5 Field Feasibility](90_historical_audit/step21_5_field_feasibility.ipynb) | 5 | Converted; not re-executed |
| [Step21 7 Review Queue](90_historical_audit/step21_7_review_queue.ipynb) | 7 | Converted; not re-executed |
| [Step21 8 P1 Review Summary](90_historical_audit/step21_8_p1_review_summary.ipynb) | 5 | Converted; not re-executed |
| [Step21 8 Private Role Viewer](90_historical_audit/step21_8_private_role_viewer.ipynb) | 5 | Converted; not re-executed |
| [Step21 9 P2 Review Summary](90_historical_audit/step21_9_p2_review_summary.ipynb) | 5 | Converted; not re-executed |
| [Step24 Fulltime Link Salary Audit](90_historical_audit/step24_fulltime_link_salary_audit.ipynb) | 12 | Converted; not re-executed |
| [Step27 Skill Demand](90_historical_audit/step27_skill_demand.ipynb) | 11 | Converted; not re-executed |
| [Step30 Career Scorecard](90_historical_audit/step30_career_scorecard.ipynb) | 13 | Converted; not re-executed |

## Verification records

- [Notebook inventory](../../outputs/step34_notebook_inventory.csv)
- [Jupyter execution and exact output hashes](../../outputs/step34_ec2_notebook_execution.json)
- [Step 34 migration record](../../docs/STEP34_JUPYTER_NOTEBOOK_MIGRATION.md)
