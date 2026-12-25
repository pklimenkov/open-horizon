"""Soft-constraint 3D fitting for a single calibrated frontal image.
Uses ONLY an agent-authored initial skeleton, calibration and optional observed
occlusion-order inequalities. Does not read images or any ground truth.
Usage: python kinematic_fit.py calibration.json input.json output.json
Input/output format: scene -> {"people":{ID:{joint:[x,y,z,lo,hi,visibility]}}}.
Optional scene "orders": [[front_person,front_joint,back_person,back_joint,min_y_gap_m],...].
Angles and sign choices must come from the single observation / declared priors.
"""
import json,sys,math
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
def main():
 cal=json.loads(Path(sys.argv[1]).read_text());source=json.loads(Path(sys.argv[2]).read_text())
 lengths=cal['nominal_lengths_m'];J=cal['joints'];scenes={x['id']:x for x in cal['scenes']}
 for cid,e in source.items():
  conf=scenes[cid]
  people=e['people']; ids=list(people)
  idx={(p,j):i for i,(p,j) in enumerate((p,j) for p in ids for j in J)}
  init=np.array([people[p][j][:3] for p in ids for j in J],dtype=float)
  vis=[people[p][j][5] for p in ids for j in J]
  xzsigma=np.array([.025 if v=='visible' else .075 for v in vis])
  def res(flat):
   X=flat.reshape(-1,3)
   r=[];r.extend(((X[:,[0,2]]-init[:,[0,2]])/xzsigma[:,None]).flat)
   r.extend((X[:,1]-init[:,1])/.20)
   r.append(X[idx['A','pelvis'],1]/.0005)
   for p in ids:
    s=conf['people'][p]['scale'];q={j:X[idx[p,j]] for j in J}
    for a,b,key in [('pelvis','neck','pelvis_neck'),('neck','head','neck_head'),('L_shoulder','R_shoulder','shoulder_width'),('L_hip','R_hip','hip_width')]+[(a+'_'+x,a+'_'+y,k) for a in ['L','R'] for x,y,k in [('shoulder','elbow','upper_arm'),('elbow','wrist','forearm'),('hip','knee','thigh'),('knee','ankle','shin')]]:
     r.append((np.linalg.norm(q[a]-q[b])-lengths[key]*s)/.0015)
    u=(q['neck']-q['pelvis'])/(s*lengths['pelvis_neck'])
    shoulder=q['L_shoulder']-q['R_shoulder']; hip=q['L_hip']-q['R_hip']
    r.extend(((q['L_hip']+q['R_hip'])/2-q['pelvis'])/.004)
    r.extend(FloatArray(((q['L_shoulder']+q['R_shoulder'])/2-(q['neck']-.075*s*u))/.004))
    r.extend((shoulder/(s*lengths['shoulder_width'])-hip/(s*lengths['hip_width']))/.015)
    r.append(np.dot(shoulder/(s*lengths['shoulder_width']),u)/.015)
    r.extend(((q['head']-q['neck'])-u*lengths['neck_head']*s)/.004)
   for a,j,b,k,gap in e.get('orders',[]):
    if (a,j) in idx and (b,k) in idx:
     r.append(max(0,float(gap)-(X[idx[b,k],1]-X[idx[a,j],1]))/.015)
   return np.asarray(r)
  def FloatArray(x):return np.asarray(x)
  result=least_squares(res,init.flatten(),max_nfev=100,ftol=1e-8,xtol=1e-8,gtol=1e-8)
  X=result.x.reshape(-1,3);X[:,1]-=X[idx['A','pelvis'],1]
  for p in ids:
   for j in J:
    old=people[p][j];v=X[idx[p,j]].tolist();people[p][j]=[*(round(t,5) for t in v),min(old[3],round(v[1],5)),max(old[4],round(v[1],5)),old[5]]
  print(cid,'cost',round(result.cost,3),'max xz shift cm',round(float(np.max(np.linalg.norm(X[:,[0,2]]-init[:,[0,2]],axis=1)))*100,2))
 Path(sys.argv[3]).write_text(json.dumps(source,indent=2))
if __name__=='__main__':main()
