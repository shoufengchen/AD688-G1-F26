#!/usr/bin/env python3
"""Calculate private team skill gaps from actual consented self-assessments.
Copy the blank template once per member, concatenate rows into the private input.
No scores are generated in the absence of input. Never publish member-level data.
"""
from pathlib import Path
from collections import defaultdict
import csv, math, sys, statistics
R=Path(__file__).resolve().parents[1]
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
bench=read(R/'outputs/step28_expanded_competency_benchmark.csv')
# Exclude Tableau from weighting because it is already covered by BI.
scored=[r for r in bench if r['competency']!='Tableau']
targets={r['competency']:3 for r in scored}
weights={r['competency']:int(r['combined_count'])/sum(int(t['combined_count']) for t in scored) for r in scored}
def evaluate(rows):
    members=defaultdict(dict)
    for r in rows:
        member=r['member_id'].strip(); skill=r['competency'].strip()
        if not member or not r['self_rating_1_to_5'].strip():raise ValueError('Incomplete member ID or rating; missing is not zero')
        if r['consent_for_team_analysis'].strip().lower()!='yes':raise ValueError('Consent required for team analysis')
        if skill not in targets or skill in members[member]:raise ValueError('Unknown or duplicate competency')
        rating=int(r['self_rating_1_to_5'])
        if not 1<=rating<=5:raise ValueError('Rating must be an integer 1-5')
        members[member][skill]=rating
    if not members:raise ValueError('No completed assessments')
    result=[]
    for member,ratings in members.items():
        if set(ratings)!=set(targets):raise ValueError('Complete all scored competencies for '+member)
        for skill,target in targets.items():
            gap=max(0,target-ratings[skill])
            result.append(dict(member_id=member,competency=skill,rating=ratings[skill],learning_target=target,positive_gap=gap,demand_weight=weights[skill],weighted_gap=gap*weights[skill]))
    return result
def main():
    inp=R/'data/interim/team_skill_assessments.csv'
    if not inp.exists():
        print('PENDING: no real team assessments; no scores or heatmap generated.');return
    out=R/'data/interim';rows=evaluate(read(inp))
    with (out/'team_skill_gaps.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    people=sorted({x['member_id'] for x in rows})
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    skills=list(targets)
    matrix=[[next(x['rating'] for x in rows if x['member_id']==p and x['competency']==s) for s in skills] for p in people]
    fig,ax=plt.subplots(figsize=(13,max(3,len(people)*.65+2)))
    im=ax.imshow(matrix,vmin=1,vmax=5,cmap='YlGnBu',aspect='auto')
    ax.set_xticks(range(len(skills)),skills,rotation=55,ha='right');ax.set_yticks(range(len(people)),people)
    for i,row in enumerate(matrix):
        for j,v in enumerate(row):ax.text(j,i,str(v),ha='center',va='center',color='white' if v>=4 else 'black')
    fig.colorbar(im,ax=ax,label='Self-rated proficiency (1-5)');fig.tight_layout();fig.savefig(out/'team_skill_heatmap.png',dpi=150);plt.close(fig)
    print('Private gap table and heatmap generated for',len(people),'consented members; do not publish without explicit approval.')
if __name__=='__main__':main()
