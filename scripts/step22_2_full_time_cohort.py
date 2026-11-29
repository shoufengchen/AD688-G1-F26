#!/usr/bin/env python3
"""M02 Step21.23 — PROVISIONAL record-level career sample QA.

Applies mutually exclusive decisions to every NAICS 513210 posting not flagged
duplicate, based on historical title review, readable job duties, and explicit
career boundaries. Reconciles all 2825 rows. No individual posting identifiers
or raw descriptions leave the authorized EC2 workspace.

NOT a finalized labor-market sample or verified distinct-vacancy count.
"""
from collections import Counter,defaultdict
from pathlib import Path
import csv,json,re
import pyarrow.dataset as ds
from full_time_policy import employment_decision

ROOT=Path(__file__).resolve().parents[1]
DATA=Path.home()/"Jobs_2026"
OUT=ROOT/"outputs"
OUT.mkdir(parents=True,exist_ok=True)
# Paths, title col, decision col, interpretation mapping prefix.
SOURCES=[
 ("original_core","research/step21_19_original_core_duty_decisions.csv","job_title","reviewed_description_disposition"),
 ("p1","research/step21_8_p1_review_decisions.csv","job_title","reviewed_description_disposition"),
 ("p2","research/step21_9_p2_review_decisions.csv","job_title","reviewed_description_disposition"),
 ("p3","research/step21_10_p3_review_decisions.csv","job_title","reviewed_description_disposition"),
 ("p4","research/step21_11_p4_review_decisions.csv","job_title","reviewed_description_disposition"),
 ("internship_false_negative","research/step21_13_internship_role_decisions.csv","job_title","provisional_disposition"),
 ("user_research_false_negative","research/step21_14_user_research_decisions.csv","job_title","reviewed_disposition"),
 ("analyst_r1","research/step21_17_r1_analyst_decisions.csv","job_title","provisional_disposition"),
 ("analyst_r2","research/step21_20_r2_review_decisions.csv","job_title","provisional_duty_disposition"),
 ("analyst_r3","research/step21_21_r3_review_decisions.csv","job_title","provisional_duty_disposition"),
 ("generic_keywords","research/step21_22_generic_keyword_decisions.csv","job_title","provisional_disposition"),
]
SOURCE_MAP={}
for group,path,keycol,decisioncol in SOURCES:
    with (ROOT/path).open(newline="",encoding="utf-8-sig") as f:
        rows=list(csv.DictReader(f))
    for row in rows:
        title=row[keycol]
        if title in SOURCE_MAP:
            raise AssertionError(f"Reviewed title appears in multiple source maps: {title}")
        SOURCE_MAP[title]=(group,row[decisioncol])
with (ROOT/"outputs/step21_2_preliminary_title_classification.csv").open(newline="",encoding="utf-8-sig") as f:
    FIRST={r["title"]:r["preliminary_decision"] for r in csv.DictReader(f)}
assert len(FIRST)==2004 and len(SOURCE_MAP)==(25+24+26+22+11+4+11+5+22+30+9),len(SOURCE_MAP)

PRIMARY={
 "primary_product_measurement":"primary_product_analytics",
 "primary_business_analytics":"primary_business_data_analytics",
 "primary_candidate":"primary_product_analytics",
 "primary_advanced_ic_candidate":"primary_advanced_experimentation",
 "primary_internship_candidate":"primary_product_internship",
 "primary_advanced_research_internship":"primary_phd_only_research_internship"
}
OTHER_TRACK={
 "exclude_other_track","senior_management_context","exclude_business_systems",
 "exclude_professional_other","exclude_support_systems","exclude_accounting_payroll",
 "exclude_technical_support","exclude_tax_profession","exclude_sales",
 "exclude_operations","exclude_executive_product_management",
 "exclude_other_track","exclude_business_systems"
}
NEEDS={"needs_more_evidence","unknown_description_missing","insufficient_evidence"}
ANALYTIC=re.compile(r"\b(?:analys(?:is|es|t|e|ing|ing)|analytic\w*|experimen\w*|statistic\w*|metrics?|measurement|dashboards?|sql|business intelligence|data\b|forecast\w*|kpis?|insights?|causal|reporting|segment\w*|evaluation)\b",re.I)
PRODUCT=re.compile(r"\b(?:product\w*|consumer\w*|users?|customer\w*|retention|growth|engagement|conversion|funnel\w*|experiment\w*|features?|navigation|creator\w*|player\w*|monetiz\w*|subscriptions?|behavior\w*|causal|experiment\w*)\b",re.I)
senior_rx=re.compile(r"\b(?:senior|sr\.?|staff|principal|lead|director|manager|head|chief|vp)\b",re.I)

