# AD688 Group 1 — Team workplan

## Confirmed scope
- Frozen at M04: 28 direct core postings plus 63 adjacent comparison records; no new industry, individual vacancy ranker or unsupported dimensions.
- NAICS 5132: Software Publishers
- Career pathway: Product & Data Analytics
- Target product: Career evaluation / job-seeker decision support

## M01 foundation
- [x] Select industry and career pathway
- [x] Draft initial Quarto project and research protocol
- [x] Create employer-research and source templates
- [ ] Confirm team member GitHub handles and instructor access
- [x] Verify first local Quarto render
- [x] Configure and verify GitHub Pages deployment
- [ ] Complete 3–5 scholarly/industry source reviews, not just citation entries

## M02 data
- [x] Reconnect to approved EC2
- [x] Inspect Jobs_2026 schemas and available NAICS fields
- [x] Externally identify and validate ten representative employers
- [x] Match employers in company/posting data with an auditable method
- [x] Choose whether reliable NAICS filtering or limited employer sampling is defensible
- [x] Export data dictionary, cleaned analytical slice, and baseline figures

The current main analytical sample is 91 strict Full-time source records (28 direct, 63 adjacent); Step 29 has completed the expanded source QA. Earlier direct-only evidence is historical.

## M03 career evaluation
- [x] Gather consented team skill self-assessments on 1–5 scale
- [x] Extract job-market skill demands
- [x] Build and explain skill gap visualizations
- [x] Draft market-based upskilling recommendations (confirmed individual plans completed)

## M04 checkpoint
- [x] Audit scope consistency, local links, citation keys, published pages and score calculations
- [x] Confirm actual team ratings and individual skill-gap outputs.
- [x] Complete M04 Steps 1?3 research readiness review and prepare standup (Step 39).
- [ ] Confirm actual team contribution/access records and standup facilitator before submission.

## M05 final analytics and report
- [x] Select Option C: multi-criteria segmentation/ranking
- [x] Evaluate Option C with weight, sample, missingness and pair-order agreement; interpret market-only results
- [x] Write market-based career recommendations and limitations (confirmed individual recommendations completed)
- [x] Create `final_report.qmd` and render `.docx` using shared main-page excerpts
- [x] Integrate confirmed skill-gap results and coordinator-approved report layout.
- [x] Complete M05 analytical interpretation and packaging checks (Step 40).
- [ ] Confirm actual contributions, instructor access, and manual release of the final report and updated site.

## M06 presentation
- [ ] Deliver 10–12 minute group presentation + 3-minute Q&A
- [ ] Every team member speaks
- [ ] At least one scope evidence slide, baseline visual, skill-gap figure, analytic result, and recommendations slide

## Workflow
Each task moves through: **Markdown explanation → small code cell → run/check → saved output → interpretation → Git commit → page QA**.

Repository should contain no `.env`, API credentials, original self-assessment forms and personal notes, or large raw data. Keep substantive edits in reviewable commits and assign owners after the group confirms its members.

## Implementation format
- [x] Convert the existing analytical implementation to 48 Jupyter notebooks with English Markdown and sequential code cells.
- [x] Validate notebook schemas and execute the five current core notebooks on EC2; verify nine exact output hashes.
- [x] Complete consented team assessment intake and run the confirmed skill-gap notebook.

- [x] Consolidate to six primary Jupyter notebooks; run all six (team pending branch), verify nine unchanged output hashes, archive historic sources.

- [x] Validate initial M03 assessment intake and build the consent-gated private respondent skill-gap workflow.
- [x] Confirm full three-person roster and execute M03 team analysis.
- [x] Coordinator confirmed all ratings unchanged and approved publication of pseudonymous skill-analysis results.

- [x] Complete combined/core sensitivity, individual learning plans, notebook results, website and report integration; coordinator confirmed scores, public release permission and report layout.

Current M04 review: [Step 39](STEP39_M04_FINAL_CHECKPOINT.md). The prior Step 32 checkpoint is historical; its deferred assessment is resolved by Steps 37?38.
