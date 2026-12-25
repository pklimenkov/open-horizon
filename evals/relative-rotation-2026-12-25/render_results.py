"""Render actual post-rotation 3D hypotheses and ground-truth worlds, not generative edits."""
from pathlib import Path
import math,json
P=Path(__file__).resolve().parent
exec(compile((P/'render_poses.py').read_text().split('manifest=[]',1)[0],str(P/'render_poses.py'),'exec'))
(P/'results').mkdir(exist_ok=True)
cal=json.loads((P/'input/calibration.json').read_text())
targets=json.loads((P/'targets.json').read_text())
def setup(q,d,conf,uncover=False):
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 scene=bpy.context.scene
 body=mat('body',BODY);joint=mat('joint',JOINT);hand=mat('hand',HAND);eye=mat('eye',EYE)
 u=(d['neck']-d['pelvis']).normalized();left=d['L_shoulder']-d['R_shoulder'];l=(left-u*u.dot(left)).normalized();fw=l.cross(u).normalized()
 s=conf['people']['A']['scale']
 make_person('A',(d,u,l,fw,s),(body,joint,hand,mat('head_A',HEADCOL['A']),eye))
 if not uncover:
  b=targets[q]['occluder'];bpy.ops.mesh.primitive_cube_add(size=1,location=(b['center_xz_m'][0],b['center_y_m'],b['center_xz_m'][1]))
  o=bpy.context.object;o.dimensions=(b['width_m'],b['thickness_m'],b['height_m']);tag(o,'occluder','occluder','block',mat('occluder',(.32,.33,.36,1)))
 scene.render.engine='BLENDER_WORKBENCH';scene.render.resolution_x=960;scene.render.resolution_y=960;scene.render.resolution_percentage=100
 scene.display.shading.light='STUDIO';scene.display.shading.studiolight_rotate_z=0;scene.display.shading.color_type='MATERIAL';scene.display.shading.show_shadows=False;scene.display.shading.show_cavity=False;scene.display.shading.background_type='WORLD';scene.world.color=(.13,.13,.13);scene.render.image_settings.file_format='PNG';scene.render.film_transparent=False;scene.view_settings.view_transform='Standard'
 return scene
def render(q,d,name,views):
 conf=next(x for x in cal['scenes'] if x['id']==q)
 scene=setup(q,d,conf)
 cx,cz=conf['camera']['center_xz'];scale=conf['camera']['orthographic_width_m']
 for view in views:
  if view=='front-uncovered':
   scene=setup(q,d,conf,True)
  scene.camera=camera_at(cx,cz,scale,'front' if view.startswith('front') else view)
  scene.render.filepath=str(P/'results'/f'{name}-{view}.png');bpy.ops.render.render(write_still=True)
for q,w in [('Q1','R1'),('Q2','R2a'),('Q2','R2b')]:
 t=targets[q];g=json.loads((P/'truth'/f'{w}.json').read_text())['people']['A']['joints'];d={j:Vector(v['xyz']) for j,v in g.items()}
 pivot=d[t['anchor']];r=Matrix.Rotation(math.radians(t['angle_deg']),3,Vector(t['axis']))
 for j in t['moved']:d[j]=pivot+r@(d[j]-pivot)
 render(q,d,w+'-truth-after',['front','side','front-uncovered'])
for arm in 'ABC':
 f=P/f'answer_{arm}.json'
 if not f.exists():continue
 e=json.loads(f.read_text())
 for q in ('Q1','Q2'):
  before=e[q]['before'];edit=e[q]['edit'];ay=before['pelvis'][1];d={j:Vector((v[0],v[1]-ay,v[2])) for j,v in (before|edit).items()}
  render(q,d,f'{arm}-{q}-after',['side','front-uncovered'])
print('done')
