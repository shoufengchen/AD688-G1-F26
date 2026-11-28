#!/usr/bin/env python3
"""M02 Step 21.13: validate false-negative Data Science internship decisions.

Role descriptions were checked privately on EC2; only paraphrases and title
counts are saved. Does not yet change the approved title taxonomy.
"""
from pathlib import Path
from collections import Counter
import csv,json

repo=Path(__file__).resolve().parents[1]
source=repo/"outputs/step21_12_excluded_keyword_audit.csv"
decisions=repo/"research/step21_13_internship_role_decisions.csv"
with source.open(newline="",encoding="utf-8") as f:
    flagged={r["job_title"]:int(r["postings_not_flagged_duplicate"])
             for r in csv.DictReader(f) if r["false_negative_review_reason"]=="data_science_intern_possible_false_negative"}
with decisions.open(newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
assert len(rows)==len(flagged)==4
assert set(flagged)=={r["job_title"] for r in rows}
totals=Counter()
for r in rows:
    title=r["job_title"]
    postings=int(r["postings_not_flagged_duplicate"])
    available=int(r["description_available"])
    assert postings==flagged[title] and available<=postings
    totals["source_postings"]+=postings
    totals["described_postings"]+=available
    totals[r["provisional_disposition"]]+=available
assert totals["source_postings"]==totals["described_postings"]==6
summary={
    "stage":"Step 21.13: 2027 Data Science internship false-negative review",
    "title_variants":4,
    "source_posting_records":6,
    "records_with_descriptions":6,
    "provisional_primary_internship_records":totals["primary_internship_candidate"],
    "provisional_primary_phd_only_records":totals["primary_advanced_research_internship"],
    "provisional_adjacent_ml_engineering_records":totals["sensitivity_ml_engineering"],
    "critical": "5 of the 6 incorrectly excluded internship postings show direct product analytics or product/user data research responsibilities; 1 primarily concerns applied industrial AI/ML deployment.",
    "qualifiers":["The 3 Notion Winter internships are posting records, not verified distinct vacancies",
                  "Figma PhD internship is not generally open to Masters students",
                  "These are provisional false-negative corrections; sample inclusion is not frozen.",
                  "Any prospective applicant must check current eligibility and recruitment dates independently."]
}
p=repo/"outputs/step21_13_internship_review_summary.json"
p.write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(summary,indent=2,ensure_ascii=False))
