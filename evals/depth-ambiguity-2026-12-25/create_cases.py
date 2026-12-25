"""Generate exact orthographic paired projections of synthetic 3D kinematic rigs.
No external assets, no gravity/contact model. Each pair shares x,z exactly.
"""
from pathlib import Path
import numpy as np,json,hashlib,random,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
for d in ['front','hidden','review','responses']: (P/d).mkdir(exist_ok=True)
L={'pelvis_neck':.54,'neck_head':.205,'shoulder_width':.39,'hip_width':.27,'upper_arm':.30,'forearm':.26,'thigh':.43,'shin':.42}
J=['pelvis','neck','head','L_shoulder','L_elbow','L_wrist','R_shoulder','R_elbow','R_wrist','L_hip','L_knee','L_ankle','R_hip','R_knee','R_ankle']
E=[('pelvis','neck'),('neck','head'),('L_shoulder','R_shoulder'),('L_hip','R_hip'),('neck','L_shoulder'),('neck','R_shoulder'),('pelvis','L_hip'),('pelvis','R_hip')]+[(s+'_'+a,s+'_'+b) for s in ['L','R'] for a,b in [('shoulder','elbow'),('elbow','wrist'),('hip','knee'),('knee','ankle')]]
def unit(x): a=np.array(x,float);return a/np.linalg.norm(a)
def rig(p,up,left,scale,arms,legs):
 p=np.array(p,float);u=unit(up);l=unit(np.array(left)-np.dot(left,u)*u)
 d={'pelvis':p,'neck':p+u*.54*scale,'head':p+u*(.54+.205)*scale}
 for i,s in enumerate(['L','R']):
  sign=1 if i==0 else -1
  sh=d['neck']-u*.075*scale+l*sign*.39*scale/2
  hip=p+l*sign*.27*scale/2
  el=sh+unit(arms[i][0])*.30*scale
  wr=el+unit(arms[i][1])*.26*scale
  kn=hip+unit(legs[i][0])*.43*scale
  an=kn+unit(legs[i][1])*.42*scale
  d.update({s+'_shoulder':sh,s+'_elbow':el,s+'_wrist':wr,s+'_hip':hip,s+'_knee':kn,s+'_ankle':an})
 return {j:d[j].round(9).tolist() for j in J}
def toggle(d,chains,about=0.,translate=0.):
 out=json.loads(json.dumps(d))
 for j in chains:out[j][1]=round(2*about-out[j][1],9)
 for j in out:out[j][1]=round(out[j][1]+translate,9)
 return out
a=rig((0,0,.91),(0,0,1),(1,0,0),1,
 [((.67,-.70,.22),(.05,-.76,.65)),((-.85,.45,-.28),(.1,.77,.63))],
 [((.22,-.52,-.82),(-.10,.66,-.74)),((-.25,-.14,-.96),(-.1,.2,-.97))])
b=rig((0,0,.88),(.28,0,.96),(1,0,0),.91,
 [((.55,-.77,-.32),(-.1,.86,.48)),((-.52,.81,.28),(-.41,.63,.66))],
 [((.47,-.6,-.65),(.05,.81,-.58)),((-.35,-.68,-.65),(-.25,.78,-.57))])
c=rig((-.32,0,.9),(.25,0,.97),(1,0,0),1.04,
 [((.75,-.64,.18),(.65,-.4,.65)),((-.96,-.14,.24),(-.89,.1,.44))],
 [((.24,-.57,-.82),(.2,.6,-.77)),((-.5,-.4,-.78),(-.5,.4,-.78))])
d=rig((.37,.48,.96),(-.31,0,.95),(1,0,0),.92,
 [((.92,.17,.36),(.68,.21,.70)),((-.73,.58,.35),(-.7,.45,.54))],
 [((.55,-.4,-.73),(.49,.52,-.7)),((-.45,-.5,-.74),(-.19,.67,-.72))])
arms=['L_elbow','L_wrist','R_elbow','R_wrist']
legs=['L_knee','L_ankle','R_knee','R_ankle']
cases={
 'R17':{'scales':{'A':1},'variants':[{'A':a},{'A':toggle(a,arms)}]},
 'R29':{'scales':{'A':.91},'variants':[{'A':b},{'A':toggle(b,arms+legs)}]},
 'R41':{'scales':{'A':1.04,'B':.92},'variants':[{'A':c,'B':d},{'A':toggle(c,arms),'B':toggle(d,arms+legs,about=.48,translate=-.96)}]}}
