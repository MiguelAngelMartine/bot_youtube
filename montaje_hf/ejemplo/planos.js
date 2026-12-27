/* EJEMPLO: el Short de la superapp de Laporta (Grada 47), el modelo aprobado por el usuario el 27-dic-2026. */
const PUERTAS=m=>{E('<div class="mk"></div>',m.pt);E('<div class="et">PUERTA DE ENTRADA</div>',m.pt);E('<div class="bt">ENTRAR</div>',m.pt);
 for(const l of 'id')m[l]=E(`<div class="hj ${l}"><i style="top:22px;height:182px"></i><i style="top:226px;height:134px"></i><i style="top:382px;height:182px"></i><b></b></div>`,m);gsap.set([m.i,m.d],{z:35});return m};
const APP={titulo:'SUPERAPP',sub:'Todo el club en una sola aplicación'};
// 1. Arranque: título ya puesto en el primer fotograma y el juzgado llenándose
plano('Nueva',{fondo:'juzgado',velo:.3,zoom:[60,0]},e=>{muro(e,{hasta:'Barcelona'});titulo(e,'NUEVA<br>DENUNCIA<br><em>AL BARÇA</em>',{tam:190})});
// 2. La idea: el objeto del que va todo
plano('Y esta vez',{fondo:'cesped',velo:.12},(e,T)=>{persona(e,'senala',{lugar:'izq',escala:.94});const m=PUERTAS(movil(e,APP));gsap.set(m,{y:-110,z:110});
 tl.fromTo(m,{x:1150,rotationY:-130,scale:.86},{x:236,rotationY:-20,scale:.86,duration:1.4,ease:'power2.out'},T('vez')-.4).to(m,{rotationY:-10,duration:2.2,ease:'sine.inOut'},T('vez')+1);son('whoosh-medium-soft',T('vez')-.4,.35);titulo(e,'LA <em>SUPERAPP</em>',{cuando:'superaplicación',tam:190})});
// 3. La cita, un solo plano
plano('la puerta de entrada',{fondo:'suite',velo:.18,zoom:[0,90]},e=>{persona(e,'laporta');cita(e,'la puerta de entrada al universo digital del Barça',{nombre:'Joan Laporta',cargo:'Presidente del FC Barcelona',fuente:'según Crónica Global'})});
// 4. La metáfora hecha imagen: se abre la puerta y al otro lado está el juzgado (código propio)
plano('Pues esa puerta',{zoom:[0,0]},(e,T)=>{const W=grupo(e);E(`<div class="bg" style="background-image:url(${IMG.juzgado.src});transform:translate3d(0,49px,-560px)"></div>`,W);
 E(`<div style="position:absolute;left:-1000px;top:-1000px;width:2000px;height:2000px;transform:translate3d(0,49px,0) scale(4);background:radial-gradient(330px 430px at 880px 880px,#1a48cc 0,transparent 72%),radial-gradient(330px 430px at 1130px 1130px,#a81246 0,transparent 72%),#0a0e28;clip-path:path(evenodd,'M0 0H2000V2000H0ZM958.5 926H1041.5V1074H958.5Z')"></div>`,W);
 const m=PUERTAS(movil(W,APP));m.querySelectorAll('.capa').forEach(c=>c.style.clipPath="path(evenodd,'M0 0H530V1060H0ZM99 283H431V875H99Z')");m.pt.style.clipPath="path(evenodd,'M0 0H496V1026H0ZM82 266H414V858H82Z')";const a=e.t0+.3;
 tl.fromTo(m.i,{rotationY:0},{rotationY:104,duration:1.05,ease:'sine.inOut'},a).fromTo(m.d,{rotationY:0},{rotationY:-104,duration:1.05,ease:'sine.inOut'},a);son('whoosh-medium-soft',a,.4);
 tl.fromTo(W,{z:220,rotationY:-10,rotationX:2,y:0},{z:290,rotationY:-3,rotationX:0,y:0,duration:.6,ease:'none'},e.t0).to(W,{z:930,rotationY:0,y:-49,duration:e.t1-e.t0-.6,ease:'sine.inOut'},e.t0+.6)});
// 5. El documento, con lo importante marcado
plano('donde el empresario',{fondo:'juzgado',velo:.45,zoom:[-30,90]},e=>{const p=papel(e,{cabecera:'DEMANDA CIVIL',lineas:[{e:'CONTRA',v:'FC BARCELONA',tam:74},{e:'RECLAMA',v:'El empresario del encargo',tam:48},{e:'CLÁUSULA DEL CONTRATO',v:'9.000.000 €',tam:92,rojo:1,marca:'cláusula'}],pie:'Recreación con los datos de Crónica Global'});sello(p,'SIN SENTENCIA',{x:430,y:870,cuando:'Crónica Global',tam:84})});
// 6. El choque: las cantidades, a escala real
plano('Y según fuentes',{fondo:'juzgado',velo:.32,zoom:[-60,10]},e=>{persona(e,'laporta',{x:285,escala:.88,z:-60});pila(e,12,{x:-275,cuando:'sostiene'});pila(e,2,{x:255,z:70,cuando:'ofrece',paso:.27});titulo(e,'<em>12</em> CONTRA <u>2</u>',{cuando:'doce millones'});rotulo(e,'Según fuentes citadas por Crónica Global')});
// 7-9
plano('Y ni en la tienda',{fondo:'suite',velo:.3,zoom:[0,50]},e=>{persona(e,'hombros',{lugar:'izq',y:-190});etiqueta(e,{antes:'12 M€',ahora:'2 M€',tacha:'rebajas',cuando:'doce'})});
plano('Pero el Barça',{fondo:'prensa',velo:.62,zoom:[-30,60]},e=>{const p=papel(e,{cabecera:'CONTRATO',giro:2,lineas:[{e:'OBJETO',v:'Superaplicación del club',tam:46},{e:'SEGÚN EL CLUB, LA EMPRESA CUMPLIÓ',v:'✕ Plazos',tam:62},{v:'✕ Requisitos',tam:62},{v:'✕ Condiciones',tam:62}],pie:'Recreación · versión del FC Barcelona'});sello(p,'INCUMPLIDO',{x:560,y:840,cuando:'incumplió',tam:104,giro:-8})});
plano('Y para el club',{fondo:'juzgado',velo:.6,zoom:[-40,30],giro:[-8,5]},e=>{cifra(e,'9.000.000 €',{color:'#fff',tachada:'en ningún caso'});rotulo(e,'Versión del FC Barcelona',{y:560,rojo:1});sello(e,'«EN NINGÚN CASO»',{y:1080,cuando:'caso',tam:112,giro:-4})});
// 10. Remate: la palanca baja justo al decir «palanca» (objeto propio) y se queda en pantalla
plano('Así que tranquilo',{fondo:'obras',velo:.28},(e,T)=>{persona(e,'brazos',{lugar:'izq'});const m=PUERTAS(movil(e,APP));gsap.set(m,{x:235,y:-230,z:20,scale:.6});tl.fromTo(m,{rotationY:-26},{rotationY:-12,duration:3.2,ease:'sine.inOut'},e.t0);cartel(e,'SE VENDE',{x:205,y:-190,giro:-10,cuando:'venderla'});
 const g=grupo(e,{x:215,y:610,z:240,s:.9});g.innerHTML='<div class="brazo"></div><div class="base"></div>';const t=T('palanca');tl.fromTo(g.firstChild,{rotation:-48},{rotation:14,duration:.42,ease:'power2.in'},t-.16);golpe(e,t+.26);titulo(e,'OTRA <em>PALANCA</em>',{cuando:'palanca',tam:205})});
