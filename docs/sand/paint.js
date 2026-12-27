import {W,H,molds} from './world.mjs'
const sky=document.createElement('canvas')
sky.width=640;sky.height=288
let g=sky.getContext('2d')
function box(x,y,w,h,c){g.fillStyle=c;g.fillRect(Math.floor(x),Math.floor(y),w,h)}
function disc(x,y,r,c){for(let j=-r;j<=r;j++){const d=Math.round(Math.sqrt(r*r-j*j));box(x-d,y+j,2*d+1,1,c)}}
function hash(n){return Math.abs(Math.sin(n*134.189)*43758.5453)%1}
const grad=g.createLinearGradient(0,0,0,210)
grad.addColorStop(0,'#66c4e3');grad.addColorStop(.7,'#ffecbc');grad.addColorStop(1,'#ffcc89')
g.fillStyle=grad;g.fillRect(0,0,640,288)
disc(494,76,45,'#fff5b343');disc(494,76,36,'#fff4ad66');disc(494,76,29,'#fff9ce')
for(const [x,y,z] of [[30,48,1],[190,26,.55],[373,61,.64],[545,37,.9],[-30,91,.58]]){
 for(const [a,b,r] of [[22,4,9],[41,-2,15],[61,-9,21],[84,0,13],[104,6,6]]){
  disc(x+a*z,y+b*z,Math.round(r*z),'#fff9df')
 }
 box(x,y+7*z,Math.round(124*z),4,'#fff9df')
 box(x+20*z,y+11*z,Math.round(71*z),3,'#f8e6c6')
}
for(let x=0;x<640;x++){
 const h=Math.round(Math.max(0,13*Math.sin(.024*x)+6*Math.cos(.049*x)+3*Math.sin(.11*x)))
 box(x,150-h,1,h+1,'#8fbeba')
}
for(let y=150;y<275;y++)box(0,y,640,1,y<158?'#479da9':y<180?'#3eaabd':y<203?'#52c3c4':y<218?'#83d6ca':'#c3eee0')
for(let i=1;i<290;i++){
 const x=hash(i)*640,y=150+hash(i+811)*82
 box(x,y,Math.round(3+hash(i+12)*17),1,y<162?'#b4e2d9':'#d5fff381')
}
for(let i=1;i<70;i++)box(490+(hash(i)-.5)*(20+i*1.6),151+i,Math.floor(hash(2*i)*24)+2,1,'#fff7b4af')
for(let x=0;x<126;x++)box(x,159-Math.round(10*Math.sin(x/35)+hash(x)*4),1,14,'#438783')
for(let j=0;j<52;j++){
 const h=7+Math.floor(j/13)
 box(69-h,96+j,2*h,1,j>16&&j<29?'#e65d43':'#fff4cd')
 box(69+h-4,96+j,4,1,'#72566b45')
}
box(57,95,24,4,'#304856');box(62,83,14,12,'#364552');box(65,85,8,9,'#ffde82')
for(let j=0;j<9;j++)box(68-j,74+j,j*2+2,1,'#cf453c')
box(68,69,2,7,'#374653')
for(const [x,y] of [[177,67],[201,55],[220,66],[411,96]]){
 for(let j=0;j<3;j++){box(x+j*3,y+j,4,1,'#3b5f66');box(x+14-j*3,y+j,4,1,'#3b5f66')}
}
for(let x=0;x<640;x++)box(x,227+Math.floor(4*Math.sin(x/26)),1,40,'#fff6d8')
export function paint(ctx,w,hover,frame,weather){
 g=ctx;g.drawImage(sky,0,0)
 const c=w.cells
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const k=y*W+x,t=c[k]
  if(!t)continue
  const wet=t===2,top=c[k-W]!==t,left=c[k-1]!==t,right=c[k+1]!==t
  const f=hash(k)
  const color=t===4?'#753b26':t===5?'#439349':t===3?(top?'#d8fbff':f<.1?'#55b6ed':'#308fda'):top?(wet?'#ffcf80':'#fff0b0'):left?'#ffd789':right?'#964b30':wet?(f<.12?'#b46737':f<.5?'#cd8144':'#dc9550'):(f<.10?'#d69d56':f<.45?'#ffc972':'#f5b961')
  box(x*2,y*2,2,2,color)
  if(t===3&&top&&((x+frame)%17)<4)box(x*2,y*2+1,2,1,'#fff')
  if(t!==3&&f>.92)box(x*2,y*2,1,1,'#ffe5a0')
 }
 if(weather){
  const hard=weather==='storm'
  box(0,0,640,288,hard?'#19374c60':'#34496626')
  for(let i=0;i<(hard?220:70);i++){
   const x=(hash(i)*640+640-frame%640+640)%640,y=(hash(i+92)*288+frame*6)%288
   box(x,y,1,hard?9:5,'#e1faffaf')
  }
 }
 if(hover){
  const mold=molds.includes(hover.tool)
  g.globalAlpha=.48
  w.mask(hover,(_,x,y)=>box(x*2,y*2,2,2,mold?'#ffef9a':'white'))
  g.globalAlpha=1
  if(!mold){
   g.beginPath();g.arc(hover.x*2+1,hover.y*2+1,hover.r*2,0,Math.PI*2);g.strokeStyle='#184552';g.stroke()
  }
 }
}
