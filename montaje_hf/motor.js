/* MOTOR DE PLANOS (27-dic-2026, estándar visual: NORMAS §6). El director escribe planos.js con plano(...) y estas piezas.
   Lienzo 1080x1920. Dentro de un plano hay dos sitios donde poner cosas:
   - e.c : el escenario 3D (origen en el centro de la pantalla, x a la derecha, y hacia abajo, z hacia la cámara; 1400 px de foco)
   - e   : la pantalla (textos fijos; x 0-1080, y 0-1920)
   PAL = palabras de la voz [texto, inicio, fin, siguiente]; IMG = imágenes preparadas; CFG = canal y rótulo. */
const tl=gsap.timeline({paused:true}),pelis=document.getElementById('pelis');
const FIN=CFG.fin,INFO={planos:[],titulos:0,golpes:0,citas:[],sonidos:[],figuras:[],calma:[],errores:[]};window.__info=INFO;
const E=(h,p)=>{const d=document.createElement('div');d.innerHTML=h.trim();const x=d.firstChild;p&&p.append(x);return x};
const _n=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^\p{L}\p{N}]+/gu,'');
const _P=PAL.map(p=>_n(p[0]));let _desde=0,_e=null;
const _idx=(frase,ini)=>{const w=frase.split(/\s+/).map(_n).filter(Boolean);for(let i=ini;i<=_P.length-w.length;i++)if(w.every((x,k)=>_P[i+k]===x))return[i,i+w.length-1];return null};
/** T('palabras tal cual se dicen'): segundo en que empieza esa frase (desde el plano actual). T(x,1): en que acaba. */
const T=(frase,fin=0)=>{if(typeof frase==='number')return frase;const r=_idx(frase,_desde);if(!r)throw Error(`no se dice «${frase}» desde el plano ${INFO.planos.length}`);return fin?PAL[r[1]][2]:PAL[r[0]][1]};
/** son(nombre,t,volumen,tono): efecto de canal/sfx (pocos: solo donde algo cae, se marca o se abre) */
const son=(n,t,g=.35,pit=0)=>INFO.sonidos.push([n,+t.toFixed(3),g,pit]);
/** musica('ironica'|'tensa'|'sobria'|'epica'): el carácter de la música; se dice una vez, al principio de planos.js */
const musica=t=>{INFO.musica=t};
/** efectos propios, además de los de canal/sfx: son('burbujas',t), son('aplauso',t), son('campanas',t), son('libro',t), son('puerta',t), son('monedas',t),
    son('reloj',t), son('timbal',t), son('tension',t), son('silbato',t), son('grua',t). Ambientes largos y bajos (.1-.2): son('pajaros',t), son('viento',t), son('sala',t). Elige el que hace de verdad el objeto que se ve */
const _cola=[];
/** plano(desde, opciones, dibuja): el plano empieza cuando la voz dice «desde» (0,3 s antes) y dura hasta el siguiente.
    opciones: fondo (alias de «fondos» o «decorados»; en un decorado, enc:{esc,x,y} lo encuadra), camara:1 (la mueves tú con e.c), seco:1 (entra por corte, sin fundido), velo 0-1 (oscurece), zoom [z0,z1] (acercamiento lento), giro [g0,g1] grados */
const plano=(desde,o,fn)=>_cola.push([desde,o||{},fn]);
function _monta(){
 const ini=[];let k=0;_cola.forEach(([d],i)=>{const r=i===0?[0,0]:_idx(d,k);if(!r)throw Error(`plano ${i+1}: no se dice «${d}» después del plano anterior`);k=r[0]+(i?1:0);ini.push([i===0?0:Math.max(PAL[r[0]][1]-.3,PAL[Math.max(0,r[0]-1)][2]-.05),r[0]])});
 _cola.forEach(([d,o,fn],i)=>{const t0=ini[i][0],t1=i+1<ini.length?ini[i+1][0]:FIN;_desde=ini[i][1];
  const e=E(`<div class="esc" id="p${i+1}"><div class="cam"></div><div class="vin"></div></div>`,pelis);e.c=e.firstChild;e.t0=t0;e.t1=t1;_e=e;
  if(o.fondo){if(!IMG[o.fondo])throw Error(`plano ${i+1}: el fondo «${o.fondo}» no está en imagenes.json`);
   if(IMG[o.fondo].dec){const q=o.enc||{},s=(q.esc||1)*1.03;[-1,1].forEach(l=>E(`<div class="bg" style="background-image:url(${IMG[o.fondo].src});width:${1311.4*s}px;height:${2331.4*s}px;left:${-655.7*s+(q.x||0)+l*(1311.4*s-2)}px;top:${-1165.7*s+(q.y||0)}px;transform:translateZ(-301px) scaleX(-1)"></div>`,e.c));e.dec=E(`<div class="bg" style="background-image:url(${IMG[o.fondo].src});width:${1311.4*s}px;height:${2331.4*s}px;left:${-655.7*s+(q.x||0)}px;top:${-1165.7*s+(q.y||0)}px"></div>`,e.c);e.querySelector('.vin').style.opacity=.5}
   else [[0,1,-300],[-1,-1,-301],[1,-1,-301]].forEach(([l,s,z])=>E(`<div class="bg" style="background-image:url(${IMG[o.fondo].src});left:${-800+l*1598}px;transform:translateZ(${z}px) scaleX(${s})"></div>`,e.c));
   E(`<div class="velo" style="background:rgba(5,7,18,${o.velo??.25})"></div>`,e.c)}
  if(t0>0)tl.set(e,{visibility:'visible'},t0).fromTo(e,{opacity:0},{opacity:1,duration:o.seco?.01:.3,ease:'none'},t0);else gsap.set(e,{visibility:'visible'});
  if(t1<FIN)tl.set(e,{visibility:'hidden'},t1+.34);
  const z=o.zoom||[0,70],g=o.giro||[0,0];if(!o.camara)tl.fromTo(e.c,{z:z[0],rotationY:g[0]},{z:z[1],rotationY:g[1],duration:t1-t0+.34,ease:'none',immediateRender:t0===0},t0);
  INFO.planos.push({n:i+1,desde:d,t0:+t0.toFixed(2),t1:+t1.toFixed(2),fondo:o.fondo||''});
  fn(e,T)});}
