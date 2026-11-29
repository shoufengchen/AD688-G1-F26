"""Build faithful, cell-structured Jupyter notebooks from the versioned research scripts.

Notebook code is the analytical implementation, not a shell call to the script.
The original scripts remain as tested helpers and audit lineage.
"""
from pathlib import Path
import ast,csv,hashlib,json,re,uuid
ROOT=Path(__file__).resolve().parents[1]
N=ROOT/'notebooks';N.mkdir(exist_ok=True)
# Current workflow order; earlier experiments remain separately identified.
ACTIVE={
 'step05_employer_lookup':('01_employer_research','Employer name lookup against Jobs_2026'),
 'step05_unmatched_name_audit':('01_employer_research','Audit unmatched employer names'),
 'step05_naics_discrepancy_audit':('01_employer_research','Reconcile employer lookup and NAICS codes'),
 'step16_parquet_sample_audit':('02_data_preparation','Inspect Parquet schema and sample with Spark'),
 'step22_1_full_time_coverage':('02_data_preparation','Audit strict Full-time coverage'),
 'step22_2_full_time_cohort':('02_data_preparation','Select reviewed core and adjacent Full-time records'),
 'step22_3_full_time_primary_data_qa':('02_data_preparation','Audit primary cohort source fields'),
 'step23_fulltime_source_qa':('02_data_preparation','Canonical links and source quality'),
 'step25_source_evidence_audit':('02_data_preparation','Reconcile stored-source salary and experience'),
 'step26_market_baseline':('02_data_preparation','Build private career panel; historical direct EDA'),
 'step28_expanded_scope':('03_market_and_skills','Build expanded 91-record market and skill baseline'),
 'step29_expanded_source_qa':('03_market_and_skills','Re-audit all 91 records and deduplication sensitivity'),
 'step29_expanded_skill_sensitivity':('03_market_and_skills','Skill demand under alternative sample views'),
 'step27_team_skill_gap':('03_market_and_skills','Consented team skill gaps (await actual assessments)'),
 'step31_graduate_mcda':('04_final_analytics','Six-criterion graduate-first scorecard'),
 'step33_final_option_c':('04_final_analytics','Score contributions and rank robustness'),
 'step33_report_figures':('04_final_analytics','Prepare six Word-compatible figures')
}
# Explicit section boundaries for the active long-form analyses. Cuts occur only
# between complete top-level Python statements, so loops/functions stay intact.
SECTIONS={
 'step22_1_full_time_coverage':[(1,'Setup and source schema','Locate the authorized source and check the fields needed for the strict employment filter.'),(24,'Scan and classify employment types','Apply the exact industry filter and count evidence and exclusion reasons.'),(42,'Validate totals and export evidence','Reconcile record counts and write the coverage summary.')],
 'step22_2_full_time_cohort':[(1,'Set up reviewed title decisions','Load the earlier evidence and the documented title/duty classifications.'),(48,'Define occupational and seniority rules','Distinguish the core pathway from adjacent analytics and unsupported roles.'),(108,'Scan source records','Apply the strict Full-time rule and aggregate reviewed dispositions.'),(158,'Export cohort audit','Write the auditable inclusion/exclusion counts and metadata.')],
 'step26_market_baseline':[(1,'Source and prior QA','Load the reviewed cohort logic and required source fields.'),(31,'Normalize evidence','Define conservative salary, experience, skills, location and work-mode rules.'),(66,'Build private analytical panel','Read only authorized source records; do not publish private rows.'),(105,'Calculate baseline and sensitivity','Compare descriptive counts and salary evidence using explicit denominators.'),(156,'Export public statistics and figures','Save the historical baseline outputs; the 91-record expanded baseline follows in Step 28.')],
 'step28_expanded_scope':[(1,'Setup and source reconciliation','Load the private 91-record panel and re-read the stored source evidence.'),(29,'Salary evidence and family assignment','Require reconciled annual USD evidence and assign the reviewed career families.'),(70,'Link views and coverage definitions','Build the combined, core, adjacent and latest-link views.'),(90,'Competency demand','Map extracted skill labels and calculate overlapping competency frequencies.'),(106,'Descriptive summary and public export','Summarize salary, employers, geography, arrangement and field-specific denominators.'),(124,'Visualization','Save market and skill figures for the Quarto website.')],
 'step29_expanded_source_qa':[(1,'Setup and manual experience review','Load the expanded private panel and the verified experience coding from the stored job text.'),(37,'Anchor source records and inspect evidence','Match the reviewed order and exact source IDs to the authorized Parquet release.'),(48,'Reconcile experience, salary and seniority','Audit evidence conservatively without assuming missing years or titles mean entry level.'),(83,'Canonical-link and repeated-text checks','Separate posting records, repeated links and exact text signatures.'),(105,'Public audit and cohort summaries','Export privacy-safe audit flags and field-specific counts.'),(135,'Private panel and visual outputs','Write the reviewed private panel for downstream scoring; save aggregate figures.')],
 'step29_expanded_skill_sensitivity':[(1,'Load reviewed data and competency mapping','Use the reviewed 91-record panel and create the sensitivity views.'),(14,'Count skill mentions','Compare covered-posting denominators and mapped skills.'),(21,'Export and visualize','Save the sensitivity table and figure.')],
 'step27_team_skill_gap':[(1,'Setup and benchmark weights','Load the 11 competency groups; target 3 is an educational convention.'),(15,'Validate actual self-assessments and calculate gaps','Require complete consented 1–5 ratings and unique member/competency pairs; missing is not zero.'),(32,'Private output and heatmap','Only actual submissions are processed; if absent, report pending and stop.')],
 'step31_graduate_mcda':[(1,'Load and validate the reviewed panel','Check 91 records, nine segments and the 77-link and 48-record sensitivity views.'),(28,'Skill-profile similarity','Map 11 overlapping competencies; compute cosine similarity and stricter mention sensitivity.'),(55,'Criteria, weights and evidence gates','Define the agreed 50/30/20 weighting, fixed anchors and coverage safeguards.'),(60,'Compute segment scores','Calculate six normalized criteria, unknown-data bounds and scoreability. Do not impute missing values.'),(105,'Rank and test alternative preferences','Run each predefined scenario for the three sample views and stricter skill threshold.'),(119,'Validate and export public results','Reconcile known coverage counts and save the reproducible JSON/CSV results.'),(128,'Visualize score, overlap and uncertainty','Produce aggregate contribution, similarity and missingness charts; no personal data.')],
 'step33_final_option_c':[(1,'Load the existing scorecard','Read the public Step 31 outputs and retain the frozen model and weights.'),(14,'Decompose scores','Calculate weighted points by criterion and by the three higher-level goals.'),(24,'Evaluate ranking agreement','Compare pair order only for common scoreable career segments; one segment is not a ranking.'),(36,'Test limited missingness bounds','Compare the leading segment lower bound with other upper bounds; not confidence intervals.'),(43,'Validate and report','Check the decomposition and display the actual sensitivity results.')],
 'step33_report_figures':[(1,'Generate Word-compatible charts','Convert previously generated aggregate SVGs to PNG using rsvg-convert on EC2.')]
}
def md(text):return {'cell_type':'markdown','id':uuid.uuid4().hex[:8],'metadata':{},'source':text.splitlines(keepends=True)}
def code(text):return {'cell_type':'code','id':uuid.uuid4().hex[:8],'metadata':{},'source':text.splitlines(keepends=True),'execution_count':None,'outputs':[]}
def infer_label(nodes,src):
 first=nodes[0];s=src.splitlines()[first.lineno-1].strip()
 if all(isinstance(n,(ast.Import,ast.ImportFrom)) for n in nodes):return 'Import analysis dependencies','Load the libraries used by this stage.'
 if any(isinstance(n,ast.FunctionDef) and n.name=='main' for n in nodes):return 'Define the analysis procedure','Implement the input checks, analysis and documented outputs for this stage.'
 if any(isinstance(n,ast.FunctionDef) for n in nodes):return 'Define analysis and validation functions','Keep the transformation and evidence checks explicit and reusable.'
 if any(isinstance(n,(ast.For,ast.While)) for n in nodes):return 'Process and aggregate the evidence','Apply the documented rules to the available inputs, retaining the correct denominators.'
 if 'write' in s or 'summary' in s:return 'Export results','Write the reproducible outputs for review and downstream analysis.'
 if isinstance(first,ast.If):return 'Validate or run the procedure','Check the preconditions before executing the analysis.'
 return 'Set up inputs and intermediate results','Prepare this stage using its recorded source inputs and parameters.'
