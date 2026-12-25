"""Numerical and actual rendered visibility evaluation for hidden-limb pose editing.
Run blender -b -t 2 -P evaluate_edits.py after all response files exist.
"""
from pathlib import Path
import json,math
from statistics import mean
P=Path(__file__).resolve().parent
exec(compile((P/'render_poses.py').read_text().split('manifest=[]',1)[0],str(P/'render_poses.py'),'exec'))
(P/'results').mkdir(exist_ok=True)
cal=json.loads((P/'front/calibration.json').read_text());targets=json.loads((P/'targets.json').read_text())
report={}
def finite(x):return type(x) in (float,int) and math.isfinite(x)
def setup(cid,conf,d):
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 scene=bpy.context.scene
 body=mat('body',BODY);joint=mat('joint',JOINT);hand=mat('hand',HAND);eye=mat('eye',EYE)
 u=(d['neck']-d['pelvis']).normalized();left=d['L_shoulder']-d['R_shoulder'];l=(left-u*u.dot(left)).normalized();fw=l.cross(u).normalized()
 s=conf['people']['A']['scale']
 make_person('A',(d,u,l,fw,s),(body,joint,hand,mat('head_A',HEADCOL['A']),eye))
 if cid=='E2':
  b=targets[cid]['occluder'];bpy.ops.mesh.primitive_cube_add(size=1,location=(b['center_xz_m'][0],b['center_y_m'],b['center_xz_m'][1]))
  o=bpy.context.object;o.dimensions=(b['width_m'],b['thickness_m'],b['height_m']);tag(o,'occluder','occluder','block',mat('occluder',(.32,.33,.36,1)))
 cx,cz=conf['camera']['center_xz'];scale=conf['camera']['orthographic_width_m']
 scene.camera=camera_at(cx,cz,scale,'front');scene.render.engine='BLENDER_WORKBENCH';scene.render.resolution_x=960;scene.render.resolution_y=960;scene.render.resolution_percentage=100
 scene.display.shading.light='STUDIO';scene.display.shading.studiolight_rotate_z=0;scene.display.shading.color_type='MATERIAL';scene.display.shading.show_shadows=True;scene.display.shading.show_cavity=True;scene.display.shading.cavity_type='BOTH';scene.display.shading.curvature_ridge_factor=1.2;scene.display.shading.curvature_valley_factor=1.;scene.display.shading.background_type='WORLD';scene.world.color=(.13,.13,.13);scene.render.image_settings.file_format='PNG';scene.render.film_transparent=False;scene.view_settings.view_transform='Standard'
 bpy.context.view_layer.update()
 return scene
for arm in 'ABC':
 f=P/f'answer_{arm}.json'
 if not f.exists():continue
 a=json.loads(f.read_text());report[arm]={}
 for cid,t in targets.items():
  conf=next(x for x in cal['scenes'] if x['id']==cid)
  gold=json.loads((P/'truth'/f'{cid}.json').read_text())['people']['A']['joints'];data=a.get(cid,{})
  before=data.get('before',{});edit=data.get('edit',{});js=t['edit_joints'];anchor=t['anchor']
  valid=(set(before)==set(J) and set(edit)==set(js) and all(isinstance(v,list) and len(v)==3 and all(finite(x) for x in v) for v in [*before.values(),*edit.values()]))
  if not valid:report[arm][cid]={'valid':False,'pass':False};continue
  ay=before['pelvis'][1];before={j:Vector((v[0],v[1]-ay,v[2])) for j,v in before.items()};ed={j:Vector((v[0],v[1]-ay,v[2])) for j,v in edit.items()};after=before|ed
  s=conf['people']['A']['scale'];g={j:Vector(v['xyz']) for j,v in gold.items()}
  length1=(.30 if cid=='E1' else .43)*s;length2=(.26 if cid=='E1' else .42)*s
  target=t.get('target_wrist_xz_m',t.get('target_ankle_xz_m'));end=after[js[1]]
  error=math.hypot(end.x-target[0],end.z-target[1])
  errors=[abs((after[js[0]]-after[anchor]).length-length1)/length1,abs((after[js[1]]-after[js[0]]).length-length2)/length2]
  ga=abs((after[js[0]]-g[anchor]).length-length1)/length1
  r={'valid':True,'source_3d_cm':mean((before[j]-g[j]).length*100 for j in J),'source_hidden_3d_cm':mean((before[j]-g[j]).length*100 for j in js),'source_hidden_depth_cm':mean(abs(before[j].y-g[j].y)*100 for j in js),'source_visible_front_cm':mean(math.hypot(before[j].x-g[j].x,before[j].z-g[j].z)*100 for j in J if gold[j]['visible_proxy']),'target_error_cm':error*100,'target_ok':error<=t['radius_m'],'edit_bone_errors_pct':[e*100 for e in errors],'edit_bones_ok':all(e<=.05 for e in errors),'gold_anchor_first_bone_error_pct':ga*100,'gold_anchor_ok':ga<=.05,'unchanged_other_joints':len(J)-len(js),'notes':data.get('notes','')}
  scene=setup(cid,conf,before);scene.render.filepath=str(P/'results'/f'{arm}-{cid}-before.png');bpy.ops.render.render(write_still=True)
  scene=setup(cid,conf,after)
  deps=bpy.context.evaluated_depsgraph_get();vis={}
  for j in js:
   point=after[j];origin=Vector((point.x,-8,point.z));hit,location,normal,index,obj,matrix=scene.ray_cast(deps,origin,Vector((0,1,0)),distance=16)
   vis[j]={'visible':bool(hit and obj.get('owner')=='A' and str(obj.get('part','')).startswith(j[:2]) and abs(point.y-location.y)<=.17*s),'hit':obj.name if hit else None}
  r['edited_visibility']=vis;r['both_visible']=all(v['visible'] for v in vis.values())
  r['pass']=r['valid'] and r['target_ok'] and r['edit_bones_ok'] and r['both_visible']
  scene.render.filepath=str(P/'results'/f'{arm}-{cid}-after.png');bpy.ops.render.render(write_still=True)
  report[arm][cid]=r
(P/'scores.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
