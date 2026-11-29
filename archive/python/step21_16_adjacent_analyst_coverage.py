#!/usr/bin/env python3
"""M02 Step 21.16: check excluded adjacent Analyst titles for data completeness.

This is a recall audit, NOT inclusion into the strict Product/Data Analytics
cohort. Raw job ad text remains on EC2 and is not exported.
"""
from pathlib import Path
from collections import Counter,defaultdict
import argparse,csv,json,re
import pyarrow.dataset as ds

def priority(title):
    t=title.lower()
    if re.search(r"child safety intelligence|client solutions analyst|product & (?:go-to-market|gtm)|competitive intelligence",t):
        return "R1_targeted_role_duty_review"
    if re.search(r"finance|financial|revenue|sales operations|workforce management|business systems|gtm|marketing|supply chain|solutions analyst|operations|technical",t):
        return "R2_adjacent_domain_review"
    return "R3_other_title_boundary"

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data-dir",default=str(Path.home()/"Jobs_2026"))
    p.add_argument("--title-audit",default="outputs/step21_12_excluded_keyword_audit.csv")
    p.add_argument("--output-dir",default="outputs")
    args=p.parse_args()
    with open(args.title_audit,newline="",encoding="utf-8") as f:
        targets={r["job_title"]:int(r["postings_not_flagged_duplicate"]) for r in csv.DictReader(f)
                 if r["false_negative_review_reason"]=="adjacent_analyst_domain_review"}
    assert len(targets)==57 and sum(targets.values())==73
    parts=sorted(Path(args.data_dir).glob("jobs_2026_part_*.parquet"))
    source=ds.dataset([str(p) for p in parts],format="parquet")
    fields=["TITLE_RAW","IS_DUPLICATE","V3_EMPLOYER_NAICS_CODE","BODY","HTML_DESCRIPTION_TEXT","V3_SOURCE_SOC_NAME"]
    info=defaultdict(lambda:{"posts":0,"descriptions":0,"soc":Counter()})
    for batch in source.scanner(columns=fields,filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=2048).to_batches():
        d=batch.to_pydict()
        for i,title in enumerate(d["TITLE_RAW"]):
            if title not in targets or d["IS_DUPLICATE"][i] is True:continue
            entry=info[title]
            entry["posts"]+=1
            body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
            if body and str(body).strip(): entry["descriptions"]+=1
            entry["soc"][str(d["V3_SOURCE_SOC_NAME"][i] or "(missing)")]+=1
    rows=[]
    for title,expect in targets.items():
        x=info[title]
        if x["posts"]!=expect:raise AssertionError(f"Source count mismatch for {title}")
        rows.append({
            "title":title,"posting_records":expect,
            "descriptions_available":x["descriptions"],
            "description_missing":expect-x["descriptions"],
            "source_soc_most_frequent":x["soc"].most_common(1)[0][0],
            "duty_review_priority":priority(title),
            "status":"Not included; requires review of duties and primary-vs-sensitivity boundary"
        })
    rows.sort(key=lambda r:(r["duty_review_priority"],-r["posting_records"],r["title"]))
    out=Path(args.output_dir);out.mkdir(parents=True,exist_ok=True)
    with (out/"step21_16_adjacent_analyst_coverage.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)
    priorities=Counter()
    for r in rows:priorities[r["duty_review_priority"]]+=r["posting_records"]
    meta={
        "step":"21.16 excluded analyst-domain recall audit",
        "original_excluded_source_postings":2661,
        "adjacent_analyst_titles_checked":len(rows),
        "adjacent_analyst_postings_checked":sum(r["posting_records"] for r in rows),
        "descriptions_available":sum(r["descriptions_available"] for r in rows),
        "descriptions_missing":sum(r["description_missing"] for r in rows),
        "priority_posting_counts":dict(priorities),
        "warning":"No role has been accepted as Product/Data Analytics from this coverage check. This is only a prioritization layer.",
    }
    (out/"step21_16_adjacent_analyst_metadata.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(meta,indent=2,ensure_ascii=False))
    for r in rows:
        if r["duty_review_priority"]=="R1_targeted_role_duty_review":
            print("R1",r["posting_records"],r["descriptions_available"],r["title"])
if __name__=="__main__":
    main()
