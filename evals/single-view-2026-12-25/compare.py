import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).parent
scores=json.loads((P/'scores.json').read_text())
colors={'A':'#d99b37','B':'#21aab5','C':'#dd6b93','D':'#9573dd'}
edges=[('pelvis','neck'),('neck','head'),('L_shoulder','R_shoulder'),('L_hip','R_hip'),('neck','L_shoulder'),('neck','R_shoulder'),('pelvis','L_hip'),('pelvis','R_hip')]+[(s+'_'+a,s+'_'+b) for s in ['L','R'] for a,b in [('shoulder','elbow'),('elbow','wrist'),('hip','knee'),('knee','ankle')]]
names=['Truth','A · Baseline','B · Model Before Output','C · Spatial workflow']
fig,axes=plt.subplots(2,4,figsize=(12,6.6),layout='constrained',facecolor='#fafafa')
scene='P3';t=json.loads((P/'truth'/f'{scene}.json').read_text())
data=[{p:{j:z['xyz'] for j,z in a['joints'].items()} for p,a in t['people'].items()}]
for a in 'ABC':
 e=json.loads((P/f'answer_{a}.json').read_text())[scene]['people']; off=e['A']['pelvis'][1]; data.append({p:{j:[v[0],v[1]-off,v[2]] for j,v in js.items()} for p,js in e.items()})
xs=[v[0] for d in data for p in d.values() for v in p.values()];ys=[v[1] for d in data for p in d.values() for v in p.values()];zs=[v[2] for d in data for p in d.values() for v in p.values()]
for r,dim in enumerate([0,1]):
 for col,d in enumerate(data):
  ax=axes[r,col];ax.set_title(names[col] if r==0 else ('Side · exact depth' if col==0 else f"Side · depth MAE {scores['ABC'[col-1]]['scenes'][scene]['all']['depth_cm']:.1f} cm"),fontsize=9.5)
  for p,js in d.items():
   for a,b in edges:
    v,w=js[a],js[b]; ax.plot([v[dim],w[dim]],[v[2],w[2]],'-o',color=colors[p],lw=1.6,markersize=2.7)
   ax.scatter(js['head'][dim],js['head'][2],s=48,color=colors[p],edgecolor='white',linewidth=.6,zorder=3)
  span=t['camera']['orthographic_width_m']
  cx=t['camera']['center_xz'][0] if dim==0 else 0
  cz=t['camera']['center_xz'][1]
  ax.set(xlim=(cx-span/2,cx+span/2),ylim=(cz-span/2,cz+span/2),aspect='equal',facecolor='#f4f7f8')
  ax.grid(color='#e1e6e9',linewidth=.6);ax.tick_params(labelsize=7)
  if col==0:ax.set_ylabel('Front · height (m)' if r==0 else 'Side · height (m)',fontsize=9)
  if r==1:ax.set_xlabel('Depth (m)',fontsize=8)
fig.suptitle('P3 — single frontal image, three people, three reconstructions',fontsize=14,fontweight='bold')
fig.savefig(P/'Single-View-comparison.png',dpi=145,bbox_inches='tight')
