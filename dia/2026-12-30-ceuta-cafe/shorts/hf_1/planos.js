// LA NOTICIA INTERPRETADA (1-ene-2027): el viajero y el guardia discuten en la frontera; el presentador abre y cierra.
musica('ironica');
E(`<div data-r="rotulo" style="position:absolute;right:44px;top:80px;padding:0 18px;border-radius:8px;background:rgba(13,16,28,.9);color:#fff;font:900 29px/52px Inter;z-index:6;white-space:nowrap">ESCENA INTERPRETADA</div>`,pelis);
const Q={esc:1.12},Y=-390;   // Y: la coronilla en los planos de dos
const cam=(c,a,b,k0,k1,f0=.5,f1=f0)=>mira(c,Q,a,b,[f0,.5,k0],[f1,.5,k1],{ease:'sine.inOut',ty:0});
// habla: mientras suena su frase, el que habla acompaña con el cuerpo, muy poco; el otro está quieto
const habla=(p,a,b)=>{gsap.set(p,{transformOrigin:'50% 100%'});let t=a,i=0;while(t<b-.25){tl.to(p,{rotation:(i%2?-.7:.8),duration:.3,ease:'sine.inOut'},t);t+=.34;i++}tl.to(p,{rotation:0,duration:.25,ease:'sine.out'},Math.max(a,b-.2))};
const cambia=(a,b,t)=>{tl.set(a,{visibility:'hidden'},t).fromTo(b,{visibility:'hidden'},{visibility:'visible',duration:.001},t)};
// LA LISTA: se rellena al decirse y queda sin marcar
const L=E(`<div data-r="cartel" style="position:absolute;z-index:4;left:130px;top:176px;width:820px;height:336px;border-radius:18px;background:linear-gradient(115deg,#fffdf5,#f1ead8);box-shadow:0 22px 50px rgba(0,0,0,.6);visibility:hidden"></div>`,pelis);
const fila=(i,x,t)=>{const r=E(`<div style="position:absolute;left:34px;top:${14+i*104}px;height:100px;display:flex;align-items:center;gap:26px;font:400 82px/1 Bangers;letter-spacing:1px;color:#17122a;white-space:nowrap"><span style="display:block;width:62px;height:62px;border:8px solid #17122a;border-radius:10px;box-sizing:border-box;background:#fff"></span><span style="padding-top:8px">${x}</span></div>`,L);tl.fromTo(r,{x:-60,opacity:0},{x:0,opacity:1,duration:.26,ease:'power3.out'},t);son('pop-medium-in',t,.3);return r.firstChild};
const ve=(t,si)=>si?tl.set(L,{visibility:'visible'},t).fromTo(L,{y:-620},{y:0,duration:.34,ease:'power3.out'},t):tl.set(L,{visibility:'hidden'},t);

// 1. Abre el presentador
plano('Te invaden',{fondo:'puerta',velo:.1,camara:1,enc:Q},(e,T)=>{const t=T('porque')-.05;cam(e.c,0,t,1.0,1.07);persona(e,'p_brazos',{y:-310,escala:.82,libre:1});titulo(e,'TE INVADEN<br><em>Y SE QUEJAN</em>',{tam:170,y:180});son('impact-heavy-hard',.05,.4);
 const d=corte(e,t,'puerta',Q);cam(d.c,t,e.t1+.34,1.12,1.18,.56);persona(d,'p_manos',{y:-330,escala:.95,libre:1})});
// 2. Julio: la puerta cerrada... y reventada en «patada»
plano('En julio',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('patada');mira(e.c,Q,e.t0,t,[.5,.5,1.0],[.5,.52,1.22],{ease:'power1.in',ty:0});etiq(e,'DECENAS DE MILES',230,{tam:128,t:T('decenas')});son('tension',e.t0,.35);
 const d=corte(e,t,'rota',Q);mira(d.c,Q,t,t+.45,[.5,.52,1.42],[.5,.52,1.12],{ease:'power4.out',ty:0});mira(d.c,Q,t+.45,e.t1+.34,[.5,.52,1.12],[.5,.54,1.2],{ty:0});son('impact-heavy-hard',t-.03,.8);son('puerta',t,.6);estalla(d,{x:-20,y:330,w:700,h:200,z:-200},t,26,'205,198,185',420)});
// 3. Entra el viajero
plano('Amigo.',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('y solo')-.05;cam(e.c,e.t0,t,1.0,1.05);const p=persona(e,'v_pas',{x:-20,y:-330,escala:.56,libre:1});entra(p,e.t0+.02,-1);son('whoosh-medium-soft',e.t0,.25);habla(p,T('Tengo'),t);
 const d=corte(e,t,'puerta',Q),r=T('y ver')-.05;cam(d.c,t,r,1.1,1.16,.42);const q=persona(d,'v_pas',{x:30,y:-420,escala:.92,libre:1});habla(q,t,r);
 const k=corte(e,r,'puerta',Q);cam(k.c,r,e.t1+.34,1.04,1.0);const z=persona(k,'v',{x:-20,y:-330,escala:.56,libre:1});habla(z,r,T('familia.',1))});
