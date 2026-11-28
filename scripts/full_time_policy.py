"""Shared high-precision permanent-full-time employment policy for AD688 M02.

Keep ONLY explicit, unambiguous Full-time employment.
Other work arrangements (including internships, temp, contract and unknowns)
are NOT silently reinterpreted as full-time permanent jobs.

Rule is based on normalized JOB_TYPES, corroborated by
WORK_TYPE_EVIDENCE.employment values if present.
"""
import json
import re

def normalize_type(value):
    return re.sub(r"[^a-z0-9]", "", str(value or "").casefold())

# Avoid rejecting 'Contract Manager' (legitimate full-time job). Only clear
# non-permanent position suffixes/patterns are flagged.
_NON_PERMANENT_TITLE = re.compile(
    r"\b(?:intern(?:ship)?|co[- ]?op|part[- ]time|temporary|"
    r"short[- ]term|fixed[- ]term|freelance|"
    r"(?:3|4|5|6|9|12)[- ]month\s+contract)\b",
    re.I,
)

def employment_decision(job_types, work_type_evidence, title=""):
    """Return (is_strict_full_time: bool, reason: str).

    Explicit Full-time without competing types is required.
    Description/remote work model never fills in missing employment type.
    """
    if job_types is None or (isinstance(job_types,(list,tuple)) and not job_types):
        return False, "missing_work_type"
    if not isinstance(job_types,(list,tuple)):
        return False, "malformed_job_types"
    vals={normalize_type(x) for x in job_types if str(x or "").strip()}
    if not vals:
        return False, "missing_work_type"
    if vals != {"fulltime"}:
        return False, "mixed_full_time_and_other" if "fulltime" in vals else "non_full_time_type"
    if _NON_PERMANENT_TITLE.search(str(title or "")):
        return False, "title_signals_non_permanent_role"
    if work_type_evidence:
        try:
            parsed=json.loads(work_type_evidence) if isinstance(work_type_evidence,str) else work_type_evidence
            if not isinstance(parsed,dict):
                return False, "unreadable_work_type_evidence"
            entries=parsed.get("employment") or []
            if not isinstance(entries,list):
                return False, "unreadable_work_type_evidence"
            evidence_types={normalize_type(e.get("value")) for e in entries if isinstance(e,dict) and e.get("value")}
            if evidence_types and evidence_types != {"fulltime"}:
                return False, "employment_evidence_conflict"
        except (ValueError,TypeError):
            return False, "unreadable_work_type_evidence"
    return True, "strict_full_time"

def is_strict_full_time(job_types,work_type_evidence,title=""):
    return employment_decision(job_types,work_type_evidence,title)[0]
