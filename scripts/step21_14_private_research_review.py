#!/usr/bin/env python3
"""M02 Step 21.14: private review of excluded product/user research postings.

Print excerpts for authorized EC2 duty inspection. Never commit generated
console output, job descriptions or personal contact information.
"""
from pathlib import Path
import re
import pyarrow.dataset as ds

TARGETS={
 "Researcher, Core Product Strategy",
 "Senior Manager, User Experience Research",
 "Senior Product Designer (Research & Knowledge, Vincent)",
 "Senior UX Researcher - 6 month",
 "Senior User Experience Researcher (6 month )",
 "Senior User Researcher",
 "Senior User Researcher (Safety)",
 "Staff User Researcher",
 "User Researcher",
 "User Researcher (AI Evaluations)",
 "User Researcher, AI Evaluations",
}
root=Path.home()/"Jobs_2026"
files=sorted(root.glob("jobs_2026_part_*.parquet"))
dataset=ds.dataset([str(x) for x in files],format="parquet")
sc=dataset.scanner(filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",
                  columns=["TITLE_RAW","IS_DUPLICATE","BODY","HTML_DESCRIPTION_TEXT","V3_SOURCE_SOC_NAME"],batch_size=2048)
count={t:0 for t in TARGETS}
available={t:0 for t in TARGETS}
for batch in sc.to_batches():
    d=batch.to_pydict()
    for i,title in enumerate(d["TITLE_RAW"]):
        if title not in TARGETS or d["IS_DUPLICATE"][i] is True:continue
        count[title]+=1
        body=str(d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i] or "")
        content=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",body)).strip()
        if content:available[title]+=1
        snippet=content[:520]
        for pattern in ("responsibilities","what you'll do","what you will do","about the role","in this role"):
            idx=content.lower().find(pattern)
            if idx>=0:
                snippet=content[idx:idx+850]
                break
        print("\nTITLE",title)
        print("SOC",d["V3_SOURCE_SOC_NAME"][i] or "(missing)")
        print("DESCRIPTION_PRESENT",bool(content))
        print("DUTIES",snippet if content else "(missing)")
print("\nCOUNTS",count)
print("DESCRIPTIONS",available)
assert sum(count.values())==12, f"Unexpected postings: {sum(count.values())}"
