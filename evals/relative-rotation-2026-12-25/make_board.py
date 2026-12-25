from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).resolve().parent
W=1600; cell=390; h=414
im=Image.new('RGB',(W,1004),'#f7f9fa');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title=ImageFont.truetype(bold,30);sub=ImageFont.truetype(font,21);label=ImageFont.truetype(font,21);small=ImageFont.truetype(font,19)
d.text((20,13),'Одно изображение — две разные 3D-реальности',font=title,fill='#25323b')
d.text((20,54),'Поворот скрытой руки на +30° вокруг плеча, без дополнительного ракурса',font=sub,fill='#425060')
cols=['Исходный фронт','Истина: вид сбоку','После: фронт без панели*','После: вид сбоку']
for j,cl in enumerate(cols):d.text((j*cell+20,91),cl,font=label,fill='#25323b')
for i,c in enumerate(('R2a','R2b')):
 files=[P/'front'/f'{c}.png',P/'side'/f'{c}-side.png',P/'results'/f'{c}-truth-after-front-uncovered.png',P/'results'/f'{c}-truth-after-side.png']
 for j,f in enumerate(files):
  t=Image.open(f).convert('RGB');t.thumbnail((374,374));x=j*cell+12;y=126+i*h;im.paste(t,(x,y))
  if j==0:
   d.rounded_rectangle((x+10,y+10,x+135,y+41),radius=6,fill='#f7f9fa')
   d.text((x+18,y+13),f'Мир {i+1}',font=small,fill='#25323b')
d.text((20,925),'Исходные изображения попиксельно одинаковы. Расхождение кистей после поворота: 64,25 см в 3D.',font=sub,fill='#25323b')
d.text((20,956),'* Панель убрана только в контрольной визуализации; агентам этот ракурс не показывался.',font=small,fill='#425060')
im.save(P/'Relative-Rotation-Identical-Views.png')
im.thumbnail((1100,700));im.save(P/'qa-board.jpg')
