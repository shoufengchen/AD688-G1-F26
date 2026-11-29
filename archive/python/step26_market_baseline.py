#!/usr/bin/env python3
"""M02 Step 26: reproducible, bounded Market Baseline for NAICS 513210.
Private panel stays in data/interim on authorized EC2; publish aggregates only.
Run with Python 3.12 + pyarrow + matplotlib in the course environment.
"""
from pathlib import Path
from collections import Counter,defaultdict
from datetime import date
from statistics import median,mean
import csv,json,math,re,runpy
import pyarrow.dataset as ds
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

R=Path(__file__).resolve().parents[1]
O=R/'outputs'; F=R/'figures'/'market_baseline'; P=R/'data'/'interim'
for d in (O,F,P):d.mkdir(parents=True,exist_ok=True)
prior=runpy.run_path(str(R/'scripts/step23_fulltime_source_qa.py'))
from full_time_policy import is_strict_full_time
# Import the exact prior reviewed duty classifier, without altering the selection.
bucket=prior['bucket']; primary_by_id={r['id_private']:r for r in prior['records']}
assert len(primary_by_id)==28
step25={r['audit_ref']:r for r in csv.DictReader((O/'step25_source_evidence_flags.csv').open(encoding='utf-8'))}
assert len(step25)==28
files=sorted((Path.home()/'Jobs_2026').glob('jobs_2026_part_*.parquet'))
assert len(files)==20
dataset=ds.dataset([str(f) for f in files],format='parquet')
fields=['ID','TITLE_RAW','COMPANY_NAME','POSTED','URL','V3_EMPLOYER_NAICS_CODE','IS_DUPLICATE','JOB_TYPES','WORK_TYPE_EVIDENCE','BODY','HTML_DESCRIPTION_TEXT','SKILLS_NAME','REMOTE_TYPES','CITY_NAMES','V3_JOB_CITY','V3_JOB_STATE','V3_JOB_COUNTRYISO','REQUIRED_EDUCATION_MIN','EDUCATION_SEPARATION_STATUS','V3_SOURCE_SOC_NAME','NORMALIZED_SALARY','NORMALIZED_SALARY_FROM','NORMALIZED_SALARY_TO','SALARY_CURRENCY','SALARY_NORMALIZATION_STATUS','ORIGINAL_PAY_PERIOD','SALARY_EXTRACTION_STATUS','MIN_YEARS_EXPERIENCE']
assert set(fields)<=set(dataset.schema.names)
def text(x):return str(x or '').strip()
def names(x):
    if isinstance(x,str):
        try:x=json.loads(x)
        except (ValueError,TypeError):return []
    if not isinstance(x,(list,tuple)):return []
    return sorted({str(t).strip() for t in x if isinstance(t,str) and t.strip()},key=str.casefold)
def numeric(x):
    try:
        v=float(x)
        return v if math.isfinite(v) else None
    except (TypeError,ValueError):return None
def remote(x):
    v={s.casefold() for s in names(x)}
    m={'remote':'Remote','hybrid':'Hybrid','on-site':'On-site','onsite':'On-site'}
    if not v:return 'Unknown'
    a={m.get(s,'Other') for s in v}
    return next(iter(a)) if len(a)==1 else 'Mixed/ambiguous'
def city_labels(x):
    # No state or country imputation. Remove two-letter region tokens;
    # harmonize explicit NYC aliases only; Bay Area remains a regional label.
    labels=set()
    for s in names(x):
        if re.fullmatch(r'[A-Z]{2}',s):continue
        if s.casefold() in ('new york city','new york','nyc'):s='New York (label)'
        labels.add(s)
    return sorted(labels,key=str.casefold)
def date_valid(x):
    try:return date.fromisoformat(text(x)).isoformat()
    except ValueError:return ''
