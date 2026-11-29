#!/usr/bin/env python3
"""AD688 M02 Step 21.1: inventory titles inside *V3-coded* NAICS 513210.
No occupation-rule inclusion decisions are made in this step.
"""
from collections import Counter
from pathlib import Path
import argparse, csv, json
import pyarrow.dataset as ds

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data-dir",default=str(Path.home()/"Jobs_2026"))
    p.add_argument("--out-dir",default="outputs")
    a=p.parse_args()
    files=sorted(Path(a.data_dir).glob("jobs_2026_part_*.parquet"))
    if len(files)!=20: raise RuntimeError(f"Expected 20 Parquet parts; found {len(files)}")
    df=ds.dataset([str(x) for x in files],format="parquet")
    cols=["ID","TITLE_RAW","COMPANY_NAME","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE"]
    titles=Counter(); companies=Counter()
    total=industry=retained=excluded_duplicate=missing_title=0
    valid_ids=set()
    for batch in df.scanner(columns=cols,batch_size=20000).to_batches():
        d=batch.to_pydict()
        for i,code in enumerate(d["V3_EMPLOYER_NAICS_CODE"]):
            total+=1
            if str(code or "").strip() != "513210": continue
            industry+=1
            if d["IS_DUPLICATE"][i] is True:
                excluded_duplicate+=1
                continue
            retained+=1
            jobid=d["ID"][i]
            if jobid is not None:valid_ids.add(str(jobid))
            title=str(d["TITLE_RAW"][i] or "").strip()
            if not title:
                missing_title+=1;title="(missing title)"
            titles[title]+=1
            name=str(d["COMPANY_NAME"][i] or "").strip()
            if name:companies[name]+=1
    if industry!=3036 or retained!=2825:
        raise AssertionError(f"Unexpected V3-coded 513210 counts: {industry} / {retained}")
    target=Path(a.out_dir);target.mkdir(parents=True,exist_ok=True)
    # Publish aggregate title frequencies only; no posting IDs or job descriptions.
    path=target/"step21_1_naics5132_title_inventory.csv"
    with path.open("w",newline="",encoding="utf-8") as f:
        wr=csv.writer(f);wr.writerow(["job_title","postings_not_flagged_duplicate"])
        wr.writerows(titles.most_common())
    meta={
      "source":"Jobs_2026 US V3, 20 Parquet parts",
      "industry_rule":"V3_EMPLOYER_NAICS_CODE exactly 513210",
      "exclusion":"IS_DUPLICATE is True; null duplicate flags remain 'not flagged' and are not certified unique",
      "all_source_rows":total,"naics513210_raw_rows":industry,
      "excluded_flagged_duplicate":excluded_duplicate,"retained_not_flagged_duplicate":retained,
      "distinct_nonnull_job_ids":len(valid_ids),
      "distinct_title_values":len(titles),"missing_title_count":missing_title,
      "distinct_nonempty_employer_names":len(companies),
      "most_frequent_titles":titles.most_common(35),
      "interpretation":"Title inventory ONLY; no Product & Data Analytics inclusion/exclusion has been applied. NAICS coverage is incomplete."
    }
    (target/"step21_1_naics5132_title_inventory_metadata.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(meta,indent=2,ensure_ascii=False))
if __name__=="__main__":
    main()