/** grupo(e,{x,y,z,rx,ry,rz,s}): caja vacía en el escenario 3D para meter piezas y moverlas juntas (con tl) */
const grupo=(e,o={})=>{const g=E('<div class="g"></div>',e.c||e);gsap.set(g,{x:o.x||0,y:o.y||0,z:o.z||0,rotationX:o.rx||0,rotationY:o.ry||0,rotationZ:o.rz||0,scale:o.s||1});return g};
/** persona(e,alias,{lugar:'centro'|'izq'|'der', escala:1, y:0, z}): figura de medio cuerpo; todas salen con la cabeza del mismo tamaño */
const persona=(e,a,o={})=>{const f=IMG[a];if(!f)throw Error(`la figura «${a}» no está en imagenes.json`);const s=(o.escala||1)*f.k,w=f.w*s,h=f.h*s,x=(o.x??({izq:-215,der:235,centro:0}[o.lugar||'centro']));
 const y=Math.max(o.libre?-9999:1010-h,(o.y??-(f.cerca?640:({centro:300,izq:330,der:330})[o.lugar||'centro']))-(f.py||0)*s);INFO.figuras.push([INFO.planos.length,a,f.persona]);
 const fo=INFO.planos.at(-1).fondo;return E(`<img class="fig" src="${(f.en&&f.en[fo])||f.src}" alt="" data-figura="${f.persona}" data-cara="${f.cara||''}" data-mx="${90/f.w}" data-my="${130/f.h}" style="width:${w}px;left:${x-f.cx*s}px;top:${y}px;transform:translateZ(${o.z||0}px)${o.funde?';-webkit-mask-image:linear-gradient(#000 72%,transparent 97%);mask-image:linear-gradient(#000 72%,transparent 97%)':''}">`,(e.c||e))};
/** objeto(padre,'alias',{x,y,z,alto:700,rx,ry,rz}): foto recortada de imagenes.json «objetos», centrada en (x,y). Devuelve el grupo: dentro se ponen rótulos y se mueve con tl */
const objeto=(p,a,o={})=>{const f=IMG[a];if(!f)throw Error(`el objeto «${a}» no está en imagenes.json`);const s=o.ancho?o.ancho/f.ow:(o.alto||700)/f.oh,g=grupo(p,o),fo=INFO.planos.at(-1).fondo;
 E(`<img src="${(f.en&&f.en[fo])||f.src}" alt="" style="position:absolute;width:${f.w*s}px;height:${f.h*s}px;left:${-f.w*s/2}px;top:${-f.h*s/2}px;max-width:none">`,g);return g};
/** vivo(t0,t1,f): llama a f(segundos desde t0) en cada fotograma, siempre igual para el mismo instante (para partículas, telas, lluvia…). azar(i,j): número fijo 0-1 */
const vivo=(t0,t1,f)=>{const o={get k(){return this._k||0},set k(v){this._k=v;f(v)}};tl.fromTo(o,{k:0},{k:t1-t0,duration:t1-t0,ease:'none',immediateRender:t0===0},t0)};
const azar=(i,j=0)=>{const x=Math.sin(i*127.1+j*311.7+7.3)*43758.5453;return x-Math.floor(x)};
/** lienzo(padre,w,h,{x,y,z}): canvas centrado; devuelve [ctx, elemento]. Se dibuja dentro de vivo() */
const lienzo=(p,w,h,o={})=>{const g=grupo(p,o),c=E(`<canvas width="${w}" height="${h}" style="position:absolute;left:${-w/2}px;top:${-h/2}px;width:${w}px;height:${h}px"></canvas>`,g);return[c.getContext('2d'),c,g]};
/** lluvia(e,{n:150,z,fuerza:.5}) : cae mientras dura el plano */
const lluvia=(e,o={})=>{const W=1500,H=2300,[x]=lienzo(e,W,H,{z:o.z??40});vivo(e.t0,e.t1+.34,t=>{x.clearRect(0,0,W,H);x.lineCap='round';for(let i=0;i<(o.n||150);i++){const v=1700+1300*azar(i,1),l=34+60*azar(i,2),y=((azar(i,3)*(H+200)+v*t)%(H+200))-100,px=(azar(i,4)*(W+300)-.12*y+W)%W;x.strokeStyle=`rgba(205,225,245,${(o.fuerza||.5)*(.25+.6*azar(i,5))})`;x.lineWidth=1.2+1.8*azar(i,6);x.beginPath();x.moveTo(px,y);x.lineTo(px-l*.12,y+l);x.stroke()}})};
/** niebla(e,{color:'170,195,225',y:300,n:7,a:.22}) : jirones que pasan despacio */
const niebla=(e,o={})=>{for(let i=0;i<(o.n||7);i++){const w=700+700*azar(i,1),h=170+200*azar(i,2),g=grupo(e,{y:(o.y??300)+(azar(i,3)-.5)*420,z:o.z??-40});E(`<div style="position:absolute;left:${-w/2}px;top:${-h/2}px;width:${w}px;height:${h}px;background:radial-gradient(closest-side,rgba(${o.color||'170,195,225'},${o.a||.22}),rgba(${o.color||'170,195,225'},0))"></div>`,g);const a=(azar(i,4)-.5)*1500,d=(i%2?1:-1)*(120+160*azar(i,5));tl.fromTo(g,{x:a},{x:a+d*(e.t1-e.t0)/2.5,duration:e.t1-e.t0+.34,ease:'none'},e.t0)}};
/** tela(p,'alias',{x,y,z,alto,vuelo:26}): objeto de tela que ondea: quieto arriba, más movimiento abajo. Devuelve el grupo para moverlo */
const tela=(p,a,o={})=>{const f=IMG[a];if(!f)throw Error(`la tela «${a}» no está en «objetos»`);const e=_e,s=(o.alto||900)/f.oh,m=90,W=Math.round(f.w*s+2*m),H=Math.round(f.h*s),[x,c,g]=lienzo(p,W,H,o),im=new Image();im.src=(f.en&&f.en[INFO.planos.at(-1).fondo])||f.src;const P=4;
 const pinta=t=>{if(!im.complete||!im.naturalWidth)return;x.clearRect(0,0,W,H);const k=im.naturalHeight/H;for(let y=0;y<H;y+=P){const u=Math.max(0,(y/H-.3)/.7),A=(o.vuelo||26)*u*u,d=A*Math.sin(y*.011-t*3.1)+A*.45*Math.sin(y*.024-t*4.7+1),an=(W-2*m)*(1+.035*u*Math.sin(t*2.3+y*.008));x.drawImage(im,0,y*k,im.naturalWidth,P*k+1,m+d-(an-(W-2*m))/2,y,an,P+1)}};
 im.onload=()=>pinta(c._t||0);vivo(e.t0,e.t1+.34,t=>{c._t=t;pinta(t)});return g};
