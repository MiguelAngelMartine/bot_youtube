// Abre el montaje en Chrome, recoge lo que hace (window.__info) y mide cada texto en pantalla. Uso: node mira.mjs <carpeta> <salida> t1,t2,...|auto
import puppeteer from 'puppeteer-core';import fs from 'fs';import path from 'path';import {globSync} from 'fs';
const [dir,out,ts]=process.argv.slice(2);const exe=process.env.HF_CHROME;fs.mkdirSync(out,{recursive:true});
const b=await puppeteer.launch({executablePath:exe,headless:'shell',args:['--no-sandbox','--allow-file-access-from-files','--force-color-profile=srgb','--disable-lcd-text']});
const p=await b.newPage();await p.setViewport({width:1080,height:1920,deviceScaleFactor:1});const err=[];
p.on('pageerror',e=>err.push(String(e.message||e).slice(0,300)));p.on('requestfailed',r=>err.push('no carga '+path.basename(r.url())));
await p.setRequestInterception(true);p.on('request',r=>r.url().startsWith('file:')||r.url().startsWith('data:')?r.continue():r.abort());
await p.goto('file://'+path.resolve(dir,'index.html'),{waitUntil:'load',timeout:90000});await p.evaluate(()=>document.fonts.ready);
const info=await p.evaluate(()=>window.__info||null);const fallos=[];
if(info&&!info.errores.length&&!err.length){
 let T=ts==='auto'?info.planos.flatMap(q=>{const d=q.t1-q.t0;return[q.t0+Math.min(.45,d/4),q.t0+d*.55,q.t1-.08]}):ts.split(',').map(Number);if(ts==='auto')T[0]=0;let k=0;
 for(const t of T){const r=await p.evaluate(t=>{const tl=window.__timelines.main;tl.time(t,false);
   const vis=e=>{let o=1;for(let x=e;x&&x!==document.body;x=x.parentElement){const s=getComputedStyle(x);if(s.visibility==='hidden'||s.display==='none')return 0;o*=+s.opacity}return o};
   const pl=[...document.querySelectorAll('.esc')].filter(e=>vis(e)>.6).at(-1),R=[],c=x=>{const r=document.createRange();r.selectNodeContents(x);const q=(x.dataset.r==='titulo'||x.dataset.r==='sub'||x.dataset.r==='cifra')?r.getBoundingClientRect():x.getBoundingClientRect();return{x0:q.left,y0:q.top,x1:q.right,y1:q.bottom}};
   if(!pl)return{R:[],plano:0};document.querySelectorAll('#sub [data-r]').forEach(x=>{if(vis(x)>.5)R.push({r:'sub',txt:x.textContent.trim().slice(0,40),...c(x)})});
   pl.querySelectorAll('[data-r]').forEach(x=>{if(vis(x)>.5)R.push({r:x.dataset.r,txt:x.textContent.trim().slice(0,40),...c(x)})});
   pl.querySelectorAll('[data-figura]').forEach(x=>{const c=x.getBoundingClientRect(),mx=c.width*(+x.dataset.mx||0),q={left:c.left+mx,right:c.right-mx,top:c.top+c.height*(+x.dataset.my||0),bottom:c.bottom};R.push({r:'figura',txt:x.dataset.figura,src:x.getAttribute('src'),x0:q.left,y0:q.top,x1:q.right,y1:q.bottom});if(x.dataset.cara){const k=x.dataset.cara.split(',').map(Number);R.push({r:'cara',txt:x.dataset.figura,x0:c.left+c.width*k[0],y0:c.top+c.height*k[1],x1:c.left+c.width*k[2],y1:c.top+c.height*k[3]})}});return{R,plano:pl.id}},t);
  const s=r.R.find(x=>x.r==='sub'),corta=(a,b,m=6)=>Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0)>m&&Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0)>m,di=(x,q)=>fallos.push(`${r.plano} s ${t.toFixed(1)}: ${q} (${x.r} «${x.txt}»)`);
  r.R.forEach(x=>{if(['titulo','rotulo','sello','cita','cifra','cartel','sub'].includes(x.r)&&(x.x0<-4||x.x1>1084||x.y0<-4))di(x,'se sale de la pantalla');
   if(s&&x.r==='cara'&&corta(x,s,24))di(x,'el subtítulo pisa la cara: súbela o hazla más pequeña');
   if(s&&['titulo','rotulo','sello','cita','cifra'].includes(x.r)&&corta(x,s))di(x,'tapa el subtítulo');if(['titulo','rotulo','cita'].includes(x.r)&&x.y0<140)di(x,'pisa la cabecera del canal');
   if(['titulo','rotulo','sello','cita'].includes(x.r))r.R.forEach(y=>{if(y!==x&&['titulo','rotulo','cita','sello'].includes(y.r)&&x.txt<y.txt&&corta(x,y,14))di(x,`choca con ${y.r} «${y.txt}»`)})});
  const f=`${out}/f${String(k++).padStart(2,'0')}_${r.plano}_${t.toFixed(2)}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:82});r.R.filter(x=>x.r==='figura').forEach(x=>{});info.muestras=(info.muestras||[]).concat([{t:+t.toFixed(2),plano:r.plano,f,R:r.R.map(x=>({...x,x0:Math.round(x.x0),x1:Math.round(x.x1),y0:Math.round(x.y0),y1:Math.round(x.y1)}))}])}}
await b.close();fs.writeFileSync(`${out}/info.json`,JSON.stringify({info,errores:[...(info?info.errores:['no arranca']),...err],fallos:[...new Set(fallos)]}));
