#!/usr/bin/env python3
"""Step 31: six evidence-based criteria; 50/30/20 graduate-first MCDA.
Uses only the reviewed 91-posting panel. Outputs aggregates, never personal data.
"""
from pathlib import Path
from collections import Counter,defaultdict
from statistics import median,mean
import csv,json,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];O=R/'outputs';F=R/'figures/graduate_mcda';F.mkdir(parents=True,exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,data):
    with (O/name).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
rows=read(R/'data/interim/career_market_panel_expanded_reviewed.csv')
assert len(rows)==91 and len({r['source_id'] for r in rows})==91
families=sorted({r['expanded_family'] for r in rows});assert len(families)==9
bylink=defaultdict(list)
for r in rows:
    if r['canonical_url']:bylink[r['canonical_url']].append(r)
latest=[max(g,key=lambda r:(r['posted'],r['source_id'])) for g in bylink.values()]
other=[r for r in rows if r['employer'] not in ('Roblox','Strava')]
assert len(latest)==77 and len(other)==48
views={'Combined':rows,'Latest link':latest,'Exclude Roblox and Strava':other}
bench=[r for r in read(O/'step28_expanded_competency_benchmark.csv') if r['competency']!='Tableau']
assert len(bench)==11
aliases=[set(r['included_source_labels'].split(' | ')) for r in bench]
def group(g,f):return [r for r in g if r['expanded_family']==f]
def skillvec(g,threshold=1):
    sets=[set(json.loads(r['skills'])) for r in g if int(r['skill_count'])>0]
    if len(sets)<3:return None,len(sets)
    counts=[sum(bool(s&a) for s in sets) for a in aliases]
    vec=[c/len(sets) if c>=threshold else 0 for c in counts]
    return (vec if any(vec) else None),len(sets)
def cos(a,b):
    if a is None or b is None:return None
    return sum(x*y for x,y in zip(a,b))/math.sqrt(sum(x*x for x in a)*sum(y*y for y in b))
refs={t:{f:skillvec(group(rows,f),t)[0] for f in families} for t in (1,2)}
assert sum(v is not None for v in refs[1].values())==8
def transfer(g,f,t=1):
    v,n=skillvec(g,t)
    scores=[cos(v,b) for k,b in refs[t].items() if k!=f and b is not None]
    scores=[x for x in scores if x is not None]
    return (100*mean(scores) if scores else None),len(scores),n
matrix=[]
for t in (1,2):
    for f in families:
        for k in families:
            sim=cos(refs[t][f],refs[t][k])
            matrix.append(dict(min_mentions=t,from_family=f,to_family=k,cosine=round(sim,8) if sim is not None else ''))
