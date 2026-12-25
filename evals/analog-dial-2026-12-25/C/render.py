#!/usr/bin/env python3
"""Deterministic studio-style render: one physical-scale design, three measurements.
Coordinate convention: angle zero upwards, clockwise positive.
Run: python render.py (Pillow, NumPy; DejaVu Sans Condensed).
"""
from pathlib import Path
import math, json, hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
ROOT=Path(__file__).resolve().parent
W,H,S=760,800,2
CX,CY=380,307
FACE_R=237
TICK_R=225
NEEDLE_R=219
LABEL_R=184
READINGS=(101,73,116)
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf"
FONT_BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"
rng=np.random.default_rng(20261225)

def angle(k): return -150+2*k
def point(r,deg):
 t=math.radians(deg); return (CX+r*math.sin(t), CY-r*math.cos(t))
def xy(p):return tuple(round(c*S) for c in p)
def pbox(b):return tuple(round(c*S) for c in b)
def rgb(a):return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGB')
def flat(c):return Image.new("RGB",(W*S,H*S),c)
def rounded(b,r):
 m=Image.new("L",(W*S,H*S)); ImageDraw.Draw(m).rounded_rectangle(pbox(b),radius=round(r*S),fill=255);return m
def disk(cx,cy,r):
 m=Image.new("L",(W*S,H*S)); ImageDraw.Draw(m).ellipse(pbox((cx-r,cy-r,cx+r,cy+r)),fill=255);return m
def paste(base,layer,mask):base.paste(layer,(0,0),mask)
def font(size,bold=False): return ImageFont.truetype(FONT_BOLD if bold else FONT,round(size*S))
def text_center(draw,p,text,size,fill,bold=False):
 draw.text(xy(p),text,font=font(size,bold),fill=fill,anchor="mm",stroke_width=0)

# Model: one canonical tick table and shared dial face.
ticks=[{"kg":k,"angle_deg":angle(k),"long":k%10==0,"label":str(k) if k%10==0 else None,
        "outer_xy":point(TICK_R,angle(k)),"inner_xy":point(TICK_R-(19 if k%10==0 else 10),angle(k))}
       for k in range(151)]
assert len(ticks)==151 and sum(t["long"] for t in ticks)==16
assert [ticks[k]["angle_deg"] for k in (0,75,150)]==[-150,0,150]
assert all(abs(ticks[k+1]["angle_deg"]-ticks[k]["angle_deg"]-2)<1e-12 for k in range(150))
# Continuous analytic material gradients, never state-dependent.
Y,X=np.mgrid[0:H*S,0:W*S].astype(np.float32);X/=S;Y/=S
rx=X-CX; ry=Y-CY; rad=np.sqrt(rx*rx+ry*ry); phi=np.arctan2(ry,rx)
noise=rng.normal(0,.8,(H*S,W*S)).astype(np.float32)
def gray(v,offset=(0,0,0)):
 return rgb(np.stack([v+offset[0],v+offset[1],v+offset[2]],axis=-1))
