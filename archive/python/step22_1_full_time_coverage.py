#!/usr/bin/env python3
"""M02 strict full-time employment-type coverage (source-of-truth audit).

Read Jobs_2026 V3 on EC2; export only aggregate counts, never job descriptions.
"""
from pathlib import Path
from collections import Counter
import csv,json
import pyarrow.dataset as ds
from full_time_policy import employment_decision

ROOT=Path(__file__).resolve().parents[1]
parts=sorted((Path.home()/"Jobs_2026").glob("jobs_2026_part_*.parquet"))
assert len(parts)==20
source=ds.dataset([str(p) for p in parts],format="parquet")
needed=["ID","TITLE_RAW","JOB_TYPES","WORK_TYPE_EVIDENCE","IS_DUPLICATE","V3_EMPLOYER_NAICS_CODE"]
missing=set(needed)-set(source.schema.names)
if missing:raise AssertionError(f"Missing source fields: {missing}")
counts=Counter()
title_conflicts=Counter()
raw_work_types=Counter()
approved_ids=set()
all_ids=set()
for batch in source.scanner(columns=needed,filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=2048).to_batches():
    d=batch.to_pydict()
    for i,title in enumerate(d["TITLE_RAW"]):
        counts["naics513210_all"]+=1
        if d["IS_DUPLICATE"][i] is True:continue
        counts["not_duplicate_flagged"]+=1
        id_=d["ID"][i]
        if id_ in all_ids:raise AssertionError("Repeated source ID")
        all_ids.add(id_)
        job_types=d["JOB_TYPES"][i]
        raw_work_types[repr(job_types)]+=1
        keep,reason=employment_decision(job_types,d["WORK_TYPE_EVIDENCE"][i],title)
        counts[reason]+=1
        if reason=="title_signals_non_permanent_role":
            title_conflicts[title]+=1
        if keep:
            if id_ in approved_ids:raise AssertionError("Fulltime ID repeated")
            approved_ids.add(id_)
assert counts["naics513210_all"]==3036
assert counts["not_duplicate_flagged"]==2825
assert sum(v for k,v in counts.items() if k not in ("naics513210_all","not_duplicate_flagged"))==2825
assert len(all_ids)==2825
assert len(approved_ids)==counts["strict_full_time"]
out=ROOT/"outputs"
with (out/"step22_1_full_time_type_distribution.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    w.writerow(["source_job_types_list","posting_records"])
    w.writerows(raw_work_types.most_common())
meta={
 "module":"M02 strict full-time data cleaning",
 "industry_naics_513210_source_records":counts["naics513210_all"],
 "industry_not_duplicate_flagged_records":counts["not_duplicate_flagged"],
 "full_time_eligible_source_records":counts["strict_full_time"],
 "work_type_decision_counts":{k:v for k,v in counts.items() if k not in ("naics513210_all","not_duplicate_flagged")},
 "strict_full_time_definition":"JOB_TYPES exclusively ['Full-time']; no title signal indicating intern/temporary/part-time/short-term role; WORK_TYPE_EVIDENCE does not contradict",
 "exclusions":"Part-time, Contract, Internship, Temporary, mixed types, missing types, malformed evidence and explicit non-permanent job titles are excluded",
 "title_conflict_values":dict(title_conflicts),
 "source_data_warning":"Classification verifies source-coded employment type, not actual employer staffing contracts or distinct vacancies. Missing employment type is excluded, not assumed full time.",
 "next":"Apply identical policy in both role cohort and data quality scripts, rerun reconciliation and update publication evidence."
}
(out/"step22_1_full_time_cleaning_metadata.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(meta,indent=2,ensure_ascii=False))
