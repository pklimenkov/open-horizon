import {Loads} from './load.mjs'
import {cast} from './bucket.mjs'
// The browser, the replay and the headless players share this simulation.
export const W=320,H=144,N=W*H
export const tools={dry:'Песок',wet:'Влажный',water:'Вода',dig:'Лопатка',break:'Разбить',sun:'Сушить',tower:'Башня',arch:'Арка',star:'Звезда',dome:'Куличик',twig:'Ветка',leaf:'Лист'}
export const molds=['tower','arch','star','dome']
export function valid(a){
 return a&&Object.hasOwn(tools,a.tool)&&Number.isInteger(a.x)&&a.x>=0&&a.x<W&&Number.isInteger(a.y)&&a.y>=0&&a.y<H&&Number.isInteger(a.r)&&a.r>=2&&a.r<=12
}
const heights=y=>Math.round(119+2*Math.cos(y/16)+3*Math.sin(y/38))
export class World{
 constructor(data){
  this.loads=new Loads(W,1,H,true);this.cells=new Uint8Array(N)
  this.support=new Uint8Array(N)
  this.seed=143
  if(data)this.restore(data)
  else for(let x=0;x<W;x++)for(let y=heights(x);y<H;y++)this.cells[x+y*W]=1
 }
 save(){return {seed:this.seed,rows:Array.from({length:H},(_,y)=>this.cells.subarray(y*W,y*W+W).join(''))}}
 restore({seed,rows}){
  if(!Number.isInteger(seed)||!Array.isArray(rows)||rows.length!==H||rows.some(r=>typeof r!=='string'||!/^[012345]{320}$/.test(r)))throw Error('Повреждённая запись')
  this.stats=null;this.seed=seed;this.cells.set(rows.join('').split(''))
 }
 random(){this.seed=(Math.imul(this.seed,1664525)+1013904223)>>>0;return this.seed/4294967296}
 surface(x){let y=0;while(y<H&&![1,2,4,5].includes(this.cells[x+W*y]))y++;return y}
 mask({tool,x,y,r},visit){
  const mold=molds.includes(tool),s=r/6
  const area=mold?Math.ceil(43*s):tool==="twig"||tool==="leaf"?r*4:r
  for(let j=Math.max(0,y-area);j<=Math.min(H-1,y+(mold?0:r));j++)
   for(let i=Math.max(0,x-area);i<=Math.min(W-1,x+area);i++){
    const u=(i-x)/s,v=(y-j)/s,d=Math.abs(u)
    let inside
    if(tool==='twig')inside=d<=24&&(Math.abs(v)<.6||u>7&&u<14&&Math.abs(v-(u-7)*.48)<.6)
    else if(tool==='leaf')inside=u*u/324+v*v/4<=1
    else if(tool==='tower')inside=v<42&&d<=(v>32?15:11+(32-v)*.12)&&(v<=37||Math.floor((u+15)/4)%2===0)&&!(v>=20&&v<27&&d<2.1)
    else if(tool==='arch')inside=d<=24&&v<=27&&!(d<12&&v<8+Math.sqrt(144-d*d))
    else if(tool==='dome')inside=v<=23&&d<=(v<4?21:18-v*.22)
    else if(tool==='star'){
     const angle=Math.atan2(u,v-16),a=Math.abs(((angle+Math.PI*2.2)%(Math.PI*.4))-Math.PI*.2)
     inside=Math.hypot(u,v-16)<=18/(Math.cos(a)+1.78*Math.sin(a))
    }else inside=u*u+v*v<=36
    if(inside)visit(i+j*W,i,j)
   }
 }
 capacity(tool,r){let n=0;this.mask({tool,r,x:160,y:H-1},()=>n++);return n}
 apply(a){
  if(!valid(a))throw Error('Недопустимый ход')
  const c=this.cells
  if(molds.includes(a.tool)){
   const sites=[]
   this.mask(a,k=>sites.push(k))
   return cast(c,sites.reverse(),[1],a.load)
  }
  this.mask(a,(k,x,y)=>{
   if(a.tool==='twig'||a.tool==='leaf'){if(!c[k]||c[k]===3)c[k]=a.tool==='twig'?4:5}
   else if(a.tool==='dig')c[k]=0
   else if(a.tool==='break'){if(c[k]===2)c[k]=1}
   else if(a.tool==='sun'){if(c[k]===2)c[k]=1;else if(c[k]===3)c[k]=0}
   else if(a.tool==='water'){if(c[k]===1)c[k]=2;else if(!c[k])c[k]=3}
   else if(!c[k]||c[k]===3)c[k]=a.tool==='wet'||c[k]===3?2:1
  })
 }
 tick(){
  const c=this.cells,s=this.support
  // Damp grains carry vertical loads and bridge at most 20 grains laterally.
  // Compute from the floor up. Unsupported chunks fall together.
  this.stats=this.loads.measure(c)
  let changed=this.stats.failed>0
  s.fill(0)
  for(let y=H-1;y>=0;y--){
   const row=y*W
   let wet=false
   for(let k=row;k<row+W;k++){
    if(c[k]>=4&&(y===H-1||this.loads.braced[k]))s[k]=21
    if(c[k]===1)s[k]=y===H-1||s[k+W]?1:0
    if(c[k]!==2)continue
    wet=true
    if(y===H-1||s[k+W])s[k]=c[k+W]===2?s[k+W]:21

   }
   if(wet){
    for(let k=row;k<row+W;){
     if(c[k]!==2){k++;continue}
     const first=k
     let left=Infinity,right=-1,n=0
     while(k<row+W&&c[k]===2){if(s[k]){left=Math.min(left,k);right=k;n++}k++}
     const center=(first+k-1)/2
     if(center<left-.5||center>right+.5||n*5<k-first)
      for(let j=first;j<k;j++)if(!s[j]){c[j]=1;changed=true}
    }
    for(let k=row+1;k<row+W;k++)if(c[k]===2&&s[k-1]>1)s[k]=Math.max(s[k],s[k-1]-1)
   }
   if(wet)for(let k=row+W-2;k>=row;k--)if(c[k]===2&&s[k+1]>1)s[k]=Math.max(s[k],s[k+1]-1)
  }
  for(let y=H-1;y>=0;y--){
   const step=this.random()<.5?1:-1
   for(let x=step===1?0:W-1;x>=0&&x<W;x+=step){
    const k=x+y*W,t=c[k]
    if(!t||(t===2||t>=4)&&s[k])continue
    let dest=k
    const down=k+W
    if(y<H-1&&(!c[down]||t!==3&&c[down]===3))dest=down
    else if(t===3){
     if(c[down]===1){c[down]=2;c[k]=0;changed=true;continue}
     // Surface flow seeks a lower cell, even across a level pool.
     for(const dx of [step,-step]){
      for(let d=1;d<=10&&x+dx*d>=0&&x+dx*d<W;d++){
       const q=k+dx*d
       if(c[q]&&c[q]!==3)break
       if(!c[q]&&y<H-1&&!c[q+W]){dest=q+W;break}
      }
      if(dest!==k)break
     }
     if(dest===k){
     if(x+step>=0&&x+step<W&&!c[k+step])dest=k+step
     else if(x-step>=0&&x-step<W&&!c[k-step])dest=k-step
     }
    }else if(t===1&&y<H-1){
     const dir=this.random()<.5?1:-1
     for(const dx of [dir,-dir]){
      if(x+dx<0||x+dx>=W)continue
      if(!c[down+dx]||c[down+dx]===3){dest=down+dx;break}
     }
    }
    if(dest===k)continue
    // Only moving water scours the bed. Still lakes keep their shape.
    if(t===3&&y<H-1&&c[down]===2&&this.random()<.028){
     const bank=x>0&&!c[down-1]||x<W-1&&!c[down+1]
     if(bank||dest>k+1||c[k-W]===3){
      c[down]=3;c[dest]=1;c[k]=0;changed=true;continue
     }
    }
    if(t===3&&dest===down&&y<H-2&&c[down+W]===2&&this.random()<.09){
     for(const dx of [step,-step])if(x+dx>=0&&x+dx<W&&!c[down+dx]){
      c[down+dx]=1;c[down+W]=3;c[k]=0;changed=true;dest=k;break
     }
     if(dest===k)continue
    }
    changed=true
    if(t===1&&c[dest]===3){c[k]=0;c[dest]=2}
    else {c[k]=c[dest];c[dest]=t}
    if(dest===k+step)x+=step
   }
  }
  return changed
 }
 settle(n=160){for(let i=0;i<n;i++)if(!this.tick())break}
}
export function beach(){
 const w=new World()
 for(let x=91;x<230;x++){
  if(Math.abs(x-160)<14)continue
  for(let y=116;y<127;y++)w.cells[x+y*W]=2
 }
 for(const [tool,x,r] of [['tower',116,7],['tower',204,7],['arch',160,7],['tower',160,5],['dome',66,5],['star',254,5]]){
  w.apply({tool,x,y:x===160&&tool==='arch'?115:w.surface(x)+(x===160&&tool==='tower'?0:2),r});w.settle()
 }
 return w
}

// Weather is a separate event. A downpour carries exposed grains seaward,
// then drains through the beach. Water sheltered in depressions can remain.
export const duration={rain:220,storm:560}
export function weather(w,kind,i){
 const storm=kind==='storm',c=w.cells
 const falling=i<(storm?350:115)
 if(falling)for(let j=0;j<(storm?40:7);j++){
  const k=Math.floor(w.random()*W)
  if(!c[k])c[k]=3
 }
 if(storm&&i>38&&i<430){
  for(let x=0;x<W;x++){
   let k=x
   while(k<N&&(!c[k]||c[k]===3))k+=W
   if(k>=N||k<W||c[k-W]!==3)continue
   const y=Math.floor(k/W)
   if(y<heights(x)&&w.random()<.42){
    // Runoff removes high points first, leaving sheltered hollows.
    c[k]=3
   }else if(c[k]===2&&w.random()<.12)c[k]=1
  }
 }
 if(i>=(storm?350:115)){
  for(let k=0;k<N;k++)if(c[k]===3&&k<112*W&&w.random()<.05)c[k]=0
 }
 w.tick()
}
