import {World,W,H,beach} from '../docs/sand/world.mjs'
import assert from 'node:assert/strict'
const w=new World(),count=(w,t)=>w.cells.filter(x=>x===t).length
const stroke=(tool,x,y,r=6)=>w.apply({tool,x,y,r})
stroke('tower',160,60)
const initial=count(w,2);w.settle()
assert.equal(count(w,2),initial)
assert(w.surface(160)>62&&w.surface(160)<90)
for(let y=65;y<=120;y+=10)for(let x=140;x<=180;x+=10)stroke('break',x,y,10)
w.settle();console.log(w.surface(160),count(w,2));assert.equal(count(w,2),0)
for(let x=40;x<=85;x+=6)stroke('dig',x,119,12)
w.settle()
stroke('water',60,87,9);w.settle(400)
console.log('Lake',count(w,3))
assert(count(w,3)>100)
const q=new World(w.save());q.settle();w.settle();assert.deepEqual(q.save(),w.save())
const a=beach()
assert(a.cells[160+110*W]===0)
for(let i=0;i<60;i++){a.apply({tool:'water',x:116,y:20,r:4});a.settle(6)}
console.log('Erosion',count(beach(),2),count(a,2))
const cap=w=>w.cells.slice(0,95*W).filter((v,k)=>v===2&&Math.abs(k%W-116)<20).length;console.log(cap(a),cap(beach()));assert(cap(a)<cap(beach()))
console.log('Physics passed')
import {weather,duration} from '../docs/sand/world.mjs'
for(const kind of ['rain','storm']){
 const z=beach()
 for(let i=0;i<duration[kind];i++)weather(z,kind,i)
 z.settle()
 console.log(kind,z.surface(160),count(z,3),cap(z))
 if(kind==='rain')assert(z.surface(160)<75)
 else assert(z.surface(160)>100)
}
import {school,Sand,index} from '../docs/sand/volume.mjs'
import {stl} from '../docs/sand/mesh.mjs'
const island=school(),original=island.save()
assert(island.top(36,27)>38)
assert.equal(island.c[index(36,10,39)],0)
assert.equal(island.c[index(36,21,39)],2)
const bytes=stl(island)
assert.equal(bytes.byteLength,84+new DataView(bytes).getUint32(80,true)*50)
island.apply({tool:'dig',x:19,y:15,z:16,r:6})
island.settle()
assert.notDeepEqual(island.save(),original)
const flooded=new Sand(original)
for(let i=0;i<195;i++)flooded.rain(true,i)
flooded.settle(90)
console.log('After 3D storm',flooded.top(36,27))
assert(flooded.top(36,27)<25)
console.log('Volume physics passed')
const mesh=new DataView(bytes),edges=new Map()
for(let k=84;k<bytes.byteLength;k+=50){
 const p=[12,24,36].map(offset=>[0,4,8].map(i=>mesh.getFloat32(k+offset+i,true)).join(','))
 for(let i=0;i<3;i++){
  const a=p[i],b=p[(i+1)%3],edge=[a,b].sort().join('/')
  const v=edges.get(edge)||[0,0]
  v[0]++;v[1]+=a>b?1:-1;edges.set(edge,v)
 }
}
for(const v of edges.values())assert.deepEqual(v,[2,0])
console.log('STL paired edges',edges.size)
