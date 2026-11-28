#!/usr/bin/env python3
"""M02 Step 21.7: auditable priority queue for the 123 review postings.

No automatic change to primary career cohort. Uses aggregated title signals only.
"""
from pathlib import Path
import csv, json
from collections import Counter

root = Path(__file__).resolve().parents[1]
signals = root / "outputs/step21_3_description_signal_audit.csv"
reviewed = root / "research/step21_4_targeted_manual_review.csv"
output = root / "outputs/step21_7_manual_review_queue.csv"
summary_file = root / "outputs/step21_7_manual_review_queue_summary.json"

with signals.open(newline="", encoding="utf-8-sig") as f:
    rows = [r for r in csv.DictReader(f) if r["preliminary_decision"] == "review"]
with reviewed.open(newline="", encoding="utf-8-sig") as f:
    prior = {r["Title"]: r for r in csv.DictReader(f)}

def priority(row):
    name = row["title"].lower()
    group = row["role_group"]
    has_desc = int(row["nonempty_description"]) > 0
    has_analytics = int(row["description_analytics_methods_signal"]) > 0
    if group == "general_data_science" and has_desc and (has_analytics or any(v in name for v in ("product", "growth", "social", "family", "core data"))):
        return "P1"
    if has_desc and has_analytics and group in ("ambiguous_business_insights", "marketing_analytics", "domain_specific_analyst", "analytics_engineering"):
        return "P2"
    if has_desc and group == "analytics_management":
        return "P3"
    return "P4"

queue = []
for r in rows:
    t = r["title"]
    p = prior.get(t)
    status = "previously_targeted_not_final" if p else "pending"
    count = int(r["matched_postings"])
    n_desc = int(r["nonempty_description"])
    queue.append({
        "review_priority": priority(r),
        "job_title": t,
        "candidate_postings": count,
        "nonempty_descriptions": n_desc,
        "descriptions_missing": count-n_desc,
        "title_role_group": r["role_group"],
        "description_analytic_signals": int(r["description_analytics_methods_signal"]),
        "description_product_user_signals": int(r["description_product_user_signal"]),
        "dataset_soc_label": r["most_common_soc"],
        "prior_targeted_review": status,
        "qualitative_decision_if_reviewed": p["Targeted review outcome"] if p else "",
        "reconsideration_reason": "Do not infer job duties for postings with no description; verify with SOC, skills and responsibilities",
        "final_cohort_status": "NOT FROZEN",
    })
queue.sort(key=lambda r:(r["review_priority"], -r["candidate_postings"], r["job_title"].lower()))
assert len(queue)==83, len(queue)
assert sum(x["candidate_postings"] for x in queue)==123
assert sum(x["nonempty_descriptions"] for x in queue)==94

output.parent.mkdir(parents=True, exist_ok=True)
with output.open("w", newline="", encoding="utf-8") as f:
    writer=csv.DictWriter(f, fieldnames=list(queue[0].keys()))
    writer.writeheader()
    writer.writerows(queue)
priority_counts=Counter()
for r in queue:
    priority_counts[r["review_priority"]]+=r["candidate_postings"]
s={
    "status":"M02 Step 21.7: review queue established, not final cohort",
    "review_title_variants":len(queue),
    "review_postings":sum(x["candidate_postings"] for x in queue),
    "posts_with_nonempty_description":sum(x["nonempty_descriptions"] for x in queue),
    "posts_missing_descriptions":sum(x["descriptions_missing"] for x in queue),
    "titles_already_targeted":sum(x["prior_targeted_review"]!="pending" for x in queue),
    "priority_posting_counts":dict(priority_counts),
    "next_step":"Check P1/P2 job duties individually in private EC2, determine a documented primary and sensitivity cohort, validate false negatives separately."
}
summary_file.write_text(json.dumps(s, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print(json.dumps(s, indent=2, ensure_ascii=False))
print("PRIORITY QUEUE HEAD")
for r in queue[:15]:
    print(f'{r["review_priority"]} | {r["candidate_postings"]:>2} | desc {r["nonempty_descriptions"]:>2} | {r["job_title"]}')