def pay_structural(x):
    mid=numeric(x['NORMALIZED_SALARY']);lo=numeric(x['NORMALIZED_SALARY_FROM']);hi=numeric(x['NORMALIZED_SALARY_TO'])
    return (mid is not None and mid>0 and lo is not None and hi is not None and 0<lo<=mid<=hi
      and text(x['SALARY_CURRENCY']).upper()=='USD' and text(x['SALARY_NORMALIZATION_STATUS'])=='annual_unchanged'
      and text(x['ORIGINAL_PAY_PERIOD']).lower() in ('year','yearly','annual','annually') and text(x['SALARY_EXTRACTION_STATUS'])=='selected')
rows=[]; industry_dates=[]; industry_n=0
for batch in dataset.scanner(columns=fields,filter=ds.field('V3_EMPLOYER_NAICS_CODE')=='513210',batch_size=1024).to_batches():
    for x in batch.to_pylist():
        if x['IS_DUPLICATE'] is True or not is_strict_full_time(x['JOB_TYPES'],x['WORK_TYPE_EVIDENCE'],x['TITLE_RAW']):continue
        industry_n+=1;dt=date_valid(x['POSTED'])
        if dt:industry_dates.append(dt)
        cat,_=bucket(x['TITLE_RAW'],x['HTML_DESCRIPTION_TEXT'] or x['BODY'])
        if not (cat.startswith('primary_') or cat=='sensitivity_candidate'):continue
        direct=cat.startswith('primary_'); pid=str(x['ID'])
        if direct:
            r=primary_by_id[pid];ref=r['audit_ref']; flag=step25[ref]
            assert flag['employer']==r['employer'] and flag['title']==r['title']
        else:ref='';flag={}
        pay_status=flag.get('salary_source_status','adjacent_not_source_reconciled')
        accepted=direct and pay_status in ('stored_body_text_match','stored_salary_field_match')
        if accepted:assert pay_structural(x)
        skills=names(x['SKILLS_NAME']); cities=city_labels(x['CITY_NAMES'])
        years=numeric(flag.get('experience_years_reviewed')); exp=numeric(x['MIN_YEARS_EXPERIENCE'])
        edu=text(x['REQUIRED_EDUCATION_MIN']) if text(x['EDUCATION_SEPARATION_STATUS'])=='required_stated' else ''
        rows.append(dict(source_id=pid,cohort='Primary' if direct else 'Adjacent',category=cat,audit_ref=ref,
            employer=text(x['COMPANY_NAME']),title=text(x['TITLE_RAW']),posted=dt,naics='513210',work_type='Full-time',
            canonical_url=prior['url_norm'](x['URL']),skills=json.dumps(skills,ensure_ascii=False),skill_count=len(skills),
            work_arrangement=remote(x['REMOTE_TYPES']),city_labels=json.dumps(cities,ensure_ascii=False),
            v3_city=text(x['V3_JOB_CITY']),v3_state=text(x['V3_JOB_STATE']),v3_country=text(x['V3_JOB_COUNTRYISO']),
            education_required_min=edu,education_status=text(x['EDUCATION_SEPARATION_STATUS']) or 'Unknown',
            soc=text(x['V3_SOURCE_SOC_NAME']),structured_years_positive=exp if exp is not None and 0<exp<=40 else '',
            reviewed_years=years if years is not None else '',experience_context=flag.get('experience_context','not_manually_reviewed'),
            pay_structural_candidate=int(pay_structural(x)),pay_source_status=pay_status,
            salary_mid_usd=numeric(x['NORMALIZED_SALARY']) if accepted else '',
            salary_low_usd=numeric(x['NORMALIZED_SALARY_FROM']) if accepted else '',
            salary_high_usd=numeric(x['NORMALIZED_SALARY_TO']) if accepted else ''))