write('step31_skill_similarity.csv',matrix)
refmax=max(len({r['canonical_url'] for r in group(rows,f) if r['canonical_url']}) for f in families)
dims=('accessibility','opportunity','diversity','transferability','compensation','flexibility')
weights={'Default 50-30-20':(.25,.15,.10,.30,.15,.05),'Accessibility emphasis':(.35,.10,.05,.30,.15,.05),'Opportunity emphasis':(.15,.25,.10,.30,.15,.05),'Benefits emphasis within 20%':(.25,.15,.10,.30,.10,.10),'Employment 60-25-15 sensitivity':(.30,.20,.10,.25,.10,.05),'Development 40-40-20 sensitivity':(.20,.12,.08,.40,.15,.05)}
def rnd(x):return round(x,6) if x is not None else ''
def clip(x):return min(100,max(0,x))
def compute(g,f):
    n=len(g)
    y=[r for r in g if r['reviewed_years']!='']
    low=[r for r in y if int(r['reviewed_years'])<=2 and r['title_seniority']!='advanced_title']
    unknown_nonadvanced=sum(r['reviewed_years']=='' and r['title_seniority']!='advanced_title' for r in g)
    p=[float(r['salary_mid_usd']) for r in g if r['salary_mid_usd']!='']
    sp=[r for r in low if r['salary_mid_usd']!='']
    k=[r for r in g if r['work_arrangement'] in ('Remote','Hybrid','On-site')]
    flex=sum(r['work_arrangement'] in ('Remote','Hybrid') for r in k)
    emp=Counter(r['employer'] for r in g);hhi=sum((v/n)**2 for v in emp.values()) if n else None
    links=len({r['canonical_url'] for r in g if r['canonical_url']})
    t,comparators,skills=transfer(g,f);t2,c2,_=transfer(g,f,2)
    pm=median(p) if len(p)>=3 else None
    # Accessibility is conditional on reviewed years. Unknowns separately bounded.
    a=100*len(low)/len(y) if len(y)>=3 else None
    o=100*links/refmax if n else None
    d=100*(1-hhi) if n else None
    s=clip((pm-100000)/200000*100) if pm is not None else None
    fl=100*flex/len(k) if len(k)>=3 else None
    vals=(a,o,d,t,s,fl)
    reasons=[]
    if n<5:reasons.append('fewer_than_5_postings')
    for key,v in zip(dims,vals):
        if v is None:reasons.append('insufficient_'+key)
    z=dict(records=n,experience_n=len(y),short_nonadvanced_n=len(low),unknown_nonadvanced_n=unknown_nonadvanced,
      accessibility_lower=rnd(100*len(low)/n if n else None),accessibility_upper=rnd(100*(len(low)+unknown_nonadvanced)/n if n else None),
      canonical_links=links,missing_link_n=sum(not r['canonical_url'] for r in g),employer_labels=len(emp),hhi=rnd(hhi),
      skill_covered_n=skills,transfer_comparators=comparators,strict_transfer_comparators=c2,strict_transferability=rnd(t2),
      salary_n=len(p),salary_median_usd=rnd(pm),short_candidate_salary_n=len(sp),
      mode_n=len(k),remote_hybrid_n=flex,flexibility_lower=rnd(100*flex/n if n else None),flexibility_upper=rnd(100*(flex+n-len(k))/n if n else None),
      advanced_title_n=sum(r['title_seniority']=='advanced_title' for r in g),
      status='eligible' if not reasons else '; '.join(reasons))
    z.update({key:rnd(v) for key,v in zip(dims,vals)})
    # Group-level subscores only when component evidence exists. No renormalization over missing data.
    z['employment_50_subscore']=rnd((.25*a+.15*o+.10*d)/.50 if all(v is not None for v in (a,o,d)) else None)
    z['development_30_subscore']=rnd(t)
    z['benefits_20_subscore']=rnd((.15*s+.05*fl)/.20 if s is not None and fl is not None else None)
    z['default_score']=rnd(sum(w*v for w,v in zip(weights['Default 50-30-20'],vals)) if not reasons else None)
    # Alternative missingness bounds, conditional on eligible segments, fixed other dimensions.
    if not reasons:
        fixed=.15*o+.10*d+.30*t+.15*s
        z['default_lower_proxy']=rnd(fixed+.25*z['accessibility_lower']+.05*z['flexibility_lower'])
        z['default_upper_proxy']=rnd(fixed+.25*z['accessibility_upper']+.05*z['flexibility_upper'])
    else:z['default_lower_proxy']=z['default_upper_proxy']=''
    return z
allr=[];ranking=[]
for view,g in views.items():
    local=[dict(view=view,family=f,**compute(group(g,f),f)) for f in families]
    allr+=local
    for scenario,w in weights.items():
        assert abs(sum(w)-1)<1e-9
        eligible=[(sum(x*float(z[k]) for x,k in zip(w,dims)),z) for z in local if z['status']=='eligible']
        for rank,(v,z) in enumerate(sorted(eligible,key=lambda x:(-x[0],x[1]['family'])),1):
            ranking.append(dict(view=view,scenario=scenario,family=z['family'],score=round(v,6),rank=rank,eligible_segments=len(eligible)))
    # Keep alternate skill threshold as a separate sensitivity, no silent changes to default.
    eligible=[(sum(w*float(z[k]) for w,k in zip(weights['Default 50-30-20'],dims) if k!='transferability')+.30*float(z['strict_transferability']),z) for z in local if z['status']=='eligible' and z['strict_transferability']!='']
    for rank,(v,z) in enumerate(sorted(eligible,key=lambda x:(-x[0],x[1]['family'])),1):
        ranking.append(dict(view=view,scenario='Strict skill mentions >=2',family=z['family'],score=round(v,6),rank=rank,eligible_segments=len(eligible)))
