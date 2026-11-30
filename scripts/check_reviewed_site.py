#!/usr/bin/env python3
"""Check rendered links and agreement with the reviewed source outputs."""
import csv,json,re,subprocess,shutil
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
R=Path(__file__).resolve().parents[1];SITE=R/'_site'
class Page(HTMLParser):
 def __init__(self,path):
  super().__init__();self.ids=set();self.links=[];self.text=[];self.skip=0;self.detail=0;self.feed(path.read_text())
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag in ('script','style'):self.skip+=1
  if tag=='details':self.detail+=1
  if 'id' in a:self.ids.add(a['id'])
  v=a.get('href') if tag in ('a','link') else a.get('src') if tag in ('img','script') else None
  if v:self.links.append((tag,v))
 def handle_endtag(self,tag):
  if tag in ('script','style'):self.skip-=1
  if tag=='details':self.detail-=1
 def handle_data(self,s):
  if not self.skip and not self.detail:self.text.append(s)
def main():
 pages={p.resolve():Page(p) for p in SITE.glob('*.html')};errors=[];checked=0
 for path,page in pages.items():
  for tag,link in page.links:
   u=urlsplit(link)
   if u.scheme or u.netloc:continue
   part=unquote(u.path)
   if part.startswith('/AD688-G1-F26/'):part=part[len('/AD688-G1-F26/'):]
   target=(SITE/part.lstrip('/') if u.path.startswith('/') else path.parent/part).resolve() if part else path
   if target.is_dir():target=target/'index.html'
   checked+=1
   if not target.exists():errors.append((path.name,link,'file'))
   elif tag=='a' and u.fragment and target.suffix=='.html':
    dest=pages.get(target) or Page(target)
    if unquote(u.fragment) not in dest.ids:errors.append((path.name,link,'anchor'))
 print('Rendered link audit:',len(pages),'pages;',checked,'links/assets/fragments;',len(errors),'errors')
 if errors:raise AssertionError(errors[:20])
 summary=json.loads((R/'outputs/step28_expanded_summary.json').read_text())
 home=(SITE/'index.html').read_text();match=re.search(r'const samples = (\{.*?\});',home,re.S);samples=json.loads(match[1])
 for key,view in [('direct','Direct'),('adjacent','Adjacent'),('combined','Combined')]:
  expected=summary['coverage'][view];actual=samples[key]
  assert [actual[k] for k in ['n','skills','salary','mode']]==[expected[k] for k in ['n','skills','salary_reconciled','known_arrangement']]
 if shutil.which('node'):
  for script in re.findall(r'<script[^>]*>(.*?)</script>',home,re.S):
   if 'const samples' in script:subprocess.run(['node','--check'],input=script,text=True,check=True,capture_output=True)
 score=(SITE/'career_scorecard.html').read_text();payload=json.loads(re.search(r'const data=(\[.*?\]);\nconst defaults=',score,re.S)[1])
 with (R/'outputs/step31_mcda_scorecard.csv').open(newline='') as f:source=list(csv.DictReader(f))
 dims=json.loads((R/'outputs/step31_mcda_summary.json').read_text())['dimensions']
 assert len(payload)==len(source)
 for got,want in zip(payload,source):
  assert got['view']==want['view'] and got['family']==want['family'] and got['records']==int(want['records']) and got['status']==want['status']
  assert got['values']==[float(want[d]) if want[d] else None for d in dims]
 forbidden=[r'43 of 91',r'\$216k',r'76\s*/\s*91',r'77 canonical',r'57\.9',r'seven complete career',r'91-record main population',r'only one reconciled salary']
 for path,page in pages.items():
  active=' '.join(' '.join(page.text).split())
  for pattern in forbidden:assert not re.search(pattern,active),(path.name,pattern)
 assert '$241,340' in home and '43 of 81' in home
 assert 'reviewed_home_snapshot.html' not in home and 'team-results-heading' in home
 print('Homepage coverage, all',len(payload),'interactive score rows, active-page denominators and historical separation passed.')
if __name__=='__main__':main()
