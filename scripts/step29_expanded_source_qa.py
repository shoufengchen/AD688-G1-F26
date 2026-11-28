#!/usr/bin/env python3
"""Step29: replay earlier source QA and manually review adjacent experience.
Run on authorized EC2; no raw descriptions, source IDs or URLs exported.
"""
from pathlib import Path
from collections import Counter,defaultdict
from statistics import median,mean
import csv,json,re,hashlib,html,math
import pyarrow.dataset as ds
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];O=R/'outputs';P=R/'data/interim';F=R/'figures/expanded_qa';F.mkdir(parents=True,exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,rows,private=False):
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
rows=read(P/'career_market_panel_expanded.csv');assert len(rows)==91 and len({r['source_id'] for r in rows})==91
a=sorted([r for r in rows if r['cohort']=='Adjacent'],key=lambda r:(r['employer'].casefold(),r['title'].casefold(),r['posted'],r['source_id']))
assert len(a)==63
# Reviewed from actual saved job text. General or relevant role/domain tenure,
# not tool tenure, company history, benefits, rotation duration or generic preference.
# Baseline years preserve the ordinary route, separate alternate degree routes.
manual={
1:(8,'range_8_to_10'),2:(6,'analytics'),3:(5,'revenue_operations'),4:(3,'range_3_to_6'),5:(4,'compensation_operations'),6:(1,'data_role'),
7:(5,'fedramp_domain'),8:(5,'fedramp_domain'),10:(5,'grc_domain'),11:(5,'grc_domain'),12:(3,'preferred_wording'),13:(3,'preferred_wording'),
14:(4,'workday_domain_preferred_wording'),15:(7,'research_preferred_wording'),16:(2,'workforce_preferred_wording'),17:(5,'security'),18:(5,'security'),
19:(7,'business_analysis_number_in_parentheses'),20:(7,'business_systems'),25:(5,'ux_research'),26:(5,'ux_research'),
27:(6,'general_6_and_specific_5'),28:(4,'data_role'),29:(10,'phd_alternative_6'),30:(10,'phd_alternative_6'),31:(10,'phd_alternative_6'),
32:(7,'range_7_to_10'),35:(4,'data_role'),36:(4,'data_scientist'),38:(4,'phd_alternative_2'),41:(4,'data_scientist'),42:(4,'data_scientist'),
43:(4,'grc'),44:(4,'grc'),45:(4,'grc'),46:(3,'ux_research'),47:(6,'data_scientist'),48:(2,'range_2_to_3'),
50:(5,'data_science'),51:(5,'general_5_and_channel_specific_3'),52:(5,'general_5_and_channel_specific_3'),53:(5,'growth_analytics'),54:(5,'growth_analytics'),
55:(3,'range_3_to_5'),57:(4,'business_analysis'),58:(4,'business_analysis'),59:(5,'clinical_analytics'),60:(1,'range_1_to_3'),61:(1,'one_to_two'),63:(5,'five_or_more')}
# Anchor the manually reviewed ordered records to the expected employer/title and source text
# using explicit references and a contextual numeric check.
for i,r in enumerate(a,1):r['audit_ref']=f'ADJ-{i:03}'
ids={r['source_id'] for r in rows}
files=sorted((Path.home()/'Jobs_2026').glob('jobs_2026_part_*.parquet'));assert len(files)==20
d=ds.dataset([str(p) for p in files],format='parquet')
fields=['ID','TITLE_RAW','COMPANY_NAME','POSTED','BODY','HTML_DESCRIPTION_TEXT','MIN_YEARS_EXPERIENCE','V3_EMPLOYER_NAICS_CODE','JOB_TYPES','WORK_TYPE_EVIDENCE','IS_DUPLICATE','NORMALIZED_SALARY']
from full_time_policy import is_strict_full_time
src={}
for b in d.scanner(columns=fields,filter=ds.field('V3_EMPLOYER_NAICS_CODE')=='513210',batch_size=1024).to_batches():
    for s in b.to_pylist():
        if str(s['ID']) in ids:src[str(s['ID'])]=s
assert set(src)==ids
def num(v):
    try:
        f=float(v);return f if math.isfinite(f) else None
    except (ValueError,TypeError):return None
