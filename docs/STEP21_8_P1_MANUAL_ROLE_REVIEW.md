# M02 Step 21.8 — P1 Data Scientist Job-Duty Review

**Status:** Title-by-title human review of the **P1 priority queue** within NAICS 513210. This is **not** the frozen career cohort.

## Scope and verification

- Input: `outputs/step21_7_manual_review_queue.csv` and actual `BODY` / `HTML_DESCRIPTION_TEXT` on EC2.
- P1 title variants checked: **24**.
- P1 postings represented: **41**.
- Readable job descriptions privately reviewed: **26** (up to two per title; all P1 described postings in this snapshot).
- Missing descriptions: **15**; **these cannot inherit another posting's same-title disposition**.
- No job description text, private contact information or posting-level identifiers is committed.

## Findings from the 26 described postings

| Provisional disposition for described postings | Count | Example rationale |
|---|---:|---|
| Primary Product & Data Analytics **candidate** | **9** | Product feature experiments, engagement analytics, user-facing success metrics or inference |
| Adjacent / sensitivity **candidate** | **9** | Finance or marketing data science, ML platform, game-engine telemetry / infrastructure analytics |
| Different technical or management track | **5** | Enterprise AI implementation, infrastructure engineering, model project leadership |
| More evidence needed | **3** | Generic Senior Data Scientist / Data Scientist descriptions that don't consistently show direct product analytics |
| **Descriptions checked** | **26** | |
| Description missing — not assigned | **15** | |
| **P1 total** | **41** | |

Notable title-level decisions are recorded in `research/step21_8_p1_review_decisions.csv`. For example, *Data Scientist (Social)* and *Senior Data Scientist (Family Experience)* contain direct user/product experimentation duties, while *Data Scientist, Finance* is financial reporting and *Senior Data Scientist, Engine Infra* is system telemetry.

## Method caveat

A title can appear multiple times with inconsistent or missing descriptions. The review CSV therefore distinguishes the **number of described postings** from all postings sharing that title. Provisional dispositions are **not** final inclusion decisions and are not applied automatically to postings with no description. The preliminary 41 core / 123 review / 2,661 exclude split remains unchanged until an executable, tested, record-level cohort rule has been approved.

## Saved evidence

- `archive/python/step21_8_private_role_viewer.py` — controlled EC2 source inspection (prints snippets privately; no text output tracked).
- `research/step21_8_p1_review_decisions.csv` — paraphrased per-title judgments with rationale.
- `archive/python/step21_8_p1_review_summary.py` — verifies all 24 titles/41 postings and enforces missing-description treatment.
- `outputs/step21_8_p1_evidence_summary.csv` and `outputs/step21_8_p1_evidence_metadata.json` — reproducible counts.

**Next instructor-sequence substep:** review P2 ambiguous business/analytics roles in the same way, then check the P3/P4 residuals and test the primary vs sensitivity rule without constructing salary statistics prematurely.
