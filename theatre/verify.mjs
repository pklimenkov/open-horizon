import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {nextSeat,forms} from './rules.mjs'
const read=f=>readFileSync(process.argv[2]+'/'+f,'utf8')
const {scene,id,turns}=JSON.parse(read('latest.json'))
assert.equal(read('latest.json'),read('plays/'+id+'.json'))
assert(turns.length)
for(const [i,t] of turns.entries()){
 assert.equal(t.seat,nextSeat(scene,turns.slice(Math.max(0,i-scene.cast.length-i%scene.cast.length),i)))
 assert.equal(t.role,scene.cast[t.seat].role)
 assert(Object.hasOwn(forms,t.form))
 assert(t.poses.length>=2&&t.poses.every(p=>p.length===7&&p.every(Number.isFinite)))
}
const cue=JSON.parse(read('cue.json'))
assert.equal(cue.cue,nextSeat(scene,turns)<0?(id+1)+'-0':id+'-'+turns.length)
const html=read('latest.html')
assert(html.includes('const pilot=')&&!html.includes('src="/stage.js"'))
assert.equal(html.match(/<\/script>/gi).length,1)