def partition(tree,src,manual):
 # Statements on a shared source line cannot be separated; attach intervening comments.
 ns=tree.body
 if not ns:return [(1,len(src.splitlines()),'Analysis','Execute the recorded code.')]
 groups=[]
 if manual:
  cuts=[x[0] for x in manual]
  for node in ns:
   k=max(i for i,c in enumerate(cuts) if node.lineno>=c)
   if groups and groups[-1][0]==k:groups[-1][1].append(node)
   else:groups.append((k,[node]))
  labels=[(manual[k][1],manual[k][2]) for k,_ in groups]
 else:
  for node in ns:
   if not groups:groups.append((0,[node]));continue
   g=groups[-1][1];same=node.lineno<=g[-1].end_lineno
   # Group short statements; keep definitions/large loops intact.
   split=(isinstance(node,(ast.FunctionDef,ast.ClassDef)) or node.lineno-g[0].lineno>=16 or (isinstance(g[-1],(ast.FunctionDef,ast.ClassDef)) and node.lineno>g[-1].end_lineno))
   if split and not same:groups.append((len(groups),[node]))
   else:g.append(node)
  labels=[infer_label(g,src) for _,g in groups]
 out=[];start=1
 for i,(_,g) in enumerate(groups):
  end=groups[i+1][1][0].lineno-1 if i+1<len(groups) else len(src.splitlines())
  # avoid splitting a decorated definition from its decorators
  if i+1<len(groups):
   n=groups[i+1][1][0]
   dec=getattr(n,'decorator_list',[])
   if dec:end=min(end,min(d.lineno for d in dec)-1)
  out.append((start,end,*labels[i]));start=end+1
 return out
