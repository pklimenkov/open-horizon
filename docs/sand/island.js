import {report} from './meter.js'
import {bucket} from './bucket-ui.js'
import * as T from './three.js'
import {X,Y,Z,L,Sand,school,names,shapes,inBox} from './volume.mjs'
import {stl,faces} from './mesh.mjs'
import {icon} from './art.js'
const $=id=>document.getElementById(id),canvas=$('view')
const say=s=>$('note').textContent=s
const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true})
renderer.setPixelRatio(Math.min(2,devicePixelRatio))
renderer.shadowMap.enabled=true
renderer.shadowMap.type=T.PCFSoftShadowMap
const scene=new T.Scene(),camera=new T.OrthographicCamera(-60,60,40,-40,.1,440)
const light=new T.DirectionalLight(0xffefd4,2.1)
light.position.set(-15,105,66);light.target.position.set(36,0,28)
Object.assign(light.shadow.camera,{left:-65,right:65,top:65,bottom:-65})
light.shadow.mapSize.set(1024,1024);light.shadow.normalBias=.09;light.castShadow=true
scene.add(light,light.target,new T.HemisphereLight(0xfff9ef,0xffddb5,1.76))
const board=new T.Mesh(new T.BoxGeometry(X+1,2,Z+1),new T.MeshLambertMaterial({color:0xab6243}))
board.position.set(X/2,-1,Z/2);scene.add(board)
const terrain=new T.Mesh(new T.BufferGeometry(),new T.MeshLambertMaterial({vertexColors:true}))
terrain.castShadow=terrain.receiveShadow=true
const sea=new T.Mesh(new T.BufferGeometry(),new T.MeshLambertMaterial({color:0x249cec,transparent:true,opacity:.8}))
const marker=new T.Mesh(new T.SphereGeometry(1,16,12),new T.MeshBasicMaterial({color:0xfffdf0,transparent:true,opacity:.41,depthWrite:false}))
marker.visible=false;scene.add(terrain,sea,marker)
const key='oh-island-v1'
let w=school()
try{if(localStorage.getItem(key))w=new Sand(JSON.parse(localStorage.getItem(key)))}catch{}
let own=w,watch=false,angle=.56,tilt=.56,zoom=1,tool='wet',turn=0,orbit=false,held,dirty=true,steps=0,cloud=null,age=0,auto=true
const history=[]
const pail=bucket('oh-3d-pail',()=>own.capacity(tool,+$('size').value,turn),say)
const save=()=>{try{localStorage.setItem(key,JSON.stringify(own.save()))}catch{say('Не удалось сохранить остров в браузере.')}}
window.addEventListener('pagehide',save)
function remember(){history.push([w.save(),pail.read()]);if(history.length>18)history.shift();$('undo').disabled=false}
function reset(v){remember();w=own=v;dirty=true;steps=0;cloud=null;save()}
function draw(){renderer.render(scene,camera)}
function look(){
 const aspect=canvas.clientWidth/canvas.clientHeight
 const h=Math.max(40,52/aspect)/zoom
 Object.assign(camera,{left:-h*aspect,right:h*aspect,top:h,bottom:-h})
 camera.position.set(36+160*Math.sin(angle)*Math.cos(tilt),13+160*Math.sin(tilt),28+160*Math.cos(angle)*Math.cos(tilt))
 camera.lookAt(36,13,28);camera.updateProjectionMatrix();draw()
}
new ResizeObserver(()=>{renderer.setSize(canvas.clientWidth,canvas.clientHeight,false);look()}).observe(canvas)
const colors=[null,new T.Color(0xf0b95c),new T.Color(0xcd8042),new T.Color(0x439ae7),new T.Color(0x733829),new T.Color(0x44a44b)]
function mesh(){
 report(w)
 const data=[[],[]],tints=[]
 faces(w,(t,k,n,a,b,c,d)=>{
  const arr=data[+(t===3)]
  arr.push(...a,...b,...c,...a,...c,...d)
  if(t===3)return
  const f=.85+.21*((k*317%883)/883),col=colors[t]
  for(let i=0;i<6;i++)tints.push(col.r*f,col.g*f,col.b*f)
 })
 for(const [i,obj] of [terrain,sea].entries()){
  obj.geometry.dispose()
  const geo=obj.geometry=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(data[i],3))
  if(i===0)geo.setAttribute('color',new T.Float32BufferAttribute(tints,3))
  geo.computeVertexNormals()
 }
 dirty=false;draw()
}
const ray=new T.Raycaster()
function pick(e){
 const b=canvas.getBoundingClientRect()
 ray.setFromCamera(new T.Vector2((e.clientX-b.left)/b.width*2-1,1-(e.clientY-b.top)/b.height*2),camera)
 const hit=ray.intersectObjects([terrain,board,sea])[0]
 if(!hit)return
 const p=hit.point.clone().addScaledVector(hit.face.normal,['dig','break','sun'].includes(tool)?-.35:.35)
 const x=Math.floor(p.x),y=Math.max(0,Math.floor(p.y)),z=Math.floor(p.z)
 if(!inBox(x,y,z))return
 return {tool,x,y,z,r:+$('size').value,turn}
}
function act(m){if(shapes.includes(m.tool))pail.result(w.apply({...m,load:pail.read()}));else w.apply(m);dirty=true;steps=95}
canvas.oncontextmenu=e=>e.preventDefault()
canvas.onpointerdown=e=>{
 if(held)return
 canvas.setPointerCapture(e.pointerId)
 const spin=orbit||watch||e.button===2||e.shiftKey
 held={spin,x:e.clientX,y:e.clientY,id:e.pointerId}
 marker.visible=false
 if(!spin){const m=pick(e);if(m&&(!shapes.includes(tool)||pail.ready())){remember();act(m)}}
}
canvas.onpointermove=e=>{
 if(held){
  if(e.pointerId!==held.id)return
  if(held.spin){
   angle-=(e.clientX-held.x)*.012;tilt=Math.min(1.56,Math.max(.07,tilt+(e.clientY-held.y)*.009))
   held.x=e.clientX;held.y=e.clientY;look()
  }else if(!shapes.includes(tool)){const m=pick(e);if(m)act(m)}
 }else if(!orbit&&!watch){
  const m=pick(e);marker.visible=!!m
  if(m){marker.position.set(m.x+.5,m.y+.5,m.z+.5);marker.scale.setScalar(m.r)}
  draw()
 }
}
canvas.onpointerleave=()=>{marker.visible=false;draw()}
canvas.onlostpointercapture=()=>{held=null;if(!watch)save()}
canvas.onwheel=e=>{e.preventDefault();zoom=Math.max(.6,Math.min(3,zoom*Math.exp(-e.deltaY*.001)));look()}
$('left').onclick=()=>{angle-=Math.PI/4;look()}
$('right').onclick=()=>{angle+=Math.PI/4;look()}
$('above').onclick=()=>{tilt=1.569;angle=0;look()}
$('home').onclick=()=>{angle=.56;tilt=.56;zoom=1;look()}
$('undo').disabled=true
$('undo').onclick=()=>{const [data,b]=history.pop();w.load(data);pail.restore(b);$('undo').disabled=!history.length;dirty=true;steps=0;cloud=null;save()}
$('flat').onclick=()=>reset(new Sand())
$('school').onclick=()=>reset(school())
$('turn').onclick=()=>{turn=1-turn;$('turn').textContent='Форма '+(turn?'↕':'↔')}
$('size').oninput=()=>{$('r').value=$('size').value;pail.show()}
function mode(spin){
 watch=false;marker.visible=false;w=own;dirty=true;orbit=spin
 pail.select(!spin&&shapes.includes(tool));$('album').hidden=true;$('tools').hidden=$('actions').hidden=false
 for(const name of ['build','rotate','agents'])$(name).classList.toggle('on',name===(spin?'rotate':'build'))
 say(spin?'Потяните остров, чтобы осмотреть его со всех сторон.':'Правая кнопка вращает остров. Колесо приближает. Левой кнопкой можно строить и копать.')
}
$('rotate').onclick=()=>mode(true);$('build').onclick=()=>mode(false)
for(const [id,name] of Object.entries(names)){
 const b=document.createElement('button')
 b.innerHTML=icon(id)+name
 b.onclick=()=>{tool=id;mode(false);pail.select(shapes.includes(tool));for(const btn of $('tools').children)btn.classList.toggle('on',b===btn)}
 $('tools').append(b)
}
$('tools').children[1].click()
$('export').onclick=()=>{
 const link=document.createElement('a')
 link.href=URL.createObjectURL(new Blob([stl(w)],{type:'model/stl'}))
 link.download='Остров.stl';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),4000)
 say('Остров с основанием 144 × 112 мм. Вода исключена. Проверьте сетку и свесы в слайсере.')
}
function rain(hard){remember();cloud={hard,i:0};say(hard?'Ливень смывает берег…':'Идёт дождь…')}
$('weather').onchange=e=>{
 const v=e.target.value
 if(v==='rain'||v==='storm')rain(v==='storm')
 else{auto=v==='auto';cloud=null;steps=60;say(auto?'Погода меняется сама.':'Случайный дождь отключён.')}
 e.target.selectedIndex=0
}
let entries
function photo(which){
 const p=entries[+$('photos').value]
 w=new Sand(p[which]);dirty=true
 const m=p.move
 say('№ '+p.number+' · '+p.model+' · '+p.idea+(m?' · '+names[m.tool]+' ('+[m.x,m.y,m.z].join(', ')+')':'')+' · Изменено ячеек '+p.changed)
 marker.visible=!!m
 if(m){marker.position.set(m.x+.5,m.y+.5,m.z+.5);marker.scale.setScalar(m.r)}
}
$('photos').onchange=$('after').onclick=()=>photo('after')
$('before').onclick=()=>photo('before')
$('fork').onclick=()=>{const v=new Sand(w.save());mode(false);reset(v)}
$('agents').onclick=async()=>{
 pail.select(false);watch=true;marker.visible=false;say('Загрузка…')
 $('tools').hidden=$('actions').hidden=true
 for(const name of ['build','rotate','agents'])$(name).classList.toggle('on',name==='agents')
 try{
  const res=await fetch('https://raw.githubusercontent.com/pklimenkov/open-horizon/sand-log/island.json',{cache:'no-store'})
  const result=await res.json()
  if(!watch)return
  entries=result.photos
  $('photos').replaceChildren(...entries.map((p,i)=>new Option('Ход '+p.number+' · '+(p.weather?'Погода':names[p.move.tool]),i)))
  $('photos').selectedIndex=entries.length-1
  $('album').hidden=false;photo('after')
 }catch{if(watch){mode(false);say('Альбом временно недоступен.')}}
}
setInterval(()=>{
 if(!watch){
  if(auto&&!held&&!cloud&&++age>2650){age=0;rain(Math.random()<.2)}
  if(cloud){
   for(let j=0;j<3;j++)w.rain(cloud.hard,cloud.i++)
   if(cloud.i>=(cloud.hard?195:60)){cloud=null;say('Дождь закончился.')}
   dirty=true;steps=90
  }else if(steps>0){
   for(let i=0;i<3&&steps;i++){steps--;if(!w.tick())steps=0}
   dirty=true;if(!steps)save()
  }
 }
 if(dirty)mesh()
},65)
mesh();look()
import {archive} from './archive.js'
archive($('album'),'3d-',item=>{
 if(!watch)return
 let idx=entries.findIndex(p=>p.number===item.number)
 if(idx===-1){
  idx=entries.push(item)-1
  $('photos').add(new Option('Кадр '+item.number,idx))
 }
 $('photos').selectedIndex=idx;photo('after')
})
