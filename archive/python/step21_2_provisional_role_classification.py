#!/usr/bin/env python3
"""AD688 M02 Step 21.2: PRELIMINARY title-only career taxonomy.

Input is the fully scanned Step 21.1 NAICS 513210 title-frequency inventory.
No job description verification or final employment market calculations yet.
"""
import argparse, csv, json, re
from collections import Counter, defaultdict
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--inventory",default="outputs/step21_1_naics5132_title_inventory.csv")
    p.add_argument("--taxonomy",default="research/step21_2_role_taxonomy.csv")
    p.add_argument("--output-dir",default="outputs")
    a=p.parse_args()
    with open(a.taxonomy,newline="",encoding="utf-8-sig") as f:
        rules=sorted(list(csv.DictReader(f)),key=lambda x:int(x["priority"]))
    assert len({r["rule_id"] for r in rules})==len(rules),"Duplicated rule IDs"
    compiled=[(r,re.compile(r["regex"],flags=re.I)) for r in rules]
    with open(a.inventory,newline="",encoding="utf-8-sig") as f:
        inventory=list(csv.DictReader(f))
    groups=Counter(); decisions=Counter(); samples=defaultdict(list); rows=[]
    for row in inventory:
        title=row["job_title"].strip()
        count=int(row["postings_not_flagged_duplicate"])
        if not title or count<1:raise ValueError(f"Invalid title/count: {row}")
        r=next((r for r,regex in compiled if regex.search(title)),None)
        if r is None:raise AssertionError(f"Unclassified title: {title}")
        group=r["group"];decision=r["decision"]
        groups[group]+=count;decisions[decision]+=count
        if len(samples[group])<12:samples[group].append([title,count,r["rule_id"]])
        rows.append({
          "title":title,
          "postings_not_flagged_duplicate":count,
          "preliminary_decision":decision,
          "group":group,
          "rule_id":r["rule_id"],
          "manual_review_required":"yes" if decision=="review" else "no",
          "classification_evidence":"title-only regex: not verified against job descriptions"
        })
    total=sum(x["postings_not_flagged_duplicate"] for x in rows)
    if total!=2825:raise AssertionError(f"Unexpected total: {total}")
    out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=True)
    with (out/"step21_2_preliminary_title_classification.csv").open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
    result={
      "stage":"21.2 title-only preliminary occupation taxonomy",
      "source":"NAICS 513210, source IS_DUPLICATE is not True, Step 21.1 inventory",
      "total_postings":total,
      "distinct_titles":len(inventory),
      "rule_count":len(compiled),
      "decisions_posting_counts":dict(decisions),
      "groups_posting_counts":dict(groups),
      "sample_titles_by_group":dict(samples),
      "scope_warning":"Core is PROVISIONAL; title matching alone may be too broad, role duties not checked; reviewed/other roles are not the final cohort."
    }
    (out/"step21_2_preliminary_title_classification_summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,ensure_ascii=False))
if __name__=="__main__":
    main()
