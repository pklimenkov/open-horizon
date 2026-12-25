"""Score independently submitted skeletons against one known synthetic 3D realization."""
import json, math, sys, itertools
from pathlib import Path
from statistics import mean
P=Path(__file__).resolve().parent
SCENES=['P1','P2','P3']
ARMS=['A','B','C']
EDGES=[('pelvis','neck'),('neck','head'),('L_shoulder','R_shoulder'),('L_hip','R_hip')]+[(s+'_'+a,s+'_'+b) for s in ['L','R'] for a,b in [('shoulder','elbow'),('elbow','wrist'),('hip','knee'),('knee','ankle')]]
def dist(a,b): return math.dist(a,b)
def proj(a,b): return math.hypot(a[0]-b[0],a[2]-b[2])
def avg(seq): return round(mean(seq),4) if seq else None
def pct(seq): return avg([100*x for x in seq])
def raw_stats(rows,bones,orders,ownership):
    d={'joints':len(rows),'valid_joints':sum(r['valid'] for r in rows)}
    for label,rs in [('all',rows),('visible',[r for r in rows if r['visible']]),('occluded',[r for r in rows if not r['visible']])]:
        v=[r for r in rs if r['valid']]
        d[label]={'n':len(rs),'valid':len(v),'front_cm':avg([r['front_cm'] for r in v]),'front_px':avg([r['front_px'] for r in v]),'error_3d_cm':avg([r['error_3d_cm'] for r in v]),'depth_cm':avg([r['depth_cm'] for r in v]),'interval_coverage_pct':pct([r['coverage'] for r in v]),'interval_width_cm':avg([r['width_cm'] for r in v])}
    d['bones']={'n':len(bones),'mean_abs_relative_error_pct':avg([100*b for b in bones]),'within_15_pct':pct([b<=.15 for b in bones])}
    d['depth_order']={'n':len(orders),'correct':orders.count('correct'),'wrong':orders.count('wrong'),'tie':orders.count('tie'),'accuracy_pct':pct([s=='correct' for s in orders])}
    d['nearest_owner']={'n':len(ownership),'correct':sum(ownership),'accuracy_pct':pct(ownership)}
    return d
def validate(est,truth):
    out={}; issues=[]
    people=est.get('people',{})
    if set(people)!=set(truth['people']): issues.append('person ID mismatch')
    for p,person in truth['people'].items():
        e=people.get(p,{})
        if set(e)!=set(person['joints']): issues.append(f'{p}: joint keys mismatch')
        for j in person['joints']:
            a=e.get(j)
            if isinstance(a,list) and len(a)==6 and all(type(i) in (float,int) and math.isfinite(i) for i in a[:5]) and a[3]<=a[1]<=a[4] and a[5] in ['visible','inferred','uncertain']:
                out[p,j]=a[:]
            else: issues.append(f'{p}/{j}: invalid or missing')
    return out,issues
def score(scene,truth,est):
    a,issues=validate(est,truth)
    if ('A','pelvis') not in a:
        issues.append('gauge unavailable'); a={}; offset=None
    else:
        offset=a['A','pelvis'][1]
        for v in a.values():
            for ix in [1,3,4]:v[ix]-=offset
    t={(p,j):v for p,person in truth['people'].items() for j,v in person['joints'].items()}
    k=960/truth['camera']['orthographic_width_m']
    rows=[]; bones=[]; orders=[]; own=[]
    for pj,v in t.items():
        xyz=v['xyz']; vis=v['visible_proxy']; e=a.get(pj)
        r={'scene':scene,'person':pj[0],'joint':pj[1],'visible':vis,'valid':e is not None}
        if e is not None:
            r.update(front_cm=100*proj(e,xyz),front_px=k*proj(e,xyz),error_3d_cm=100*dist(e[:3],xyz),depth_cm=100*abs(e[1]-xyz[1]),coverage=e[3]<=xyz[1]<=e[4],width_cm=100*(e[4]-e[3]))
            peers=[(q,qv['xyz']) for q,qv in t.items() if q!=pj and q[1]==pj[1] and qv['visible_proxy']]
            if vis and peers and all(proj(xyz,qv)>=.18 for q,qv in peers):
                own.append(proj(e,xyz) <= min(proj(e,qv) for q,qv in peers))
        rows.append(r)
    for p in truth['people']:
        for j,l in EDGES:
            if (p,j) in a and (p,l) in a:
                target=dist(t[p,j]['xyz'],t[p,l]['xyz'])
                bones.append(abs(dist(a[p,j][:3],a[p,l][:3])-target)/target)
    for q,r in itertools.combinations(t,2):
        if q[0]==r[0] or q not in a or r not in a:continue
        x,y=t[q]['xyz'],t[r]['xyz']
        dd=x[1]-y[1]
        if proj(x,y)<=.18 and abs(dd)>=.15:
            pd=a[q][1]-a[r][1]
            orders.append('tie' if abs(pd)<=.03 else 'correct' if dd*pd>0 else 'wrong')
    return rows,bones,orders,own,issues,offset
def main():
    report={}
    for arm in ARMS:
        f=P/f'answer_{arm}.json'
        if not f.exists(): continue
        est=json.loads(f.read_text()); rs=[];bs=[];os=[];owns=[]; per={}; issues=[]
        for scene in SCENES:
            truth=json.loads((P/'truth'/f'{scene}.json').read_text())
            r,b,o,w,i,offset=score(scene,truth,est.get(scene,{}))
            rs+=r;bs+=b;os+=o;owns+=w
            per[scene]=raw_stats(r,b,o,w)|{'issues':i,'gauge_offset_m':offset}
            issues.extend([f'{scene}: {x}' for x in i])
        report[arm]={'pooled':raw_stats(rs,bs,os,owns),'scenes':per,'issues':issues,'joint_rows':rs}
    (P/'scores.json').write_text(json.dumps(report,indent=2))
    print(json.dumps({arm:{'pooled':res['pooled'],'scenes':{s:{'all':v['all'],'visible':v['visible'],'bones':v['bones'],'depth_order':v['depth_order']} for s,v in res['scenes'].items()},'issues':res['issues']} for arm,res in report.items()},indent=2))
if __name__=='__main__': main()
