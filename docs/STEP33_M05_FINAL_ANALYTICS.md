# Step 33 - M05 market-only final analytics and working report

## Decision and scope

Selected Option C: multi-factor segmentation/ranking. Keep the 91-record panel and the six-criterion 50/30/20 model; 28 direct core and 63 adjacent comparative records. No new scope or individual job ranking.

## Evaluation and outputs

- [Score contributions](../outputs/step33_score_contributions.csv): nine segments, with incomplete composites left blank.
- [Rank robustness](../outputs/step33_rank_robustness.csv): 21 sample/scenario combinations; compare pair order only for common ranked segments. One eligible segment is not a ranking.
- [Missingness comparison](../outputs/step33_missingness_comparison.csv): six comparisons of Product/Growth's lower bound to other eligible segments' upper bounds; these vary only experience and work mode, not all uncertainty.
- [Final analytics page](../final_analytics.qmd): scoring logic, weight rationale, evaluation and practical implications.
- [Working report](../final_report.qmd): all instructor-required section headings, seven bibliography keys, six static PNG figures. Personal skill comparison and team contribution confirmation pending.

Product/Growth ranks first in the six weight scenarios for the combined and latest-link views. Pair-order agreement is 85.7?95.2% across nondefault combined weight scenarios, 93.3% for latest-link default and 100% across the six common segments in the strict skill-mention combined view. Excluding Roblox and Strava leaves only one scoreable segment, so no meaningful comparison. These are descriptive checks, not predictive accuracy.

## Report generation

The initial Word render could not convert SVG on Windows. The six existing SVG figures were converted on EC2 with rsvg-convert, the report source updated to use PNGs, then re-rendered with Quarto without conversion warnings. Native Word opened the 12-page draft with six tables and six inline images. Structural ZIP validation confirmed six embedded PNGs and the required section names. This is a draft; final layout review, team ratings and contributions remain pending.

Run `python archive/python/step33_final_option_c.py`, then `quarto render final_report.qmd --to docx` and `quarto render`. Existing report PNGs can be regenerated with `archive/python/step33_report_figures.py` on authorized EC2.

## Readiness

Market-only final analytics and recommendations completed. Actual consented team skill levels, comparison heatmap, personalized skill-gap results and verified team contributions/access remain pending. Do not mark the full M04/M05 requirements or final report complete until these are resolved. Do not publish personal ratings without consent.
