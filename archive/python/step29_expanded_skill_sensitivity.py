from pathlib import Path
from collections import Counter
import csv,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];O=R/'outputs';F=R/'figures/expanded_qa'
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
r=read(R/'data/interim/career_market_panel_expanded_reviewed.csv')
b=read(O/'step28_expanded_competency_benchmark.csv')
assert len(r)==91
g=[x for x in r if x['employer'] not in ('Roblox','Strava')]
def skills(x):return set(json.loads(x['skills']))
n=sum(bool(skills(x)) for x in g)
assert len(g)==48 and n>0
out=[]
for x in b:
 aliases=set(x['included_source_labels'].split(' | '));m=sum(bool(skills(y)&aliases) for y in g)
 out.append(dict(competency=x['competency'],combined_count=int(x['combined_count']),combined_covered_n=76,latest_link_count=int(x['latest_link_count']),latest_link_covered_n=65,excluding_two_count=m,excluding_two_covered_n=n,excluding_two_all_n=len(g)))
with (O/'step29_expanded_skill_sensitivity.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
items=out[::-1];y=list(range(len(items)))
fig,ax=plt.subplots(figsize=(9,7))
for j,(prefix,col) in enumerate([('combined','#386c91'),('latest_link','#d29b53'),('excluding_two','#70a99a')]):
 ax.barh([v+(j-1)*.25 for v in y],[100*x[prefix+'_count']/x[prefix+'_covered_n'] for x in items],height=.25,color=col,label=prefix.replace('_',' ')+' (n='+str(items[0][prefix+'_covered_n'])+')')
ax.set_yticks(y,[x['competency'] for x in items]);ax.set_xlim(0,105);ax.set_xlabel('% of units with extracted skills');ax.legend(loc='lower right');ax.set_title('Expanded skill sensitivity',loc='left',weight='bold')
fig.text(.02,.015,'Combined, latest canonical link and excluding Roblox/Strava; conditional on skill coverage.',fontsize=9)
fig.tight_layout(rect=[0,.05,1,1]);p=F/'skill_sensitivity.svg';fig.savefig(p,bbox_inches='tight');plt.close(fig);p.write_text('\n'.join(x.rstrip() for x in p.read_text().splitlines())+'\n')
print(json.dumps(out,indent=2))
