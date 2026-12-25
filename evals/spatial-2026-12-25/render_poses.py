"""Generate three original 3D articulated mannequin scenes and calibrated orthographic views."""
import bpy, math, json, os
from mathutils import Vector, Matrix
from pathlib import Path
P=Path(__file__).resolve().parent
for folder in ('front','side','truth'):(P/folder).mkdir(exist_ok=True)
S=960
HEADCOL={'A':(.86,.47,.12,1),'B':(.09,.70,.73,1),'C':(.88,.23,.42,1),'D':(.52,.39,.86,1)}
BODY=(.18,.30,.48,1);JOINT=(.10,.19,.31,1);HAND=(.60,.65,.71,1);EYE=(.018,.027,.039,1)
LENGTH={'pelvis_neck':.54,'neck_head':.205,'shoulder_width':.39,'hip_width':.27,'upper_arm':.30,'forearm':.26,'thigh':.43,'shin':.42}
J=['pelvis','neck','head','L_shoulder','L_elbow','L_wrist','R_shoulder','R_elbow','R_wrist','L_hip','L_knee','L_ankle','R_hip','R_knee','R_ankle']
def v(a):return Vector(a)
def unit(a):return v(a).normalized()
def mk(p,u,l,scale,ld,rd,lleg,rleg):
 p=v(p);u=unit(u);l=unit(v(l)-u*u.dot(v(l)));f=l.cross(u).normalized()
 s=scale;neck=p+u*LENGTH['pelvis_neck']*s
 d={'pelvis':p,'neck':neck,'head':neck+u*LENGTH['neck_head']*s}
 for tag,sgn,arm,leg in [('L',1,ld,lleg),('R',-1,rd,rleg)]:
  shoulder=neck-u*.075*s+l*sgn*LENGTH['shoulder_width']*s/2
  elbow=shoulder+unit(arm[0])*LENGTH['upper_arm']*s
  wrist=elbow+unit(arm[1])*LENGTH['forearm']*s
  hip=p+l*sgn*LENGTH['hip_width']*s/2
  knee=hip+unit(leg[0])*LENGTH['thigh']*s
  ankle=knee+unit(leg[1])*LENGTH['shin']*s
  d.update({tag+'_shoulder':shoulder,tag+'_elbow':elbow,tag+'_wrist':wrist,tag+'_hip':hip,tag+'_knee':knee,tag+'_ankle':ankle})
 return d,u,l,f,s
# All directions are world vectors. Camera at negative y; x right, z up.
scenes={
 'P1':{'title':'Folded seated twist','rigs':{'A':mk((0,0,.98),(.23,.18,.96),(.91,.42,0),1,
 ((.65,-.50,-.45),(-.78,-.32,.45)),((-.73,.48,-.48),(.70,.65,.20)),
 ((.26,-.78,-.57),(-.12,.91,-.40)),((-.20,.72,-.66),(.66,-.63,-.41)))},'center':(0,1.00),'ortho':2.65},
 'P2':{'title':'Two interlaced acrobats','rigs':{
 'A':mk((-.46,0,.93),(.43,.11,.90),(.98,.15,0),1,
 ((.88,-.30,.36),(.57,.53,.60)),((-.83,.23,.51),(-.69,-.20,.69)),
 ((.70,-.31,-.64),(-.15,.85,-.50)),((-.65,-.10,-.75),(-.48,.57,-.66))),
 'B':mk((.43,.42,1.07),(-.44,-.12,.89),(.86,-.50,0),.96,
 ((.73,.46,.50),(-.37,.49,.79)),((-.78,-.50,-.36),(-.85,.30,-.42)),
 ((.55,.47,-.69),(.49,-.77,-.40)),((-.54,-.54,-.65),(.30,.75,-.58)))},'center':(0,1.04),'ortho':3.20},
 'P3':{'title':'Four-person snowflake','rigs':{
 'A':mk((-.78,0,.67),(.70,.08,.71),(.70,.05,-.70),1.08,
 ((.35,-.18,-.92),(-.05,-.1,-.99)),((-.93,-.17,.30),(-.99,.02,.10)),
 ((.12,.47,-.87),(.21,-.51,-.83)),((-.81,.09,-.58),(-.93,.18,-.31))),
 'C':mk((.78,.06,.67),(-.70,.08,.71),(.70,-.05,.70),1.08,
 ((.93,-.17,.30),(.99,.02,.10)),((-.35,-.18,-.92),(.05,-.1,-.99)),
 ((.81,.09,-.58),(.93,.18,-.31)),((-.12,.47,-.87),(-.21,-.51,-.83))),
 'B':mk((0,.39,1.54),(0,-.20,-.98),(-1,0,0),.84,
 ((-.83,-.2,.51),(.38,.09,.92)),((.83,-.20,.51),(-.38,.09,.92)),
 ((-.72,.08,.69),(-.63,-.16,.76)),((.72,.08,.69),(.63,-.16,.76))),
 'D':mk((0,.94,1.68),(0,-.91,-.41),(1,0,0),.78,
 ((.86,-.3,-.4),(.77,-.5,.4)),((-.86,-.3,-.4),(-.77,-.5,.4)),
 ((.04,.91,.41),(-.03,-.58,.81)),((-.04,.91,.41),(.03,-.58,.81)))},'center':(0,1.23),'ortho':3.45}
}
def mat(name,color):
 m=bpy.data.materials.new(name);m.diffuse_color=color;return m
