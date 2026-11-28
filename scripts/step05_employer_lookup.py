#!/usr/bin/env python3
"""Instructor Step 5: external 5132 company list -> Jobs_2026 employer-name lookup.

Read-only on source parquet. Exports auditable aggregate files; no individual postings.
"""
from __future__ import annotations
import argparse, csv, json, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
import pyarrow.dataset as ds

ALIASES = {
    "Microsoft Corporation": ["Microsoft Corporation", "Microsoft"],
    "Vmware Inc": ["Vmware Inc", "VMware", "VMware LLC"],
    "Oracle Corporation": ["Oracle Corporation", "Oracle"],
    "Intuit Inc": ["Intuit Inc", "Intuit"],
    "Salesforce Inc": ["Salesforce Inc", "Salesforce", "Salesforce.com"],
    "Activision Blizzard Inc": ["Activision Blizzard Inc", "Activision Blizzard", "Activision", "Blizzard Entertainment"],
    "Block Inc": ["Block Inc", "Block", "Square"],
    "Global Payments Inc": ["Global Payments Inc", "Global Payments"],
    "Adobe Inc": ["Adobe Inc", "Adobe", "Adobe Systems"],
    "Zillow Group Inc": ["Zillow Group Inc", "Zillow Group", "Zillow"],
}
# Do NOT blindly merge acquired company with parent.
# 'Square' is independently flagged for manual brand-identity check.

def normalize(s):
    value=unicodedata.normalize("NFKC", str(s or "")).lower()
    value=re.sub(r"[^a-z0-9]+", " ", value)
    value=re.sub(r"\b(inc|incorporated|corp|corporation|llc|ltd)\b", " ", value)
    return " ".join(value.split())

def build_aliases():
    result=defaultdict(list)
    for canonical, aliases in ALIASES.items():
        for name in aliases:
            key=normalize(name)
            if canonical not in {item[0] for item in result[key]}:
                result[key].append((canonical, name))
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--data-dir",default=str(Path.home()/"Jobs_2026"))
    ap.add_argument("--out-dir",default="outputs")
    args=ap.parse_args()
    files=sorted(Path(args.data_dir).glob("jobs_2026_part_*.parquet"))
    if not files: raise FileNotFoundError("No Jobs_2026 source parquet files")
    data=ds.dataset([str(x) for x in files],format="parquet")
    needed=["ID","COMPANY_NAME","COMPANY_RAW","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE"]
    missing=[c for c in needed if c not in data.schema.names]
    if missing: raise RuntimeError("Source schema changed: "+repr(missing))
    alias_to_company=build_aliases()
    profiles={k:{"records":0,"non_duplicate_records":0,"ids":set(),"naics":Counter(),"name_variants":Counter(),"raw_companies":Counter(),"match_types":Counter()} for k in ALIASES}
    unique_company_names=Counter()
    total=0
    for batch in data.scanner(columns=needed,batch_size=20000).to_batches():
        d=batch.to_pydict()
        for i in range(batch.num_rows):
            total+=1
            original=d["COMPANY_NAME"][i]
            if not original: continue
            cname=str(original).strip()
            unique_company_names[cname]+=1
            matches=alias_to_company.get(normalize(cname),[])
            for canonical, alias in matches:
                row=profiles[canonical]
                row["records"]+=1
                if d["ID"][i] is not None: row["ids"].add(d["ID"][i])
                if d["IS_DUPLICATE"][i] is not True: row["non_duplicate_records"]+=1
                row["naics"][str(d["V3_EMPLOYER_NAICS_CODE"][i] or "(missing)")]+=1
                row["name_variants"][cname]+=1
                row["match_types"]["exact_legal_or_reviewed_alias"]+=1
                if d["COMPANY_RAW"][i]:
                    row["raw_companies"][str(d["COMPANY_RAW"][i])[:200]]+=1

    target=Path(args.out_dir);target.mkdir(parents=True,exist_ok=True)
    summary=[]
    variants=[]
    for company in ALIASES:
        a=profiles[company]
        codes="; ".join(f"{code}:{count}" for code,count in a["naics"].most_common())
        caution = (
            "Parent Broadcom NOT automatically matched" if company=="Vmware Inc" else
            "Parent Microsoft NOT automatically counted; avoid double counting" if company=="Activision Blizzard Inc" else
            "Square brand exact alias, manual entity check before sample inclusion" if company=="Block Inc" else
            "Current V3 NAICS may differ from historical external profile"
        )
        summary.append({
            "source_employer":company,"matched_name_variants":"; ".join(a["name_variants"].keys()),
            "raw_matched_rows":a["records"],"distinct_job_ids":len(a["ids"]),
            "not_flagged_duplicate_rows":a["non_duplicate_records"],
            "v3_naics_breakdown":codes or "(no matches)",
            "source_profile_naics_2022":"513210",
            "profile_date":"2022-07-01",
            "match_method":"exact name or pre-reviewed alias (no fuzzy matches)",
            "review_note":caution
        })
        for n,count in a["name_variants"].most_common():
            variants.append({"source_employer":company,"dataset_company_name":n,"matched_rows":count,"verification":"exact reviewed alias; check ownership/current NAICS"})
    with (target/"step05_employer_match_summary.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=summary[0].keys()); w.writeheader();w.writerows(summary)
    with (target/"step05_company_name_variants.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=variants[0].keys());w.writeheader();w.writerows(variants)
    metadata={"jobs_2026_source":"Oct 19 2026 US V3 as described in README",
              "source_parquet_parts":len(files),"source_rows_seen":total,
              "employer_search_type":"ten source-listed employers; exact name or reviewed aliases only",
              "matching_employers":sum(1 for x in summary if x["raw_matched_rows"]>0),
              "unmatched_employers":[x["source_employer"] for x in summary if x["raw_matched_rows"]==0],
              "limitations":["2022 external source classification not always same as 2026 V3 employer NAICS",
                 "A missing company does not imply no hiring",
                 "This is a cross-check of an external employer shortlist, not a census of 5132",
                 "Unreviewed subsidiary / parent aliases are excluded from this first pass"]}
    (target/"step05_employer_match_metadata.json").write_text(json.dumps(metadata,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(metadata,indent=2))
    print("company | rows | not_duplicate | naics | variants")
    for x in summary:
        print(x["source_employer"],"|",x["raw_matched_rows"],"|",x["not_flagged_duplicate_rows"],"|",x["v3_naics_breakdown"],"|",x["matched_name_variants"])
    print("FILES", target/"step05_employer_match_summary.csv",target/"step05_company_name_variants.csv")
if __name__=="__main__":main()

