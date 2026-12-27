const {chromium}=require('playwright')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch({args:['--enable-unsafe-swiftshader']})
 try{
  const p=await b.newPage({viewport:{width:1200,height:840}})
  p.setDefaultTimeout(9000)
  const errors=[]
  p.on('pageerror',err=>{errors.push(err);console.log(String(err))})
  await p.goto(process.argv[2]||'http://127.0.0.1:4399/sand/volume.html')
  await p.waitForSelector('#tools button')
  await p.waitForTimeout(600)
  await p.screenshot({path:'/tmp/island.png'})
  await p.click('#rotate');await p.mouse.move(580,310);await p.mouse.down();await p.mouse.move(750,420);await p.mouse.up()
  await p.click('#home');await p.click('#build')
  const download=async()=>{
   const got=p.waitForEvent('download');await p.click('#export')
   return require('fs').readFileSync(await (await got).path())
  }
  const orig=await download()
  assert.equal(orig.readUInt32LE(80)*50+84,orig.length)
  await p.getByText('Лопатка',{exact:true}).click()
  await p.mouse.click(600,265);await p.waitForTimeout(550)
  const after=await download()
  assert(!after.equals(orig))
  await p.click('#undo');assert((await download()).equals(orig))
  await p.setViewportSize({width:375,height:760})
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  if(process.argv[2]){
   await p.click('#agents');await p.waitForSelector('#photos option',{state:'attached'})
   console.log(await p.textContent('#note'))
   await p.click('#album form button');await p.waitForFunction(()=>document.querySelector('#note').textContent.startsWith('№ 1 ·'))
   await p.click('#before');await p.click('#fork')
  }
  assert.deepEqual(errors,[])
  console.log('Volume passed')
 }finally{await b.close()}
})()
