#!/usr/bin/env python3
"""M02 Step 21.3: compare provisional role titles to actual job descriptions.
Only aggregated findings are committed. Raw descriptions stay on EC2.
"""
from collections import Counter, defaultdict
from pathlib import Path
import argparse,csv,json,re
import pyarrow.dataset as ds

SIGNALS={
 "product_users":r"\b(product|users?|customer|growth|retention|engagement|conversion|funnel|subscription|creators?)\b",
 "analytics_methods":r"\b(analytics?|analysi[sz]e?|metrics?|data[- ]driven|experimentation?|insights?|forecast|statistics?|hypothes[ie]s|dashboards?|visualization)\b",
 "experimentation":r"\b(experiment(?:ation)?s?|a/b tests?|split tests?|randomiz\w*|causal inference|controlled trial)\b",
 "analysis_tools":r"\b(sql|python|r language|tableau|looker|power bi|pyspark|spark sql)\b",
}
REGEX={k:re.compile(v,re.I) for k,v in SIGNALS.items()}

def main():
 p=argparse.ArgumentParser()
 p.add_argument("--data-dir",default=str(Path.home()/"Jobs_2026"))
 p.add_argument("--classifications",default="outputs/step21_2_preliminary_title_classification.csv")
 p.add_argument("--output-dir",default="outputs")
 p.add_argument("--private-preview",default="/tmp/ad688_step21_3_private_description_snippets.txt")
 a=p.parse_args()
 with open(a.classifications,newline="",encoding="utf-8-sig") as f:
    cls={r["title"]:r for r in csv.DictReader(f)}
 candidates={title:r for title,r in cls.items() if r["preliminary_decision"] in ("core","review")}
 paths=sorted(Path(a.data_dir).glob("jobs_2026_part_*.parquet"))
 if len(paths)!=20:raise RuntimeError(f"Expected 20 parts, got {len(paths)}")
 dataset=ds.dataset([str(path) for path in paths],format="parquet")
 columns=["TITLE_RAW","V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE","HTML_DESCRIPTION_TEXT","BODY","SKILLS_NAME","V3_SOURCE_SOC_NAME"]
 fields=set(dataset.schema.names)
 if missing:=set(columns)-fields:raise RuntimeError("Missing columns: "+str(missing))
 summary=defaultdict(lambda:{"postings":0,"descriptions":0,"product_users":0,"analytics_methods":0,"experimentation":0,"analysis_tools":0,"soc":Counter()})
 private=[]
 selected_records=0
 filt=ds.field("V3_EMPLOYER_NAICS_CODE")=="513210"
 for b in dataset.scanner(columns=columns,filter=filt,batch_size=1024).to_batches():
    values=b.to_pydict()
    for i,title in enumerate(values["TITLE_RAW"]):
       if values["IS_DUPLICATE"][i] is True or not title:continue
       title=str(title).strip()
       if title not in candidates:continue
       selected_records+=1
       x=summary[title]
       x["postings"]+=1
       desc=str(values["HTML_DESCRIPTION_TEXT"][i] or values["BODY"][i] or "")
       if desc.strip():x["descriptions"]+=1
       for name,pattern in REGEX.items():
           if desc and pattern.search(desc):x[name]+=1
       soc=str(values["V3_SOURCE_SOC_NAME"][i] or "(missing)")
       x["soc"][soc]+=1
       if len(private)<24 and desc.strip() and (x["postings"]==1):
           preview=re.sub(r"\s+"," ",desc)[:400]
           private.append(f"TITLE: {title}\nPRELIM: {candidates[title]['preliminary_decision']} / {candidates[title]['group']}\nSOC: {soc}\nDESCRIPTION PREVIEW: {preview}\n---")
 output=[]
 for title,x in summary.items():
    metadata=candidates[title]
    output.append({
       "title":title,
       "preliminary_decision":metadata["preliminary_decision"],
       "role_group":metadata["group"],
       "matched_postings":x["postings"],
       "nonempty_description":x["descriptions"],
       "description_product_user_signal":x["product_users"],
       "description_analytics_methods_signal":x["analytics_methods"],
       "description_experiment_signal":x["experimentation"],
       "description_sql_python_bi_tool_signal":x["analysis_tools"],
       "most_common_soc":x["soc"].most_common(1)[0][0],
       "review_status":"PENDING human validation of job duties",
    })
 output.sort(key=lambda r:(0 if r["preliminary_decision"]=="core" else 1,-r["matched_postings"],r["title"]))
 if selected_records != sum(int(r["postings_not_flagged_duplicate"]) for r in candidates.values()):
    raise AssertionError(f"Expected candidate postings count mismatch: actual {selected_records}")
 target=Path(a.output_dir);target.mkdir(parents=True,exist_ok=True)
 with (target/"step21_3_description_signal_audit.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(output[0]));w.writeheader();w.writerows(output)
 decisions=Counter();desc=Counter();matched=Counter()
 for row in output:
    d=row["preliminary_decision"];n=int(row["matched_postings"])
    decisions[d]+=n;desc[d]+=int(row["nonempty_description"])
    matched[d]+=int(row["description_analytics_methods_signal"])
 result={
   "dataset":"Jobs_2026 US V3; exact employer code 513210; IS_DUPLICATE is not True",
   "matched_title_groups_postings":dict(decisions),
   "nonempty_descriptions_by_decision":dict(desc),
   "analytics_keyword_mentions_by_decision":dict(matched),
   "unique_titles_evaluated":len(output),
   "note":"Uses HTML_DESCRIPTION_TEXT if present, otherwise BODY; text keyword evidence is NOT final job relevance, and descriptions may be partial or boilerplate.",
   "privacy":"No raw job descriptions, IDs or recruiter contacts exported to tracked CSV."
 }
 (target/"step21_3_description_signal_summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 Path(a.private_preview).write_text("\n".join(private),encoding="utf-8")
 print(json.dumps(result,indent=2,ensure_ascii=False))
 print("PRIVATE_PREVIEW_PATH",a.private_preview)
if __name__=="__main__":
 main()
