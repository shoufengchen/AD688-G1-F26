#!/usr/bin/env python3
"""M03 Step 30: descriptive career scorecard, not an employment prediction.
Run against the private 91-record reviewed panel; publish only aggregates.
"""
from pathlib import Path
from collections import defaultdict,Counter
from statistics import median
import csv,json,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]; O=R/'outputs'; F=R/'figures/career_scorecard';F.mkdir(parents=True,exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,data):
    with (O/name).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
r=read(R/'data/interim/career_market_panel_expanded_reviewed.csv')
assert len(r)==91 and len({x['source_id'] for x in r})==91
families=sorted({x['expanded_family'] for x in r});assert len(families)==9
groups=defaultdict(list)
for x in r:
    if x['canonical_url']:groups[x['canonical_url']].append(x)
latest=[max(v,key=lambda x:(x['posted'],x['source_id'])) for v in groups.values()]
assert len(latest)==77
other=[x for x in r if x['employer'] not in ('Roblox','Strava')];assert len(other)==48
views={'Combined':r,'Latest link':latest,'Exclude Roblox and Strava':other}
scenarios={'Balanced':(.4,.3,.3),'Compensation focus':(.25,.55,.2),'Early-career focus':(.25,.15,.6),'Volume focus':(.65,.15,.2)}
# Fixed reference anchors across views, to avoid changing score definition.
max_n=max(Counter(x['expanded_family'] for x in r).values());assert max_n==21
def clip(z):return max(0,min(100,z))
def score(g):
    n=len(g);p=[float(x['salary_mid_usd']) for x in g if x['salary_mid_usd']!='']
    y=[int(x['reviewed_years']) for x in g if x['reviewed_years']!='']
    k=sum(int(x['skill_count'])>0 for x in g)
    emp=Counter(x['employer'] for x in g)
    short=sum(v<=2 for v in y)
    # Suppress salary/experience summary for <3 observations; not a zero value.
    pm=median(p) if len(p)>=3 else None;ym=median(y) if len(y)>=3 else None
    reasons=[]
    if n<5:reasons.append('fewer_than_5_records')
    if len(p)<3:reasons.append('fewer_than_3_pay_records')
    if len(y)<3:reasons.append('fewer_than_3_experience_statements')
    return dict(records=n,employer_labels=len(emp),largest_employer_share=round(max(emp.values())/n,6) if n else '',
      salary_n=len(p),salary_median_usd=pm if pm is not None else '',salary_coverage=round(len(p)/n,6) if n else '',
      experience_n=len(y),experience_median=ym if ym is not None else '',experience_coverage=round(len(y)/n,6) if n else '',
      stated_1_to_2_years_n=short,stated_1_to_2_share_among_known=round(short/len(y),6) if len(y)>=3 else '',
      # Unknown experience sensitivity bound; observed values are not admissions eligibility.
      short_years_lower_bound=round(short/n,6) if n else '',short_years_upper_bound=round((short+n-len(y))/n,6) if n else '',
      advanced_title_n=sum(x['title_seniority']=='advanced_title' for x in g),skill_covered_n=k,
      volume_score=round(100*n/max_n,6),pay_score=round(clip((pm-100000)/200000*100),6) if pm is not None else '',
      experience_proxy_score=round(100*short/len(y),6) if len(y)>=3 else '',
      status='eligible_for_descriptive_score' if not reasons else '; '.join(reasons))
def weighted(row,w):
    if row['status']!='eligible_for_descriptive_score':return None
    return sum(x*float(row[k]) for x,k in zip(w,('volume_score','pay_score','experience_proxy_score')))
all_scores=[];ranks=[]
for view,g in views.items():
    local=[]
    for fam in families:
        z={'view':view,'family':fam,**score([x for x in g if x['expanded_family']==fam])}
        for sc,w in scenarios.items():
            v=weighted(z,w);z[sc.lower().replace(' ','_')+'_score']=round(v,4) if v is not None else ''
        local.append(z)
    all_scores+=local
    for sc,w in scenarios.items():
        elig=sorted([x for x in local if weighted(x,w) is not None],key=lambda x:(-weighted(x,w),x['family']))
        for i,x in enumerate(elig,1):
            ranks.append(dict(view=view,scenario=sc,family=x['family'],score=round(weighted(x,w),4),rank=i,eligible_segments=len(elig)))
