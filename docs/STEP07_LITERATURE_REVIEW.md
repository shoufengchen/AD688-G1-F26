# Step 07.2 — Evidence-Based Literature Review and BibTeX Audit

**Lecture sequence:** Google Scholar → check a relevant paper → capture BibTeX in `references.bib` → summarize the paper in research introduction → render/commit.

## Paper 1 — Stotz, Anderson & Drews (2026)

**Publication:** *Mapping the Skills and Roles of Experimentation in Software Organizations: Evidence from 1,800 Job Postings*, CHASE 2026 (ACM), DOI: https://doi.org/10.1145/3794860.3794888.  
**Verified against:** https://fis.leuphana.de/en/publications/mapping-the-skills-and-roles-of-experimentation-in-software-organ/ (peer-reviewed publication record and abstract).

**Evidence summary:** The authors analyze almost 1,800 advertisements from a specialized experimentation-related job board collected in 2022–2025, classify roles into groups such as Product and Data & Analytics, and examine differing skill requirements across families. The publication supports defining product experimentation as a distinct cross-functional analytics practice.

**Transfer to our analysis:** Use this **as conceptual support for job-family taxonomy and skill definitions**. We must not import the paper's posting totals, proportions, or industry coverage into our separate Jobs_2026 / NAICS 5132 sample.

## Paper 2 — Kohavi, Longbotham, Sommerfield & Henne (2009)

**Publication:** *Controlled experiments on the web: survey and practical guide*, *Data Mining and Knowledge Discovery* 18:140–181. DOI: https://doi.org/10.1007/s10618-008-0114-1.  
**Verified against:** https://link.springer.com/article/10.1007/s10618-008-0114-1 (official journal article abstract and bibliographic record).

**Evidence summary:** The authors describe online randomized controlled experiments and A/B testing as methods for estimating how product changes affect user behavior. They highlight operational concerns such as statistical power, sample size, variance reduction, experiment-system architecture, and randomization. This supports treating experimentation methodology as a possible competency in Product & Data Analytics roles.

**Transfer to our analysis:** Only tag A/B Testing and experiment-design skills when the dataset provides relevant title/description/skill evidence; **do not assume all Product Analysts require this skill**.

## Industry context — U.S. BLS (2026)

**Publication:** *Industry and occupational employment projections overview and highlights, 2024–34*.  
**Official source:** https://www.bls.gov/opub/mlr/2026/article/industry-and-occupational-employment-projections-overview.htm

**Evidence summary:** National software-publishing employment projections give context to why this industry warrants study.

**Transfer to our analysis:** A forecast for all workers in the industry is **not** the observed number of current Product & Data Analytics vacancies.

## Integrity checks

- DOI, authors, year and publication venue were checked against official publication records.
- Both academic papers are separately listed in `research/step07_literature_log.csv` and `references.bib`; the website cites them via `@key`.
- Google Scholar itself returned an automated verification page when accessed on the user's computer; the same research was verified through the publishers/academic research portals. Do not claim a successful Scholar BibTeX click.
- Existing `introduction.qmd` contains literature descriptions, scope limits, and citations; Quarto rendering succeeded after the reference updates.
- This completes the teacher's bibliography/short literature review stage, subject to optional additional source depth for the eventual final report.

**Next classroom sequence:** verify the site's first render/commit, `requirements.txt`, GitHub Pages and `publish.yml`, then website navigation/theme before data-preparation page creation. Much of that infrastructure existed from earlier setup, so it must be explicitly checked in order rather than skipped.
