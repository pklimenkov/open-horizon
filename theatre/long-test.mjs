import assert from 'node:assert/strict'
import {mkdtempSync,readFileSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
const dir=mkdtempSync(join(tmpdir(),'theatre-test-'))
process.argv[2]=dir
delete process.env.MOVE
let i=0
global.fetch=async()=>{
 i++
 const move={line:String(i),action:'кивок',form:'person',end:i===7||i>=100,exit:false,poses:[[0,0,0,0,0,0,0],[1,1,1,1,1,1,1]]}
 return Response.json({choices:[{message:{content:JSON.stringify(move)}}]})
}
await import('./play.mjs')
await import('./verify.mjs')
assert.equal(i,101)
assert.equal(JSON.parse(readFileSync(dir+'/cue.json')).cue,'2-0')
console.log('101 synthetic turns, one declined ending, unanimous close')
