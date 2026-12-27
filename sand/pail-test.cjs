const {chromium}=require('playwright')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch({args:['--enable-unsafe-swiftshader']})
 try{
  for(const name of ['','volume.html']){
   const p=await b.newPage({viewport:{width:1200,height:840}})
   p.setDefaultTimeout(9000)
   const errors=[]
   p.on('pageerror',err=>errors.push(err))
   await p.goto((process.argv[2]||'http://127.0.0.1:4399/sand/')+name)
   await p.click('#flat')
   await p.getByText('Куличик',{exact:true}).click()
   assert.match(await p.textContent('#amount'),/0%/)
   for(let j=0;j<4;j++)await p.click('#scoopWet')
   assert.match(await p.textContent('#amount'),/100%/)
   await p.click('#wetWall')
   const c=await p.locator('canvas').boundingBox()
   await p.mouse.click(c.x+c.width*.5,c.y+c.height*(name?.55:.81))
   assert.match(await p.textContent('#note'),/Прилипло [1-9]/)
   await p.click('#empty')
   assert.match(await p.textContent('#amount'),/мокрые/)
   await p.click('#wipe')
   assert.match(await p.textContent('#amount'),/сухие/)
   await p.click('#undo')
   assert.match(await p.textContent('#amount'),/100% · мокрые/)
   await p.click('#wipe')
   await p.mouse.click(c.x+c.width*.5,c.y+c.height*(name?.55:.81))
   assert.match(await p.textContent('#note'),/Прилипло 0/)
   assert.deepEqual(errors,[])
   console.log(name||'2D','passed')
  }
 }finally{await b.close()}
})()
