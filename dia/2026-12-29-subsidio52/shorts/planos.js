musica('sobria');
// 1. Una calle de Navarra → la torre de monedas, con de qué es la mayor parte y quién lo publica
const Q1={esc:1.1};
plano('En Navarra una',{fondo:'navarra',velo:0,camara:1,enc:Q1},(e,T)=>{const t=T('recibe')-.05;mira(e.c,Q1,0,t,[.50,.42,1.0],[.50,.50,1.14],{ease:'sine.out'});titulo(e,'<em>4.060 €</em>',{tam:250});
 const R={esc:1.08,x:0,y:60},d=corte(e,t,'monedas',R);mira(d.c,R,t,e.t1+.34,[.50,.56,1.0],[.50,.50,1.16],{ease:'sine.inOut'});son('monedas',T('4.060'),.4);
 etiq(e,'LA MAYOR PARTE, POR ACOGER A DOS MENORES',470,{bg:'#17122a',tam:58,giro:0,t:T('marroquí')});etiq(e,'SEGÚN EL ESPAÑOL',570,{bg:'#fff',col:'#17122a',tam:58,giro:0,t:T('según')})});
// 2. El taller de toda la vida → las botas gastadas
const Q2={esc:1.1};
plano('Pero imagina',{fondo:'taller',velo:0,camara:1,enc:Q2},(e,T)=>{const t=T('desde los')-.05;mira(e.c,Q2,e.t0,t,[.50,.46,1.25],[.50,.55,1.0],{ease:'sine.out'});
 const R={esc:1.1,x:0,y:60},d=corte(e,t,'botas',R);mira(d.c,R,t,e.t1+.34,[.46,.54,1.0],[.60,.54,1.3],{ease:'sine.inOut'});etiq(e,'DESDE LOS 18 AÑOS',230,{bg:'#ffcd17',col:'#17122a',tam:118,t:T('18')});son('impact-medium-hard',T('18'),.3)});
// 3. El despertador de noche → la cafetera antes de amanecer
const Q3={esc:1.14,x:0,y:-120};
plano('Y que has',{fondo:'desp',velo:0,camara:1,seco:1,enc:Q3},(e,T)=>{const t=T('toda tu')-.05;mira(e.c,Q3,e.t0,t,[.55,.56,1.25],[.62,.59,1.7],{ease:'sine.inOut'});son('reloj',e.t0+.1,.35);
 const R={esc:1.1,x:0,y:-60},d=corte(e,t,'cafe',R);mira(d.c,R,t,e.t1+.34,[.42,.50,1.0],[.62,.56,1.2],{ease:'sine.out'});son('burbujas',t+.1,.25)});
// 4. La fábrica cerrada y la caja en la calle → el reloj sin arena
const Q4={esc:1.1,x:0,y:-120};
plano('Y por desgracia',{fondo:'fabrica',velo:0,camara:1,enc:Q4},(e,T)=>{const t=T('y con el paro')-.05;mira(e.c,Q4,e.t0,t,[.50,.38,1.15],[.58,.70,1.3],{ease:'sine.inOut'});son('puerta',e.t0+.3,.35);const et=etiq(e,'A LOS 52 AÑOS',230,{tam:135,t:T('52')});tl.set(et,{opacity:0},t);
 const R={esc:1.1,x:0,y:-40},d=corte(e,t,'reloj',R);mira(d.c,R,t,e.t1+.34,[.50,.40,1.3],[.50,.52,1.0],{ease:'sine.out'});etiq(e,'PARO AGOTADO',230,{bg:'#17122a',tam:135,t:T('paro')})});
// 5. La sala vacía → el teléfono con telarañas
const Q5={esc:1.1};
plano('Y a esa edad',{fondo:'espera',velo:0,camara:1,seco:1,enc:Q5},(e,T)=>{const t=T('casi nadie')+.1;mira(e.c,Q5,e.t0,t,[.40,.60,1.0],[.52,.50,1.25],{ease:'sine.out'});
 const R={esc:1.1,x:0,y:-60},d=corte(e,t,'tel',R);mira(d.c,R,t,e.t1+.34,[.50,.52,1.0],[.52,.54,1.35],{ease:'sine.inOut'});son('viento',t,.25)});
