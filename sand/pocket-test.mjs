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
for(const create of [shore,packed]){
 const game=create(),first=game.step('sift 14 02 1 0')
 assert.equal(first.sieve.dry,5)
 assert.equal(first.changed,0)
 assert.equal(first.sieve.found.length,1)
 assert.equal(game.step('sift 14 02 1 0').sieve.found.length,0)
 assert.equal(game.step('reset').finds.length,0)
 game.step('bury 0 0 2 3')
 assert.equal(game.step('sift 0 0 1').sieve.found.length,0)
 assert.match(game.step('sift 0 0 1 -1').sieve.found[0],/Ракушка/)
 game.step('wet 21 21 3')
 const wet=game.step('sift 21 21 2')
 assert(wet.sieve.wet>0&&wet.retained===wet.sieve.wet)
 assert.equal(game.step('tip 44 44').retained,0)
 for(const line of ['sift 1 2 1 1','sift 1 2','bury 2 1 44 1','tip 9 2 1'])assert.throws(()=>game.step(line))
}
console.log('Sieve OK')

const shared=shore()
for(const move of ['bury 24 24 2 3','arch 20 20 4','sift 20 20 3'])
 shared.step(move)
const restored=packed(JSON.parse(JSON.stringify(shared.save())))
for(const move of ['tip 12 12','sift 24 24 2','rain']){
 assert.deepEqual(restored.step(move),shared.step(move))
 assert.deepEqual(restored.save(),shared.save())
}
console.log('Shared shore OK')
