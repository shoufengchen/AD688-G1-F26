#!/usr/bin/env python3
"""AD688 M02 Step 21.9: summarize privately reviewed P2 role evidence.

Descriptions are not stored; summary is per title, with missing descriptions
left unverified and no final career-cohort inclusion.
"""
from pathlib import Path
from collections import Counter
import csv,json

repo=Path(__file__).resolve().parents[1]
with (repo/"outputs/step21_7_manual_review_queue.csv").open(newline="",encoding="utf-8-sig") as f:
    selected=[r for r in csv.DictReader(f) if r["review_priority"]=="P2"]
with (repo/"research/step21_9_p2_review_decisions.csv").open(newline="",encoding="utf-8-sig") as f:
    decisions=list(csv.DictReader(f))
by_title={r["job_title"]:r for r in decisions}
assert len(selected)==len(decisions)==len(by_title)==26,"P2 title inventory changed"
assert set(by_title)=={r["job_title"] for r in selected},"P2 decision coverage mismatch"
allowed={"primary_candidate","sensitivity_adjacent","exclude_other_track","needs_more_evidence"}
output=[]
counts=Counter()
for r in selected:
    n=int(r["candidate_postings"])
    described=int(r["nonempty_descriptions"])
    if described>n: raise ValueError("Descriptions count exceeds postings")
    evidence=by_title[r["job_title"]]
    category=evidence["reviewed_description_disposition"]
    if category not in allowed:raise ValueError(category)
    counts["postings"]+=n
    counts["descriptions"]+=described
    counts["missing"]+=n-described
    counts[category]+=described
    output.append({
      "job_title":r["job_title"],"posting_records":n,
      "descriptions_reviewed_in_private":described,
      "description_missing_unverified":n-described,
      "described_postings_provisional_disposition":category,
      "postings_with_that_disposition":described,
      "paraphrased_duties_evidence":evidence["paraphrased_duties_evidence"],
      "role_boundary_note":evidence["role_boundary_note"],
      "final_inclusion_decision":"PENDING record-level QC / strict cohort freeze"
    })
assert counts["postings"]==33
assert counts["descriptions"]+counts["missing"]==33
output.sort(key=lambda r:(-r["posting_records"],r["job_title"].lower()))
outfile=repo/"outputs/step21_9_p2_evidence_summary.csv"
with outfile.open("w",newline="",encoding="utf-8") as f:
    wr=csv.DictWriter(f,fieldnames=list(output[0]))
    wr.writeheader()
    wr.writerows(output)
summary={
    "stage":"M02 Step 21.9 P2 manual review, NOT final cohort",
    "title_variants":26,
    "postings":33,
    "described_postings_reviewed":counts["descriptions"],
    "postings_without_descriptions_unverified":counts["missing"],
    "described_only_provisional_dispositions":{k:counts[k] for k in ("primary_candidate","sensitivity_adjacent","exclude_other_track","needs_more_evidence")},
    "limitation":"Per-title dispositions are qualitative; do not transfer description evidence to same-title postings without BODY content.",
    "next":"Review P3/P4 and false negatives before freezing primary/sensitivity career cohorts."
}
(repo/"outputs/step21_9_p2_evidence_metadata.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(summary,indent=2,ensure_ascii=False))
