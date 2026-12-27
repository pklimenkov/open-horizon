import {report} from './meter.js'
import {bucket} from './bucket-ui.js'
import {World,W,H,tools,molds,beach,weather,duration} from './world.mjs'
import {paint} from './paint.js'
import {icon} from './art.js'
const $=id=>document.getElementById(id)
const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d')
const hints={twig:'Перекиньте ветку между опорами и насыпьте сверху песок.',leaf:'Лист держит лёгкий груз. Под тяжестью он рвётся.',dry:'Зажмите, чтобы насыпать горку. Сухой песок осыпается.',wet:'Влажный песок держится за соседей. Попробуйте построить выступ.',water:'Выкопайте ямку лопаткой и налейте воды. Струя размывает берега.',dig:'Ведите лопаткой, чтобы вырыть озеро, тоннель или канал.',break:'Разрыхлите влажный песок. Под собственной тяжестью он осыплется.',sun:'Солнце сушит песок и испаряет воду.'}
let own=beach(),w=own,tool='dry',hover,held,paused=false,frame=0,dirty=true,ticks=0,version=0,cloud=false
let album,selected,storm=null,age=0,automatic=true,nextRain=9800
const undo=[]
const pail=bucket('oh-2d-pail',()=>own.capacity(tool,+$('radius').value),msg=>$('note').textContent=msg)
const storage='open-horizon-sand-v1'
try{const data=localStorage.getItem(storage);if(data)own.restore(JSON.parse(data))}catch{}
function save(){try{localStorage.setItem(storage,JSON.stringify(own.save()))}catch{$('note').textContent='Браузер не смог сохранить берег.'}}
window.addEventListener('pagehide',save)
function remember(){undo.push([own.save(),pail.read()]);if(undo.length>24)undo.shift();$('undo').disabled=false}
function note(){$('note').textContent=hints[tool]||'Поставьте формочку одним касанием. На весу пасочка упадёт.'}
for(const [id,name] of Object.entries(tools)){
 const b=document.createElement('button')
 b.innerHTML=icon(id)+name
 b.onclick=()=>{tool=id;for(const btn of $('tools').children)btn.classList.toggle('on',b===btn);note();pail.select(molds.includes(tool))}
 $('tools').append(b)
}
$('tools').firstChild.click();$('undo').disabled=true
$('radius').oninput=()=>{$('size').value=$('radius').value;pail.show()}
function point(e){
 const b=canvas.getBoundingClientRect()
 return {tool,x:Math.max(0,Math.min(W-1,Math.floor((e.clientX-b.left)*W/b.width))),y:Math.max(0,Math.min(H-1,Math.floor((e.clientY-b.top)*H/b.height))),r:+$('radius').value}
}
function splash(a){if(molds.includes(a.tool))pail.result(w.apply({...a,load:pail.read()}));else w.apply(a);ticks=250;dirty=true}
canvas.onpointerdown=e=>{
 if(cloud||held||e.button!==0)return
 if(molds.includes(tool)&&!pail.ready())return
 remember();canvas.setPointerCapture(e.pointerId);held=e.pointerId
 hover=point(e);splash(hover)
}
canvas.onpointermove=e=>{
 if(cloud)return
 const prev=hover
 hover=point(e);dirty=true
 if(held!==e.pointerId||molds.includes(tool))return
 if(prev){
  const n=Math.ceil(Math.hypot(hover.x-prev.x,hover.y-prev.y))
  for(let i=1;i<n;i++)splash({...hover,x:Math.round(prev.x+(hover.x-prev.x)*i/n),y:Math.round(prev.y+(hover.y-prev.y)*i/n)})
 }
 splash(hover)
}
canvas.onlostpointercapture=()=>{held=null;hover=null;dirty=true;save()}
canvas.onpointerleave=()=>{if(!held){hover=null;dirty=true}}
function pause(value){paused=value;$('pause').textContent=paused?'▶ Пуск':'Ⅱ Пауза'}
$('pause').onclick=()=>pause(!paused)
function begin(kind){
 remember();storm={kind,i:0};pause(false)
 $('note').textContent=kind==='storm'?'Ливень. Можно вернуться к берегу до дождя кнопкой «Назад».':'Тихий дождик. Песок намокает.'
}
$('weather').onchange=e=>{
 const kind=e.target.value
 if(duration[kind])begin(kind)
 else{
  automatic=kind!=='off';storm=null;age=0;dirty=true;ticks=120
  $('note').textContent=automatic?'Иногда пройдёт дождь.':'Случайный дождь выключен.'
 }
 e.target.selectedIndex=0
}
function replace(world){storm=null;remember();w=own=world;dirty=true;ticks=120;save()}
$('undo').onclick=()=>{storm=null;const [data,b]=undo.pop();own.restore(data);pail.restore(b);dirty=true;ticks=0;save();$('undo').disabled=!undo.length}
$('flat').onclick=()=>replace(new World())
$('start').onclick=()=>replace(beach())
$('save').onclick=()=>{paint(ctx,w,null,frame);const a=document.createElement('a');a.href=canvas.toDataURL();a.download='Берег-'+(cloud?selected:'мой')+'.png';a.click();dirty=true}
let lastTime=0
function draw(time){
 requestAnimationFrame(draw)
 if(time-lastTime<16)return
 lastTime=time
 if(!cloud&&!paused){
  if(held&&hover&&!molds.includes(tool))splash(hover)
  if(!storm&&automatic&&++age>nextRain&&!held){
   age=0;nextRain=6500+Math.random()*11000;begin(Math.random()<.18?'storm':'rain')
  }
  if(storm){
   const {kind}=storm
   for(let j=0;j<2;j++)weather(w,kind,storm.i++)
   dirty=true;ticks=160
   if(storm.i>=duration[kind]){storm=null;note();pail.select(molds.includes(tool))}
  }else if(ticks>0){
   for(let j=0;j<2;j++)if(!w.tick()){ticks=0;break}
   dirty=true;ticks=Math.max(0,ticks-1)
   if(!ticks)save()
  }
 }
 if(dirty){report(w);paint(ctx,w,held?null:hover,frame++,cloud?null:storm?.kind);dirty=false}
}
requestAnimationFrame(draw)
function mode(v){
 version++;cloud=v;hover=null;dirty=true
 for(const id of ['tools','actions'])$(id).hidden=v
 pail.select(!v&&molds.includes(tool));$('cloud').hidden=!v;$('mine').classList.toggle('on',!v);$('watch').classList.toggle('on',v)
 $('fork').disabled=$('replay').disabled=true
}
$('mine').onclick=()=>{mode(false);w=own;note();pail.select(molds.includes(tool))}
$('fork').onclick=()=>{const copy=new World(w.save());$('mine').click();replace(copy)}
function photo(i){
 version++;hover=null;const item=album.photos[i];selected=item.number
 w=new World(item.after);dirty=true
 $('note').textContent='Ход '+selected+' · '+item.model+' · '+item.idea
 $('fork').disabled=false;$('replay').disabled=false
}
async function loadAlbum(){
 mode(true);const job=version
 $('log').replaceChildren();$('note').textContent='Открываем альбом…'
 try{
  const res=await fetch('https://raw.githubusercontent.com/pklimenkov/open-horizon/sand-log/album.json',{cache:'no-store'})
  if(!res.ok)throw Error()
  const data=await res.json()
  if(job!==version)return
  album=data
  for(let i=data.photos.length-1;i>=0;i--){
   const item=data.photos[i],p=document.createElement('p'),b=document.createElement('button')
   b.textContent='№ '+item.number+' · '+(item.weather==='rain'?'Дождик':item.weather?'Ливень':tools[item.move.tool])
   b.onclick=()=>photo(i)
   p.append(b,'  '+item.idea+' · '+(item.changed==null?'':item.changed+' ячеек · ')+item.model+' · '+new Date(item.at).toLocaleString('ru'))
   $('log').append(p)
  }
  photo(data.photos.length-1)
 }catch{if(job===version){$('mine').click();$('note').textContent='Альбом сейчас недоступен. Ваш берег сохранён.'}}
}
$('watch').onclick=$('refresh').onclick=loadAlbum
$('replay').onclick=async()=>{
 const job=++version
 $('fork').disabled=true
 for(const [i,p] of album.photos.entries()){
  w=new World(p.before);hover=p.move;dirty=true
  $('note').textContent='№ '+p.number+' · '+p.idea
  await new Promise(r=>setTimeout(r,850));if(job!==version)return
  hover=null
  if(p.weather){
   for(let k=0;k<duration[p.weather];k+=6){
    for(let j=k;j<Math.min(k+6,duration[p.weather]);j++)weather(w,p.weather,j)
    paint(ctx,w,null,k,p.weather);dirty=false
    await new Promise(r=>setTimeout(r,28));if(job!==version)return
   }
  }else w.apply(p.move)
  for(let j=0;j<40;j++){w.settle(4);dirty=true;await new Promise(r=>setTimeout(r,24));if(job!==version)return}
  w.restore(p.after);dirty=true
 }
 photo(album.photos.length-1)
}
if(location.hash==='#agents')loadAlbum()
import {archive} from './archive.js'
archive($('cloud'),'',item=>{
 if(!cloud)return
 version++;hover=null;selected=item.number
 w=new World(item.after);dirty=true
 $('note').textContent='Кадр '+item.number+' · '+item.model+' · '+item.idea
 $('fork').disabled=false
})
