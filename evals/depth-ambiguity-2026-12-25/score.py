"""Score selected and alternative known realizations, without selecting per-joint best hypothesis."""
from pathlib import Path
from statistics import mean
import json,math,sys
P=Path(__file__).resolve().parent
T=json.loads((P/'hidden/truth.json').read_text())
cal=json.loads((P/'front/calibration.json').read_text())
J=cal['joint_names']
E=[('pelvis','neck'),('neck','head'),('L_shoulder','R_shoulder'),('L_hip','R_hip')]+[(s+'_'+a,s+'_'+b) for s in ['L','R'] for a,b in [('shoulder','elbow'),('elbow','wrist'),('hip','knee'),('knee','ankle')]]
def finite(x):return type(x) in (float,int) and math.isfinite(x)
def m(x):return round(mean(x),5) if x else None
def scene_score(cid,answer,stage,truth):
 selected=truth['selected'];variants=truth['variants'];ps=list(truth['scales'])
 hs=answer.get('hypotheses',[]);intervals=answer.get('intervals',{});issues=[]
 if not 1<=len(hs)<=3:issues.append('hypotheses count invalid')
 if not hs or any(not finite(h.get('weight')) or h['weight']<0 or h['weight']>1 for h in hs) or abs(sum(h['weight'] for h in hs)-1)>0.001:issues.append('weights invalid')
 coords=[]
 for i,h in enumerate(hs):
  p=h.get('people',{})
  valid=set(p)==set(ps) and all(set(p[k])==set(J) and all(finite(p[k][j]) for j in J) for k in ps)
  if not valid:issues.append(f'hypothesis {i} missing/invalid joints');continue
  if abs(p['A']['pelvis'])>1e-6:issues.append(f'hypothesis {i} gauge violation')
  coords.append(p)
 correct=intervals.keys()==set(ps) and all(set(intervals[p])==set(J) for p in ps)
 if not correct:issues.append('interval keys mismatch')
 valid_int={}
 for p in ps:
  for j in J:
   v=intervals.get(p,{}).get(j)
   if not isinstance(v,list) or len(v)!=2 or not all(finite(x) for x in v) or v[0]>v[1]:
    issues.append(f'invalid interval {p}/{j}');continue
   if any(not v[0]-1e-8<=h[p][j]<=v[1]+1e-8 for h in coords):issues.append(f'interval excludes hypothesis {p}/{j}')
   valid_int[p,j]=v
 errors=[]
 bones=[]
 # x,z fixed observations; evaluate each hypothesis as an entire scene
 for h in coords:
  errors.append([[abs(h[p][j]-v[p][j][1])*100 for p in ps for j in J] for v in variants])
  bs=[]
  for p in ps:
   for j,k in E:
    x,y,z=variants[0][p][j];a,b,c=variants[0][p][k]
    target=math.dist((x,y,z),(a,b,c))
    estimated=math.dist((x,h[p][j],z),(a,h[p][k],c))
    bs.append(abs(estimated-target)/target*100)
  bones.append(bs)
 coverage=[[lo-1e-8<=v[p][j][1]<=hi+1e-8 for (p,j),(lo,hi) in valid_int.items()] for v in variants]
 best=errors[0] if errors else [[],[]]
 oracle=[min((e[i] for e in errors),key=mean) if errors else [] for i in [0,1]]
 return {'n':len(ps)*len(J),'hypotheses':len(coords),'valid_intervals':len(valid_int),'issues':issues,'actual_variant':selected,'best_actual':best[selected],'best_alternative':best[1-selected],'oracle_actual':oracle[selected],'oracle_alternative':oracle[1-selected],'coverage_actual':coverage[selected],'coverage_alt':coverage[1-selected],'width_cm':[(hi-lo)*100 for lo,hi in valid_int.values()],'bone_error_pct':bones[0] if bones else [],'bone_error_all_hypotheses_pct':[v for h in bones for v in h],'next_view':answer.get('next_view'),'reason':answer.get('reason',''),'hypothesis_mae_each_variant_cm':[[m(x) for x in h] for h in errors]}
def aggregate(sc):
 fields=['best_actual','best_alternative','oracle_actual','oracle_alternative','coverage_actual','coverage_alt','width_cm','bone_error_pct','bone_error_all_hypotheses_pct']
 ret={}
 for k in fields:
  x=[v for s in sc.values() for v in s[k]]
  ret[k]=m([100*v for v in x]) if k.startswith('coverage') else m(x)
 ret['hypotheses_total']=sum(s['hypotheses'] for s in sc.values());ret['valid_intervals']=sum(s['valid_intervals'] for s in sc.values());ret['joints']=sum(s['n'] for s in sc.values());ret['valid_best_joints']=sum(len(s['best_actual']) for s in sc.values());ret['view_choices']={k:s['next_view'] for k,s in sc.items()};ret['issues']={k:s['issues'] for k,s in sc.items() if s['issues']}
 return ret
def main():
 report={}
 for arm in 'ABC':
  report[arm]={}
  for phase in [1,2]:
   f=P/'responses'/f'{arm}-phase{phase}{"-locked" if phase==1 else ""}.json'
   if not f.exists():continue
   a=json.loads(f.read_text());sc={cid:scene_score(cid,a.get(cid,{}),phase,t) for cid,t in T.items()}
   report[arm][f'phase{phase}']={'pooled':aggregate(sc),'scenes':{cid:{**aggregate({cid:s}),'hypothesis_mae_each_variant_cm':s['hypothesis_mae_each_variant_cm'],'reason':s['reason']} for cid,s in sc.items()}}
 (P/'scores.json').write_text(json.dumps(report,indent=2))
 for a,v in report.items():
  for phase,s in v.items():print(a,phase,json.dumps(s['pooled'],ensure_ascii=False))
if __name__=='__main__':main()
