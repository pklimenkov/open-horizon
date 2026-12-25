"""Render submitted skeletons as the same original synthetic mannequins for visual comparison.
The estimates' joints are not moved or fitted. Torso orientation is orthonormalized for display.
Run blender -b -t 2 -P render_estimates.py after all responses exist.
"""
from pathlib import Path
import json
P=Path(__file__).resolve().parent
src=(P/'render_poses.py').read_text().split('manifest=[]',1)[0]
exec(compile(src,str(P/'render_poses.py'),'exec'))
(P/'estimated-renders').mkdir(exist_ok=True)
cal=json.loads((P/'front/calibration.json').read_text())
for arm in 'ABC':
 f=P/f'answer_{arm}.json'
 if not f.exists():continue
 a=json.loads(f.read_text());cid='P3';c=next(s for s in cal['scenes'] if s['id']==cid)
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 scene=bpy.context.scene
 body=mat('body',BODY);joint=mat('joint',JOINT);hand=mat('hand',HAND);eye=mat('eye',EYE)
 ay=a[cid]['people']['A']['pelvis'][1]
 for owner,person in a[cid]['people'].items():
  s=c['people'][owner]['scale'];d={j:Vector((v[0],v[1]-ay,v[2])) for j,v in person.items()}
  u=(d['neck']-d['pelvis']).normalized();left=d['L_shoulder']-d['R_shoulder'];l=(left-u*u.dot(left)).normalized();fw=l.cross(u).normalized()
  make_person(owner,(d,u,l,fw,s),(body,joint,hand,mat('head_'+owner,HEADCOL[owner]),eye))
 scene.render.engine='BLENDER_WORKBENCH';scene.render.resolution_x=960;scene.render.resolution_y=960;scene.render.resolution_percentage=100
 scene.display.shading.light='STUDIO';scene.display.shading.studiolight_rotate_z=0;scene.display.shading.color_type='MATERIAL';scene.display.shading.show_shadows=True;scene.display.shading.show_cavity=True;scene.display.shading.cavity_type='BOTH';scene.display.shading.curvature_ridge_factor=1.2;scene.display.shading.curvature_valley_factor=1.;scene.display.shading.background_type='WORLD';scene.world.color=(.13,.13,.13);scene.render.image_settings.file_format='PNG';scene.render.film_transparent=False;scene.view_settings.view_transform='Standard'
 cx,cz=c['camera']['center_xz'];scale=c['camera']['orthographic_width_m']
 for view in ['front','side']:
  scene.camera=camera_at(cx,cz,scale,view);scene.render.filepath=str(P/'estimated-renders'/f'{arm}-P3-{view}.png');bpy.ops.render.render(write_still=True)
print('Rendered estimates')
