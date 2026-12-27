export function archive(panel,prefix,show){
 const form=document.createElement('form')
 form.className='row'
 form.innerHTML='<label>Кадр № <input type="number" required min="1" value="1" style="width:76px"></label><button>Открыть</button><small role="status"></small>'
 panel.append(form)
 const [number,button]=form.elements
 const message=form.querySelector('small')
 form.onsubmit=async e=>{
  e.preventDefault()
  const n=number.valueAsNumber
  if(!Number.isSafeInteger(n)||n<1)return
  button.disabled=true;message.textContent='Читаем архив…'
  try{
   const url='https://raw.githubusercontent.com/pklimenkov/open-horizon/sand-log/photos/'+prefix+n+'.json.gz'
   const r=await fetch(url)
   if(!r.ok)throw Error()
   const bytes=new Uint8Array(await r.arrayBuffer())
   const body=new Blob([bytes])
   const json=bytes[0]===31?await new Response(body.stream().pipeThrough(new DecompressionStream('gzip'))).json():JSON.parse(await body.text())
   if(json.number!==n)throw Error()
   if(!panel.hidden)show(json)
   message.textContent=''
  }catch{message.textContent='Не удалось открыть этот кадр.'}
  finally{button.disabled=false}
 }
}
