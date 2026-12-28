"""Trump y la ley de los chips: formato del zorro (la broma, dentro de la foto) + dos encuadres y cámara variada. Usa las piezas de motor.js."""
import json
from pathlib import Path
w=Path(__file__).parent/"hf_1"
J={"decorados":{n:"u_"+n for n in "ley ley_2 chips chips_2 voto voto_2 isla isla_2 movil navidad veto puerta aula aula_2".split()},
 "luz":{"ley":{"lado":-1,"tinte":[1,.86,.66],"fuerza":.2,"sombra":.25,"filo":.4,"brillo":.95},"navidad":{"lado":1,"tinte":[1,.84,.6],"fuerza":.22,"sombra":.25,"filo":.4},"voto":{"lado":1,"tinte":[1,.9,.75],"fuerza":.2,"filo":.3},"veto":{"lado":-1,"tinte":[.85,.93,1],"fuerza":.2,"sombra":.3,"filo":.5,"brillo":.93}},
 "figuras":{"tr":"Donald Trump","pse":"presentador:señala","pcr":"presentador:brazos_cruzados"}}
(w/"imagenes.json").write_text(json.dumps(J,ensure_ascii=False,indent=1),encoding="utf-8")
(w/"planos.js").write_text(r'''musica('ironica');const N0={};
const luz=(e,d,p,r,col='255,60,30')=>{const h=grupo(d,{x:p.x,y:p.y,z:-240}),q=E(`<div style="position:absolute;left:${-r}px;top:${-r}px;width:${2*r}px;height:${2*r}px;background:radial-gradient(closest-side,rgba(${col},.7),rgba(${col},.2) 45%,rgba(${col},0));mix-blend-mode:screen"></div>`,h);vivo(e.t0,e.t1+.34,t=>{q.style.opacity=(.45+.4*Math.sin(t*5.4)).toFixed(3)})};
// rótulo pegado a una cosa del decorado (plano, en 3D)
const placa=(d,p,txt,o={})=>{const w=o.w||300,h=o.h||96,g=grupo(d,{...p,z:-250,rz:o.rz||0,ry:o.ry||0}),q=E(`<div data-r="cartel" style="position:absolute;left:${-w/2}px;top:${-h/2}px;width:${w}px;height:${h}px;border-radius:${o.r??10}px;background:${o.bg||'linear-gradient(#fffaf0,#e6dcc6)'};color:${o.col||'#17122a'};text-align:center;white-space:nowrap;font:400 ${o.tam||Math.min(h*.78,(w-24)/txt.length*2.2)}px/${h*1.06}px Bangers;letter-spacing:2px;${o.sin?'':'box-shadow:0 12px 20px rgba(0,0,0,.5);'}${o.css||''}">${txt}</div>`,g);
 if(o.t!==undefined)tl.fromTo(q,{scale:1.5,opacity:0},{scale:1,opacity:1,duration:.22,ease:'power2.in'},o.t-.2);return q};
// 1. Trump, junto a la ley con cinta de peligro → la ley de cerca, con la sirena
const Q1={esc:1.22,x:-70,y:-190};
plano('Trump deja pasar',{fondo:'ley',velo:0,camara:1,enc:Q1},(e,T)=>{luz(e,e,pt(.65,.59,Q1),300);persona(e,'tr',{x:-235,y:-205,escala:.98});const t=T('una ley')-.05;mira(e.c,Q1,0,t,[.40,.54,1.0],[.56,.56,1.1],{ty:0,ease:'sine.out'});titulo(e,'LA DEJA <em>PASAR</em>',{tam:215});son('impact-medium-hard',.08,.3);
 const R={esc:1.1,x:0,y:-20},d=corte(e,t,'ley_2',R);luz(e,d,pt(.55,.38,R),420);mira(d.c,R,t,e.t1+.34,[.50,.60,1.0],[.54,.46,1.3],{ease:'sine.inOut',giro:[-2,1]});son('tension',t,.3)});
// 2. Los chips, como joyas: la persiana a medio bajar → el chip con candado
const Q2={esc:1.15,x:-90,y:-30};
plano('esa ley limita',{fondo:'chips',velo:0,camara:1,seco:1,enc:Q2},(e,T)=>{lluvia(e,{n:70,fuerza:.3});const t=T('los chips')-.04;mira(e.c,Q2,e.t0,t,[.60,.36,1.0],[.72,.52,1.28],{ease:'sine.inOut'});son('puerta',e.t0+.1,.3);
 const R={esc:1.08},d=corte(e,t,'chips_2',R);mira(d.c,R,t,T('de inteligencia'),[.62,.56,1.05],[.53,.48,1.22],{ease:'sine.out',giro:[3,0]});mira(d.c,R,T('de inteligencia'),e.t1+.34,[.53,.48,1.22],[.76,.62,1.42],{ease:'power2.inOut'});rotulo(e,'Chips de inteligencia artificial',{y:235,cuando:'más avanzados'})});
// 3. Las dos urnas → la de los votos en contra, con telarañas → el presentador
const Q3={esc:1.16,x:0,y:-190};
plano('el Congreso',{fondo:'voto',velo:0,camara:1,enc:Q3},(e,T)=>{const t=T('sin un solo')-.04;mira(e.c,Q3,e.t0,t,[.36,.58,1.2],[.50,.60,1.05],{ease:'sine.out'});placa(e,pt(.31,.50,Q3),'A FAVOR',{w:300,h:100,bg:'#1f8a4c',col:'#fff'});placa(e,pt(.70,.50,Q3),'EN CONTRA',{w:300,h:100,bg:'#c4162c',col:'#fff'});
 const R={esc:1.1,x:0,y:-40},u=T('tampoco')-.06,d=corte(e,t,'voto_2',R,u);mira(d.c,R,t,u,[.40,.46,1.35],[.50,.60,1.06],{ease:'sine.out'});motas(d,50,{polvo:1,v:-25,r:12,a:.6,col:['#ffe9c4']});rotulo(e,'Cámara de Representantes: 331 a 0 · Senado: sin oposición',{y:235,cuando:'solo voto'});son('viento',t,.25);
 const f=corte(e,u,'voto',Q3),p=persona(f,'pse',{y:-245,x:20});mira(f.c,Q3,u,e.t1+.34,[.42,.55,1.12],[.55,.55,1.04],{ty:0});entra(p,u,-1);son('pop-medium-in',u+.1,.25)});
// 4. La isla de los chips → el cartel de quien la reclama
const Q4={esc:1.1,x:0,y:40};
plano('Pero Taiwán',{fondo:'isla',velo:0,camara:1,enc:Q4},(e,T)=>{const t=T('y China')-.04;mira(e.c,Q4,e.t0,t,[.50,.50,1.0],[.54,.54,1.42],{ease:'sine.inOut',giro:[-6,3]});titulo(e,'TAIWÁN',{cuando:'Taiwán',tam:240});son('viento',e.t0,.25);
 const R={esc:1.3,x:-40,y:-130},d=corte(e,t,'isla_2',R);mira(d.c,R,t,e.t1+.34,[.36,.36,1.0],[.56,.52,1.32],{ease:'power2.inOut'});const k=T('reclama')+.05;placa(d,pt(.562,.503,R),'DE CHINA',{w:430,h:112,sin:1,bg:'transparent',col:'#fff3d6',rz:4,tam:112,t:k,css:'text-shadow:0 3px 2px rgba(40,15,0,.8);'});placa(d,pt(.562,.565,R),'según China',{w:230,h:54,rz:4,t:k+.25});son('writing-marker-draw',k-.1,.35)});
// 5. El mensaje llega a los escaños vacíos → la isla, en rojo, con quién lo dice
const Q5={esc:1.4,x:-120,y:-420};
plano('en un mensaje',{fondo:'movil',velo:0,camara:1,enc:Q5},(e,T)=>{const t=T('hace inevitable')-.05;mira(e.c,Q5,e.t0,T('sus congresistas'),[.40,.56,1.0],[.62,.66,1.3],{ease:'sine.inOut',ty:60});mira(e.c,Q5,T('sus congresistas'),t,[.62,.66,1.3],[.62,.66,1.42],{ty:60});luz(e,e,pt(.12,.50,Q5),520);son('tone-ding-high',T('mensaje'),.35);
 const c=E(`<div data-r="cartel" style="position:absolute;left:70px;top:210px;width:940px;height:400px;background:#fff;border-radius:34px;box-shadow:0 26px 60px rgba(0,0,0,.6);color:#14141c"><div style="position:absolute;left:44px;top:38px;font:900 42px/1 Inter">Mensaje en nombre de Trump</div><div style="position:absolute;left:44px;top:94px;font:600 30px/1 Inter;color:#657080">A los congresistas republicanos</div><div style="position:absolute;left:44px;top:158px;width:850px;font:900 66px/1.18 Inter;color:#b3142c">«¡Ahora ese ataque es inevitable!»</div><div style="position:absolute;left:44px;bottom:26px;font:600 26px/1 Inter;color:#657080">Publicado por Axios · Traducción · Recreación</div></div>`,e),a=T('enviado');tl.fromTo(c,{y:-80,scale:.92,opacity:0},{y:0,scale:1,opacity:1,duration:.45,ease:'back.out(1.2)'},a).to(c,{opacity:0,duration:.15},t-.12);
 const R={esc:1.1,x:0,y:40},d=corte(e,t,'isla',R);E('<div style="position:absolute;left:-900px;top:-1400px;width:1800px;height:2800px;transform:translateZ(-240px);background:rgba(120,0,10,.42);mix-blend-mode:multiply"></div>',d.c);luz(e,d,pt(.5,.52,R),760,'255,30,20');mira(d.c,R,t,e.t1+.34,[.52,.52,1.38],[.50,.52,1.0],{ease:'sine.out',giro:[4,-3]});son('tension',t,.4);rotulo(e,'Lo dice el mensaje, nadie lo ha confirmado',{y:235,cuando:'ataque'})});
// 6. Nochebuena: la pluma abierta y Trump prometiendo
const Q6={esc:1.2,x:-60,y:-200};
plano('Pues Trump dijo',{fondo:'navidad',velo:0,camara:1,enc:Q6},(e,T)=>{persona(e,'tr',{x:-225,y:-205,escala:.98});mira(e.c,Q6,e.t0,e.t1+.34,[.44,.52,1.0],[.62,.62,1.14],{ty:0,ease:'sine.inOut'});motas(e,60,{v:120,r:9,a:.75,col:['#ffffff','#eef4ff']});rotulo(e,'24 de diciembre: «Lo voy a firmar»',{y:250,cuando:'Nochebuena'});son('campanas',T('Nochebuena')-.1,.35)});
// 7. El botón del veto, lleno de polvo → el presentador, de brazos cruzados
const Q7={esc:1.2,x:0,y:-200};
plano('puede vetarla',{fondo:'veto',velo:0,camara:1,seco:1,enc:Q7},(e,T)=>{const t=T('pero se cruza')-.05;mira(e.c,Q7,e.t0,t,[.50,.60,1.45],[.50,.54,1.12],{ease:'sine.out'});placa(e,pt(.5,.325,Q7),'VETO',{w:330,h:126,bg:'#c4162c',col:'#fff',t:T('vetarla')});son('impact-medium-hard',T('vetarla'),.35);motas(e,50,{polvo:1,v:-25,r:12,a:.55,col:['#e8eef5']});
 const d=corte(e,t,'veto',Q7),p=persona(d,'pcr',{y:-245,x:0});mira(d.c,Q7,t,e.t1+.34,[.58,.5,1.1],[.46,.5,1.03],{ty:0});entra(p,t,1);son('pop-medium-in',t+.1,.25)});
// 8. La ley entra sola, con sus patitas
const Q8={esc:1.14,x:0,y:-150};
plano('el 1 de enero',{fondo:'puerta',velo:0,camara:1,enc:Q8},(e,T)=>{const t=T('la ley entra')-.05;mira(e.c,Q8,e.t0,t,[.50,.34,1.0],[.50,.50,1.14],{ease:'power1.in'});mira(e.c,Q8,t,e.t1+.34,[.50,.50,1.14],[.50,.63,1.9],{ease:'power2.out'});titulo(e,'ENTRA <em>SOLA</em>',{cuando:'entra',tam:220});son('puerta',e.t0+.1,.4);rotulo(e,'1 de enero de 2027',{y:450,cuando:'enero'})});
// 9. El pupitre con la corbata → el examen sin nombre
const Q9={esc:1.2,x:0,y:-190};
plano('que Trump es',{fondo:'aula',velo:0,camara:1,seco:1,enc:Q9},(e,T)=>{const t=T('que no firma')-.05;mira(e.c,Q9,e.t0,t,[.62,.44,1.0],[.38,.66,1.55],{ease:'sine.inOut'});motas(e,40,{polvo:1,v:-30,r:11,a:.5,col:['#fff0d0']});son('campanas',e.t0+.1,.2);
 const R={esc:1.04,x:0,y:0},d=corte(e,t,'aula_2',R),h=T('suspendan')+.05,g=grupo(d,{...pt(.465,.41,R),z:-280});E('<div style="position:absolute;left:-355px;top:-215px;width:710px;color:#1c2230"><div style="font:900 74px/1 Inter;text-align:center">EXAMEN</div><div style="margin-top:58px;font:700 46px/1 Inter">Nombre y firma:</div><div style="margin-top:88px;border-bottom:6px solid #1c2230"></div></div>',g);
 const s=E('<svg width="900" height="260" viewBox="0 0 900 260" style="position:absolute;left:-450px;top:-65px;overflow:visible"><path d="M110 120C120 20 780 -10 820 110S560 250 330 225S40 190 130 70" fill="none" stroke="#d3142f" stroke-width="13" stroke-linecap="round"/></svg>',g).firstChild;s.style.strokeDasharray=2300;const k=T('firma')+.02;tl.fromTo(s,{strokeDashoffset:2300},{strokeDashoffset:0,duration:.6,ease:'power1.inOut'},k);son('writing-marker-draw',k,.4);
 mira(d.c,R,t,T('para que'),[.50,.40,1.3],[.47,.42,1.42],{ease:'sine.out',giro:[-3,0]});mira(d.c,R,T('para que'),h+.5,[.47,.42,1.42],[.52,.48,1.06],{ease:'power2.inOut'});sello(e,'SIN FIRMAR',{x:540,y:330,cuando:'suspendan',tam:185,giro:-6});golpe(e,h)});
''',encoding="utf-8")
