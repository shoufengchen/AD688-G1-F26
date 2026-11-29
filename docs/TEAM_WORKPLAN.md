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
- [ ] Build and explain skill gap visualizations
- [x] Draft market-based upskilling recommendations (private preliminary individual plans completed)

## M04 checkpoint
- [x] Audit scope consistency, local links, citation keys, published pages and score calculations
- [ ] Confirm actual team ratings, individual skill-gap outputs, and team contribution/access records before declaring full M04 readiness

## M05 final analytics and report
- [x] Select Option C: multi-criteria segmentation/ranking
- [x] Evaluate Option C with weight, sample, missingness and pair-order agreement; interpret market-only results
- [x] Write market-based career recommendations and limitations (private preliminary individual recommendations completed)
- [x] Create `final_report.qmd` and render working `.docx`
- [ ] Integrate real skill-gap results, contributions, final layout review and final report release

## M06 presentation
- [ ] Deliver 10–12 minute group presentation + 3-minute Q&A
- [ ] Every team member speaks
- [ ] At least one scope evidence slide, baseline visual, skill-gap figure, analytic result, and recommendations slide

## Workflow
Each task moves through: **Markdown explanation → small code cell → run/check → saved output → interpretation → Git commit → page QA**.

Repository should contain no `.env`, API credentials, private self assessments, or large raw data. Keep substantive edits in reviewable commits and assign owners after the group confirms its members.

## Implementation format
- [x] Convert the existing analytical implementation to 48 Jupyter notebooks with English Markdown and sequential code cells.
- [x] Validate notebook schemas and execute the five current core notebooks on EC2; verify nine exact output hashes.
- [x] Complete consented team assessment intake and run the private skill-gap notebook.

- [x] Consolidate to six primary Jupyter notebooks; run all six (team pending branch), verify nine unchanged output hashes, archive historic sources.

- [x] Validate initial M03 assessment intake and build the consent-gated private respondent skill-gap workflow.
- [x] Confirm team-analysis authorization and full three-person roster; execute private M03 preliminary analysis.
- [ ] Confirm provisional estimates and separately authorize any public release of skill-gap results.
