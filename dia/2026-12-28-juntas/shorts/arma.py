"""«Se leen mejor juntas», El Hoyformativo: la mordaza que paga. Piezas panel, raya, numero y etiq de motor.js"""
import json
from pathlib import Path
w=Path(__file__).parent/"hf_1"
J={"decorados":{n:"j_"+n for n in "micro_2 tijera caja mordaza".split()},
 "luz":{"micro_2":{"lado":-1,"tinte":[.6,.8,1],"fuerza":.32,"sombra":.36,"filo":.5,"brillo":.9},"mordaza":{"lado":1,"tinte":[1,.84,.6],"fuerza":.24,"sombra":.3,"filo":.4,"brillo":.95}},
 "figuras":{"men":"Idoia Mendia","pse":"presentador:señala"}}
(w/"imagenes.json").write_text(json.dumps(J,ensure_ascii=False,indent=1),encoding="utf-8")
(w/"planos.js").write_text(r'''musica('ironica');const N0={},QT={esc:1.1},QC={esc:1.1,y:0};
const T1=[.52,.44,1.62],C1=[.52,.52,1.5];   // cómo se ve cada noticia en su mitad
// 1. El juego: dos noticias, dos mitades
plano('Estas dos noticias',{fondo:'tijera',velo:0,camara:1,enc:QT},(e,T)=>{const a=panel(e,'tijera',QT,'arriba'),b=panel(e,'caja',QC,'abajo');mira(a.c,QT,0,e.t1+.3,[.46,.44,1.5],T1,{ty:-440});mira(b.c,QC,0,e.t1+.3,[.58,.52,1.4],C1,{ty:330});raya(e);numero(e,1,190);numero(e,2,1010);son('pop-medium-in',.25,.3);son('pop-medium-in',.5,.3,2);
 titulo(e,'SE LEEN MEJOR<br><em>JUNTAS</em>',{y:770,tam:178})});
// 2. Noticia 1: se abre la mitad de arriba. La tijera sobre el dinero de los grupos
plano('en la primera',{fondo:'tijera',velo:0,camara:1,seco:1,enc:QT},(e,T)=>{const b=panel(e,'caja',QC,'abajo');mira(b.c,QC,e.t0,e.t0+.5,C1,C1,{ty:330});tl.to(b,{y:1000,duration:.42,ease:'power2.in'},e.t0);const g=E('<div style="position:absolute;inset:0"></div>',e);raya(g);tl.to(g,{y:1000,duration:.42,ease:'power2.in'},e.t0);son('whoosh-medium-soft',e.t0+.05,.4);
 numero(e,1,190);const f=enc(QT,T1,-440),h=enc(QT,[.50,.46,1.0],0);tl.fromTo(e.c,{...f},{...h,duration:.55,ease:'power2.inOut',immediateRender:false},e.t0);mira(e.c,QT,e.t0+.56,e.t1+.34,[.50,.46,1.0],[.46,.55,1.42],{ty:-40,ease:'sine.inOut'});
 etiq(e,'PP Y VOX: RECORTE',340,{bg:'#1b2f52',tam:112,t:T('recortar')});son('impact-medium-hard',T('recortar'),.35);rotulo(e,'Dinero de los grupos del Congreso · se vota el 7 de enero',{y:520,cuando:'dinero'})});
// 3. La eurodiputada, junto al micrófono con cinta → el micrófono de cerca
const QM={esc:1.24,x:190,y:-40};
plano('una eurodiputada',{fondo:'micro_2',velo:0,camara:1,enc:QM},(e,T)=>{const t=T('lo llama')-.02;persona(e,'men',{x:-215,y:-215,escala:.98});mira(e.c,QM,e.t0,t,[.38,.5,1.0],[.46,.5,1.08],{ty:0});rotulo(e,'Idoia Mendia, eurodiputada del PSOE',{y:235,cuando:'eurodiputada'});
 const R={esc:1.1,y:0},d=corte(e,t,'micro_2',R);mira(d.c,R,t,e.t1+.34,[.50,.44,1.2],[.50,.41,1.85],{ty:-20,ease:'sine.out',giro:[-2,1]});son('tension',t,.35);etiq(e,'«AMORDAZAR»',300,{t:T('amordazar'),tam:178});son('impact-medium-hard',T('amordazar'),.4);rotulo(e,'A la oposición',{y:530,cuando:'oposición'})});
// 4. Noticia 2: el micrófono sale por arriba y debajo está la caja
plano('en la segunda',{fondo:'caja',velo:0,camara:1,seco:1,enc:QC},(e,T)=>{const a=panel(e,'micro_2',{esc:1.1});mira(a.c,{esc:1.1},e.t0,e.t0+.6,[.50,.41,1.85],[.50,.41,1.85],{ty:-20});tl.to(a,{y:-1980,duration:.45,ease:'power2.in'},e.t0);son('whoosh-fast-soft',e.t0+.1,.45);numero(e,2,190,e.t0+.4);son('monedas',e.t0+.5,.4);
 mira(e.c,QC,e.t0,e.t1+.34,[.60,.44,1.35],[.46,.54,1.02],{ease:'sine.out'});etiq(e,'EL PSOE GANARÍA',340,{bg:'#c4162c',tam:124,t:T('PSOE')+.1})});
// 5. La cifra
plano('unos 2.650',{fondo:'caja',velo:.12,camara:1,seco:1,enc:QC},(e,T)=>{mira(e.c,QC,e.t0,e.t1+.34,[.36,.62,1.5],[.52,.60,1.75],{ease:'sine.out',ty:120});numero(e,2,190);etiq(e,'+2.650 €',340,{bg:'#1f8a4c',tam:265,t:T('2.650')+.1});son('data-number-land',T('2.650')+.1,.45);rotulo(e,'Al mes · cálculo aproximado de El Mundo',{y:690,cuando:'euros'})});
// 6. Las dos juntas → la cinta se vuelve billetes, y el presentador remata
const QF={esc:1.24,x:190,y:-40};
plano('más al mes',{fondo:'micro_2',velo:0,camara:1,seco:1,enc:QF},(e,T)=>{const t=T('mordaza')-.28,a=panel(e,'micro_2',{esc:1.1},'arriba'),b=panel(e,'caja',QC,'abajo');mira(a.c,{esc:1.1},e.t0,t+.4,[.50,.42,1.7],[.50,.42,1.8],{ty:-400});mira(b.c,QC,e.t0,t+.4,[.50,.56,1.45],[.50,.56,1.55],{ty:330});
 tl.fromTo(a,{y:-960},{y:0,duration:.3,ease:'power3.out'},e.t0).fromTo(b,{y:960},{y:0,duration:.3,ease:'power3.out'},e.t0);son('impact-medium-hard',e.t0+.26,.4);const g=E('<div style="position:absolute;inset:0"></div>',e);raya(g);numero(g,1,190);numero(g,2,1010);etiq(g,'«AMORDAZAR»',690,{tam:128,t:e.t0+.45});etiq(g,'+2.650 € AL MES',1010,{bg:'#1f8a4c',tam:112,t:e.t0+.75,giro:2});
 tl.to(a,{y:-1000,duration:.36,ease:'power2.in'},t-.1).to(b,{y:1000,duration:.36,ease:'power2.in'},t-.1).to(g,{opacity:0,duration:.16},t-.1);
 mira(e.c,QF,e.t0,t+.3,[.50,.42,1.5],[.50,.42,1.45],{ty:0});const h=T('mordaza')+.1,d=corte(e,h,'mordaza',QF);d.c.style.zIndex=0;mira(d.c,QF,h,h+.32,[.50,.44,1.45],[.50,.44,1.48],{ty:0});mira(d.c,QF,h+.32,h+.95,[.50,.44,1.48],[.40,.47,1.0],{ty:0,ease:'power2.inOut'});golpe(e,h);son('monedas',h+.1,.45);
 const p=persona(d,'pse',{x:-225,y:-250,escala:.95});gsap.set(p,{opacity:0});tl.set(p,{opacity:1},T('callarse')-.02).fromTo(p,{x:-640},{x:0,duration:.42,ease:'power3.out'},T('callarse')-.02);titulo(e,'MORDAZA<br>DE <em>BILLETES</em>',{cuando:'gusto',tam:190})});
''',encoding="utf-8")
