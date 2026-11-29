#!/usr/bin/env python3
"""M02 Step 21.12: audit title-classifier false negatives.

This inspects only aggregate title frequencies that initial rule marked exclude.
No changes to class assignments; any caught titles are REVIEW candidates.
"""
from pathlib import Path
from collections import Counter
import csv,json,re

root=Path(__file__).resolve().parents[1]
src=root/"outputs/step21_2_preliminary_title_classification.csv"
dst=root/"outputs/step21_12_excluded_keyword_audit.csv"
meta=root/"outputs/step21_12_excluded_keyword_metadata.json"
keywords=re.compile(r"analyst|analytics|insight|intelligence|data|experiment|measure|metric|research",re.I)
intern=re.compile(r"\b(?:data science|data scientist)\b.{0,35}\bintern\b|\bintern\b.{0,35}\b(?:data science|data scientist)\b",re.I)
researcher=re.compile(r"\b(?:product|user|ux|consumer|experience|ai evaluation).{0,35}\bresearch\w*\b|\bresearch\w*\b.{0,35}\b(?:product|user|ux|consumer|experience|ai evaluation)",re.I)
engineering=re.compile(r"\b(?:engineer|engineering|devops|database|data architect|developer)\b",re.I)
manager=re.compile(r"\b(?:manager|director|vp|vice president|chief)\b",re.I)
with src.open(newline="",encoding="utf-8-sig") as f:
    allrows=list(csv.DictReader(f))
ex=[r for r in allrows if r["preliminary_decision"]=="exclude"]
assert sum(int(r["postings_not_flagged_duplicate"]) for r in ex)==2661
assert len(ex)==1896
matched=[]
for row in ex:
    title=row["title"]
    if not keywords.search(title):continue
    if intern.search(title):
        reason="data_science_intern_possible_false_negative"
    elif researcher.search(title):
        reason="product_user_research_boundary_review"
    elif manager.search(title):
        reason="management_boundary"
    elif engineering.search(title):
        reason="engineering_boundary"
    elif re.search(r"\banalyst\b|\binsights?\b|\bintelligence\b",title,re.I):
        reason="adjacent_analyst_domain_review"
    else:
        reason="generic_data_or_research_keyword"
    matched.append({
        "job_title":title,
        "postings_not_flagged_duplicate":int(row["postings_not_flagged_duplicate"]),
        "original_exclusion_rule":row["rule_id"],
        "false_negative_review_reason":reason,
        "review_status":"NOT CLASSIFIED; verify job responsibilities",
    })
matched.sort(key=lambda r:(r["false_negative_review_reason"],-r["postings_not_flagged_duplicate"],r["job_title"]))
with dst.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(matched[0]))
    w.writeheader();w.writerows(matched)
reasons=Counter()
for r in matched:
    reasons[r["false_negative_review_reason"]]+=r["postings_not_flagged_duplicate"]
result={
    "excluded_postings_source":2661,
    "excluded_title_variants":1896,
    "keyword_flagged_title_variants":len(matched),
    "keyword_flagged_postings":sum(r["postings_not_flagged_duplicate"] for r in matched),
    "data_science_intern_candidate_count":reasons["data_science_intern_possible_false_negative"],
    "reason_posting_counts":dict(reasons),
    "warning":"Keyword retrieval from excluded titles is an audit queue, not acceptance into Product & Data Analytics. Verify BODY and source SOC for candidate false negatives.",
}
meta.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2,ensure_ascii=False))
for x in matched:
    if x["false_negative_review_reason"]=="data_science_intern_possible_false_negative":
        print("INTERNSHIP_CANDIDATE",x["postings_not_flagged_duplicate"],x["job_title"])