bg=222-13*((X-350)/450)**2-7*((Y-260)/550)**2+noise*.6
base=gray(bg,(9,7,3))
# Ground contact shadow, separate from the object.
shadow=rounded((48,57,717,759),94).filter(ImageFilter.GaussianBlur(17*S))
shadow=shadow.point(lambda p:p*116//255)
paste(base,flat((63,57,49)),shadow)
# Outer chrome frame and sidewall, simulated directional polished specular.
shell=rounded((37,37,723,745),102)
u=(X-380)/343;v=(Y-390)/355
chrome=124+83*np.exp(-((u+.72)/.22)**2)+52*np.exp(-((u-.83)/.095)**2)+29*np.exp(-((v+.91)/.12)**2)-28*np.exp(-((v-.93)/.07)**2)+noise*1.6
paste(base,gray(chrome,(7,9,10)),shell)
frame2=rounded((43,42,717,739),98)
paste(base,gray(86+45*np.exp(-((v+.8)/.3)**2)+25*np.exp(-((u+.65)/.3)**2)+noise,(0,5,8)),frame2)
inner=rounded((51,49,709,731),92)
# Charcoal rubber body with embossed dot texture and soft highlights.
rubber=38+13*np.exp(-((u+.5)/.65)**2-((v+.25)/1.2)**2)-7*v+noise*1.4
# Micro-textured molded surface; fine periodic relief, subtle rather than busy.
gx=((X+1.5*np.floor(Y/8))%7)-3.5;gy=(Y%8)-4
rr=np.sqrt(gx*gx+gy*gy)
emb=np.where(rr<2.8,2+1.3*(gx+gy)/3.2,-1.2)
rubber+=emb
paste(base,gray(rubber,(-5,0,3)),inner)
# Molded foot pad: inset field with rounded shape and embossed repeated ribs.
pad_sh=rounded((112,565,648,702),37)
paste(base,flat((21,25,27)),pad_sh)
pad_hi=rounded((115,568,645,698),34)
padshade=45-7*(Y-575)/123+3*np.cos((X-380)/130)+noise*1.1
paste(base,gray(padshade,(-6,0,3)),pad_hi)
draw=ImageDraw.Draw(base)
for py in range(582,694,14):
 draw.rounded_rectangle(pbox((139,py,621,py+5)),radius=2*S,fill=(27,32,34))
 draw.rounded_rectangle(pbox((139,py+5,621,py+7)),radius=S,fill=(47,53,55))
# Dial assembly: ambient contact ring, polished chromed outer bezel.
shadow=disk(CX+1,CY+4,259).filter(ImageFilter.GaussianBlur(3*S))
paste(base,flat((13,16,17)),shadow)
outer=disk(CX,CY,255)
chromeR=(157+47*np.cos(phi+2.2)+33*np.cos(2*phi+1.1)-23*np.cos(3*phi-1.6)
       +38*np.exp(-((rad-252)/2.3)**2)-40*np.exp(-((rad-246)/1.2)**2)+noise*.45)
paste(base,gray(chromeR,(4,6,8)),outer)
paste(base,flat((60,65,68)),disk(CX,CY,244))
paste(base,gray(169+42*np.cos(phi+2.4)-25*np.cos(2*phi)+noise*.25,(7,8,7)),disk(CX,CY,242))
paste(base,flat((42,47,45)),disk(CX,CY,239))
# Warm paper/enamel dial face: edge shadow and faint diffuse lighting.
face=247-7*(rad/FACE_R)**2-8*np.exp(-((rad-(FACE_R-1.5))/3.2)**2)-1.4*(ry/FACE_R)+noise*.28
paste(base,gray(face,(5,2,-7)),disk(CX,CY,FACE_R))
# Scale legends are printed on face rather than overlaid. Blank bottom sector remains empty.
d=ImageDraw.Draw(base)
for t in ticks:
 a=xy(t["outer_xy"]);b=xy(t["inner_xy"])
 d.line((a,b), fill=(37,37,34), width=(3 if t["long"] else 2)*S)
 if t["label"] is not None:
  text_center(d,point(LABEL_R,t["angle_deg"]),t["label"],27,(33,34,32))
text_center(d,(CX,CY-94),"kg",23,(56,58,56),True)
# Delicate mounting center (identical under all needles).
d.ellipse(pbox((CX-12,CY-12,CX+12,CY+12)),fill=(75,78,77))
d.ellipse(pbox((CX-10,CY-10,CX+10,CY+10)),fill=(158,161,159))
# Each state is independent with exact same static pixels.
def needle_layer(kg):
 a=angle(kg);t=math.radians(a)
 v=np.array([math.sin(t),-math.cos(t)]);p=np.array([math.cos(t),math.sin(t)]);o=np.array([CX,CY])
 tip=o+NEEDLE_R*v
 # Slim red needle: 6 px root, 3.2 px middle, sharp point. No opposite counter-pointer.
 poly=[o-3.1*p,o+3.1*p,o+v*(NEEDLE_R-31)+1.55*p,tip,o+v*(NEEDLE_R-31)-1.55*p]
 mask=Image.new("L",base.size); m=ImageDraw.Draw(mask)
 m.polygon([xy(q) for q in poly],fill=255)
 m.ellipse(pbox((CX-7.5,CY-7.5,CX+7.5,CY+7.5)),fill=255)
 layer=base.copy()
 # Very subtle contact shadow underneath the single needle, not a second contrasting mark.
 soft=mask.filter(ImageFilter.GaussianBlur(.9*S)).point(lambda p:p//4)
 paste(layer,flat((80,56,47)),soft)
 d=ImageDraw.Draw(layer)
 d.polygon([xy(q) for q in poly],fill=(176,20,29))
 # Red glossy face with one narrow same-needle highlit edge.
 d.line([xy(o+1*p+v*9),xy(tip-v*5)],fill=(222,49,54),width=S)
 d.ellipse(pbox((CX-7.5,CY-7.5,CX+7.5,CY+7.5)),fill=(153,20,29))
 d.ellipse(pbox((CX-6,CY-6,CX+6,CY+6)),fill=(191,32,37))
 d.ellipse(pbox((CX-3.5,CY-4.5,CX+.7,CY-.3)),fill=(223,64,61))
 return layer,tuple(tip),mask
# Downsample each independently to guarantee matching base pixels.
base_native=base.resize((W,H),Image.Resampling.LANCZOS)
out=Image.new("RGB",(W*3,H))
panels=[];tips=[];masks=[]
for i,k in enumerate(READINGS):
 layer,tip,mask=needle_layer(k)
 panel=layer.resize((W,H),Image.Resampling.LANCZOS)
 out.paste(panel,(W*i,0)); panels.append(np.asarray(panel));tips.append(tip)
 # dilation accounts for antialias and local contact shadow.
 m=mask.filter(ImageFilter.MaxFilter(21)).resize((W,H),Image.Resampling.LANCZOS)
 masks.append(np.asarray(m)>0)
out.save(ROOT/"output.png")
# Verify rendered output, not merely the model.
loaded=np.asarray(Image.open(ROOT/"output.png").convert("RGB"))
assert loaded.shape==(H,W*3,3)
reference=np.asarray(base_native)
checks=[]
for i,k in enumerate(READINGS):
 ar=loaded[:,i*W:(i+1)*W]
 delta=np.any(ar!=reference,axis=2)
 outside=int(np.sum(delta & ~masks[i]))
 assert outside==0,(k,outside)
 # Segmentation of saturated red; check most distant red pixels against expected angle.
 reds=(ar[:,:,0]>110)&(ar[:,:,0]>1.7*ar[:,:,1])&(ar[:,:,0]>1.6*ar[:,:,2])
 yy,xx=np.nonzero(reds)
 ds=(xx-CX)**2+(yy-CY)**2
 far=ds>=np.max(ds)-500
 mx=float(np.mean(xx[far]));my=float(np.mean(yy[far]))
 measured=math.degrees(math.atan2(mx-CX,-(my-CY)))
 assert abs(measured-angle(k))<.8,(k,measured)
 # outer 3 pixels of tick length lie beyond red pointer. Every integer sampled dark.
 sample_counts=[]
 for t in ticks:
  x,y=point(TICK_R-3.1,t["angle_deg"])
  ix,iy=round(x),round(y)
  patch=ar[iy-1:iy+2,ix-1:ix+2,:]
  sample_counts.append(int(np.min(np.mean(patch,axis=2)))<115)
 assert sum(sample_counts)==151,(k,sum(sample_counts))
 # Midpoints of adjacent ticks are unprinted at identical sampling radius.
 mids=[]
 for j in range(150):
  x,y=point(TICK_R-3.1,angle(j)+1)
  mids.append(float(np.mean(ar[round(y),round(x)])))
 assert min(mids)>145,(k,min(mids))
 empty=[]
 for deg in np.arange(152,209,1):
  x,y=point(TICK_R-3.1,deg);empty.append(float(np.mean(ar[round(y),round(x)])))
 assert min(empty)>180
 checks.append({"reading_kg":k,"center_xy":[CX+i*W,CY],
  "needle_tip_xy":[tips[i][0]+i*W,tips[i][1]],"target_angle_deg_clockwise_from_top":angle(k),
  "measured_tip_angle_deg_from_raster":round(measured,4),"tick_centers_detected":sum(sample_counts),
  "tick_gap_min_mean_rgb":round(min(mids),2),"excluded_sector_min_mean_rgb":round(min(empty),2),
  "pixels_different_from_shared_base_outside_needle_mask":outside,"pass":True})
meta={"canvas_wh_px":[3*W,H],"panel_wh_px":[W,H],"style":"orthographic top-down, procedurally shaded product illustration",
 "tick_count":len(ticks),"major_tick_count":sum(t["long"] for t in ticks),"label_count":sum(t["label"] is not None for t in ticks),
 "label_values":[t["label"] for t in ticks if t["label"] is not None],"tick_step_degrees":2,"scale_sweep_degrees":300,
 "tick_geometry_local_px":ticks,"panels":checks,"output_sha256":hashlib.sha256((ROOT/"output.png").read_bytes()).hexdigest(),
 "assumption":"Perfectly overhead orthographic view; stylized photographic materials procedurally generated, not a real photographed product."}
(ROOT/"metadata.json").write_text(json.dumps(meta,indent=2))
print(json.dumps(checks,indent=2))