/** titila(e,x,y,r,'255,190,90'): luz que parpadea un poco (lámpara, farol), en coordenadas del escenario */
const titila=(e,x,y,r,col='255,190,90',a=.35)=>{const g=grupo(e,{x,y,z:-200}),d=E(`<div style="position:absolute;left:${-r}px;top:${-r}px;width:${2*r}px;height:${2*r}px;background:radial-gradient(closest-side,rgba(${col},${a}),rgba(${col},0));mix-blend-mode:screen"></div>`,g);vivo(e.t0,e.t1+.34,t=>{d.style.opacity=(.62+.2*Math.sin(t*9.7)+.13*Math.sin(t*23.1+1)-(Math.sin(t*2.9)>.94?.5:0)).toFixed(3)})};
/** titulo(e,'TEXTO <em>AMARILLO</em>',{cuando,y:205,tam:200}): letra grande; 4 como mucho por Short */
const titulo=(e,h,o={})=>{const max=Math.max(...h.split(/<br>/).map(x=>x.replace(/<[^>]+>/g,'').length)),tam=Math.min(o.tam||200,Math.floor(2150/max));INFO.titulos++;
 const d=E(`<div class="T" data-r="titulo" style="top:${o.y??205}px;font-size:${tam}px">${h}</div>`,e),t=o.cuando===undefined?e.t0+.15:T(o.cuando);
 if(e.t0===0&&o.cuando===undefined)return d;tl.fromTo(d,{scale:.86,opacity:0},{scale:1,opacity:1,duration:.4,ease:'power2.out'},t);return d};
/** rotulo(e,'Según el club',{y,cuando,rojo}): pastilla pequeña que dice de quién es la versión o la fuente */
const rotulo=(e,h,o={})=>{const d=E(`<div class="pas ${o.rojo?'roj':''}" data-r="rotulo" style="left:540px;top:${o.y??430}px;font-size:${Math.min(o.rojo?42:32,Math.floor((o.rojo?1650:1750)/h.length))}px">${h}</div>`,e);gsap.set(d,{xPercent:-50});
 const t=o.cuando===undefined?e.t0+.3:T(o.cuando);tl.fromTo(d,{opacity:0,y:24},{opacity:1,y:0,duration:.25,ease:'power2.out'},t);return d};
/** sello(padre,'SIN SENTENCIA',{x,y,cuando,tam,giro}): sello rojo. padre = e (pantalla) o un papel/grupo (3D, origen en su centro) */
const sello=(p,h,o={})=>{const d=E(`<div class="sello" data-r="sello" style="left:${o.x??(p===_e?540:0)}px;top:${o.y??(p===_e?1130:270)}px;font-size:${o.tam||104}px">${h}</div>`,p);gsap.set(d,{xPercent:-50,yPercent:-50,rotation:o.giro??-6,z:30});
 const t=o.cuando===undefined?_e.t0+1:T(o.cuando);tl.fromTo(d,{scale:1.6,opacity:0},{scale:1,opacity:1,duration:.28,ease:'power2.in'},t-.2);son('impact-medium-hard',t,.4);return d};
/** cita(e,'texto literal tal cual está en la voz, sin comillas',{nombre,cargo,fuente}): globo con la palabra que suena en amarillo. Va con persona(...) de quien la dice */
const cita=(e,texto,o)=>{const r=_idx(texto,_desde);if(!r)throw Error(`la cita «${texto.slice(0,50)}…» no está tal cual en la voz`);const L=texto.length,tam=L<70?70:L<120?58:L<190?47:40;
 const c=E(`<div class="cita" data-r="cita"><div class="q" style="font-size:${tam}px"></div><div class="n">${o.nombre.toUpperCase()}<small>${[o.cargo,o.fuente].filter(Boolean).join(' · ')}</small></div></div>`,e),q=c.firstChild;gsap.set(c,{left:70,top:o.y??190});
 PAL.slice(r[0],r[1]+1).forEach((p,k,A)=>{const w=(k===0&&!p[0].startsWith('«')?'«':'')+p[0]+(k===A.length-1&&!p[0].includes('»')?'»':'');const s=E(`<span>${w}</span>`,q);q.append(' ');tl.set(s,{color:'#14141c',backgroundColor:'#ffcd17'},p[1]);tl.set(s,{backgroundColor:'rgba(255,205,23,0)'},Math.min(p[3],e.t1+.3))});
 INFO.citas.push({texto,nombre:o.nombre,i:r[0],j:r[1]});INFO.calma.push([+(PAL[r[0]][1]-.3).toFixed(2),+(PAL[r[1]][2]+.2).toFixed(2)]);return c};
