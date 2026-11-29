#!/usr/bin/env python3
"""AD688 M02 Step 21.8: summarize manually inspected P1 title evidence.

This does NOT freeze cohorts. Counts with missing job descriptions must never
inherit evidence from other postings with the same title.
"""
import csv,json
from pathlib import Path
from collections import Counter

repo=Path(__file__).resolve().parents[1]
queue_file=repo/"outputs/step21_7_manual_review_queue.csv"
decision_file=repo/"research/step21_8_p1_review_decisions.csv"
out=repo/"outputs/step21_8_p1_evidence_summary.csv"
meta=repo/"outputs/step21_8_p1_evidence_metadata.json"
with queue_file.open(newline="",encoding="utf-8-sig") as f:
    selected=[r for r in csv.DictReader(f) if r["review_priority"]=="P1"]
with decision_file.open(newline="",encoding="utf-8-sig") as f:
    manual=list(csv.DictReader(f))
manual_by_title={r["job_title"]:r for r in manual}
assert len(manual_by_title)==len(manual)==len(selected)==24, "P1 title coverage changed"
assert set(manual_by_title)=={r["job_title"] for r in selected},"Decision titles don't match P1 queue"
allowed={"primary_candidate","sensitivity_adjacent","exclude_other_track","needs_more_evidence"}
outrows=[]
described=Counter()
missing=0
for row in selected:
    title=row["job_title"]
    info=manual_by_title[title]
    disposition=info["reviewed_description_disposition"]
    if disposition not in allowed:raise ValueError(f"Unknown disposition {disposition}")
    n=int(row["candidate_postings"])
    available=int(row["nonempty_descriptions"])
    assert 0<=available<=n
    described[disposition]+=available
    missing+=(n-available)
    outrows.append({
        "job_title":title,
        "posting_records":n,
        "descriptions_available":available,
        "description_missing_unverified":n-available,
        "described_postings_provisional_disposition":disposition,
        "described_postings_count_with_this_disposition":available,
        "paraphrased_duties_evidence":info["paraphrased_duties_evidence"],
        "role_boundary_note":info["role_boundary_note"],
        "final_inclusion_decision":"PENDING record-level QC / strict cohort freeze"
    })
assert sum(int(x["posting_records"]) for x in outrows)==41
assert sum(int(x["descriptions_available"]) for x in outrows)==sum(described.values())
outrows.sort(key=lambda x:(-x["posting_records"],x["job_title"]))
with out.open("w",newline="",encoding="utf-8") as f:
    writer=csv.DictWriter(f,fieldnames=list(outrows[0]))
    writer.writeheader();writer.writerows(outrows)
result={
  "step":"M02 Step 21.8 P1 manual description review",
  "target_title_variants":len(selected),
  "all_p1_postings":41,
  "descriptions_reviewed_in_private":sum(described.values()),
  "missing_description_cannot_inherit_title_decision":missing,
  "described_only_provisional_status":dict(described),
  "method_note":"Reviewed up to 2 descriptions per title (all available P1 descriptions in this snapshot); no raw job descriptions exported.",
  "critical_warning":"Provisional dispositions reflect observed job duties; do not add all postings of matching titles to primary cohort, especially postings with no description.",
  "next":"Review P2, investigate false negatives and define an executable record-level inclusion rule before freezing primary/sensitivity cohorts."
}
meta.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2,ensure_ascii=False))
