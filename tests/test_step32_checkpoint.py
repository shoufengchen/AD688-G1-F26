"""M04 regression checks for the published aggregate evidence and scope."""
import csv,json,math,re,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'outputs'
def rows(n):
    with (O/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
class TestGraduateCheckpoint(unittest.TestCase):
    def test_91_record_scope(self):
        a=rows('step29_all_posting_qa.csv')
        self.assertEqual(len(a),91)
        self.assertEqual(len({x['audit_ref'] for x in a}),91)
        self.assertEqual(sum(x['cohort']=='Adjacent' for x in a),63)
        self.assertEqual(sum(bool(x['reviewed_years']) for x in a),72)
        self.assertEqual(sum(x['pay_source_status'].startswith('stored_') for x in a),57)
        self.assertEqual(len(rows('step29_all_link_audit.csv')),77)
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
        self.assertEqual([sum(x['status']=='eligible' for x in a if x['view']==v) for v in s['views']],[7,6,1])
    def test_coverage_totals(self):
        a=[x for x in rows('step31_mcda_scorecard.csv') if x['view']=='Combined']
        for k,n in [('records',91),('canonical_links',77),('experience_n',72),('short_nonadvanced_n',8),('salary_n',57),('short_candidate_salary_n',5),('mode_n',45),('remote_hybrid_n',14),('skill_covered_n',76)]:
            self.assertEqual(sum(int(x[k]) for x in a),n,k)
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
        self.assertEqual(len(a),96)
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
