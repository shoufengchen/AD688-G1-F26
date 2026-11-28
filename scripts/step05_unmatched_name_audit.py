#!/usr/bin/env python3
"""AD688 Group 1 / Instructor Step 5.1: unresolved employer name audit.

Search all Jobs_2026 COMPANY_NAME values for exact aliases and name hints.
Only report candidate evidence; NEVER merge parent-company postings.
"""
from __future__ import annotations
from pathlib import Path
from collections import Counter
from difflib import SequenceMatcher
import argparse, csv, json, re
import pyarrow.dataset as ds

TARGETS = {
    "VMware Inc": ["vmware", "vm ware", "vmware by broadcom"],
    "Activision Blizzard Inc": ["activision", "blizzard", "king digital", "king games"],
    "Zillow Group Inc": ["zillow", "trulia"],
}
PARENTS = {
    "VMware Inc": ["broadcom"],
    "Activision Blizzard Inc": ["microsoft"],
    "Zillow Group Inc": [],
}
def norm(s: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).split())

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", default=str(Path.home() / "Jobs_2026"))
    p.add_argument("--output", default="outputs/step05_unmatched_name_candidates.csv")
    p.add_argument("--summary", default="outputs/step05_unmatched_name_summary.json")
    a = p.parse_args()
    files=sorted(Path(a.input).glob("jobs_2026_part_*.parquet"))
    if len(files) != 20:
        raise RuntimeError(f"Expected 20 Parquet parts; found {len(files)}")
    dataset=ds.dataset([str(f) for f in files],format="parquet")
    names=Counter()
    for batch in dataset.scanner(columns=["COMPANY_NAME"],batch_size=25000).to_batches():
        names.update(str(x).strip() for x in batch.column(0).to_pylist() if x and str(x).strip())
    output=[]
    for employer, aliases in TARGETS.items():
        for observed, count in names.items():
            n=norm(observed)
            score=max(SequenceMatcher(None,n,norm(x)).ratio() for x in aliases)
            matched_tokens=[word for word in aliases if norm(word) in n]
            is_parent=any(norm(x)==n for x in PARENTS[employer])
            if matched_tokens or score>=0.76 or is_parent:
                kind="parent_company_only" if is_parent else ("keyword_or_alias_candidate" if matched_tokens else "fuzzy_candidate_review")
                output.append({
                  "source_employer":employer,
                  "dataset_company_name":observed,
                  "raw_rows":count,
                  "match_type":kind,
                  "text_similarity":round(score,3),
                  "review_status":"NOT MATCHED: manual legal entity check required",
                  "evidence":"Name similarity only; do not add to sample automatically",
                })
    output.sort(key=lambda x:(x["source_employer"],-x["raw_rows"],x["dataset_company_name"]))
    dest=Path(a.output);dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["source_employer","dataset_company_name","raw_rows","match_type","text_similarity","review_status","evidence"])
        w.writeheader();w.writerows(output)
    state={
      "dataset_parts":len(files),"distinct_company_name_values":len(names),
      "target_employers":list(TARGETS),
      "candidate_rows":len(output),
      "per_employer_candidates":{t:[{"name":r["dataset_company_name"],"raw_rows":r["raw_rows"],"type":r["match_type"]} for r in output if r["source_employer"]==t] for t in TARGETS},
      "important":"Candidate names are NOT matched records; parents are never auto-included."
    }
    Path(a.summary).write_text(json.dumps(state,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(state,indent=2,ensure_ascii=False))
if __name__ == "__main__":
    main()
