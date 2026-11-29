#!/usr/bin/env python3
"""Private duty review of R2 or R3 excluded Analyst titles (Step21.20/21.21).

Print short excerpts on authorized EC2 only. Never commit printed job ads.
"""
import argparse,csv,re
from pathlib import Path
import pyarrow.dataset as ds
from collections import Counter

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--priority",required=True,choices=["R2_adjacent_domain_review","R3_other_title_boundary"])
    parser.add_argument("--maxchars",type=int,default=820)
    a=parser.parse_args()
    repo=Path(__file__).resolve().parents[1]
    with (repo/"outputs/step21_16_adjacent_analyst_coverage.csv").open(newline="",encoding="utf-8") as f:
        expected={r["title"]:int(r["posting_records"]) for r in csv.DictReader(f) if r["duty_review_priority"]==a.priority}
    files=sorted((Path.home()/"Jobs_2026").glob("jobs_2026_part_*.parquet"))
    source=ds.dataset([str(p) for p in files],format="parquet")
    counts=Counter();text_counts=Counter()
    for batch in source.scanner(filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",
                                columns=["TITLE_RAW","BODY","HTML_DESCRIPTION_TEXT","IS_DUPLICATE","V3_SOURCE_SOC_NAME"],batch_size=2048).to_batches():
        d=batch.to_pydict()
        for i,title in enumerate(d["TITLE_RAW"]):
            if title not in expected or d["IS_DUPLICATE"][i] is True:continue
            counts[title]+=1
            body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
            clean=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",str(body or ""))).strip()
            if clean:text_counts[title]+=1
            excerpt=clean[:a.maxchars]
            for marker in ("What you'll do","What you will do","Responsibilities","About the role","In this role","The Role"):
                pos=clean.lower().find(marker.lower())
                if pos>=0:
                    excerpt=clean[pos:pos+a.maxchars]
                    break
            print("\nTITLE",title,"AVAILABLE",bool(clean),"SOC",d["V3_SOURCE_SOC_NAME"][i] or "(missing)")
            print("DUTY_CONTEXT",excerpt if clean else "(missing)")
    if dict(counts)!=expected:
        raise AssertionError(f"Unexpected source counts: {counts} vs {expected}")
    print("\nFINAL",a.priority,"TITLE_VARIANTS",len(expected),
          "POSTINGS",sum(counts.values()),"DESCRIBED",sum(text_counts.values()))
if __name__=="__main__":main()
