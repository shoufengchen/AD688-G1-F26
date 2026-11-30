#!/usr/bin/env python3
"""Render website evidence from reviewed public outputs; never read private panels."""
import csv,json,re,math
from pathlib import Path
from html import escape
import home_result_charts
import refresh_site_tables
R=Path(__file__).resolve().parents[1]
def js(name):return json.loads((R/name).read_text())
def rows(name):
 with (R/name).open(newline='',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def put(name,s):
 if name.endswith('.qmd'):
  s=re.sub(r'\]\((outputs/[^)]+)\)',r'](https://github.com/shoufengchen/AD688-G1-F26/blob/main/\1)',s)
 (R/name).write_text(s.rstrip()+'\n')
def inc(name,s):put('_includes/'+name,s)
def table(headers,data):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,row))+' |' for row in data])
def num(x,d=1):return f'{float(x):.{d}f}' if x not in ('',None) else '—'
def short(x):return x.split(': ',1)[-1]
def main():
 m=js('outputs/reviewed_cohort_manifest.json');s=js('outputs/step28_expanded_summary.json');q=js('outputs/step29_expanded_qa_summary.json');mc=js('outputs/step31_mcda_summary.json')
 cv=s['coverage'];n=m['retained_records'];direct=m['direct_records'];adj=m['adjacent_records'];links=s['link_groups'];skills=cv['Combined']['skills'];pay=s['salary_stats'];sc=rows('outputs/step31_mcda_scorecard.csv');dims=mc['dimensions'];weights=mc['weights']['Default 50-30-20']
 assert n==direct+adj==cv['Combined']['n'] and direct==cv['Direct']['n'] and adj==cv['Adjacent']['n']
 assert m['legacy_records']-m['excluded_records']==n and links==q['duplicate_audit']['canonical_links']
 combined=[r for r in sc if r['view']=='Combined'];eligible=sorted([r for r in combined if r['status']=='eligible'],key=lambda r:-float(r['default_score']))
 for r in sc:
  if r['status']=='eligible':
   assert all(r[d]!='' for d in dims)
   assert math.isclose(sum(float(r[d])*weights[d] for d in dims),float(r['default_score']),abs_tol=2e-6)
  if r['accessibility']!='':assert math.isclose(float(r['accessibility']),100*int(r['short_nonadvanced_n'])/int(r['records']),abs_tol=1e-6)
  if r['opportunity']!='':assert math.isclose(float(r['opportunity']),100*int(r['canonical_links'])/mc['reference_max_links'],abs_tol=1e-6)
 refresh_site_tables.main()
 scope=f'The current main sample is **{n} reviewed posting records: {direct} direct and {adj} adjacent**. It is an AI-assisted reviewed subset of the historical {m["legacy_records"]}-record title/duty screen, not a complete industry population. Review excluded {m["excluded_records"]} historical records and promoted {m["promoted_records"]} retained records to direct roles. Four sampled additional adjacent candidates remain pending and are not included. Exact source-coded NAICS 513210 and strict Full-time filters are unchanged. Records and canonical links are not verified independent vacancies.'
 inc('reviewed_scope.qmd',scope)
 # Homepage: preserve the existing template; generate only its evidence-bearing sections.
 snapshot=f'''<section class="snapshot-section" aria-labelledby="snapshot-heading">
<div class="section-topline"><h2 id="snapshot-heading">The reviewed research snapshot</h2><p>Jobs_2026 V3 · Source-coded NAICS 513210<br>Strict Full-time · Reviewed legacy subset</p></div>
<div class="snapshot-metrics"><div><span class="metric-number">{n}</span><h3>Reviewed records</h3><p>The current main analytical sample.</p></div><div><span class="metric-number">{direct}</span><h3>Direct pathway records</h3><p>Our Product & Data Analytics focus.</p></div><div><span class="metric-number">{adj}</span><h3>Adjacent comparisons</h3><p>Related tracks, interpreted separately.</p></div></div>
<p class="snapshot-note">Historical screen: {m['legacy_records']} records; {m['excluded_records']} excluded after review, {m['promoted_records']} retained records promoted to direct. Current sensitivity: {links} canonical links. Four additional sampled candidates remain pending. These are not verified independent vacancies.</p><a class="text-link" href="data_preparation.html">See how the sample was reviewed</a></section>'''
 inc('reviewed_home_snapshot.html',snapshot)
 c=cv['Direct'];fields=[('skills','Extracted skills','skills'),('salary','Reconciled annual USD pay','salary_reconciled'),('mode','Known work arrangement','known_arrangement')]
 panel='<div id="coverage-result" aria-live="polite" aria-atomic="true"><h3 id="coverage-title">Direct pathway · '+str(direct)+' records</h3>'
 for field,label,key in fields:panel+=f'<div class="coverage-row"><div><span>{label}</span><strong id="{field}-value">{c[key]} / {direct}</strong></div><div class="coverage-track"><span id="{field}-bar" style="width:{100*c[key]/direct:.2f}%"></span></div></div>'
 panel+='<p id="coverage-insight">Product/Growth, Business Data/BI and Experimentation form the direct pathway.</p></div>'
 inc('reviewed_home_coverage.html',panel)
 counts={key:sum(r['status']=='eligible' for r in sc if r['view']==key) for key in mc['views']}
 excl=s['salary_excluding_roblox_strava'];concentrated=s['employers']['Roblox']+s['employers']['Strava']
 inc('reviewed_home_limits.html',f'''<div class="limits-grid"><article><h3>Concentration matters.</h3><p>Roblox and Strava account for {concentrated} of {n} reviewed records. Removing them leaves {mc['views']['Exclude Roblox and Strava']} records and only {counts['Exclude Roblox and Strava']} scoreable segment; no comparative ranking is supported.</p></article><article><h3>Pay needs context.</h3><p>The advertised midpoint median is ${pay['Combined']['median']:,.0f} across {pay['Combined']['n']} eligible records; excluding those employers gives ${excl['median']:,.0f} across {excl['n']}. Neither is graduate starting pay.</p></article><article><h3>Self-ratings need context.</h3><p>All 33 ratings from three members are confirmed and approved for pseudonymous publication. Skill gaps guide learning; they do not establish hiring readiness.</p></article></div>''')
 samples={}
 for key,source,name in [('direct','Direct','Direct pathway'),('adjacent','Adjacent','Adjacent comparisons'),('combined','Combined','Reviewed sample')]:
  c=cv[source];samples[key]={'name':name,'n':c['n'],'skills':c['skills'],'salary':c['salary_reconciled'],'mode':c['known_arrangement'],'insight':{'direct':'Product/Growth, Business Data/BI and Experimentation form the direct pathway.','adjacent':'Related analytics tracks offer comparisons; they are not all direct product analytics roles.','combined':'The reviewed descriptive view combines distinct direct and adjacent strata. Historical 91-record screening counts are not current denominators.'}[key]}
 home_js = """<script>
(() => {
  const samples = __SAMPLES__;
  const buttons = document.querySelectorAll('[data-cohort]');
  buttons.forEach(button => button.addEventListener('click', () => {
    const sample = samples[button.dataset.cohort];
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    document.getElementById('coverage-title').textContent = `${sample.name} · ${sample.n} records`;
    for (const field of ['skills', 'salary', 'mode']) {
      document.getElementById(`${field}-value`).textContent = `${sample[field]} / ${sample.n}`;
      document.getElementById(`${field}-bar`).style.width = `${100 * sample[field] / sample.n}%`;
    }
    document.getElementById('coverage-insight').textContent = sample.insight;
  }));
})();
</script>"""
 put('assets/home-interactions.html',home_js.replace('__SAMPLES__',json.dumps(samples,ensure_ascii=False)))
 # Shared audit and market tables.
 views=['Combined','Direct','Adjacent','Latest link'];co=q['cohorts']
 exp=table(['Stated years / lower bound']+[f'{v} ({cv[v]["n"]})' for v in views],[[year]+[co[v]['reviewed_experience'].get(year,0) for v in views] for year in ['1','2','3','4','5','6','7','8','10','Unknown']])
 coverage_keys=[('Nonempty skill labels','skills'),('Raw location labels','city_labels'),('Known work arrangement','known_arrangement'),('Positive structured experience','positive_structured_years'),('Reviewed numeric experience statements','manual_experience_reviewed'),('Reconciled annual USD salary','salary_reconciled'),('Separated minimum education','required_education_min'),('Normalized state','v3_state')]
 coverage=table(['Field / evidence']+[f'{v} ({cv[v]["n"]})' for v in views],[[label]+[cv[v][key] for v in views] for label,key in coverage_keys])
 salary=table(['View','Salary n','Median USD','Mean USD'],[[v,pay[v]['n'],f"{pay[v]['median']:,.0f}",f"{pay[v]['mean']:,.2f}"] for v in views]+[['Exclude Roblox and Strava',excl['n'],f"{excl['median']:,.0f}",f"{excl['mean']:,.2f}"]])
 inc('reviewed_market.qmd',f'''{{{{< include _includes/reviewed_scope.qmd >}}}}

## Career segments and employer concentration

{table(['Career segment','Reviewed records'],sorted(s['families'].items(),key=lambda r:-r[1]))}

![](figures/expanded_scope/families.svg){{fig-alt="Reviewed career segment record counts"}}

![](figures/expanded_scope/employers.svg){{fig-alt="Employer labels in the reviewed cohort"}}

There are {len(s['employers'])} employer-name labels; aliases are not consolidated. Roblox ({s['employers']['Roblox']}) and Strava ({s['employers']['Strava']}) account for {concentrated}/{n} records. Adjacent families are comparisons, not proof of direct Product Analytics duties.

## Salary evidence and sensitivity

{salary}

![](figures/expanded_scope/salary.svg){{fig-alt="Reviewed annual USD advertised salary distribution"}}

Salary evidence reconciles to stored text, not live employers or equivalent base/total compensation definitions. {pay['Combined']['n']} records qualify; {n-pay['Combined']['n']} remain excluded without imputation. {q['cohorts']['Combined']['salary_source_status']['stored_body_text_match']} match BODY and {q['cohorts']['Combined']['salary_source_status']['stored_salary_field_match']} match structured SALARIES text. Employer exclusion substantially changes the pay distribution. These are all-career advertised midpoints, not graduate starting salaries.

## Work arrangement and location

![](figures/expanded_scope/arrangement.svg){{fig-alt="Reviewed work arrangements with unknown retained"}}

{s['arrangement']['On-site']} onsite, {s['arrangement']['Hybrid']} hybrid, {s['arrangement']['Remote']} remote and {s['arrangement']['Unknown']} unknown. Unknown is not imputed to onsite.

![](figures/expanded_scope/locations.svg){{fig-alt="Raw reviewed location mentions"}}

{cv['Combined']['city_labels']} usable raw location labels and {s['city_missing']} missing labels; labels may be compound or regional and are not verified cities/states. No state map or regional wage comparison is supported.

## Experience and seniority

{exp}

![](figures/expanded_qa/reviewed_experience.svg){{fig-alt="Reviewed stated years, including unknown"}}

{co['Combined']['manual_years_n']} records have numeric statements, including preferred, domain-specific and degree-conditional routes. These are not uniform minimum entry requirements. Structured fields supply only {cv['Combined']['positive_structured_years']} positive values. Unknown experience is not zero. The strict accessibility score uses ordinary-route required short experience and a nonadvanced title, divided by all segment records; it does not measure hiring eligibility.

![](figures/expanded_qa/seniority.svg){{fig-alt="Advanced title-marker coverage"}}

{co['Combined']['seniority']['advanced_title']} advanced title markers; {co['Combined']['seniority']['not_determined_by_title']} titles do not establish seniority.

![](figures/expanded_qa/months.svg){{fig-alt="Observed posting months in the reviewed snapshot"}}

The snapshot's monthly counts are descriptive source coverage, not seasonal demand.

## Coverage {{#coverage}}

{coverage}

Current outputs: [Reviewed manifest](outputs/reviewed_cohort_manifest.json), [baseline summary](outputs/step28_expanded_summary.json), [source QA](outputs/step29_expanded_qa_summary.json). Historical Step 26 and original 91-record selection audits are not the current main sample.
''')
 audit=table(['Quality check','Reviewed result'],[[k.replace('_',' '),v] for k,v in q['duplicate_audit'].items()])
 salqa=table(['Salary sensitivity','Eligible n','Median USD','Mean USD'],[[k.replace('_',' '),v['n'],f"{v['median']:,.2f}",f"{v['mean']:,.2f}"] for k,v in q['salary_sensitivity'].items()])
 inc('reviewed_data_audit.qmd',f'''## Current reviewed source quality audit

{{{{< include _includes/reviewed_scope.qmd >}}}}

The underlying industry screen retained 1,980 strict Full-time records; it is not the occupational sample. The original 91-record screen is historical. Review reconciles retained and excluded decisions at record level; the pending four additional candidates are excluded from this version.

{audit}

Exact signatures normalize employer, title and description. Reused links and repeated descriptions are flagged, not automatically deleted. One missing URL remains in the posting analysis only. Latest-link results select one record per canonical URL; links are not verified vacancies.

### Experience and salary-source coverage

{exp}

{co['Combined']['manual_years_n']} numeric statements include conditional/preferred/domain context; {co['Combined']['reviewed_years_ge3']} state at least three years or a lower bound of three. {co['Combined']['reviewed_experience']['Unknown']} unknown statements and {co['Combined']['structured_experience']['zero_unverified']} unverified zeros do not establish entry eligibility. Required education remains unseparated.

{salqa}

Reconciliation verifies consistency with saved text, not live vacancy status or compensation comparability. Two rotational programs and one general application remain flagged special listing types.

### Reproducible public evidence

- [Reviewed cohort manifest](outputs/reviewed_cohort_manifest.json)
- [Posting QA flags](outputs/step29_all_posting_qa.csv)
- [Canonical-link audit](outputs/step29_all_link_audit.csv)
- [Source QA summary](outputs/step29_expanded_qa_summary.json)
- [Executed notebook consistency checks](outputs/03_06_consistency_execution_qa.json)

Private job descriptions, source identifiers and the EC2 analytical panel are not published. Public aggregate results and audited code provide the evidence here.
''')
 # Skills: current denominators, exact competency rows and concentration views.
 bench=rows('outputs/step28_expanded_competency_benchmark.csv');sk=table(['Competency',f'Combined ({skills} covered)',f'Direct ({cv["Direct"]["skills"]} covered)',f'Adjacent ({cv["Adjacent"]["skills"]} covered)',f'Latest link ({cv["Latest link"]["skills"]} covered)'],[[r['competency']]+[r[k] for k in ['combined_count','direct_count','adjacent_count','latest_link_count']] for r in bench])
 sense=rows('outputs/step29_expanded_skill_sensitivity.csv')
 inc('reviewed_skills.qmd',f'''{{{{< include _includes/reviewed_scope.qmd >}}}}

**{skills}/{n} records ({100*skills/n:.1f}%) have extracted skill labels**; {cv['Latest link']['skills']}/{links} latest-link units are covered. Each competency contributes at most once per record; missing lists are not negative evidence. The direct stratum is the target-pathway reference; adjacent roles provide comparisons.

![](figures/expanded_scope/skills.svg){{fig-alt="Reviewed competency counts by stratum"}}

{sk}

SQL (41/{skills}), data science (39/{skills}), Python (36/{skills}) and data engineering (32/{skills}) lead the combined benchmark. Their combined counts are unchanged by review, but their denominators and direct/adjacent allocation have changed. Counts are overlapping learning signals, not market shares.

## Employer and link sensitivity

![](figures/expanded_qa/skill_sensitivity.svg){{fig-alt="Reviewed skill sensitivity to links and concentrated employers"}}

{table(['Competency','Combined count / covered','Latest-link count / covered','Exclude two employers count / covered'],[[r['competency'],r['combined_count']+'/'+r['combined_covered_n'],r['latest_link_count']+'/'+r['latest_link_covered_n'],r['excluding_two_count']+'/'+r['excluding_two_covered_n']] for r in sense])}

Excluding Roblox and Strava leaves {mc['views']['Exclude Roblox and Strava']} records, {sense[0]['excluding_two_covered_n']} with labels. Specialist signals remain employer-sensitive. Missing labels are not evidence that a skill is unnecessary.
''')
 # Exact scorecard tables and browser payload from the same public source.
 ordered=eligible+[r for r in combined if r['status']!='eligible']
 inc('reviewed_score_table.qmd',table(['Career segment','n','A','O','D','T','S','F','Score'],[[short(r['family']),r['records']]+[num(r[d]) for d in dims]+[num(r['default_score'])] for r in ordered]))
 inc('reviewed_score_coverage.qmd',table(['Segment','Years n','Strict short n','Links','Employer labels','Skills n','Pay n','Mode n'],[[short(r['family'])]+[r[k] for k in ['experience_n','short_nonadvanced_n','canonical_links','employer_labels','skill_covered_n','salary_n','mode_n']] for r in ordered]))
 contributions=rows('outputs/step33_score_contributions.csv');cd={r['family']:r for r in contributions}
 inc('m05_score_results.qmd',table(['Career segment','Records','Employment /50','Development /30','Benefits /20','Total /100'],[[short(r['family']),r['records']]+[num(cd[r['family']][k]) for k in ['employment_points','development_points','benefit_points','default_score']] for r in ordered])+f'''\n\nProduct/Growth leads at {num(eligible[0]['default_score'])}, followed by Data Science/Platform ({num(eligible[1]['default_score'])}) and Research ({num(eligible[2]['default_score'])}). Product/Growth contains 24 records and only one strict short-experience/nonadvanced-title candidate. Its employment contribution is {num(cd['Direct: Product / Growth']['employment_points'])}, of which {num(cd['Direct: Product / Growth']['accessibility_weighted_points'])} comes from accessibility and 15.0 from links. A high composite does not imply easy entry. Business Data/BI now has sufficient evidence for a score ({num(next(r for r in combined if r['family']=='Direct: Business Data / BI')['default_score'])}); People/Workforce, Risk/Compliance and Experimentation remain unscored. Partial group contributions are not substitute composite scores.\n''')
 payload=[{'view':r['view'],'family':r['family'],'records':int(r['records']),'status':r['status'],'values':[float(r[d]) if r[d]!='' else None for d in dims]} for r in sc]
 interactive=(R/'_includes/reviewed_score_explorer.qmd').read_text()
 interactive=re.sub(r'const data=.*?;\nconst defaults=',lambda _: 'const data='+json.dumps(payload)+';\nconst defaults=',interactive,flags=re.S)
 interactive=interactive.replace("+'%':'?'", "+'%':'—'")
 inc('reviewed_score_explorer.qmd',interactive)
 scenario_rows=rows('outputs/step31_mcda_sensitivity.csv');scenario_views=[]
 for view in mc['views']:
  ranked=sorted([r for r in scenario_rows if r['view']==view and r['scenario']=='Default 50-30-20'],key=lambda r:int(r['rank']))
  scenario_views.append([view,mc['views'][view],counts[view]]+[short(ranked[i]['family'])+' ('+num(ranked[i]['score'])+')' if i<len(ranked) else '—' for i in range(3)])
 inc('reviewed_score_views.qmd',table(['View','Records / link units','Scoreable segments','First','Second','Third'],scenario_views))
 inc('reviewed_weight_scenarios.qmd',table(['Scenario','A','O','D','T','S','F'],[[name]+[f'{100*w[d]:.0f}%' for d in dims] for name,w in mc['weights'].items()]))
 robustness=rows('outputs/step33_rank_robustness.csv')
 inc('m05_evaluation.qmd','The executed notebook QA reports 19 regression tests passed and zero Python errors in notebooks 03–06. This supports reproducibility of the reviewed pipeline, not predictive hiring accuracy. Pair-order agreement in the current output is **within each sample view**, comparing a scenario with that view’s default; it is not combined-versus-link agreement.\n\n'+table(['View','Scenario','Scoreable','Common with view default','Comparable pairs','Agreement'],[[r['view'],r['scenario'],r['scoreable'],r['common_with_default'],r['comparable_pairs'],f"{100*float(r['pair_order_agreement']):.1f}%" if r['pair_order_agreement'] else 'Not defined'] for r in robustness])+f'''\n\nProduct/Growth leads all tested combined and latest-link scenarios. The combined view has {counts['Combined']} scoreable segments and the latest-link view {counts['Latest link']}; their populations are not interchangeable. Employer exclusion leaves {counts['Exclude Roblox and Strava']} scoreable segment, so no meaningful pair-order comparison exists. Missingness bounds vary only unknown experience and work mode, holding all other inputs fixed; they are not confidence intervals.\n''')
 inc('m05_data_scope.qmd',scope)
 inc('m05_arrangement.qmd',f"The reviewed sample contains {s['arrangement']['On-site']} onsite, {s['arrangement']['Hybrid']} hybrid, {s['arrangement']['Remote']} remote and {s['arrangement']['Unknown']} unknown work arrangements. Unknown is not imputed to onsite.")
 inc('m05_location.qmd',f"Raw location labels are usable in {cv['Combined']['city_labels']} of {n} reviewed records; {s['city_missing']} are missing. Labels may be regional or compound, not verified states/cities. No state map or regional pay comparison is supported.")
 inc('m05_option_c_logic.qmd',f"Option C ranks career segments rather than predicting hiring outcomes. The reviewed sample has {n} records ({direct} direct, {adj} adjacent); the historical 91-record screen is not the main denominator. Six criteria use employment signals (50%), competency overlap as a development proxy (30%), and benefits (20%). Accessibility is a strict ordinary-route short-required-experience/nonadvanced-title signal divided by all segment records; canonical links measure observed advertisements, not vacancies. No personal skill fit enters the market score.")
 inc('m05_scorecard_criteria.qmd',table(['Goal','Criterion','Weight','Formula'],[['Employment','A: Accessibility','25%','100 × strict short required-experience (1–2 years), nonadvanced-title records / all segment records'],['Employment','O: Observed opportunities','15%',f"100 × canonical links / {mc['reference_max_links']} (fixed full-panel maximum)"],['Employment','D: Employer diversity','10%','100 × (1 − employer-label HHI)'],['Development proxy','T: Skill transferability','30%','100 × mean cosine similarity to other eligible fixed full-panel competency profiles'],['Benefits','S: Compensation','15%','clip(100 × (median reconciled annual USD midpoint − 100,000) / 200,000, 0, 100)'],['Benefits','F: Work flexibility','5%','100 × (remote + hybrid) / known work arrangements']]))
 # Data-derived recommendation evidence; keep action plans separate from the market score.
 inc('reviewed_recommendation_evidence.qmd',table(['Career segment','Records','Strict short signals','Pay n','Default score','Interpretation'],[[short(r['family']),r['records'],r['short_nonadvanced_n'],r['salary_n'],num(r['default_score']), 'Target pathway; verify each actual qualification.' if r['family'].startswith('Direct:') else 'Adjacent comparison; verify domain-specific duties.'] for r in ordered]))
 # Reconcile all public member priorities against current per-member core sensitivity.
 ir=rows('outputs/m03_team/individual_core_sensitivity.csv');member_rows=[]
 for member in sorted({r['member_id'] for r in ir}):
  rr=[r for r in ir if r['member_id']==member]
  def top(field):return '; '.join(short(r['competency']) for r in sorted(rr,key=lambda r:-float(r[field]))[:3])
  member_rows.append([member,top('combined_weighted_gap'),top('core_weighted_gap')])
 inc('m05_member_priorities.qmd',table(['Member','Combined top 3','Core top 3'],member_rows))
 inc('m05_skill_interpretation.qmd',f"All three members submitted 11 ratings on the 1–5 scale; all 33 are confirmed unchanged and approved for pseudonymous publication. Original forms and personal notes remain private. Target 3 is a proposed intermediate learning convention, not a measured employer threshold. Positive gap = max(0, 3 − rating), averaged before weighting so stronger ratings do not cancel a teammate’s gap.\n\nThe reviewed combined benchmark uses {n} postings, {skills} with labels; the direct benchmark uses {direct} postings, {cv['Direct']['skills']} with labels. Weights divide each competency’s count by the sum across the 11 scored competencies, not by posting counts. Tableau remains inside BI. The same self-ratings are used in both views.\n\nSQL, data engineering and machine learning remain the three largest team priorities under both market weight sets. Product analytics moves above Python in the direct view. These results are scope sensitivity, not independent validation or hiring probability. See the tables below for exact current gaps and weights.")
 # Short public scope/weight explanation with exact learning counts.
 teamrows=rows('outputs/m03_team/core_pathway_sensitivity.csv');inc('reviewed_team_weights.qmd',table(['Skill',f'Combined mentions / {skills}',f'Direct mentions / {cv["Direct"]["skills"]}','Combined weight','Direct weight'],[[r['competency'],r['combined_mentions'],r['core_mentions'],f"{100*float(r['combined_weight']):.1f}%",f"{100*float(r['core_weight']):.1f}%"] for r in teamrows]))
 inc('reviewed_home_charts.html',home_result_charts.render(cv,bench,teamrows,eligible))
 print(f'Reviewed website evidence refreshed: {n} records, {direct}/{adj} strata, {skills} skills, {links} links; {counts} scoreable segments.')
if __name__=='__main__':main()