def notebook(p):
 src=p.read_text(encoding='utf-8-sig');tree=ast.parse(src);stem=p.stem
 group,title=ACTIVE.get(stem,('90_historical_audit',stem.replace('_',' ').title()))
 if stem=='full_time_policy':group,title='00_helpers','Strict Full-time policy functions'
 private=('private' in stem or stem=='step27_team_skill_gap')
 data_needed=('Jobs_2026' in src or 'data/interim' in src or 'runpy.run_path' in src or stem in ['step27_skill_demand','step29_expanded_skill_sensitivity','step30_career_scorecard'])
 if private:status='Restricted / private output: do not commit executed results'
 elif data_needed:status='Authorized source data required; public notebook outputs cleared'
 elif stem=='step33_report_figures':status='EC2 conversion utility; requires rsvg-convert'
 else:status='Public or historical dependencies required'
 required=[re.search(r'add_argument\(\s*["\'](--[^"\']+)',l).group(1) for l in src.splitlines() if 'add_argument(' in l and 'required=True' in l and re.search(r'add_argument\(\s*["\'](--[^"\']+)',l)]
 cells=[md(f'# {title}\n\n**AD688 Group 1 | NAICS 513210 | Product & Data Analytics**\n\nSource implementation: `scripts/{p.name}`. This notebook exposes the analytical Python code in sequential cells with explanatory Markdown. Original scripts are retained for tests and dependencies.\n\n**Status:** {status}. '+('Historical evidence only; use the current 91-record pipeline for final conclusions.' if group.startswith('90') or stem in ['step26_market_baseline'] else 'Use the documented project scope and evidence limits.')+'\n\nRun from a cloned repository or its notebooks folder using the authorized Python environment. Never publish raw posting descriptions, identifiers, private assessments or credentials.')]
 bootstrap=f"""from pathlib import Path
import os, sys

# Locate the repository independently of the notebook's working directory.
start = Path.cwd().resolve()
PROJECT_ROOT = next((p for p in (start, *start.parents)
                     if (p / "_quarto.yml").is_file() and (p / "scripts").is_dir()), None)
if PROJECT_ROOT is None:
    raise RuntimeError("Open this notebook from the AD688-G1-F26 repository.")
os.chdir(PROJECT_ROOT)
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))
# Preserve script-relative path resolution for the existing analysis.
__file__ = str(PROJECT_ROOT / "scripts" / {p.name!r})
"""
 if 'parse_args()' in src:
  bootstrap+="\n# Supply the original CLI arguments here, if required.\nNOTEBOOK_ARGS = []\n"
  if required:bootstrap+=f"REQUIRED_FLAGS = {required!r}\nif any(flag not in NOTEBOOK_ARGS for flag in REQUIRED_FLAGS):\n    raise ValueError('Set NOTEBOOK_ARGS with the required flags before running: ' + ', '.join(REQUIRED_FLAGS))\n"
  bootstrap+="sys.argv = [__file__, *NOTEBOOK_ARGS]\n"
 if private and stem!='step27_team_skill_gap':
  bootstrap+="\n# Only enable in a private, authorized notebook session. Clear output before sharing.\nALLOW_PRIVATE_REVIEW = False\nif not ALLOW_PRIVATE_REVIEW:\n    raise RuntimeError('Private evidence viewer: enable only on authorized EC2; never publish outputs.')\n"
 cells.extend([md('## 0. Runtime configuration\n\nResolve the project root and original relative paths. Command-line settings, where present, are explicit notebook parameters.'),code(bootstrap)])
 lines=src.splitlines(keepends=True)
 for i,(a,b,heading,explain) in enumerate(partition(tree,src,SECTIONS.get(stem)),1):
  fragment=''.join(lines[a-1:b]);compile(fragment,p.name,'exec')
  cells.extend([md(f'## {i}. {heading}\n\n{explain}'),code(fragment)])
 cells.append(md('## Interpretation and reproducibility\n\nReview the saved project evidence and the relevant website page. Results are descriptive source-record evidence, not verified live vacancies, individual hiring probabilities, or future career outcomes. If a source or actual team submission is missing, leave results pending.'))
 nb={'cells':cells,'metadata':{'kernelspec':{'display_name':'Python 3 (AD688)','language':'python','name':'python3'},'language_info':{'name':'python','version':'3.12','file_extension':'.py','mimetype':'text/x-python','pygments_lexer':'ipython3'},'ad688':{'source_script':f'scripts/{p.name}','source_sha256':hashlib.sha256(src.encode('utf8')).hexdigest(),'group':group,'execution_state':'unexecuted','restricted_output':private}},'nbformat':4,'nbformat_minor':5}
 dst=N/group/(stem+'.ipynb');dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
 return dict(notebook=dst.relative_to(ROOT).as_posix(),source_script=p.relative_to(ROOT).as_posix(),stage=group,title=title,code_cells=sum(c['cell_type']=='code' for c in cells),status=status,execution_state='unexecuted')
if __name__=='__main__':
 rows=[notebook(p) for p in sorted((ROOT/'scripts').glob('*.py')) if p.stem!='build_notebooks']
 with (ROOT/'outputs/step34_notebook_inventory.csv').open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print('Generated',len(rows),'notebooks;',sum(x['code_cells'] for x in rows),'code cells')
