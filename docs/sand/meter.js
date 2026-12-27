const status=document.createElement('small')
status.title='Максимальное отношение давления к прочности опоры. В игровых единицах.'
status.style='padding:5px 9px;border-radius:8px;background:#fffcf4'
document.querySelector('.foot').prepend(status)
let expires=0,previous
export function report(world){
 const info=world.stats||world.loads.measure((world.c||world.cells).slice())
 if(previous!==world){previous=world;expires=0}
 if(info.failed)expires=performance.now()+2400
 const failed=performance.now()<expires
 status.style.color=failed?'#ac3b27':'#17635f'
 status.textContent=(failed?'Перегрузка · ':'')+'Нагрузка '+Math.round(100*info.peak)+'%'
}
