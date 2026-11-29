#!/usr/bin/env python3
"""Step 23 — source-level quality gate for strictly Full-time Product/Data Analytics.

Uses the already reviewed Step22 occupation filter; writes only public-safe
job-title/source metadata and status flags. No IDs, exact job URLs, raw bodies
or SHA fingerprints are exported. Does NOT automatically delete reposts.
"""
from pathlib import Path
from collections import Counter, defaultdict
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit
import csv, hashlib, json, math, re, runpy
import pyarrow.dataset as ds
from full_time_policy import is_strict_full_time

R=Path(__file__).resolve().parents[1]
O=R/"outputs";O.mkdir(exist_ok=True)
P=Path.home()/"Jobs_2026"
parts=sorted(P.glob("jobs_2026_part_*.parquet"))
assert len(parts)==20
prior=json.loads((O/"step22_2_full_time_record_level_cohort_metadata.json").read_text())
assert prior["provisional_primary_candidate_postings"]==28
bucket=runpy.run_path(str(R/"scripts/step22_2_full_time_cohort.py"))["bucket"]
dataset=ds.dataset([str(x) for x in parts],format="parquet")
fields=["ID","TITLE_RAW","COMPANY_NAME","POSTED","URL","V3_JOB_STATE","V3_JOB_CITY",
        "V3_JOB_COUNTRYISO","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE","JOB_TYPES",
        "WORK_TYPE_EVIDENCE","BODY","HTML_DESCRIPTION_TEXT","NORMALIZED_SALARY",
        "NORMALIZED_SALARY_FROM","NORMALIZED_SALARY_TO","SALARY_CURRENCY",
        "ORIGINAL_PAY_PERIOD","SALARY_NORMALIZATION_STATUS","SALARY_EXTRACTION_STATUS",
        "SALARY_EXTRACTION_EVIDENCE","SALARY_SOURCE_RECOVERY_EVIDENCE","ENDPOINT_SALARY_EVIDENCE",
        "MIN_YEARS_EXPERIENCE","EXPERIENCE_REQUIRED"]
assert set(fields)<=set(dataset.schema.names),set(fields)-set(dataset.schema.names)
def text(x,n=200):
    return re.sub(r"\s+"," ",str(x or "")).strip()[:n]
def num(x):
    try:
        v=float(x)
        return v if math.isfinite(v) else None
    except (TypeError,ValueError):return None
def url_norm(value):
    try:
        p=urlsplit(str(value or "").strip())
        if p.scheme.lower() not in ("http","https") or not p.hostname:return ""
        q=[(a,b) for a,b in parse_qsl(p.query,keep_blank_values=True)
           if not re.match(r"^(utm_|gclid$|fbclid$|igshid$)",a,re.I)]
        return urlunsplit((p.scheme.lower(),p.hostname.lower(),p.path.rstrip("/"),
                          urlencode(sorted(q)),""))
    except ValueError:return ""
def advanced(t):
    if re.search(r"\b(?:senior|sr\.?|lead|staff|principal|director|founding|manager)\b",t,re.I):
        return "advanced_title"
    return "not_determined_by_title"