def has_skills(value):
    if value is None:return False
    if isinstance(value,(list,tuple)):return len(value)>0
    text=str(value).strip()
    return bool(text and text.lower() not in {"[]","{}","null","none","nan"})

def seniority(title):
    if re.search(r"\bphd\b",title,re.I) and re.search(r"\bintern\b",title,re.I):
        return "phd_only_intern"
    if re.search(r"\bphd\b",title,re.I):
        return "phd_specific_role"
    if re.search(r"\bintern\b",title,re.I):
        return "intern"
    if senior_rx.search(title) or re.search(r"\bfounding\b",title,re.I):
        return "senior_advanced_title"
    return "unspecified_title"

def bucket(title,body):
    if title not in SOURCE_MAP:
        return ("out_of_scope_unreviewed_title","unreviewed_excluded")
    source,disposition=SOURCE_MAP[title]
    # Do not transfer descriptions from same-title postings to missing-BODY records
    if not body or not str(body).strip():
        return ("unverified_missing_description",source)
    label=str(disposition).strip()
    has_data=bool(ANALYTIC.search(body))
    has_product=bool(PRODUCT.search(body))
    if label in PRIMARY:
        primary=PRIMARY[label]
        if not has_data:return ("needs_manual_qa_no_analytic_duty_signal",source)
        if primary in ("primary_product_analytics","primary_product_internship","primary_phd_only_research_internship","primary_advanced_experimentation") and not has_product:
            return ("needs_manual_qa_no_product_duty_signal",source)
        return (primary,source)
    if label.startswith("sensitivity_") or label.startswith("adjacent_"):
        return ("sensitivity_candidate" if has_data else "needs_manual_qa_no_analytic_duty_signal",source)
    if label in OTHER_TRACK:
        return ("out_of_scope_reviewed",source)
    if label in NEEDS:
        return ("unverified_insufficient_duty_evidence",source)
    raise AssertionError(f"Unmapped qualitative decision {source}:{title}:{label}")

files=sorted(DATA.glob("jobs_2026_part_*.parquet"))
assert len(files)==20
dataset=ds.dataset([str(p) for p in files],format="parquet")
fields=["ID","TITLE_RAW","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE","BODY",
        "HTML_DESCRIPTION_TEXT","COMPANY_NAME","SALARY_CURRENCY","NORMALIZED_SALARY",
        "SKILLS_NAME","REMOTE_TYPES","JOB_TYPES","WORK_TYPE_EVIDENCE"]
