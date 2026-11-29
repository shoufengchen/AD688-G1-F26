# Step 28 - Expanded career scope

> Historical evidence at this step. The current main 91-record source QA and reviewed experience results are in [Step 29](STEP29_EXPANDED_SOURCE_QA.md).

## Current analysis: expanded 91-record career scope (Step 28)

The team has expanded the analytical scope to **91 strict Full-time source postings** within exact NAICS 513210: **28 direct Product & Data Analytics records and 63 adjacent analytics-related records**. This supersedes the former direct-only main analysis. All subsequent descriptive analysis uses the combined population, with the original direct and adjacent strata reported separately when relevant. The 1,980-record strict Full-time industry population and prior filtering rules are unchanged. The expanded snapshot covers the observed January?September 2026 career-posting dates. It is not a representative census, an independent vacancy count, or a claim that all adjacent roles have direct product duties.

### Career segments and employers

| Career segment | Posting records |
| --- | --- |
| Direct: Product / Growth | 21 |
| Adjacent: Data Science / Platform | 19 |
| Adjacent: Business / Marketing / Operations | 12 |
| Adjacent: Risk / Security / Compliance | 12 |
| Adjacent: Finance / Compensation | 8 |
| Adjacent: People / Workforce | 7 |
| Adjacent: Research | 5 |
| Direct: Business Data / BI | 5 |
| Direct: Experimentation | 2 |

![](../figures/expanded_scope/families.svg)

![](../figures/expanded_scope/employers.svg)

There are 29 employer-name values (aliases are not consolidated). Roblox (32) and Strava (11) remain concentrated: 43/91 records. Adjacent groups are transparent title-based descriptive buckets; risk/security, finance and people analytics are exploratory alternative career tracks, not direct Product Analytics.

### Salary evidence and sensitivity

The adjacent records underwent the same stored BODY/SALARIES text reconciliation as direct postings. All 41 structurally eligible adjacent salaries reconcile, giving **57 eligible records** (23 BODY matches, 34 structured SALARIES matches). The remaining 34 are excluded without imputation. This is advertised annual USD midpoint evidence, not live employer confirmation or actual wages.

![](../figures/expanded_scope/salary.svg)

| Analysis unit | Salary n | Median USD | Mean USD |
| --- | --- | --- | --- |
| Combined | 57 | 216,000 | 214,472 |
| Direct | 16 | 246,262 | 236,313 |
| Adjacent | 41 | 207,545 | 205,949 |
| Latest link | 50 | 214,500 | 211,551 |
| Combined excluding Roblox and Strava | 24 | 156,000 | 154,504 |

The combined median is $216,000, lower than the narrower direct snapshot. Excluding Roblox and Strava yields $156,000 with 24 eligible records; employer and role composition still matter. There are 77 canonical link groups among 90 records with a usable URL; one has no link and is retained in the posting-level analysis only. Latest-link salary results are a sensitivity view, not verified distinct vacancies.

### Work arrangement, location and experience

![](../figures/expanded_scope/arrangement.svg)

31 onsite, 11 hybrid, 3 remote, and 46 unknown. Unknown is not imputed to onsite.

![](../figures/expanded_scope/locations.svg)

The fallback location labels appear in 63 records; 28 lack a usable label. These are raw or harmonized location mentions, including compound and regional labels (e.g., California and combined CA/New York), not verified cities/states. No state map or regional wage comparison is supported.

![](../figures/expanded_scope/experience.svg)

For an apples-to-apples comparison across all 91 records, only 15 positive structured experience values are currently usable (3 direct, 12 adjacent); 76 are missing, zero or otherwise not positive. The 22 manually reviewed direct descriptions remain a separate higher-context measure. Adjacent general experience and education statements still need manual review; no entry-level share can be inferred.

### Coverage

| Field / evidence | Combined (91) | Direct (28) | Adjacent (63) |
| --- | --- | --- | --- |
| Nonempty skill labels | 76 | 23 | 53 |
| Usable raw location labels | 63 | 18 | 45 |
| Known work arrangement | 45 | 12 | 33 |
| Positive structured experience | 15 | 3 | 12 |
| Manual description experience review | 22 | 22 | 0 |
| Stored-source-reconciled salary | 57 | 16 | 41 |
| Separated minimum education | 0 | 0 | 0 |
| Normalized state | 0 | 0 | 0 |

The cleaned expanded panel is on EC2 at data/interim/career_market_panel_expanded.csv. Public aggregate outputs and reproducible code are linked below. Historical direct-only EDA follows for comparison; do not use its smaller denominator as the current main scope.

[Expanded aggregate data](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step28_expanded_aggregates.csv) | [Expanded audit summary](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step28_expanded_summary.json) | [Expanded scope script](https://github.com/shoufengchen/AD688-G1-F26/blob/main/archive/python/step28_expanded_scope.py)



## Current expanded skill benchmark (Step 28)

The active career population now contains 91 strict Full-time source postings: 28 direct and 63 adjacent. **76/91** have extracted skills (83.5%); 65/77 latest-link units have extracted skills. Each label or competency contributes at most once per posting; no missing lists are imputed. The combined benchmark is the main learning-planning input; retain the direct and adjacent columns for pathway-specific interpretation.

![](../figures/expanded_scope/skills.svg)

| Competency | Combined count (76 covered) | Direct count (23 covered) | Adjacent count (53 covered) | Latest links (65 covered) |
| --- | --- | --- | --- | --- |
| SQL | 41 | 21 | 20 | 37 |
| Data science | 39 | 18 | 21 | 34 |
| Python | 36 | 19 | 17 | 33 |
| Data engineering | 32 | 16 | 16 | 27 |
| Causal inference | 26 | 12 | 14 | 22 |
| Statistical analysis and modeling | 26 | 14 | 12 | 23 |
| Machine learning | 21 | 8 | 13 | 18 |
| Experimentation and A/B testing | 18 | 8 | 10 | 16 |
| Product analytics and strategy | 16 | 10 | 6 | 12 |
| BI and visualization | 12 | 6 | 6 | 10 |
| Tableau | 7 | 2 | 5 | 5 |
| Excel | 6 | 1 | 5 | 5 |

SQL (41/76), Data Science (39/76), Python (36/76), and Data Engineering (32/76) lead the combined competency counts. Statistical analysis and causal inference each appear in 26 covered records. SQL and Python remain strong direct-career signals; the larger adjacent cohort contains more varied specialties and dilutes direct product-specific frequencies. The combined benchmark covers a broader career search rather than an identical occupational market.

The 11 scored learning competencies retain a proposed intermediate target of 3. The active weighted gap now uses **combined competency counts**, normalized across the 11 scored groups; the direct-only benchmark remains an alternative for direct-career planning. Tableau is still a BI subset and not separately weighted. Actual team self-assessments remain pending; no ratings are fabricated.

[Expanded skill benchmark](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step28_expanded_competency_benchmark.csv) | [Expanded raw skill labels](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step28_expanded_raw_skills.csv)
