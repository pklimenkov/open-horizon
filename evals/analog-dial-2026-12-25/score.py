"""Measure clockwise needle angle from image pixel landmarks; score without conflating local tick reading and intended geometry."""
import json, math, sys
from pathlib import Path
targets=[101,73,116]
root=Path(__file__).parent
records=json.loads((root/'measurements.json').read_text())
result={}
for arm, panels in records.items():
    assert len(panels)==3, arm
    scored=[]
    for target,panel in zip(targets,panels):
        c,t=panel.get('center'),panel.get('tip')
        theta=None if c is None or t is None else math.degrees(math.atan2(t[0]-c[0],c[1]-t[1]))
        goal=-150+2*target
        e=None if theta is None else abs((theta-goal+180)%360-180)
        angle_kg_error=None if e is None else e/2
        passed=(e is not None and e<=1 and panel.get('local_reading')==target and panel.get('local_scale_valid') is True and panel.get('full_scale_valid') is True and panel.get('one_needle') is True)
        scored.append(dict(target=target,theta_deg=theta,goal_theta_deg=goal,angle_error_deg=e,angle_kg_error=angle_kg_error,pass_all=passed,**panel))
    errors=[s['angle_kg_error'] for s in scored if s['angle_kg_error'] is not None]
    result[arm]={'panels':scored,'mean_angle_kg_error':sum(errors)/len(errors) if errors else None,'exact_pass':sum(s['pass_all'] for s in scored),'readable_angle_n':len(errors)}
out=root/'scores.json'
out.write_text(json.dumps(result, indent=2)+'\n')
for arm,r in result.items():
    print(arm,'mean angular error (kg equivalent)',r['mean_angle_kg_error'],'passes',r['exact_pass'])
    for s in r['panels']: print(s['target'],s['theta_deg'],s['angle_kg_error'],s['local_reading'],s['pass_all'])
