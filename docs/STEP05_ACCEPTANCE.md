# Instructor Step 05 — Employer Name Lookup: Acceptance Record

**Course:** MET AD688 Final Project · Group 1  
**Industry:** NAICS 5132 (2022 U.S. industry 513210), Software Publishers  
**Career pathway:** Product & Data Analytics  
**Method:** Follow classroom order — external top-ten lookup (Step 04), then search those employer names in Jobs_2026 (Step 05).

## Mandatory teacher action: completed

The external source showed ten historical "Top Businesses by Annual Sales" in NAICS 5132. Each linked NAICS Association profile carries a **2022-07-01** report date. The ten names were then searched using exact normalized names and approved aliases against all **815,193 Jobs_2026 U.S. V3** posting records.

- **10 / 10 externally identified employer names checked.**
- **7 / 10 matched** by exact or reviewed alias.
- **3 / 10 unmatched:** VMware Inc, Activision Blizzard Inc, Zillow Group Inc.
- For the seven matches: **2,135 raw postings**, **2,040 not flagged duplicate**.
- All 2,135 matched employer-name postings have **0 V3 513210 industry codes**: **1,404 assigned different NAICS**, **731 missing NAICS**. This is an evidence discrepancy, not permission to reclassify.

## Supplemental validation (not substituted for the teacher's steps)

1. **Step 5.1, commit c46f35b.** Searched all 34,242 distinct COMPANY_NAME values for plausible names/aliases. Broadcom (2 postings) and Microsoft (1,296 postings) appear only as acquisition parents for previously listed companies. Zillow Home Loans, LLC (1 posting) appears as a potential related name. None was added as a confirmed match to the original three employers.
2. **Step 5.2, commit d9e2af6.** Partitioned the original matched companies' V3 NAICS codes against the historical directory NAICS. Verified per-employer code totals reconcile to name-matched posting counts.

## Two separate analysis populations: DO NOT MIX

- **Instructor-required employer-name lookup:** ten names from a dated secondary directory, used to demonstrate whether they appear in Jobs_2026.
- **Additional industry-coded NAICS 513210 pool:** 3,036 source records identified via V3 employer NAICS, of which 2,825 were not flagged duplicate. This is an independent subset, not the "Top 10" result and not yet the Product & Data Analytics career sample.

The full dataset's NAICS coverage is limited: 135,970 / 815,193 records have non-empty V3 codes, so selection bias needs to be discussed at the data preparation stage.

## Evidence index

| Evidence | Path | Meaning |
|---|---|---|
| Ten historically listed employers and source dates | `research/employer_research_verified.csv` | Step 04 |
| Reproducible employer-name lookup | `archive/python/step05_employer_lookup.py` | Step 05 |
| Per-company name-match counts | `outputs/step05_employer_match_summary.csv` | Step 05 |
| Original matched name variants | `outputs/step05_company_name_variants.csv` | Step 05 |
| Further unmatched-name check | `archive/python/step05_unmatched_name_audit.py` / `outputs/step05_unmatched_name_candidates.csv` | Supplementary Step 5.1 |
| NAICS conflict checker | `archive/python/step05_naics_discrepancy_audit.py` / `outputs/step05_naics_discrepancy_audit.csv` | Supplementary Step 5.2 |
| Excel source/workbook tracker | `docs/AD688_5132_Research_Evidence_Register.xlsx` | Ongoing |

## Decision / acceptance

**Instructor's Step 05 employer-name search is complete with documented unresolved discrepancies.** It is not scientifically appropriate to force the historical companies into V3 industry 513210, nor to count acquisition parents as verified subsidiary vacancies. Report matches and missing outcomes explicitly.

**Next mandatory classroom step:** Step 06, the Research Introduction. Before extracting Product & Data Analytics positions, ensure the research introduction explains the chosen scope, the evidence mismatch, and the precise next data steps.
