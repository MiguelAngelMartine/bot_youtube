"""«Se leen mejor juntas», Grada 47: el excelente y la pañolada. Piezas panel, raya, numero y etiq de motor.js"""
import json
from pathlib import Path
w=Path(__file__).parent/"hf_1"
J={"decorados":{**{n:"j_"+n for n in "notas canasta palco".split()},"panuelos":"j_panuelos_claro"},
 "luz":{"notas":{"lado":1,"tinte":[1,.93,.8],"fuerza":.16,"filo":.3},"palco":{"lado":-1,"tinte":[1,.9,.84],"fuerza":.18,"sombra":.3,"filo":.35,"brillo":.95}},
 "figuras":{"lap":"Joan Laporta","pje":"presentador:brazos_en_jarra"}}
(w/"imagenes.json").write_text(json.dumps(J,ensure_ascii=False,indent=1),encoding="utf-8")
(w/"planos.js").write_text(r'''musica('ironica');const N0={},QA={esc:1.1},QP={esc:1.1};
const A1=[.50,.53,1.45],P1=[.50,.55,1.7];
// texto tumbado sobre el folio de la mesa (paralelogramo de la foto)
const boletin=(d,Q,html)=>{const o=pt(.12,.432,Q),s=(Q.esc||1)*1.03,g=grupo(d,{x:o.x,y:o.y,z:-296});E(`<div style="position:absolute;left:0;top:0;width:600px;height:700px;transform-origin:0 0;transform:matrix(${1.03*s},${-.25*s},${.6*s},${.95*s},0,0);color:#1c2230">${html}</div>`,g);return g};
const HOJA='<div style="position:absolute;left:175px;top:34px;font:400 74px/1 Bangers;color:#24407c">BOLETÍN DE NOTAS</div><div style="position:absolute;left:60px;top:190px;font:900 52px/1.2 Inter">Joan Laporta</div><div style="position:absolute;left:60px;top:262px;font:700 38px/1.2 Inter;color:#4a5568">Lo deportivo</div>';
// 1. El juego
plano('Hay dos noticias',{fondo:'notas',velo:0,camara:1,enc:QA},(e,T)=>{const a=panel(e,'notas',QA,'arriba'),b=panel(e,'panuelos',QP,'abajo');boletin({c:a.c},QA,HOJA);mira(a.c,QA,0,e.t1+.3,[.44,.53,1.35],A1,{ty:-440});mira(b.c,QP,0,e.t1+.3,[.42,.55,1.55],P1,{ty:330});raya(e);numero(e,1,190);numero(e,2,1010);son('pop-medium-in',.25,.3);son('pop-medium-in',.5,.3,2);
 titulo(e,'SE LEEN MEJOR<br><em>JUNTAS</em>',{y:770,tam:178})});
// 2. Noticia 1: el boletín
plano('en una encuesta',{fondo:'notas',velo:0,camara:1,seco:1,enc:QA},(e,T)=>{boletin(e,QA,HOJA);const b=panel(e,'panuelos',QP,'abajo');mira(b.c,QP,e.t0,e.t0+.5,P1,P1,{ty:330});tl.to(b,{y:1000,duration:.42,ease:'power2.in'},e.t0);const g=E('<div style="position:absolute;inset:0"></div>',e);raya(g);tl.to(g,{y:1000,duration:.42,ease:'power2.in'},e.t0);son('whoosh-medium-soft',e.t0+.05,.4);
 numero(e,1,190);const f=enc(QA,A1,-440);tl.fromTo(e.c,{...f},{...enc(QA,[.50,.50,1.0],0),duration:.55,ease:'power2.inOut',immediateRender:false},e.t0);mira(e.c,QA,e.t0+.56,e.t1+.34,[.50,.50,1.0],[.46,.52,1.5],{ty:-40,ease:'sine.inOut'});rotulo(e,'Encuesta de Mundo Deportivo, 28 de diciembre',{y:345,cuando:'Mundo'})});
// 3. Laporta y su nota
plano('saca un ocho',{fondo:'notas',velo:.05,camara:1,seco:1,enc:{esc:1.2,x:60,y:-60}},(e,T)=>{const Q={esc:1.2,x:60,y:-60};mira(e.c,Q,e.t0,e.t1+.34,[.46,.5,1.0],[.56,.5,1.1],{ty:0});persona(e,'lap',{x:0,y:-130,escala:.98});motas(e,90,{v:300,z:60});etiq(e,'8,49',215,{bg:'#1f8a4c',tam:300,t:T('ocho')+.1});son('data-number-land',T('ocho')+.1,.45);son('aplauso',T('nueve'),.4);rotulo(e,'Nota media en lo deportivo',{y:610,cuando:'en lo'})});
// 4. Noticia 2: el pabellón. El balón y el marcador
const QB={esc:1.12,y:-40};
plano('en la segunda',{fondo:'canasta',velo:0,camara:1,seco:1,enc:QB},(e,T)=>{const a=panel(e,'notas',QA);mira(a.c,QA,e.t0,e.t0+.6,[.50,.50,1.2],[.50,.50,1.2],{ty:0});tl.to(a,{y:-1980,duration:.45,ease:'power2.in'},e.t0);son('whoosh-fast-soft',e.t0+.1,.45);numero(e,2,190,e.t0+.4);mira(e.c,QB,e.t0,e.t1+.34,[.50,.40,1.5],[.52,.56,1.05],{ease:'sine.out'});rotulo(e,'Baloncesto · Palau Blaugrana, 27 de diciembre',{y:640,cuando:'baloncesto'});
 const t=T('gana al'),m=E(`<div data-r="cartel" style="position:absolute;left:110px;top:345px;width:860px;height:250px;border-radius:18px;background:#0b0d14;border:8px solid #2c3140;box-shadow:0 22px 50px rgba(0,0,0,.75);color:#fff"><div style="position:absolute;left:0;top:26px;width:50%;text-align:center;font:900 40px/1 Inter;color:#9fb4ff">BARÇA</div><div style="position:absolute;right:0;top:26px;width:50%;text-align:center;font:900 40px/1 Inter">REAL MADRID</div><div style="position:absolute;left:0;top:78px;width:50%;text-align:center;font:400 160px/1 Bangers;color:#ff5a4a">89</div><div style="position:absolute;right:0;top:78px;width:50%;text-align:center;font:400 160px/1 Bangers;color:#ffcd17">107</div></div>`,e);tl.fromTo(m,{scale:.7,opacity:0},{scale:1,opacity:1,duration:.35,ease:'back.out(1.5)'},t-.25);son('silbato',t+.1,.25)});
// 5. La pañolada
plano('el Palau acaba',{fondo:'panuelos',velo:0,camara:1,seco:1,enc:QP},(e,T)=>{mira(e.c,QP,e.t0,e.t1+.34,[.50,.72,1.25],[.50,.52,1.62],{ease:'sine.inOut',ty:0});son('viento',e.t0,.35);son('silbato',T('acaba'),.3);titulo(e,'<em>PAÑOLADA</em>',{cuando:'pañolada',tam:230})});
// 6. Las dos juntas → el sillón vacío con el boletín
const QS={esc:1.36,x:270,y:-250};
plano('Laporta no estaba',{fondo:'palco',velo:0,camara:1,seco:1,enc:QS},(e,T)=>{const t=T('palco')+.08,z=panel(e,'panuelos',QP),a=panel(e,'notas',QA,'arriba'),b=panel(e,'panuelos',QP,'abajo');mira(z.c,QP,e.t0,t,[.50,.52,1.62],[.50,.52,1.66],{ty:0});tl.set(z,{visibility:'hidden'},t-.1);boletin({c:a.c},QA,HOJA);mira(a.c,QA,e.t0,t+.4,[.46,.52,1.4],A1,{ty:-440});mira(b.c,QP,e.t0,t+.4,[.50,.52,1.6],P1,{ty:330});tl.fromTo(a,{y:-960},{y:0,duration:.26,ease:'power3.out'},e.t0).fromTo(b,{y:960},{y:0,duration:.26,ease:'power3.out'},e.t0);son('impact-medium-hard',e.t0+.24,.4);
 const g=E('<div style="position:absolute;inset:0"></div>',e);raya(g);numero(g,1,190);numero(g,2,1010);etiq(g,'8,49',680,{bg:'#1f8a4c',tam:150,t:e.t0+.24});etiq(g,'PAÑOLADA',1010,{tam:130,t:e.t0+.24,giro:2});tl.to(a,{y:-1000,duration:.36,ease:'power2.in'},t-.1).to(b,{y:1000,duration:.36,ease:'power2.in'},t-.1).to(g,{opacity:0,duration:.16},t-.1);
 const h=T('notas')+.05;mira(e.c,QS,e.t0,t+.2,[.50,.66,1.6],[.50,.66,1.55],{ty:0});mira(e.c,QS,t+.2,T('para')+.35,[.50,.66,1.55],[.33,.58,1.0],{ty:0,ease:'power2.inOut'});golpe(e,h);titulo(e,'SILLÓN<br><em>VACÍO</em>',{cuando:'para',tam:215});
 const p=persona(e,'pje',{x:-250,y:-240,escala:.92});gsap.set(p,{opacity:0});tl.set(p,{opacity:1},T('recoger')).fromTo(p,{x:-640},{x:0,duration:.42,ease:'power3.out'},T('recoger'))});
''',encoding="utf-8")