write('step30_career_scorecard.csv',all_scores);write('step30_scorecard_sensitivity.csv',ranks)
# Segment-specific competency evidence for learning plans. Tableau overlaps BI and is not separately weighted.
bench=read(O/'step28_expanded_competency_benchmark.csv')
bench=[x for x in bench if x['competency']!='Tableau'];assert len(bench)==11
skillrows=[]
for fam in families:
    g=[x for x in r if x['expanded_family']==fam]
    sets=[set(json.loads(x['skills'])) for x in g if int(x['skill_count'])>0]
    local=[]
    for x in bench:
        labels=set(x['included_source_labels'].split(' | '));n=sum(bool(t&labels) for t in sets)
        local.append(dict(family=fam,competency=x['competency'],count=n,covered_n=len(sets),all_n=len(g),covered_share=round(n/len(sets),6) if sets else ''))
    total=sum(x['count'] for x in local)
    for x in local:x['learning_weight']=round(x['count']/total,8) if total and len(sets)>=3 else ''
    skillrows.extend(local)
write('step30_segment_skill_benchmark.csv',skillrows)
assert sum(x['records'] for x in all_scores if x['view']=='Combined')==91
assert sum(x['salary_n'] for x in all_scores if x['view']=='Combined')==57
assert sum(x['experience_n'] for x in all_scores if x['view']=='Combined')==72
assert sum(x['skill_covered_n'] for x in all_scores if x['view']=='Combined')==76
summary={'reference_anchors':{'volume_max_records':max_n,'pay_low_usd':100000,'pay_high_usd':300000,'experience_proxy':'share of reviewed relevant year statements with ordinary-route stated value/lower bound <=2'},'minimum_evidence':{'records':5,'salary_n':3,'experience_n':3,'segment_skill_covered_n':3},'weights':{k:dict(zip(['volume','pay','experience_proxy'],v)) for k,v in scenarios.items()},'combined_scores':[x for x in all_scores if x['view']=='Combined'],'rankings':ranks,'policy':'Analyst-selected descriptive preference weights and fixed anchors; not probabilities, verified vacancy counts, job eligibility or causal predictions. Salary and experience medians suppressed for fewer than 3 records; unknown not imputed. Title markers, coverage and employer concentration reported separately. Do not equate preferred/degree-conditional experience with eligibility. Individual skill-fit not scored without consented real input.'}
(O/'step30_scorecard_summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf8')
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def save(fig,n):
    p=F/(n+'.svg');fig.savefig(p,bbox_inches='tight');plt.close(fig);p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
base=[x for x in all_scores if x['view']=='Combined']
rank=[x for x in ranks if x['view']=='Combined' and x['scenario']=='Balanced'][::-1]
fig,ax=plt.subplots(figsize=(9,4.8));bars=ax.barh([x['family'] for x in rank],[x['score'] for x in rank],color='#386c91');ax.bar_label(bars,fmt='%.1f',padding=4);ax.set_xlim(0,100);ax.set_xlabel('Descriptive opportunity score (0-100)');ax.set_title('Balanced preference scorecard',loc='left',weight='bold');fig.text(.02,.015,'Only evidence-eligible segments shown; score is not probability of employment.',fontsize=9);fig.tight_layout(rect=[0,.06,1,1]);save(fig,'balanced')
fig,ax=plt.subplots(figsize=(10,6));y=list(range(len(base)))
for j,(k,col) in enumerate([('salary_n','#386c91'),('experience_n','#70a99a'),('skill_covered_n','#d29b53')]):
    ax.barh([i+(j-1)*.25 for i in y],[100*x[k]/x['records'] for x in base],height=.25,color=col,label=k.replace('_n','').replace('_',' '))
ax.set_yticks(y,[x['family'] for x in base]);ax.set_xlim(0,105);ax.set_xlabel('Coverage (% of segment records)');ax.legend(loc='lower right');ax.set_title('Evidence coverage by career segment',loc='left',weight='bold');fig.tight_layout();save(fig,'coverage')
fig,ax=plt.subplots(figsize=(10,6));cols=list(scenarios);lookup={(x['family'],x['scenario']):x['rank'] for x in ranks if x['view']=='Combined'}
for x in base:
    if (x['family'],'Balanced') in lookup:ax.plot(range(len(cols)),[lookup[(x['family'],c)] for c in cols],marker='o',label=x['family'])
ax.set_xticks(range(len(cols)),cols,rotation=12);ax.set_ylabel('Rank (1 = highest)');ax.invert_yaxis();ax.set_title('Preference-weight rank sensitivity',loc='left',weight='bold');ax.legend(bbox_to_anchor=(1.02,1),loc='upper left',fontsize=8);fig.tight_layout();save(fig,'rank_sensitivity')
print(json.dumps({'combined':base,'rankings':[x for x in ranks if x['scenario']=='Balanced'],'eligible_by_view':dict(Counter(x['view'] for x in ranks if x['scenario']=='Balanced'))},indent=2))
