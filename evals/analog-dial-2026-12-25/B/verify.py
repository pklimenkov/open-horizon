"""Measure the unmodified generated dial image; it is never rewritten."""
from pathlib import Path
import math,json
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter1d
from scipy.signal import find_peaks
folder=Path(__file__).parent
a=np.asarray(Image.open(folder/'output.png').convert('RGB')).astype(float)
H,W=a.shape[:2]
Y,X=np.mgrid[0:H,0:W]
R,G,B=a[:,:,0],a[:,:,1],a[:,:,2]
black=(a.mean(axis=2)<125)&((R-G)<35)&((R-B)<45)
ang=np.arange(-151.5,151.501,.05)
report=[]
for i,target in enumerate([101,73,116]):
 x0,x1=round(i*W/3),round((i+1)*W/3)
 red=(R>1.3*G)&(R>1.3*B)&(R-G>40)&(X>=x0)&(X<x1)
 xx,yy=X[red],Y[red]
 approx=np.array([(i+.5)*W/3,302*H/680])
 hubmask=np.hypot(xx-approx[0],yy-approx[1])<13
 center=np.array([xx[hubmask].mean(),yy[hubmask].mean()])
 rr=np.hypot(xx-center[0],yy-center[1])
 sel=rr>100
 angle=math.degrees(math.atan2(np.sum(xx[sel]-center[0]),np.sum(center[1]-yy[sel])))
 cx,cy=center
 counts=[]
 angles=[]
 for low,high,dist in [(247,267,22),(234,244,80)]:
  rad=np.arange(low,high,.5)
  vals=map_coordinates(black.astype(float),(cy-rad[:,None]*np.cos(np.deg2rad(ang)),cx+rad[:,None]*np.sin(np.deg2rad(ang))),order=1)
  sc=gaussian_filter1d(vals.mean(axis=0),1.3)
  peaks,_=find_peaks(sc,height=.12,prominence=.11,distance=dist)
  counts.append(len(peaks))
  angles.append(ang[peaks])
 # Compare radial peak sequence against specified grid.
 grid=np.arange(-150,151,2)
 max_dev=float(max(abs(angles[0]-grid))) if len(angles[0])==len(grid) else None
 report.append({'panel':i+1,'target_kg':target,'estimated_angle_deg':angle,'estimated_kg':(angle+150)/2,'tick_peaks':counts[0],'major_tick_peaks':counts[1],'max_tick_angular_deviation_deg':max_dev,'hub_px':center.tolist()})
print(json.dumps({'dimensions':[W,H],'panels':report},indent=2))
