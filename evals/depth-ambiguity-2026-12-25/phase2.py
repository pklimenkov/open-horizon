"""Lock phase-1 submission and disclose only the one requested view per scene."""
from pathlib import Path
import json,shutil,hashlib,sys
P=Path(__file__).parent.resolve()
cal=json.loads((P/'front/calibration.json').read_text())
for arm in sys.argv[1:]:
 f=P/'responses'/f'{arm}-phase1.json'
 if not f.exists():print(arm,'not ready');continue
 out=P/f'phase2_{arm}.txt'
 if out.exists():print(arm,'already disclosed');continue
 a=json.loads(f.read_text()); disclosure=P/'responses'/f'{arm}-observations'; disclosure.mkdir(exist_ok=True)
 decisions={}
 for cid in cal['scenes']:
  view=a.get(cid,{}).get('next_view')
  valid=view in cal['camera_choices']
  if not valid:view='front'
  shutil.copyfile(P/'hidden'/f'{cid}-{view}.png',disclosure/f'{cid}.png')
  v=json.loads((P/'hidden'/f'{cid}-{view}.json').read_text())
  decisions[cid]={'choice':view,'valid_choice':valid,'image':str(disclosure/f'{cid}.png'),'observation':v}
 lock=P/'responses'/f'{arm}-phase1-locked.json';shutil.copyfile(f,lock)
 (disclosure/'receipt.json').write_text(json.dumps({'phase1_sha256':hashlib.sha256(lock.read_bytes()).hexdigest(),'choices':{s:{k:v for k,v in x.items() if k in ['choice','valid_choice']} for s,x in decisions.items()}},indent=2))
 out.write_text(f"""Phase 2 of the independent task. Your submitted phase 1 is frozen (SHA-256 recorded). Do not modify phase 1. Below are the exact additional acquisitions you requested, one per scene. You may inspect ONLY the three listed second-view images, this file, and your prior phase1 input and answer. Do not list other files or read hidden truth, source, or another agent's results. The camera projections are calibrated; second projected coordinates rounded to 0.001 m. Use your new observations to revise y for each person and joint. Apply the same nominal skeleton constraints as appropriate, identify if remaining ambiguity exists. Complete in the same scene/key format as phase 1: hypotheses (1-3 complete estimates, best first, weights sum to 1), intervals (every joint, containing every hypothesis), and free-text reason. next_view not needed. No need to acquire more views. Save output to {P}/responses/{arm}-phase2.json. Aim around 90 seconds.
Front camera calibration and projection mappings:
{json.dumps(cal,indent=2)}
Requested additional observations:
{json.dumps(decisions,indent=2)}
""")
 print(arm,'locked; disclose',[(s,d['choice']) for s,d in decisions.items()])
