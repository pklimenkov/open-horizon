export function bucket(id,capacity,note){
 const container=document.createElement('div')
 container.id='bucket';container.hidden=true;container.className='row'
 container.style='margin:10px 0;padding:10px;background:#efe8d5;border-radius:12px;font-size:14px;gap:6px'
 container.innerHTML='<span id="amount"></span><meter min="0" max="1"></meter><button id="scoopWet">+ Влажный</button><button id="scoopDry">+ Сухой</button><button id="wetWall">Смочить</button><button id="wipe">Протереть</button><button id="empty">Вытряхнуть</button>'
 document.getElementById('tools').after(container)
 const $=n=>container.querySelector('#'+n)
 let state={wet:0,dry:0,sticky:false},active=false
 try{const b=JSON.parse(localStorage.getItem(id));if(b&&[b.wet,b.dry].every(n=>Number.isSafeInteger(n)&&n>=0))state=b}catch{}
 function show(){
  if(!active)return
  const n=state.wet+state.dry,max=capacity()
  $('amount').textContent='Ведёрко · '+Math.round(100*n/max)+'% · '+(state.sticky?'мокрые стенки':'сухие стенки')
  $('amount').title='Влажный '+state.wet+', сухой '+state.dry+', вместимость '+max
  container.querySelector('meter').value=n/max
  $('scoopWet').disabled=$('scoopDry').disabled=n>=max
  $('wipe').disabled=!state.sticky
  $('wetWall').disabled=state.sticky
  $('empty').disabled=!n
  try{localStorage.setItem(id,JSON.stringify(state))}catch{}
 }
 for(const [name,type] of [['scoopWet','wet'],['scoopDry','dry']])$(name).onclick=()=>{
  const max=capacity()
  state[type]+=Math.min(Math.ceil(max/4),max-state.wet-state.dry)
  show();note('Поставьте форму на песок. Заполнение и влажность стенок влияют на результат.')
 }
 $('wetWall').onclick=()=>{state.sticky=true;show()}
 $('wipe').onclick=()=>{state.sticky=false;show();note('Стенки вытерты. Прилипшие песчинки остались внутри.')}
 $('empty').onclick=()=>{state.dry=state.wet=0;show();note('Песок вернулся в запас. Влажность стенок сохранилась.')}
 return {
  select(on){active=on;container.hidden=!on;if(on){show();note('Четыре порции наполняют ведёрко. Можно перевернуть его и раньше.')}},show,
  read(){return {...state}},
  restore(s){state={...s};show();try{localStorage.setItem(id,JSON.stringify(state))}catch{}},
  ready(){if(state.wet+state.dry)return true;note('Ведёрко пустое. Добавьте песок.');return false},
  result(s){
   if(!s)return
   const {wet,dry,sticky,placed,stuck}=s
   state={wet,dry,sticky};show()
   note('На берегу '+placed+' песчинок. Прилипло '+stuck+'. Осталось в ведёрке '+(wet+dry)+'.'+(sticky?' Стенки можно протереть.':''))
  }
 }
}
