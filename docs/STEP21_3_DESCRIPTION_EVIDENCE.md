# M02 Step 21.3 — Description Availability and Skill/Occupation Cross-Check

**Scope:** provisional 41 core + 123 manual-review postings inside exact V3 employer NAICS `513210`; 164 postings across 108 distinct title values.

## Field discovery

The first evidence attempt inspected `HTML_DESCRIPTION_TEXT`, which was **empty for all 164 records**. Inspection of the real 217-column schema identified a separate `BODY` field holding job-ad text. We corrected the scanner *before committing it* to use `HTML_DESCRIPTION_TEXT` if populated, falling back to `BODY` otherwise.

| Evidence | Core candidates | Manual-review candidates |
|---|---:|---:|
| Retained postings | 41 | 123 |
| Nonempty job descriptions via fallback | **29** | **94** |
| Descriptions containing generic analytic-method signals | **29** | **90** |

**Caution:** a keyword inside a job ad does **not** prove the duties match the career pathway; large employer boilerplate sections often mention data or analytics. Signal counts are for triage only. A missing BODY also does not imply that the person would lack those skills.

## Representative private reading (examples)

- `Senior Data Scientist (Family Experience)`: text mentions product feature evaluation and experimentation; classified **review** by title-only rules, worth checking for inclusion.
- `Data Scientist (Social)`: description includes product strategy and experiment design; **review**, potentially in-scope.
- `Client Success Operations Analyst`: title not clearly Product Analytics; text mentions reporting and GTM data, a more ambiguous adjacent role.
- `People Analytics & Operations (Rotational Program)`: data skills are present but primarily internal HR; **not an automatic product analytics role**.
- `Product Manager (Data Platform)`: contains analytics responsibilities but remains a **Product Manager**, not automatically an analyst.
- `Director, Business Intelligence & Analytics`: direct analytical leadership but likely outside the target early-career profile.

The actual textual excerpts were inspected in a temporary, private EC2 file and **not** pushed to the public GitHub repository. Only grouped counts, the role/title review queue and reproducible script are tracked.

## Files

- `archive/python/step21_3_description_signal_audit.py`: reproducible filtered scanner.
- `outputs/step21_3_description_signal_audit.csv`: one row per title/group; includes description availability, signals and the most common V3 SOC occupation label (no raw ad text).
- `outputs/step21_3_description_signal_summary.json`: grouped audit results.

## Next gate

Manually evaluate the ambiguous but potentially relevant roles using duties and occupation signals, then freeze **separate primary and sensitivity/adjacent** occupational cohorts. Do not inflate the primary core by automatically absorbing all generic Data Scientists or business management roles.
