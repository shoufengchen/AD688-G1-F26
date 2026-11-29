# Supporting utilities (not the primary analytical submission)

The six main `.ipynb` files in [notebooks](../notebooks/README.md) are the primary analytical implementation. Three Python files remain because the validated current pipeline calls them:

- `full_time_policy.py` ? shared employment filtering rules and unit tests.
- `step22_2_full_time_cohort.py` ? exact reviewed occupational classifier used by source QA.
- `step23_fulltime_source_qa.py` ? shared primary source QA called by subsequent stages.

The remaining historical Python sources and split notebooks have moved to [archive](../archive/README.md). PowerShell scripts maintain the evidence register only. Use the main notebooks for coursework analysis.
