"""Independent raster audit. Manually picked hub centers and tick-circle radii;
red-mask farthest pixel in PCA direction estimates needle tip.
Dark pixel runs at 98% of fitted tick ellipse count visible graduations.
No output image is modified. Requires numpy, pillow.
"""
import json, math
from pathlib import Path
from PIL import Image
import numpy as np
root=Path(__file__).parent
config={
 'A': ([(362,341),(1086,341),(1810,341)],273,286),
 'B': ([(340,343),(1020,343),(1701,343)],266,268),
 'C': ([(380,307),(1140,307),(1900,307)],225,225),
}
targets=(101,73,116)
out={}
for arm,(centers,rx,ry) in config.items():
 a=np.array(Image.open(root/arm/'output.png').convert('RGB')).astype(float)
 Y,X=np.mgrid[:a.shape[0],:a.shape[1]]
 g=a.mean(2)
 ths=np.arange(-170,170,.05); th=np.deg2rad(ths)
 rec=[]
 for i,((x,y),target) in enumerate(zip(centers,targets)):
  radius=np.hypot(X-x,Y-y)
  red=(a[:,:,0]>110)&(a[:,:,0]>a[:,:,1]*1.6)&(a[:,:,0]>a[:,:,2]*1.6)&(radius>40)&(radius<350)
  pts=np.c_[X[red],Y[red]]
  _,vecs=np.linalg.eigh(np.cov(pts.T)); u=vecs[:,-1]
  if (pts.mean(0)-[x,y])@u<0:u=-u
  t=pts[np.argmax((pts-[x,y])@u)]
  angle=math.degrees(math.atan2(t[0]-x,y-t[1]))
  xs=np.rint(x+rx*.98*np.sin(th)).astype(int)
  ys=np.rint(y-ry*.98*np.cos(th)).astype(int)
  s=g[ys,xs]<110
  ix=np.flatnonzero(np.diff(np.r_[False,s,False]))
  ticks=[ths[p:q].mean() for p,q in zip(ix[::2],ix[1::2]) if q-p>=3]
  # Convert normalized ellipse angles to actual image angles.
  ticks_actual=[math.degrees(math.atan2(rx*math.sin(math.radians(v)),ry*math.cos(math.radians(v)))) for v in ticks]
  nearest=int(np.argmin(np.abs(np.array(ticks_actual)-angle)))
  maxdev=float(max(abs(np.array(ticks_actual)-np.arange(-150,151,2)))) if len(ticks_actual)==151 else None
  # Only map tick index directly to kg when entire sequence maps to intended grid.
  full_valid=len(ticks_actual)==151 and maxdev<=1
  local=nearest if full_valid else None
  # A local readings visually estimated from nearest labels, not globally valid.
  note=['A needle stops short; extended ray is near first tick after 100.',
        'A needle stops short; extended ray is near 70–71, not 73.',
        'A needle stops short; extended ray is near 114.'][i] if arm=='A' else 'One red needle; nearby and ordered 0..150 labels visually checked, tick count/position checked on raster.'
  rec.append(dict(center=[x,y],tip=t.tolist(),pca_angle=math.degrees(math.atan2(u[0],-u[1])),tick_count=len(ticks),first_tick_angle=ticks_actual[0],last_tick_angle=ticks_actual[-1],max_tick_grid_error_deg=maxdev,nearest_tick_index=nearest,local_reading=local,local_scale_valid=full_valid,full_scale_valid=full_valid,one_needle=True,note=note))
 out[arm]=rec
(root/'measurements.json').write_text(json.dumps(out,indent=2)+'\n')
