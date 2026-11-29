from pathlib import Path
import json,copy,uuid,hashlib,csv
R=Path('.'); N=R/'notebooks'
old={p.stem:p for p in N.rglob('*.ipynb')}
assert len(old)==48
specs=[
('01_Employer_Research','Industry and employer research','Validate the ten historical directory names against Jobs_2026; reconcile source classifications. The external shortlist is discovery evidence, not the 2026 hiring leaders.',
 ['step05_employer_lookup','step05_unmatched_name_audit','step05_naics_discrepancy_audit'],
 'employer'),
('02_Data_Preparation','Data preparation and source quality','Inspect source schema, enforce the strict Full-time policy, apply reviewed role boundaries and reconcile stored source evidence. Create the private 91-record panel.',
 ['step16_parquet_sample_audit','step22_1_full_time_coverage','step22_2_full_time_cohort','step22_3_full_time_primary_data_qa','step23_fulltime_source_qa','step25_source_evidence_audit','step26_market_baseline'],
 'preparation'),
('03_Market_Baseline','Expanded market baseline and quality audit','Analyze the 91-record panel, reconcile salary, audit source evidence and experience, and distinguish posting records from canonical links. Direct roles are the core, adjacent roles comparisons.',
 ['step28_expanded_scope','step29_expanded_source_qa'],
 'market'),
('04_Market_Skills','Market skill demand and sensitivity','Compare the 11 learning competencies across combined and alternative sample views. Tableau is included within BI; extracted labels do not establish required proficiency.',
 ['step29_expanded_skill_sensitivity'],
 'skills'),
('05_Team_Skill_Gap','Team skill-gap analysis','Use only actual consented 1–5 self-assessments. Target 3 is a proposed educational convention. Private results are not published. The team ratings are currently pending.',
 ['step27_team_skill_gap'],
 'team'),
('06_Final_Analytics','Final Option C — graduate-first career evaluation','Calculate the six-criterion 50/30/20 market scorecard, compare skill-profile overlap, evaluate sensitivity and interpret the results. This is not a hiring probability or personal-fit score.',
 ['step31_graduate_mcda','step33_final_option_c'],
 'final')]
