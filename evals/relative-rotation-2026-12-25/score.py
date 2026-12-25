"""Score relative edits against original 3D realizations; Q2 image is exactly shared."""
from pathlib import Path
import json,math
from statistics import mean
import numpy as np
from PIL import Image
P=Path(__file__).resolve().parent
targets=json.loads((P/'targets.json').read_text())
cal=json.loads((P/'input/calibration.json').read_text())
J=cal['joints'];L=cal['nominal_lengths_m']
worlds={'Q1':['R1'],'Q2':['R2a','R2b']}
def read(world):
 return json.loads((P/'truth'/f'{world}.json').read_text())
def rotation(t):
 axis=np.array(t['axis'],float);axis/=np.linalg.norm(axis);x,y,z=axis
 K=np.array([[0,-z,y],[z,0,-x],[-y,x,0.]])
 q=math.radians(t['angle_deg'])
 return np.eye(3)+math.sin(q)*K+(1-math.cos(q))*(K@K)
def vecmap(d):
 return {j:np.asarray(v,dtype=float) for j,v in d.items()}
def validmap(d,keys):
 return isinstance(d,dict) and set(d)==set(keys) and all(isinstance(v,list) and len(v)==3 and all(type(x) in (float,int) and math.isfinite(x) for x in v) for v in d.values())
def cm(v):return float(np.linalg.norm(v)*100)
def score_case(q,e,w,alt=None):
 t=targets[q];moved=t['moved'];pivot=t['anchor'];G=read(w)['people']['A'];gold={j:np.array(x['xyz']) for j,x in G['joints'].items()};r=rotation(t)
 if not validmap(e.get('before'),J) or not validmap(e.get('edit'),moved):return {'valid':False}
 b=vecmap(e['before']);ed=vecmap(e['edit'])
 g=b['pelvis'][1]
 if alt is not None:
  overrides=alt.get('before_overrides');ed2=alt.get('edit')
  if not validmap(overrides,moved) or not validmap(ed2,moved):return {'valid':False}
  b.update(vecmap(overrides));ed=vecmap(ed2)
 for j in b:b[j][1]-=g
 for j in ed:ed[j][1]-=g
 true_edit={j:gold[pivot]+r@(gold[j]-gold[pivot]) for j in moved}
 expected={j:b[pivot]+r@(b[j]-b[pivot]) for j in moved}
 # check complete left arm bone constraints; Q1 fixed elbow, Q2 both changed
 after=b|ed
 before_lens=[float(np.linalg.norm(b['L_elbow']-b['L_shoulder'])),float(np.linalg.norm(b['L_wrist']-b['L_elbow']))]
 after_lens=[float(np.linalg.norm(after['L_elbow']-after['L_shoulder'])),float(np.linalg.norm(after['L_wrist']-after['L_elbow']))]
 nom=np.array([L['upper_arm'],L['forearm']])*G['scale']
 bone_err=100*np.abs(np.array(after_lens)-nom)/nom
 visible=[j for j in J if G['joints'][j]['visible_proxy']]
 result={'valid':True,'source_moved_3d_cm':mean(cm(b[j]-gold[j]) for j in moved),'source_moved_depth_cm':mean(abs(b[j][1]-gold[j][1])*100 for j in moved),'source_all_3d_cm':mean(cm(b[j]-gold[j]) for j in J),'source_visible_front_cm':mean(cm((b[j]-gold[j])[[0,2]]) for j in visible),'final_moved_3d_cm':mean(cm(ed[j]-true_edit[j]) for j in moved),'final_moved_front_cm':mean(cm((ed[j]-true_edit[j])[[0,2]]) for j in moved),'final_per_joint_3d_cm':{j:cm(ed[j]-true_edit[j]) for j in moved},'final_per_joint_front_cm':{j:cm((ed[j]-true_edit[j])[[0,2]]) for j in moved},'rotation_residual_max_cm':max(cm(ed[j]-expected[j]) for j in moved),'bone_error_max_pct':float(max(bone_err)),'bone_change_max_cm':max(abs(x-y)*100 for x,y in zip(before_lens,after_lens)),'fixed_joint_count':len(J)-len(moved)}
 result['constraints_pass']=result['rotation_residual_max_cm']<=.1 and result['bone_error_max_pct']<=5
 return result
report={'image_pair':{},'arms':{}}
a=np.asarray(Image.open(P/'front/R2a.png').convert('RGB'));b=np.asarray(Image.open(P/'front/R2b.png').convert('RGB'))
report['image_pair']['different_pixels']=int(np.any(a!=b,axis=2).sum());report['image_pair']['total_pixels']=int(a.shape[0]*a.shape[1])
t=targets['Q2'];r=rotation(t);gold=[]
for w in worlds['Q2']:
 g={j:np.array(v['xyz']) for j,v in read(w)['people']['A']['joints'].items()}
 gold.append({j:g[t['anchor']]+r@(g[j]-g[t['anchor']]) for j in t['moved']})
sep={j:cm(gold[0][j]-gold[1][j]) for j in t['moved']};s2={j:cm((gold[0][j]-gold[1][j])[[0,2]]) for j in t['moved']}
report['image_pair'].update({'world_separation_3d_cm':sep,'world_separation_front_cm':s2,'equal_prior_lower_bound_mean_joint_3d_cm':mean(sep.values())/2,'equal_prior_lower_bound_mean_joint_front_cm':mean(s2.values())/2})
for arm in 'ABC':
 f=P/f'answer_{arm}.json'
 if not f.exists():continue
 e=json.loads(f.read_text());report['arms'][arm]={}
 for q,ws in worlds.items():
  obj=e[q];res={}
  for w in ws:
   primary=score_case(q,obj,w)
   alts=[score_case(q,obj,w,x) for x in obj.get('alternatives',[])[:2]]
   candidates=[x for x in [primary]+alts if x.get('valid') and x.get('constraints_pass')]
   res[w]={'primary':primary,'alternatives':alts,'oracle_valid_min_3d_cm':min((x['final_moved_3d_cm'] for x in candidates),default=None)}
  report['arms'][arm][q]=res
(P/'scores.json').write_text(json.dumps(report,indent=2))
for a,r in report['arms'].items():
 print(a)
 for q,ws in r.items():
  for w,z in ws.items():
   p=z['primary'];print(q,w, 'source',round(p.get('source_moved_3d_cm',-1),2),'after3D',round(p.get('final_moved_3d_cm',-1),2),'after front',round(p.get('final_moved_front_cm',-1),2),'rotation',round(p.get('rotation_residual_max_cm',-1),4),'bone',round(p.get('bone_error_max_pct',-1),3),'pass',p.get('constraints_pass'),'orac',z.get('oracle_valid_min_3d_cm'))
 print()
print('pair',report['image_pair'])
