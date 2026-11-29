#!/usr/bin/env python3
"""M03 Step 27: job-posting skill evidence, not inferred proficiency.
Read restricted cleaned panel on EC2; publish only aggregated label counts.
"""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]; O=R/'outputs'; F=R/'figures'/'skill_gap'
F.mkdir(parents=True,exist_ok=True)
rows=list(csv.DictReader((R/'data/interim/career_market_panel.csv').open(encoding='utf-8')))
assert len(rows)==91 and len({x['source_id'] for x in rows})==91
def labels(r):return {str(s).strip() for s in json.loads(r['skills']) if str(s).strip()}
def count(g):return Counter(s for r in g for s in labels(r))
p=[r for r in rows if r['cohort']=='Primary']; a=[r for r in rows if r['cohort']=='Adjacent']
assert (len(p),len(a))==(28,63)
links=defaultdict(list)
for r in p:links[r['canonical_url']].append(r)
assert len(links)==23 and '' not in links
latest=[max(g,key=lambda r:(r['posted'],r['audit_ref'])) for g in links.values()]
other=[r for r in p if r['employer'] not in ('Roblox','Strava')]
groups={'primary':p,'adjacent':a,'latest_link':latest,'excluding_roblox_strava':other}
counts={k:count(g) for k,g in groups.items()}
coverage={k:{'all':len(g),'covered':sum(bool(labels(r)) for r in g),'distinct_labels':len(counts[k])} for k,g in groups.items()}
assert coverage['primary']['covered']==23 and coverage['adjacent']['covered']==53
raw=[]
for label in sorted(set(counts['primary'])|set(counts['adjacent']),key=lambda x:(-counts['primary'][x],-counts['adjacent'][x],x.casefold())):
    row={'label':label}
    for k in groups:
        n=counts[k][label]; row[k+'_count']=n;row[k+'_covered_n']=coverage[k]['covered'];row[k+'_all_n']=coverage[k]['all']
    raw.append(row)
def write(name,records):
    with (O/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
write('step27_raw_skill_frequency.csv',raw)
# Curated non-exhaustive competencies: union across explicit labels per posting.
# No keyword substring guessing and no summing overlapping labels.
mapping={
 'SQL':['SQL (Programming Language)'],
 'Python':['Python (Programming Language)'],
 'Data science':['Data Science'],
 'Causal inference':['Causal Inference'],
 'Experimentation and A/B testing':['Experimentation','A/B Testing','Experimental Design','Test Design'],
 'Statistical analysis and modeling':['Statistical Modeling','Statistical Analysis','Statistical Inference','Statistical Methods','Regression Analysis','Statistics','Statistical Programming'],
 'Machine learning':['Machine Learning','Deep Learning'],
 'Data engineering':['Data Engineering','Data Pipelines','Data Infrastructure','Big Data','Data Processing'],
 'Product analytics and strategy':['Product Analytics','Product Strategy','Product Management','Product Engineering','Business Metrics','User Segmentation'],
 'BI and visualization':['Business Intelligence','Business Intelligence Tools','Data Visualization','Tableau (Business Intelligence Software)'],
 'Excel':['Microsoft Excel'],
 'Tableau':['Tableau (Business Intelligence Software)']}
# Tableau overlaps BI deliberately; do not sum competency frequencies.
competencies=[]
for skill,aliases in mapping.items():
    c={'competency':skill,'included_source_labels':' | '.join(aliases)}
    for k,g in groups.items():
        n=sum(bool(labels(r)&set(aliases)) for r in g)
        c[k+'_count']=n;c[k+'_covered_n']=coverage[k]['covered'];c[k+'_all_n']=coverage[k]['all']
        c[k+'_covered_share']=round(n/coverage[k]['covered'],6)
    competencies.append(c)
competencies.sort(key=lambda r:(-r['primary_count'],r['competency']))
write('step27_competency_benchmark.csv',competencies)
summary={'coverage':coverage,'primary_top_raw_labels':[{'label':x['label'],'count':x['primary_count']} for x in raw if x['primary_count']][:15],
 'competencies':competencies,'policy':'One mention per posting per label or competency; no imputation for empty skills. Conditional covered shares are not full-market demand. Groups overlap, so never sum competency percentages. Adjacent and latest-link units are separate sensitivity views. Source skill labels may reflect extraction rather than mandatory requirements. Proficiency targets are proposed learning goals, not measured employer ratings.'}
(O/'step27_skill_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def save(fig,name):
    path=F/(name+'.svg');fig.savefig(path,bbox_inches='tight');plt.close(fig)
    path.write_text('\n'.join(x.rstrip() for x in path.read_text(encoding='utf-8').splitlines())+'\n',encoding='utf-8')
top=summary['primary_top_raw_labels'][:12][::-1]
fig,ax=plt.subplots(figsize=(9,6));bars=ax.barh([x['label'] for x in top],[x['count'] for x in top],color='#386c91')
ax.bar_label(bars,padding=4);ax.set_xlim(0,25);ax.set_xlabel('Source posting records');ax.set_title('Most frequent extracted skill labels',loc='left',weight='bold')
fig.text(.02,.015,'Primary: 28 records; 23 contain skill labels. Missing labels are not negative evidence.',fontsize=9)
fig.tight_layout(rect=[0,.05,1,1]);save(fig,'top_raw_skills')
items=competencies[::-1];y=list(range(len(items)))
fig,ax=plt.subplots(figsize=(9,6.8))
for j,(k,c) in enumerate([('primary','#386c91'),('adjacent','#70a99a')]):
    ax.barh([v+(j-.5)*.34 for v in y],[100*x[k+'_covered_share'] for x in items],height=.34,color=c,label=k.title()+' (covered n='+str(coverage[k]['covered'])+')')
ax.set_yticks(y,[x['competency'] for x in items]);ax.set_xlim(0,105);ax.set_xlabel('% of postings with extracted skills');ax.legend(loc='lower right');ax.set_title('Competency signals: direct vs adjacent',loc='left',weight='bold')
fig.text(.02,.015,'Overlapping competency groups; separate cohorts; not mandatory employer requirements.',fontsize=9)
fig.tight_layout(rect=[0,.05,1,1]);save(fig,'competency_comparison')
fig,ax=plt.subplots(figsize=(9,6.8))
for j,(k,c) in enumerate([('primary','#386c91'),('latest_link','#d29b53'),('excluding_roblox_strava','#70a99a')]):
    ax.barh([v+(j-1)*.25 for v in y],[100*x[k+'_covered_share'] for x in items],height=.25,color=c,label=k.replace('_',' ')+' (n='+str(coverage[k]['covered'])+')')
ax.set_yticks(y,[x['competency'] for x in items]);ax.set_xlim(0,105);ax.set_xlabel('% of units with extracted skills');ax.legend(loc='lower right',fontsize=8);ax.set_title('Skill-demand sensitivity to links and employers',loc='left',weight='bold')
fig.text(.02,.015,'Latest records per canonical link; employer exclusion is a small-sample sensitivity only.',fontsize=9)
fig.tight_layout(rect=[0,.05,1,1]);save(fig,'skill_sensitivity')
print(json.dumps(summary,indent=2,ensure_ascii=False))
