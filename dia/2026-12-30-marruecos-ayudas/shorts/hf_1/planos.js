musica('ironica');
// LA CUENTA (30-dic-2026, el usuario: «en plan lista que se vaya rellenando con los items visibles con su precio e integrar las imágenes de los autónomos»):
// un papel fijo arriba, por encima de todos los planos. Cada línea se escribe al decirse y ya no se va; la foto del autónomo vuela a su línea.
const LX=36,LY=162,LW=1008,CAB=92,FILA=124,FW=176,FH=108;
const L=E(`<div data-r="cartel" style="position:absolute;z-index:4;left:${LX}px;top:${LY}px;width:${LW}px;height:${CAB+4*FILA+12}px;border-radius:14px;background:linear-gradient(115deg,#fffdf5,#f1ead8);box-shadow:0 26px 60px rgba(0,0,0,.7);visibility:hidden">
<div style="position:absolute;left:0;top:0;width:100%;height:${CAB}px;border-radius:14px 14px 0 0;background:#c4162c;color:#fff;font:400 70px/${CAB+8}px Bangers;letter-spacing:2px;text-align:center;white-space:nowrap">LO QUE HAS PAGADO TÚ</div></div>`,pelis);
const V=E('<div style="position:absolute;inset:0;z-index:4"></div>',pelis);
const fy=i=>CAB+6+i*FILA;
[0,1,2,3].forEach(i=>E(`<div style="position:absolute;left:22px;right:22px;top:${fy(i)+FILA-2}px;border-top:4px dashed #c9bfa6;${i==3?'display:none':''}"></div>`,L));
const linea=(i,nom,num,t,tn)=>{const a=E(`<div style="position:absolute;left:26px;top:${fy(i)}px;width:440px;height:${FILA}px;white-space:nowrap;display:flex;align-items:center;font:400 52px/1.06 Bangers;letter-spacing:.8px;color:#17122a">${nom}</div>`,L),b=E(`<div style="position:absolute;right:${FW+34}px;top:${fy(i)}px;height:${FILA}px;font:400 88px/${FILA+8}px Bangers;letter-spacing:1px;color:#c4162c;white-space:nowrap">${num}</div>`,L);
 tl.fromTo(b,{scale:1.9,opacity:0},{scale:1,opacity:1,duration:.24,ease:'power3.in'},t);son('impact-heavy-hard',t+.22,.35);tl.fromTo(a,{x:-60,opacity:0},{x:0,opacity:1,duration:.3,ease:'power3.out'},tn)};
// La escena del autónomo se encoge y se pega en su línea con el sello
const pega=(i,al,t,py=50)=>{const x=LX+LW-FW-16,y=LY+fy(i)+(FILA-FH)/2-1,g=E(`<div style="position:absolute;overflow:hidden;background:url(${IMG[al].src}) 50% ${py}%/cover;border:0 solid #fff;box-shadow:0 8px 20px rgba(0,0,0,.45);visibility:hidden"></div>`,V);
 tl.set(g,{visibility:'visible'},t).fromTo(g,{left:0,top:0,width:1080,height:1920,borderWidth:0,rotation:0,clipPath:'inset(770px 0px 0px 0px)'},{left:x,top:y,width:FW,height:FH,borderWidth:6,rotation:i%2?2:-2,clipPath:'inset(0px 0px 0px 0px)',duration:.42,ease:'power3.inOut'},t);son('whoosh-fast-soft',t,.3);
 const s=E(`<div style="position:absolute;left:${x+FW/2}px;top:${y+FH-24}px;padding:2px 9px 0;border:5px solid #e0142c;border-radius:7px;color:#e0142c;background:rgba(255,250,242,.95);font:400 38px/1 Bangers;letter-spacing:1px">PAGA</div>`,V);gsap.set(s,{xPercent:-50,yPercent:-50,rotation:-8});tl.fromTo(s,{scale:2.6,opacity:0},{scale:1,opacity:1,duration:.16,ease:'power4.in'},t+.42)};
const paga=(e,t,x=270,y=1130,tam=190,rot=-12)=>{const d=E(`<div data-r="sello" style="position:absolute;left:${x}px;top:${y}px;padding:${tam*.1}px ${tam*.18}px 0;border:${tam*.075}px solid #e0142c;border-radius:${tam*.12}px;color:#e0142c;background:rgba(255,250,242,.93);font:400 ${tam}px/1.02 Bangers;letter-spacing:${tam*.04}px;white-space:nowrap;box-shadow:0 22px 50px rgba(0,0,0,.65)">PAGA</div>`,e);gsap.set(d,{xPercent:-50,yPercent:-50,rotation:rot});tl.fromTo(d,{scale:3.4,opacity:0,rotation:rot-14},{scale:1,opacity:1,rotation:rot,duration:.17,ease:'power4.in'},t-.17);son('impact-heavy-hard',t-.02,.55)};
// Escena con personaje: la cara queda bajo la lista (ty) y la cámara se acerca despacio
const TY=70,Q={esc:1.12,x:0,y:70};
const cam=(c,a,b,k0,k1,fx=.5,f=.5,g)=>mira(c,Q,a,b,[fx,f,k0],[fx,f,k1],{ease:'sine.inOut',ty:TY,giro:g});
// 1. El oro → tu hucha → el político lo regala → el barco por el Estrecho
const Q1={esc:1.12};
plano('Más de 2 millones',{fondo:'monton',velo:0,camara:1,enc:Q1},(e,T)=>{const a=T('y los has')-.05,b=T('Porque el')-.12,c=T('a proyectos')-.08;mira(e.c,Q1,0,a,[.50,.62,1.35],[.50,.50,1.0],{ease:'power2.out'});titulo(e,'2 <em>MILLONES</em>',{tam:260});son('monedas',.1,.45);
 const f=etiq(e,'A FONDO PERDIDO',480,{tam:118,t:T('a fondo')});tl.set(f,{opacity:0},a);
 const R={esc:1.12,x:0,y:-60},d=corte(e,a,'hucha',R),p=persona(d,'pse',{y:-240,x:-250});mira(d.c,R,a,b,[.40,.50,1.04],[.40,.51,1.1],{ty:0});entra(p,a,1);const h=etiq(e,'LOS HAS PUESTO TÚ',480,{bg:'#17122a',tam:112,t:a+.15});tl.set(h,{opacity:0},b);
 const g=corte(e,b,'pol_regalo',Q);cam(g.c,b,c,1.0,1.08);const r=etiq(e,'Y LOS REGALAN',480,{tam:118,t:T('regalado')});tl.set(r,{opacity:0},c);
 const U={esc:1.12},k=corte(e,c,'barco',U);mira(k.c,U,c,e.t1+.34,[.40,.56,1.2],[.56,.50,1.0],{ease:'sine.out'});etiq(e,'PARA MARRUECOS',480,{tam:118,t:c+.2})});
