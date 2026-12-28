import fs from 'node:fs';import vm from 'node:vm';import assert from 'node:assert/strict';
const html=fs.readFileSync(new URL('./index.html',import.meta.url),'utf8'), scripts=[...html.matchAll(/<script(?: id="core")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
class El{constructor(){this.children=[];this.style={};this.attrs={};this.hidden=false;this.classList={toggle:()=>{}};}append(b){this.children.push(b)}addEventListener(e,f){this['on'+e]=f}setAttribute(k,v){this.attrs[k]=v}getContext(){return new Proxy({},{get:()=>()=>{},set:()=>true})}getBoundingClientRect(){return{width:700,height:380}}}
const els=new Map();const doc={getElementById:id=>{if(!els.has(id))els.set(id,new El());return els.get(id)},createElement:()=>new El()};
let intervalCallback=null;const env=vm.createContext({document:doc,window:{devicePixelRatio:1},ResizeObserver:class{observe(){}},setInterval:(cb)=>{intervalCallback=cb;return 1},clearInterval:()=>{intervalCallback=null}});
scripts.forEach(s=>vm.runInContext(s,env));
let e=id=>doc.getElementById(id);
assert.equal(e('scenes').children.length,7);
for (let i=0;i<7;i++){e('scenes').children[i].onclick();assert.equal(e('temp').hidden,![0,1,2,6].includes(i));assert.equal(e('scenes').children[i].attrs['aria-pressed'],'true');}
e('scenes').children[2].onclick();e('fahrenheit').onclick();assert.equal(e('reading').textContent,'32°F');e('celsius').onclick();
e('reset').onclick();assert.equal(e('reading').textContent,'8°C');e('play').onclick();intervalCallback();assert.equal(e('location').textContent,'Tacoma');e('play').onclick();assert.equal(intervalCallback,null);
console.log('Simulated DOM interaction smoke test passed: all scenes, visibility, units, reset, playback.');
