import json
from pathlib import Path
w=Path(__file__).parent/"hf_1";F=Path(__file__).parents[2]/"2026-12-28-marruecos-futbol/shorts/arma.py"
# ayudas comunes (pt, bandera, motas, estalla): las mismas del Short de Marruecos de Grada 47
comun=F.read_text(encoding="utf-8").split("musica('ironica');\n")[1].split("// 1. Las dos banderas")[0]
N="candado ensalada muelle mercado teatro laboratorio aduana municion raf".split()
J={"decorados":{**{a:"t_"+a for a in N},"puerta":"t_puerta2","museo":"t_museo_vacio"},
 "luz":{"teatro":{"lado":1,"tinte":[.95,.97,1],"fuerza":.22,"sombra":.34,"filo":.6,"brillo":.95},"museo":{"lado":1,"tinte":[1,.86,.7],"fuerza":.12,"filo":.1},"puerta":{"lado":1,"tinte":[1,.95,.85],"fuerza":.12,"filo":.1},"raf":{"lado":1,"tinte":[1,.95,.85],"fuerza":.12,"filo":.1}},
 "objetos":{"bm":"bandera_marruecos","be":"bandera_espana","caja":"caja_tomates","tomate":"tomate_rojo","pan":"rebanada_pan"},
 "figuras":{"pres":"presentador:aplauso_ironico"}}