write('step31_mcda_scorecard.csv',allr);write('step31_mcda_sensitivity.csv',ranking)
base=[r for r in allr if r['view']=='Combined']
for key,expected in [('records',91),('experience_n',72),('short_nonadvanced_n',8),('salary_n',57),('short_candidate_salary_n',5),('mode_n',45),('remote_hybrid_n',14),('skill_covered_n',76),('canonical_links',77)]:
    assert sum(r[key] for r in base)==expected,(key,expected)
summary=dict(dimensions=list(dims),weights={k:dict(zip(dims,v)) for k,v in weights.items()},reference_max_links=refmax,
  reference_skill_families={str(t):[f for f,v in refs[t].items() if v is not None] for t in refs},
  gates={'postings':5,'experience':3,'pay':3,'mode':3,'skill':3},views={k:len(g) for k,g in views.items()},combined=base,rankings=ranking,
  policy='Employment 50%, development proxy 30%, benefits 20%. Accessibility is a short-experience/nonadvanced-title signal, not eligibility. Opportunities are canonical links, not open vacancies. Skill transferability is mean cosine against other fixed full-panel skill profiles, not observed career transitions or forecast. Pay uses all eligible salaries, not graduate starting pay. Flexibility is known-mode share, not a personal preference. No composite if a criterion lacks evidence or n<5. Unknown-data bounds vary only accessibility and flexibility; not confidence intervals.')
(O/'step31_mcda_summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf8')
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
def save(fig,name):
    p=F/(name+'.svg');fig.savefig(p,bbox_inches='tight');plt.close(fig);p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
eligible=sorted([x for x in base if x['status']=='eligible'],key=lambda x:x['default_score'])
fig,ax=plt.subplots(figsize=(9,5));bottom=[0]*len(eligible)
for label,k,w,c in [('Employment (50%)','employment_50_subscore',.5,'#386c91'),('Development proxy (30%)','development_30_subscore',.3,'#70a99a'),('Benefits (20%)','benefits_20_subscore',.2,'#d29b53')]:
    values=[x[k]*w for x in eligible];ax.barh([x['family'] for x in eligible],values,left=bottom,label=label,color=c);bottom=[a+b for a,b in zip(bottom,values)]
for i,x in enumerate(eligible):ax.text(bottom[i]+1,i,f"{x['default_score']:.1f}",va='center')
ax.set_xlim(0,100);ax.set_xlabel('Weighted points (0–100)');ax.legend(loc='lower right');ax.set_title('Graduate-first career scorecard',loc='left',weight='bold');fig.tight_layout();save(fig,'scorecard')
fs=[f for f,v in refs[1].items() if v is not None];fig,ax=plt.subplots(figsize=(9,7))
im=ax.imshow([[cos(refs[1][f],refs[1][k]) for k in fs] for f in fs],vmin=0,vmax=1,cmap='Blues')
labels=[f.split(': ',1)[1] for f in fs];ax.set_xticks(range(len(fs)),labels,rotation=50,ha='right');ax.set_yticks(range(len(fs)),labels)
for i,f in enumerate(fs):
    for j,k in enumerate(fs):
        v=cos(refs[1][f],refs[1][k]);ax.text(j,i,f'{v:.2f}',ha='center',va='center',color='white' if v>.6 else 'black',fontsize=8)
fig.colorbar(im,ax=ax,label='Cosine similarity');ax.set_title('Skill-profile similarity (eight evidence-eligible segments)',loc='left',weight='bold');fig.tight_layout();save(fig,'skill_similarity')
fig,ax=plt.subplots(figsize=(9,5));y=range(len(eligible))
for i,x in enumerate(eligible):
    ax.plot([x['default_lower_proxy'],x['default_upper_proxy']],[i,i],color='#70a99a',linewidth=5,solid_capstyle='round');ax.scatter(x['default_score'],i,color='#386c91',zorder=3)
ax.set_yticks(list(y),[x['family'] for x in eligible]);ax.set_xlim(0,100);ax.set_xlabel('Score with extreme unknown accessibility/flexibility assumptions');ax.set_title('Missing-data sensitivity (not confidence intervals)',loc='left',weight='bold');fig.tight_layout();save(fig,'missingness')
print(json.dumps({'refmax':refmax,'base':base,'default_ranks':[x for x in ranking if x['scenario']=='Default 50-30-20'],'strict_ranks':[x for x in ranking if x['view']=='Combined' and x['scenario']=='Strict skill mentions >=2']},indent=2))
