# AD688 Group 1 ? complete updates since GitHub push pause

Baseline: ed55c05 (last committed version before manual-only workflow).
This package contains all 23 project files added or modified since the pause, normalized to one latest Word report, plus this guide and a checksum manifest. Extract into the existing repository after reviewing changes; relative paths are preserved. It is a delta, not a standalone full repository.

## Update contents

### Notebook and notebook documentation (2)
- notebooks/05_Team_Skill_Gap.ipynb
- notebooks/README.md

### Quarto pages and configuration (7)
- _quarto.yml
- career_recommendations.qmd
- career_scorecard.qmd
- final_analytics.qmd
- index.qmd
- methodology.qmd
- skill_gap_analysis.qmd

### Word report and source (2)
- final_report.docx
- final_report.qmd

### Confirmed skill data and results (7)
- outputs/m03_team/core_pathway_sensitivity.csv
- outputs/m03_team/individual_core_sensitivity.csv
- outputs/m03_team/individual_skill_gaps.csv
- outputs/m03_team/intake_status.csv
- outputs/m03_team/learning_recommendations.csv
- outputs/m03_team/respondent_skill_gaps.csv
- research/m03_confirmed_skill_ratings.csv

### Figures (3)
- figures/m03_team/core_pathway_sensitivity.png
- figures/m03_team/team_skill_heatmap.png
- figures/m03_team/weighted_skill_gaps.png

### Project records (2)
- docs/STEP38_M03_FINAL_CONFIRMATION.md
- docs/TEAM_WORKPLAN.md

## Important notes
- The final Word report includes Ethan Meng, Shoufeng Chen, Annabella Xu in the author line. It is the latest confirmed report and replaces the previous final_report.docx when extracted.
- M03 includes all 33 confirmed pseudonymous ratings, individual and team gaps, core vs combined sensitivity, and three regenerated charts.
- No raw job records, original assessment workbooks, personal notes, Git metadata, local-only environment changes, duplicate reports, or generated site cache are included.
- The original final_report.docx is locked in the working project; the ZIP contains the validated latest report under that canonical name.
- Team members should inspect, review and contribute genuine work. No commit or push was made.
- After extracting into the existing project, run quarto render and quarto render final_report.qmd --to docx to regenerate the website and Word report if needed.
- Do not stage the handoff guide or manifest as coursework unless desired.
