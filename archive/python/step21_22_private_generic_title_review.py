#!/usr/bin/env python3
"""M02 Step 21.22: privately inspect generic Data/Research false-negative titles.

This step validates the remaining generic-keyword title boundary before the
record-level Product/Data Analytics cohort is specified. Raw ads stay on EC2.
"""
import csv,re
from pathlib import Path
from collections import Counter
import pyarrow.dataset as ds
root=Path(__file__).resolve().parents[1]
with (root/"outputs/step21_12_excluded_keyword_audit.csv").open(newline="",encoding="utf-8-sig") as f:
    titles={r["job_title"]:int(r["postings_not_flagged_duplicate"]) for r in csv.DictReader(f)
            if r["false_negative_review_reason"]=="generic_data_or_research_keyword"}
assert len(titles)==9 and sum(titles.values())==11
source=ds.dataset([str(p) for p in sorted((Path.home()/"Jobs_2026").glob("jobs_2026_part_*.parquet"))],format="parquet")
observed=Counter()
described=Counter()
for batch in source.scanner(columns=["TITLE_RAW","BODY","HTML_DESCRIPTION_TEXT","IS_DUPLICATE"],
                            filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=2048).to_batches():
    d=batch.to_pydict()
    for i,t in enumerate(d["TITLE_RAW"]):
        if t not in titles or d["IS_DUPLICATE"][i] is True:continue
        observed[t]+=1
        body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
        txt=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",str(body or ""))).strip()
        if txt:described[t]+=1
        excerpt=txt[:900]
        for marker in ("Responsibilities","What you'll do","What you will do","About the role","In this role","The Role"):
            pos=txt.lower().find(marker.lower())
            if pos>=0:excerpt=txt[pos:pos+900];break
        print("\nTITLE",t,"DESCRIPTION",bool(txt))
        print("DUTY_CONTEXT",excerpt if txt else "(missing)")
assert dict(observed)==titles
print("\nTOTAL",sum(observed.values()),"DESCRIBED",sum(described.values()))
