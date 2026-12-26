// Run with node test-weekend.cjs. No browser, network or dependencies required.
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm')
const html=fs.readFileSync('index.html','utf8')
const src=html.split('<script>')[1].split('</script>')[0].replace(/loadWeekend\(\)\s*$/,'')
class Element {
 constructor(){this.children=[]}
 append(x){this.children.push(x)}
 replaceChildren(){this.children=[]}
 setAttribute(){}
 showModal(){this.open=true}
 close(){this.open=false}
}
const dom={},document={addEventListener(){},getElementById:id=>dom[id]??=new Element(),createElement:()=>new Element()}
class FixedDate extends Date {constructor(...args){super(...(args.length?args:['2026-12-26T17:00:00Z']))}}
vm.runInNewContext(src+`
assert.equal(view,'Weekend')
assert.equal($('cards').children.length,10)
assert(seed.events.every(valid))
assert.equal(saturday,'2026-12-26')
assert.equal(sunday,'2026-12-27')
assert(!valid({...seed.events[0],url:'javascript:bad'}))
assert(!upcoming(seed.events[0],'18:00'))
pref.budget='Free';render();assert.equal($('cards').children.length,3)
pref.range='Eastside';render();assert.equal($('cards').children.length,0)
pref.budget='Any price';pref.hours='Before noon';render()
assert.equal($('cards').children.length,1)
$('cards').children[0].children.at(-1).children[0].onclick()
$('editor').onsubmit({preventDefault(){}})
assert.equal(plans[0].time,'11:30')
assert.equal(plans[0].day,sunday)
rain[saturday]=90
assert.equal(diverse([seed.events[1],seed.events[0]])[0].setting,'Indoor')
for(view of ['Events','Explore','Dates','Classes','Today','My plans']){render();assert($('cards').children.length)}
`,{document,localStorage:{},Date:FixedDate,assert})
console.log('Weekend planner checks passed')
