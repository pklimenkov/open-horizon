import {Sand,X,Y,Z,index,names,shapes} from './volume.mjs'
import {batch} from './bucket.mjs'

const empty=()=>({wet:0,dry:0,sticky:false})
const symbols='.:#~TG'
export const guide=`Остров 72 × 56 × 44. Старт на ровном песке высотой 8. Один ход на строку.
tool x z r [offset turn fill wet wipe]  Пример: arch 36 28 4
x 0…71, z 0…55, радиус 1…7. offset −7…7 от поверхности, по умолчанию 0.
turn 0/1 поворот на 90°, fill 0…100 % досыпки, wet 1/0 влажный или сухой песок, wipe 1/0 протереть перед формовкой. По умолчанию 0 100 1 0.
${Object.entries(names).map(([k,v])=>k+'='+v).join(', ')}.
sift x z r [offset] — просеять круг радиуса r на глубину r клеток. 0 — верхний слой, отрицательное смещение — глубже.
Сухой песок и вода проходят, влажные комки, веточки и листья можно стряхнуть командой tip x z.
bury x z depth id — спрятать мелочь в песке (глубина 1…44 от поверхности, номер 1…3).
look x z — осмотреть, rain — дождь, storm — ливень, wipe — протереть, empty — вытряхнуть, reset — новый берег.
Срез сверху вниз. . воздух, : сухой, # мокрый, ~ вода, T ветка, G лист. Высоты включают воду.`

