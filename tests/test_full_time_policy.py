#!/usr/bin/env python3
"""Boundary tests for strict full-time source cleaning."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from full_time_policy import employment_decision

class TestEmploymentType(unittest.TestCase):
    def test_strict_full_time(self):
        self.assertEqual(employment_decision(["Full-time"],"","Data Analyst"),(True,"strict_full_time"))
        self.assertEqual(employment_decision(["full_time"],"","Senior Analyst"),(True,"strict_full_time"))
    def test_other_and_missing_not_included(self):
        for value in ("Part-time","Contract","Temporary","Internship","Other"):
            self.assertEqual(employment_decision([value],"","Analyst")[1],"non_full_time_type")
        self.assertEqual(employment_decision([],"","Analyst")[1],"missing_work_type")
        self.assertEqual(employment_decision(None,"","Analyst")[1],"missing_work_type")
    def test_mixed_types_excluded(self):
        for value in ("Contract","Internship","Temporary","Part-time"):
            self.assertEqual(employment_decision(["Full-time",value],"","Data Scientist")[1],"mixed_full_time_and_other")
    def test_title_conflict(self):
        for name in ("Deal Desk Analyst (6 Month Fixed-Term)","Data Science Intern","BI Analyst - Part-time"):
            self.assertEqual(employment_decision(["Full-time"],"",name)[1],"title_signals_non_permanent_role")
        self.assertEqual(employment_decision(["Full-time"],"","Internal Data Analyst")[0],True)
    def test_evidence_disagreement(self):
        a='{"remote":[],"employment":[{"value":"Contract"}]}'
        self.assertEqual(employment_decision(["Full-time"],a,"Data Analyst")[1],"employment_evidence_conflict")
        b='{"remote":[{"value":"Remote"}],"employment":[{"value":"Full-time"}]}'
        self.assertEqual(employment_decision(["Full-time"],b,"Data Analyst")[0],True)
        self.assertEqual(employment_decision(["Full-time"],"bad-json","Data Analyst")[1],"unreadable_work_type_evidence")

if __name__=="__main__":unittest.main()