// 4. El guardia le da el alto; la lista se rellena
plano('Enséñame',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.0,1.07);persona(e,'v',{x:-290,y:Y+30,escala:.53,libre:1});const g=persona(e,'g',{x:300,y:Y,escala:.55,libre:1});entra(g,e.t0+.02,1);son('silbato',e.t0+.15,.3);habla(g,T('unos'),e.t1);
 ve(T('1.000')-.3,1);fila(0,'1.000 EUROS',T('1.000'));fila(1,'SEGURO MÉDICO',T('seguro'));fila(2,'HOTEL O INVITACIÓN',T('hotel')-.1)});
// 5. No se lo cree
plano('1.000 euros para',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('Si en')-.1;cam(e.c,e.t0,t,1.1,1.17,.45);const p=persona(e,'v_aso_c',{x:-75,y:-360,escala:.92,libre:1});habla(p,e.t0+.25,t);
 const d=corte(e,t,'puerta',Q);cam(d.c,t,e.t1+.34,1.0,1.04);const q=persona(d,'v_aso',{x:-280,y:Y+30,escala:.53,libre:1});persona(d,'g',{x:300,y:Y,escala:.55,libre:1});habla(q,t,e.t1-.1)});
// 6. Se enseñan, no se pagan
plano('No te los',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{ve(e.t0,0);const t=T('Se piden')-.1;cam(e.c,e.t0,t,1.04,1.0);persona(e,'v',{x:-290,y:Y+30,escala:.53,libre:1});const g=persona(e,'g_exp',{x:290,y:Y,escala:.55,libre:1});habla(g,e.t0+.2,t);titulo(e,'SE ENSEÑAN,<br><em>NO SE PAGAN</em>',{tam:160,y:180});
 const d=corte(e,t,'puerta',Q);cam(d.c,t,e.t1+.34,1.1,1.16,.6);const h=persona(d,'g_exp',{x:110,y:-335,escala:.86,libre:1});habla(h,t,e.t1-.1)});
// 7. Muy ofendido
plano('Esto es una',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.1,1.2,.45);const p=persona(e,'v_ofe_c',{x:-85,y:-450,escala:1,libre:1});habla(p,e.t0+.2,e.t1);son('timbal',e.t0+.15,.35)});
// 8. La humillación de verdad: la puerta reventada, detrás
plano('Humillación es',{fondo:'rota',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const a=T('la frontera')-.05,t=T('La ley')-.1;cam(e.c,e.t0,a,1.0,1.06);const g=persona(e,'g_ser_c',{x:90,y:-430,escala:.9,libre:1});habla(g,e.t0+.3,a);
 const d=corte(e,a,'rota',Q),p=T('patadas.');mira(d.c,Q,a,p,[.5,.52,1.1],[.5,.53,1.2],{ty:0});mira(d.c,Q,p,t,[.5,.53,1.36],[.5,.53,1.26],{ty:0,ease:'power4.out'});son('impact-heavy-hard',p,.7);
 const k=corte(e,t,'rota',Q);cam(k.c,t,e.t1+.34,1.08,1.14);const q=persona(k,'g_ser_c',{x:60,y:-430,escala:.95,libre:1});habla(q,t,e.t1-.3);etiq(e,'LA LEY, PARA TODOS',240,{tam:120,bg:'#17122a',t:t+.25})});
// 9. Se planta: la lista, sin marcar
plano('Pues no',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{ve(e.t0,1);cam(e.c,e.t0,e.t1+.34,1.08,1.16,.47);const p=persona(e,'v_cru_c',{x:-45,y:-360,escala:.92,libre:1});habla(p,e.t0+.2,T('enseño'));son('timbal',T('nada.'),.4);[-1,1,-.6,0].forEach((r,i)=>tl.to(L,{rotation:r*1.5,duration:.07},T('nada.')+i*.07))});
// 10. El remate
plano('Si no quieres',{fondo:'puerta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{ve(e.t0,0);const t=T('te tomas')-.05,k=T('casa.');cam(e.c,e.t0,e.t1+.34,1.0,1.06);const v=persona(e,'v_cru',{x:-375,y:Y+125,escala:.5,libre:1}),w=persona(e,'v',{x:-375,y:Y+125,escala:.5,libre:1}),g=persona(e,'g',{x:370,y:Y-25,escala:.55,libre:1}),h=persona(e,'g_vue',{x:370,y:Y-25,escala:.55,libre:1});
 cambia(g,h,t);cambia(v,w,t+.35);son('pop-large-in',t,.35);titulo(e,'EL CAFÉ,<br><em>EN TU CASA</em>',{tam:165,y:180,cuando:'te tomas'});golpe(e,k);tl.to(w,{x:-760,duration:.75,ease:'power1.in'},k+.12)});
// 11. Cierra el presentador
plano('¿Pedimos',{fondo:'puerta',velo:.05,camara:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1,1.0,1.06);persona(e,'v_cru',{x:-370,y:-280,escala:.46,libre:1});persona(e,'g_exp',{x:395,y:-280,escala:.46,libre:1});const p=persona(e,'p_manos',{y:-300,escala:.66,libre:1});entra(p,e.t0+.05,1);
 etiq(e,'¿GARANTÍAS',190,{tam:150,bg:'#ffcd17',col:'#17122a',giro:-2,t:T('garantías')});etiq(e,'O FRONTERA ABIERTA?',375,{tam:118,giro:1.5,t:T('abrimos')})});
