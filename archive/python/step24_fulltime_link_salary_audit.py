#!/usr/bin/env python3
"""M02 Step24: conservative one-record-per-canonical-link sensitivity.

The 28 Full-time primary postings have 23 canonical URLs. This script
recalculates a transparent *link-level estimator* and verifies salary/
experience evidence within repeated links, while NOT claiming that each link
corresponds to a distinct vacancy.

Privacy: no raw URL, internal job ID, salary amount, recruitment body or job
contact is exported. Outputs only pseudonymous refs and aggregate flags.
"""
from pathlib import Path
from collections import Counter,defaultdict
from datetime import date
import csv,json,re,runpy,math

root=Path(__file__).resolve().parents[1]
out=root/"outputs"
previous=runpy.run_path(str(root/"scripts/step23_fulltime_source_qa.py"))
records=previous["records"]
by_url=previous["by_url"]
assert len(records)==28 and len(by_url)==23
annual="usd_annual_structurally_comparable"

def source_experience_status(r):
    value=r["min_years"]
    if r["experience_status"]=="missing_not_zero":return "not_extracted"
    if value==0:return "zero_extract_not_verified_as_zero_requirement"
    return "positive_year_extracted"

def selected_latest(group):
    # Explicitly does NOT choose a record just because its salary is present.
    return sorted(group,key=lambda r:(r["date"],r["audit_ref"]),reverse=True)[0]

def salary_tuple(r):
    return (r["salary_mid_private"],r["salary_low_private"],r["salary_high_private"])

def range_integrity(r):
    if r["pay_status"]!=annual:return "not_applicable"
    middle,low,high=salary_tuple(r)
    if middle is None or middle<=0:return "invalid_positive_salary"
    if low is not None and high is not None and not(0<low<=middle<=high):
        return "invalid_salary_range"
    if (low is None)!=(high is None):return "one_bound_missing"
    return "structural_range_ok"

def extracted_required_years(r):
    raw=r["experience_required_private"]
    if not raw:return ""
    if isinstance(raw,list):
        contexts=[str(x.get("context","")) if isinstance(x,dict) else str(x) for x in raw]
        text=" ".join(contexts)
    else:text=str(raw)
    matches=re.findall(r"\b(\d{1,2})\s*\+?\s*(?:years?|yrs?)\b",text,re.I)
    return "; ".join(matches[:5])

allpay=Counter()
for r in records:
    assert r["url_private"]
    r["salary_range_integrity_private"]=range_integrity(r)
    r["required_years_text_private"]=extracted_required_years(r)
    r["source_experience_status_private"]=source_experience_status(r)
    allpay[r["salary_range_integrity_private"]]+=1

linkrows=[]
for idx,group in enumerate(sorted(by_url.values(),
            key=lambda g:(g[0]["employer"].casefold(),g[0]["title"].casefold(),g[0]["url_private"])),1):
    chosen=selected_latest(group)
    status=Counter(r["pay_status"] for r in group)
    annualrows=[r for r in group if r["pay_status"]==annual]
    amounts={salary_tuple(r) for r in annualrows}
    salary_conflict="yes" if len(amounts)>1 else "no"
    if salary_conflict=="yes":
        # Disagreement in amounts might be geography-specific or extraction-related.
        # Do not silently select a single salary.
        pay_rule="conflicting_annual_values_do_not_average"
    elif annualrows:
        pay_rule="at_least_one_structurally_comparable_annual_usd_record"
    elif status["source_pay_requires_review"]:
        pay_rule="numeric_salary_requires_source_review"
    else:
        pay_rule="no_comparable_salary"
    linkrows.append({
      "canonical_link_ref":f"LINK-{idx:03d}",
      "source_audit_refs":"; ".join(x["audit_ref"] for x in sorted(group,key=lambda x:x["audit_ref"])),
      "employer":group[0]["employer"],
      "job_title":group[0]["title"],
      "source_postings":len(group),
      "posted_dates_distinct":len({r["date"] for r in group}),
      "job_body_signatures_distinct":len({r["signature_private"] for r in group}),
      "selected_latest_ref":chosen["audit_ref"],
      "selected_latest_date":chosen["date"],
      "latest_record_salary_status":chosen["pay_status"],
      "annual_usd_records_on_same_link":len(annualrows),
      "any_annual_usd_evidence":"yes" if annualrows else "no",
      "annual_usd_amount_disagreement":salary_conflict,
      "link_salary_evidence_rule":pay_rule,
      "source_years_positive_records":sum(r["source_experience_status_private"]=="positive_year_extracted" for r in group),
      "source_years_zero_unverified_records":sum(r["source_experience_status_private"]=="zero_extract_not_verified_as_zero_requirement" for r in group),
      "source_years_not_extracted_records":sum(r["source_experience_status_private"]=="not_extracted" for r in group),
      "job_level":group[0]["seniority"],
      "scope":"link-level sensitivity only; not confirmed unique vacancies"
    })
