# Step 32 - M04 Mid-Project Checkpoint

## Readiness decision

Technical and narrative checkpoint completed; **full M04 readiness remains pending** because actual consented group skill ratings and team contribution/access confirmations are unavailable. At the user's request, the self-assessment component is deferred, not completed. The instructor's M04 instructions (modified 2026-09-22) say not to widen scope and to resolve missing Steps 1?3 before final analytics. Non-dependent report preparation and interpretation can proceed, but final completeness cannot be claimed.

## Frozen scope and decision logic

NAICS 5132 / exact source code 513210; Product & Data Analytics as the sole target. Preserve the 91-record combined analytical panel, treating 28 direct records as the core and 63 adjacent records as alternatives/comparisons. Preserve six-criterion 50/30/20 MCDA and Option C. No individual job ranker, new industry, unmeasured promotion or forecast criterion. The scorecard is not an eligibility or personal-fit prediction.

## Requirement checklist

| Module | Requirement | Status | Evidence |
| --- | --- | --- | --- |
| M01 | Selected industry and career pathway | PASS | NAICS 513210; Product & Data Analytics core; 63 adjacent comparisons only |
| M01 | Product framing, research question and scope | PASS | Updated consistent graduate-first research question and core/adjacent distinction |
| M01 | Literature and references | PASS | 7 bibliography keys; all 7 used; source reviews retained |
| M01 | Team roles, GitHub handles and instructor access | PENDING | Actual contribution/access confirmations not obtained in this checkpoint |
| M02 | Filtered and documented sample | PASS | 91 strict Full-time records; 28 direct, 63 adjacent; 77 canonical links |
| M02 | Market baseline and missing-data treatment | PASS | 57 reconciled pay; 72 numeric experience; 76 skills; 45 work modes; raw location limits documented |
| M03 | Market competency benchmark | PASS | 11 scored competencies; 76 skill-covered records |
| M03 | Actual team self-assessment and skill gap | DEFERRED | Real consented 1?5 ratings have not yet been supplied; user deferred this section |
| M03 | Career evaluation logic and scorecard | PASS | Six criteria, fixed 50/30/20, seven scoreable of nine in combined view |
| M03 | Recommendations draft | PASS | Market-based actions for core pathway and comparative alternatives |
| M04 | Model reproducibility | PASS | Four Step 31 files matched SHA-256 after EC2 replay |
| M04 | Automated data, model and link/citation checks | PASS | 18/18 unit tests passed; 7 added in Step 32 |
| M04 | Local site rendering | PASS | 9/9 Quarto pages rendered; current recommendations draft linked |
| M04 | Prior public deployment | PASS | Step 31 Actions succeeded; all eight earlier pages returned HTTP 200; live MCDA explorer present |
| M04 | Privacy and secret-file controls | PASS | Blank .env.example key; .env and private panel/assessment paths ignored; no tracked restricted paths found |
| M04 | Full readiness gate | PENDING | Technical checkpoint complete; self-assessment and actual team confirmations unresolved |

## Reproducibility and quality checks

Re-ran Step 31 on authorized EC2 with the private reviewed panel. All four CSV/JSON outputs match the local copies byte for byte (SHA-256). See [hash evidence](../outputs/step32_replay_hashes.csv). The full 18-test suite passes. All nine local pages render. The eight earlier live pages returned HTTP 200 and the Step 31 interactive explorer was present. Step 32 deployment is checked separately after push. No raw records, personal assessments, or secrets were published.

## Standup notes (draft, not a submission)

- Completed: scope freeze, source/scorecard checks, 18 tests, four exact replay hashes, coherent narrative, market-based recommendations draft.
- Next: collect real group ratings, compare skills and make individual learning recommendations; complete M05 final Option C interpretation, report and presentation preparation.
- Blockers: actual ratings, consent, confirmed team contributions/access, and final deployment verification. Do not mark these complete until verified.

The facilitator and actual team contribution entries must be supplied by the group. No names or contribution claims have been inferred.
