"""Refresh the public homepage charts and interactive evidence from the restored outputs."""
import csv
import json
import re
from pathlib import Path

import home_result_charts
import refresh_site_tables

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / 'outputs' / name).open(newline='', encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))


def replace_payload(path, variable, payload):
    page = ROOT / path
    pattern = rf'(const {variable}\s*=\s*).*?(;\n)'
    source, replacements = re.subn(pattern, lambda m: m[1] + json.dumps(payload) + m[2],
                                   page.read_text(), count=1, flags=re.S)
    if replacements != 1:
        raise ValueError(f'Missing {variable} in {path}')
    page.write_text(source)


def main():
    refresh_site_tables.main()
    coverage = json.loads((ROOT / 'outputs/step28_expanded_summary.json').read_text())['coverage']
    scores = rows('step31_mcda_scorecard.csv')
    ranked = sorted((r for r in scores if r['view'] == 'Combined' and r['status'] == 'eligible'),
                    key=lambda r: float(r['default_score']), reverse=True)
    chart = home_result_charts.render(coverage, rows('step28_expanded_competency_benchmark.csv'),
                                      rows('m03_team/core_pathway_sensitivity.csv'), ranked)
    (ROOT / '_includes/home_result_charts.html').write_text(chart + '\n')
    labels = {'Direct': ('Direct pathway', 'Product/Growth, Business Data/BI and Experimentation form the direct pathway.'),
              'Adjacent': ('Adjacent comparisons', 'Related analytics tracks offer comparisons.'),
              'Combined': ('Expanded sample', 'The expanded sample combines direct and adjacent posting records.')}
    samples = {}
    for view, (label, insight) in labels.items():
        c = coverage[view]
        samples[view.lower()] = dict(name=label, insight=insight, n=c['n'], skills=c['skills'],
                                     salary=c['salary_reconciled'], mode=c['known_arrangement'])
    replace_payload('assets/home-interactions.html', 'samples', samples)
    dims = json.loads((ROOT / 'outputs/step31_mcda_summary.json').read_text())['dimensions']
    payload = [dict(view=r['view'], family=r['family'], records=int(r['records']), status=r['status'],
                    values=[float(r[key]) if r[key] else None for key in dims]) for r in scores]
    replace_payload('career_scorecard.qmd', 'data', payload)


if __name__ == '__main__':
    main()
