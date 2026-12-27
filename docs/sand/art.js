const sand='#ffbf59',clay='#d88542',red='#f37752',blue='#4daee8'
const path=(d,c)=>'<path d="'+d+'" fill="'+c+'"/>'
const dot=(x,y,r,c)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>'
const pile=c=>path('M2 28Q5 25 9 23L15 14Q20 9 23 14L30 23L36 28Z',c)+dot(19,20,1,'#fff')+dot(25,24,1,'#fff')
const icons={
 spire:path('M4 31L19 2L34 31Z',clay)+path('M19 3V31H34Z','#ad6330'),
 wall:path('M2 30V8H9V13H16V8H23V13H30V8H36V30Z',clay)+path('M3 19H35M3 25H35M11 19V25M26 19V25M19 25V30','none'),
 twig:path('M5 30L15 17L11 7L16 6L19 13L29 3L33 6L23 17L34 16L33 20L20 21L9 33Z','#ac6439'),
 leaf:path('M5 30Q-3 10 34 3Q36 34 5 30Z','#81bf59')+path('M3 33L26 12','none'),
 dry:pile(sand)+dot(13,8,1.7,sand)+dot(20,4,1.5,sand)+dot(24,8,1,sand),
 wet:pile(clay)+path('M29 2Q20 14 29 15Q37 14 29 2Z',blue),
 water:path('M19 2Q15 9 10 15C0 33 37 37 29 16Z',blue)+path('M12 19Q11 24 16 25','none'),
 dig:path('M13 21L27 5L30 8L16 24Z',sand)+path('M10 15L22 25Q16 34 5 31Q3 21 10 15Z',red)+path('M23 7L28 2L35 8L30 14Z',red),
 break:path('M22 10L7 29L12 33L26 14Z',sand)+path('M13 9L20 2L36 16L29 24Z','#92aec4'),
 sun:dot(19,17,9,sand)+Array.from({length:8},(_,i)=>dot(19+14*Math.cos(i*.785),17+14*Math.sin(i*.785),1.6,'#ff9b35')).join(''),
 tower:path('M8 31L10 15L7 14V4H13V9H17V4H22V9H26V4H32V14L29 15L31 31Z',clay)+path('M17 16H22V23H17Z','#754026'),
 arch:path('M3 30V8H35V30H26V22A7 7 0 0 0 12 22V30Z',clay),
 star:path('M19 2L24 12L36 14L27 22L29 33L19 27L8 33L11 21L2 14L14 12Z',sand),
 dome:path('M3 30V25H6L10 8H28L32 25H35V30Z',clay)+path('M11 8H27L25 12H13Z',sand)
}
export const icon=t=>'<svg aria-hidden="true" viewBox="0 0 38 36" stroke="#674231" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round">'+icons[t]+'</svg>'
