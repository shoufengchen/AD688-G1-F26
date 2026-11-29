#!/usr/bin/env python3
"""Step 28: expanded direct + adjacent career scope; retain original strata."""
from pathlib import Path
from collections import Counter,defaultdict
from statistics import median,mean
import csv,json,re,math
import pyarrow.dataset as ds
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];O=R/'outputs';P=R/'data/interim';F=R/'figures/expanded_scope';F.mkdir(parents=True,exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
    with p.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
rows=read(P/'career_market_panel.csv')
assert len(rows)==91 and len({r['source_id'] for r in rows})==91
assert Counter(r['cohort'] for r in rows)=={'Primary':28,'Adjacent':63}
ids={r['source_id'] for r in rows}
fields=['ID','BODY','SALARIES','SALARY_EXTRACTION_EVIDENCE','NORMALIZED_SALARY','NORMALIZED_SALARY_FROM','NORMALIZED_SALARY_TO','MIN_YEARS_EXPERIENCE']
files=sorted((Path.home()/'Jobs_2026').glob('jobs_2026_part_*.parquet'));assert len(files)==20
d=ds.dataset([str(f) for f in files],format='parquet')
sources={}
for batch in d.scanner(columns=fields,filter=ds.field('V3_EMPLOYER_NAICS_CODE')=='513210',batch_size=1024).to_batches():
    for r in batch.to_pylist():
        if str(r['ID']) in ids:sources[str(r['ID'])]=r
assert set(sources)==ids
def norm(x):return re.sub(r'\s+',' ',str(x or '')).strip().casefold()
def reconcile(s):
    target=tuple(s[k] for k in ('NORMALIZED_SALARY','NORMALIZED_SALARY_FROM','NORMALIZED_SALARY_TO'))
    try:e=json.loads(s['SALARY_EXTRACTION_EVIDENCE'])
    except (ValueError,TypeError):return 'source_text_not_reconciled'
    hits=set()
    for v in (e or {}).get('options',[]):
        if tuple(v.get(k) for k in ('normalized_salary','normalized_salary_min','normalized_salary_max'))!=target:continue
        if v.get('currency')!='USD' or v.get('frequency')!='year' or v.get('normalization_status')!='annual_unchanged' or v.get('review_flags'):continue
        snippet=norm(v.get('evidence'));nums=[float(t.replace(',','')) for t in re.findall(r'\d[\d,]*(?:\.\d+)?',snippet)]
        if not snippet or not all(t in nums for t in target[1:]):continue
        src=v.get('source','')
        if src=='BODY' and snippet in norm(s['BODY']):hits.add('body')
        m=re.fullmatch(r'SALARIES\[(\d+)\]\.text',src)
        if m:
            try:
                item=json.loads(s['SALARIES'])[int(m.group(1))]
                if snippet in norm(item.get('text')):hits.add('structured')
            except (ValueError,TypeError,IndexError,KeyError,AttributeError):pass
    return 'stored_body_text_match' if 'body' in hits else 'stored_salary_field_match' if 'structured' in hits else 'source_text_not_reconciled'
accepted={'stored_body_text_match','stored_salary_field_match'}
def family(r):
    if r['cohort']=='Primary':return {'primary_product_analytics':'Direct: Product / Growth','primary_business_data_analytics':'Direct: Business Data / BI','primary_advanced_experimentation':'Direct: Experimentation'}[r['category']]
    t=r['title'].casefold()
    # Title-based descriptive grouping, not a new duties/eligibility classifier.
    if re.search(r'security|compliance|\bgrc\b|child safety|governance',t):return 'Adjacent: Risk / Security / Compliance'
    if re.search(r'finance|financial|sales compensation',t):return 'Adjacent: Finance / Compensation'
    if re.search(r'people analytics|workforce|hris|compensation programs',t):return 'Adjacent: People / Workforce'
    if re.search(r'researcher|research & science',t):return 'Adjacent: Research'
    if re.search(r'data scientist|analytics lead|data operations|data conversion|clinical data',t):return 'Adjacent: Data Science / Platform'
    if re.search(r'marketing|\binsights\b|revenue|sales operations|business analyst|business systems|client success',t):return 'Adjacent: Business / Marketing / Operations'
    return 'Adjacent: Other analytics'
for r in rows:
    s=sources[r['source_id']]
    status=reconcile(s) if r['pay_structural_candidate']=='1' else 'excluded_structural_gate'
    if r['cohort']=='Primary':
        assert (status in accepted)==(r['pay_source_status'] in accepted),(r['audit_ref'],status)
    r['pay_source_status']=status
    for dest,src in [('salary_mid_usd','NORMALIZED_SALARY'),('salary_low_usd','NORMALIZED_SALARY_FROM'),('salary_high_usd','NORMALIZED_SALARY_TO')]:r[dest]=s[src] if status in accepted else ''
    r['expanded_family']=family(r)
write(P/'career_market_panel_expanded.csv',rows)
groups={'Combined':rows,'Direct':[r for r in rows if r['cohort']=='Primary'],'Adjacent':[r for r in rows if r['cohort']=='Adjacent']}
links=defaultdict(list)
for r in rows:
    if r['canonical_url']:links[r['canonical_url']].append(r)
latest=[max(g,key=lambda r:(r['posted'],r['source_id'])) for g in links.values()]
groups['Latest link']=latest
def skills(r):return set(json.loads(r['skills']))
def cnt(g,key):return dict(Counter(r[key] or 'Unknown' for r in g))
def paystats(g):
    vals=[float(r['salary_mid_usd']) for r in g if r['salary_mid_usd']!='']
    return {'n':len(vals),'median':median(vals) if vals else None,'mean':round(mean(vals),2) if vals else None}
def bins(g):
    a=[float(r['salary_mid_usd']) for r in g if r['salary_mid_usd']!='']
    edges=[0,100000,150000,200000,250000,300000,400000,math.inf]
    return dict(zip(['Under $100k','$100k-<150k','$150k-<200k','$200k-<250k','$250k-<300k','$300k-<400k','$400k+'],[sum(lo<=v<hi for v in a) for lo,hi in zip(edges,edges[1:])]))
def cov(g):
    return {'n':len(g),'skills':sum(bool(skills(r)) for r in g),'city_labels':sum(bool(json.loads(r['city_labels'])) for r in g),
      'known_arrangement':sum(r['work_arrangement'] in ('Remote','Hybrid','On-site') for r in g),'positive_structured_years':sum(bool(r['structured_years_positive']) for r in g),
      'manual_experience_reviewed':sum(bool(r['reviewed_years']) for r in g),'salary_structural':sum(r['pay_structural_candidate']=='1' for r in g),
      'salary_reconciled':sum(r['pay_source_status'] in accepted for r in g),'required_education_min':sum(bool(r['education_required_min']) for r in g),'v3_state':sum(bool(r['v3_state']) for r in g)}
coverage={k:cov(g) for k,g in groups.items()}
assert coverage['Combined']['skills']==76 and coverage['Combined']['salary_structural']==57
benchmark=read(O/'step27_competency_benchmark.csv')
for b in benchmark:
    aliases=set(b['included_source_labels'].split(' | '))
    for k,g in groups.items():
        n=sum(bool(skills(r)&aliases) for r in g)
        prefix=k.lower().replace(' ','_')
        b[prefix+'_count']=n;b[prefix+'_covered_n']=coverage[k]['skills'];b[prefix+'_all_n']=len(g)
        b[prefix+'_covered_share']=round(n/coverage[k]['skills'],6)
benchmark.sort(key=lambda x:(-x['combined_count'],x['competency']))
write(O/'step28_expanded_competency_benchmark.csv',benchmark)
raw=[]
for label in sorted(set(s for r in rows for s in skills(r)),key=str.casefold):
    raw.append({'label':label,**{k.lower().replace(' ','_')+'_count':sum(label in skills(r) for r in g) for k,g in groups.items()}})
raw.sort(key=lambda r:(-r['combined_count'],r['label']));write(O/'step28_expanded_raw_skills.csv',raw)
def locations(g):return dict(Counter(s for r in g for s in json.loads(r['city_labels'])))
def exp(g):return dict(Counter(r['structured_years_positive'] or 'Unknown/nonpositive' for r in g))
summary={'coverage':coverage,'families':cnt(rows,'expanded_family'),'employers':cnt(rows,'employer'),'arrangement':cnt(rows,'work_arrangement'),
 'city_labels':locations(rows),'city_missing':91-coverage['Combined']['city_labels'],'structured_experience':exp(rows),
 'salary_source_status':{k:cnt(g,'pay_source_status') for k,g in groups.items()},'salary_stats':{k:paystats(g) for k,g in groups.items()},
 'salary_bins':{k:bins(g) for k,g in groups.items()},'link_groups':len(links),'missing_links':sum(not r['canonical_url'] for r in rows),
 'salary_employer_counts':dict(Counter(r['employer'] for r in rows if r['pay_source_status'] in accepted)),
 'salary_excluding_roblox_strava':paystats([r for r in rows if r['employer'] not in ('Roblox','Strava')]),
 'top_competencies':[{k:b[k] for k in ['competency','combined_count','combined_covered_share','direct_count','adjacent_count','latest_link_count']} for b in benchmark],
 'policy':'Expanded 91 source records are the main descriptive population, direct and adjacent strata retained. One missing URL excluded from link sensitivity; links are not vacancies. Adjacent salaries audited against stored source, not live employers. Comparable experience uses positive structured values for all; manual direct experience remains separate. Adjacent title families are descriptive, not proof of direct product analytics.'}
assert sum(summary['families'].values())==91 and sum(summary['arrangement'].values())==91
assert sum(summary['salary_bins']['Combined'].values())==coverage['Combined']['salary_reconciled']
(O/'step28_expanded_summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
agg=[]
for section,vals in [('family',summary['families']),('employer',summary['employers']),('arrangement',summary['arrangement']),('city_label',summary['city_labels']),('structured_experience',summary['structured_experience']),('salary_bin',summary['salary_bins']['Combined'])]:
    for label,n in vals.items():agg.append(dict(metric=section,label=label,count=n,denominator=coverage['Combined']['salary_reconciled'] if section=='salary_bin' else 91))
write(O/'step28_expanded_aggregates.csv',agg)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def bar(name,values,title,note):
    items=list(values.items())[::-1];fig,ax=plt.subplots(figsize=(9,max(3.5,.38*len(items)+1.7)))
    bars=ax.barh([x[0] for x in items],[x[1] for x in items],color='#386c91')
    ax.bar_label(bars,padding=3);ax.set_xlim(0,max([x[1] for x in items]+[1])*1.23);ax.set_xlabel('Source posting records / mentions');ax.set_title(title,loc='left',weight='bold')
    fig.text(.02,.015,note,fontsize=9);fig.tight_layout(rect=[0,.06,1,1]);path=F/(name+'.svg');fig.savefig(path,bbox_inches='tight');plt.close(fig);path.write_text('\n'.join(x.rstrip() for x in path.read_text().splitlines())+'\n')
bar('families',dict(sorted(summary['families'].items(),key=lambda x:-x[1])),'Expanded career segments','91 source postings; adjacent groups are title-based, not direct product roles.')
bar('employers',dict(Counter(summary['employers']).most_common(12)),'Top employer labels in expanded scope','Top 12 labels by record count; not verified unique openings.')
bar('salary',summary['salary_bins']['Combined'],'Expanded advertised annual USD midpoint distribution','Stored-source-reconciled pay records only; not actual wages or comparable total pay.')
bar('arrangement',summary['arrangement'],'Expanded work arrangement','91 records; unknown labels retained.')
bar('locations',dict(Counter(summary['city_labels']).most_common(10))|{'Missing labels':summary['city_missing']},'Expanded location-label mentions','Unverified top 10 source labels; no confirmed state geography.')
bar('experience',summary['structured_experience'],'Positive structured experience values','91 records; zero/missing/nonpositive not evidence of entry-level eligibility.')
bar('skills',{b['competency']:b['combined_count'] for b in benchmark},'Expanded competency signals','76 of 91 postings have skill labels; groups overlap; not required proficiency.')
print(json.dumps(summary,indent=2))
