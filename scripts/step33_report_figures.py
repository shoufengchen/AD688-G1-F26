from pathlib import Path
import subprocess
R=Path(__file__).resolve().parents[1]
src=['expanded_scope/families','expanded_scope/salary','expanded_qa/reviewed_experience','expanded_scope/skills','graduate_mcda/scorecard','graduate_mcda/missingness']
dest=R/'figures/report';dest.mkdir(parents=True,exist_ok=True)
for x in src:
 f=R/'figures'/(x+'.svg');p=dest/(Path(x).name+'.png')
 subprocess.run(['rsvg-convert','--width','1600','--keep-aspect-ratio','--output',str(p),str(f)],check=True)
 assert p.stat().st_size>5000
 print(p.name,p.stat().st_size)
