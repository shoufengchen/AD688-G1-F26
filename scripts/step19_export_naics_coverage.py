#!/usr/bin/env python3
"""Instructor Step 19.1: export a real data-prep chart to HTML, PNG and SVG.

Uses all Jobs_2026 V3 rows to audit NAICS coverage. This is NOT yet the
Product & Data Analytics job-market sample. Saves only aggregate information.
"""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path
import pyarrow.dataset as ds
import plotly.graph_objects as go

def compute_counts(root: Path) -> dict[str,int]:
    parts=sorted(root.glob("jobs_2026_part_*.parquet"))
    if len(parts)!=20:
        raise RuntimeError(f"Expected 20 source Parquet parts, found {len(parts)}")
    source=ds.dataset([str(p) for p in parts],format="parquet")
    total=with_code=in_513210=not_flagged=0
    for batch in source.scanner(columns=["V3_EMPLOYER_NAICS_CODE","IS_DUPLICATE"],batch_size=20000).to_batches():
        d=batch.to_pydict()
        for code,duplicate in zip(d["V3_EMPLOYER_NAICS_CODE"],d["IS_DUPLICATE"]):
            total+=1
            if code is None or str(code).strip()=="":
                continue
            with_code+=1
            if str(code).strip() == "513210":
                in_513210+=1
                if duplicate is not True:
                    not_flagged+=1
    return {
      "All source postings":total,
      "Non-missing V3 employer NAICS":with_code,
      "NAICS 513210 software publishers":in_513210,
      "513210 not flagged duplicate":not_flagged
    }

def make_chart(counts: dict[str,int],target: Path) -> dict:
    labels=list(counts)
    numbers=list(counts.values())
    fig=go.Figure(go.Bar(
        x=numbers,
        y=labels,
        orientation="h",
        text=[f"{n:,}" for n in numbers],
        textposition="outside",
        hovertemplate="%{y}<br>Records: %{x:,}<extra></extra>"
    ))
    fig.update_layout(
      title="Jobs_2026 V3: NAICS 5132 Source-Coverage Funnel",
      template="plotly_white",
      xaxis={"type":"log","title":"Posting records — logarithmic scale"},
      yaxis={"autorange":"reversed","automargin":True},
      margin={"l":260,"r":80,"t":90,"b":95},
      width=1200,height=580,
      annotations=[dict(x=0,y=-0.21,xref="paper",yref="paper",showarrow=False,
        text="Source: Jobs_2026 U.S. V3 (October 2026). Not yet filtered to Product & Data Analytics.",
        font={"size":12})]
    )
    html=target/"naics5132_coverage.html"
    png=target/"naics5132_coverage.png"
    svg=target/"naics5132_coverage.svg"
    fig.write_html(html,include_plotlyjs="cdn")
    method="Plotly with Kaleido"
    export_error=None
    try:
        fig.write_image(png,scale=2)
        fig.write_image(svg)
    except Exception as exc:
        # Plotly 7/Kaleido 1 requires local Chrome. The published PNG/SVG are
        # fallback renders with Matplotlib, using the exact same audited counts.
        method="Plotly HTML; Matplotlib fallback for PNG and SVG"
        export_error=str(exc)[:1000]
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        f,ax=plt.subplots(figsize=(12.5,6.2))
        bars=ax.barh(labels,numbers)
        ax.set_xscale("log")
        ax.invert_yaxis()
        ax.set_xlabel("Posting records — logarithmic scale")
        ax.set_title("Jobs_2026 V3: NAICS 5132 Source-Coverage Funnel")
        for bar,number in zip(bars,numbers):
            ax.text(number*1.12,bar.get_y()+bar.get_height()/2,f"{number:,}",va="center")
        ax.set_xlim(1,max(numbers)*4)
        f.text(.01,.01,"Source: Jobs_2026 U.S. V3. Not yet filtered to Product & Data Analytics.",fontsize=10)
        f.tight_layout(rect=[0,.04,1,1])
        f.savefig(png,dpi=200,bbox_inches="tight")
        f.savefig(svg,bbox_inches="tight")
        plt.close(f)
    return {"html":str(html),"png":str(png),"svg":str(svg),
            "static_export_method":method,"plotly_static_export_error":export_error}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--data-dir",default=str(Path.home()/"Jobs_2026"))
    ap.add_argument("--out-dir",default="outputs/figures")
    args=ap.parse_args()
    counts=compute_counts(Path(args.data_dir))
    dest=Path(args.out_dir);dest.mkdir(parents=True,exist_ok=True)
    with (dest/"naics5132_coverage_counts.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow(["stage","posting_records","share_of_all"])
        all_n=counts["All source postings"]
        w.writerows([[name,value,round(value/all_n,6)] for name,value in counts.items()])
    exported=make_chart(counts,dest)
    meta={
      "purpose":"Instructor Plotly chart export demonstration using actual Jobs_2026 data, not Palmer Penguins",
      "source_dataset":"Jobs_2026 U.S. V3, October 2026, 20 Parquet parts",
      "counts":counts,
      "exports":exported,
      "important_scope":"The 513210 sample is an employer-industry code subset, NOT the final Product & Data Analytics pathway sample",
      "naics_coverage_limitation":"Most Jobs_2026 records have missing V3 employer NAICS, so conclusions are not population-wide."
    }
    (dest/"naics5132_coverage_metadata.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(meta,indent=2,ensure_ascii=False))
    for path in [dest/"naics5132_coverage.html",dest/"naics5132_coverage.png",dest/"naics5132_coverage.svg"]:
        if not path.exists() or path.stat().st_size<100:
            raise RuntimeError("Missing or empty export: "+str(path))

if __name__=="__main__":
    main()
