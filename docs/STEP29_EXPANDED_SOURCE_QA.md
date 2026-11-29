# Step 29 ? Completed expanded source QA replay

## Current source quality audit (Step 29; active 91-record scope)

All 91 records were matched to the saved original Parquet data and rechecked for exact 513210 industry code, duplicate flag and strict Full-time selection. The 91-record main population, 28 direct and 63 adjacent, supersedes all earlier direct-only analysis. Two rotational program listings and one general application are flagged as special listing types; they are source postings, not confirmed independently open vacancies. No posting is counted as verified available today.

| Quality check | Combined result |
| --- | --- |
| distinct exact content signatures | 84 |
| repeat text groups | 7 |
| records in repeat text groups | 14 |
| canonical links | 77 |
| missing link records | 1 |
| reused link groups | 12 |
| records in reused link groups | 25 |
| excess link records | 13 |
| cross cohort links | 0 |
| salary conflicting link groups | 0 |

The exact-content signature includes normalized employer, title and description. Reused links and repeated descriptions are not automatically deleted. No canonical link spans both career strata and no reconciled salary ranges conflict within a link. A latest-link sensitivity keeps one record per canonical URL (date and stable source ID tie-break); one missing URL remains in the main analysis only.

### Experience source review and seniority

| Experience years / lower bound | Combined (91) | Direct (28) | Adjacent (63) | Latest link (77) |
| --- | --- | --- | --- | --- |
| 1 | 4 | 1 | 3 | 4 |
| 2 | 4 | 2 | 2 | 4 |
| 3 | 7 | 2 | 5 | 6 |
| 4 | 15 | 2 | 13 | 13 |
| 5 | 29 | 13 | 16 | 23 |
| 6 | 3 | 0 | 3 | 3 |
| 7 | 4 | 0 | 4 | 3 |
| 8 | 3 | 2 | 1 | 3 |
| 10 | 3 | 0 | 3 | 2 |
| Unknown | 19 | 6 | 13 | 16 |

The 72 reviewed numeric statements include 50 adjacent and 22 direct records; 64/91 state at least three years or a range lower bound of three years or more. They include preferred, domain-specific and degree-conditional statements. Three adjacent records have a 10-year ordinary route or six with a PhD, and one has a four-year ordinary route or two with a PhD. The direct conditional master's route remains marked. Do not treat the 19 unknown statements or the 25 unverified structured zeros as entry-level. The structured fields alone contain only 15 positive values and 51 missing values. Advanced title markers appear in 59 records; the remaining 32 do not establish entry-level eligibility. Required education is not reliably separated in the source.

### Salary-source sensitivity

| Sensitivity unit | Eligible records | Median USD | Mean USD |
| --- | --- | --- | --- |
| combined | 57 | 216,000.00 | 214,472.46 |
| latest link | 50 | 214,500.00 | 211,551.45 |
| any nonconflicting link | 53 | 216,000.00 | 214,271.18 |
| excluding roblox strava | 24 | 156,000.00 | 154,504.17 |
| combined body only | 23 | 242,525.00 | 226,840.43 |

All 57 structurally eligible annual USD records reconcile to stored BODY (23) or structured SALARIES text (34); 34 are excluded by the structural gate. Matching stored text does not establish live employer validity or equivalent base/total compensation. The latest-link and any-evidence link checks preserve different explicit selection rules. The 24-record employer-exclusion result demonstrates remaining concentration.

### Reproduction and current evidence

- [91-record posting QA flags](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step29_all_posting_qa.csv)
- [77 canonical-link audit](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step29_all_link_audit.csv)
- [Repeated-text groups](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step29_repeat_text_groups.csv)
- [Current expanded QA summary](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step29_expanded_qa_summary.json)
- [Replay code](https://github.com/shoufengchen/AD688-G1-F26/blob/main/archive/python/step29_expanded_source_qa.py)

The active restricted panel is data/interim/career_market_panel_expanded_reviewed.csv on EC2. Raw descriptions, original IDs, URLs and row-level pay are not published.


## Acceptance

Re-executed on EC2 successfully after the earlier SSH timeout. The 91-record active panel is verified, 77 canonical links are sensitivity units. Earlier 28-record audits remain historical direct-stratum evidence. Market and skills statistics use the expanded denominator; all actual member assessments remain pending.

## Expanded skill sensitivity

The earlier direct-only employer-exclusion sensitivity was rerun across all 91 records. Excluding Roblox and Strava retains 48 records and 36 covered skill lists. See [combined sensitivity](../outputs/step29_expanded_skill_sensitivity.csv) and [replay script](../archive/python/step29_expanded_skill_sensitivity.py).
