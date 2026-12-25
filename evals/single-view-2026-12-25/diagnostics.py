"""Exploratory diagnostics only; never alter preregistered primary scoring."""
import json,math,sys,itertools
from statistics import mean
from pathlib import Path
from score import score,raw_stats
P=Path(__file__).parent
truth={s:json.loads((P/'truth'/f'{s}.json').read_text()) for s in ['P1','P2','P3']}
print('flat-depth baseline (cm):',mean(abs(v['xyz'][1])*100 for t in truth.values() for p in t['people'].values() for v in p['joints'].values()))
report={}
for a in 'ABC':
 f=P/f'answer_{a}.json'
 if not f.exists():continue
 e=json.loads(f.read_text());all_r=[];flat=[];mirror=[];labels={};positive=[]
 for s,t in truth.items():
  g=e[s]['people']['A']['pelvis'][1];joints=e[s]['people'];label_change=[]
  for p,person in t['people'].items():
   es=joints[p];ts=person['joints']
   def d(swapped):
    return sum(math.dist((es[(('R_'+j[2:]) if j.startswith('L_') else ('L_'+j[2:]) if j.startswith('R_') else j) if swapped else j][0],es[(('R_'+j[2:]) if j.startswith('L_') else ('L_'+j[2:]) if j.startswith('R_') else j) if swapped else j][1]-g,es[(('R_'+j[2:]) if j.startswith('L_') else ('L_'+j[2:]) if j.startswith('R_') else j) if swapped else j][2]),v['xyz'])*100 for j,v in ts.items())
   label_change.append([p,round(d(False)/len(ts),2),round(d(True)/len(ts),2)])
   for j,v in ts.items():
    yy=es[j][1]-g; x,y,z=v['xyz']
    flat.append(abs(y)*100);mirror.append(abs(-yy-y)*100);positive.append(abs(yy-y)*100)
  labels[s]=label_change
 report[a]={'depth_actual_cm':mean(positive),'depth_if_global_mirrored_cm':mean(mirror),'depth_flat_cm':mean(flat),'LR_per_person_original_vs_swapped_3d_cm':labels}
 if a=='C' and (P/'initial_C.json').exists():
  initial=json.loads((P/'initial_C.json').read_text());rr=[];bb=[];oo=[];ww=[]
  for s,t in truth.items():
   r,b,o,w,i,off=score(s,t,initial[s]);rr+=r;bb+=b;oo+=o;ww+=w
  report[a]['initial_C']=raw_stats(rr,bb,oo,ww)
(P/'diagnostics.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
