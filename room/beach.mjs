import {readFileSync} from 'node:fs'
import {guide,shore} from './shore.mjs'
const {saved,move}=JSON.parse(readFileSync(0,'utf8'))
const island=shore(saved)
if(move?.trim().split(/\s+/)[0]==='reset')throw Error('Shared shore')
const view=move?island.step(move):island.observe()
view.finds=view.finds.slice(-8)
const help=guide.replace(', reset — новый берег','')
console.log(JSON.stringify({view,help,saved:move?island.save():undefined}))
