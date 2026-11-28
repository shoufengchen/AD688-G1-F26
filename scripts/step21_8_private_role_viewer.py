#!/usr/bin/env python3
"""Private evidence viewer for manual Step 21.8/21.9 employer job-duty review.

Print only excerpts to the authorized EC2 console. Do not commit output.
No individual posting IDs, URL, names, or contact details.
"""
from pathlib import Path
import argparse,csv,re
from collections import defaultdict
import pyarrow.dataset as ds

MATCH_TERMS=re.compile(r"\b(?:responsibilit(?:y|ies)|what you(?:'ll| will) do|about the role|your role|in this role|product|experimen\w*|metrics?|analytics?|insights?|statistic\w*|A/B test\w*|causal|business intelligence|data science)\b",re.I)

def make_excerpt(value, maxlen=490):
    s=re.sub(r"<[^>]+>"," ",str(value or ""))
    s=re.sub(r"\s+"," ",s).strip()
    if not s:return "DESCRIPTION_MISSING"
    # Find a responsibility-centered span, skipping recruitment boilerplate.
    for phrase in ("Responsibilities", "What you'll do", "What you will do", "In this role", "About the role", "Your role", "You will"):
        k=s.lower().find(phrase.lower())
        if k>=0:return s[k:k+maxlen]
    m=MATCH_TERMS.search(s)
    if m:return s[max(0,m.start()-50):min(len(s),m.start()+maxlen)]
    return s[:maxlen]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data-dir",default=str(Path.home()/"Jobs_2026"))
    p.add_argument("--queue",default="outputs/step21_7_manual_review_queue.csv")
    p.add_argument("--priority",required=True,choices=["P1","P2","P3","P4"])
    p.add_argument("--max-per-title",type=int,default=2)
    a=p.parse_args()
    with open(a.queue,newline="",encoding="utf-8-sig") as f:
        targets={r["job_title"]:r for r in csv.DictReader(f) if r["review_priority"]==a.priority}
    files=sorted(Path(a.data_dir).glob("jobs_2026_part_*.parquet"))
    dataset=ds.dataset([str(f) for f in files],format="parquet")
    scanner=dataset.scanner(filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",
                            columns=["TITLE_RAW","IS_DUPLICATE","BODY","HTML_DESCRIPTION_TEXT","V3_SOURCE_SOC_NAME","COMPANY_NAME"],batch_size=2048)
    records=defaultdict(lambda:{"count":0,"nonempty":0,"examples":[],"soc":{}})
    for batch in scanner.to_batches():
        d=batch.to_pydict()
        for i,title in enumerate(d["TITLE_RAW"]):
            if title not in targets or d["IS_DUPLICATE"][i] is True:continue
            x=records[title]
            x["count"]+=1
            desc=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
            if desc and str(desc).strip():
                x["nonempty"]+=1
                if len(x["examples"])<a.max_per_title:
                    x["examples"].append((str(d["V3_SOURCE_SOC_NAME"][i] or "(missing)"),make_excerpt(desc)))
    print("PRIORITY",a.priority,"titles",len(targets),"postings",sum(x["count"] for x in records.values()))
    for title in sorted(targets, key=lambda t:(-records[t]["count"],t)):
        x=records[title]
        print("\nTITLE:",title," | N=",x["count"]," descriptions=",x["nonempty"]," group=",targets[title]["title_role_group"])
        for soc,excerpt in x["examples"]:
            print(" SOC:",soc," / ",excerpt)
        if not x["examples"]:print(" NO READABLE DESCRIPTION")
if __name__=="__main__":
    main()