def md(s):return dict(cell_type='markdown',id=uuid.uuid4().hex[:8],metadata={},source=s.splitlines(True))
def code(s):return dict(cell_type='code',id=uuid.uuid4().hex[:8],metadata={},source=s.splitlines(True),execution_count=None,outputs=[])
summary={
'employer':"""import json
m=json.loads((PROJECT_ROOT/'outputs/step05_employer_match_metadata.json').read_text(encoding='utf8'))
print('Source records:', m['source_rows_seen'])
print('Matched employer names:', m['matching_employers'])
print('Unmatched employer names:', len(m['unmatched_employers']))
assert m['source_rows_seen']==815193 and m['matching_employers']==7
""",
'preparation':"""import json
m=json.loads((PROJECT_ROOT/'outputs/step22_1_full_time_cleaning_metadata.json').read_text(encoding='utf8'))
for k in ['industry_naics_513210_source_records','industry_not_duplicate_flagged_records','full_time_eligible_source_records']:
    print(k, m[k])
assert m['full_time_eligible_source_records']==1980
import csv
with (PROJECT_ROOT/'data/interim/career_market_panel.csv').open(encoding='utf-8-sig') as f:
    n=sum(1 for _ in csv.DictReader(f))
assert n==91
print('Private analytical panel:',n,'records (rows not displayed)')
""",
'market':"""import json
from IPython.display import display, SVG
m=json.loads((PROJECT_ROOT/'outputs/step29_expanded_qa_summary.json').read_text(encoding='utf8'))
for k,v in m['cohorts'].items():
    print(k, 'records:',v['n'], '| known experience:',v['manual_years_n'], '| skills:',v['skill_covered'])
for fig in ['expanded_scope/families','expanded_scope/salary','expanded_qa/reviewed_experience','expanded_scope/arrangement','expanded_scope/locations']:
    display(SVG(filename=str(PROJECT_ROOT/'figures'/ (fig+'.svg'))))
""",
'skills':"""import csv
from IPython.display import display, Markdown, SVG
with (PROJECT_ROOT/'outputs/step29_expanded_skill_sensitivity.csv').open(encoding='utf8') as f:
    b=list(csv.DictReader(f))
table=['| Competency | Combined | Latest link | Excluding two employers |','|---|---:|---:|---:|']
for x in b:
    table.append('| '+x['competency']+' | '+x['combined_count']+'/'+x['combined_covered_n']+' | '+x['latest_link_count']+'/'+x['latest_link_covered_n']+' | '+x['excluding_two_count']+'/'+x['excluding_two_covered_n']+' |')
display(Markdown('\n'.join(table)))
display(SVG(filename=str(PROJECT_ROOT/'figures/expanded_qa/skill_sensitivity.svg')))
""",
'team':"""print('PENDING: actual consented self-assessments are not included in the public notebook.')
print('Run the private assessment workflow only after receiving and validating actual ratings.')
""",
'final':"""import csv
from IPython.display import display, Markdown, SVG
with (PROJECT_ROOT/'outputs/step31_mcda_scorecard.csv').open(encoding='utf8') as f:
    b=[x for x in csv.DictReader(f) if x['view']=='Combined']
rank=sorted(b,key=lambda x:(not x['default_score'],-float(x['default_score'] or 0)))
table=['| Career segment | Records | Score |','|---|---:|---:|']
for x in rank:
    score=f"{float(x['default_score']):.1f}" if x['default_score'] else 'Not scored'
    table.append('| '+x['family']+' | '+x['records']+' | '+score+' |')
display(Markdown('\n'.join(table)))
for fig in ['scorecard','skill_similarity','missingness']:
    display(SVG(filename=str(PROJECT_ROOT/'figures/graduate_mcda'/(fig+'.svg'))))
"""}
# Preserve the original code, only update bootstrap virtual file names. Each source block
# uses the same top-level notebook namespace and resets original argparse settings.
manifest=[]
for file,title,intro,stems,key in specs:
 cells=[md('# '+title+'\n\n**AD688 Group 1 | NAICS 513210 | Product & Data Analytics**\n\n'+intro+'\n\n## Run instructions\nUse the authorized EC2 Python kernel. Run notebooks 01–04, then 06; 05 requires actual consented ratings and can remain pending. Raw source data and private panels stay on EC2. The final result cell displays only reviewed aggregate evidence.')]
 for j,stem in enumerate(stems,1):
  n=json.loads(old[stem].read_text(encoding='utf8'))
  cells.append(md(f'## {j}. {n["cells"][0]["source"][0].strip().lstrip("# ")}\n\nResearch implementation: {stem}. The following cells retain the reviewed computation and its dependencies.'))
  for c in n['cells'][1:]:
   if c['cell_type']=='markdown' and ''.join(c['source']).startswith(('## Interpretation and reproducibility','## Execution record')):continue
   c=copy.deepcopy(c);c['id']=uuid.uuid4().hex[:8]
   if c['cell_type']=='code':
    c['execution_count']=None;c['outputs']=[]
    # Preserve script-relative path calculation and known runtime dependencies.
    s=''.join(c['source'])
    if key=='team' and 'if __name__' in s:
     s=s.replace("if __name__=='__main__':main()","RUN_PRIVATE_ASSESSMENT = False\nif RUN_PRIVATE_ASSESSMENT:\n    main()\nelse:\n    print('PENDING: enable only in an authorized private session with real ratings.')")
    c['source']=s.splitlines(True);compile(s,file,'exec')
   cells.append(c)
  # Recreate the small script namespace when a prior phase uses a top-level name
  # also used by later phases. Bootstrap in each source already resets argv and paths.
 cells.extend([md('## Review public-safe results\n\nOnly aggregate counts, summary scores and figures are displayed here. No raw records or personal data.'),code(summary[key]),
 md('## Interpretation\n\n'+{
 'employer':'Seven of ten historical directory names matched, but the match list is not the industry sample. Use exact source-coded NAICS for the next stage.',
 'preparation':'The strict industry pool contains 1,980 records; the 91-record career panel contains 28 core and 63 adjacent comparison records. Missing fields remain missing.',
 'market':'Salary and experience results are conditional on observed evidence. The source snapshot is concentrated in two employers and does not measure current vacancies.',
 'skills':'SQL and Python are prominent across the core pathway. Specialist skill counts are sensitive to employer mix. Compare actual self-ratings separately.',
 'team':'No personal learning priorities can be inferred until the team supplies real ratings. Keep individual scores private.',
 'final':'Product/Growth leads the default scorecard, but only two of its 21 records meet the short-experience/title screen. The employer-exclusion view has only one scoreable segment. Unscored careers are not assigned zero.'}[key])])
 nb=dict(cells=cells,metadata={'kernelspec':{'display_name':'Python 3 (AD688)','language':'python','name':'python3'},'language_info':{'name':'python','version':'3.12'},'ad688':{'source_steps':stems,'execution_state':'pending','safe_output_cell':len(cells)-2}},nbformat=4,nbformat_minor=5)
 p=N/(file+'.ipynb');p.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
 manifest.append(dict(notebook=p.as_posix(),source_steps='; '.join(stems),code_cells=sum(c['cell_type']=='code' for c in cells),execution_state='pending'))
with (R/'outputs/step35_main_notebook_inventory.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(manifest[0]));w.writeheader();w.writerows(manifest)
print([(x['notebook'],x['code_cells']) for x in manifest])