// 6. El presentador pregunta → la cartera vacía
const Q6={esc:1.12,x:0,y:40};
plano('¿Sabes lo que',{fondo:'taller',velo:0,camara:1,enc:Q6},(e,T)=>{const t=T('te quedan')-.08,p=persona(e,'pma',{y:-240});mira(e.c,Q6,e.t0,t,[.50,.52,1.0],[.50,.52,1.08],{ty:0});entra(p,e.t0+.05,-1);son('pop-medium-in',e.t0+.1,.25);
 const R={esc:1.1,x:0,y:40},d=corte(e,t,'cartera',R);mira(d.c,R,t,e.t1+.34,[.50,.52,1.0],[.52,.53,1.3],{ease:'sine.out'});titulo(e,'<em>480 €</em>',{cuando:'480',tam:270});son('impact-heavy-hard',T('480'),.4)});
// 7. Las dos torres, frente a frente
const Q7={esc:1.12,x:0,y:-190};
plano('Sí, lo has oído',{fondo:'torres',velo:0,camara:1,seco:1,enc:Q7},(e,T)=>{mira(e.c,Q7,e.t0,e.t1+.34,[.50,.58,1.0],[.50,.58,1.07],{ease:'sine.inOut'});
 const lado=(x,cifra,sub,bg,col,t,s)=>{const g=E(`<div data-r="cartel" style="position:absolute;left:${x}px;top:215px;width:480px;text-align:center"><div style="font:400 165px/1 Bangers;color:${col};letter-spacing:2px;text-shadow:0 8px 0 #17122a,0 14px 30px rgba(0,0,0,.6);white-space:nowrap">${cifra}</div><div style="display:inline-block;margin-top:12px;padding:12px 20px 6px;border-radius:12px;background:${bg};color:#fff;font:400 58px/1.12 Bangers;letter-spacing:1px;box-shadow:0 12px 26px rgba(0,0,0,.5)">${sub}</div></div>`,e);tl.fromTo(g,{scale:1.25,opacity:0},{scale:1,opacity:1,duration:.25,ease:'power2.in'},t)};
 lado(45,'4.060 €','LA MAYOR PARTE,<br>POR ACOGER A<br>DOS MENORES','#17122a','#fff',e.t0+.15);lado(555,'480 €','TRAS MÁS DE<br>30 AÑOS<br>COTIZANDO','#c4162c','#ffcd17',T('480')-.1);son('monedas',e.t0+.2,.35);son('impact-medium-hard',T('480'),.4)});
// 8. Las facturas y el contador → la nevera casi vacía
const Q8={esc:1.12,x:0,y:-60};
plano('Y paga con eso',{fondo:'fact',velo:0,camara:1,enc:Q8},(e,T)=>{const t=T('y a ver')-.05;mira(e.c,Q8,e.t0,t,[.45,.72,1.2],[.66,.32,1.25],{ease:'sine.inOut'});son('monedas',T('alquiler'),.25);
 const R={esc:1.1,x:0,y:-40},d=corte(e,t,'nevera',R);mira(d.c,R,t,e.t1+.34,[.50,.50,1.0],[.44,.46,1.7],{ease:'sine.inOut'});son('puerta',t+.05,.35)});
// 9. La plaza, la bandera y la pregunta
const Q9={esc:1.1};
plano('Pues sí',{fondo:'plaza',velo:0,camara:1,enc:Q9},(e,T)=>{const k=T('¿Qué opinas'),c=pt(.86,.30,Q9);bandera(e,'be',{x:c.x-330,y:c.y,z:-285,w:300,palo:1050,gr:12,vuelo:20});const p=persona(e,'pcr',{y:-200,x:-120});mira(e.c,Q9,e.t0,k,[.50,.50,1.0],[.50,.50,1.08],{ty:0});entra(p,e.t0+.05,-1);titulo(e,'¿QUÉ <em>OPINAS?</em>',{cuando:'¿Qué opinas',tam:215});golpe(e,k)});
