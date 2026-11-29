#!/usr/bin/env python3
"""M02 Step22.3 — source QA of strict Full-time PRELIMINARY primary candidates.

Checks posting-level exact job-ad content repeats, salary normalization
evidence and alternate experience fields. No raw ads, job IDs, individual
compensation, or user data are exported.
"""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json,re,hashlib
import pyarrow.dataset as ds
from full_time_policy import is_strict_full_time

ROOT=Path(__file__).resolve().parents[1]
with (ROOT/"outputs/step22_2_full_time_record_level_cohort_qa.csv").open(newline="",encoding="utf-8") as f:
    primary=[r for r in csv.DictReader(f) if r["provisional_record_group"].startswith("primary_")]
expected_title={}
for row in primary:
    title=row["source_title"]
    if title in expected_title:raise AssertionError("Source title maps to two primary groups: "+title)
    expected_title[title]=(row["provisional_record_group"],int(row["posting_records"]))
assert len(expected_title)==23
assert sum(n for _,n in expected_title.values())==28
source=ds.dataset([str(p) for p in sorted((Path.home()/"Jobs_2026").glob("jobs_2026_part_*.parquet"))],format="parquet")
columns=[
 "ID","COMPANY_NAME","TITLE_RAW","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE",
 "BODY","HTML_DESCRIPTION_TEXT","NORMALIZED_SALARY","SALARY_CURRENCY",
 "SALARY_NORMALIZATION_STATUS","SALARY_EXTRACTION_STATUS","ORIGINAL_PAY_PERIOD",
 "MIN_YEARS_EXPERIENCE","DIM_MIN_EXPERIENCE","EXPERIENCE_REQUIRED",
 "REQUIRED_EXPERIENCE_MIN_YEARS","REMOTE_TYPES","JOB_TYPES","WORK_TYPE_EVIDENCE"
]
missing=set(columns)-set(source.schema.names)
if missing:raise RuntimeError(f"Missing source columns: {sorted(missing)}")
counts=defaultdict(Counter)
bytitle=Counter()
content_signatures=Counter()
all_companies=set()
salary_states=Counter()
pay_periods=Counter()
salary_extract_states=Counter()
def present(v):
    if v is None:return False
    if isinstance(v,(list,tuple,dict)):return len(v)>0
    return str(v).strip().lower() not in ("","null","none","[]","{}","nan")
for batch in source.scanner(columns=columns,filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=1500).to_batches():
    d=batch.to_pydict()
    for i,title in enumerate(d["TITLE_RAW"]):
        if title not in expected_title or d["IS_DUPLICATE"][i] is True:continue
        if not is_strict_full_time(d["JOB_TYPES"][i],d["WORK_TYPE_EVIDENCE"][i],title):continue
        body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
        if not present(body):continue
        group,_=expected_title[title]
        bytitle[title]+=1
        agg=counts[group]
        agg["source_posting_records"]+=1
        company=str(d["COMPANY_NAME"][i] or "").strip().lower()
        if company:all_companies.add(company)
        normalized_body=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",str(body))).strip().casefold()
        signature=hashlib.sha256((company+"|"+str(title).strip().casefold()+"|"+normalized_body).encode("utf-8")).digest()
        content_signatures[signature]+=1
        if d["NORMALIZED_SALARY"][i] is not None:
            agg["normalized_salary_numeric"]+=1
            if str(d["SALARY_CURRENCY"][i] or "").upper().strip()=="USD":
                agg["salary_numeric_usd"]+=1
                if str(d["SALARY_NORMALIZATION_STATUS"][i] or "").strip()=="annual_unchanged":
                    agg["annual_unchanged_numeric_usd"]+=1
        status=str(d["SALARY_NORMALIZATION_STATUS"][i] or "(missing)")
        salary_states[status]+=1
        pay_periods[str(d["ORIGINAL_PAY_PERIOD"][i] or "(missing)")]+=1
        salary_extract_states[str(d["SALARY_EXTRACTION_STATUS"][i] or "(missing)")]+=1
        for name in ("MIN_YEARS_EXPERIENCE","DIM_MIN_EXPERIENCE","EXPERIENCE_REQUIRED","REQUIRED_EXPERIENCE_MIN_YEARS"):
            if present(d[name][i]):agg["nonempty_"+name]+=1
        if present(d["REMOTE_TYPES"][i]):agg["remote_type_present"]+=1

for title,(_,count) in expected_title.items():
    if bytitle[title]!=count:
        raise AssertionError(f"Posting-level primary reconstruction mismatch: {title}, got {bytitle[title]}, expected {count}")
total=sum(agg["source_posting_records"] for agg in counts.values())
usd=sum(agg["salary_numeric_usd"] for agg in counts.values())
assert total==28,(total,usd)
repeated_groups=sum(n>1 for n in content_signatures.values())
postings_in_repeats=sum(n for n in content_signatures.values() if n>1)
out=ROOT/"outputs/step22_3_full_time_primary_data_qa.csv"
rows=[]
for group,agg in sorted(counts.items()):
    rows.append({
     "provisional_primary_category":group,
     "source_posting_records":agg["source_posting_records"],
     "numeric_normalized_salary":agg["normalized_salary_numeric"],
     "numeric_usd_salary":agg["salary_numeric_usd"],
     "annual_unchanged_numeric_usd":agg["annual_unchanged_numeric_usd"],
     "min_years_experience_nonempty":agg["nonempty_MIN_YEARS_EXPERIENCE"],
     "dim_min_experience_nonempty":agg["nonempty_DIM_MIN_EXPERIENCE"],
     "experience_required_nonempty":agg["nonempty_EXPERIENCE_REQUIRED"],
     "required_experience_min_years_nonempty":agg["nonempty_REQUIRED_EXPERIENCE_MIN_YEARS"],
     "remote_type_present":agg["remote_type_present"],
     "status":"PROVISIONAL; no salary average or unique vacancy claim"
    })
with out.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader();w.writerows(rows)
meta={
 "stage":"22.3 strictly Full-time primary candidate source repost / salary / experience QA",
  "work_type_policy":"JOB_TYPES exclusively Full-time, no mixed employment or title/evidence contradiction", 
 "provisional_primary_source_postings":total,
 "source_title_values":len(expected_title),
 "distinct_employer_name_values":len(all_companies),
 "distinct_exact_company_title_body_signatures":len(content_signatures),
 "exact_repeated_content_signature_groups":repeated_groups,
 "postings_in_exact_repeated_content_signature_groups":postings_in_repeats,
 "caveat":"An identical body can occur in separate legitimate vacancies, and varied bodies can mask reposts. This is a text-duplicate signal, not a verified unique vacancy count.",
 "normalized_salary_numeric_usd_records":usd,
 "annual_unchanged_numeric_usd_records":sum(a["annual_unchanged_numeric_usd"] for a in counts.values()),
 "salary_normalization_status_counts":dict(salary_states),
 "original_pay_period_counts":dict(pay_periods),
 "salary_extraction_status_counts":dict(salary_extract_states),
 "experience_coverage_by_group_file":str(out.relative_to(ROOT)),
 "important":"Do not run salary regression or claim an average until per-offer salary period and extraction evidence are validated. Current strict Full-time primary sample is preliminary duty-gated posting records."
}
(ROOT/"outputs/step22_3_full_time_primary_data_qa_metadata.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(meta,indent=2,ensure_ascii=False))