if missing:=set(fields)-set(dataset.schema.names):raise RuntimeError("Source fields missing: "+repr(missing))
agg=defaultdict(lambda:Counter())
overall=Counter()
work_type_counts=Counter()
not_duplicate_flagged=0
all_ids=set()
for batch in dataset.scanner(batch_readahead=1,fragment_readahead=1,use_threads=False,columns=fields,filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=256).to_batches():
    d=batch.to_pydict()
    for i,rawtitle in enumerate(d["TITLE_RAW"]):
        if d["IS_DUPLICATE"][i] is True:continue
        not_duplicate_flagged+=1
        title=str(rawtitle or "").strip()
        if not title:raise ValueError("Unexpected missing title after prior audit")
        if title not in FIRST:raise AssertionError(f"Unknown first-pass title {title!r}")
        keep,reason=employment_decision(d["JOB_TYPES"][i],d["WORK_TYPE_EVIDENCE"][i],title)
        work_type_counts[reason]+=1
        if not keep: continue
        identifier=d["ID"][i]
        if identifier is not None:
            if identifier in all_ids:raise AssertionError("ID repeated despite no duplicate flag")
            all_ids.add(identifier)
        body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
        disposition,review_source=bucket(title,body)
        level=seniority(title)
        group=(disposition,review_source,level,title)
        a=agg[group]
        a["postings"]+=1
        overall[disposition]+=1
        if body and str(body).strip():a["descriptions_present"]+=1
        if d["NORMALIZED_SALARY"][i] is not None:
            a["numeric_normalized_salary"]+=1
            if str(d["SALARY_CURRENCY"][i] or "").strip().upper()=="USD":
                a["numeric_usd_salary"]+=1
        if has_skills(d["SKILLS_NAME"][i]):a["nonempty_skills"]+=1
        if d["REMOTE_TYPES"][i]:a["remote_type_present"]+=1

assert not_duplicate_flagged==2825,not_duplicate_flagged
assert sum(work_type_counts.values())==2825
assert sum(overall.values())==work_type_counts["strict_full_time"]==1980,(sum(overall.values()),work_type_counts)
assert len(all_ids)==1980
if sum(v for k,v in overall.items() if k.startswith("primary_"))<1:
    raise RuntimeError("No provisional primary records found: investigate rules")
output=OUT/"step22_2_full_time_record_level_cohort_qa.csv"
rows=[]
for (disposition,review_source,level,title),a in agg.items():
    row={
      "provisional_record_group":disposition,
      "review_evidence_source":review_source,
      "title_seniority_flag":level,
      "source_title":title,
      "posting_records":a["postings"],
      "readable_descriptions":a["descriptions_present"],
      "salary_numeric":a["numeric_normalized_salary"],
      "salary_numeric_usd":a["numeric_usd_salary"],
      "skills_nonempty":a["nonempty_skills"],
      "remote_type_present":a["remote_type_present"],
      "decision_status":"PROVISIONAL - title-reviewed group + posting-level description signal; not final manual validation"
    }
    rows.append(row)
rows.sort(key=lambda x:(x["provisional_record_group"],-x["posting_records"],x["source_title"]))
with output.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader();w.writerows(rows)
primary_count=sum(v for k,v in overall.items() if k.startswith("primary_"))
results={
  "step":"M02 Step22.2 strictly full-time record-level career filter (PROVISIONAL)",
  "source":"Jobs_2026 US V3, NAICS exactly 513210, IS_DUPLICATE not True, explicit strict JOB_TYPES Full-time only",
  "not_duplicate_flagged_513210_postings_before_employment_filter":not_duplicate_flagged,
  "source_postings":work_type_counts["strict_full_time"],
  "employment_type_excluded_postings":not_duplicate_flagged-work_type_counts["strict_full_time"],
  "work_type_decision_counts":dict(work_type_counts),
  "distinct_source_ids_verified":len(all_ids),
  "reviewed_title_values":len(SOURCE_MAP),
  "decision_posting_counts":dict(overall),
  "provisional_primary_candidate_postings":primary_count,
  "provisional_adjacent_candidate_postings":overall.get("sensitivity_candidate",0),
  "source_postings_reconciled":sum(overall.values()),
  "method":"Strict employment_decision(JOB_TYPES,WORK_TYPE_EVIDENCE,title) first, then manual title-level dispositions + posting BODY analytics/product duty signals; missing employment and missing descriptions never imputed", 
  "warning":"These are evidence-gated PRELIMINARY groups, not a validated final labor-market cohort or independent vacancy counts. Manual title review does not guarantee full duties for each source record. Group denominators and salary/skills need further QA.",
  "next":"Validate only strictly full-time cohort, audit reposting and salary/experience coverage; preserve 2825 pre-employment baseline separately."
}
(OUT/"step22_2_full_time_record_level_cohort_metadata.json").write_text(json.dumps(results,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(results,indent=2,ensure_ascii=False))