def clean(x):return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',str(x or ''))).strip().casefold()
def advanced(t):return bool(re.search(r'\b(?:senior|sr\.?|lead|staff|principal|director|founding|manager)\b',t,re.I))
for r in rows:
    s=src[r['source_id']]
    assert s['TITLE_RAW'].strip()==r['title'] and s['COMPANY_NAME'].strip()==r['employer']
    assert s['V3_EMPLOYER_NAICS_CODE']=='513210' and s['IS_DUPLICATE'] is not True
    assert is_strict_full_time(s['JOB_TYPES'],s['WORK_TYPE_EVIDENCE'],s['TITLE_RAW'])
    body=s['HTML_DESCRIPTION_TEXT'] or s['BODY'] or '';assert body.strip()
    r['_sig']=hashlib.sha256((r['employer'].casefold()+'|'+r['title'].casefold()+'|'+clean(body)).encode()).hexdigest()
    exp=num(s['MIN_YEARS_EXPERIENCE'])
    r['structured_experience_status']='missing' if exp is None else 'positive' if 0<exp<=40 else 'zero_unverified' if exp==0 else 'out_of_range'
    r['title_seniority']='advanced_title' if advanced(r['title']) else 'not_determined_by_title'
    r['alternate_degree_years']=''
    r['listing_type_note']=''
    if r['cohort']=='Adjacent':
        i=int(r['audit_ref'].split('-')[1])
        if i in manual:
            years,context=manual[i]
            words={1:'one',7:'seven'}
            pat=rf'\b{years}\s*(?:\+|[-–]\s*\d{{1,2}}\+?|\s+or more|\s*\))?\s*(?:years?|yrs?)\b'
            if i==61:pat=r'one to two years'
            assert re.search(pat,html.unescape(body),re.I),(r['audit_ref'],years)
            r['reviewed_years']=str(years);r['experience_context']=context
            if i in (29,30,31):r['alternate_degree_years']='6'
            if i==38:r['alternate_degree_years']='2'
        else:r['reviewed_years']='';r['experience_context']='no_explicit_general_years_reviewed'
        if i in (21,22):r['listing_type_note']='rotational_program_not_confirmed_fixed_term_employment'
        if i==56:r['listing_type_note']='general_application_not_confirmed_open_vacancy'
    elif r['audit_ref']=='FT-009':r['listing_type_note']='experience_conditional_on_masters'
    r['reviewed_years']=str(int(float(r['reviewed_years']))) if r['reviewed_years'] else ''
assert len({r['audit_ref'] for r in rows})==91
links=defaultdict(list);sigs=defaultdict(list)
for r in rows:
    if r['canonical_url']:links[r['canonical_url']].append(r)
    sigs[r['_sig']].append(r)
assert len(links)==77
def latest(g):return max(g,key=lambda r:(r['posted'],r['source_id']))
linkrows=[]
for i,g in enumerate(sorted(links.values(),key=lambda g:min(r['audit_ref'] for r in g)),1):
    eligible=[r for r in g if r['salary_mid_usd']!='']
    pay_values={(float(r['salary_low_usd']),float(r['salary_mid_usd']),float(r['salary_high_usd'])) for r in eligible}
    last=latest(g)
    linkrows.append(dict(link_ref=f'L-{i:03}',records=len(g),audit_refs='; '.join(sorted(r['audit_ref'] for r in g)),
        distinct_bodies=len({r['_sig'] for r in g}),distinct_titles=len({r['title'] for r in g}),distinct_employer_labels=len({r['employer'] for r in g}),
        distinct_dates=len({r['posted'] for r in g}),latest_ref=last['audit_ref'],salary_evidence_count=len(eligible),
        salary_conflict='yes' if len(pay_values)>1 else 'no',latest_salary_eligible='yes' if last['salary_mid_usd']!='' else 'no',
        disposition='link_sensitivity_not_vacancy'))
write(O/'step29_all_link_audit.csv',linkrows)
repeat=[]
for i,g in enumerate(sorted([v for v in sigs.values() if len(v)>1],key=lambda g:min(r['audit_ref'] for r in g)),1):
    repeat.append(dict(group=f'T-{i:03}',records=len(g),audit_refs='; '.join(sorted(r['audit_ref'] for r in g)),distinct_links=len({r['canonical_url'] for r in g if r['canonical_url']}),distinct_dates=len({r['posted'] for r in g}),disposition='not_automatically_deleted'))
if repeat:write(O/'step29_repeat_text_groups.csv',repeat)
flags=[]
for r in sorted(rows,key=lambda r:r['audit_ref']):
    flags.append({k:r[k] for k in ('audit_ref','cohort','expanded_family','employer','title','posted','title_seniority','structured_experience_status','reviewed_years','experience_context','alternate_degree_years','listing_type_note','pay_source_status')}|{'link_present':int(bool(r['canonical_url'])),'repeat_link':int(bool(r['canonical_url']) and len(links[r['canonical_url']])>1),'repeat_text':int(len(sigs[r['_sig']])>1)})
