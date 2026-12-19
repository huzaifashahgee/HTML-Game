const fs=require('fs'),vm=require('vm'),assert=require('assert');
const handlers={},els={};const local={};
function el(id){return els[id]??=( {hidden:false,textContent:'',innerHTML:'',classList:{add(){},remove(){}},style:{},addEventListener(n,f){(handlers[id]??={})[n]=f},setAttribute(){},focus(){},getBoundingClientRect(){return {width:960,height:540,left:0,top:0}},setPointerCapture(){}})}
const gradient={addColorStop(){}};const ctx=new Proxy({setTransform(){},createLinearGradient(){return gradient},createRadialGradient(){return gradient},beginPath(){},arc(){},fill(){},stroke(){},fillRect(){},moveTo(){},lineTo(){},quadraticCurveTo(){},bezierCurveTo(){},closePath(){},ellipse(){},save(){},restore(){},translate(){},rotate(){},roundRect(){},strokeRect(){},fillText(){}},{set(o,k,v){o[k]=v;return true}});
const canvas=el('game');canvas.getContext=()=>ctx;canvas.width=960;canvas.height=540;const document={hidden:false,getElementById:el,addEventListener(n,f){(handlers.document??={})[n]=f}};let raf,now=0;
const window={devicePixelRatio:1,addEventListener(n,f){(handlers.window??={})[n]=f},TidelightPlatform:{gameplayStart(){},gameplayStop(){}}};
const sb={window,document,localStorage:{getItem:k=>local[k]??null,setItem:(k,v)=>local[k]=String(v)},performance:{now:()=>now},requestAnimationFrame:f=>raf=f,ResizeObserver:class{observe(){}},setTimeout,clearTimeout,Math,Date,console};sb.window.window=sb.window;sb.AudioContext=undefined;sb.window.AudioContext=undefined;sb.window.webkitAudioContext=undefined;
vm.runInNewContext(fs.readFileSync(require('path').join(__dirname,'..','JavaScript','game.js'),'utf8'),sb,{filename:'game.js'});
handlers.mainBtn.click();assert.equal(els.hud.hidden,false,'start should enter gameplay');
const keydown=handlers['window']?.keydown; // keyboard listener captured by fake window below only if attached
// Drive enough frames to exercise spawns/physics and run completion.
for(let i=0;i<2400;i++){now+=40;raf(now)}
assert.equal(els.hud.hidden,true,'95 second run should reach result state');assert.ok(local['tidelight-best']!==undefined,'best score saved at run end');
assert.ok(els.panelTitle.textContent.includes('current')||els.panelTitle.textContent.includes('fades'),'result screen shown');
console.log('Runtime smoke passed: launch, 95s update/render loop, result state, best-score save; exceptions: none');
