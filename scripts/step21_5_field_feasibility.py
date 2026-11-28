#!/usr/bin/env python3
"""AD688 Step 21.5: data availability for provisional role cohorts only.

This checks coverage of fields needed by the M02 baseline. It does NOT
produce salary estimates or claim a final career sample.
"""
import csv, json, re
from collections import Counter, defaultdict
from pathlib import Path
import pyarrow.dataset as ds

CLASSIFICATIONS="outputs/step21_2_preliminary_title_classification.csv"
OUT="outputs"

def nonempty_skill(x):
    if x is None:return False
    s=str(x).strip()
    return bool(s and s.lower() not in {"[]","null","none","nan","{}",""})

def main():
    with open(CLASSIFICATIONS,newline="",encoding="utf-8") as f:
        lookup={r["title"]:r for r in csv.DictReader(f)}
    files=sorted(Path.home().joinpath("Jobs_2026").glob("jobs_2026_part_*.parquet"))
    if len(files)!=20:raise RuntimeError("Unexpected source")
    source=ds.dataset([str(f) for f in files],format="parquet")
    columns=["TITLE_RAW","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE","NORMALIZED_SALARY","SALARY_CURRENCY","SALARY_NORMALIZATION_STATUS","SKILLS_NAME","REQUIRED_EXPERIENCE_MIN_YEARS","REMOTE_TYPES","COMPANY_NAME","V3_SOURCE_SOC_NAME"]
    if missing:=set(columns)-set(source.schema.names):raise RuntimeError(str(missing))
    results=defaultdict(lambda:{
        "postings":0,"salary_number":0,"usd_salary":0,"experience_years":0,
        "skill_nonempty":0,"remote_type_nonempty":0,"soc_label_nonempty":0,
        "employers":set(),"salary_status":Counter()})
    for batch in source.scanner(columns=columns,filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=1024).to_batches():
       d=batch.to_pydict()
       for i,title in enumerate(d["TITLE_RAW"]):
          if d["IS_DUPLICATE"][i] is True:continue
          t=str(title or "").strip()
          if not t or t not in lookup:raise AssertionError("Unexpected title "+repr(t))
          dec=lookup[t]["preliminary_decision"]
          stats=results[dec]
          stats["postings"]+=1
          if d["NORMALIZED_SALARY"][i] is not None:
             stats["salary_number"]+=1
             if str(d["SALARY_CURRENCY"][i] or "").upper().strip()=="USD":
                stats["usd_salary"]+=1
          if d["REQUIRED_EXPERIENCE_MIN_YEARS"][i] is not None:stats["experience_years"]+=1
          if nonempty_skill(d["SKILLS_NAME"][i]):stats["skill_nonempty"]+=1
          if d["REMOTE_TYPES"][i]:stats["remote_type_nonempty"]+=1
          if d["V3_SOURCE_SOC_NAME"][i]:stats["soc_label_nonempty"]+=1
          company=d["COMPANY_NAME"][i]
          if company:stats["employers"].add(str(company))
          stats["salary_status"][str(d["SALARY_NORMALIZATION_STATUS"][i] or "(missing)")]+=1
    if sum(r["postings"] for r in results.values())!=2825:
       raise AssertionError("Total cohort mismatch")
    order=["core","review","exclude"]
    header=["preliminary_decision","postings","distinct_employer_names","normalized_salary_numeric","salary_numeric_and_currency_usd","skill_name_nonempty","required_experience_years","remote_type_nonempty","v3_soc_label_nonempty"]
    outrows=[]
    for dec in order:
       r=results[dec]
       outrows.append([dec,r["postings"],len(r["employers"]),r["salary_number"],r["usd_salary"],r["skill_nonempty"],r["experience_years"],r["remote_type_nonempty"],r["soc_label_nonempty"]])
    target=Path(OUT);target.mkdir(parents=True,exist_ok=True)
    with (target/"step21_5_field_feasibility.csv").open("w",newline="",encoding="utf-8") as f:
       w=csv.writer(f);w.writerow(header);w.writerows(outrows)
    summary={
       "stage":"21.5 preliminary role cohort field availability ONLY",
       "raw_industry_population":3036,
       "retained_industry_population":2825,
       "cohorts":{dec:{
          "posting_rows":results[dec]["postings"],
          "normalized_salary_numeric":results[dec]["salary_number"],
          "salary_currency_usd_numeric":results[dec]["usd_salary"],
          "skills_nonempty":results[dec]["skill_nonempty"],
          "experience_years":results[dec]["experience_years"],
          "remote_type_nonempty":results[dec]["remote_type_nonempty"],
          "soc_label_nonempty":results[dec]["soc_label_nonempty"],
          "salary_status_counts":dict(results[dec]["salary_status"])
       } for dec in order},
       "warning":"These are preliminary title-only segments, NOT validated career cohorts. Non-null normalized salary is not automatically valid USD annual compensation; salary source/period/status requires additional validation.",
       "next":"Use the availability results when deciding final role inclusion, regression feasibility and baseline denominator."
    }
    (target/"step21_5_field_feasibility_summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2,ensure_ascii=False))
if __name__=="__main__":
   main()