def tag(obj,name,owner,part,material):
 obj.name=name;obj['owner']=owner;obj['part']=part;obj.data.materials.append(material);obj.color=material.diffuse_color;return obj
def sphere(name,loc,dimensions,owner,part,material,axes=None):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,location=loc);o=bpy.context.object
 o.scale=dimensions
 if axes:
  # columns are local x,y,z
  o.rotation_euler=Matrix((axes[0],axes[1],axes[2])).transposed().to_euler()
 for p in o.data.polygons:p.use_smooth=True
 return tag(o,name,owner,part,material)
def rod(name,a,b,r1,r2,owner,part,material):
 delta=b-a
 bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=r1,radius2=r2,depth=delta.length,location=(a+b)/2)
 o=bpy.context.object;o.rotation_euler=delta.to_track_quat('Z','Y').to_euler()
 for p in o.data.polygons:p.use_smooth=True
 return tag(o,name,owner,part,material)
def make_person(owner,R,materials):
 d,u,l,f,s=R;m,j,h,head,eye=materials
 # Local axis x=anatomical left, local y=-forward, local z=torso direction.
 axes=(l,-f,u)
 mid=(d['pelvis']+d['neck'])/2
 sphere(owner+'_torso',mid,(.205*s,.111*s,.31*s),owner,'torso',m,axes)
 sphere(owner+'_pelvis',d['pelvis'],(.17*s,.106*s,.11*s),owner,'pelvis',m,axes)
 rod(owner+'_neck',d['neck']-u*.06*s,d['head'],.058*s,.064*s,owner,'neck',j)
 sphere(owner+'_head',d['head'],(.117*s,.105*s,.144*s),owner,'head',head,axes)
 # eyes and nose: cue front/back and orientation; distinct head material identifies mannequin.
 for sign in (-1,1):
  sphere(owner+'_eye',d['head']+f*.092*s+l*sign*.045*s+u*.026*s,(.018*s,.014*s,.017*s),owner,'head',eye,axes)
 sphere(owner+'_nose',d['head']+f*.108*s-u*.006*s,(.021*s,.027*s,.028*s),owner,'head',head,axes)
 for side in ['L','R']:
  for a,b,r1,r2 in [('shoulder','elbow',.066,.045),('elbow','wrist',.048,.033),('hip','knee',.083,.054),('knee','ankle',.057,.036)]:
   aa=d[side+'_'+a];bb=d[side+'_'+b]
   rod(owner+'_'+side+'_'+a+'_'+b,aa,bb,r1*s,r2*s,owner,side+'_'+a+'_'+b,m)
  for n,r in [('shoulder',.065),('elbow',.048),('wrist',.038),('hip',.080),('knee',.057),('ankle',.04)]:
   sphere(owner+'_'+side+'_'+n,d[side+'_'+n],(r*s,)*3,owner,side+'_'+n,j)
  w=d[side+'_wrist'];e=d[side+'_elbow'];direction=(w-e).normalized()
  # neutral hand near wrist, cylinder/capsule instead of extra skeleton link.
  end=w+direction*.085*s
  rod(owner+'_'+side+'_hand',w,end,.04*s,.033*s,owner,side+'_hand',h)
  sphere(owner+'_'+side+'_handtip',end,(.035*s,)*3,owner,side+'_hand',h)
  an=d[side+'_ankle'];toe=an+f*.10*s
  rod(owner+'_'+side+'_foot',an-f*.025*s,toe,.055*s,.045*s,owner,side+'_foot',h)
  sphere(owner+'_'+side+'_toe',toe,(.048*s,)*3,owner,side+'_foot',h)
