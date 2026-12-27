import {nextSeat,votes,shapeFor,forms} from './rules.mjs'
const $=id=>document.getElementById(id)
const [pilot,agents]=await Promise.all(['/pilot.json','/cast'].map(url=>fetch(url).then(r=>r.json())))
const rest=[0,0,-29,48,29,48,0],colors=['#eeb665','#70d6c6','#fa8b7b','#adb1ff','#eb9dcd','#8dbdf1','#b7d782']
let scene,turns,index,live,running=false,job=0,pending,frame,last=[],audible
const svg=(p,tag,attrs)=>{
 const n=document.createElementNS('http://www.w3.org/2000/svg',tag)
 for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v)
 p.append(n);return n
}
for(let i=0;i<68;i++)svg($('stars'),'circle',{cx:85+i*137%590,cy:8+i*91%248,r:i%4===0?1.6:.8,fill:'#fff1b8',opacity:.25+i%5*.1})
for(let i=0;i<12;i++)svg($('dial'),'path',{d:'M380 32v5',transform:'rotate('+i*30+' 380 67)',stroke:'#f4cb83'})
function limb(g,a,b,side,len,width,color){
 const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||.01
 const h=Math.sqrt(Math.max(0,len*len-d*d/4))*side
 const joint=[a[0]+dx/2-h*dy/d,a[1]+dy/2+h*dx/d]
 svg(g,'path',{d:'M'+a+' L'+joint+' L'+b,stroke:color,'stroke-width':width,'stroke-linecap':'round','stroke-linejoin':'round',fill:'none'})
 svg(g,'circle',{cx:joint[0],cy:joint[1],r:2,fill:'#15232b'})
}
function object(g,form,c,side,pose,active){
 const [x,lean,lx,ly,rx,ry,bend]=pose
 const path=(p,d,fill='none',stroke='none',width=2)=>svg(p,'path',{d,fill,stroke,'stroke-width':width,'stroke-linecap':'round','stroke-linejoin':'round'})
 const ink='#192134',gold='#ffd585',cream='#fff0cc'
 const body=svg(g,'g',{transform:'rotate('+lean*.55+') scale(1 '+(1-bend/200)+')'})
 if(form==='prop'&&scene.title==='Гамлет и занавес'){
  path(body,'M-63 -185H63','none',gold,7)
  for(let i=-2;i<=2;i++){
   const fold=svg(body,'g',{transform:'translate('+(i*21)+' 0)'})
   path(fold,'M-10 -182H10L15 -12Q0 3 -15 -12Z',i%2?'#8f3451':'#bb495c','#622841',2)
   path(fold,'M-13 -21Q0 -7 13 -21','none',gold,3)
  }
  return
 }
 if(form==='prop'&&scene.title==='Фауст и подпись'){
  path(body,'M-75 -100L58 -116 76 -16 -58 -4Z',cream,gold,2)
  path(body,'M-49 -76L35 -87M-46 -65L15 -73','none','#ac8965')
  path(body,'M-50 -29Q-14 -96 -29 -34T6 -48Q-12 -20 10 -41T21 -38Q38 -42 52 -53M-38 -19L49 -36','none','#7a263e',3)
  return
 }
 if(form==='cat'){
  const fur='#ef9849',lift=side>0?ry:ly,reach=side>0?rx:-lx
  const cat=svg(body,'g',{transform:'scale('+side+' 1) translate(0 -5)'})
  const sleepy=bend>18
  path(cat,'M-23 -18 Q-77 '+(-22+ly)+' -61 '+(-64+ly)+'t-12 -6','none',fur,11)
  svg(cat,'ellipse',{cx:-9,cy:-24,rx:38,ry:27,fill:fur})
  path(cat,'M-18 -47l4 14M-30 -43l4 11','none','#ac5031',5)
  path(cat,'M-12 -15L-14 -2H-3M12 -19L'+Math.max(14,reach)+' '+Math.min(0,lift-24),'none',fur,12)
  const head=svg(cat,'g',{transform:'translate(18 '+(-62+bend*1.35)+') rotate('+lean+')'})
  path(head,'M-24 -4L-23 -32L-8 -20Q0 -22 8 -20L24 -32L24 0C24 28 -24 28 -24 -4',fur)
  path(head,'M-17 1Q-9 -5 0 4Q10 -5 17 1Q13 23 0 20Q-15 21 -17 1',cream)
  for(const s of [-1,1]){
   const eye=svg(head,'g',{transform:'scale('+s+' 1)'})
   if(sleepy)path(eye,'M6 -3q5 5 10 0','none',ink,2)
   else svg(eye,'ellipse',{cx:11,cy:-4,rx:2.5,ry:4,fill:ink})
   path(eye,'M13 5l19 -3M14 9l18 3','none',cream,1)
  }
  path(head,'M-4 4H4L0 8Z',ink)
  if(sleepy)path(cat,'M-41 -22Q-42 5 12 -5','none','#d87838',11)
 }else if(form==='lamp'){
  const tx=lean*2.7,ty=-146+bend
  const target=tx+side*(85-lean*side*1.5)
  svg(g,'ellipse',{cx:target,cy:1,rx:88,ry:12,fill:'#ffe197',opacity:.45})
  path(g,'M'+tx+' '+ty+'L'+(target-88)+' 0h176Z','url(#beam)')
  path(g,'M-20 0H20M0 -3V-92Q0 -123 '+tx+' '+ty,'none','#60817e',10)
  path(g,'M-18 0H18M0 -80h1','none',gold,4)
  const lamp=svg(g,'g',{transform:'translate('+tx+' '+ty+') rotate('+lean+')'})
  svg(lamp,'circle',{r:56,fill:'url(#glow)'})
  path(lamp,'M-22 -19H22L15 17H-15Z',cream,gold,3)
  path(lamp,'M-30 -18L0 -41L30 -18Z M-18 17H18L10 24H-10Z','#497273',gold)
  path(lamp,'M0 -17V16','none','#eab562',3)
 }else if(form==='tree'){
  path(body,'M0 0V-97M0 -50L-42 -81M0 -66L33 -96','none','#cd935d',12)
  for(const [cx,cy,r] of [[-36,-97,34],[32,-111,38],[0,-142,39]])svg(body,'circle',{cx,cy,r,fill:c,stroke:ink,'stroke-width':3})
 }else if(form==='chair'){
  path(body,'M-34 -4V-135H29V-72M32 -65V-4M-31 -103H26','none',c,10)
  path(body,'M-40 -74H40V-60H-40Z',c)
 }else{
  path(body,'M-39 -8V-78L0 -97L39 -78V-8L0 6Z',c,ink)
  path(body,'M-39 -78L0 -61L39 -78M0 -61V5','none',ink)
 }
}

