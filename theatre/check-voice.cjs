const {chromium}=require('playwright')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  p.setDefaultTimeout(5000)
  await p.addInitScript(()=>{
   let voices=[]
   window.calls=[]
   const synth=new EventTarget()
   synth.getVoices=()=>voices
   synth.speak=u=>calls.push(u.voice.name)
   synth.cancel=()=>calls.push('stop')
   window.ready=()=>{
    voices=['A','B','C'].map((name,i)=>({name,voiceURI:name,lang:'ru_RU',localService:i!==2}))
    synth.dispatchEvent(new Event('voiceschanged'))
   }
   Object.defineProperty(window,'speechSynthesis',{value:synth})
   window.SpeechSynthesisUtterance=class{}
  })
  await p.goto(process.argv[2]||'file://'+process.cwd()+'/docs/index.html')
  await p.waitForSelector('#log button')
  await p.check('#voice')
  await p.click('#go')
  await p.evaluate(()=>ready())
  await p.waitForFunction(()=>calls.includes('A'))
  assert.equal(await p.locator('#voices select').first().locator('option').count(),2)
  await p.uncheck('#voice')
  assert.equal(await p.evaluate(()=>calls.at(-1)),'stop')
  await p.click('#rewind')
  await p.check('#voice')
  await p.locator('#voices select').first().selectOption('B')
  await p.click('#go')
  await p.waitForFunction(()=>calls.includes('B'))
  console.log('Delayed voices, local filter, cancellation and role selection passed')
 }finally{await b.close()}
})()
