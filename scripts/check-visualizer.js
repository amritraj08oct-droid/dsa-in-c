/* Dependency-free smoke test of visualizer logic and DOM event handlers. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
class Element {
  constructor() {
    this.children=[]; this.dataset={}; this.style={}; this.value='';
    this.classList={add(){},toggle(){}};
  }
  append(...args){this.children.push(...args);}
  replaceChildren(...args){this.children=args;}
  setAttribute(name,value){this[name]=value;}
  click(){if(!this.disabled) this.onclick?.();}
}
const nodes = new Map();
const get = id => {if(!nodes.has(id)) nodes.set(id,new Element());return nodes.get(id);};
get('target').value='6'; get('speed').value='650'; get('nodeValue').value='10';
const html=fs.readFileSync(path.join(__dirname,'../docs/index.html'),'utf8');
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const ctx=vm.createContext({document:{getElementById:get,createElement:()=>new Element()},setInterval,clearInterval});
vm.runInContext(script,ctx);
function finish(){let count=0;while(!get('step').disabled&&count++<200)get('step').click();assert(count<200);}
get('values').value='5,1,4,2,8';get('load').click();finish();
assert.match(get('message').textContent,/1, 2, 4, 5, 8/);
function select(mode){get('tabs').children.find(b=>b.dataset.mode===mode).click();}
select('binary');get('values').value='10,20,30,40,50';get('target').value='40';get('load').click();finish();assert.match(get('message').textContent,/index 3/);
get('target').value='99';get('load').click();finish();assert.match(get('message').textContent,/not found/);
for(const [mode,expected] of [['stack',20],['queue',10],['list',20]]){
  select(mode); get('nodeValue').value='10';get('insert').click();
  get('nodeValue').value='20';get('insert').click();get('remove').click();
  assert.equal(get('message').textContent,'Removed '+expected+'.');
  get('reset').click(); get('remove').click();assert.match(get('message').textContent,/Underflow/);
}
console.log('All five visualizer modes passed logic/interaction smoke tests.');
