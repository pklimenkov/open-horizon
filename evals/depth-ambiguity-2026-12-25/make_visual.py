"""Generate static evidence board and standalone rotating 3D laboratory."""
from pathlib import Path
import json,base64,math
from PIL import Image,ImageDraw,ImageFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).parent
scores=json.loads((P/'scores.json').read_text())
T=json.loads((P/'hidden/truth.json').read_text())
front=json.loads((P/'front/calibration.json').read_text())
E=[('pelvis','neck'),('neck','head'),('L_shoulder','R_shoulder'),('L_hip','R_hip'),('neck','L_shoulder'),('neck','R_shoulder'),('pelvis','L_hip'),('pelvis','R_hip')]+[(s+'_'+a,s+'_'+b) for s in ['L','R'] for a,b in [('shoulder','elbow'),('elbow','wrist'),('hip','knee'),('knee','ankle')]]
C={'A':'#d18b32','B':'#2299ad'}
def d(arm,phase,cid):
 f=P/'responses'/f'{arm}-phase{phase}{"-locked" if phase==1 else ""}.json'
 if not f.exists():return None
 a=json.loads(f.read_text())[cid]
 return [{p:{j:[v[0],h['people'][p][j],v[1]] for j,v in points.items()} for p,points in front['scenes'][cid]['front_landmarks_uv_m'].items()} for h in a['hypotheses']]
def draw(ax,pose,dim,title):
 for p,js in pose.items():
  for a,b in E:
   x,y=js[a][dim],js[a][2];u,v=js[b][dim],js[b][2];ax.plot([x,u],[y,v],'-o',color=C[p],lw=1.6,markersize=2.8)
  ax.scatter(js['head'][dim],js['head'][2],s=45,color=C[p],edgecolor='white',zorder=5)
 ax.set_title(title,fontsize=9.5);ax.set_aspect('equal');ax.set(xlim=(-1.25,1.25),ylim=(-.12,2.1));ax.grid(alpha=.22);ax.tick_params(labelsize=7)
fig,axes=plt.subplots(3,5,figsize=(15,9),layout='constrained',facecolor='white')
for i,cid in enumerate(T):
 t=T[cid];v=t['variants'];sel=t['selected']
 draw(axes[i,0],v[sel],0,cid+' · same front')
 draw(axes[i,1],v[sel],1,'True realization · side')
 draw(axes[i,2],v[1-sel],1,'Alternative · side')
 draw(axes[i,3],d('B',1,cid)[0],1,'Skill B · before')
 b2=d('B',2,cid)
 if b2:draw(axes[i,4],b2[0],1,'Skill B · after one view')
 else:axes[i,4].axis('off')
fig.suptitle('Identical front projection, different 3D geometries',fontsize=17,fontweight='bold')
fig.savefig(P/'Same-front-different-depth.png',dpi=145,bbox_inches='tight');plt.close(fig)
# Compact offline comparison: selectable scene, rotation angle, three groups and stages.
data={}
for cid,t in T.items():
 data[cid]={'selected':t['selected'],'variants':t['variants'],'arms':{a:{str(phase):d(a,phase,cid) for phase in [1,2]} for a in 'ABC'}}
