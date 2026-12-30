musica('ironica');
// Importe de cada ayuda, en grande, con su nombre completo debajo
const importe=(e,num,nom,t,sub)=>{const g=E(`<div data-r="cartel" style="position:absolute;left:0;top:185px;width:1080px;text-align:center"><div style="font:400 240px/1 Bangers;letter-spacing:3px;color:#ffcd17;-webkit-text-stroke:20px #17122a;paint-order:stroke fill;filter:drop-shadow(0 16px 22px rgba(0,0,0,.6));white-space:nowrap">${num}</div></div>`,e);tl.fromTo(g,{scale:2.1,opacity:0},{scale:1,opacity:1,duration:.24,ease:'power3.in'},t);son('impact-heavy-hard',t+.22,.4);
 const n=E(`<div data-r="cartel" style="position:absolute;left:0;top:470px;width:1080px;text-align:center"><div style="display:inline-block;padding:14px 30px 6px;border-radius:12px;background:#17122a;color:#fff;font:400 68px/1.12 Bangers;letter-spacing:1.5px;box-shadow:0 14px 28px rgba(0,0,0,.55)">${nom}${sub?`<div style="font:400 44px/1.25 Bangers;color:#ffcd17">${sub}</div>`:''}</div></div>`,e);tl.fromTo(n,{y:60,opacity:0},{y:0,opacity:1,duration:.3,ease:'power3.out'},t+.6)};
// El sello rojo que cae al final de cada situación
const paga=(e,t,x=540,y=880,tam=300,rot=-12)=>{const d=E(`<div data-r="sello" style="position:absolute;left:${x}px;top:${y}px;padding:${tam*.1}px ${tam*.18}px 0;border:${tam*.075}px solid #e0142c;border-radius:${tam*.12}px;color:#e0142c;background:rgba(255,250,242,.93);font:400 ${tam}px/1.02 Bangers;letter-spacing:${tam*.04}px;white-space:nowrap;box-shadow:0 22px 50px rgba(0,0,0,.65)">PAGA</div>`,e);gsap.set(d,{xPercent:-50,yPercent:-50,rotation:rot});tl.fromTo(d,{scale:3.4,opacity:0,rotation:rot-14},{scale:1,opacity:1,rotation:rot,duration:.17,ease:'power4.in'},t-.17);tl.to(d,{scale:1.05,duration:.06},t).to(d,{scale:1,duration:.1},t+.06);son('impact-heavy-hard',t-.02,.6)};
const van=(e,num,t)=>etiq(e,'YA VAN '+num,200,{bg:'#ffcd17',col:'#17122a',tam:112,giro:0,t});
// 1. La montaña de oro → la hucha rota → el regalo → el barco por el Estrecho
const Q1={esc:1.12};
plano('Más de 2 millones',{fondo:'monton',velo:0,camara:1,enc:Q1},(e,T)=>{const a=T('y los has')-.05,b=T('Porque el')-.12,c=T('a proyectos')-.08;mira(e.c,Q1,0,a,[.50,.62,1.35],[.50,.50,1.0],{ease:'power2.out'});titulo(e,'2 <em>MILLONES</em>',{tam:260});son('monedas',.1,.45);
 const f=etiq(e,'A FONDO PERDIDO',480,{tam:118,t:T('a fondo')});tl.set(f,{opacity:0},a);
 const R={esc:1.12,x:0,y:-60},d=corte(e,a,'hucha',R),p=persona(d,'pse',{y:-240,x:-250});mira(d.c,R,a,b,[.40,.50,1.04],[.40,.51,1.1],{ty:0});entra(p,a,1);const h=etiq(e,'LOS HAS PUESTO TÚ',480,{bg:'#17122a',tam:112,t:a+.15});tl.set(h,{opacity:0},b);
 const S={esc:1.12},g=corte(e,b,'regalo',S);mira(g.c,S,b,c,[.50,.52,1.0],[.50,.55,1.25],{ease:'sine.inOut'});son('pop-large-in',b+.05,.35);
 const U={esc:1.12},k=corte(e,c,'barco',U);mira(k.c,U,c,e.t1+.34,[.40,.56,1.2],[.56,.50,1.0],{ease:'sine.out'});etiq(e,'PARA MARRUECOS',480,{tam:118,t:c+.2})});
