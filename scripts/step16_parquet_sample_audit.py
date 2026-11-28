#!/usr/bin/env python3
"""Instructor Step 16.1: safe, small Parquet/Spark preview of Jobs_2026.

Read-only. Uses one Parquet part and first 1,000 rows for schema/field inspection,
not a random sample and not a basis for employment-market conclusions.
"""
from __future__ import annotations
import argparse, csv, json, os, sys
from pathlib import Path
from pyspark.sql import SparkSession, functions as F

FIELDS_TO_INSPECT = [
    "ID", "COMPANY_NAME", "TITLE_RAW", "V3_EMPLOYER_NAICS_CODE",
    "NORMALIZED_SALARY", "SKILLS_NAME", "REQUIRED_EXPERIENCE_MIN_YEARS",
    "IS_DUPLICATE"
]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--data-dir",default=str(Path.home() / "Jobs_2026"))
    ap.add_argument("--out-dir",default="outputs")
    ap.add_argument("--sample-rows",type=int,default=1000)
    args=ap.parse_args()
    parts=sorted(Path(args.data_dir).glob("jobs_2026_part_*.parquet"))
    if not parts: raise FileNotFoundError("Jobs_2026 parquet parts were not found")
    if not (0 < args.sample_rows <= 1000): raise ValueError("Sample preview must use 1..1000 rows")
    os.environ["PYSPARK_PYTHON"]=sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"]=sys.executable
    spark=(SparkSession.builder.appName("AD688-Step16-Preview")
        .master("local[2]")
        .config("spark.driver.host","localhost")
        .config("spark.ui.enabled","false")
        .config("spark.driver.memory","2g")
        .getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    try:
        # Reuses the instructor's M02 first-file strategy, then limits to 1,000 rows.
        data=spark.read.parquet(parts[0].as_uri())
        sample=data.limit(args.sample_rows).cache()
        actual=sample.count()
        names=set(data.columns)
        inspected=[n for n in FIELDS_TO_INSPECT if n in names]
        missing=[n for n in FIELDS_TO_INSPECT if n not in names]
        aggregations=[F.count(F.lit(1)).alias("__rows")]
        for name in inspected:
            aggregations.append(F.sum(F.when(F.col(name).isNull(),1).otherwise(0)).alias("null_"+name))
        null_count=sample.agg(*aggregations).first().asDict()
        target=Path(args.out_dir)
        target.mkdir(parents=True,exist_ok=True)
        schema_path=target/"step16_sample_schema.csv"
        with schema_path.open("w",newline="",encoding="utf-8") as f:
            writer=csv.writer(f)
            writer.writerow(["column_name","spark_dtype","nullable"])
            writer.writerows([[field.name,field.dataType.simpleString(),field.nullable] for field in data.schema.fields])
        field_path=target/"step16_sample_field_coverage.csv"
        with field_path.open("w",newline="",encoding="utf-8") as f:
            writer=csv.writer(f)
            writer.writerow(["field","preview_rows","null_values","non_null_values","non_null_rate"])
            for name in inspected:
                nulls=int(null_count["null_"+name] or 0)
                writer.writerow([name,actual,nulls,actual-nulls,round((actual-nulls)/actual,4) if actual else 0])
        meta={
            "purpose":"Instructor M02/lecture first Parquet + first 1000 rows preview",
            "data_root":str(Path(args.data_dir).resolve()),
            "parts_discovered":len(parts),
            "preview_part":parts[0].name,
            "preview_method":"spark.read.parquet(first_part).limit(1000), without ordering",
            "preview_rows":actual,
            "schema_columns":len(data.schema.fields),
            "inspected_fields":inspected,
            "missing_expected_fields":missing,
            "no_row_level_export":True,
            "warning":"First 1000 rows of first part are an exploration preview only; not a representative sample. No population or salary conclusions."
        }
        (target/"step16_sample_metadata.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
        print(json.dumps(meta,indent=2,ensure_ascii=False))
        print("FIELD COVERAGE")
        for name in inspected:
            print(name,actual-int(null_count["null_"+name] or 0),"/",actual)
    finally:
        spark.stop()

if __name__ == "__main__":
    main()
