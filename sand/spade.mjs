import {createInterface} from 'node:readline'
import {shore,guide} from '../docs/sand/spade.mjs'
const island=shore()
if(process.stdin.isTTY)console.error(guide)
for await(const line of createInterface({input:process.stdin})){
 if(!line.trim())continue
 try{console.log(JSON.stringify(line.trim()==='help'?{guide}:island.step(line)))}
 catch(error){console.log(JSON.stringify({error:error.message}))}
}