payload=json.dumps({'data':data,'scores':{a:{s:v['pooled'] for s,v in vv.items()} for a,vv in scores.items()}},separators=(',',':'))
html='''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Open Horizon · Depth ambiguity</title><style>
:root{color-scheme:dark;--bg:#101821;--panel:#1b2631;--line:#364654;--muted:#a9b8c5;--accent:#8bd5d4}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:#eff5f8;font:15px/1.5 system-ui,sans-serif}main{max-width:1180px;margin:auto;padding:28px 20px 50px}h1{font-size:clamp(23px,4vw,36px);line-height:1.15;margin:6px 0 8px;letter-spacing:-.03em}h2{font-size:20px;margin:26px 0 12px}p{color:var(--muted);margin:5px 0 12px}.eyebrow{font-size:12px;letter-spacing:.11em;color:var(--accent);text-transform:uppercase}.controls{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:15px 0}button{background:#263644;color:#f4f7f9;border:1px solid var(--line);border-radius:8px;padding:8px 13px;font:inherit;cursor:pointer}button[aria-pressed=true]{background:var(--accent);color:#12242b;font-weight:650}input[type=range]{accent-color:var(--accent);width:170px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.panel{background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden}.panel h3{margin:10px 12px 0;font-size:15px}.panel p{font-size:12px;margin:2px 12px 8px}.panel canvas{display:block;width:100%;aspect-ratio:1/1;touch-action:none}.tablewrap{overflow:auto}table{width:100%;min-width:500px;border-collapse:collapse;font-size:14px}td,th{border-bottom:1px solid var(--line);padding:9px 10px;text-align:right}th{font-size:12px;color:var(--muted);font-weight:600}td:first-child,th:first-child{text-align:left}.note{font-size:13px;border-top:1px solid var(--line);padding-top:16px;margin-top:24px}@media(max-width:720px){.grid{grid-template-columns:1fr 1fr}.grid .panel:last-child{grid-column:span 2;max-width:50%;justify-self:center;width:100%}main{padding:18px 10px}}
</style></head><body><main><div class="eyebrow">Open Horizon · 25 декабря 2026</div><h1>Один фронтальный ракурс, несколько реальностей</h1><p>Два 3D-скелета имеют одинаковые координаты X и Z, но различную глубину Y. Поверните их и сравните с ответами трёх агентов до и после дополнительного наблюдения.</p><div class="controls"><button data-scene="R17" aria-pressed="false">R17</button><button data-scene="R29" aria-pressed="false">R29</button><button data-scene="R41" aria-pressed="true">R41</button></div><div class="controls"><button data-angle="0" aria-pressed="true">Фронт</button><button data-angle="45" aria-pressed="false">45°</button><button data-angle="90" aria-pressed="false">Сбоку</button><label>Поворот <input id="yaw" type="range" min="-180" max="180" value="0"></label></div>
<div class="grid"><section class="panel"><h3>Реальная конфигурация</h3><p>Известная скрытая геометрия</p><canvas id="true"></canvas></section><section class="panel"><h3>Альтернативная конфигурация</h3><p>Точно такая же фронтальная проекция</p><canvas id="alt"></canvas></section><section class="panel"><h3>Первое изображение</h3><p>Всегда фронтальный вид</p><canvas id="front"></canvas></section></div>
<h2>Ответы агентов</h2><div class="controls"><button data-phase="1" aria-pressed="true">До нового ракурса</button><button data-phase="2" aria-pressed="false">После нового ракурса</button><label>Гипотеза <select id="hyp"><option value="0">Основная</option><option value="1">Альтернатива 1</option><option value="2">Альтернатива 2</option></select></label></div><div class="grid"><section class="panel"><h3>A · контроль</h3><canvas id="A"></canvas></section><section class="panel"><h3>B · Model Before Output</h3><canvas id="B"></canvas></section><section class="panel"><h3>C · общие рекомендации</h3><canvas id="C"></canvas></section></div>
<h2>Итог по всем сценам</h2><div class="tablewrap"><table><thead><tr><th>Группа</th><th>До: ошибка глубины, см</th><th>После: см</th><th>До: ширина интервала, см</th><th>После: ширина, см</th></tr></thead><tbody id="metrics"></tbody></table></div><p class="note">Контролируемый тест на неоднозначность, не оценка распознавания фотографии. Точки X,Z известны точно, номинальные длины скелета известны. Боковые координаты округлены до миллиметра; модель не содержит гравитации или ограничений контакта. По одному запуску на группу. Золотой эталон раскрыт в этой лаборатории только после сдачи ответов.</p></main>
<script>const D=__DATA__, colors={A:"#e4a957",B:"#57c5d3"};let scene="R41",yaw=0,phase=1,hyp=0;const el=id=>document.getElementById(id);
const E=[["pelvis","neck"],["neck","head"],["L_shoulder","R_shoulder"],["L_hip","R_hip"],["neck","L_shoulder"],["neck","R_shoulder"],["pelvis","L_hip"],["pelvis","R_hip"],...["L","R"].flatMap(s=>[["shoulder","elbow"],["elbow","wrist"],["hip","knee"],["knee","ankle"]].map(([a,b])=>[s+"_"+a,s+"_"+b]))];
function draw(canvas,p,angle){let w=canvas.getBoundingClientRect().width,h=w,dpr=devicePixelRatio||1;canvas.width=Math.round(w*dpr);canvas.height=Math.round(h*dpr);const c=canvas.getContext("2d");c.scale(dpr,dpr);c.fillStyle="#101922";c.fillRect(0,0,w,h);if(!p){c.fillStyle="#a9b8c5";c.font="13px system-ui";c.fillText("Нет этой гипотезы",14,22);return}const a=angle*Math.PI/180,cs=Math.cos(a),sn=Math.sin(a),s=w/2.75;function proj(v){return [w/2+(v[0]*cs+v[1]*sn)*s,h/2-(v[2]-1)*s,-v[0]*sn+v[1]*cs]}
c.strokeStyle="#263744";c.lineWidth=1;c.beginPath();c.moveTo(w/2,0);c.lineTo(w/2,h);c.moveTo(0,h/2);c.lineTo(w,h/2);c.stroke();let objects=[];for(const [id,d] of Object.entries(p)){const pts=Object.fromEntries(Object.entries(d).map(([j,v])=>[j,proj(v)]));for(const [x,y] of E)objects.push({id,u:pts[x],v:pts[y],depth:(pts[x][2]+pts[y][2])/2});for(const [j,q] of Object.entries(pts))objects.push({id,q,j,depth:q[2]})}
objects.sort((a,b)=>b.depth-a.depth);for(const q of objects){c.fillStyle=colors[q.id];c.strokeStyle=colors[q.id];if(q.u){c.lineWidth=3;c.lineCap="round";c.beginPath();c.moveTo(q.u[0],q.u[1]);c.lineTo(q.v[0],q.v[1]);c.stroke()}else{c.beginPath();c.arc(q.q[0],q.q[1],q.j==="head"?6:3,0,Math.PI*2);c.fill()}}}
function render(){const q=D.data[scene];draw(el("true"),q.variants[q.selected],yaw);draw(el("alt"),q.variants[1-q.selected],yaw);draw(el("front"),q.variants[q.selected],0);for(const a of "ABC")draw(el(a),q.arms[a][phase]?.[hyp],yaw);document.querySelectorAll("[data-scene]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.scene===scene));document.querySelectorAll("[data-angle]").forEach(b=>b.setAttribute("aria-pressed",+b.dataset.angle===yaw));document.querySelectorAll("[data-phase]").forEach(b=>b.setAttribute("aria-pressed",+b.dataset.phase===phase));el("yaw").value=yaw;el("hyp").value=hyp}
for(const b of document.querySelectorAll("[data-scene]"))b.onclick=()=>{scene=b.dataset.scene;render()};for(const b of document.querySelectorAll("[data-angle]"))b.onclick=()=>{yaw=+b.dataset.angle;render()};for(const b of document.querySelectorAll("[data-phase]"))b.onclick=()=>{phase=+b.dataset.phase;hyp=0;render()};el("yaw").oninput=e=>{yaw=+e.target.value;render()};el("hyp").onchange=e=>{hyp=+e.target.value;render()};const fmt=x=>x==null?"—":x<.01?x.toFixed(5):x.toFixed(2);el("metrics").innerHTML=Object.entries(D.scores).map(([a,v])=>"<tr><td>"+a+"</td><td>"+fmt(v.phase1?.best_actual)+"</td><td>"+fmt(v.phase2?.best_actual)+"</td><td>"+fmt(v.phase1?.width_cm)+"</td><td>"+fmt(v.phase2?.width_cm)+"</td></tr>").join("");window.addEventListener("resize",render);render();
</script></body></html>'''
(P/'Open-Horizon-Depth-Lab.html').write_text(html.replace('__DATA__',payload))
print('Created comparison and laboratory')