(w/"imagenes.json").write_text(json.dumps(J,ensure_ascii=False,indent=1),encoding="utf-8")
(w/"planos.js").write_text("musica('ironica');\n"+comun+r'''
// 1. La caja encadenada con su bandera
const Q1={esc:1.12,y:-110};
plano('Marruecos se guarda',{fondo:'candado',velo:0,zoom:[0,120],enc:Q1},(e,T)=>{const c=pt(.64,.50,Q1);bandera(e,'bm',{x:c.x-130,y:c.y-400,z:-290,w:430,palo:420,gr:12,fase:.8});
 motas(e,70,{polvo:1,v:-45,r:12,a:.65,col:['#ffd38a','#ffe9c2']});titulo(e,'SE LOS <em>QUEDA</em>',{tam:215});son('impact-medium-hard',.08,.35)});
// 2. La ensalada arreglada, con su banderita
const Q2={esc:1.22,x:50,y:-285};
plano('acaba de arreglar',{fondo:'ensalada',velo:0,zoom:[0,150],enc:Q2},(e,T)=>{const c=pt(.44,.625,Q2),t=T('arreglar')+.1,g=bandera(e,'be',{x:c.x,y:c.y-330,z:-280,w:300,palo:350,gr:9,vuelo:16,fase:1});
 tl.fromTo(g,{y:c.y-1500},{y:c.y-330,duration:.36,ease:'power2.in'},t-.3).to(g,{rotationZ:-4,duration:.1},t+.06).to(g,{rotationZ:0,duration:.6,ease:'elastic.out(1,.35)'},t+.16);son('tone-ding-high',t+.05,.35);
 motas(e,40,{polvo:1,v:-35,r:10,a:.6,col:['#fff6d8']})});
// 3. El muelle parado: una señal por producto
const Q3={esc:1.16,x:-10,y:-225};
plano('frenado la',{fondo:'muelle',velo:0,zoom:[0,130],enc:Q3},(e,T)=>{lluvia(e,{n:80,fuerza:.35});const l=pt(.51,.25,Q3);titila(e,l.x,l.y,300,'200,225,255',.45);
 [[.23,.64,'tomates',300],[.575,.62,'cebollas',250],[.80,.60,'patatas',215]].forEach(([a,b,p,h])=>{const q=pt(a,b,Q3),g=grupo(e,{x:q.x,y:q.y,z:-250}),t=T(p)+.12;E(`<svg viewBox="0 0 200 200" width="${h}" height="${h}" style="position:absolute;left:${-h/2}px;top:${-h/2}px;overflow:visible;filter:drop-shadow(0 14px 12px rgba(0,0,0,.6))"><circle cx="100" cy="100" r="97" fill="#fff"/><circle cx="100" cy="100" r="90" fill="#d5162c"/><path d="M62 62L138 138M138 62L62 138" stroke="#fff" stroke-width="26" stroke-linecap="round"/></svg>`,g);tl.fromTo(g,{z:700,opacity:0},{z:-250,duration:.32,ease:'power3.in'},t-.3).to(g,{opacity:1,duration:.1},t-.3);son('impact-medium-hard',t,.32)});
 rotulo(e,'Marruecos frena la exportación',{y:250,cuando:'exportación'})});
// 4. Los precios, disparados
const Q4={esc:1.14,x:-20,y:-190};
plano('porque allí',{fondo:'mercado',velo:.06,zoom:[0,110],enc:Q4},(e,T)=>{const c=pt(.70,.36,Q4);titila(e,c.x,c.y,430);
 const g=grupo(e,{x:-45,y:-300,z:0,s:.88}),s=E('<svg width="940" height="700" viewBox="0 0 940 700" style="position:absolute;left:-470px;top:-350px;overflow:visible;filter:drop-shadow(0 16px 16px rgba(0,0,0,.6))"><path d="M40 640 L250 520 L390 575 L600 330 L700 385 L870 90" fill="none" stroke="#fff" stroke-width="52" stroke-linejoin="round" stroke-linecap="round"/><path d="M40 640 L250 520 L390 575 L600 330 L700 385 L870 90" fill="none" stroke="#e0182f" stroke-width="34" stroke-linejoin="round" stroke-linecap="round"/><g><path d="M905 -10 L935 175 L765 80 Z" fill="#e0182f" stroke="#fff" stroke-width="12" stroke-linejoin="round"/></g></svg>',g),L=1300,a=T('precios')-.15,b=T('disparado')+.12;
 s.querySelectorAll(':scope>path').forEach(p=>{p.style.strokeDasharray=L;tl.fromTo(p,{strokeDashoffset:L},{strokeDashoffset:0,duration:b-a,ease:'power2.in'},a)});const k=s.querySelector('g');gsap.set(k,{opacity:0});tl.set(k,{opacity:1},b-.03).fromTo(k,{scale:.5,transformOrigin:'50% 50%'},{scale:1,duration:.3,ease:'back.out(2)'},b-.03);
 son('whoosh-medium-soft',a+.2,.4);son('monedas',b,.35);rotulo(e,'Precios en Marruecos',{y:215,cuando:'allí'})});
// 5. Menuda tragedia
plano('Pero menuda',{fondo:'teatro',velo:0,zoom:[0,110],enc:{esc:1.05}},(e,T)=>{persona(e,'pres',{y:-250,escala:1.05});motas(e,60,{polvo:1,v:-50,r:12,a:.6,col:['#ffffff','#ffe3e3']});son('aplauso',T('tragedia'),.35)});
// 6. El tomate, bajo la campana y la luz del control
const Q6={esc:1.5,x:0,y:-190};
plano('dado avisos',{fondo:'laboratorio',velo:0,zoom:[0,140],enc:Q6},(e,T)=>{const a=pt(.5,.45,Q6),b=pt(.5,.64,Q6),g=grupo(e,{x:a.x,y:a.y,z:-250});E('<div style="position:absolute;left:-230px;top:-90px;width:460px;height:180px;background:radial-gradient(closest-side,rgba(90,255,150,.4),rgba(90,255,150,0))"></div><div></div>',g);E('<div style="position:absolute;left:-210px;top:-4px;width:420px;height:8px;border-radius:4px;background:#b6ffd0;box-shadow:0 0 26px 8px rgba(70,255,140,.85)"></div>',g);
 vivo(e.t0,e.t1+.34,t=>gsap.set(g,{y:a.y+(b.y-a.y)*(.5-.5*Math.cos(t*3.4))}));son('tone-ding-high',e.t0+.35,.2);sello(e,'PESTICIDAS',{y:360,cuando:'pesticidas',tam:150});rotulo(e,'Avisos europeos en tomate marroquí, campaña 2025-26',{y:505,cuando:'tomates'})});
// 7. La frontera: salta la alarma y baja la barrera
const Q7={esc:1.16,x:-60,y:-120};
plano('hay cargamentos',{fondo:'aduana',velo:0,zoom:[0,150],enc:Q7},(e,T)=>{const c=pt(.588,.295,Q7);const h=grupo(e,{x:c.x,y:c.y,z:-240}),d=E('<div style="position:absolute;left:-620px;top:-620px;width:1240px;height:1240px;background:radial-gradient(closest-side,rgba(255,40,30,.75),rgba(255,30,20,.22) 45%,rgba(255,0,0,0));mix-blend-mode:screen"></div>',h);vivo(e.t0,e.t1+.34,t=>{d.style.opacity=(.38+.34*Math.sin(t*5.2)).toFixed(3)});
 const b=grupo(e,{x:600,y:60,z:-40}),i=grupo(b,{});E('<div style="position:absolute;left:-1300px;top:-34px;width:1330px;height:68px;border-radius:12px;background:linear-gradient(rgba(255,255,255,.35),rgba(255,255,255,0) 40%,rgba(0,0,0,.4)),repeating-linear-gradient(115deg,#d5202f 0 110px,#f4f1ea 110px 220px);box-shadow:0 26px 30px rgba(0,0,0,.5)"></div>',i);
 const t=T('pasan')+.1;tl.fromTo(i,{rotationZ:72},{rotationZ:0,duration:.6,ease:'power2.in'},t-.45).to(i,{rotationZ:2.4,duration:.12,ease:'power1.out'},t+.15).to(i,{rotationZ:0,duration:.25,ease:'power1.in'},t+.27);son('puerta',t+.12,.45);
 sello(e,'PLOMO',{y:480,cuando:'plomo',tam:210});rotulo(e,'Aceitunas rechazadas en la frontera, mayo de 2026',{y:235,cuando:'aceitunas'})});
// 8. La caja de munición dispara aceitunas
const Q8={esc:1.1,x:0,y:-165};
plano('Porque eso',{fondo:'municion',velo:0,zoom:[0,170],enc:Q8},(e,T)=>{const c=pt(.46,.655,Q8),t=T('munición')-.05;for(let k=0;k<9;k++){const g=grupo(e,{x:c.x+(azar(k,1)-.5)*420,y:c.y,z:-230}),s=74+22*azar(k,2),q=t+k*.075;E(`<div style="position:absolute;left:${-s/2}px;top:${-s*.6}px;width:${s}px;height:${s*1.2}px;border-radius:50%;background:radial-gradient(circle at 34% 28%,#eef3a0 0,#a9b23a 22%,#76821f 60%,#3c4510);box-shadow:0 0 18px rgba(0,0,0,.4)"></div>`,g);gsap.set(g,{opacity:0});tl.set(g,{opacity:1},q).to(g,{y:c.y-1700,x:'+='+(azar(k,3)-.5)*520,z:120,rotationZ:200*(azar(k,4)-.5),duration:.6,ease:'power1.out'},q)}
 estalla(e,{x:c.x,y:c.y-60,w:420,h:40},t,18,'235,215,170',260);son('impact-heavy-hard',t,.4);motas(e,40,{polvo:1,v:-40,r:11,a:.5,col:['#ffe3b0']})});
// 9. Que se los queden: la caja se va por donde ha venido
const Q9={esc:1.5,x:-330,y:-600};
plano('que sus productos',{fondo:'puerta',velo:0,zoom:[0,110],enc:Q9},(e,T)=>{const c=pt(.68,.845,Q9),y=c.y-215,g=grupo(e,{x:c.x,y,z:-270});bandera(g,'bm',{x:60,y:-430,z:-4,w:250,palo:330,gr:8,vuelo:16});E('<div style="position:absolute;left:-330px;top:165px;width:660px;height:90px;background:radial-gradient(closest-side,rgba(0,0,0,.5),rgba(0,0,0,0))"></div>',g);objeto(g,'caja',{alto:430});
 const t=T('queden')+.05;tl.to(g,{x:c.x+45,duration:.16,ease:'power1.out'},t-.2).to(g,{x:c.x-1500,y:y-90,rotationZ:-16,duration:.6,ease:'power2.in'},t-.02);son('whoosh-fast-soft',t+.1,.4);estalla(e,{x:c.x,y:c.y-20,w:400,h:30},t+.1,16,'235,225,205',230);
 cartel(e,'AQUÍ NO',{x:35,y:-20,z:-60,giro:-5,cuando:'aquí no',escala:1.35});titulo(e,'QUE SE LOS<br><em>QUEDEN</em>',{cuando:'queden',tam:200})});
// 10. El raf: sal, aceite y pan
const Q10={esc:1.06,x:0,y:-50};
plano('Porque aquí es temporada',{fondo:'raf',velo:0,zoom:[0,150],enc:Q10},(e,T)=>{const c=pt(.55,.55,Q10),W=1500,H=2300;titulo(e,'TOMATE <em>RAF</em>',{cuando:'tomate raf',tam:215});rotulo(e,'De Almería',{y:440,cuando:'Almería'});son('pajaros',e.t0,.15);
 const [x]=lienzo(e,W,H,{z:20}),ts=T('sal')-.1-e.t0,ta=T('aceite')-.1-e.t0;vivo(e.t0,e.t1+.34,t=>{x.clearRect(0,0,W,H);
  for(let i=0;i<70;i++){const u=(t-ts-azar(i,1)*.55)/.6;if(u<0||u>1)continue;const s=7+11*azar(i,2),px=W/2+30+(azar(i,3)-.5)*560,py=H/2-900+(980+140*azar(i,5))*u*u;x.save();x.translate(px,py);x.rotate(i+t*5);x.fillStyle=`rgba(255,255,255,${.95*(u>.9?(1-u)*10:1)})`;x.fillRect(-s/2,-s/2,s,s*.8);x.restore()}
  const a=(t-ta)/.3,f=(t-ta-.95)/.35;if(a>0&&f<1){const y0=-20+Math.max(0,f)*1200,y1=Math.min(1,a)*1130;if(y1>y0){const px=W/2+20,G=x.createLinearGradient(px-16,0,px+16,0);G.addColorStop(0,'#a87a08');G.addColorStop(.4,'#ffe27a');G.addColorStop(1,'#b98509');x.strokeStyle=G;x.lineCap='round';x.beginPath();for(let y=y0;y<=y1;y+=12){const q=px+5*Math.sin(y*.012-t*9);y===y0?x.moveTo(q,y):x.lineTo(q,y)}x.lineWidth=22;x.stroke();x.fillStyle='#e9b72a';x.beginPath();x.ellipse(px,y1,34+10*Math.sin(t*20),14,0,0,7);x.fill()}}});son('burbujas',T('aceite'),.2);
 const t=T('pan'),g=objeto(e,'pan',{x:250,y:285,z:40,ancho:590});tl.fromTo(g,{x:1500,y:500,rotationZ:35},{x:250,y:285,rotationZ:-4,duration:.5,ease:'power3.out'},t-.42);son('pop-large-in',t,.35)});
// 11. Cada tomate, a su marco
const Q11={esc:1.0,x:-8,y:20};
plano('que Marruecos puede',{fondo:'museo',velo:0,zoom:[110,0],enc:Q11},(e,T)=>{const c=pt(.13,.40,Q11),b=bandera(e,'bm',{x:-430,y:-420,z:40,w:620,vuelo:28,palo:2100,gr:16,fase:1}),t=T('ponerle')-.1;tl.to(b,{y:1500,duration:.75,ease:'power2.in'},t-.35);
 [[MC,'marco',.02,270],[MI,'cada',.05,82],[MD,'tomate',.12,100]].forEach(([m,p,d,h],i)=>{const q=pt(m[0],m[1],Q11),k=T(p)+d,g=objeto(e,'tomate',{x:q.x,y:q.y,z:-285,alto:h});tl.fromTo(g,{z:800,y:q.y+420,rotationZ:i%2?70:-70,opacity:0},{z:-285,y:q.y,rotationZ:0,duration:.4,ease:'power3.in'},k-.38).to(g,{opacity:1,duration:.1},k-.38);if(i)son('pop-medium-in',k,.35,i*2)});
 golpe(e,T('marco')+.02);const f=pt(MC[0],.27,Q11);titila(e,f.x,f.y,420);titulo(e,'AL <em>MUSEO</em>',{cuando:'marco',tam:225});motas(e,40,{polvo:1,v:-35,r:11,a:.5,col:['#ffe0b0']});son('sala',e.t0,.15)});
'''.replace("MC[","[.478,.471][").replace("[MC,","[[.478,.471],").replace("[MI,","[[.18,.485],").replace("[MD,","[[.855,.478],"),encoding="utf-8")
