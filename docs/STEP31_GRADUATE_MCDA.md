# Step 31 - Graduate-first six-criterion MCDA

## 1. Objective and scope

Which software-publishing analytics pathways balance immediate employability and transferable skill development for recent business analytics graduates? The current population is 91 reviewed strict Full-time source postings (28 direct, 63 adjacent) in NAICS 513210. The 77 canonical links are not verified vacancies. This model supersedes the three-criterion prototype. The team selected **50% employment feasibility, 30% development proxy, 20% other benefits**. Only criteria supported by our dataset enter the model.

## 2. Six criteria (0?100)

| Goal | Criterion | Weight | Formula |
|---|---|---:|---|
| Employment | A: Accessibility | 25% | 100 ? short relevant years (1?2) AND no advanced title marker / reviewed numeric-year records |
| Employment | O: Observed opportunities | 15% | 100 ? distinct canonical links / 18 (fixed full-panel maximum) |
| Employment | D: Employer diversity | 10% | 100 ? (1 ? HHI); HHI = sum of squared employer-label posting shares |
| Development proxy | T: Skill transferability | 30% | 100 ? mean cosine similarity to other eligible full-panel career skill profiles |
| Benefits | S: Compensation | 15% | clip(100 ? (median reconciled annual USD midpoint ? 100,000) / 200,000, 0, 100) |
| Benefits | F: Work flexibility | 5% | 100 ? remote or hybrid / known work arrangement |

**Score = 0.25A + 0.15O + 0.10D + 0.30T + 0.15S + 0.05F.**

These are descriptive proxies, not hiring probabilities. Only eight records meet the short-experience/title screen; some years are preferred, domain-specific or degree-conditional. They span eight links and eight employer labels, and five have reconciled pay. Overall opportunities include senior roles. Employer diversity uses source labels, not consolidated corporate parents. Compensation measures advertised all-career pay, not graduate starting pay. Flexibility is conditional on known modes, not a personal preference. The weights and pay anchors are analyst-selected planning choices.

A composite requires at least five source records and three reviewed numeric experience, salary, work-mode and skill-covered records, plus a nonzero mapped skill vector. Missing dimensions are blank, not zero; there is no reweighting over missing criteria. These are descriptive minimum gates, not statistical confidence guarantees.

## 3. Current scorecard

| Career segment | n | A | O | D | T | S | F | Score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Product / Growth | 21 | 11.1 | 100.0 | 66.2 | 74.2 | 71.3 | 11.1 | 57.9 |
| Data Science / Platform | 19 | 7.1 | 94.4 | 44.3 | 42.5 | 83.9 | 27.3 | 47.1 |
| Risk / Security / Compliance | 12 | 9.1 | 50.0 | 76.4 | 63.4 | 45.9 | 57.1 | 46.2 |
| People / Workforce | 7 | 33.3 | 38.9 | 57.1 | 59.0 | 39.4 | 20.0 | 44.5 |
| Business / Marketing / Operations | 12 | 9.1 | 50.0 | 83.3 | 67.3 | 5.0 | 50.0 | 41.5 |
| Research | 5 | 0.0 | 27.8 | 72.0 | 72.0 | 54.8 | 0.0 | 41.2 |
| Finance / Compensation | 8 | 14.3 | 38.9 | 75.0 | 66.7 | 13.8 | 0.0 | 39.0 |
| Business Data / BI | 5 | ? | 22.2 | 72.0 | 51.8 | ? | 100.0 | ? |
| Experimentation | 2 | ? | 5.6 | 0.0 | ? | ? | ? | ? |

![](../figures/graduate_mcda/scorecard.svg)

Product/Growth leads under the default (57.9), followed by Data Science/Platform (47.1) and Risk/Compliance (46.2). The first two have only two and one short-experience candidates, respectively. Business Data/BI and Experimentation remain visible but unscored.

