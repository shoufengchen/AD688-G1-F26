#!/usr/bin/env python3
"""Private, targeted title/description review helper for AD688 Step 21.4.

This helper prints short context around responsibilities for manual analyst
assessment; its actual text output must not be committed to public GitHub.
"""
import argparse,re
from pathlib import Path
from collections import defaultdict
import pyarrow.dataset as ds

TARGETS=[
 "Senior Data Scientist (Ecosystem and Learning Platform)",
 "Senior Data Scientist (Family Experience)",
 "Senior Data Scientist - Family Experience",
 "Data Scientist (Social)",
 "Data Scientist, Social",
 "Data Scientist, Marketing",
 "Data Scientist, Finance",
 "Senior Data Scientist, Engine Systems",
 "Data Scientist, Core Data - PhD (2026)",
 "Business Analyst I - OEM",
 "Client Success Operations Analyst",
 "Lead Marketing Analyst (Growth Marketing)",
 "People Analytics & Operations (Rotational Program)",
 "Product Manager (Data Platform)",
 "Director, Business Intelligence & Analytics (BIA) - USA Remote",
]
def excerpt(desc):
 text=re.sub(r"\s+"," ",str(desc or "")).strip()
 if not text:return "(no body available)"
 for term in ["in this role","you will","your responsibilities","what you'll do","about the role","in this position","responsibilities"]:
    index=text.lower().find(term)
    if index>=0:return text[max(0,index-60):index+520]
 return text[:540]
def main():
 p=argparse.ArgumentParser()
 p.add_argument("--data-dir",default=str(Path.home()/"Jobs_2026"))
 args=p.parse_args()
 parts=sorted(Path(args.data_dir).glob("jobs_2026_part_*.parquet"))
 dataset=ds.dataset([str(f) for f in parts],format="parquet")
 filt=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210"
 records=defaultdict(list)
 for batch in dataset.scanner(columns=["TITLE_RAW","IS_DUPLICATE","BODY","HTML_DESCRIPTION_TEXT","V3_SOURCE_SOC_NAME"],filter=filt,batch_size=1024).to_batches():
    d=batch.to_pydict()
    for i,title in enumerate(d["TITLE_RAW"]):
       if title not in TARGETS or d["IS_DUPLICATE"][i] is True:continue
       if len(records[title])>=2:continue
       description=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
       if not str(description or "").strip():continue
       records[title].append((d["V3_SOURCE_SOC_NAME"][i],excerpt(description)))
 for title in TARGETS:
    print("\nTITLE",title,"REVIEWED EXAMPLES",len(records[title]))
    for soc,snippet in records[title]:
       print("SOC:",soc or "(missing)","\nRESPONSIBILITIES PREVIEW:",snippet)
if __name__=="__main__":
 main()
