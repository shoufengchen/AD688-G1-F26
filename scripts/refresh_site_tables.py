#!/usr/bin/env python3
"""Validate published M03 aggregates and generate the website's shared tables.

Uses only committed pseudonymous/public inputs; no private EC2 panel is read.
Run automatically before Quarto rendering.
"""
import csv
from collections import defaultdict
from html import escape
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read_csv(name):
    with (ROOT / name).open(newline='', encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))

def check(value, expected, label):
    if not isclose(float(value), expected, rel_tol=1e-8, abs_tol=1e-8):
        raise ValueError(f'Published table mismatch: {label}')

def main():
    ratings = read_csv('research/m03_confirmed_skill_ratings.csv')
    summary = read_csv('outputs/m03_team/respondent_skill_gaps.csv')
    sensitivity = read_csv('outputs/m03_team/core_pathway_sensitivity.csv')
    benchmark = {row['competency']: row for row in read_csv('outputs/step28_expanded_competency_benchmark.csv')}
    by_skill = defaultdict(list)
    members = set()
    pairs = set()
    for row in ratings:
        pair = (row['member_id'], row['competency'])
        if pair in pairs:
            raise ValueError('Duplicate member/competency rating')
        pairs.add(pair)
        if row['consent_for_team_analysis'].lower() != 'yes' or row['rating_status'].lower() != 'confirmed':
            raise ValueError('Ratings must have explicit consent and confirmation')
        rating = int(row['self_rating_1_to_5'])
        if not 1 <= rating <= 5:
            raise ValueError('Rating outside the 1–5 rubric')
        by_skill[row['competency']].append(rating)
        members.add(row['member_id'])
    if not members or len(summary) != len(by_skill) or len(ratings) != len(members) * len(by_skill):
        raise ValueError('Incomplete skill assessment matrix')
    if {row['competency'] for row in sensitivity} != set(by_skill):
        raise ValueError('Sensitivity table competency set differs')
    combined_total = sum(int(benchmark[key]['combined_count']) for key in by_skill)
    direct_total = sum(int(benchmark[key]['direct_count']) for key in by_skill)
    sensitivity_by_skill = {row['competency']: row for row in sensitivity}
    for row in summary:
        skill = row['competency']
        values = by_skill[skill]
        if len(values) != len(members):
            raise ValueError('Missing member rating')
        mean_gap = sum(max(0, 3 - value) for value in values) / len(values)
        weight = int(benchmark[skill]['combined_count']) / combined_total
        direct_weight = int(benchmark[skill]['direct_count']) / direct_total
        for field, expected in [('respondents', len(values)), ('mean_rating', sum(values) / len(values)),
                                ('below_target', sum(value < 3 for value in values)),
                                ('mean_positive_gap', mean_gap), ('combined_weight', weight),
                                ('weighted_gap', mean_gap * weight),
                                ('direct_weighted_gap', mean_gap * direct_weight)]:
            check(row[field], expected, f'{skill}: {field}')
        check(sensitivity_by_skill[skill]['combined_weighted_gap'], mean_gap * weight, f'{skill}: combined sensitivity')
        check(sensitivity_by_skill[skill]['core_weighted_gap'], mean_gap * direct_weight, f'{skill}: core sensitivity')
    # Ranks use minimum rank for ties, leaving zero gaps unranked.
    for row in sensitivity:
        for score_field, rank_field in [('combined_weighted_gap', 'combined_rank'), ('core_weighted_gap', 'core_rank')]:
            score = float(row[score_field])
            if score == 0:
                if row[rank_field]:
                    raise ValueError('Zero gap should be unranked')
            else:
                rank = 1 + sum(float(other[score_field]) > score + 1e-10 for other in sensitivity)
                check(row[rank_field], rank, f"{row['competency']}: {rank_field}")
    names = {'Statistical analysis and modeling': 'Statistical modeling',
             'Product analytics and strategy': 'Product analytics',
             'BI and visualization': 'BI / visualization',
             'Experimentation and A/B testing': 'Experimentation / A/B testing'}
    ordered = sorted(sensitivity, key=lambda row: (-float(row['combined_weighted_gap']), row['competency']))
    table = ['| Competency | Mean rating | Below 3 (of '+str(len(members))+') | Combined gap | Core gap | Combined rank | Core rank |',
             '| --- | --- | --- | --- | --- | --- | --- |']
    for row in ordered:
        table.append('| '+ ' | '.join([names.get(row['competency'],row['competency']),
                     f"{float(row['mean_rating']):.2f}", row['below_target'],
                     f"{float(row['combined_weighted_gap']):.4f}", f"{float(row['core_weighted_gap']):.4f}",
                     row['combined_rank'] or '—', row['core_rank'] or '—'])+' |')
    (ROOT / '_includes/m05_team_gap_table.qmd').write_text('\n'.join(table)+'\n')
    cards = []
    for row in ordered[:3]:
        name = escape(names.get(row['competency'],row['competency']))
        cards.append(f'<article><p class="eyebrow">Learning priority {row["combined_rank"]}</p><h3>{name}</h3>'
                     f'<p>{row["below_target"]} of {len(members)} members below the proposed intermediate target. '
                     f'Weighted gap: <strong>{float(row["combined_weighted_gap"]):.4f}</strong> combined; '
                     f'<strong>{float(row["core_weighted_gap"]):.4f}</strong> direct pathway.</p></article>')
    html = '<section class="team-results-section section-space" aria-labelledby="team-results-heading">\n'
    html += '<div class="section-topline"><h2 id="team-results-heading">A shared starting point.<br>A practical learning plan.</h2>'
    html += f'<p>{len(members)} members · {len(by_skill)} competencies · {len(ratings)} confirmed ratings<br>Published with pseudonymous identifiers.</p></div>\n'
    html += '<div class="limits-grid">'+''.join(cards)+'</div>\n'
    html += '<p class="snapshot-note">The top three priorities agree in both market views. Product analytics rises from fifth to fourth in the direct-pathway view. These are learning priorities, not hiring probabilities.</p>\n'
    html += '<a class="text-link" href="skill_gap_analysis.html#team-proficiency-and-market-weighted-gaps">Explore all team results and individual plans</a>\n</section>\n'
    (ROOT / '_includes/home_team_summary.html').write_text(html)
    print(f'Validated {len(ratings)} confirmed ratings and {len(summary)} team rows against both market weight sets; refreshed website tables.')

if __name__ == '__main__':
    main()