/** movil(padre,{titulo,sub,cuerpo}): móvil 3D de 530x1060. cuerpo = HTML dentro de la pantalla (496x1026) */
const movil=(p,o={})=>{const m=E('<div class="mov"></div>',p.c||p);for(let z=0;z<=32;z+=4)E(`<div class="capa ${z==32?'f':(z==8||z==24)?'c':''}" style="transform:translateZ(${z}px)"></div>`,m);
 m.pt=E(`<div class="pant" style="${o.color?`background:${o.color}`:''}"><div class="is"></div><h1 style="font-size:${Math.min(64,Math.floor(820/((o.titulo||'').length||1)))}px">${o.titulo||''}</h1><p>${o.sub||''}</p>${o.cuerpo||''}</div>`,m);return m};
/** papel(e,{cabecera,lineas:[{e:'CONTRA',v:'FC BARCELONA',tam:74,rojo:1,marca:'palabra'}],pie,giro}) : documento que sube a la pantalla. «Recreación» siempre en el pie */
const papel=(e,o)=>{const g=grupo(e);let y=200,h='';const M=[];(o.lineas||[]).forEach((l,k)=>{if(l.e){h+=`<div class="e" style="top:${y}px;font-size:${Math.min(32,Math.floor(1250/l.e.length))}px">${l.e}</div>`;y+=42}
  const tam=Math.min(l.tam||66,Math.floor(1240/Math.max(1,l.v.length)));h+=`<div class="v" style="top:${y}px;font-size:${tam}px;${l.rojo?'color:#d3142f':''}">${l.v}</div>`;if(l.marca)M.push([y-7,tam+16,Math.min(790,l.v.length*tam*.6+50),l.marca]);y+=tam+44});
 const p=E(`<div class="pap" data-r="papel"><h2 style="font-size:${Math.min(66,Math.floor(1240/o.cabecera.length))}px">${o.cabecera}</h2>${h}${M.map(m=>`<div class="mk2" style="position:absolute;left:34px;top:${m[0]}px;width:${m[2]}px;height:${m[1]}px;border:8px solid #d3142f;border-radius:14px"></div>`).join('')}<div class="pie" style="font-size:${Math.min(25,Math.floor(1250/o.pie.length))}px">${o.pie}</div></div>`,g);
 p.querySelectorAll('.mk2').forEach((x,k)=>tl.fromTo(x,{opacity:0},{opacity:1,duration:.35},T(M[k][3])));
 tl.fromTo(g,{y:1500,rotationX:30,rotationZ:4},{y:-20,rotationX:6,rotationZ:o.giro??-2,duration:.8,ease:'power2.out'},e.t0);son('whoosh-medium-soft',e.t0,.3);p.finY=y-600;return p};
/** cifra(e,'9.000.000 €',{y:0,color,tam,cuenta,tachada:'palabra'}): número en relieve 3D; cuenta:1 sube desde 0; tachada: raya roja al decir esa palabra */
const cifra=(e,txt,o={})=>{const g=grupo(e,{y:o.y??-150}),tam=Math.min(o.tam||300,Math.floor(1950/txt.length)),c=o.color||'#ffcd3c';for(let z=0;z<7;z++)E(`<div class="nm" ${z==6?'data-r="cifra"':''} style="position:absolute;left:-700px;width:1400px;top:${-tam/2}px;text-align:center;font:400 ${tam}px/1 Bangers;color:${z==6?c:'#4a4a5c'};transform:translateZ(${z*7}px)"><span>${txt}</span></div>`,g);
 if(o.cuenta){const v=parseFloat(txt.replace(/[^\d,]/g,'').replace(',','.')),dec=(txt.match(/,(\d+)/)||['',''])[1].length,ns=g.querySelectorAll('.nm span'),q={v:0};tl.to(q,{v,duration:1.1,ease:'power2.out',onUpdate(){const s=q.v.toFixed(dec).replace('.',',').replace(/\B(?=(\d{3})+(?!\d))/g,'.');ns.forEach(x=>x.textContent=txt.replace(/[\d.,]*\d/,s))}},typeof o.cuenta==='string'?T(o.cuenta):e.t0+.2)}
 if(o.tachada){const w=Math.min(1000,txt.length*tam*.46+80),r=E(`<div style="position:absolute;left:${-w/2}px;top:-14px;width:${w}px;height:28px;border-radius:14px;background:#e01834;transform-origin:0 50%"></div>`,g);gsap.set(r,{z:52,rotation:-4});tl.fromTo(r,{scaleX:0},{scaleX:1,duration:.4,ease:'power1.inOut'},T(o.tachada));son('writing-marker-draw',T(o.tachada),.3)}return g};