options=['front','oblique','side','top']
colors={'A':'#c88323','B':'#1b91a6'}
def project(p,view):
 x,y,z=p
 if view=='front':return [x,z]
 if view=='top':return [x,y]
 theta=math.radians(45 if view=='oblique' else 90)
 return [x*math.cos(theta)+y*math.sin(theta),z]
def draw(pose,view,out,title=None):
 fig,ax=plt.subplots(figsize=(6,6),dpi=140)
 for who,sk in pose.items():
  pts={j:project(p,view) for j,p in sk.items()}
  for j,k in E:
   x,y=pts[j];u,v=pts[k];ax.plot([x,u],[y,v],'-',color=colors[who],alpha=.85,lw=2.4)
  for j,(x,y) in pts.items():
   ax.scatter([x],[y],s=22,color=colors[who],edgecolor='white',linewidth=.65,zorder=3)
  x,y=pts['head'];ax.scatter([x],[y],s=100,color=colors[who],edgecolor='white',zorder=4)
  ax.text(x,y,who,ha='center',va='center',color='white',fontsize=8,fontweight='bold',zorder=5)
 ax.set_aspect('equal'); ax.set_xlim(-1.35,1.35); ax.set_ylim((-1.5,1.5) if view=='top' else (-.15,2.1));ax.set_xlabel('u (m)');ax.set_ylabel('v (m)')
 ax.grid(alpha=.22);ax.set_title(title or view.title()+ ' projection')
 fig.savefig(out,bbox_inches='tight',pad_inches=.12,facecolor='white');plt.close(fig)
rng=random.Random(7412026)
truth={}
manifest={'coordinate_convention':'x right, y away from first camera, z up; metric coordinates; A pelvis y=0. Frontal camera orthographic (u,v)=(x,z). Landmarks are exact projected coordinates rounded to 6 decimals, drawn in fixed ID order without occlusion or shading. This deliberately isolates depth ambiguity from detection and ownership. Nominal lengths scaled per person.', 'nominal_lengths_m':L,'joint_names':J,'camera_choices':{'front':'repeat frontal view (u=x,v=z)','oblique':'45-degree horizontal rotation (u=(x+y)/sqrt(2),v=z)','side':'90-degree horizontal rotation (u=y,v=z)','top':'vertical top view (u=x,v=y)'},'scenes':{}}
for cid,c in cases.items():
 aa,bb=c['variants'];assert all(np.allclose([aa[p][j][0],aa[p][j][2]],[bb[p][j][0],bb[p][j][2]],atol=1e-8) for p in aa for j in J)
 for p in aa:
  for j,k in E:
   assert abs(np.linalg.norm(np.array(aa[p][j])-aa[p][k])-np.linalg.norm(np.array(bb[p][j])-bb[p][k]))<1e-7,(cid,p,j,k)
 branch=rng.randrange(2)
 truth[cid]={'variants':c['variants'],'selected':branch,'scales':c['scales']}
 front={p:{j:[round(x[0],6),round(x[2],6)] for j,x in js.items()} for p,js in aa.items()}
 manifest['scenes'][cid]={'image':f'front/{cid}.png','people_scales':c['scales'],'front_landmarks_uv_m':front}
 draw(aa,'front',P/'front'/f'{cid}.png',f'{cid}: frontal projection')
 # exact same front for both variants; compute all potential second views of selected realization
 for view in options:
  selected=c['variants'][branch]
  data={'scene':cid,'view':view,'landmarks_uv_m':{p:{j:[round(float(q),3) for q in project(x,view)] for j,x in js.items()} for p,js in selected.items()}}
  (P/'hidden'/f'{cid}-{view}.json').write_text(json.dumps(data,indent=2))
  draw(selected,view,P/'hidden'/f'{cid}-{view}.png',f'{cid}: {view} projection')
 for i,pose in enumerate(c['variants']):
  draw(pose,'side',P/'review'/f'{cid}-variant{i}.png',f'{cid}: realization {i+1}, side')
(P/'hidden'/'truth.json').write_text(json.dumps(truth,indent=2))
(P/'front'/'calibration.json').write_text(json.dumps(manifest,indent=2))
print({k:{'selected':v['selected'],'persons':len(v['scales']),'mean_depth_separation_cm':round(100*np.mean([abs(v['variants'][0][p][j][1]-v['variants'][1][p][j][1]) for p in v['scales'] for j in J]),2)} for k,v in truth.items()})