// 2. 440.000: la consulta con lazo
const Q2={esc:1.12,x:0,y:60};
plano('Pues 440.000',{fondo:'consulta',velo:0,camara:1,seco:1,enc:Q2},(e,T)=>{mira(e.c,Q2,e.t0,e.t1+.34,[.42,.56,1.3],[.54,.58,1.0],{ease:'sine.inOut'});importe(e,'440.000 €','SALUD SEXUAL Y REPRODUCTIVA<br>DE MIGRANTES EN MARRUECOS',T('440.000'))});
// 3. Con fiebre en el mostrador → el termómetro. PAGA
const Q3={esc:1.12,x:0,y:-40};
plano('Pero si eres',{fondo:'fiebre',velo:0,camara:1,seco:1,enc:Q3},(e,T)=>{const t=T('trabajar')-.05;mira(e.c,Q3,e.t0,t,[.50,.52,1.0],[.50,.58,1.3],{ease:'sine.inOut'});van(e,'440.000 €',e.t0+.25);
 const R={esc:1.1},d=corte(e,t,'fiebre_2',R);mira(d.c,R,t,e.t1+.34,[.50,.50,1.0],[.50,.52,1.2],{ease:'sine.out'});paga(e,e.t1-.72)});
// 4. 450.000: el atril de oro
const Q4={esc:1.12};
plano('Luego sueltan',{fondo:'atril',velo:0,camara:1,seco:1,enc:Q4},(e,T)=>{mira(e.c,Q4,e.t0,e.t1+.34,[.50,.72,1.3],[.50,.52,1.0],{ease:'sine.out'});importe(e,'450.000 €','LIDERAZGO POLÍTICO DE LAS<br>MUJERES EN MARRUECOS',T('450.000'));motas(e,36,{r:15,v:300,a:.8,col:['#ffd23c','#f3d27a','#fff1c0']});son('aplauso',e.t0+.1,.3)});
// 5. Enterrado en facturas → la carta clavada. PAGA
const Q5={esc:1.12};
plano('Y a ti te',{fondo:'facturas',velo:0,camara:1,seco:1,enc:Q5},(e,T)=>{const t=T('de facturas')-.05;mira(e.c,Q5,e.t0,t,[.50,.70,1.35],[.50,.45,1.0],{ease:'power2.out'});van(e,'890.000 €',e.t0+.25);
 const R={esc:1.1},d=corte(e,t,'facturas_2',R);mira(d.c,R,t,e.t1+.34,[.50,.52,1.0],[.50,.55,1.22],{ease:'sine.out'});paga(e,e.t1-.72)});
// 6. 800.000: Tánger → el aula con lazo
const Q6={esc:1.12};
plano('También ponen',{fondo:'tanger',velo:0,camara:1,seco:1,enc:Q6},(e,T)=>{const t=T('empoderamiento')-.05;mira(e.c,Q6,e.t0,t,[.36,.56,1.2],[.60,.54,1.05],{ease:'sine.inOut'});importe(e,'800.000 €','CUIDADOS, ESCUELA INCLUSIVA<br>Y EMPODERAMIENTO DE LAS MUJERES',T('800.000'),'REGIÓN DE TÁNGER · PAGOS DE 2026 A 2028 · BOE');
 const R={esc:1.12,x:0,y:60},d=corte(e,t,'escuela',R);mira(d.c,R,t,e.t1+.34,[.68,.30,1.4],[.62,.34,1.25],{ease:'sine.out'})});