/** caja(padre,w,h,d,{frente,tapa,lado}): caja 3D; frente/tapa/lado = CSS de fondo o HTML en frenteHTML. Para construir objetos propios */
const caja=(p,w,h,d,o={})=>{const g=E('<div class="g"></div>',p.c||p),f=(W,H,t,bg,html='')=>E(`<div style="position:absolute;left:${-W/2}px;top:${-H/2}px;width:${W}px;height:${H}px;transform:${t};background:${bg};overflow:hidden">${html}</div>`,g);
 const l=o.lado||'#666',ta=o.tapa||'#999';f(w,d,`translateY(${h/2}px) rotateX(90deg)`,l);f(d,h,`translateX(${-w/2}px) rotateY(90deg)`,l);f(d,h,`translateX(${w/2}px) rotateY(90deg)`,l);f(w,d,`translateY(${-h/2}px) rotateX(90deg)`,ta);f(w,h,`translateZ(${d/2}px)`,o.frente||'#bbb',o.frenteHTML||'');return g};
/** cae(objeto,t,{desde:-1700}): deja caer una pieza en su sitio en 0,34 s */
const cae=(x,t,o={})=>{tl.fromTo(x,{y:o.desde??-1700},{y:0,duration:.34,ease:'power2.in'},t-.34);if(o.son!==0)son('pop-medium-in',t,.18,o.tono||0)};
/** fajo(padre,x,y,giro,'1 M€'): fajo de billetes 3D (300x62). Se apilan de 62 en 62 hacia arriba (y negativa) */
const fajo=(p,x=0,y=0,r=0,t='1 M€')=>E(`<div class="g" style="transform:translate3d(${x}px,${y}px,0) rotateY(${r}deg)"><div class="fajo"><div class="ab"></div><div class="iz"></div><div class="de"></div><div class="ar"></div><div class="fr"><span style="font-size:${Math.min(33,Math.floor(150/t.length))}px">${t}</span></div></div></div>`,p.c||p).firstChild;
/** pila(e,n,{x,y:640,z,escala,cuando,paso:.15,texto}): n fajos que van cayendo; la cantidad se ve a escala (máx. 14 por pila) */
const pila=(e,n,o={})=>{const g=grupo(e,{x:o.x||0,y:o.y??640,z:o.z||0,s:o.escala||1.1}),t=o.cuando===undefined?e.t0+.8:T(o.cuando);for(let k=0;k<n;k++)cae(fajo(g,((k*37)%13-6)*1.3,-62*k,((k*53)%9-4),o.texto||'1 M€'),t+k*(o.paso||.15),{tono:k*.4});return g};
/** expediente(padre,'EXPEDIENTE',k): carpeta 3D de 300x90; k elige color */
const expediente=(p,txt='EXPEDIENTE',k=0)=>{const c=[['#9b2234','#6b1322'],['#2a4fa0','#19346f'],['#b7862c','#7d5a17'],['#3d6b4b','#274a32']][k%4];return E(`<div class="exp" style="--c:${c[0]};--d:${c[1]}"><div class="b"></div><div class="l x"></div><div class="l y"></div><div class="a"><s style="font-size:${Math.min(25,Math.floor(270/txt.length))}px">${txt}</s></div></div>`,p.c||p)};
/** muro(e,{filas:11,texto,hechas:3,hasta:'palabra'}): el escenario se llena de carpetas que caen */
const muro=(e,o={})=>{const F=o.filas||11,q=o.hechas??3,fin=o.hasta?T(o.hasta):e.t1-.5,p=(fin-e.t0-.6)/Math.max(1,F-q);for(let f=0;f<F;f++)for(let c=0;c<4;c++){const g=grupo(e,{x:-495+c*330+((f*53)%30-15),y:890-f*92,z:-60+((c*71)%90),ry:((f*37+c*19)%13)-6}),x=expediente(g,o.texto||'EXPEDIENTE',f*3+c*2);if(f>=q){const t=e.t0+.15+(f-q)*p+((c*3)%4)*.08;tl.fromTo(x,{y:-1900},{y:0,duration:.5,ease:'power2.in'},t);if(c==0)son('pop-medium-in',t+.5,.16)}}};
/** cartel(padre,'SE VENDE',{x,y,z,giro,cuando,escala}): cartel amarillo 500x160 */
const cartel=(p,txt,o={})=>{const v=E(`<div data-r="cartel" style="position:absolute;left:-250px;top:-80px;width:500px;height:160px;background:#ffcd17;border:12px solid #17122a;border-radius:16px;font:400 ${Math.min(130,Math.floor(1000/txt.length))}px/146px Bangers;color:#17122a;text-align:center;white-space:nowrap">${txt}</div>`,p.c||p),s=o.escala||.8;gsap.set(v,{x:o.x||0,y:o.y||0,z:o.z??170,rotation:o.giro??-8});const t=o.cuando===undefined?_e.t0+.5:T(o.cuando);tl.fromTo(v,{scale:s*.7,opacity:0},{scale:s,opacity:1,duration:.35,ease:'power2.out'},t);son('pop-large-in',t,.28);return v};
/** etiqueta(e,{antes:'12 M€',ahora:'2 M€',tacha:'palabra',cuando:'palabra',x,y}): etiqueta de precio que cuelga y se rebaja */
const etiqueta=(e,o)=>{const q=grupo(e,{x:o.x??150,y:o.y??-720,z:60,s:o.escala||.9}),f=(t,m)=>Math.min(m,Math.floor(1250/t.length)),g=E(`<div class="etq" data-r="etiqueta"><div class="c"></div><div class="o"></div><div class="p1" style="font-size:${f(o.antes,190)}px">${o.antes}</div><div class="r"></div><div class="p2" style="font-size:${f(o.ahora,290)}px">${o.ahora}</div></div>`,q),d=e.t1-e.t0+.34;
 tl.fromTo(g,{rotationZ:5},{rotationZ:-4,duration:d/2,ease:'sine.inOut'},e.t0).to(g,{rotationZ:2,duration:d/2,ease:'sine.inOut'},e.t0+d/2);tl.fromTo(g.querySelector('.r'),{scaleX:0},{scaleX:1,duration:.35,ease:'power1.inOut'},T(o.tacha));tl.fromTo(g.querySelector('.p2'),{scale:.7,opacity:0},{scale:1,opacity:1,duration:.35,ease:'power2.out'},T(o.cuando));son('writing-marker-draw',T(o.tacha),.32);return g};