def camera_at(cx,cz,scale,view):
 bpy.ops.object.camera_add(location=(cx,-8,cz) if view=='front' else (7,0,cz) if view=='side' else (4,-7,cz+1.6))
 cam=bpy.context.object;aim=Vector((cx,0,cz));cam.rotation_euler=(aim-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=scale;cam.data.lens=50;return cam
def render_scene(cid,conf):
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 for m in list(bpy.data.materials):
  if not m.users:bpy.data.materials.remove(m)
 scene=bpy.context.scene
 body=mat('body',BODY);joint=mat('joint',JOINT);hand=mat('hand',HAND);eye=mat('eye',EYE)
 minz=min(d[2] for R in conf['rigs'].values() for d in R[0].values())
 # no floor/forces implied; shift all bodies up if feet would fall below frame.
 shift=max(0,.10-minz)
 for name,R in conf['rigs'].items():
  for p in R[0].values():p.z+=shift
  make_person(name,R,(body,joint,hand,mat('head_'+name,HEADCOL[name]),eye))
 cx,cz=conf['center'];cz+=shift;scale=conf['ortho']
 cam=camera_at(cx,cz,scale,'front');scene.camera=cam
 scene.render.engine='BLENDER_WORKBENCH'
 scene.render.resolution_x=S;scene.render.resolution_y=S;scene.render.resolution_percentage=100
 scene.display.shading.light='STUDIO';scene.display.shading.studiolight_rotate_z=0;scene.display.shading.color_type='MATERIAL'
 scene.display.shading.show_shadows=True;scene.display.shading.show_cavity=True;scene.display.shading.cavity_type='BOTH'
 scene.display.shading.curvature_ridge_factor=1.2;scene.display.shading.curvature_valley_factor=1.0
 scene.display.shading.background_type='WORLD';scene.world.color=(.13,.13,.13);scene.render.image_settings.file_format='PNG';scene.render.film_transparent=False
 scene.view_settings.view_transform='Standard'
 bpy.context.view_layer.update()
 # Gauge: depth relative to A pelvis. Occlusion proxy: ray hits object belonging to same person near depth of landmark.
 deps=bpy.context.evaluated_depsgraph_get();ay=conf['rigs']['A'][0]['pelvis'].y
 people={}
 for name,R in conf['rigs'].items():
  d,u,l,f,s=R;result={}
  for k,point in d.items():
   origin=Vector((point.x,-8,point.z));hit,location,normal,index,obj,matrix=scene.ray_cast(deps,origin,Vector((0,1,0)),distance=16)
   vis=bool(hit and obj.get('owner')==name and abs(point.y-location.y)<=.16*s)
   result[k]={'xyz':[round(point.x,5),round(point.y-ay,5),round(point.z,5)],'pixel':[round(S/2+(point.x-cx)*S/scale,3),round(S/2-(point.z-cz)*S/scale,3)],'visible_proxy':vis,'front_hit':obj.name if hit else None}
  people[name]={'scale':s,'joints':result}
 (P/'truth'/f'{cid}.json').write_text(json.dumps({'id':cid,'camera':{'center_xz':[cx,cz],'orthographic_width_m':scale,'resolution':[S,S]},'people':people},indent=2)+'\n')
 scene.render.filepath=str(P/'front'/f'{cid}.png');bpy.ops.render.render(write_still=True)
 scene.camera=camera_at(cx,cz,scale,'side');scene.render.filepath=str(P/'side'/f'{cid}-side.png');bpy.ops.render.render(write_still=True)
 scene.camera=camera_at(cx,cz,scale,'oblique');scene.render.filepath=str(P/'side'/f'{cid}-oblique.png');bpy.ops.render.render(write_still=True)
 # save .blend source per scene for independent checks (camera reset front)
 scene.camera=cam;bpy.ops.wm.save_as_mainfile(filepath=str(P/'truth'/f'{cid}.blend'))
 return {'id':cid,'image':f'front/{cid}.png','camera':{'center_xz':[cx,cz],'orthographic_width_m':scale,'resolution':[S,S]},'people':{k:{'head_color':{'A':'orange','B':'turquoise','C':'rose','D':'violet'}[k],'scale':R[-1]} for k,R in conf['rigs'].items()}}
manifest=[]
for cid,conf in scenes.items():manifest.append(render_scene(cid,conf))
(P/'front'/'calibration.json').write_text(json.dumps({'scenes':manifest,'joints':J,'nominal_lengths_m':LENGTH,'camera_axis':'front looks along positive y; x right, z up; y relative to A pelvis, positive farther away','scale_note':'nominal lengths multiplied by person scale; shoulder/hip widths straight across; neck to shoulder line 0.075m along torso. Heads are colored solely as person IDs; limbs have identical blue material.'},indent=2)+'\n')
print('Rendered all scenes.')
