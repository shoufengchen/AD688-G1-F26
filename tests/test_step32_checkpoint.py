"""M04 regression checks for the published aggregate evidence and scope."""
import csv,json,math,re,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'outputs'
def rows(n):
    with (O/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
class TestGraduateCheckpoint(unittest.TestCase):
    def test_reviewed_cohort_scope(self):
        a=rows('step29_all_posting_qa.csv')
        m=json.loads((O/'reviewed_cohort_manifest.json').read_text())
        self.assertEqual(m['legacy_records']-m['excluded_records'],m['retained_records'])
        self.assertEqual(m['retained_records'],81)
        self.assertEqual(len(a),m['retained_records'])
        self.assertEqual(len({x['audit_ref'] for x in a}),len(a))
        self.assertEqual(sum(x['cohort']=='Primary' for x in a),m['direct_records'])
        self.assertEqual(sum(x['cohort']=='Adjacent' for x in a),m['adjacent_records'])
        self.assertEqual(m['pending_sampled_adjacent_candidates'],4)
    def test_scorecard_reconstruction(self):
        a=rows('step31_mcda_scorecard.csv')
        s=json.loads((O/'step31_mcda_summary.json').read_text(encoding='utf8'))
        w=s['weights']['Default 50-30-20'];keys=s['dimensions']
        self.assertAlmostEqual(sum(w[k] for k in keys[:3]),.5)
        self.assertAlmostEqual(w[keys[3]],.3)
        self.assertAlmostEqual(sum(w[k] for k in keys[4:]),.2)
        for view,n in s['views'].items():
            g=[x for x in a if x['view']==view]
            self.assertEqual(len(g),9)
            self.assertEqual(sum(int(x['records']) for x in g),n)
            for x in g:
                eligible=int(x['records'])>=5 and all(x[k] for k in keys)
                self.assertEqual(eligible,x['status']=='eligible')
                if eligible:self.assertAlmostEqual(sum(float(x[k])*w[k] for k in keys),float(x['default_score']),places=5)
                else:self.assertEqual(x['default_score'],'')
        self.assertEqual(s['cohort_version'],json.loads((O/'reviewed_cohort_manifest.json').read_text())['cohort_version'])
    def test_coverage_totals(self):
        a=[x for x in rows('step31_mcda_scorecard.csv') if x['view']=='Combined']
        market=json.loads((O/'step28_expanded_summary.json').read_text())
        cov=market['coverage']['Combined']
        flags=rows('step29_all_posting_qa.csv')
        def required(x):
            return bool(x['reviewed_years']) and not any(tag in x['experience_context'].casefold() for tag in ('preferred','ideal','conditional')) and 'conditional' not in x['listing_type_note']
        short=[x for x in flags if required(x) and int(x['reviewed_years'])<=2 and x['title_seniority']!='advanced_title']
        expected=dict(records=cov['n'],canonical_links=len(rows('step29_all_link_audit.csv')),experience_n=sum(required(x) for x in flags),short_nonadvanced_n=len(short),salary_n=cov['salary_reconciled'],short_candidate_salary_n=sum(x['pay_source_status'].startswith('stored_') for x in short),mode_n=cov['known_arrangement'],remote_hybrid_n=sum(market['arrangement'].get(k,0) for k in ('Remote','Hybrid')),skill_covered_n=cov['skills'])
        for key,n in expected.items():self.assertEqual(sum(int(x[key]) for x in a),n,key)
    def test_population_accessibility_bounds(self):
        for x in rows('step31_mcda_scorecard.csv'):
            if x['accessibility']:
                self.assertAlmostEqual(float(x['accessibility']),100*int(x['short_nonadvanced_n'])/int(x['records']),places=5)
                self.assertLessEqual(float(x['accessibility_lower'])-1e-6,float(x['accessibility']))
                self.assertLessEqual(float(x['accessibility']),float(x['accessibility_upper'])+1e-6)
            if x['default_score']:
                self.assertLessEqual(float(x['default_lower_proxy'])-1e-5,float(x['default_score']))
                self.assertLessEqual(float(x['default_score']),float(x['default_upper_proxy'])+1e-5)
    def test_similarity_symmetric(self):
        a=rows('step31_skill_similarity.csv')
        self.assertEqual(len(a),162)
        lookup={(x['min_mentions'],x['from_family'],x['to_family']):x['cosine'] for x in a}
        for (t,f,k),v in lookup.items():
            self.assertEqual(v,lookup[t,k,f])
            if v:self.assertTrue(0<=float(v)<=1)
            if f==k and v:self.assertEqual(float(v),1)
    def test_sensitivity(self):
        a=rows('step31_mcda_sensitivity.csv')
        scorecard=rows('step31_mcda_scorecard.csv')
        summary=json.loads((O/'step31_mcda_summary.json').read_text())
        scenarios=list(summary['weights'])+['Strict skill mentions >=2']
        for view in summary['views']:
            for scenario in scenarios:
                expected={x['family'] for x in scorecard if x['view']==view and x['status']=='eligible' and (scenario!='Strict skill mentions >=2' or x['strict_transferability'])}
                actual={x['family'] for x in a if x['view']==view and x['scenario']==scenario}
                self.assertEqual(actual,expected)
        for v,s in {(x['view'],x['scenario']) for x in a}:
            g=sorted([x for x in a if x['view']==v and x['scenario']==s],key=lambda x:int(x['rank']))
            self.assertEqual([int(x['rank']) for x in g],list(range(1,len(g)+1)))
            self.assertTrue(all(float(x['score'])>=float(y['score']) for x,y in zip(g,g[1:])))
            self.assertTrue(all(int(x['eligible_segments'])==len(g) for x in g))
    def test_page_links_and_citations(self):
        pages=list(R.glob('*.qmd'))
        refs=set(re.findall(r'@\w+\{([^,]+),',(R/'references.bib').read_text(encoding='utf-8-sig')))
        for p in pages:
            s=p.read_text(encoding='utf-8-sig')
            for link in re.findall(r'\]\(([^)\s]+)\)',s):
                if link.startswith('https://github.com/shoufengchen/AD688-G1-F26/blob/main/'):dest=link.split('/blob/main/',1)[1].split('#')[0]
                elif re.match(r'^(https?://|mailto:|#)',link):continue
                else:dest=link.split('#')[0]
                if dest:self.assertTrue((R/dest).exists(),f'{p.name}: {dest}')
            for k in re.findall(r'@([A-Za-z_][\w-]+)',s):
                if '_' in k:self.assertIn(k,refs,f'{p.name}: {k}')
    def test_no_private_columns(self):
        banned={'source_id','canonical_url','body','member_id','self_rating_1_to_5'}
        for n in ['step29_all_posting_qa.csv','step31_mcda_scorecard.csv','step31_skill_similarity.csv','step31_mcda_sensitivity.csv']:
            self.assertFalse(set(rows(n)[0])&banned,n)
if __name__=='__main__':unittest.main()
