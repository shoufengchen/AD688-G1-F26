#!/usr/bin/env python3
"""M02 Step 21.14: validate excluded Product/User Research role audit.

Only summarized job duties are tracked. This does not automatically expand
the primary Product & Data Analytics career sample.
"""
import csv,json
from collections import Counter
from pathlib import Path
repo=Path(__file__).resolve().parents[1]
source=repo/"outputs/step21_12_excluded_keyword_audit.csv"
manual=repo/"research/step21_14_user_research_decisions.csv"
with source.open(newline="",encoding="utf-8-sig") as f:
    flagged={r["job_title"]:int(r["postings_not_flagged_duplicate"]) for r in csv.DictReader(f)
        if r["false_negative_review_reason"]=="product_user_research_boundary_review"}
with manual.open(newline="",encoding="utf-8-sig") as f:
    decisions=list(csv.DictReader(f))
assert len(decisions)==len(flagged)==11
assert {r["job_title"] for r in decisions}==set(flagged)
totals=Counter()
for row in decisions:
    count=int(row["posting_records"])
    has=int(row["descriptions_available"])
    assert flagged[row["job_title"]]==count
    assert 0<=has<=count
    totals["all"]+=count
    totals["described"]+=has
    totals["missing"]+=count-has
    totals[row["reviewed_disposition"]]+=has
assert totals["all"]==12 and totals["described"]==10 and totals["missing"]==2
result={
  "step":"M02 21.14 excluded Product/User Research boundary audit",
  "title_variants":11,
  "posting_records":12,
  "usable_description_records":10,
  "description_missing_records":2,
  "described_only_provisional_status":{k:v for k,v in totals.items() if k not in ("all","described","missing")},
  "conclusion":"No confirmed additional strict Product/Data Analytics title based on this 12-record research group. UX and AI evaluation can be included in a clearly separated research-adjacent sensitivity cohort if justified.",
  "warnings":["User/UX research is not identical to data analytics",
              "Three described roles lacked enough job-specific duties in the private excerpt",
              "Two Core Product Strategy Researcher postings have no BODY descriptions",
              "Do not transfer evidence from similar titles or company descriptions."]
}
out=repo/"outputs/step21_14_user_research_summary.json"
out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2,ensure_ascii=False))
