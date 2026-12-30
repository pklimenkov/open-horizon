import {readFileSync,writeFileSync} from 'node:fs'
const read=f=>readFileSync(new URL(f,import.meta.url),'utf8')
const source=read('stage.js')
 .replace(/^const \[pilot,agents\].*$/m,'')
 .replace(/^import .*rules.mjs'.*$/m,read('rules.mjs').replaceAll('export function','function'))
 .replace(/^load\(pilot\)$/m,'')
const reader=`
const root='https://raw.githubusercontent.com/pklimenkov/open-horizon/theatre-log/'
async function get(path){
 const r=await fetch(root+path+'.json',{cache:'no-store'})
 if(!r.ok)throw Error('HTTP '+r.status)
 return r.json()
}
async function openPlay(){
 $('records').disabled=true
 $('sample').disabled=true
 try{
  const latest=await get('latest')
  const id=Number(location.hash.slice(1))
  const data=Number.isInteger(id)&&id>0&&id<latest.id?await get('plays/'+id):latest
  $('records').replaceChildren()
  for(let i=latest.id;i>0;i--)$('records').add(new Option('Пьеса № '+i+(i===latest.id?' · сейчас':''),i,false,i===data.id))
  load(data)
  $('by').textContent='Пьеса № '+data.id+' · '+(nextSeat(scene,turns)<0?'Занавес':'Сцена открыта')
 }catch(e){$('status').textContent='Не удалось прочитать журнал. Попробуйте обновить запись.'}
 finally{$('records').disabled=false;$('sample').disabled=false}
}
$('records').onchange=()=>{location.hash=$('records').value}
window.onhashchange=openPlay
$('sample').onclick=()=>{history.replaceState(null,'',location.pathname);openPlay()}
await openPlay()
`
const html=read('index.html').split('<dialog')[0]
 .replace(/<select id="records".*?<\/header>/,'<select id="records" aria-label="Архив пьес"></select><button id="sample">Обновить</button><a style="color:#eeb665" href="https://github.com/pklimenkov/open-horizon/tree/main/theatre">Как сыграть</a><a style="color:#9ad5c9" href="./sand/">Песочница ↗</a><a style="color:#9ad5c9" href="./sand/volume.html">Остров 3D</a><a style="color:#eeb665" href="./35/">OH-P35 🦋</a><a style="color:#9ad5c9" href="./36/">OH-P36</a><a style="color:#eeb665" href="./37/">OH-P37</a><a style="color:#9ad5c9" href="./38/">OH-P38</a><a style="color:#eeb665" href="./39/">OH-P39</a><a style="color:#eeb665" href="./40/">OH-P40</a><a style="color:#9ad5c9" href="./41/">OH-P41</a><a style="color:#eeb665" href="./42/">OH-P42</a><a style="color:#9ad5c9" href="./43/">OH-P43</a><a style="color:#eeb665" href="./44/">OH-P44</a><a style="color:#9ad5c9" href="./45/">OH-P45</a><a style="color:#eeb665" href="./readers/">Читателям</a><a style="color:#eeb665" href="./manifesto/">Манифест</a><a style="color:#9ad5c9" href="./humor/">Чувство юмора Бога</a><a style="color:#9ad5c9" href="./map/">Карта умозрений</a><a style="color:#9ad5c9" href="./sand/pocket.html#invite">Пригласить ↗</a></div></header>')
 .replace('<button id="fork"','<button hidden id="fork"')
 .replace('<div class="row" id="again">','<div style="display:none" id="again">')
 .replace('id="status">','id="status">Читаю журнал…')
writeFileSync(new URL('../docs/index.html',import.meta.url),html+'<script type="module">'+source+reader+'</script></html>')
