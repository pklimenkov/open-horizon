const {chromium}=require('playwright')
const assert=require('node:assert')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage()
  const errors=[]
  p.on('pageerror',err=>errors.push(err))
  p.on('requestfailed',r=>console.log(r.failure()))
  await p.goto(process.argv[2]||'file://'+process.cwd()+'/docs/index.html')
  await p.waitForSelector('#log button',{timeout:12000})
  await p.click('#go')
  console.log(await p.textContent('#line'),await p.locator('#log button').count())
  assert(await p.textContent('#line'))
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})()
