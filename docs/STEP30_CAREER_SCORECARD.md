# Step 30 - M03 preliminary career evaluation

> Historical three-criterion prototype. Current model: [Step 31](STEP31_GRADUATE_MCDA.md).

## 1. Decision problem

The current population is 91 strict Full-time source postings (28 direct, 63 adjacent) in exact NAICS 513210, with nine descriptive career segments. The objective is to compare market signals and learning priorities, not to predict hiring probability or rank an applicant's actual eligibility. All observations come from the reviewed Step 29 panel, not simulated postings.

## 2. Score construction

Three dimensions are normalized on a 0?100 scale:

- **Observed volume:** 100 times segment posting count divided by 21, the largest segment count in the combined reference sample. Counts are source records, not verified openings.
- **Advertised pay:** clip 100 times (median reconciled annual USD midpoint minus 100,000) divided by 200,000 to [0,100]. The $100k/$300k bounds are declared analyst-selected planning anchors, not market thresholds or guaranteed compensation.
- **Shorter experience statement proxy:** 100 times the count of reviewed ordinary-route stated values or range lower bounds of one to two years divided by the number of reviewed numeric statements in the segment. This is not the share of entry-level jobs or a mandatory eligibility test; preferred, domain-specific and degree-conditional statements may be included.

The composite is the weighted sum of those dimensions. The default weights are 40%, 30%, and 30%, respectively. They express a provisional preference, not statistically estimated coefficients. The same fixed anchors are used across all sample sensitivity views.

| Preference scenario | Volume | Pay | Experience proxy |
| --- | --- | --- | --- |
| Balanced | 40% | 30% | 30% |
| Compensation focus | 25% | 55% | 20% |
| Early-career focus | 25% | 15% | 60% |
| Volume focus | 65% | 15% | 20% |

Eligibility for a composite requires at least five source records, three source-reconciled salaries and three reviewed numeric experience statements. These are descriptive minimum evidence gates, not statistical confidence guarantees. A sparse segment remains visible but is not assigned a composite; missing fields are not treated as zero. Median pay and experience are not reported at fewer than three observations.

## 3. Main scorecard results

| Career segment | Records | Pay n | Median annual USD | Experience n | 1?2 year mentions | Balanced score |
| --- | --- | --- | --- | --- | --- | --- |
| Product / Growth | 21 | 13 | $242,525 | 18 | 2 | 64.7 |
| Data Science / Platform | 19 | 14 | $267,885 | 14 | 1 | 63.5 |
| Risk / Security / Compliance | 12 | 6 | $191,895 | 11 | 1 | 39.4 |
| People / Workforce | 7 | 4 | $178,880 | 3 | 1 | 35.2 |
| Business / Marketing / Operations | 12 | 7 | $110,000 | 11 | 1 | 27.1 |
| Research | 5 | 3 | $209,500 | 4 | 0 | 25.9 |
| Finance / Compensation | 8 | 7 | $127,500 | 7 | 1 | 23.6 |
| Business Data / BI | 5 | 1 | Insufficient evidence | 2 | 1 | Not scored |
| Experimentation | 2 | 2 | Insufficient evidence | 2 | 0 | Not scored |

![](../figures/career_scorecard/balanced.svg)

Product/Growth and Data Science/Platform lead in the balanced scenario, separated by about 1.2 points. However, 16/21 Product/Growth and 18/19 Data Science/Platform records have advanced title markers. Their high market scores do not establish suitability for new graduates. Business Data/BI and Experimentation lack enough evidence for a composite and should not be interpreted as the least attractive careers.

![](../figures/career_scorecard/coverage.svg)

Evidence coverage and concentration are reported separately. The People/Workforce shorter-experience share is one of three reviewed statements, with four unknown; the plausible unknown-data bound is wide (one to five of seven). Such missingness makes any accessibility interpretation provisional.

## 4. Preference and sample sensitivity

| Career segment | Balanced | Compensation focus | Early-career focus | Volume focus |
| --- | --- | --- | --- | --- |
| Product / Growth | 64.7 | 66.4 | 42.4 | 77.9 |
| Data Science / Platform | 63.5 | 70.2 | 39.5 | 72.8 |
| Risk / Security / Compliance | 39.4 | 41.4 | 26.6 | 45.9 |
| People / Workforce | 35.2 | 36.7 | 34.2 | 34.2 |
| Business / Marketing / Operations | 27.1 | 18.9 | 20.5 | 39.7 |
| Research | 25.9 | 36.1 | 14.2 | 23.7 |
| Finance / Compensation | 23.6 | 19.9 | 20.2 | 29.7 |
| Business Data / BI | Not scored | Not scored | Not scored | Not scored |
| Experimentation | Not scored | Not scored | Not scored | Not scored |

![](../figures/career_scorecard/rank_sensitivity.svg)

| Analysis view | Scored segments | First | Second | Third |
| --- | --- | --- | --- | --- |
| Combined | 7 | Product / Growth (64.7) | Data Science / Platform (63.5) | Risk / Security / Compliance (39.4) |
| Latest link | 7 | Product / Growth (59.4) | Data Science / Platform (56.1) | People / Workforce (35.2) |
| Exclude Roblox and Strava | 3 | Risk / Security / Compliance (26.3) | Finance / Compensation (21.7) | Business / Marketing / Operations (20.9) |

The latest-link view uses 77 distinct canonical links (one missing URL excluded). The employer exclusion view keeps 48 records and removes Roblox and Strava. Product/Growth and Data Science/Platform lead the balanced full and latest-link views but do not pass the minimum gate after exclusion; only three segments remain eligible. The resulting ranks are conditional on those eligible sets and must not be compared as though all nine segments remained scoreable. Compensation-focused weighting reverses the top two in the full sample. The results are exploratory and heavily dependent on the sample composition.

## 5. Skill fit and personal learning

Eleven previously defined competencies are counted separately for each career segment, one match per posting per competency. Segment learning weights are normalized observed counts, only when at least three skill-covered records are present. Tableau is included under BI, not separately weighted. An applicant's self-assessment can later be compared with the proposed intermediate learning target of 3 using the existing [Skill Gap Analysis](../skill_gap_analysis.qmd) protocol. A segment-weighted deficit is the sum of its learning weights times max(0, 3 minus the self-rating). This is a planning measure, not measured employer proficiency. Missing team ratings are not zero, and no individual fit score is published.

Until actual consented team ratings arrive, use SQL/Python as transferable fundamentals; then choose product metrics/experimentation, financial analytics, risk/compliance or BI projects to match the target track. Specialized experience, degree conditions and eligibility must be checked against actual advertisements.

## 6. Reproducibility and limitations

- [27-row scorecard across three sample views](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step30_career_scorecard.csv)
- [Scenario rankings](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step30_scorecard_sensitivity.csv)
- [99-row segment skill benchmark](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step30_segment_skill_benchmark.csv)
- [Scorecard code and assumptions](https://github.com/shoufengchen/AD688-G1-F26/blob/main/archive/python/step30_career_scorecard.py)

This is the M03 preliminary career-evaluation logic, not the M05 final analytics deliverable. The data are a bounded 2026 snapshot. Employer concentration, title-based grouping, unverified live vacancy status, missing experience and unharmonized base/total compensation limit interpretation. The scores are not predictive probabilities. The individual and team comparison remains pending actual assessments.
