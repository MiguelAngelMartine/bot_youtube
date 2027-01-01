// Graba un lienzo animado con código (window.dibuja(t)). node graba_lienzo.mjs <carpeta> hoja t1,t2,… | video <fin> <salida.mp4> [trozos]
import puppeteer from 'puppeteer-core';import path from 'path';import fs from 'fs';import {spawn} from 'child_process';
const [dir,modo,a,sal,n='3']=process.argv.slice(2),FF='/home/miguel/animacion/bin/ffmpeg';
const b=await puppeteer.launch({executablePath:process.env.HF_CHROME,headless:'shell',args:['--no-sandbox','--allow-file-access-from-files','--force-color-profile=srgb']});
const abre=async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error('ERROR',e.message);process.exit(1)});await p.goto('file://'+path.resolve(dir,'index.html'));await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));await document.fonts.ready});return p};
const foto=(p,t)=>p.evaluate(t=>{dibuja(t);return document.getElementById('c').toDataURL('image/jpeg',.95).slice(23)},t);
if(modo==='hoja'){const p=await abre();fs.mkdirSync(path.join(dir,'hoja'),{recursive:true});for(const t of a.split(','))fs.writeFileSync(path.join(dir,'hoja',`${(+t).toFixed(2).padStart(5,'0')}.jpg`),Buffer.from(await foto(p,+t).catch(e=>{console.error(String(e.stack).slice(0,500));process.exit(1)}),'base64'))}
else{const N=Math.round(+a*30),k=+n,T=[];await Promise.all([...Array(k).keys()].map(async j=>{const p=await abre(),f=`${sal}.${j}.mp4`;T.push([j,f]);const x=spawn(FF,['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','16','-threads','1','-pix_fmt','yuv420p',f],{stdio:['pipe','inherit','inherit']});
  for(let i=Math.floor(N*j/k);i<Math.floor(N*(j+1)/k);i++)if(!x.stdin.write(Buffer.from(await foto(p,i/30),'base64')))await new Promise(r=>x.stdin.once('drain',r));x.stdin.end();await new Promise(r=>x.on('close',r))}));
 T.sort((p,q)=>p[0]-q[0]);fs.writeFileSync(sal+'.txt',T.map(q=>`file '${path.resolve(q[1])}'\n`).join(''));const x=spawn(FF,['-y','-loglevel','error','-f','concat','-safe','0','-i',sal+'.txt','-c','copy',sal],{stdio:'inherit'});await new Promise(r=>x.on('close',r));T.forEach(q=>fs.unlinkSync(q[1]));fs.unlinkSync(sal+'.txt')}
await b.close();
