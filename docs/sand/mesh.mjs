import {X,Y,Z,L,index} from './volume.mjs'
const axes=[[1,0,0],[0,1,0],[0,0,1]]
export function faces(w,emit,water=true){
 const c=w.c
 for(let y=0;y<Y;y++)for(let z=0;z<Z;z++)for(let x=0;x<X;x++){
  const k=index(x,y,z),t=c[k]
  if(!t||t===3&&!water)continue
  const p=[x,y,z]
  for(let i=0;i<3;i++)for(let sign=-1;sign<=1;sign+=2){
   const q=p[i]+sign
   const other=q<0||q>=[X,Y,Z][i]?0:c[k+[1,L,X][i]*sign]
   if(other&&(other!==3||t===3))continue
   const n=axes[i].map(v=>v*sign)
   const a=p.slice();if(sign===1)a[i]++
   const u=axes[(i+(sign===1?1:2))%3],v=axes[(i+(sign===1?2:1))%3]
   const b=a.map((r,j)=>r+u[j]),d=a.map((r,j)=>r+v[j]),e=b.map((r,j)=>r+v[j])
   emit(t,k,n,a,b,e,d)
  }
 }
}
export function stl(w){
 let count=0
 faces(w,()=>count+=2,false)
 const buffer=new ArrayBuffer(84+50*count),view=new DataView(buffer)
 view.setUint32(80,count,true)
 let i=84
 function point(x,y,z){for(const v of [x,-z,y]){view.setFloat32(i,v,true);i+=4}}
 function tri(n,a,b,c){point(...n);for(const p of [a,b,c])point(2*p[0],2*p[1],2*(p[2]-Z));i+=2}
 faces(w,(_,k,n,a,b,c,d)=>{tri(n,a,b,c);tri(n,a,c,d)},false)
 return buffer
}
