#!/usr/bin/env python3
"""M02 Steps 21.20/21.21: reconcile R2/R3 excluded Analyst duty reviews.

Outcomes are provisional, description availability is tracked separately, and
no title-only assumption is transferred to missing-description postings.
"""
from pathlib import Path
import argparse,csv,json
from collections import Counter

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--priority",required=True,choices=["R2_adjacent_domain_review","R3_other_title_boundary"])
    p.add_argument("--decisions",required=True)
    p.add_argument("--output-prefix",required=True)
    p.add_argument("--expected-titles",type=int,required=True)
    p.add_argument("--expected-postings",type=int,required=True)
    a=p.parse_args()
    root=Path(__file__).resolve().parents[1]
    with (root/"outputs/step21_16_adjacent_analyst_coverage.csv").open(newline="",encoding="utf-8") as f:
        selected=[r for r in csv.DictReader(f) if r["duty_review_priority"]==a.priority]
    with (root/a.decisions).open(newline="",encoding="utf-8-sig") as f:
        decision=list(csv.DictReader(f))
    look={r["job_title"]:r for r in decision}
    if len(selected)!=len(decision) or len(look)!=len(decision) or len(selected)!=a.expected_titles:
        raise AssertionError("Title count mismatch")
    if {r["title"] for r in selected}!=set(look):raise AssertionError("Missing title review")
    counts=Counter()
    rows=[]
    for r in selected:
        t=r["title"]
        n=int(r["posting_records"])
        have=int(r["descriptions_available"])
        if n<have:raise ValueError(t)
        x=look[t]
        label=x["provisional_duty_disposition"]
        if not label:raise ValueError(t)
        counts["postings"]+=n
        counts["descriptions"]+=have
        counts["missing_descriptions"]+=n-have
        counts[label]+=have
        rows.append({
          "job_title":t,"source_postings":n,
          "available_description_records":have,
          "description_missing_unverified":n-have,
          "described_records_provisional_disposition":label,
          "paraphrased_duties_evidence":x["paraphrased_duties_evidence"],
          "scope_note":x["boundary_or_missing_text_note"],
          "cohort_status":"NOT FROZEN"
        })
    if counts["postings"]!=a.expected_postings:raise AssertionError(counts)
    rows.sort(key=lambda r:(-r["source_postings"],r["job_title"]))
    outfile=root/(a.output_prefix+".csv")
    with outfile.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)
    summary={
        "step":a.priority+" title-boundary description review",
        "title_variants":len(rows),
        "posting_records":counts["postings"],
        "described_posting_records":counts["descriptions"],
        "missing_description_posting_records":counts["missing_descriptions"],
        "described_only_provisional_dispositions":{k:v for k,v in counts.items() if k not in ("postings","descriptions","missing_descriptions")},
        "note":"Source postings with no description remain UNVERIFIED; title-level reviews do not assign final population membership. Cannot assume all records have independent vacancies.",
        "next":"Complete all R2/R3 boundaries, freeze mutually exclusive record-level primary/sensitivity codes only after overlap and data coverage QA."
    }
    (root/(a.output_prefix+"_metadata.json")).write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2,ensure_ascii=False))
if __name__=="__main__":main()