write(O/'step29_all_posting_qa.csv',flags)
def counts(g,key):return dict(Counter(r[key] or 'Unknown' for r in g))
def metrics(g):
    return {'n':len(g),'titles':len({r['title'] for r in g}),'employer_labels':len({r['employer'].casefold() for r in g}),
     'seniority':counts(g,'title_seniority'),'structured_experience':counts(g,'structured_experience_status'),'reviewed_experience':counts(g,'reviewed_years'),
     'manual_years_n':sum(bool(r['reviewed_years']) for r in g),'reviewed_years_ge3':sum(bool(r['reviewed_years']) and int(r['reviewed_years'])>=3 for r in g),
     'salary_source_status':counts(g,'pay_source_status'),'posting_months':dict(sorted(Counter(r['posted'][:7] for r in g).items())),
     'skill_covered':sum(int(r['skill_count'])>0 for r in g),'link_present':sum(bool(r['canonical_url']) for r in g)}
def pay(g):
    x=[float(r['salary_mid_usd']) for r in g if r['salary_mid_usd']!='']
    return {'n':len(x),'median':median(x) if x else None,'mean':round(mean(x),2) if x else None}
anypay=[];conflicts=0
for g in links.values():
    ok=[r for r in g if r['salary_mid_usd']!='']
    if not ok:continue
    vals={(r['salary_low_usd'],r['salary_mid_usd'],r['salary_high_usd']) for r in ok}
    if len(vals)>1:conflicts+=1;continue
    anypay.append(latest(ok))
latestrows=[latest(g) for g in links.values()]
summary={'cohorts':{k:metrics(g) for k,g in {'Combined':rows,'Direct':[r for r in rows if r['cohort']=='Primary'],'Adjacent':a,'Latest link':latestrows}.items()},
 'duplicate_audit':{'distinct_exact_content_signatures':len(sigs),'repeat_text_groups':sum(len(g)>1 for g in sigs.values()),'records_in_repeat_text_groups':sum(len(g) for g in sigs.values() if len(g)>1),
 'canonical_links':len(links),'missing_link_records':sum(not r['canonical_url'] for r in rows),'reused_link_groups':sum(len(g)>1 for g in links.values()),'records_in_reused_link_groups':sum(len(g) for g in links.values() if len(g)>1),'excess_link_records':sum(len(g)-1 for g in links.values()),'cross_cohort_links':sum(len({r['cohort'] for r in g})>1 for g in links.values()),'salary_conflicting_link_groups':conflicts},
 'salary_sensitivity':{'combined':pay(rows),'latest_link':pay(latestrows),'any_nonconflicting_link':pay(anypay),'direct_body_only':pay([r for r in rows if r['pay_source_status']=='stored_body_text_match']),'excluding_roblox_strava':pay([r for r in rows if r['employer'] not in ('Roblox','Strava')])},
 'special_listing_notes':dict(Counter(r['listing_type_note'] for r in rows if r['listing_type_note'])),
 'policy':'91 strict full-time source records; no automatic vacancy deduplication; manual experience statements include conditional/preferred/domain context, not uniform eligibility. Historical direct-only evidence retained. No mandatory education imputation.'}
# Note body-only sensitivity is combined, despite old internal label; use clear key.
summary['salary_sensitivity']['combined_body_only']=summary['salary_sensitivity'].pop('direct_body_only')
(O/'step29_expanded_qa_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
write(P/'career_market_panel_expanded_reviewed.csv',[{k:v for k,v in r.items() if k!='_sig'} for r in rows])
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def bar(name,vals,title,note):
    fig,ax=plt.subplots(figsize=(8,max(3.3,.37*len(vals)+1.6)));b=ax.barh(list(vals),list(vals.values()),color='#386c91');ax.bar_label(b,padding=3);ax.set_xlim(0,max(vals.values())*1.24);ax.set_xlabel('Source posting records');ax.set_title(title,loc='left',weight='bold');fig.text(.02,.015,note,fontsize=9);fig.tight_layout(rect=[0,.07,1,1]);p=F/(name+'.svg');fig.savefig(p,bbox_inches='tight');plt.close(fig);p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
exp=summary['cohorts']['Combined']['reviewed_experience']
bar('reviewed_experience',{k:exp[k] for k in sorted(exp,key=lambda x:99 if x=='Unknown' else int(x))},'Reviewed relevant experience: 91 records','Stated years or range lower bound; some preferred, domain-specific or degree-conditional.')
bar('seniority',summary['cohorts']['Combined']['seniority'],'Advanced title markers','Unspecified title does not establish entry-level eligibility.')
bar('months',summary['cohorts']['Combined']['posting_months'],'Observed posting months: expanded scope','Snapshot counts, not seasonal demand or a complete annual census.')
print(json.dumps(summary,indent=2))
