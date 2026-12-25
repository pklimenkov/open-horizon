from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).parent
cw,ch=420,438
im=Image.new('RGB',(cw*4,ch*2+42),'#f7f9fa');d=ImageDraw.Draw(im)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
bold=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
d.text((16,8),'P3 · single-view reconstruction as 3D mannequins',font=bold,fill='#25323b')
for i,name in enumerate(['Truth','A · Baseline','B · Model Before Output','C · Spatial workflow']):
 for row,view in enumerate(['front','side']):
  f=(P/'front/P3.png' if row==0 else P/'side/P3-side.png') if i==0 else P/'estimated-renders'/f'{"ABC"[i-1]}-P3-{view}.png'
  if not f.exists():continue
  t=Image.open(f).convert('RGB');t.thumbnail((402,402))
  off=(i*cw,row*ch+42)
  d.text((off[0]+10,off[1]+4),name+' · '+view,font=font,fill='#25323b')
  im.paste(t,(off[0]+(cw-t.width)//2,off[1]+30))
im.save(P/'Single-View-manifold.png')