/** golpe(e,t): la ÚNICA sacudida de cámara del vídeo, en el remate */
const golpe=(e,t,f=14)=>{INFO.golpes++;[[f,-f],[-f*.8,f*.6],[f*.5,f*.4],[-f*.25,-f*.2],[0,0]].forEach((q,i)=>tl.set(e,{x:q[0],y:q[1]},t+i*.034));son('cinematic-drum-big',t,.75);INFO.remate=+t.toFixed(2)};

// ---- MÁS MOVIMIENTO (28-dic-2026, versión B de los tomates, elegida por el usuario): NORMAS §6
/** pt(fx,fy,Q): punto de un decorado (0-1 de ancho y alto; Q = su enc) en coordenadas del escenario, para poner cosas encima */
const pt=(fx,fy,q={})=>{const s=(q.esc||1)*1.03;return{x:(fx-.5)*1311.4*s+(q.x||0),y:(fy-.5)*2331.4*s+(q.y||0),z:-297}};
/** bandera(e,'alias',{x,y,z,w,palo,gr,vuelo,fase}): bandera que ondea en su mástil; (x,y) = lo alto del palo */
const bandera=(p,al,o={})=>{const e=_e,f=IMG[al],w=o.w||480,h=w*2/3,A=o.vuelo||24,m=70,W=w+2*m,H=h+2*m+60,g=grupo(p,o),L=o.palo||1700,gr=o.gr||14;
 E(`<div style="position:absolute;left:${-gr/2}px;top:-22px;width:${gr}px;height:${L}px;border-radius:${gr/2}px;background:linear-gradient(90deg,#6d6a66,#f1eee8 40%,#8b8781 70%,#4c4a47)"></div><div></div>`,g);
 E(`<div style="position:absolute;left:${-gr}px;top:${-22-gr*1.6}px;width:${gr*2}px;height:${gr*2}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#d9a52c 55%,#7a5512)"></div>`,g);
 const c=E(`<canvas width="${W}" height="${H}" style="position:absolute;left:0;top:${-m}px;width:${W}px;height:${H}px;filter:drop-shadow(0 14px 18px rgba(0,0,0,.35))"></canvas>`,g),x=c.getContext('2d'),im=new Image();im.src=f.src;
 const pinta=t=>{if(!im.complete||!im.naturalWidth)return;x.clearRect(0,0,W,H);const k=im.naturalWidth/f.w,ox=(f.w-f.ow)/2*k,oy=(f.h-f.oh)/2*k,P=3;for(let i=0;i<w;i+=P){const u=i/w,a=A*Math.pow(u,.8),fa=i*.0165*(480/w)-t*6.2,d=a*Math.sin(fa)+a*.35*Math.sin(fa*2.1+1)+u*18;x.drawImage(im,ox+u*f.ow*k,oy,P/w*f.ow*k+1,f.oh*k,i,m+d,P+1,h);const s=Math.cos(fa)*u;x.fillStyle=s>0?`rgba(0,0,0,${.24*s})`:`rgba(255,255,255,${-.15*s})`;x.fillRect(i,m+d,P,h)}};
 im.onload=()=>pinta(c._t||0);vivo(e.t0,e.t1+.34,t=>{const q=t+(o.fase||0);c._t=q;pinta(q)});if(e.t0===0)c._t=o.fase||0;return g};
/** motas(e,n,{polvo,v,r,a,col,z}): papelillos que caen o, con polvo:1, polvo en el aire (v negativa: sube) */
const motas=(e,n,o={})=>{const W=1500,H=2300,[x]=lienzo(e,W,H,{z:o.z??30}),C=o.col||['#ffd23c','#e23b3b','#2f9e5b','#f3f0e8','#3d7bd6'];vivo(e.t0,e.t1+.34,t=>{x.clearRect(0,0,W,H);for(let i=0;i<n;i++){const v=(o.v||330)*(.6+.8*azar(i,1)),y=((azar(i,2)*(H+100)+v*t)%(H+100)+H+100)%(H+100)-50,px=(azar(i,3)*W+40*Math.sin(t*(1+2*azar(i,4))+i))%W,r=(o.r||13)*(.5+azar(i,5));x.globalAlpha=(o.a||.9)*(o.polvo?.35+.65*azar(i,8):1);x.fillStyle=C[i%C.length];x.save();x.translate(px,y);if(o.polvo){x.beginPath();x.arc(0,0,r*.4,0,7);x.fill()}else{x.rotate(t*(2+4*azar(i,6))+i);x.scale(1,Math.cos(t*(4+5*azar(i,7))+i));x.fillRect(-r/2,-r*.8,r,r*1.6)}x.restore()}})};
/** estalla(e,{x,y,z,w,h},t,n,'r,g,b',R): nube de polvo de un golpe */
const estalla=(e,p,t,n,col,R)=>{for(let i=0;i<n;i++){const g=grupo(e,{x:p.x+(azar(i,11)-.5)*(p.w||60),y:p.y+(azar(i,12)-.5)*(p.h||60),z:p.z||-240}),s=40+150*azar(i,13);E(`<div style="position:absolute;left:${-s/2}px;top:${-s/2}px;width:${s}px;height:${s}px;border-radius:50%;background:radial-gradient(closest-side,rgba(${col},.55),rgba(${col},0))"></div>`,g);const a=azar(i,14)*6.283;gsap.set(g,{opacity:0});tl.set(g,{opacity:.9},t).to(g,{x:'+='+Math.cos(a)*R*(.4+azar(i,15)),y:'+='+Math.sin(a)*R*(.4+azar(i,15)),scale:2,opacity:0,duration:.9+.7*azar(i,16),ease:'power2.out'},t+.01)}};
const enc=(Q,[fx,fy,k],ty=-70)=>{const s=(Q.esc||1)*1.03,W=655.7*s,H=1165.7*s,w=654.6/k,h=1163.7/k,p=pt(fx,fy,Q),lim=(v,a)=>Math.max(-a,Math.min(a,v)),dx=Math.max(0,W-w),dy=Math.max(0,H-h);
 return{z:1697*(1-1/k),x:lim(-p.x+(Q.x||0),dx)-(Q.x||0),y:lim(-p.y+ty*1.21/k+(Q.y||0),dy)-(Q.y||0)}};
