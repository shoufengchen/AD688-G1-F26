#!/usr/bin/env python3
"""M02 Step 21.17: validate the private R1 Analyst-role review outcomes."""
from pathlib import Path
import csv,json
from collections import Counter

root=Path(__file__).resolve().parents[1]
with (root/"outputs/step21_16_adjacent_analyst_coverage.csv").open(newline="",encoding="utf-8") as f:
    high={r["title"]:r for r in csv.DictReader(f) if r["duty_review_priority"]=="R1_targeted_role_duty_review"}
with (root/"research/step21_17_r1_analyst_decisions.csv").open(newline="",encoding="utf-8-sig") as f:
    manual=list(csv.DictReader(f))
assert len(high)==len(manual)==5
assert set(high)=={r["job_title"] for r in manual}
counts=Counter()
for r in manual:
    src=high[r["job_title"]]
    n=int(r["posting_records"])
    desc=int(r["descriptions_available"])
    assert n==int(src["posting_records"])
    assert desc==int(src["descriptions_available"])
    counts["total"]+=n
    counts["described"]+=desc
    counts["missing"]+=n-desc
    counts[r["provisional_disposition"]]+=desc
assert counts["total"]==8 and counts["described"]==7 and counts["missing"]==1
result={
 "stage":"Step 21.17 high-priority Analyst false-negative duty audit",
 "title_variants_checked":5,
 "postings_checked":8,
 "described_postings":7,
 "missing_description_postings":1,
 "described_status_counts":{k:v for k,v in counts.items() if k not in ("total","described","missing")},
 "accepted_as_primary":0,
 "scope_note":"Seven described roles are adjacent analytics specialties (client implementation, competitive intelligence, trust/safety, finance); they are not direct Product Analyst posts.",
 "warning":"This is a per-title analytical review and does not reclassify records with absent descriptions."
}
(root/"outputs/step21_17_r1_analyst_review_summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2,ensure_ascii=False))