records=[]
for b in dataset.scanner(batch_readahead=1,fragment_readahead=1,use_threads=False,columns=fields,filter=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210",batch_size=256).to_batches():
    d=b.to_pydict()
    for i,t in enumerate(d["TITLE_RAW"]):
        if d["IS_DUPLICATE"][i] is True:continue
        if not is_strict_full_time(d["JOB_TYPES"][i],d["WORK_TYPE_EVIDENCE"][i],t):continue
        body=d["HTML_DESCRIPTION_TEXT"][i] or d["BODY"][i]
        cat,src=bucket(t,body)
        if not cat.startswith("primary_"):continue
        emp=text(d["COMPANY_NAME"][i],100)
        title=text(t,130)
        clean=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",str(body))).strip().casefold()
        sig=hashlib.sha256((emp.casefold()+"|"+title.casefold()+"|"+clean).encode()).hexdigest()
        u=url_norm(d["URL"][i])
        norm=num(d["NORMALIZED_SALARY"][i])
        low=num(d["NORMALIZED_SALARY_FROM"][i])
        high=num(d["NORMALIZED_SALARY_TO"][i])
        currency=text(d["SALARY_CURRENCY"][i],10).upper()
        period=text(d["ORIGINAL_PAY_PERIOD"][i],30).lower()
        norm_status=text(d["SALARY_NORMALIZATION_STATUS"][i],60)
        extract=text(d["SALARY_EXTRACTION_STATUS"][i],60)
        if low is not None and high is not None and low>high:
            pay="invalid_range"
        elif norm is not None and currency=="USD" and norm_status=="annual_unchanged" and period in ("year","yearly","annual","annually") and extract=="selected":
            pay="usd_annual_structurally_comparable"
        elif norm is None:pay="no_numeric_salary"
        else:pay="source_pay_requires_review"
        exp=num(d["MIN_YEARS_EXPERIENCE"][i])
        expflag="min_years_extracted" if exp is not None and 0<=exp<=40 else ("value_out_of_range" if exp is not None else "missing_not_zero")
        records.append({"id_private":str(d["ID"][i]),"signature_private":sig,"url_private":u,
            "category":cat,"review_source":src,"title":title,"employer":emp,
            "date":text(d["POSTED"][i],35),"state":text(d["V3_JOB_STATE"][i],40),
            "city":text(d["V3_JOB_CITY"][i],55),"country":text(d["V3_JOB_COUNTRYISO"][i],10),
            "domain":urlsplit(u).hostname or "" if u else "",
            "pay_status":pay,"pay_period":period or "missing",
            "currency":currency or "missing","normalization":norm_status or "missing",
            "extraction":extract or "missing","min_years":exp if expflag=="min_years_extracted" else "",
            "experience_status":expflag,"seniority":advanced(title),
            # All the following diagnostic evidence stays PRIVATE on EC2.
            "salary_mid_private":norm,"salary_low_private":low,"salary_high_private":high,
            "salary_extraction_evidence_private":d["SALARY_EXTRACTION_EVIDENCE"][i],
            "salary_recovery_evidence_private":d["SALARY_SOURCE_RECOVERY_EVIDENCE"][i],
            "salary_endpoint_evidence_private":d["ENDPOINT_SALARY_EVIDENCE"][i],
            "experience_required_private":d["EXPERIENCE_REQUIRED"][i],
            "body_private":str(body)})
assert len(records)==28,len(records)
assert len({x["id_private"] for x in records})==28
records.sort(key=lambda x:(x["employer"].casefold(),x["title"].casefold(),x["date"],x["state"],x["id_private"]))
for i,r in enumerate(records,1):r["audit_ref"]=f"FT-{i:03}"
by_body=defaultdict(list);by_url=defaultdict(list)
for r in records:
    by_body[r["signature_private"]].append(r)
    if r["url_private"]:by_url[r["url_private"]].append(r)
repeats=[g for g in by_body.values() if len(g)>1]
url_repeats=[g for g in by_url.values() if len(g)>1]
repeat_ids={x["audit_ref"] for g in repeats for x in g}
for r in records:r["repeat_text_flag"]="yes" if r["audit_ref"] in repeat_ids else "no"
publiccols=["audit_ref","category","employer","title","date","state","city","country","domain",
            "seniority","pay_status","pay_period","normalization","extraction",
            "experience_status","min_years","repeat_text_flag","review_source"]
with (O/"step23_fulltime_primary_posting_qa.csv").open("w",newline="",encoding="utf8") as f:
    w=csv.DictWriter(f,fieldnames=publiccols);w.writeheader();w.writerows({k:r[k] for k in publiccols} for r in records)
groups=[]
for i,g in enumerate(sorted(repeats,key=lambda x:(-len(x),x[0]["employer"])),1):
    urls={x["url_private"] for x in g if x["url_private"]}
    groups.append({"group":f"TEXT-{i:02d}","posting_records":len(g),
                   "audit_refs":"; ".join(x["audit_ref"] for x in g),
                   "employer":g[0]["employer"],"title":g[0]["title"],
                   "distinct_locations":len({(x["state"],x["city"]) for x in g}),
                   "distinct_dates":len({x["date"] for x in g}),
                   "distinct_nonempty_urls":len(urls),
                   "decision":"manual_review_not_auto_deleted"})
with (O/"step23_fulltime_repeat_groups.csv").open("w",newline="",encoding="utf8") as f:
    w=csv.DictWriter(f,fieldnames=["group","posting_records","audit_refs","employer","title",
        "distinct_locations","distinct_dates","distinct_nonempty_urls","decision"])
    w.writeheader();w.writerows(groups)
url_groups=[]
for i,g in enumerate(sorted(url_repeats,key=lambda x:(-len(x),x[0]["employer"])),1):
    url_groups.append({"group":f"URL-{i:02d}","posting_records":len(g),
        "audit_refs":"; ".join(x["audit_ref"] for x in g),
        "employer_values":len({x["employer"].casefold() for x in g}),
        "title_values":len({x["title"].casefold() for x in g}),
        "distinct_posted_dates":len({x["date"] for x in g}),
        "distinct_location_pairs":len({(x["state"],x["city"]) for x in g}),
        "distinct_content_signatures":len({x["signature_private"] for x in g}),
        "recommended_disposition":"probable_link_repost_manual_review"})
with (O/"step23_fulltime_reused_url_groups.csv").open("w",newline="",encoding="utf8") as f:
    w=csv.DictWriter(f,fieldnames=["group","posting_records","audit_refs","employer_values",
      "title_values","distinct_posted_dates","distinct_location_pairs",
      "distinct_content_signatures","recommended_disposition"])
    w.writeheader();w.writerows(url_groups)
summary={"source_fulltime_primary_postings":28,
 "source_titles":len({x["title"] for x in records}),
 "source_employer_name_values":len({x["employer"].casefold() for x in records}),
 "exact_content_signatures":len(by_body),
 "repeated_text_groups":len(repeats),
 "postings_in_repeated_text_groups":len(repeat_ids),
 "canonical_job_urls_present":sum(bool(x["url_private"]) for x in records),
 "reused_canonical_url_groups":len(url_repeats),
 "postings_in_reused_url_groups":sum(len(g) for g in url_repeats),
 "salary_structural_status_counts":dict(Counter(x["pay_status"] for x in records)),
 "experience_status_counts":dict(Counter(x["experience_status"] for x in records)),
 "title_seniority_counts":dict(Counter(x["seniority"] for x in records)),
 "posted_date_present":sum(bool(x["date"]) for x in records),
 "location_state_present":sum(bool(x["state"]) for x in records),
 "limits":["Distinct source IDs are not verified distinct vacancies","Exact ad text may represent different geographic positions",
           "Structural salary comparability does not certify original offer ranges",
           "Missing years of experience are not treated as zero",
           "Primary career cohort remains provisional"]}
(O/"step23_fulltime_primary_qa_summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
print(json.dumps(summary,indent=2))
