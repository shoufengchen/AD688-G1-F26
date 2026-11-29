#!/usr/bin/env python3
"""Step 25: verify stored salary-source text and manually reviewed experience.
Do not publish raw advertisements, source URLs, job IDs or individual pay amounts.
"""
from pathlib import Path
from collections import Counter
import csv,json,re,runpy,math
import pyarrow.dataset as ds

R=Path(__file__).resolve().parents[1]
O=R/'outputs'
p=runpy.run_path(str(R/'scripts/step23_fulltime_source_qa.py'))
records=p['records']; by_url=p['by_url']
assert len(records)==28 and len(by_url)==23
ids={r['id_private'] for r in records}
fields=['ID','BODY','HTML_DESCRIPTION_TEXT','SALARIES']
sources={}
dataset=ds.dataset([str(x) for x in sorted((Path.home()/'Jobs_2026').glob('jobs_2026_part_*.parquet'))],format='parquet')
for batch in dataset.scanner(columns=fields,filter=ds.field('V3_EMPLOYER_NAICS_CODE')=='513210',batch_size=1024).to_batches():
    for r in batch.to_pylist():
        if str(r['ID']) in ids:sources[str(r['ID'])]=r
assert set(sources)==ids
# Independently read the saved ad text; general relevant experience only,
# not tool-specific tenure, benefit vesting or company history. FT-009
# explicitly conditions its 2+ years on a master's degree.
review={1:(1,'range_1_to_3_ideal'),6:(5,'combined_experience'),9:(2,'masters_conditional'),10:(8,'industry'),11:(5,'industry'),12:(5,'industry'),13:(4,'role_specific'),14:(5,'industry'),15:(5,'industry'),16:(5,'industry'),17:(5,'industry'),18:(5,'industry'),19:(8,'industry'),20:(3,'range_3_to_5'),21:(5,'domain'),22:(5,'domain'),23:(5,'domain'),24:(5,'domain'),25:(5,'domain'),26:(4,'fulltime'),27:(3,'work'),28:(2,'at_least')}
def norm(x):return re.sub(r'\s+',' ',str(x or '')).strip().casefold()
def evidence(r,s):
    if r['pay_status']!='usd_annual_structurally_comparable':return 'excluded_prior_structural_gate'
    e=r['salary_extraction_evidence_private']
    e=json.loads(e) if isinstance(e,str) else e
    target=(r['salary_mid_private'],r['salary_low_private'],r['salary_high_private'])
    hits=set()
    for v in e.get('options',[]):
        vals=tuple(v.get(k) for k in ('normalized_salary','normalized_salary_min','normalized_salary_max'))
        if vals!=target or v.get('currency')!='USD' or v.get('frequency')!='year' or v.get('normalization_status')!='annual_unchanged' or v.get('review_flags'):continue
        snippet=norm(v.get('evidence'))
        if not snippet:continue
        nums=[float(t.replace(',','')) for t in re.findall(r'\d[\d,]*(?:\.\d+)?',snippet)]
        if not (target[1] in nums and target[2] in nums):continue
        src=v.get('source','')
        if src=='BODY' and snippet in norm(s['BODY']):hits.add('body')
        m=re.fullmatch(r'SALARIES\[(\d+)\]\.text',src)
        if m:
            raw=s['SALARIES']
            try:
                entries=json.loads(raw) if isinstance(raw,str) else raw
                item=entries[int(m.group(1))]
                if snippet in norm(item.get('text')):hits.add('structured')
            except (TypeError,ValueError,IndexError,KeyError,AttributeError):pass
    if 'body' in hits:return 'stored_body_text_match'
    if 'structured' in hits:return 'stored_salary_field_match'
    return 'source_text_not_reconciled'
rows=[]
for r in records:
    ref=r['audit_ref']; idx=int(ref.split('-')[1]); s=sources[r['id_private']]
    pay=evidence(r,s)
    years,kind=review.get(idx,(None,'no_explicit_general_years_reviewed'))
    if years is not None:
        # Guard manual decision against changed source text and ref ordering.
        pat=rf'\b{years}\s*(?:\+|[-–]\s*\d{{1,2}})?\s*(?:years?|yrs?)\b'
        assert re.search(pat,r['body_private'],re.I),(ref,years)
    rows.append(dict(audit_ref=ref,employer=r['employer'],category=r['category'],title=r['title'],salary_source_status=pay,experience_years_reviewed=years,experience_context=kind,title_seniority=r['seniority']))
def write_csv(name,rows):
    with (O/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
write_csv('step25_source_evidence_flags.csv',rows)
verified={x['audit_ref'] for x in rows if x['salary_source_status'] in ('stored_body_text_match','stored_salary_field_match')}
link_verified=sum(any(x['audit_ref'] in verified for x in g) for g in by_url.values())
link_latest_verified=sum(max(g,key=lambda x:(x['date'],x['audit_ref']))['audit_ref'] in verified for g in by_url.values())
counts=Counter(x['employer'] for x in rows)
paycounts=Counter(x['employer'] for x in rows if x['audit_ref'] in verified)
exp=Counter(str(x['experience_years_reviewed']) if x['experience_years_reviewed'] is not None else 'not_determined' for x in rows)
summary={'primary_source_postings':len(rows),'canonical_link_groups':len(by_url),'adjacent_candidate_postings':63,
 'salary_source_status':dict(Counter(x['salary_source_status'] for x in rows)),
 'source_text_reconciled_records':len(verified),'links_with_any_reconciled_salary':link_verified,'latest_links_with_reconciled_salary':link_latest_verified,
 'manual_general_experience_years':dict(exp),'manual_experience_evidence_records':len(review),
 'experience_at_least_3_years_records':sum(x['experience_years_reviewed'] is not None and x['experience_years_reviewed']>=3 for x in rows),
 'employer_source_posting_counts':dict(counts),'salary_reconciled_employer_counts':dict(paycounts),
 'career_family_counts':dict(Counter(x['category'] for x in rows)),
 'policy':'Freeze only the operational posting-level descriptive scope (28 direct records, 63 adjacent separate); 23 canonical URLs are a sensitivity denominator, not vacancies. No sector-wide inference, entry-level share, state analysis or regression. Pay source matching verifies the stored dataset, not live employer pages or base/total comparability.'}
(O/'step25_source_evidence_summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
