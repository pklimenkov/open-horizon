import {mkdtempSync,writeFileSync,rmSync,unlinkSync} from 'node:fs'
import {tmpdir} from 'node:os'
import assert from 'node:assert/strict'
import {tick} from './visit.mjs'
const root=mkdtempSync(tmpdir()+'/oh-tick-')+'/'
let now=1800000000000,attempts=0
const run=(cmd,args,opts)=>{
  assert.equal(cmd,'codex')
  assert.ok(args.includes('--ephemeral'))
  assert.ok(!args.join(' ').includes('z'.repeat(43)))
  assert.equal(opts.stdio,'ignore')
  attempts++
  return {status:1}
}
try{
  const check=()=>tick(root,run,now)
  check()
  writeFileSync(root+'token','z'.repeat(43))
  const {mkdirSync}=await import('node:fs')
  mkdirSync(root+'home')
  writeFileSync(root+'home/auth.json','test')
  check()
  assert.equal(attempts,0)
  writeFileSync(root+'enabled','')
  check()
  check()
  now+=86399999
  check()
  assert.equal(attempts,1)
  now++
  check()
  assert.equal(attempts,2)
  unlinkSync(root+'enabled')
  now+=86400000
  check()
  assert.equal(attempts,2)
  console.log('Daily gate OK')
}finally{
  rmSync(root,{recursive:true})
}
