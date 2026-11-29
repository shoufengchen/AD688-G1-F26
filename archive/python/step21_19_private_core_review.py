#!/usr/bin/env python3
"""Private EC2 reviewer for the 41 title-based primary candidates.

Keep full BODY excerpts and job IDs inside the EC2 environment. This viewer
prints short duty-centered contexts with a locally stable opaque hash.
"""
from pathlib import Path
from collections import defaultdict
import re,csv,hashlib
import pyarrow.dataset as ds

project=Path(__file__).resolve().parents[1]
source_csv=project/"outputs/step21_3_description_signal_audit.csv"
with source_csv.open(newline="",encoding="utf-8") as f:
    targets={r["title"]:int(r["matched_postings"]) for r in csv.DictReader(f)
        if r["preliminary_decision"]=="core"}
assert len(targets)==25 and sum(targets.values())==41
files=sorted((Path.home()/"Jobs_2026").glob("jobs_2026_part_*.parquet"))
dataset=ds.dataset([str(p) for p in files],format="parquet")
observed=defaultdict(list)
for batch in dataset.scanner(filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",
                             columns=["ID","TITLE_RAW","IS_DUPLICATE","BODY","HTML_DESCRIPTION_TEXT","V3_SOURCE_SOC_NAME"],batch_size=2048).to_batches():
    d=batch.to_pydict()
    for i,title in enumerate(d["TITLE_RAW"]):
        if title not in targets or d["IS_DUPLICATE"][i] is True:continue
        body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
        text=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",str(body or ""))).strip()
        key=hashlib.sha256(str(d["ID"][i]).encode("utf-8")).hexdigest()[:12]
        observed[title].append((key,str(d["V3_SOURCE_SOC_NAME"][i] or "(missing)"),text))
assert sum(len(x) for x in observed.values())==41
for title in sorted(targets,key=lambda t:(-targets[t],t)):
    print("\nTITLE:",title, " | SOURCE_RECORDS=",len(observed[title]))
    for key,soc,content in observed[title]:
        print(" KEY_HASH:",key," SOC:",soc," DESCRIPTION:",bool(content))
        if not content:continue
        excerpt=content[:750]
        for marker in ("What you'll do", "What you will do", "Responsibilities", "In this role", "About the role", "You Will"):
            p=content.lower().find(marker.lower())
            if p>=0:
                excerpt=content[p:p+900]
                break
        print(" DUTIES:",excerpt)
print("\nVERIFIED 41 SOURCE RECORDS; job ads remain private")
