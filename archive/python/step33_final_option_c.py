from pathlib import Path
import csv,json,math,itertools,collections
R=Path('.');O=R/'outputs'
def read(n):
 with (O/n).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def write(n,rows):
 with (O/n).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
s=json.loads((O/'step31_mcda_summary.json').read_text())
a=read('step31_mcda_scorecard.csv');r=read('step31_mcda_sensitivity.csv')
w=s['weights']['Default 50-30-20'];dims=s['dimensions']
base={x['family']:x for x in a if x['view']=='Combined'}
assert len(base)==9 and sum(int(x['records']) for x in base.values())==91
components=[]
for f,x in base.items():
 z={'family':f,'records':int(x['records']),'status':x['status']}
 z.update({k+'_weighted_points':round(float(x[k])*w[k],6) if x[k] else '' for k in dims})
 z['default_score']=x['default_score']
 z['employment_points']=round(sum(float(z[k+'_weighted_points']) for k in dims[:3]),6) if all(x[k] for k in dims[:3]) else ''
 z['development_points']=z['transferability_weighted_points']
 z['benefit_points']=round(sum(float(z[k+'_weighted_points']) for k in dims[4:]),6) if all(x[k] for k in dims[4:]) else ''
 components.append(z)
write('step33_score_contributions.csv',components)
def ranks(v,sc):
 return {x['family']:int(x['rank']) for x in r if x['view']==v and x['scenario']==sc}
reference=ranks('Combined','Default 50-30-20')
comparisons=[]
for view in s['views']:
 for scenario in list(s['weights'])+['Strict skill mentions >=2']:
  q=ranks(view,scenario);common=set(q)&set(reference)
  # Kendall concordance on common ranked segments, not on incomparable rank positions.
  pairs=list(itertools.combinations(sorted(common),2))
  agree=sum((reference[x]-reference[y])*(q[x]-q[y])>0 for x,y in pairs)
  comparisons.append(dict(view=view,scenario=scenario,scoreable=len(q),common_with_default=len(common),comparable_pairs=len(pairs),concordant_pairs=agree,pair_order_agreement=round(agree/len(pairs),6) if pairs else '',top_segment=min(q,key=q.get) if len(q)>=2 else '',top_comparison_meaningful='yes' if len(q)>=2 else 'no'))
write('step33_rank_robustness.csv',comparisons)
ranked=sorted([x for x in components if x['default_score']],key=lambda x:-float(x['default_score']))
p=base[ranked[0]['family']];second=base[ranked[1]['family']]
bound_comparisons=[]
for x in ranked[1:]:
 y=base[x['family']]
 bound_comparisons.append(dict(reference_family=p['family'],comparison_family=y['family'],reference_lower=p['default_lower_proxy'],comparison_upper=y['default_upper_proxy'],lower_minus_upper=round(float(p['default_lower_proxy'])-float(y['default_upper_proxy']),6),reference_lower_exceeds_comparison_upper='yes' if float(p['default_lower_proxy'])>float(y['default_upper_proxy']) else 'no'))
write('step33_missingness_comparison.csv',bound_comparisons)
assert all(abs(sum(float(x[k+'_weighted_points']) for k in dims)-float(x['default_score']))<.000004 for x in ranked)
print('Components:',[(x['family'],x['employment_points'],x['development_points'],x['benefit_points'],x['default_score']) for x in ranked])
print('Agreement:',[(x['view'],x['scenario'],x['common_with_default'],x['pair_order_agreement']) for x in comparisons])
print('Bounds:',[(x['comparison_family'],x['lower_minus_upper']) for x in bound_comparisons])
