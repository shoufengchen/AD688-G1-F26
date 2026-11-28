#!/usr/bin/env python3
"""AD688 Group 1 / Instructor Step 5.2 - audit NAICS discrepancies.

Reads the confirmed Step 5 employer-name match counts, checks consistency, and
keeps historical NAICS directory classifications separate from Jobs_2026 V3.
"""
from __future__ import annotations
from pathlib import Path
import argparse, csv, json

def parse_breakdown(raw):
    result={}
    if raw.strip() in ("", "(no matches)"):
        return result
    for part in raw.split(";"):
        key,count=part.strip().rsplit(":",1)
        result[key.strip()]=int(count.strip())
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--input",default="outputs/step05_employer_match_summary.csv")
    parser.add_argument("--output",default="outputs/step05_naics_discrepancy_audit.csv")
    parser.add_argument("--summary",default="outputs/step05_naics_discrepancy_summary.json")
    a=parser.parse_args()
    with Path(a.input).open(newline="",encoding="utf-8-sig") as f:
        source=list(csv.DictReader(f))
    if len(source)!=10:
        raise ValueError(f"Expected exactly ten sourced employer names; found {len(source)}")
    output=[]
    totals={"raw_rows":0,"nonduplicate_rows":0,"same_513210_rows":0,"other_code_rows":0,"missing_naics_rows":0}
    for record in source:
        employer=record["source_employer"]
        raw=int(record["raw_matched_rows"])
        nondup=int(record["not_flagged_duplicate_rows"])
        codes=parse_breakdown(record["v3_naics_breakdown"])
        if sum(codes.values()) != raw:
            raise AssertionError(f"{employer}: code count {sum(codes.values())} != matched {raw}")
        same=sum(c for code,c in codes.items() if code.startswith("5132"))
        missing=codes.get("(missing)",0)
        other=raw - same - missing
        status=("NO NAME MATCH" if raw==0 else
                "V3 5132 present" if same>0 else
                "V3 non-5132 or missing - EXTERNAL PROFILE ONLY")
        output.append({
            "employer":employer,
            "historical_directory_naics":"513210",
            "historical_directory_report_date":"2022-07-01",
            "jobs2026_raw_name_matched":raw,
            "not_flagged_duplicate":nondup,
            "jobs2026_v3_5132_rows":same,
            "jobs2026_other_code_rows":other,
            "jobs2026_missing_naics_rows":missing,
            "jobs2026_code_breakdown":record["v3_naics_breakdown"],
            "reconciliation_status":status,
            "decision":"Do not override the V3 code or include non-5132 jobs in industry cohort automatically"
        })
        totals["raw_rows"]+=raw;totals["nonduplicate_rows"]+=nondup
        totals["same_513210_rows"]+=same;totals["other_code_rows"]+=other;totals["missing_naics_rows"]+=missing
    if totals["raw_rows"]!=2135:
        raise AssertionError("Unexpected change in raw matched data: "+str(totals))
    target=Path(a.output);target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(output[0]))
        writer.writeheader();writer.writerows(output)
    summary={
        "step":"Instructor Step 5 / Supplementary NAICS evidence audit",
        "profiles_source":"NAICS Association, date of report 2022-07-01",
        "matched_employers":sum(x["jobs2026_raw_name_matched"]>0 for x in output),
        "not_matched_employers":sum(x["jobs2026_raw_name_matched"]==0 for x in output),
        "totals":totals,
        "important_conclusion":"No Jobs_2026 V3 5132 codes among these 10 externally listed historical employer names under current reviewed matching. Does not imply that none of these companies are software publishers.",
        "separate_issue":"The NAICS-coded 5132 cohort is an additional dataset analysis, not a replacement for the teacher-mandated top-10 employer name search.",
        "next":"Complete any defensible legal-entity alias review, then summarize Step 5 findings before moving to teacher Step 6 (Research Introduction)."
    }
    Path(a.summary).write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