assert len(linkrows)==23
assert sum(x["source_postings"] for x in linkrows)==28
assert len({r["selected_latest_ref"] for r in linkrows})==23
cols=list(linkrows[0].keys())
with (out/"step24_fulltime_link_level_sensitivity.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(linkrows)

# Complement to the URL-level unit: public-safe record-by-record evidence flags.
recordcols=["audit_ref","employer","job_title","salary_range_check",
            "salary_evidence_in_selected_status","years_source_status",
            "explicit_years_in_required_context","advanced_title_flag"]
rowflags=[]
for r in records:
    rowflags.append({
     "audit_ref":r["audit_ref"],"employer":r["employer"],"job_title":r["title"],
     "salary_range_check":r["salary_range_integrity_private"],
     "salary_evidence_in_selected_status":r["pay_status"],
     "years_source_status":r["source_experience_status_private"],
     "explicit_years_in_required_context":r["required_years_text_private"],
     "advanced_title_flag":r["seniority"]
    })
with (out/"step24_fulltime_salary_experience_flags.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=recordcols);w.writeheader();w.writerows(rowflags)

salary_links_any=sum(x["any_annual_usd_evidence"]=="yes" for x in linkrows)
salary_links_latest=sum(x["latest_record_salary_status"]==annual for x in linkrows)
experience_status=Counter(r["source_experience_status_private"] for r in records)
advanced=Counter(r["seniority"] for r in records)
summary={
 "analysis_stage":"Step24 full-time link-level and original salary evidence audit",
 "primary_source_postings":28,
 "canonical_link_groups":23,
 "excess_records_after_one_per_link":5,
 "canonical_links_with_more_than_one_posting":sum(x["source_postings"]>1 for x in linkrows),
 "postings_on_reused_links":sum(x["source_postings"] for x in linkrows if x["source_postings"]>1),
 "annual_usd_structurally_comparable_source_records":sum(r["pay_status"]==annual for r in records),
 "annual_usd_salary_source_range_checks":dict(allpay),
 "distinct_links_with_any_annual_usd_evidence":salary_links_any,
 "latest_posting_per_link_with_annual_usd_evidence":salary_links_latest,
 "links_with_disagreeing_annual_usd_values":sum(x["annual_usd_amount_disagreement"]=="yes" for x in linkrows),
 "experience_extraction_status":dict(experience_status),
 "records_with_explicit_years_in_required_field":sum(bool(r["required_years_text_private"]) for r in records),
 "advanced_title_status":dict(advanced),
 "geography_flag":"V3_JOB_STATE missing for all 28 source postings",
 "interpretation":"One-per-link is a sensitivity unit only, not an independently validated opening count; choosing latest observation changes salary coverage.",
 "decision":"Do not average salaries, infer zero years from extracted 0.0, treat unknown-title seniority as entry-level, or silently deduplicate different dated posts.",
 "next":"Validate underlying salary-range evidence and assess job-family concentration, then decide if descriptive Market Baseline is defensible."
}
assert salary_links_any<=16
assert salary_links_latest<=salary_links_any
(out/"step24_fulltime_link_level_summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
print(json.dumps(summary,indent=2,ensure_ascii=False))
