#!/usr/bin/env python3
"""Offline checks on Step24 public-safe QA aggregates; no private source needed."""
from pathlib import Path
import unittest,json,csv,collections
R=Path(__file__).resolve().parents[1]/"outputs"

class TestStep24LinkSensitivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.meta=json.loads((R/"step24_fulltime_link_level_summary.json").read_text())
        with (R/"step24_fulltime_link_level_sensitivity.csv").open(newline="",encoding="utf-8") as f:
            cls.links=list(csv.DictReader(f))
        with (R/"step24_fulltime_salary_experience_flags.csv").open(newline="",encoding="utf-8") as f:
            cls.records=list(csv.DictReader(f))

    def test_exact_source_reconciliation(self):
        self.assertEqual(len(self.links),23)
        self.assertEqual(len(self.records),28)
        self.assertEqual(sum(int(r["source_postings"]) for r in self.links),28)
        self.assertEqual(len({r["canonical_link_ref"] for r in self.links}),23)
        self.assertEqual(len({r["audit_ref"] for r in self.records}),28)

    def test_salary_coverage_without_double_counting(self):
        m=self.meta
        self.assertEqual(m["annual_usd_structurally_comparable_source_records"],16)
        self.assertEqual(sum(r["any_annual_usd_evidence"]=="yes" for r in self.links),15)
        self.assertEqual(sum(r["latest_record_salary_status"]=="usd_annual_structurally_comparable" for r in self.links),14)
        self.assertEqual(m["links_with_disagreeing_annual_usd_values"],0)
        self.assertEqual(sum(r["salary_range_check"]=="structural_range_ok" for r in self.records),16)

    def test_repeated_link_groups(self):
        g=[r for r in self.links if int(r["source_postings"])>1]
        self.assertEqual(len(g),4)
        self.assertEqual(sum(int(r["source_postings"]) for r in g),9)
        self.assertEqual(sum(int(r["source_postings"])-1 for r in g),5)

    def test_experience_zero_not_inferred(self):
        c=collections.Counter(r["years_source_status"] for r in self.records)
        self.assertEqual(c["positive_year_extracted"],3)
        self.assertEqual(c["zero_extract_not_verified_as_zero_requirement"],5)
        self.assertEqual(c["not_extracted"],20)
        self.assertEqual(sum(bool(r["explicit_years_in_required_context"]) for r in self.records),2)

    def test_seniority_is_not_entry_level(self):
        c=collections.Counter(r["advanced_title_flag"] for r in self.records)
        self.assertEqual(c["advanced_title"],19)
        self.assertEqual(c["not_determined_by_title"],9)

    def test_no_raw_personal_data_columns(self):
        public=set(self.records[0])|set(self.links[0])
        self.assertFalse(public & {"id_private","url_private","body_private","signature_private"})

if __name__=="__main__":
    unittest.main()