function paint(i,pose,active=false,fade=1,walk=0){
 const n=scene.cast.length,c=colors[i],side=i<(n-1)/2?1:-1,k=n<4?1:n===4?.78:n===5?.62:.5
 const mark=380+(i-(n-1)/2)*(n===2?186:560/(n-1))
 const layer=$('actor'+i);layer.replaceChildren()
 const [x,lean,lx,ly,rx,ry,bend]=pose
 const angle=lean*Math.PI/180,hip=-69+bend,neckX=Math.sin(angle)*49,neckY=hip-Math.cos(angle)*49
 const cx=mark+x*k
 const form=shapeFor(scene,turns.slice(0,index),i)
 if(active&&form!=='lamp'&&!scene.cast.some(a=>a.form==='lamp'))svg(layer,'path',{d:'M'+(mark-side*100)+' 0l38 0L'+(cx+114)+' 298h-228Z',fill:'url(#beam)'})
 const g=svg(layer,'g',{transform:'translate('+cx+' 296) scale('+k+')',opacity:fade})
 svg(g,'ellipse',{rx:60,ry:7,fill:active?c:'#0a1018',opacity:active?.25:.6})
 if(form!=='person')object(g,form,c,side,pose,active)
 else {
 for(const s of [-1,1]){
  const foot=[s*21,-5-Math.max(0,s*walk)*11]
  limb(g,[s*7,hip],foot,-side,33,10,s===side?c:'#b3bdc4')
  svg(g,'path',{d:'M'+foot+'l'+side*11+' 0',stroke:'#fff0cd','stroke-width':7,'stroke-linecap':'round'})
 }
 const body=svg(g,'g',{transform:'translate(0 '+hip+') rotate('+lean+')'})
 svg(body,'path',{d:i%2?'M-14 -46Q0 -55 14 -46L9 -28 30 9Q0 22 -30 9L-9 -28Z':'M-18 -46Q0 -56 18 -46L12 3H-12Z',fill:c})
 svg(body,'path',{d:'M-10 -48L0 -33 10 -48',fill:'#fdf3d7'})
 svg(body,'circle',{cx:0,cy:-70,r:18,fill:'#fce7bf'})
 svg(body,'circle',{cx:side*9,cy:-71,r:2.5,fill:'#15232b'})
 svg(body,'path',{d:'M'+side*7+' -63q'+side*4+' 3 '+side*7+' -1',fill:'none',stroke:'#713f33','stroke-width':1.5})
 if(i%2){
  svg(body,'circle',{cx:-side*15,cy:-86,r:10,fill:c})
  svg(body,'path',{d:'M-18 -71Q-15 -104 18 -77Q0 -81 -18 -71',fill:'#24303b'})
 }else{
  svg(body,'path',{d:'M-24 -83H24V-78H-24ZM-14 -82L-16 -104H16L14 -82Z',fill:c})
  svg(body,'path',{d:'M-15 -88H15',stroke:'#26343a','stroke-width':5})
 }
 for(const s of [-1,1]){
  const hand=s<0?[lx,ly]:[rx,ry]
  const a=[neckX+13*s,neckY+6],b=[neckX+hand[0],neckY+hand[1]]
  limb(g,a,b,-s*Math.sign(hand[1]||1),29,8,c)
  svg(g,'circle',{cx:b[0],cy:b[1],r:6,fill:'#fff0cd'})
 }
 }
 svg(layer,'text',{x:mark,y:334,fill:c,'text-anchor':'middle','font-size':n>3?12:13}).textContent=scene.cast[i].role.slice(0,n>5?9:n>3?13:n===3?19:26)
}
function animate(t,ms,token){
 const poses=[last[t.seat],...t.poses],start=performance.now()
 function draw(now){
  if(token!==job)return
  const p=Math.min(1,(now-start)/ms),v=p*(poses.length-1),j=Math.min(poses.length-2,Math.floor(v)),f=(1-Math.cos((v-j)*Math.PI))/2
  const a=poses[j],b=poses[j+1]
  paint(t.seat,a.map((x,k)=>x+(b[k]-x)*f),true,t.exit?Math.min(1,(1-p)*4):1,Math.sin(v*Math.PI)*Math.min(1,Math.abs(b[0]-a[0])/10))
  if(p<1)frame=requestAnimationFrame(draw)
 }
 frame=requestAnimationFrame(draw)
}
const next=()=>nextSeat(scene,turns)
let until=0
function show(){
 const played=turns.slice(0,index),t=played.at(-1)
 $('players').replaceChildren()
 $('snow').style.display=scene.title==='Тёплое место'?'':'none'
 $('ring').style.display=scene.title==='Свободные места'?'':'none'
 $('clock').style.display=scene.title==='Тёплое место'?'none':''
 last=scene.cast.map((_,i)=>{
  svg($('players'),'g',{id:'actor'+i})
  const prev=played.findLast(t=>t.seat===i),p=prev?.poses.at(-1)||rest
  paint(i,p,t?.seat===i,prev?.exit?0:1);return p
 })
 $('count').textContent=(live?'До паузы · ходы':'Запись')+' · '+index+' / '+(live?until:turns.length)
 $('speaker').textContent=t?t.role+' · '+t.agent:'Пролог'
 $('line').textContent=t?t.line||'…':scene.cast.map(a=>a.role).join('  ·  ')
 $('action').textContent=t?t.action:'В ролях — '+scene.cast.map(a=>a.agent).join(', ')
 $('log').replaceChildren();$('meter').replaceChildren()
 for(let j=0;j<(live?until:turns.length);j++)$('meter').append(Object.assign(document.createElement('span'),{className:j<index?'done':''}))
 turns.forEach((v,j)=>{
  const b=document.createElement('button')
  b.className=j===index-1?'selected':''
  b.append(Object.assign(document.createElement('b'),{textContent:(j+1)+' · '+v.role+' / '+v.agent+(v.form?' · '+forms[v.form]:'')}),document.createElement('br'),v.line||v.action)
  if(v.end)b.append(Object.assign(document.createElement('em'),{textContent:'Предлагает занавес'}))
  b.onclick=()=>{stop();index=j+1;show()}
  $('log').append(b)
 })
 if(index)$('log').scrollTop=$('log').children[index-1].offsetTop-$('log').children[0].offsetTop
 controls()
}
function controls(){
 const edge=index===turns.length,done=edge&&(!live||next()<0)
 const pause=live&&edge&&!done&&turns.length>=until
 const human=live&&edge&&!pause&&scene.cast[next()]?.agent==='Я'
 const yes=votes(scene,turns.slice(0,index))
 $('votes').textContent=(live||yes.size)?'За занавес · '+yes.size+' из '+scene.cast.length+'  '+[...yes].map(i=>scene.cast[i].role).join(', '):''
 $('go').textContent=running?'Ⅱ Пауза':done?'↻ Смотреть снова':pause?'Продолжить · ещё до '+scene.limit+' ходов':live&&edge?'▶ Играть':'▶ Смотреть'
 $('step').disabled=running||done||human||pause
 $('go').disabled=human&&!running
 $('human').hidden=!human||running
 if(human&&!running)$('myForm').value=shapeFor(scene,turns,next())
 $('again').hidden=!done||running
 $('hint').textContent=live?'В эфире история этой сцены передаётся исполнителям. Новый ход расходует лимит модели.':'Это запись живого обмена. Просмотр не вызывает модели.'
 $('fork').disabled=!index||running||nextSeat(scene,turns.slice(0,index))<0
 $('save').disabled=!turns.length
 $('status').textContent=running?'Идёт сцена':human?'Твой выход · '+scene.cast[next()].role:done?(yes.size===scene.cast.length?'Занавес · все согласны':'Конец записи'):pause?'Антракт · сцена ещё открыта':live?'Готовы к игре':''
}
function stop(){
 running=false;job++;pending?.abort();cancelAnimationFrame(frame);silence();show()
}
function load(data,isLive=false,at=0){
 if(scene)stop()
 scene=structuredClone(data.scene);turns=structuredClone(data.turns);index=at;live=isLive
 $('voices').replaceChildren();voiceControls()
 $('title').textContent=scene.title;$('intro').textContent=scene.premise;$('say').value='';$('end').checked=false;until=at+scene.limit
 $('by').textContent=scene.director?'Режиссёр · '+scene.director:'Завязка'
 show()
}
const synth=window.speechSynthesis
let finishSpeech,voiceEpoch=0
function silence(){
 voiceEpoch++
 finishSpeech?.()
 synth?.cancel()
}
function voicesForScene(){
 if(!scene||!synth)return []
 return synth.getVoices().filter(v=>v.localService&&v.lang.toLowerCase().split(/[-_]/)[0]===scene.language)
}
function voiceControls(){
 const panel=$('voices')
 panel.hidden=!$('voice').checked||!scene
 if(panel.hidden)return
 const voices=voicesForScene()
 const selected=[...panel.querySelectorAll('select')].map(el=>el.value)
 panel.replaceChildren()
 if(!voices.length){panel.textContent='Браузер пока не нашёл локальный голос для этого языка.';return}
 scene.cast.forEach((role,i)=>{
  const label=document.createElement('label'),select=document.createElement('select')
  label.textContent=role.role+' '
  const preferred=voices.find(v=>v.voiceURI===selected[i])||voices[i%voices.length]
  for(const v of voices)select.add(new Option(v.name,v.voiceURI,false,v===preferred))
  label.append(select);panel.append(label)
 })
}
$('voice').onchange=()=>{if(!$('voice').checked)silence();voiceControls()}
synth?.addEventListener('voiceschanged',voiceControls)
synth?.getVoices()
async function speak(t){
 if(!synth||!$('voice').checked||!t.line)return
 const epoch=voiceEpoch
 for(let i=0;i<20&&!voicesForScene().length&&epoch===voiceEpoch;i++)await wait(100)
 if(epoch!==voiceEpoch)return
 const voices=voicesForScene()
 if(!voices.length){voiceControls();return}
 if(!$('voices').querySelector('select'))voiceControls()
 const uri=$('voices').querySelectorAll('select')[t.seat]?.value
 return new Promise(resolve=>{
  audible=new SpeechSynthesisUtterance(t.line)
  audible.voice=voices.find(v=>v.voiceURI===uri)||voices[t.seat%voices.length]
  audible.lang=audible.voice.lang
  audible.rate=.94
  const finish=()=>{
   clearTimeout(timer)
   if(finishSpeech===finish){finishSpeech=null;audible=null}
   resolve()
  }
  const timer=setTimeout(()=>{if(finishSpeech===finish)silence()},Math.max(12000,t.line.length*180+5000))
  finishSpeech=finish
  audible.onend=finish
  audible.onerror=e=>{
   if(finishSpeech===finish)$('status').textContent='Ошибка озвучки · '+e.error
   finish()
  }
  synth.speak(audible)
 })
}
const wait=ms=>new Promise(r=>setTimeout(r,ms))
async function run(single=false){
 if(running)return
 if(index===turns.length){index=0;show()}
 const token=++job
 running=true;controls()
 do{
  const t=turns[index],before=last[t.seat]
  index++;show();last[t.seat]=before
  const ms=Math.max(3100,t.line.length*65,t.poses.length*850)
  animate(t,ms-300,token)
  await Promise.all([wait(ms),speak(t)])
  if(token!==job)return
  last[t.seat]=t.poses.at(-1)
 }while(!single&&index<turns.length)
 running=false;show()
}
$('go').onclick=()=>running?stop():run()
$('step').onclick=()=>run(true)
$('rewind').onclick=()=>{stop();index=0;show()}
$('save').onclick=()=>{
 const a=document.createElement('a');a.download=scene.title+'.json'
 a.href=URL.createObjectURL(new Blob([JSON.stringify({scene,turns},null,2)],{type:'application/json'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
load(pilot)
