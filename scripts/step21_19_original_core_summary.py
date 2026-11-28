#!/usr/bin/env python3
"""M02 Step 21.19: verify descriptions of the 41 original 'core' title matches.

This is an evidence-limited classification by title based on private reading
of all available descriptions. It explicitly keeps postings lacking a
description UNVERIFIED. No raw job descriptions or IDs are exported.
"""
from collections import Counter
from pathlib import Path
import csv,json

root=Path(__file__).resolve().parents[1]
signal_file=root/"outputs/step21_3_description_signal_audit.csv"
decisions_file=root/"research/step21_19_original_core_duty_decisions.csv"
with signal_file.open(newline="",encoding="utf-8-sig") as f:
    core=[r for r in csv.DictReader(f) if r["preliminary_decision"]=="core"]
with decisions_file.open(newline="",encoding="utf-8-sig") as f:
    decisions=list(csv.DictReader(f))
lookup={r["job_title"]:r for r in decisions}
assert len(core)==len(decisions)==len(lookup)==25, "Core title coverage changed"
assert {r["title"] for r in core}==set(lookup),"Core title names not fully reviewed"
allowed={
    "primary_product_measurement",
    "primary_business_analytics",
    "adjacent_product_ml_platform",
    "unknown_description_missing"
}
counts=Counter()
out=[]
for r in core:
    title=r["title"]
    n=int(r["matched_postings"])
    described=int(r["nonempty_description"])
    assert 0<=described<=n,(title,n,described)
    decision=lookup[title]
    label=decision["reviewed_description_disposition"]
    if label not in allowed: raise ValueError((title,label))
    if label=="unknown_description_missing" and described:
        raise AssertionError("Unknown classification has nonempty descriptions: "+title)
    counts["all"]+=n
    counts["described"]+=described
    counts["unverified_missing_body"]+=n-described
    counts[label+"_described"]+=described
    out.append({
        "job_title":title,
        "original_title_matched_postings":n,
        "descriptions_privately_reviewed":described,
        "missing_descriptions_unverified":n-described,
        "described_postings_provisional_role_group":label,
        "postings_with_reviewed_description":described,
        "paraphrased_duties_evidence":decision["paraphrased_duties_evidence"],
        "scope_or_seniority_note":decision["scope_or_seniority_note"],
        "final_cohort_assignment":"NOT FROZEN - requires record-level rule and candidate count reconciliation",
    })
assert counts["all"]==41 and counts["described"]==29 and counts["unverified_missing_body"]==12,counts
assert (counts["primary_product_measurement_described"]
    +counts["primary_business_analytics_described"]
    +counts["adjacent_product_ml_platform_described"])==29,counts

output=root/"outputs/step21_19_original_core_duty_summary.csv"
output.parent.mkdir(parents=True,exist_ok=True)
out.sort(key=lambda r:(-r["original_title_matched_postings"],r["job_title"]))
with output.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]))
    w.writeheader();w.writerows(out)
result={
    "stage":"Step 21.19 private review of original provisional core-41",
    "reviewed_title_variants":len(out),
    "original_core_title_matched_postings":counts["all"],
    "postings_with_readable_descriptions":counts["described"],
    "postings_with_missing_description_UNVERIFIED":counts["unverified_missing_body"],
    "available_description_duty_groups":{
       "primary_product_measurement":counts["primary_product_measurement_described"],
       "primary_business_analytics":counts["primary_business_analytics_described"],
       "adjacent_product_ml_platform":counts["adjacent_product_ml_platform_described"],
    },
    "source":"Jobs_2026 V3, employer NAICS exactly 513210, IS_DUPLICATE is not True",
    "critical_method_note":"Description-based groups are qualitative provisional evidence; postings with absent description remain unverified even if same title has product duties. A title grouping does not prove unique vacancies.",
    "next":"Complete remaining R2/R3 false-negative screening, define executable record-level primary/sensitivity inclusion, validate overlap/salary skills and freeze only then."
}
(root/"outputs/step21_19_original_core_duty_metadata.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2,ensure_ascii=False))