| Segment | Years n | Short n | Links | Employer labels | Skills n | Pay n | Mode n |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Product / Growth | 18 | 2 | 18 | 6 | 19 | 13 | 9 |
| Data Science / Platform | 14 | 1 | 17 | 6 | 16 | 14 | 11 |
| Risk / Security / Compliance | 11 | 1 | 9 | 5 | 9 | 6 | 7 |
| People / Workforce | 3 | 1 | 7 | 3 | 5 | 4 | 5 |
| Business / Marketing / Operations | 11 | 1 | 9 | 9 | 11 | 7 | 4 |
| Research | 4 | 0 | 5 | 4 | 4 | 3 | 3 |
| Finance / Compensation | 7 | 1 | 7 | 5 | 8 | 7 | 3 |
| Business Data / BI | 2 | 1 | 4 | 4 | 3 | 1 | 3 |
| Experimentation | 2 | 0 | 1 | 1 | 1 | 2 | 0 |

## 4. Skill transferability

Each segment is represented by frequencies of 11 mapped competencies among skill-covered postings. Tableau is included under BI, not separately weighted. Cosine similarity is the dot product divided by the product of Euclidean norms. The score is the average of comparisons with other nonzero full-panel profiles having at least three covered records; self comparisons are excluded. Eight reference segments qualify under the one-mention rule. Full-panel reference profiles are fixed across sample views. The stricter two-mention test zeroes counts below two and rebuilds the reference profiles. Missing similarity is not zero. This is observed skill overlap, not actual occupational transitions, future growth or promotion.

![](../figures/graduate_mcda/skill_similarity.svg)

## 5. Sensitivity

| Scenario | A | O | D | T | S | F |
| --- | --- | --- | --- | --- | --- | --- |
| Default 50-30-20 | 25% | 15% | 10% | 30% | 15% | 5% |
| Accessibility emphasis | 35% | 10% | 5% | 30% | 15% | 5% |
| Opportunity emphasis | 15% | 25% | 10% | 30% | 15% | 5% |
| Benefits emphasis within 20% | 25% | 15% | 10% | 30% | 10% | 10% |
| Employment 60-25-15 sensitivity | 30% | 20% | 10% | 25% | 10% | 5% |
| Development 40-40-20 sensitivity | 20% | 12% | 8% | 40% | 15% | 5% |

The first four scenarios retain 50/30/20; the last two test alternative allocations, not a replacement default.

| View | Scoreable segments | First | Second | Third |
| --- | --- | --- | --- | --- |
| Combined | 7 | Product / Growth (57.9) | Data Science / Platform (47.1) | Risk / Security / Compliance (46.2) |
| Latest link | 6 | Product / Growth (58.7) | Risk / Security / Compliance (46.5) | Data Science / Platform (46.3) |
| Exclude Roblox and Strava | 1 | Business / Marketing / Operations (38.4) | ? | ? |

The strict two-mention test leaves six scoreable combined segments. Excluding Roblox and Strava leaves only one segment meeting all six evidence criteria, so there is no meaningful comparative ranking in that view. Different scoreable populations must not be treated as equivalent.

![](../figures/graduate_mcda/missingness.svg)

The displayed ranges vary only unknown accessibility and flexible-mode assumptions, holding other criteria fixed; they are not confidence intervals. Accessibility lower bound uses known short/nonadvanced records over all postings; upper additionally includes unknown-years/nonadvanced records. Flexibility lower/upper assign none/all unknown modes to flexible. No actual graduate eligibility, future growth, wage growth or advancement is inferred.

## 6. Interactive preference explorer

Adjust all six weights or select a sample view. Weights normalize by their positive total; the agreed default is 50/30/20. An all-zero selection produces no ranking. Fixed evidence gates remain in effect even with zero weight on a criterion. No individual data is used.
## 7. Reproducibility and limitations

- [Six-criterion scorecard](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step31_mcda_scorecard.csv)
- [Weight and sample sensitivity](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step31_mcda_sensitivity.csv)
- [Skill similarity matrix](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step31_skill_similarity.csv)
- [Reproduction code](https://github.com/shoufengchen/AD688-G1-F26/blob/main/archive/python/step31_graduate_mcda.py)
- [Historical three-criterion model](https://github.com/shoufengchen/AD688-G1-F26/blob/main/outputs/step30_career_scorecard.csv)

Personal skill fit, work authorization, confirmed eligibility, graduate starting wages, future market growth and promotion outcomes cannot be established by this panel. Personal skill-gap assessment remains pending real ratings. This is the upgraded M03 prototype, not the M05 final deliverable.