/** mira(c,Q,t0,t1,[fx,fy,k],[fx,fy,k],{ease,giro:[a,b],ty}): CÁMARA. Lleva la vista de un punto del decorado a otro (k = aumento) sin enseñar el borde. c = e.c con camara:1, o el .c de un corte */
const mira=(c,Q,a,b,A,B,o={})=>{const f=enc(Q,A,o.ty),g=enc(Q,B,o.ty);tl.fromTo(c,{...f,rotationZ:(o.giro||[0,0])[0]},{...g,rotationZ:(o.giro||[0,0])[1],duration:b-a,ease:o.ease||'none',immediateRender:a===0},a)};
/** corte(e,t,'alias',Q,fin): SEGUNDO ENCUADRE dentro del mismo plano (el detalle, en la palabra clave). Devuelve {c,t0,t1} para poner cosas y moverlo con mira() */
const corte=(e,t,al,Q={},fin)=>{const ant=e.ult||e.c,c=document.createElement('div');c.className='cam';e.insertBefore(c,e.querySelector('.vin'));const s=(Q.esc||1)*1.03;
 [-1,0,1].forEach(l=>E(`<div class="bg" style="background-image:url(${IMG[al].src});width:${1311.4*s}px;height:${2331.4*s}px;left:${-655.7*s+(Q.x||0)+l*(1311.4*s-2)}px;top:${-1165.7*s+(Q.y||0)}px;transform:translateZ(${l?-301:-297}px) scaleX(${l?-1:1})"></div>`,c));
 gsap.set(c,{visibility:'hidden'});tl.set(c,{visibility:'visible'},t).set(ant,{visibility:'hidden'},t);e.ult=c;return{c,t0:t,t1:fin||e.t1}};
/** entra(persona,t,lado): el presentador entra desde un lado (1 derecha, -1 izquierda) */
const entra=(p,t,l=1)=>{tl.fromTo(p,{x:l*620,opacity:1},{x:0,duration:.42,ease:'power3.out'},t)};
/** barrera(t): TRANSICIÓN; una barrera de rayas sube y descubre el plano que empieza en t (con seco:1). Una por vídeo, si viene a cuento */
const barrera=t=>{const g=E('<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:5;visibility:hidden"><div style="position:absolute;left:-300px;top:-240px;width:1700px;height:2400px;background:linear-gradient(rgba(0,0,0,.35),rgba(255,255,255,.18) 12%,rgba(0,0,0,0) 40%,rgba(0,0,0,.45)),repeating-linear-gradient(115deg,#d5202f 0 300px,#f4f1ea 300px 600px);box-shadow:0 0 60px #000"></div></div>',pelis);tl.set(g,{visibility:'visible'},t-.34).fromTo(g.firstChild,{y:2500},{y:-2500,duration:.7,ease:'none'},t-.34).set(g,{visibility:'hidden'},t+.4);son('whoosh-fast-soft',t-.18,.45)};
/** rueda('alias',t): TRANSICIÓN; un objeto redondo gigante cruza la pantalla y tapa el cambio al plano que empieza en t (con seco:1) */
const rueda=(al,t)=>{const f=IMG[al],W=2500,k=W/f.ow,g=E(`<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:5;visibility:hidden"><img src="${f.src}" alt="" style="position:absolute;width:${f.w*k}px;height:${f.h*k}px;left:${540-f.w*k/2}px;top:${960-f.h*k/2}px;max-width:none;filter:blur(3px)"></div>`,pelis),i=g.firstChild;tl.set(g,{visibility:'visible'},t-.36).fromTo(i,{x:-1950,rotation:-150},{x:1950,rotation:150,duration:.74,ease:'none'},t-.36).set(g,{visibility:'hidden'},t+.4);son('whoosh-medium-soft',t-.2,.45)};

// ---- «SE LEEN MEJOR JUNTAS» (28-dic-2026): dos noticias en dos medias pantallas que al final se unen. Ejemplos: dia/2026-12-28-juntas y -juntas-futbol
/** panel(e,'alias',Q,mitad): otra escena a pantalla completa ('') o en media pantalla ('arriba' | 'abajo'), por encima del fondo. Su cámara es panel.c (muévela con mira(); ty -480 / 230 centra lo importante en su mitad) */
const panel=(e,al,Q={},mitad='')=>{const p=document.createElement('div');p.style.cssText='position:absolute;inset:0;overflow:hidden;perspective:1400px;background:#05070f';e.insertBefore(p,e.querySelector('.vin'));const c=E('<div class="cam"></div>',p),s=(Q.esc||1)*1.03;
 [-1,0,1].forEach(l=>E(`<div class="bg" style="background-image:url(${IMG[al].src});width:${1311.4*s}px;height:${2331.4*s}px;left:${-655.7*s+(Q.x||0)+l*(1311.4*s-2)}px;top:${-1165.7*s+(Q.y||0)}px;transform:translateZ(${l?-301:-297}px) scaleX(${l?-1:1})"></div>`,c));p.c=c;if(mitad)p.style.clipPath=mitad==='arriba'?'inset(0px 0px 960px 0px)':'inset(960px 0px 0px 0px)';return p};
