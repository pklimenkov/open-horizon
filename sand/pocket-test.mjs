import assert from 'node:assert/strict'
import {shore} from '../docs/sand/spade.mjs'
import {shore as packed} from '../docs/sand/shore.mjs'
const a=shore(),b=packed(),other=shore()
for(const move of ['dig 36 28 4 -1','water 36 28 3','arch 14 12 3','arch 40 14 3','wipe','empty','twig 44 14 3','leaf 51 24 2','storm','rain','look 0 0']){
 const r=a.step(move)
 assert.deepEqual(r,b.step(move))
 if(move.startsWith('dig'))assert.equal(r.height,3)
 if(move.startsWith('water'))assert(r.section.join('').includes('~'))
 if(move.startsWith('arch 40'))assert(r.cast.stuck>0)
 if(move==='wipe')assert(!r.pail.sticky)
}
const snapshot=a.observe()
for(const invalid of ['wet 75 4 2','arch 9 10 5 0 0 200','look -1 0','dig 2 0','rain 2','constructor','reset x']){
 assert.throws(()=>a.step(invalid))
 assert.deepEqual(a.observe(),snapshot)
}
assert.deepEqual(a.step('reset'),other.observe())
console.log('Portable shore OK')
