// Pours use the same unit as the lattice: one grain per cell.
// Positions are supplied bottom first. Damp walls keep patches of the skin.
export function cast(c,sites,axes,load){
 if(!load){for(const k of sites)c[k]=2;return}
 const {wet,dry,sticky}=load
 if(![wet,dry].every(n=>Number.isSafeInteger(n)&&n>=0))throw Error('Bad load')
 const capacity=sites.length,available=wet+dry
 const full=new Set(sites)
 const count=Math.min(capacity,available)
 let stuck=0,placed=0,usedWet=0,usedDry=0
 for(let j=0;j<count;j++){
  const k=sites[j]
  if(c[k]===1||c[k]===2)continue
  const side=axes.some(a=>!full.has(k+a)||!full.has(k-a))
  const patch=Math.sin(k*.31)+Math.cos(k*.014)
  if(sticky&&side&&patch>-.35){stuck++;continue}
  // A partly filled inverted mold has a ragged rim and loose grains.
  const fragile=available<capacity&&j>count*.70
  const moist=Math.floor((j+1)*wet/available)>Math.floor(j*wet/available)
  c[k]=c[k]===3||moist&&!fragile?2:1
  if(moist)usedWet++;else usedDry++
  placed++
 }
 return {wet:wet-usedWet,dry:dry-usedDry,sticky:sticky||usedWet>0,stuck,placed,capacity}
}
export function batch(capacity,fill,moist,sticky){
 const n=Math.round(capacity*fill/100)
 return {wet:moist?n:0,dry:moist?0:n,sticky}
}