function integer(v,min,max){
 if(!Number.isInteger(v)||v<min||v>max)throw Error('Нужно целое число от '+min+' до '+max)
 return v
}
export function shore(saved){
 let world=new Sand(),pail=empty(),x=36,z=28
 const trinkets=['Латунный ключик с головкой в форме восьмерки','Осколок синего стекла, обточенный водой','Ракушка с двумя отверстиями']
 const hidden=new Map(saved?.hidden),finds=saved?.finds.slice()??[],mesh=saved?.mesh.slice()??[]
 function save(){
  return {world:world.save(),pail:{...pail},x,z,hidden:[...hidden],finds:finds.slice(),mesh:mesh.slice()}
 }
 // Tiny inclusions use fixed sites, without replacing any grains or bearing loads.
 function bury(i,k,depth,id){
  const y=integer(world.top(i,k)-depth,0,Y-1),site=index(i,y,k)
  if(![1,2].includes(world.c[site])||hidden.has(site))throw Error('Нужно свободное место в песке')
  hidden.set(site,id)
 }
 function start(){
  hidden.clear();finds.length=mesh.length=0
  bury(14,2,1,1)
 }
 if(saved){
  world=new Sand(saved.world)
  pail={...saved.pail};x=saved.x;z=saved.z
 }else start()
 function sift(r,offset){
  const sieve={dry:0,water:0,wet:0,twig:0,leaf:0,found:[]}
  for(let k=Math.max(0,z-r);k<=Math.min(Z-1,z+r);k++){
   for(let i=Math.max(0,x-r);i<=Math.min(X-1,x+r);i++){
    if((i-x)**2+(k-z)**2>r*r)continue
    const top=world.top(i,k)+offset
    for(let j=top-1;j>=Math.max(0,top-r);j--){
     const site=index(i,j,k),t=world.c[site]
     if(!t)continue
     sieve[['','dry','wet','water','twig','leaf'][t]]++
     if(t===2||t>=4){mesh.push(t);world.c[site]=0}
     if(hidden.has(site)){
      const item=trinkets[hidden.get(site)-1]
      hidden.delete(site);finds.push(item);sieve.found.push(item)
     }
    }
   }
  }
  return sieve
 }
 function observe(){
  const left=Math.max(0,x-14),right=Math.min(X-1,x+14)
  const heights=[]
  for(let k=Math.max(0,z-4);k<=Math.min(Z-1,z+4);k++){
   const row=[]
   for(let j=left;j<=right;j++)row.push(world.top(j,k))
   heights.push(row)
  }
  const section=[]
  for(let y=Math.max(...heights.flat())-1;y>=0;y--){
   let row=''
   for(let j=left;j<=right;j++)row+=symbols[world.c[index(j,y,z)]]
   section.push(row)
  }
  return {x,z,height:world.top(x,z),retained:mesh.length,finds:[...finds],pail:{...pail},left,firstZ:Math.max(0,z-4),heights,section}
 }
 function step(line){
  if(typeof line!=='string'||line.length>120)throw Error('Один короткий ход')
  const [tool,...parts]=line.trim().split(/\s+/)
  if(parts.some(v=>!/^[-]?\d+$/.test(v)))throw Error('После команды нужны целые числа')
  const [a,b,r,offset=0,turn=0,fill=100,wet=1,wipe=0]=parts.map(Number)
  const mold=shapes.includes(tool)
  let result,sieve
  if(['sift','bury','tip'].includes(tool)){
   integer(a,0,X-1);integer(b,0,Z-1)
   if(tool==='bury'){
    if(parts.length!==4)throw Error('bury x z depth id')
    bury(a,b,integer(r,1,Y),integer(offset,1,3))
    return observe()
   }
   if(tool==='sift'){
    if(parts.length>4)throw Error('sift x z r [offset]')
    integer(r,1,7);integer(offset,1-Y,0)
   }else if(parts.length!==2)throw Error('tip x z')
   x=a;z=b
  }else if(tool==='look'||Object.hasOwn(names,tool)){
   const max=tool==='look'?2:mold?8:['twig','leaf'].includes(tool)?5:4
   if(parts.length>max)throw Error('Лишние параметры')
   integer(a,0,X-1);integer(b,0,Z-1)
   if(tool==='look'){x=a;z=b;return observe()}
   integer(r,1,7);integer(offset,-7,7);integer(turn,0,1)
   integer(fill,0,100);integer(wet,0,1);integer(wipe,0,1)
   const y=integer(world.top(a,b)+offset,0,Y-1)
   const move={tool,x:a,y,z:b,r,turn}
   if(mold){
    const capacity=world.capacity(tool,r,turn)
    const add=batch(capacity,fill,wet,false)
    const n=Math.max(0,Math.min(add.dry+add.wet,capacity-pail.wet-pail.dry))
    move.load={...pail,sticky:pail.sticky&&!wipe}
    move.load[wet?'wet':'dry']+=n
   }
   x=a;z=b
   result=move
  }else if(parts.length||!['rain','storm','reset','wipe','empty'].includes(tool))throw Error('Неизвестный ход. '+guide)
  if(tool==='reset'){world=new Sand();pail=empty();x=36;z=28;start();return observe()}
  if(tool==='wipe'||tool==='empty'){
   if(tool==='wipe')pail.sticky=false
   else pail.wet=pail.dry=0
   return observe()
  }
  const before=world.c.slice()
  let cast
  if(tool==='sift')sieve=sift(r,offset)
  else if(tool==='tip'){
   for(let j=world.top(x,z);j<Y&&mesh.length;j++)world.c[index(x,j,z)]=mesh.pop()
  }else if(result){
   cast=world.apply(result)
   if(mold)pail={wet:cast.wet,dry:cast.dry,sticky:cast.sticky}
  }else for(let i=0;i<(tool==='storm'?195:60);i++)world.rain(tool==='storm',i)
  const fresh=world.c.slice()
  if(!['sift','tip'].includes(tool)||before.some((t,k)=>t!==fresh[k]))world.settle()
  for(const site of hidden.keys())if(![1,2].includes(world.c[site]))hidden.delete(site)
  let changed=0,settled=0
  for(let k=0;k<before.length;k++){
   changed+=before[k]!==world.c[k]
   settled+=fresh[k]!==world.c[k]
  }
  return {...observe(),changed,settled,cast,sieve}
 }
 return {save,step,observe,cell:(i,j,k)=>world.c[index(i,j,k)],top:(i,k)=>world.top(i,k)}
}
