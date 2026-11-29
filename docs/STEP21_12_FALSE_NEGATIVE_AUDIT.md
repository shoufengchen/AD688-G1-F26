# M02 Step 21.12 — False-Negative Audit of Excluded Job Titles

**Status:** Systematic title-level recall check, not a revised career sample.

## Scope and findings

We revisited all **1,896 title values / 2,661 postings** that the original Step 21.2 classifier had excluded. A broad **data / analyst / insights / intelligence / research / experiment** keyword search identified **152 title variants / 209 postings** worth an error-screening check.

| Reason for further title audit | Posting records |
|---|---:|
| Adjacent-domain analyst titles | 73 |
| Potentially missed Data Science internships | **6** |
| Engineering boundaries | 90 |
| Generic data/research wording | 11 |
| Manager/director boundaries | 17 |
| Product/user research boundaries | 12 |
| **All keyword-flagged** | **209** |

**Concrete discovery:** The first title rule recognized `Data Scientist` but missed several titles containing **`Data Science Intern`**. On full review the keyword queue contains **six internship postings**, not just the five visible in the initial smaller probe: `Data Science Intern (Winter 2027)` (3), `Data Science - Intern (Summer 2027)` (1), `Data Science Intern (2027)` (1), and `PhD Intern, Data Science (2027)` (1).

The internships have **not yet** been accepted: their actual job responsibilities, employer/source coding and relevance to Product & Data Analytics must be checked. The other 203 flagged postings also do not automatically become in-scope merely because they contain a keyword.

## Evidence

- `archive/python/step21_12_false_negative_inventory.py` — reproducible search of all excluded title-frequency records.
- `outputs/step21_12_excluded_keyword_audit.csv` — title, count, original exclusion rule and review reason.
- `outputs/step21_12_excluded_keyword_metadata.json` — reconciled totals.

## Next

Examine the actual `BODY` and SOC values of the **six internship postings**, then review the Product/User Research titles and any other ambiguous false negatives. A revised title rule will be tested only after the false-negative evidence is recorded and the primary/sensitivity boundaries are explicit.
