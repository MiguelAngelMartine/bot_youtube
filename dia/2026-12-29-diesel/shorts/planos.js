musica('ironica');
const placa=(d,p,txt,o={})=>{const w=o.w||300,h=o.h||96,g=grupo(d,{...p,z:-250,rz:o.rz||0,ry:o.ry||0}),q=E(`<div data-r="cartel" style="position:absolute;left:${-w/2}px;top:${-h/2}px;width:${w}px;height:${h}px;border-radius:${o.r??10}px;background:${o.bg||'linear-gradient(#fffaf0,#e6dcc6)'};color:${o.col||'#17122a'};text-align:center;white-space:nowrap;font:400 ${o.tam||Math.min(h*.78,(w-24)/txt.length*2.2)}px/${h*1.06}px Bangers;letter-spacing:2px;${o.sin?'':'box-shadow:0 12px 20px rgba(0,0,0,.5);'}${o.css||''}">${txt}</div>`,g);
 if(o.t!==undefined)tl.fromTo(q,{scale:1.5,opacity:0},{scale:1,opacity:1,duration:.22,ease:'power2.in'},o.t-.2);return q};
// 1. La gasolinera en calma → el gato y el vaso, que ni se mueve
const Q1={esc:1.1};
plano('Marruecos nos ha',{fondo:'gaso',velo:0,camara:1,enc:Q1},(e,T)=>{const t=T('aquí no ha')-.05;mira(e.c,Q1,0,t,[.50,.54,1.0],[.50,.60,1.16],{ty:0,ease:'sine.out'});titulo(e,'SIN SU <em>DIÉSEL</em>',{tam:230});son('impact-medium-hard',.08,.3);son('pajaros',.3,.15);
 const R={esc:1.06},d=corte(e,t,'gaso_2',R);mira(d.c,R,t,e.t1+.34,[.50,.56,1.0],[.54,.60,1.32],{ease:'sine.inOut'})});
// 2. La manguera con telarañas en el muelle → el atril sin nadie
const Q2={esc:1.1,x:0,y:-60};
plano('Y dejó de llegar',{fondo:'muelle',velo:0,camara:1,seco:1,enc:Q2},(e,T)=>{const t=T('sin que el Gobierno')-.05;mira(e.c,Q2,e.t0,t,[.62,.60,1.0],[.42,.70,1.30],{ease:'sine.inOut'});const et=etiq(e,'ESTE VERANO',230,{bg:'#ffcd17',col:'#17122a',tam:130,t:T('este verano')});tl.set(et,{opacity:0},t);son('viento',e.t0,.2);
 const R={esc:1.12,x:0,y:40},d=corte(e,t,'atril',R),c=pt(.16,.44,R);bandera(d,'bm',{x:c.x,y:c.y,z:-285,w:300,palo:700,gr:12,vuelo:10});mira(d.c,R,t,e.t1+.34,[.50,.52,1.0],[.52,.53,1.5],{ease:'sine.inOut'});etiq(e,'SIN EXPLICACIÓN',230,{tam:128,t:T('explique')+.1});son('impact-medium-hard',T('explique')+.1,.3)});
// 3. Menudo disgusto: los pañuelos y el retrato → la garrafa, que ni es suya
const Q3={esc:1.12,x:0,y:-20};
plano('Pero qué disgusto',{fondo:'disgusto',velo:0,camara:1,enc:Q3},(e,T)=>{const t=T('ni siquiera')-.05;mira(e.c,Q3,e.t0,t,[.42,.60,1.0],[.68,.50,1.5],{ease:'power2.inOut'});const c=pt(.88,.56,Q3);titila(e,c.x,c.y,260);son('campanas',T('disgusto')-.1,.25);
 const R={esc:1.06,x:0,y:-120},d=corte(e,t,'garrafa',R),p=pt(.512,.60,R),k=T('siquiera')+.05;mira(d.c,R,t,e.t1+.34,[.50,.56,1.0],[.51,.58,1.2],{ease:'sine.out'});
 placa(d,{x:p.x,y:p.y-70},'HECHO',{w:300,h:120,sin:1,bg:'transparent',tam:104,rz:-2,col:'#3a2a18',t:k-.1});placa(d,{x:p.x,y:p.y+45},'EN OTRO',{w:300,h:110,sin:1,bg:'transparent',tam:92,rz:-2,col:'#c4162c',t:k});placa(d,{x:p.x,y:p.y+150},'SITIO',{w:300,h:120,sin:1,bg:'transparent',tam:104,rz:-2,col:'#c4162c',t:k+.1});son('writing-marker-draw',k-.1,.35)});
// 4. La refinería cerrada, con cigüeñas y cabras → el candado
const Q4={esc:1.12,x:0,y:-60};
plano('Porque el diésel se',{fondo:'ruina',velo:0,camara:1,enc:Q4},(e,T)=>{const t=T('no funciona')-.05;mira(e.c,Q4,e.t0,t,[.50,.30,1.25],[.46,.66,1.05],{ease:'sine.inOut'});son('viento',e.t0,.25);const et=etiq(e,'REFINERÍA',215,{bg:'#17122a',tam:130,t:T('refinerías')});tl.set(et,{opacity:0},t);
 const R={esc:1.08,x:0,y:-60},d=corte(e,t,'ruina_2',R);mira(d.c,R,t,e.t1+.34,[.56,.56,1.0],[.56,.63,1.45],{ease:'sine.out',giro:[-2,1]});etiq(e,'CERRADA DESDE 2015',230,{tam:112,t:t+.25});etiq(e,'LA ÚNICA DE MARRUECOS',385,{bg:'#17122a',tam:74,giro:0,t:t+.4});son('impact-medium-hard',t+.25,.35)});
