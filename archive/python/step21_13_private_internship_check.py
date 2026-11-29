#!/usr/bin/env python3
"""Private EC2 viewer for M02 Step 21.13 internship false negatives.

Outputs ONLY console snippets for authorized manual review. Raw descriptions,
individual job identifiers, contacts and links are never stored in the repo.
"""
from pathlib import Path
import re
import pyarrow.dataset as ds

TARGETS={
 "Data Science Intern (Winter 2027)",
 "Data Science - Intern (Summer 2027)",
 "Data Science Intern (2027)",
 "PhD Intern, Data Science (2027)"
}
root=Path.home()/"Jobs_2026"
parts=sorted(root.glob("jobs_2026_part_*.parquet"))
source=ds.dataset([str(p) for p in parts],format="parquet")
columns=["TITLE_RAW","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE",
         "BODY","HTML_DESCRIPTION_TEXT","V3_SOURCE_SOC_NAME","SKILLS_NAME"]
observed={t:0 for t in TARGETS}
available={t:0 for t in TARGETS}
for batch in source.scanner(columns=columns,filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=2048).to_batches():
    d=batch.to_pydict()
    for i,title in enumerate(d["TITLE_RAW"]):
        if title not in TARGETS or d["IS_DUPLICATE"][i] is True:continue
        observed[title]+=1
        body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
        content=re.sub(r"<[^>]+>"," ",str(body or ""))
        content=re.sub(r"\s+"," ",content).strip()
        if content:available[title]+=1
        text=content
        for marker in ("what you'll do","responsibilities","you will","about the role","in this role"):
            ix=content.lower().find(marker)
            if ix>=0:
                text=content[ix:]
                break
        print("\nTITLE",title)
        print("SOC",str(d["V3_SOURCE_SOC_NAME"][i] or "(missing)"))
        print("DESCRIPTION_PRESENT",bool(content))
        if title.startswith("PhD Intern"): print("DESCRIPTION_START",content[:1300])
        print("DUTY_EXCERPT",text[:1100] if content else "(missing)")
print("\nCOUNTS",observed)
print("TEXT_AVAILABLE",available)
assert sum(observed.values())==6,"Unexpected intern inventory mismatch"
