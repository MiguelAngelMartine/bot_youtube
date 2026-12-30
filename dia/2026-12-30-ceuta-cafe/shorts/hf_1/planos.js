musica('ironica');
// LISTA FIJA: lo que se pide para entrar. Sale cuando la voz lo dice y se queda hasta el final; al «enseñar los papeles», se marca
const LX=36,LY=162,LW=1008,CAB=92,FILA=116;
const L=E(`<div data-r="cartel" style="position:absolute;z-index:4;left:${LX}px;top:${LY}px;width:${LW}px;height:${CAB+3*FILA+10}px;border-radius:14px;background:linear-gradient(115deg,#fffdf5,#f1ead8);box-shadow:0 26px 60px rgba(0,0,0,.7);visibility:hidden">
<div style="position:absolute;left:0;top:0;width:100%;height:${CAB}px;border-radius:14px 14px 0 0;background:#c4162c;color:#fff;font:400 70px/${CAB+8}px Bangers;letter-spacing:2px;text-align:center;white-space:nowrap">LO QUE PIDEN PARA ENTRAR</div></div>`,pelis);
const MARCAS=[];
const linea=(i,txt,t)=>{const y=CAB+4+i*FILA;if(i<2)E(`<div style="position:absolute;left:22px;right:22px;top:${y+FILA-2}px;border-top:4px dashed #c9bfa6"></div>`,L);
 const c=E(`<div style="position:absolute;left:30px;top:${y+20}px;width:76px;height:76px;border:7px solid #17122a;border-radius:12px;background:#fff"><svg viewBox="0 0 60 60" style="position:absolute;left:-8px;top:-22px;width:96px;height:96px"><path d="M8 34 L24 50 L54 10" fill="none" stroke="#1d9a4a" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="80" stroke-dashoffset="80"/></svg></div>`,L);MARCAS.push(c.querySelector('path'));
 const a=E(`<div style="position:absolute;left:140px;top:${y}px;height:${FILA}px;font:400 84px/${FILA+8}px Bangers;letter-spacing:1px;color:#17122a;white-space:nowrap">${txt}</div>`,L);
 tl.fromTo(a,{x:-50,opacity:0},{x:0,opacity:1,duration:.26,ease:'power3.out'},t);son('pop-medium-in',t,.3,i*.6)};
const TY=70,Q={esc:1.12,x:0,y:70};
const cam=(c,a,b,k0,k1,fx=.5,f=.5,g)=>mira(c,Q,a,b,[fx,f,k0],[fx,f,k1],{ease:'sine.inOut',ty:TY,giro:g});
// 1. La puerta en el suelo → y encima, el ofendido
plano('Te invaden',{fondo:'patada',velo:0,camara:1,enc:Q},(e,T)=>{const t=T('se quejan')-.1;cam(e.c,0,t,1.1,1.0);const a=titulo(e,'TE <em>INVADEN</em>',{tam:250});son('puerta',.02,.6);tl.set(a,{opacity:0},t);
 const d=corte(e,t,'ofendido',Q);cam(d.c,t,e.t1+.34,1.0,1.1);titulo(e,'¡Y SE <em>QUEJAN!</em>',{tam:250,cuando:'se quejan'})});
// 2. No quiere ver los papeles
plano('Pedirles que',{fondo:'papeles',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.0,1.14);etiq(e,'IGUAL QUE AL RESTO',300,{bg:'#17122a',tam:118,t:T('igual')})});
// 3. La patada
const Q3={esc:1.12};
plano('que en julio',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q3},(e,T)=>{const t=T('patada');mira(e.c,Q3,e.t0,t,[.50,.52,1.0],[.50,.54,1.06],{ease:'sine.inOut'});mira(e.c,Q3,t,e.t1+.34,[.50,.54,1.06],[.50,.54,1.16],{ease:'power2.out'});etiq(e,'EN JULIO',190,{tam:170,t:T('julio')});son('impact-heavy-hard',t,.6);son('puerta',t+.05,.4)});
// 4. La queja en la frontera
plano('Ahora hay',{fondo:'frontera',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.12,1.0);etiq(e,'CON VISADO',190,{bg:'#17122a',tam:120,t:T('con visado')});etiq(e,'FRONTERA DE CEUTA',345,{tam:122,t:T('frontera')})});
// 5. La lista
plano('Les piden',{fondo:'cadena',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{tl.set(L,{visibility:'visible'},e.t0).fromTo(L,{y:-720},{y:0,duration:.34,ease:'power3.out'},e.t0);cam(e.c,e.t0,e.t1+.34,1.0,1.1);linea(0,'UNOS 1.000 EUROS',T('unos'));linea(1,'SEGURO MÉDICO',T('seguro'));linea(2,'DÓNDE VAS A DORMIR',T('dónde'))});
// 6. El drama del café
plano('Uno se siente',{fondo:'humillado',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.0,1.14)});
// 7. Café sí, pero primero el timbre
plano('Aquí el café',{fondo:'cafe',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('pero primero')-.08;cam(e.c,e.t0,t,1.0,1.1);const d=corte(e,t,'timbre',Q);cam(d.c,t,e.t1+.34,1.12,1.0);son('campanas',T('timbre'),.35);MARCAS.forEach((m,i)=>{const q=T('enseñan')+i*.24;tl.to(m,{strokeDashoffset:0,duration:.2,ease:'power2.out'},q);son('writing-marker-draw',q,.25)})});
// 8. La puerta nueva → los tres cerrojos, uno tras otro
const Q8={esc:1.12,x:0,y:60};
plano('Cuando te tiran',{fondo:'cerrojos',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('con tres')-.06;cam(e.c,e.t0,t,1.0,1.1,.6);const d=corte(e,t,'cerrojos_2',Q8);mira(d.c,Q8,t,e.t1+.34,[.50,.50,1.0],[.50,.50,1.05],{ease:'power2.out'});[0,.26,.52].forEach(k=>son('impact-medium-hard',t+.05+k,.45,k*2))});
// 9. El mundo al revés
plano('Es el mundo',{fondo:'perdon',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.04,1.12,.5,.5,[-3,3]);etiq(e,'EL MUNDO AL REVÉS',640,{giro:-2,tam:92,t:T('mundo')})});
// 10. El café, en su casa
plano('Y al que no',{fondo:'ensucasa',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.1,1.0)});
// 11. La pregunta
plano('¿Quitamos',{fondo:'final',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const k=T('dejamos');cam(e.c,e.t0,k,1.0,1.1);cam(e.c,k,e.t1,1.1,1.13);golpe(e,k)});
