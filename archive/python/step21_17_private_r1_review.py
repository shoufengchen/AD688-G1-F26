#!/usr/bin/env python3
"""Private EC2 review of 8 high-priority Analyst-role false-negative records.

Only textual previews to stdout. Keep raw text off tracked repository.
"""
from pathlib import Path
from collections import Counter
import csv,re
import pyarrow.dataset as ds

root=Path(__file__).resolve().parents[1]
with (root/"outputs/step21_16_adjacent_analyst_coverage.csv").open(newline="",encoding="utf-8") as f:
    targets={r["title"]:int(r["posting_records"]) for r in csv.DictReader(f)
             if r["duty_review_priority"]=="R1_targeted_role_duty_review"}
assert len(targets)==5 and sum(targets.values())==8
files=sorted((Path.home()/"Jobs_2026").glob("jobs_2026_part_*.parquet"))
source=ds.dataset([str(x) for x in files],format="parquet")
seen=Counter();described=Counter()
for batch in source.scanner(filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",
                            columns=["TITLE_RAW","BODY","HTML_DESCRIPTION_TEXT","IS_DUPLICATE","V3_SOURCE_SOC_NAME"],batch_size=2048).to_batches():
    d=batch.to_pydict()
    for i,title in enumerate(d["TITLE_RAW"]):
        if title not in targets or d["IS_DUPLICATE"][i] is True:continue
        seen[title]+=1
        body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
        clean=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",str(body or ""))).strip()
        if clean:described[title]+=1
        text=clean[:700]
        for m in ("What you'll do","What you will do","Responsibilities","About the role","The role","In this role"):
            ix=clean.lower().find(m.lower())
            if ix>=0:
                text=clean[ix:ix+1250]
                break
        print("\nTITLE",title)
        print("SOC",str(d["V3_SOURCE_SOC_NAME"][i] or "(missing)"))
        print("DESCRIPTION_PRESENT",bool(clean))
        print("DUTY_CONTEXT",text if clean else "(missing)")
        if title in ("Senior Child Safety Intelligence Analyst", "Sr Finance Analyst, Product & GTM") and clean: print("FURTHER_CONTEXT",clean[1000:2700])
assert dict(seen)==targets, f"Source count inconsistency {seen}"
print("\nSOURCE_POSTINGS",sum(seen.values()),"DESCRIPTIONS",sum(described.values()))
