#!/usr/bin/env python3
"""M02 Step 21.10/21.11: evidence-limited manual review summary.

Do not assign missing descriptions by inherited job-title evidence. Outputs are
per-title summaries, NOT record-level final cohort membership.
"""
import argparse,csv,json
from pathlib import Path
from collections import Counter

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--priority",required=True,choices=["P3","P4"])
    p.add_argument("--decisions",required=True)
    p.add_argument("--output-prefix",required=True)
    p.add_argument("--expected-titles",required=True,type=int)
    p.add_argument("--expected-postings",required=True,type=int)
    args=p.parse_args()
    root=Path(__file__).resolve().parents[1]
    with (root/"outputs/step21_7_manual_review_queue.csv").open(newline="",encoding="utf-8") as f:
        group=[r for r in csv.DictReader(f) if r["review_priority"]==args.priority]
    with (root/args.decisions).open(newline="",encoding="utf-8-sig") as f:
        d=list(csv.DictReader(f))
    lookup={r["job_title"]:r for r in d}
    if len(group)!=args.expected_titles or len(d)!=len(lookup)!=len(group):
        raise AssertionError("Unexpected review title count")
    if set(lookup)!={r["job_title"] for r in group}:
        raise AssertionError("Decision list does not cover every queued title")
    allowed={
      "primary_advanced_ic_candidate","primary_candidate","sensitivity_adjacent",
      "senior_management_context","exclude_other_track","needs_more_evidence"
    }
    counts=Counter()
    output=[]
    for row in group:
        data=lookup[row["job_title"]]
        disp=data["reviewed_description_disposition"]
        if disp not in allowed:raise ValueError(disp)
        n=int(row["candidate_postings"])
        described=int(row["nonempty_descriptions"])
        if not 0<=described<=n: raise AssertionError("Description count invalid")
        counts["all"]+=n
        counts["described"]+=described
        counts["missing"]+=n-described
        counts[disp]+=described
        output.append({
            "job_title":row["job_title"],"posting_records":n,
            "descriptions_reviewed_in_private":described,
            "description_missing_unverified":n-described,
            "described_postings_provisional_disposition":disp,
            "postings_with_that_disposition":described,
            "paraphrased_duties_evidence":data["paraphrased_duties_evidence"],
            "role_boundary_note":data["role_boundary_note"],
            "final_inclusion_decision":"NOT FROZEN"
        })
    if counts["all"]!=args.expected_postings:
        raise AssertionError(f"Expected {args.expected_postings}, got {counts['all']}")
    output.sort(key=lambda x:(-x["posting_records"],x["job_title"]))
    dest=root/(args.output_prefix+".csv")
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(output[0]))
        w.writeheader();w.writerows(output)
    result={
      "step":args.priority+" targeted manual review",
      "title_variants":len(group),
      "total_postings":counts["all"],
      "reviewed_description_records":counts["described"],
      "records_without_description_unverified":counts["missing"],
      "provisional_dispositions_described_only":{k:v for k,v in counts.items() if k not in ("all","described","missing")},
      "not_final":"A posting sharing a title does not automatically inherit another posting's described duties; all outcomes are provisional.",
    }
    (root/(args.output_prefix+"_metadata.json")).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,ensure_ascii=False))
if __name__=="__main__":
    main()
