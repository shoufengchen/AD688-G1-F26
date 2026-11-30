"""Build the homepage charts from the expanded-sample public tables."""
from html import escape


def bar(value, maximum, variant=""):
    return (f'<div class="result-track {variant}" aria-hidden="true">'
            f'<i style="width:{100 * value / maximum:.4f}%"></i></div>')


def row(label, value, maximum, display):
    return (f'<div class="result-label"><span>{escape(label)}</span>'
            f'<b>{display}</b></div>{bar(value, maximum)}')


def card(title, link, note, plot, action):
    return (f'<a class="result-card" href="{link}"><h2>{title}</h2>'
            f'<p>{note}</p><div class="result-plot">{plot}</div>'
            f'<span class="result-action">{action} ↗</span></a>')


def render(coverage, benchmark, priorities, ranked):
    total = coverage['Combined']['n']
    direct = coverage['Direct']['n']
    adjacent = coverage['Adjacent']['n']
    covered = coverage['Direct']['skills']
    cohort = (f'<strong class="result-total">{total}</strong><span>posting records</span>'
              f'<div class="result-stack" style="grid-template-columns:{direct}fr {adjacent}fr">'
              f'<b>{direct} Direct</b><b>{adjacent} Adjacent</b></div>')
    skills = sorted(benchmark, key=lambda r: int(r['direct_count']), reverse=True)[:4]
    skill_plot = ''.join(row(r['competency'], int(r['direct_count']), covered,
                             f"{r['direct_count']}/{covered}") for r in skills)
    top = sorted((r for r in priorities if r['combined_rank']), key=lambda r: int(r['combined_rank']))[:3]
    direct_top = sorted((r for r in priorities if r['core_rank']), key=lambda r: int(r['core_rank']))[:3]
    assert [r['competency'] for r in top] == [r['competency'] for r in direct_top]
    pairs = [('combined_weighted_gap', 'Combined', ''), ('core_weighted_gap', 'Direct', 'light')]
    maximum = max(float(r[key]) for r in top for key, _, _ in pairs)
    gap_plot = '<div class="result-key"><span>Combined</span><span>Direct</span></div>'
    for r in top:
        gap_plot += f'<div class="result-skill">{escape(r["competency"])}</div>'
        for key, label, variant in pairs:
            value = float(r[key])
            gap_plot += (f'<div class="result-pair">{bar(value, maximum, variant)}'
                         f'<span><span class="visually-hidden">{label} </span>{value:.4f}</span></div>')
    scores = ''.join(row(r['family'].split(': ', 1)[1], float(r['default_score']), 100,
                         f"{float(r['default_score']):.1f}") for r in ranked[:3])
    scores += '<div class="result-axis"><span>0</span><span>50</span><span>100</span></div>'
    cards = [
        card('The posting sample', 'data_preparation.html', 'Direct and adjacent career paths.',
             cohort, 'Explore the sample'),
        card('Most-mentioned skills', 'skill_gap_analysis.html#current-reviewed-skill-benchmark',
             f'{covered} of {direct} direct records have skill labels.', skill_plot, 'Explore market skills'),
        card('Team learning priorities', 'skill_gap_analysis.html#team-proficiency-and-market-weighted-gaps',
             'Top three weighted gaps under both skill benchmarks.', gap_plot, 'Compare skill gaps'),
        card('Top career paths', 'career_scorecard.html',
             'Default Combined score · out of 100.', scores, 'Explore the scorecard'),
    ]
    return '<section class="result-grid" aria-label="Research highlights">' + ''.join(cards) + '</section>'
