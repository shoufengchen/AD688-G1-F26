# Step 5.1 — Review of the Three Unmatched Employer Names

**Target industry:** NAICS 5132 / Software Publishers  
**Dataset:** Jobs_2026 US V3 (20 Parquet files; 815,193 postings)  
**Lecture order:** Step 4 external Top 10 discovery completed; Step 5 employer-name matching in progress.

## What was checked

The exact normalized matches in the ten-company lookup gave no matches for **VMware Inc**, **Activision Blizzard Inc**, and **Zillow Group Inc**.

A second read-only pass over all `COMPANY_NAME` values (34,242 unique names) searched for spelling/brand clues and plausible parent-company names. It produced a **candidate list**, not any extra accepted employer matches. The script intentionally does not change Step 5 accepted counts.

## Findings to review

- **VMware:** No VMware-named row was found. `Broadcom` appeared in **2 postings** as an acquisition-parent clue, **not** a VMware posting match. Broadcom's 2023 acquisition is documented separately.
- **Activision Blizzard:** No Activision- or Blizzard-named row found under the tested names. `Microsoft` appeared in **1,296 postings** as an acquisition-parent clue, **not** an Activision Blizzard match. Generic similar names (e.g. *2K Games*) were *not* accepted as matches.
- **Zillow Group:** No Zillow Group or Zillow employer-name row found; **`Zillow Home Loans, LLC` appears in 1 posting**. This is a **potential subsidiary mention**, not proof of a software-publishing employer match. Zillow Home Loans has a different operating activity and must be reviewed separately. Similar names such as *Willow* and *Trulioo* are false-positive search candidates.

## Decision

**Accepted Step 5 matches remain 7/10 employer names.** The three unmatched parent employers retain `0` matched postings, pending any documented legal-name or entity review. Do **not** append parent-company or subsidiary postings to the historical Top 10 list automatically.

## Files

- Reproducible script: `archive/python/step05_unmatched_name_audit.py`
- Candidate report: `outputs/step05_unmatched_name_candidates.csv`
- Machine-readable summary: `outputs/step05_unmatched_name_summary.json`

**Next substep:** separate confirmed vs conflicting employer NAICS codes from the source-linked companies; record each classification mismatch without overriding the Jobs_2026 values.
