#!/usr/bin/env python3
"""M02 Step21.22: validate generic keyword false-negative boundary judgments."""
from pathlib import Path
from collections import Counter
import csv,json
root=Path(__file__).resolve().parents[1]
with (root/"outputs/step21_12_excluded_keyword_audit.csv").open(newline="",encoding="utf-8") as f:
    source={r["job_title"]:int(r["postings_not_flagged_duplicate"]) for r in csv.DictReader(f) if r["false_negative_review_reason"]=="generic_data_or_research_keyword"}
with (root/"research/step21_22_generic_keyword_decisions.csv").open(newline="",encoding="utf-8-sig") as f:
    reviewed=list(csv.DictReader(f))
assert len(source)==len(reviewed)==9
assert set(source)=={r["job_title"] for r in reviewed}
counts=Counter()
for r in reviewed:
    counts["all"]+=source[r["job_title"]]
    counts[r["provisional_disposition"]]+=source[r["job_title"]]
assert counts["all"]==11
result={
  "step":"21.22 Generic-keyword excluded-title role-boundary check",
  "title_values":9,
  "source_posting_records":11,
  "descriptions_read_privately":11,
  "direct_product_data_analytics_accepted":0,
  "provisional_dispositions":{k:v for k,v in counts.items() if k!="all"},
  "warning":"These 11 postings were inspected for title-recall errors. None has sufficient direct role-duty evidence for strict Product/Data Analytics. User research/data services/AI science may be reported as separate adjacent sensitivity categories.",
  "still_unreviewed_title_boundaries":"The separately flagged 90 engineering titles and 17 management titles remain excluded by explicit occupational-type rules; not every posting has been manually inspected."
}
(root/"outputs/step21_22_generic_keyword_summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2,ensure_ascii=False))
