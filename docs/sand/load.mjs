// Relative mass in dry-grain units. The pressure unit is one dry grain
// per cell. These are game parameters, not engineering design values.
const mass=[0,1,1.18,.62,.48,.08]
export class Loads{
 constructor(width,depth,height,reverse=false){
  const area=width*depth
  this.width=width;this.area=area;this.height=height;this.step=reverse?area:-area
  this.queue=new Int32Array(area)
  this.seen=new Uint8Array(area)
  this.incoming=new Float32Array(area)
  this.outgoing=new Float32Array(area)
  this.braced=new Uint8Array(area*height)
  this.dirs=depth===1?[1,-1]:[1,-1,width,-width]
 }
 measure(c){
  const {width,area,height,step,queue,seen,dirs,incoming,outgoing}=this
  const side=area===width
  const start=step>0?0:c.length-area
  incoming.fill(0);this.braced.fill(0)
  let peak=0,weight=0,failed=0,where=-1,pressure=0,limit=0
  for(let layer=0;layer<height;layer++){
   const base=start+step*layer
   seen.fill(0);outgoing.fill(0)
   for(let p=0;p<area;p++){
    if(seen[p])continue
    const k=base+p,t=c[k]
    if(!t)continue
    if(t<2||t===3){
     outgoing[p]=mass[t]+incoming[p]
     weight+=mass[t]
     continue
    }
    let size=1,total=0,contacts=0,dry=0,wood=0
    queue[0]=p;seen[p]=1
    for(let i=0;i<size;i++){
     const a=queue[i],x=a%width
     total+=mass[t]+incoming[a]
     const b=c[base+a+step]
     if(b===1||b===2||b>=4){contacts++;if(b===1)dry++;if(b===4)wood++}
     for(const d of dirs){
      const q=a+d
      if(q<0||q>=area||seen[q]||d===1&&x===width-1||d===-1&&!x)continue
      if(c[base+q]===t){queue[size++]=q;seen[q]=1}
     }
    }
    weight+=size*mass[t]
    if(!contacts||layer===height-1)continue
    const stress=total/contacts
    // A compacted foundation can spread load before it reaches loose sand.
    const bearing=t===4?120:t===5?5:(side?78-24*dry/contacts:46-20*dry/contacts)+wood/contacts*24
    if(t>=4&&stress<=bearing)for(let i=0;i<size;i++)this.braced[base+queue[i]]=1
    if(stress/bearing>peak){peak=stress/bearing;where=k;pressure=stress;limit=bearing}
    if(stress>bearing){
     for(let i=0;i<size;i++){
      const a=base+queue[i]
      if(t===2)c[a]=1
      else if(c[a+step]!==t&&(!c[a+step]||c[a+step]===3))c[a]=0
     }
     if(t===2||contacts<size)failed+=size
    }
    for(let i=0;i<size;i++){
     const a=queue[i],b=c[base+a+step]
     if(b===1||b===2||b>=4)outgoing[a]=stress
    }
   }
   incoming.set(outgoing)
  }
  return {weight,peak,where,pressure,limit,failed}
 }
}