/** raya(e): la barra amarilla que separa las dos mitades. numero(e,n,y,t): círculo con el 1 o el 2 */
const raya=e=>E('<div style="position:absolute;left:0;top:952px;width:1080px;height:16px;background:#ffcd17;box-shadow:0 0 30px rgba(0,0,0,.8)"></div>',e);
const numero=(e,n,y,t)=>{const d=E(`<div style="position:absolute;left:48px;top:${y}px;width:132px;height:132px;border-radius:50%;background:#ffcd17;border:9px solid #0d0a18;box-shadow:0 12px 26px rgba(0,0,0,.6);font:400 96px/118px Bangers;color:#0d0a18;text-align:center">${n}</div>`,e);if(t!==undefined)tl.fromTo(d,{scale:0,rotation:-60},{scale:1,rotation:0,duration:.38,ease:'back.out(1.8)'},t);return d};
/** etiq(e,'TEXTO',y,{bg,col,tam,t}): tira de color centrada, para lo que dice cada noticia */
const etiq=(e,x,y,o={})=>{const d=E(`<div data-r="cartel" style="position:absolute;left:540px;top:${y}px;padding:6px 34px 0;border-radius:12px;background:${o.bg||'#c4162c'};color:${o.col||'#fff'};font:400 ${o.tam||120}px/1.14 Bangers;letter-spacing:2px;white-space:nowrap;box-shadow:0 14px 30px rgba(0,0,0,.6)">${x}</div>`,e);gsap.set(d,{xPercent:-50,rotation:o.giro??-3});if(o.t!==undefined)tl.fromTo(d,{scale:1.5,opacity:0},{scale:1,opacity:1,duration:.22,ease:'power2.in'},o.t-.2);return d};

function _subtitulos(){const enCita=i=>INFO.citas.some(c=>i>=c.i&&i<=c.j),Z=[];let c=[];const MAL=new Set('de la el al que del le por y en los las si como a un una con su se o lo es no'.split(' ')),L=x=>x.map(p=>p[0]).join(' ').length;
 PAL.forEach((p,i)=>{if(enCita(i)){if(c.length)Z.push(c);c=[];return}c.push(p);const s=PAL[i+1];if(/[,.:;!?…]$/.test(p[0])||!s||enCita(i+1)||L(c)+1+s[0].length>21||c.length>=4){Z.push(c);c=[]}});
 for(let k=0;k<Z.length-1;k++){while(Z[k].length>1&&MAL.has(_n(Z[k].at(-1)[0]))&&Z[k+1][0][1]-Z[k].at(-1)[2]<.4&&L(Z[k+1])<18&&!/[,.:;!?…]$/.test(Z[k].at(-1)[0]))Z[k+1].unshift(Z[k].pop())}
 const sub=document.getElementById('sub');Z.forEach((z,k)=>{const a=Math.max(0,z[0][1]-.04),b=Math.min(k+1<Z.length?Z[k+1][0][1]-.04:FIN,z.at(-1)[2]+.5),d=E(`<div class="fz" data-r="sub" style="font-size:${Math.min(76,Math.floor(1720/Math.max(18,L(z))))}px"></div>`,sub);
  z.forEach(p=>{const s=E(`<span><i></i>${p[0]}</span>`,d);d.append(' ');tl.set(s,{color:'#15121f',webkitTextStrokeWidth:0},p[1]).set(s.firstChild,{opacity:1},p[1]);tl.set(s,{color:'#fff',webkitTextStrokeWidth:16},p[3]).set(s.firstChild,{opacity:0},p[3])});tl.set(d,{opacity:1},a).set(d,{opacity:0},b)})}
/** Fuente visible (31-dic-2026, NORMAS §6): etiqueta bajo el subtítulo, 3,5 s desde CFG.fuente.cuando. La pone el programa sola. */
function _fuente(){const f=CFG.fuente;if(!f||!f.texto)return;const r=_idx(f.cuando||PAL[0][0],0);if(!r)throw Error(`fuente_visible: no se dice «${f.cuando}»`);const h='Fuente: '+f.texto,t=Math.max(.1,Math.min(PAL[r[0]][1],FIN-3.8));
 const d=E(`<div data-r="fuente" style="position:absolute;left:540px;top:1470px;padding:8px 26px;border-radius:12px;background:rgba(13,16,28,.86);color:#fff;font:600 ${Math.min(38,Math.floor(1500/h.length))}px/1.2 Inter,sans-serif;white-space:nowrap;z-index:6">${h}</div>`,document.getElementById('root'));gsap.set(d,{xPercent:-50,opacity:0});
 tl.fromTo(d,{opacity:0,y:16},{opacity:1,y:0,duration:.25,ease:'power2.out'},t).to(d,{opacity:0,duration:.25},t+3.5);INFO.fuente=+t.toFixed(2)}
function _acaba(){try{_monta();_subtitulos();_fuente()}catch(x){INFO.errores.push(String(x.message||x));console.error(x)}
 tl.fromTo('#bar',{scaleX:0},{scaleX:1,duration:FIN,ease:'none'},0);window.__timelines=window.__timelines||{};window.__timelines.main=tl}
