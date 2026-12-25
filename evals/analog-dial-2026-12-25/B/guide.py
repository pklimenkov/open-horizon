from PIL import Image, ImageDraw, ImageFont
from math import sin,cos,radians
import json
from pathlib import Path
out=Path(__file__).parent
S=2
W,H=1800,680
readings=[101,73,116]
im=Image.new('RGB',(W*S,H*S),(223,226,228))
d=ImageDraw.Draw(im)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24*S)
funit=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',25*S)
def bb(p):return tuple(round(x*S) for x in p)
def line(a,b,fill,width):d.line([bb(a),bb(b)],fill=fill,width=round(width*S))
def rounded(x0,y0,x1,y1,r,color,outline=None,w=1):d.rounded_rectangle(bb((x0,y0,x1,y1)),radius=round(r*S),fill=color,outline=outline,width=round(w*S))
def circle(cx,cy,r,color,outline=None,w=1):d.ellipse(bb((cx-r,cy-r,cx+r,cy+r)),fill=color,outline=outline,width=round(w*S))
def polar(cx,cy,r,k):
    t=radians(-150+2*k)
    return (cx+r*sin(t),cy-r*cos(t))
tick_table=[dict(kg=k,angle_clockwise_from_12=-150+2*k,long=(k%10==0)) for k in range(151)]
assert len(tick_table)==151 and [e['kg'] for e in tick_table if e['long']]==list(range(0,151,10))
assert [tick_table[k]['angle_clockwise_from_12'] for k in readings]==[52,-4,82]
for i,r in enumerate(readings):
    cx=300+i*600; cy=302
    rounded(cx-273,44,cx+273,657,42,(174,178,180))
    rounded(cx-276,28,cx+276,646,42,(89,94,96))
    rounded(cx-270,32,cx+270,639,39,(215,218,219),outline=(241,243,243),w=2)
    rounded(cx-252,543,cx+252,621,13,(65,72,76),outline=(83,89,92),w=2)
    for k in range(1,9):
        y=548+k*8
        line((cx-240,y),(cx+240,y),(80,88,92),1)
    circle(cx,cy,252,(103,108,109),(235,237,237),2)
    circle(cx,cy,248,(221,224,225),(132,139,142),2)
    circle(cx,cy,241,(247,247,241),(64,67,69),2)
    for tick in tick_table:
        k=tick['kg']; long=tick['long']
        line(polar(cx,cy,207 if long else 221,k),polar(cx,cy,236,k),(25,29,30),3 if long else 1.65)
        if long:
            tx,ty=polar(cx,cy,179,k)
            d.text(bb((tx,ty)),str(k),font=font,fill=(22,26,28),anchor='mm')
    d.text(bb((cx,cy+66)),'kg',font=funit,fill=(33,36,37),anchor='mm')
    # Single red needle. Triangle centerline exactly passes through the indicated integer mark.
    px,py=polar(cx,cy,232,r)
    t=radians(-150+2*r)
    pv=(cos(t),sin(t))
    points=[(px,py),(cx+4*pv[0],cy+4*pv[1]),(cx-4*pv[0],cy-4*pv[1])]
    d.polygon([bb(p) for p in points],fill=(205,24,30))
    circle(cx,cy,8,(178,20,25),(123,17,18),1)
    circle(cx,cy,3,(217,220,220))
im.resize((W,H),Image.Resampling.LANCZOS).save(out/'guide.png')
(out/'model.json').write_text(json.dumps({'centers':[(300+i*600,302) for i in range(3)],'ticks':tick_table,'needle_kg':readings,'needle_degrees':[-150+2*k for k in readings],'tick_outer_radius_px':236,'dial_radius_px':241},indent=2))