// 5. España tiene ocho → de cerca, con el presentador
const Q5={esc:1.1,x:0,y:60};
plano('Y España tiene',{fondo:'refi',velo:0,camara:1,seco:1,enc:Q5},(e,T)=>{const t=T('y hace aquí')-.05,c=pt(.56,.545,Q5);mira(e.c,Q5,e.t0,t,[.50,.50,1.0],[.54,.52,1.18],{ease:'sine.out'});bandera(e,'be',{x:c.x,y:c.y,z:-280,w:320,palo:400,gr:12,vuelo:20});titulo(e,'ESPAÑA: <em>OCHO</em>',{cuando:'ocho',tam:220});son('impact-heavy-hard',T('ocho'),.35);
 const R={esc:1.12,x:0,y:-60},d=corte(e,t,'refi_2',R),p=persona(d,'pse',{y:-240,x:60});mira(d.c,R,t,e.t1+.34,[.46,.50,1.0],[.52,.52,1.08],{ty:0});entra(p,t,-1);etiq(e,'CERCA DEL 98 % DEL CONSUMO',430,{bg:'#17122a',tam:74,giro:0,t:T('casi todo')});son('pop-medium-in',t+.1,.25)});
// 6. Que se lo guarde, en su caja fuerte → aquí nadie lo echa de menos
const Q6={esc:1.14,x:-60,y:-20};
plano('Así que ese diésel',{fondo:'caja',velo:0,camara:1,enc:Q6},(e,T)=>{const t=T('que aquí nadie')-.05;mira(e.c,Q6,e.t0,t,[.60,.52,1.0],[.72,.60,1.5],{ease:'sine.inOut'});titulo(e,'QUE SE LO <em>GUARDE</em>',{cuando:'se lo guarde',tam:190});son('puerta',T('guarde'),.4);
 const d=corte(e,t,'gaso',Q1),p=persona(d,'pcr',{y:-240});mira(d.c,Q1,t,e.t1+.34,[.50,.55,1.12],[.50,.55,1.02],{ty:0});entra(p,t,1);son('pop-medium-in',t+.1,.25)});
// 7. El tubo del gas, de España a Marruecos
const Q7={esc:1.16,x:0,y:-40};
plano('Pero el gas',{fondo:'tubo',velo:0,camara:1,enc:Q7},(e,T)=>{const t=T('le llega por')-.05,a=pt(.50,.80,Q7),b=pt(.52,.13,Q7);mira(e.c,Q7,e.t0,t,[.50,.74,1.25],[.50,.36,1.05],{ease:'sine.inOut'});const et=etiq(e,'GAS PARA MARRUECOS',190,{tam:118,t:T('gas')+.1});tl.set(et,{opacity:0},t);son('viento',e.t0,.2);
 const R={esc:1.1},d=corte(e,t,'tubo_2',R);mira(d.c,R,t,e.t1+.34,[.50,.55,1.12],[.50,.44,1.0],{ease:'sine.out',giro:[2,-1]});etiq(e,'PASA POR ESPAÑA',190,{bg:'#ffcd17',col:'#17122a',tam:128,t:t+.3});son('tone-ding-high',t+.3,.3)});
// 8. La garrafa mal escondida → todos enchufados a la tubería
const Q8={esc:1.12};
plano('Así que nos esconde',{fondo:'cortina',velo:0,camara:1,enc:Q8},(e,T)=>{const t=T('y sigue enchufado')-.05;mira(e.c,Q8,e.t0,t,[.45,.48,1.0],[.64,.64,1.5],{ease:'power2.inOut'});son('whoosh-medium-soft',e.t0+.2,.3);
 const R={esc:1.1},d=corte(e,t,'enchufe',R);mira(d.c,R,t,e.t1+.34,[.50,.50,1.35],[.50,.52,1.0],{ease:'sine.out',giro:[-2,1]});son('burbujas',t+.1,.35)});
// 9. ¿Y si cerramos el grifo?
const Q9={esc:1.14,x:0,y:60};
plano('¿Deberíamos',{fondo:'valvula',velo:0,camara:1,enc:Q9},(e,T)=>{const t=T('también el')-.05,p=persona(e,'pma',{y:-240});mira(e.c,Q9,e.t0,t,[.50,.52,1.0],[.50,.52,1.06],{ty:0});entra(p,e.t0+.05,-1);
 const k=T('grifo'),d=corte(e,t,'valvula',Q9);mira(d.c,Q9,t,k,[.50,.50,1.0],[.50,.50,1.25],{ease:'power2.in'});mira(d.c,Q9,k,e.t1,[.50,.50,1.25],[.50,.50,1.32],{ease:'sine.out'});titulo(e,'¿CERRAMOS<br><em>EL GRIFO?</em>',{cuando:'el grifo',tam:215});golpe(e,k)});