// 2. Primera línea
plano('Pues 440.000',{fondo:'pol_consulta',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{tl.set(L,{visibility:'visible'},e.t0).fromTo(L,{y:-800},{y:0,duration:.36,ease:'power3.out'},e.t0);son('pop-large-in',e.t0+.1,.3);cam(e.c,e.t0,e.t1+.34,1.0,1.2);linea(0,'SALUD SEXUAL<br>DE MIGRANTES','440.000 €',T('440.000'),T('salud'))});
plano('Pero si eres',{fondo:'aut_fiebre',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.0,1.14);paga(e,e.t1-.75,240,1190,150)});
// 3. Segunda
plano('Luego sueltan',{fondo:'pol_atril',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{pega(0,'aut_fiebre',e.t0);cam(e.c,e.t0,e.t1+.34,1.2,1.0);motas(e,36,{r:15,v:300,a:.8,col:['#ffd23c','#f3d27a','#fff1c0']});son('aplauso',e.t0+.3,.3);linea(1,'LIDERAZGO POLÍTICO<br>DE LAS MARROQUÍES','450.000 €',T('450.000'),T('liderazgo'))});
plano('Y a ti te',{fondo:'aut_facturas',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.0,1.28);paga(e,e.t1-.75,870,1215,150,10)});
// 4. Tercera
plano('También ponen',{fondo:'pol_tanger',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{pega(1,'aut_facturas',e.t0);cam(e.c,e.t0,e.t1+.34,1.2,1.0);linea(2,'EMPODERAMIENTO<br>EN TÁNGER','800.000 €',T('800.000'),T('empoderamiento'))});
plano('Pero si Hacienda',{fondo:'aut_ventanilla',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('y si le')-.05;cam(e.c,e.t0,t,1.0,1.2);const d=corte(e,t,'aut_persiana',Q);cam(d.c,t,e.t1+.34,1.0,1.22);son('puerta',t,.5);paga(e,e.t1-.6,820,1150,170,10)});
// 5. Cuarta
plano('Y dan 375.200',{fondo:'pol_nube',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{pega(2,'aut_persiana',e.t0);cam(e.c,e.t0,e.t1+.34,1.0,1.1);son('burbujas',T('nubes'),.4);linea(3,'«BEBIENDO<br>LAS NUBES»','375.200 €',T('375.200'),T('«Bebiendo'))});
plano('Pues tú con',{fondo:'aut_agua',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,1.0,1.14,.5,.5,[-1.5,1.5]);son('burbujas',e.t0,.35);paga(e,e.t1-.75,240,1190,150)});
// 6. La sartén → los bolsillos vacíos, con el TOTAL
plano('Y te fríen',{fondo:'aut_sarten',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('y no llegas')-.05;pega(3,'aut_agua',e.t0);cam(e.c,e.t0,t,1.0,1.14);son('burbujas',e.t0+.3,.5);const d=corte(e,t,'aut_bolsillos',Q);cam(d.c,t,e.t1+.34,1.0,1.16);
 const H=CAB+4*FILA+12,x=E(`<div style="position:absolute;left:0;top:${H-6}px;width:100%;height:112px;border-radius:0 0 14px 14px;background:#17122a;color:#ffcd17;font:400 92px/122px Bangers;letter-spacing:1.5px;white-space:nowrap;box-shadow:0 22px 40px rgba(0,0,0,.6)"><span style="position:absolute;left:28px;color:#fff">TOTAL</span><span style="position:absolute;right:28px">2.065.200 €</span></div>`,L);tl.fromTo(x,{opacity:0,scaleY:.2,transformOrigin:'50% 0'},{opacity:1,scaleY:1,duration:.25,ease:'power3.out'},t+.1);son('impact-heavy-hard',t+.3,.6)});
// 7. ¿Y si fuera de su bolsillo?
plano('¿Crees que si',{fondo:'pol_bolsillo',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const k=T('así');cam(e.c,e.t0,k,1.0,1.1);cam(e.c,k,e.t1,1.1,1.13);son('puerta',T('bolsillo'),.4);golpe(e,k)});
