"""Create a comparison sheet from the source renders without changing their content."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json
root=Path(__file__).parent
scores=json.loads((root/'scores.json').read_text())
W=1800; margin=48; row_width=W-2*margin
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(s,b=False):return ImageFont.truetype(bold if b else font,s)
rows=[('A','Обычная генерация','0/3', '#ad5843'),('B','Геометрическая модель → генератор','3/3','#167450'),('C','Детерминированный рендер модели','3/3','#167450')]
imgs=[]
for a,_,_,_ in rows:
 im=Image.open(root/a/'output.png').convert('RGB')
 imgs.append(im.resize((row_width,round(im.height*row_width/im.width)),Image.Resampling.LANCZOS))
H=158+sum(im.height+145 for im in imgs)+55
board=Image.new('RGB',(W,H),'#f4f3ef');d=ImageDraw.Draw(board)
d.text((margin,36),'OPEN HORIZON  /  ANALOG DIAL BENCHMARK',font=f(22,True),fill='#53616a')
d.text((margin,77),'101 • 73 • 116 кг',font=f(53,True),fill='#17232b')
y=159
for i,(a,label,passes,color) in enumerate(rows):
 im=imgs[i]
 d.text((margin,y),f'{a}  |  {label}',font=f(31,True),fill='#17232b')
 d.text((W-margin,y),f'{passes} • MAE {scores[a]["mean_angle_kg_error"]:.2f} кг',font=f(27,True),fill=color,anchor='ra')
 y+=47
 board.paste(im,(margin,y));y+=im.height
 for j,p in enumerate(scores[a]['panels']):
  v=(p['theta_deg']+150)/2
  d.text((margin+(j+.5)*row_width/3,y+22),f'{p["target"]} → {v:.2f} кг  |  {p["tick_count"]} дел.',font=f(23,True),fill=color,anchor='ma')
 y+=98
d.text((margin,H-42),'Измерено по углу стрелки при заданной калибровке. 151 деление и допуск ±0,5 кг.',font=f(22),fill='#53616a')
board.save(root/'Open-Horizon-Dial-Comparison.png',optimize=True)
