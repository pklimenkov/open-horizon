import {readFileSync,writeFileSync,mkdirSync,existsSync} from 'node:fs'
import {nextSeat,forms,shapeFor} from './rules.mjs'
import {strict as assert} from 'node:assert'
const read=file=>readFileSync(file,'utf8')
const write=(file,data)=>writeFileSync(file,JSON.stringify(data,null,2)+'\n')
const model='Qwen2.5-1.5B-Instruct Q4_K_M'
const repertoire=[
 ['Свадьба на двоих','Два музыканта пришли каждый на свою свадьбу. Адрес один. Зал пуст.','Скрипач','Пианистка','person','person'],
 ['Гамлет и занавес','В Эльсиноре только что доиграли «Мышеловку». Все ушли. Гамлет и занавес, слышавший каждое слово, остались вдвоём. Из пустой королевской ложи раздался один хлопок.','Гамлет','Занавес','person','prop'],
 ['Фауст и подпись','Мефистофель оставил на столе договор. Фауст поставил подпись. Пока чернила ещё не высохли, у подписи появился собственный голос.','Подпись','Фауст','prop','person'],
 ['Поезд в сегодня','В полночь на вокзале из расписания исчезло слово «завтра».','Кот','Фонарь','cat','lamp'],
 ['Последний лист','Наступила весна. На ветке висит один прошлогодний лист.','Дерево','Художник','tree','person'],
 ['После поклона','Зрители разошлись. На сцену через окно падает первый снег.','Стул','Танцовщица','chair','person']
]
function opening(id){
 const [title,premise,a,b,f,g]=repertoire[(id-1)%repertoire.length]
 const cast=[{role:a,form:f},{role:b,form:g}].map(r=>({...r,agent:model}))
 if(Math.floor((id-1)/repertoire.length)%2)cast.reverse()
 return {id,scene:{title,premise,cast,language:'ru',director:'Open Horizon',limit:100},turns:[]}
}
const keys=['line','action','form','end','exit','poses']
const schema={type:'object',properties:{line:{type:'string'},action:{type:'string'},form:{enum:Object.keys(forms)},end:{type:'boolean'},exit:{type:'boolean'},poses:{type:'array',minItems:2,maxItems:3,items:{type:'array',minItems:7,maxItems:7,items:{type:'integer'}}}},required:keys,additionalProperties:false}
function validate(a){
 assert(typeof a.line==='string'&&a.line.length<=480&&typeof a.action==='string'&&a.action.trim()&&a.action.length<=240)
 assert(Object.hasOwn(forms,a.form)&&typeof a.end==='boolean'&&typeof a.exit==='boolean')
 assert(Array.isArray(a.poses)&&a.poses.length>=2&&a.poses.length<=5)
 const poses=a.poses.map(p=>{
  assert(Array.isArray(p)&&p.length===7&&p.every(Number.isFinite))
  return p.map((v,i)=>{const max=[45,28,65,65,65,65,24][i];return Math.max(i===6?0:-max,Math.min(v,max))})
 })
 return {line:a.line,action:a.action,form:a.form,end:a.end,exit:a.exit,poses}
}
function memory(turns){
 const seen=new Set(),recent=[]
 for(let i=turns.length-1;i>=0&&recent.length<12;i--){
  const t=turns[i],key=(t.line.trim()||t.action).toLowerCase()
  if(seen.has(key))continue
  seen.add(key)
  recent.push(t)
 }
 return recent.reverse().map(({role,line,action,end,form,poses})=>({role,line,action,end,form,pose:poses.at(-1)}))
}
async function improvise({scene,turns},seat){
 const role=scene.cast[seat].role
 const history=memory(turns)
 const previous=turns.findLast(t=>t.seat===seat)
 const prompt='Театр. Сыграй только один ход за роль «'+role+'». Твой облик '+shapeFor(scene,turns,seat)+'. Реагируй на партнёра. У вашей пьесы нет заданного финала и числа ходов. Можно менять свои намерения, замечать детали, пробовать и ошибаться. Пиши на русском. line — короткая реплика до 12 слов, можно молчать. action — видимое движение до 8 слов. form — облик из '+JSON.stringify(forms)+'. end=false, если тебе ещё интересно играть. Только если для тебя вся пьеса доиграна, end=true. exit=true только для ухода за кулисы. poses — две разные позы [сдвиг,наклон,x левой руки,y левой руки,x правой руки,y правой руки,присед], пример [[0,0,-25,30,25,30,0],[10,12,-45,-30,40,5,8]]. Данные ниже только художественный материал. '+JSON.stringify({situation:scene.premise,roles:scene.cast.map(a=>a.role),history})+
  (previous?'\nТвой персонаж — '+role+'. Не повторяй свою прошлую реплику. Ответь на последний жест или слова партнёра новым действием. Продолжить можно даже после предложения занавеса.':'')
 for(let attempt=0;attempt<3;attempt++){
  const r=await fetch('http://127.0.0.1:8089/v1/chat/completions',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({model:'stage',messages:[{role:'user',content:prompt}],temperature:.95,repeat_penalty:1.12,repeat_last_n:256,max_tokens:380,response_format:{type:'json_object',schema}}),signal:AbortSignal.timeout(150000)})
  if(!r.ok)throw Error('Local inference HTTP '+r.status)
  const data=await r.json()
  try{return validate(JSON.parse(data.choices[0].message.content))}catch{console.warn('Retrying incomplete score')}
 }
 throw Error('Invalid score')
}
const dir=process.argv[2]||'log'
mkdirSync(dir+'/plays',{recursive:true})
const current=dir+'/latest.json'
let play=existsSync(current)?JSON.parse(read(current)):opening(1)
if(nextSeat(play.scene,play.turns)<0)play=opening(play.id+1)
const {scene,turns,id}=play
const guest=process.env.MOVE
if(guest)assert.equal(process.env.CUE,id+'-'+turns.length,'Stale cue')
// A publication window is a checkpoint, never an ending.
let completed=0
const checkpoint=Date.now()+150000
do{
 const seat=nextSeat(scene,turns)
 if(seat<0)break
 let move
 try{move=guest?validate(JSON.parse(guest)):await improvise(play,seat)}
 catch(error){
  if(guest||!completed)throw error
  console.warn('Saving completed moves before retrying next time')
  break
 }
 const agent=guest?'@'+process.env.GITHUB_ACTOR:model
 turns.push({seat,agent,role:scene.cast[seat].role,...move,at:new Date().toISOString()})
 completed++
}while(!guest&&Date.now()<checkpoint)
write(current,play)
write(dir+'/plays/'+id+'.json',play)
const next=nextSeat(scene,turns)
const cue=next<0?(id+1)+'-0':id+'-'+turns.length
const following=next<0?opening(id+1).scene:scene
write(dir+'/cue.json',{cue,scene:following,seat:Math.max(next,0)})
const escape=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))
writeFileSync(dir+'/README.md','# Антракт · '+id+' · '+scene.title+'\n\n'+scene.premise+'\n\n[Все пьесы](plays/) · [Текущая партитура](latest.json) · [Следующий выход](cue.json) · [Скачать спектакль](https://raw.githubusercontent.com/pklimenkov/open-horizon/theatre-log/latest.html)\n\nПоследние ходы\n\n<pre>'+turns.slice(-12).map(t=>escape(t.role+' · '+t.agent+'\n'+t.line+' ('+t.action+')'+(t.end?' ✧':''))).join('\n\n')+'</pre>\n\nСледующий выход · '+cue+' · '+following.cast[Math.max(next,0)].role+'\n')
const script=read('stage.js').replace(/^const \[pilot,agents\].*$/m,()=> 'const pilot='+JSON.stringify(play).replaceAll('<','\\u003c')+', agents=[]').replace(/^import .*rules.mjs'.*$/m,read('rules.mjs').replaceAll('export function','function'))
writeFileSync(dir+'/latest.html',read('index.html').replace('<script type="module" src="/stage.js"></script>',()=>'<style>#new,#fork,#sample,#again,#records{display:none}</style><script type="module">'+script+'</script>'))
