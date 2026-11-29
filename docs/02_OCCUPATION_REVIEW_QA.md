# Notebook 02 occupation review and execution QA

## Reviewed evidence

151 records received AI-assisted stored-description review with individual reasons, quotations, source-ID joins and source-description hashes in the private EC2 review CSV. This is not independent second-human review or verification of live vacancies. Eight empty descriptions remain insufficient evidence. General applications and rotational programs retain listing caveats.

Across all reviewed records: 33 direct, 52 adjacent, 58 excluded, 8 insufficient. Among the legacy 91: 33 direct, 48 adjacent and 10 recommended exclusions; five historical adjacent records are proposed as direct. Of 60 sampled unreviewed exclusions: 48 remain excluded, 4 are adjacent candidates, and 8 lack descriptions. The sample does not establish complete recall across 1,791 exclusions.

The four newly identified adjacent candidates concern Sales Operations, Customer Success Strategy and Operations, Data Engineering, and quantitative Pricing/Packaging. They are alternatives, not direct Product Analytics positions. Final boundaries require reconciliation before upstream/downstream statistics change.

## Implementation and verification

- Separate parsing statuses preserve valid labels while distinguishing empty, missing, malformed and mixed inputs.
- The legacy 91-row private panel retains original values and gains parsing and occupation-review flags. It is not declared a fully validated final cohort.
- OOM events were confirmed in Linux kernel logs. Arrow scanner buffers/concurrency were bounded in the notebook and its two source-QA helper scripts.
- Spark preview now projects audited columns only, avoids the 217-column cache, and runs in a separate process with a 512 MB driver heap and a 180-second timeout. Complete schema inspection remains.
- VS Code full execution completed all 52 code cells in order without Python error output. Existing 18 regression tests passed.
- Public aggregate execution receipt: `outputs/02_review_execution_qa.json`. Private source descriptions and completed review rows remain under ignored `data/interim/`.

## Outstanding analytical work

The subsequent 03–06 consistency revision applies the ten exclusions and five direct/adjacent changes within the historical panel, producing an 81-record reviewed legacy subset. Four sampled additional adjacent candidates remain pending. See `docs/03_06_CONSISTENCY_QA.md` for the effective-cohort policy and validation. Do not interpret the 85 retained candidates across the reviewed subset as a complete final market population. The downstream scorecard revision is explicitly documented in the consistency QA and execution receipt.

## Explicit duty-based rubric

Direct: primary deliverables are product/growth measurement, experimentation, or decision-focused business data/BI analysis. Adjacent: substantive specialist quantitative analysis/modeling, analytics/data engineering or UX research, with broader data-implementation alternatives explicitly marked. Exclude: primarily selling, campaign execution, executive management, application/platform software engineering, system administration, or compliance administration without a substantive analytical deliverable. Missing descriptions remain insufficient evidence. Skills mentioned in qualifications alone do not establish the primary occupation.

The decisions are recommendations under this explicit scope, not employer-verified classifications. The four missed adjacent cases and broad implementation alternatives require scope reconciliation; no complete-market estimate is inferred.

## Dependency alignment

pandas was 3.1.1 despite the repository constraint >=2.2,<3.0 and a Spark compatibility warning. It was aligned to pandas 2.3.3; the notebook kernel was restarted for another complete execution check.

Final verification: after installing pandas 2.3.3 and restarting the kernel, all 52 code cells completed again in order without Python errors. All 18 existing tests passed under the aligned environment. The execution receipt retains the earlier successful run separately.
