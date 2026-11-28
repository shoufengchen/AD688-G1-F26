# Step 26 data dictionary - career_market_panel.csv

Unit: one source posting record, not one vacancy. 91 rows (28 Primary, 63 Adjacent), mutually exclusive. Exact NAICS 513210, strict Full-time, source duplicate flags excluded; no further date truncation of the valid observed period. Canonical links retained for sensitivity rather than silently deleting reused advertisements. File is stored in data/interim on EC2 and excluded from public Git.

| Variable(s) | Meaning and cleaning |
|---|---|
| source_id | Private Jobs_2026 ID; unique within panel. Never publish. |
| cohort, category | Primary or Adjacent; reviewed career-duty filter from Step 22. |
| audit_ref | Step 23 pseudonym for Primary; blank for Adjacent. |
| employer, title | Trimmed COMPANY_NAME and TITLE_RAW; employer names are labels, not consolidated parent companies. |
| posted | Valid ISO date from POSTED; invalid or missing remains blank. |
| naics, work_type | Exact 513210 and strict Full-time constants; no remote proxy. |
| canonical_url | Private normalized URL (tracking fields removed); not a verified vacancy identifier. |
| skills, skill_count | JSON list of unique trimmed SKILLS_NAME labels and list length; missing or unparseable becomes empty; zero means no extracted label, not no skill requirement. |
| work_arrangement | REMOTE_TYPES normalized to Remote, Hybrid, On-site, Unknown, Other or Mixed/ambiguous. Unknown is not onsite. |
| city_labels | JSON list of fallback CITY_NAMES labels; drop two-letter region tokens, harmonize explicit NYC aliases. Unverified mentions, not state/country inference. |
| v3_city, v3_state, v3_country | Trimmed normalized V3 job geography; absent values blank. |
| education_required_min | REQUIRED_EDUCATION_MIN retained only with required_stated status; absent remains blank. |
| education_status | EDUCATION_SEPARATION_STATUS; unknown if missing. Do not treat general EDUCATION_LEVELS_NAME mentions as minimum requirements. |
| soc | V3_SOURCE_SOC_NAME as stored; missing blank; not used to invent occupational mapping. |
| structured_years_positive | MIN_YEARS_EXPERIENCE only if positive and <=40; zeros/out-of-range/missing blank. |
| reviewed_years, experience_context | Step 25 manually reviewed stated relevant experience or range lower bound and context; conditional/preferred possible. Adjacent not reviewed; blanks never imputed. |
| pay_structural_candidate | 1 only for positive finite USD annual-unchanged selected salary with consistent bounds; otherwise 0. |
| pay_source_status | Step 25 stored-source reconciliation status for Primary; adjacent_not_source_reconciled otherwise. |
| salary_mid_usd, salary_low_usd, salary_high_usd | Private amounts from NORMALIZED_SALARY / FROM / TO, populated only for 16 source-reconciled Primary records; no imputation or speculative currency/period conversion. Extreme amounts retained if structurally valid; employer exclusion shown separately as sensitivity. |

Public CSV: step26_market_baseline_aggregates.csv uses metric, label, count and denominator. Salary histogram denominator is 16, other direct record metrics 28; city-label mentions can exceed their record denominator if multiple labels exist. Coverage rows use each cohort denominator (28/63). JSON additionally reports observed dates, salary unit sensitivity and missingness. All figures are generated from the actual EC2 data; no raw body, job ID, private URL or individual-level salary is public.


## Step 28 expanded panel amendment

The original panel remains as a reproducible historical input. The new private career_market_panel_expanded.csv retains 91 rows and adds expanded_family (title-based adjacent segment or prior direct category). Salary columns now hold only the 57 stored-source-reconciled annual USD records, including 41 adjacent; pay_source_status uses the same stored BODY/SALARIES matching rule across strata. Structured positive experience is comparable across both; reviewed_years remains direct-only. The active public benchmark is Step 28; older outputs are historical comparisons.


## Step 29 active reviewed panel amendment

The active private panel is career_market_panel_expanded_reviewed.csv (91 records). The Step 28 panel remains an input. Adjacent audit_ref is ADJ-001 to ADJ-063 in stable employer/title/date/source-ID order. reviewed_years and experience_context now cover 72 direct plus adjacent statements; blanks are unknown. alternate_degree_years records explicit alternative PhD routes for four adjacent records. structured_experience_status distinguishes missing, positive, zero_unverified and out_of_range. title_seniority distinguishes advanced_title and not_determined_by_title; listing_type_note records rotational, general application or conditional masters evidence. Source IDs and URL remain private; fingerprints are never written into published output. Current QA results use Step 29.
