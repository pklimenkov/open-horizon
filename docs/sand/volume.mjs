export const X=72,Z=56,Y=44,L=X*Z,N=L*Y
export const index=(x,y,z)=>x+z*X+y*L
export const inBox=(x,y,z)=>x>=0&&x<X&&y>=0&&y<Y&&z>=0&&z<Z
export const shapes=['tower','arch','dome','star','spire','wall']
export const names={dry:'Песок',wet:'Влажный',water:'Вода',dig:'Лопатка',break:'Разбить',sun:'Сушить',tower:'Башня',arch:'Арка',dome:'Куличик',star:'Звезда',spire:'Шпиль',wall:'Стена'}
export class Sand {
 constructor(data){
  this.c=new Uint8Array(N);this.s=new Uint8Array(N);this.seed=17
  if(data)this.load(data)
  else this.c.fill(1,0,L*8)
 }
 save(){
  const runs=[]
  for(let i=0;i<N;){
   const t=this.c[i];let j=i+1
   while(this.c[j]===t)j++
   runs.push((j-i)*4+t);i=j
  }
  return {runs,seed:this.seed}
 }
 load({runs,seed}){
  let k=0
  for(const n of runs){
   if(!Number.isInteger(n)||n<4||n>4*N+3)throw Error('Bad voxel run')
   const j=k+(n>>2)
   this.c.fill(n%4,k,j);k=j
  }
  if(k!==N||!Number.isInteger(seed))throw Error('Bad voxel data')
  this.seed=seed
 }
 rng(){this.seed=(Math.imul(this.seed,1664525)+1013904223)>>>0;return this.seed/4294967296}
 top(x,z){let y=Y;while(y&&!this.c[index(x,y-1,z)])y--;return y}
 apply({x,y,z,tool,r,turn=0}){
  if(![x,y,z,r,turn].every(Number.isInteger)||!inBox(x,y,z)||r<1||r>7||!Object.hasOwn(names,tool))throw Error('Bad tool')
  const mold=shapes.includes(tool),a=mold?r*3:r
  for(let j=Math.max(0,y-(mold?0:r));j<=Math.min(Y-1,y+a);j++)
   for(let h=Math.max(0,z-a);h<=Math.min(Z-1,z+a);h++)
    for(let i=Math.max(0,x-a);i<=Math.min(X-1,x+a);i++){
     const u=(turn%2?h-z:i-x),v=(turn%2?i-x:h-z),b=j-y,d=Math.hypot(u,v)
     let yes=d*d+b*b<=r*r
     if(tool==='tower')yes=d<=r+(b>=2*r?1:0)&&b<=2.6*r&&!(b>=2.3*r&&(Math.abs(u)%4===2||Math.abs(v)%4===2))&&!(Math.abs(u)<1&&b>=r&&b<r+3)
     if(tool==='wall')yes=Math.abs(u)<=2*r&&Math.abs(v)<=r*.45&&b<=2*r&&(b<2*r-1||u%4!==0)
     if(tool==='arch')yes=Math.abs(u)<=2*r&&Math.abs(v)<=r*.6&&b<=2*r&&!(Math.abs(u)<r&&b<r*.55+Math.sqrt(r*r-u*u))
     if(tool==='dome')yes=d<=r*1.35-b*.3&&b<=r*1.4
     if(tool==='spire')yes=d<=r*(1-b/(3*r))
     if(tool==='star')yes=b<=2&&d<=r*(1.1+.44*Math.cos(Math.atan2(u,v)*5))
     if(!yes)continue
     const k=index(i,j,h),t=this.c[k]
     if(mold)this.c[k]=2
     else if(tool==='dig')this.c[k]=0
     else if(tool==='break'||tool==='sun'){if(t===2)this.c[k]=1;else if(tool==='sun'&&t===3)this.c[k]=0}
     else if(tool==='water'){if(t===1)this.c[k]=2;else if(!t)this.c[k]=3}
     else if(!t||t===3)this.c[k]=tool==='wet'||t===3?2:1
    }
 }
 tick(){
  const c=this.c,s=this.s
  s.fill(0)
  let change=false
  for(let y=0;y<Y;y++){
   const start=y*L
   let damp=false
   for(let i=start;i<start+L;i++){
    if(c[i]===2)damp=true
    if(c[i]===1||c[i]===2)s[i]=!y?10:s[i-L]?(c[i-L]===1?10:s[i-L]):0
   }
   if(damp)for(const dir of [1,-1]){
    for(let a=0;a<L;a++){
     const k=start+(dir===1?a:L-1-a)
     if(c[k]!==2)continue
     const x=k%X,z=Math.floor((k-start)/X)
     if(x-dir>=0&&x-dir<X)s[k]=Math.max(s[k],s[k-dir]-1)
     if(z-dir>=0&&z-dir<Z)s[k]=Math.max(s[k],s[k-X*dir]-1)
    }
   }
   const reverse=this.rng()<.5
   for(let i=0;i<L;i++){
    const k=start+(reverse?L-1-i:i),t=c[k]
    if(!t||t===2&&s[k])continue
    let dest=k
    if(y&&(!c[k-L]||t!==3&&c[k-L]===3))dest=k-L
    else if(t===3||t===1&&y){
     if(t===3&&c[k-L]===1){c[k-L]=2;c[k]=0;change=true;continue}
     const x=k%X,z=Math.floor((k-start)/X),q=Math.floor(this.rng()*4)
     for(let j=0;j<4;j++){
      const side=(q+j)%4
      if(side===0&&!x||side===1&&x===X-1||side===2&&!z||side===3&&z===Z-1)continue
      const u=k+[-1,1,-X,X][side]
      if(y&&!c[u-L]&&(t===1||!c[u])){dest=u-L;break}
      if(t===3&&!c[u]&&dest===k)dest=u
     }
    }
    if(dest===k)continue
    change=true
    if(t===3&&c[k-L]===2&&dest!==k-L&&this.rng()<.04&&dest<start){
     c[k-L]=3;c[dest]=1;c[k]=0
    }else{c[k]=c[dest];c[dest]=t}
    s[k]=0
   }
  }
  return change
 }
 settle(n=55){for(let i=0;i<n;i++)if(!this.tick())break}
 rain(hard,i){
  for(let j=0;j<(hard?145:22);j++){
   const k=Math.floor(this.rng()*L)+(Y-1)*L
   if(!this.c[k])this.c[k]=3
  }
  if(hard)for(let k=0;k<L;k++){
   let p=k+(Y-1)*L
   while(p>=8*L&&(!this.c[p]||this.c[p]===3))p-=L
   if(i>20&&p>=8*L&&this.rng()<(this.c[p+L]===3?.48:.24))this.c[p]=3
  }
  this.tick()
  if(hard&&i>45)for(let k=L*9;k<N;k++)if(this.c[k]===3&&this.rng()<.15)this.c[k]=0
 }
}
export function school(){
 const w=new Sand()
 const put=(tool,x,z,r,y=8,turn=0)=>w.apply({tool,x,y,z,r,turn})
 for(const z of [16,39])put('arch',36,z,7)
 for(const x of [19,53])put('wall',x,27,6,8,1)
 for(const x of [19,53])for(const z of [16,39]){
  const r=z===16?6:5
  put('tower',x,z,r);put('spire',x,z,r,8+Math.floor(2.3*r))
 }
 put('tower',36,24,7);put('spire',36,24,6,24)
 w.settle()
 return w
}
