// A new beat of play reopens the question for the entire cast.
export function votes(scene,turns){
 const yes=new Set()
 for(const t of turns.slice(-scene.cast.length).reverse()){
  if(t.end!==true)break
  yes.add(t.seat)
 }
 return yes
}
export function nextSeat(scene,turns){
 if(votes(scene,turns).size===scene.cast.length)return -1
 return turns.length%scene.cast.length
}
export const forms={person:'Человек',cat:'Кот',lamp:'Фонарь',chair:'Стул',tree:'Дерево',prop:'Предмет'}
export function shape(value){
 return Object.hasOwn(forms,value)?value:'person'
}
export function shapeFor(scene,turns,seat){
 return shape(turns.findLast(t=>t.seat===seat&&t.form)?.form??scene.cast[seat].form)
}