assert industry_n==1980
assert len(rows)==91 and len({r['source_id'] for r in rows})==91
groups={c:[r for r in rows if r['cohort']==c] for c in ('Primary','Adjacent')}
assert [len(groups[c]) for c in groups]==[28,63]
assert {r['source_id'] for r in groups['Primary']}==set(primary_by_id)
rows.sort(key=lambda r:(r['cohort'],r['employer'],r['title'],r['posted'],r['source_id']))
with (P/'career_market_panel.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def counter(rows,key):return dict(Counter(r[key] or 'Unknown' for r in rows))
def coverage(g):
    return {'source_postings':len(g),'valid_posted_date':sum(bool(r['posted']) for r in g),
      'skills_nonempty':sum(r['skill_count']>0 for r in g),'work_arrangement_known':sum(r['work_arrangement'] in ('Remote','Hybrid','On-site') for r in g),
      'city_label_present':sum(bool(json.loads(r['city_labels'])) for r in g),'v3_city_present':sum(bool(r['v3_city']) for r in g),
      'v3_state_present':sum(bool(r['v3_state']) for r in g),'v3_country_present':sum(bool(r['v3_country']) for r in g),
      'required_education_min_present':sum(bool(r['education_required_min']) for r in g),'source_soc_present':sum(bool(r['soc']) for r in g),
      'structured_positive_experience':sum(r['structured_years_positive']!='' for r in g),
      'manually_reviewed_experience':sum(r['reviewed_years']!='' for r in g),
      'structural_annual_usd_candidates':sum(r['pay_structural_candidate'] for r in g),
      'source_reconciled_salary':sum(r['salary_mid_usd']!='' for r in g)}
def city_counts(g):return dict(Counter(s for r in g for s in json.loads(r['city_labels'])))
g=groups['Primary']; pay=[r for r in g if r['salary_mid_usd']!='']
assert len(pay)==16
by_url=defaultdict(list)
for r in g:by_url[r['canonical_url']].append(r)
assert len(by_url)==23 and '' not in by_url
latest=[max(v,key=lambda r:(r['posted'],r['audit_ref'])) for v in by_url.values()]
# All eligible salaries on a reused link must agree; choose one value per link.
anypay=[]
for v in by_url.values():
    p=[r for r in v if r['salary_mid_usd']!='']
    if p:
        assert len({(r['salary_mid_usd'],r['salary_low_usd'],r['salary_high_usd']) for r in p})==1
        anypay.append(p[0])
def paystats(g):
    a=[r['salary_mid_usd'] for r in g if r['salary_mid_usd']!='']
    return {'n':len(a),'min':min(a),'median':median(a),'mean':round(mean(a),2),'max':max(a)}
def bins(g):
    cut=[0,100000,150000,200000,250000,300000,math.inf]
    labels=['Under $100k','$100k-<150k','$150k-<200k','$200k-<250k','$250k-<300k','$300k+']
    a=[r['salary_mid_usd'] for r in g if r['salary_mid_usd']!='']
    return {label:sum(lo<=v<hi for v in a) for label,lo,hi in zip(labels,cut,cut[1:])}
assert len(anypay)==15 and len([r for r in latest if r['salary_mid_usd']!=''])==14
summary={'industry_naics':'513210','industry_strict_fulltime_n':industry_n,
 'industry_observed_dates':{'valid_n':len(industry_dates),'min':min(industry_dates),'max':max(industry_dates)},
 'cohort_coverage':{k:coverage(v) for k,v in groups.items()},
 'cohort_observed_dates':{k:{'min':min(r['posted'] for r in v if r['posted']),'max':max(r['posted'] for r in v if r['posted'])} for k,v in groups.items()},
 'primary_families':counter(g,'category'),'primary_employers':counter(g,'employer'),
 'primary_months':dict(sorted(Counter(r['posted'][:7] or 'Unknown' for r in g).items())),
 'primary_arrangement':counter(g,'work_arrangement'),'adjacent_arrangement':counter(groups['Adjacent'],'work_arrangement'),
 'primary_city_labels':city_counts(g),'primary_city_missing':sum(not json.loads(r['city_labels']) for r in g),
 'primary_education_status':counter(g,'education_status'),'adjacent_education_status':counter(groups['Adjacent'],'education_status'),
 'primary_experience':dict(Counter(str(int(r['reviewed_years'])) if r['reviewed_years']!='' else 'Unknown' for r in g)),
 'salary_stats':{'posting_records':paystats(pay),'any_evidence_link':paystats(anypay),'latest_record_per_link':paystats(latest),'excluding_roblox_strava':paystats([r for r in pay if r['employer'] not in ('Roblox','Strava')])},
 'salary_bins':bins(pay),'link_sensitivity':{'n':23,'families':counter(latest,'category'),'arrangement':counter(latest,'work_arrangement')},
 'notes':'All observed dates, no external date extrapolation. Record counts are not vacancies. City labels are unverified mentions; may be multiple; missing not imputed. Salary midpoints are advertised stored amounts, not comparable total or base pay; employer concentration and missingness limit interpretation. Adjacent pay not independently reconciled.'}
for field in ('min','max'): summary['salary_stats']['excluding_roblox_strava'].pop(field)
assert sum(summary['salary_bins'].values())==16
assert sum(summary['primary_experience'].values())==28
assert sum(summary['primary_arrangement'].values())==28
(O/'step26_market_baseline_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
agg=[]
for section,values in [('career_family',summary['primary_families']),('employer',summary['primary_employers']),('posting_month',summary['primary_months']),('work_arrangement',summary['primary_arrangement']),('city_label_mention',summary['primary_city_labels']),('experience_years',summary['primary_experience']),('salary_midpoint_bin',summary['salary_bins'])]:
    for label,n in values.items():agg.append(dict(metric=section,label=label,count=n,denominator=16 if section=='salary_midpoint_bin' else 28))
for k,v in summary['cohort_coverage'].items():
    for label,n in v.items():agg.append(dict(metric=k.lower()+'_coverage',label=label,count=n,denominator=v['source_postings']))
with (O/'step26_market_baseline_aggregates.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(agg[0]));w.writeheader();w.writerows(agg)
# Publication-safe static plots, with counts (never impute unknowns).
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
def bar(name,values,title,caption,sort=False):
    items=list(values.items())
    if sort:items=sorted(items,key=lambda x:(x[1],x[0]))
    labels=[x[0] for x in items];counts=[x[1] for x in items]
    fig,ax=plt.subplots(figsize=(8,max(3.2,0.36*len(items)+1.8)))
    bars=ax.barh(labels,counts,color=['#a4adb7' if 'Unknown' in l or 'Missing' in l else '#386c91' for l in labels])
    ax.bar_label(bars,padding=4);ax.set_xlim(0,max(counts+[1])*1.22);ax.set_xlabel('Posting records / label mentions')
    ax.set_title(title,loc='left',weight='bold');fig.text(.02,.015,caption,fontsize=9)
    fig.tight_layout(rect=[0,.08,1,1]);fig.savefig(F/(name+'.svg'),bbox_inches='tight');plt.close(fig)
    path=F/(name+'.svg')
    path.write_text('\n'.join(line.rstrip() for line in path.read_text(encoding='utf-8').splitlines())+'\n',encoding='utf-8')
bar('role_volume',{'Product / Growth Analytics':summary['primary_families']['primary_product_analytics'],'Business Data / BI':summary['primary_families']['primary_business_data_analytics'],'Advanced Experimentation':summary['primary_families']['primary_advanced_experimentation']},'Direct career-family volume','28 source records; not verified vacancies.')
bar('employers',summary['primary_employers'],'Employer concentration','28 source records; employer names as stored.',True)
bar('salary_distribution',summary['salary_bins'],'Advertised annual USD midpoint distribution','16 stored-source reconciled records; not comparable base/total pay.')
exp_order={k:summary['primary_experience'][k] for k in sorted(summary['primary_experience'],key=lambda x:99 if x=='Unknown' else int(x))}
bar('experience',exp_order,'Reviewed relevant experience (years)','28 records; stated years or range lower bound; conditional/preferred possible.')
bar('arrangement',summary['primary_arrangement'],'Work arrangement labels','28 records; missing labels retained as Unknown.')
loc=dict(summary['primary_city_labels']);loc['Missing city labels']=summary['primary_city_missing']
bar('location_labels',loc,'Unverified location-label mentions','28 records; multi-label counts possible; no state inference.',True)
bar('months',summary['primary_months'],'Observed posting months','28 source records; snapshot coverage, not a time-series forecast.')
print(json.dumps(summary,indent=2,ensure_ascii=False))
print('PRIVATE PANEL',P/'career_market_panel.csv','ROWS',len(rows))