// 7. La ventanilla cerrada → la persiana encadenada. PAGA
const Q7={esc:1.12};
plano('Pero si Hacienda',{fondo:'ventanilla',velo:0,camara:1,seco:1,enc:Q7},(e,T)=>{const t=T('y si le')-.05;mira(e.c,Q7,e.t0,t,[.50,.48,1.0],[.50,.44,1.3],{ease:'sine.inOut'});van(e,'1.690.000 €',e.t0+.25);son('viento',e.t0,.2);
 const R={esc:1.12},d=corte(e,t,'persiana',R);mira(d.c,R,t,e.t1+.34,[.50,.50,1.0],[.50,.52,1.3],{ease:'power2.out'});son('puerta',t,.5);paga(e,e.t1-.6)});
// 8. 375.200: las redes en la niebla → la nube en el vaso
const Q8={esc:1.12};
plano('Y dan 375.200',{fondo:'nube_2',velo:0,camara:1,seco:1,enc:Q8},(e,T)=>{const t=T('llamado')+.1;mira(e.c,Q8,e.t0,t,[.40,.56,1.25],[.58,.54,1.0],{ease:'sine.inOut'});importe(e,'375.200 €','«BEBIENDO LAS NUBES»',T('375.200'),'AGUA DE LA NIEBLA PARA COMUNIDADES AGRÍCOLAS');
 const R={esc:1.12,x:0,y:60},d=corte(e,t,'nube',R);mira(d.c,R,t,e.t1+.34,[.50,.38,1.3],[.50,.40,1.45],{ease:'sine.out'});son('burbujas',t+.1,.35)});
// 9. La tienda inundada → con el agua al cuello. PAGA
const Q9={esc:1.12,x:0,y:-30};
plano('Pues tú con',{fondo:'agua',velo:0,camara:1,seco:1,enc:Q9},(e,T)=>{const t=T('al cuello')-.05;mira(e.c,Q9,e.t0,t,[.50,.50,1.0],[.50,.55,1.2],{ease:'sine.in'});van(e,'2.065.200 €',e.t0+.25);son('burbujas',e.t0,.35);
 const R={esc:1.12,x:0,y:-30},d=corte(e,t,'agua_2',R);mira(d.c,R,t,e.t1+.34,[.50,.50,1.0],[.50,.47,1.35],{ease:'sine.inOut',giro:[-1.5,1.5]});paga(e,e.t1-.72,540,1060,250)});
// 10. La sartén → la hucha rota con los cuatro sellos
const Q10={esc:1.12};
plano('Y te fríen',{fondo:'sarten',velo:0,camara:1,seco:1,enc:Q10},(e,T)=>{const t=T('y no llegas')-.05;mira(e.c,Q10,e.t0,t,[.50,.48,1.0],[.50,.58,1.35],{ease:'sine.inOut'});motas(e,46,{polvo:1,v:-420,r:16,a:.9,col:['#ffb347','#ff7a1a','#ffe08a']});son('burbujas',e.t0+.05,.5);
 const R={esc:1.12,x:0,y:-60},d=corte(e,t,'hucha',R);mira(d.c,R,t,e.t1+.34,[.50,.56,1.35],[.50,.56,1.15],{ease:'sine.out'});[[300,330,-14],[770,430,9],[290,610,7],[790,690,-10]].forEach((q,i)=>paga(e,t+.3+i*.17,q[0],q[1],170,q[2]))});
// 11. Los sillones → el bolsillo con candado
const Q11={esc:1.12,x:0,y:30};
plano('¿Crees que si',{fondo:'escanos',velo:0,camara:1,enc:Q11},(e,T)=>{const t=T('saliera')-.05,k=T('así');const p=persona(e,'pcr',{y:-240});mira(e.c,Q11,e.t0,t,[.50,.52,1.0],[.50,.52,1.06],{ty:0});entra(p,e.t0+.05,-1);
 const R={esc:1.12,x:0,y:60},d=corte(e,t,'bolsillo',R);mira(d.c,R,t,k,[.50,.50,1.0],[.50,.54,1.3],{ease:'power2.inOut'});mira(d.c,R,k,e.t1,[.50,.54,1.3],[.50,.54,1.36],{ease:'sine.out'});titulo(e,'¿DE SU<br><em>BOLSILLO?</em>',{cuando:'bolsillo',tam:235});son('puerta',T('bolsillo'),.4);golpe(e,k)});
