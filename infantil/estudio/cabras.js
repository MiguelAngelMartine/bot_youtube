// ============ LA FAMILIA DE CABRAS (pies en 0,0). q: 0..6 (rojo, naranja, verde, turquesa, azul, morado, amarillo) | 'mama'. Cabritillo de 440 de alto antes de escalar; mamá, de 720
const JER=[['#e5484f','#c9353d'],['#ff9440','#e07a26'],['#5cb85f','#459a49'],['#2fc4bd','#22a39d'],['#4f86e0','#3a6cc2'],['#9a6bd6','#8052bd'],['#ffd03f','#e6b21f']],TAM=[1,.95,.9,.85,.8,.75,.58];
const PC='#fffaf2',PCO='#e6dccb',CUE='#d9b98a',CUO='#b8935f',HOC='#ffe3d6',PEZ='#7a5a48';
// la campanilla: siempre la misma, dorada con lazo rojo. a = giro al sonar
const campanilla=(x,y,e=1,a=0,lazo=1)=>con(x,y,a,e,()=>{el(0,50,11,11,'#a9741a');const p=S('M-9 -6 Q-30 2 -32 30 Q-33 42 -42 50 L42 50 Q33 42 32 30 Q30 2 9 -6 Z');fv(p,'#ffc93c',0,24,44,.4,.2);li([[-34,42],[0,46],[34,42]],5,'#d99a1e');el(-13,18,5,11,'rgba(255,255,255,.75)');if(lazo){for(const s of[-1,1])fv(S(`M0 -10 Q${s*20} -34 ${s*38} -22 Q${s*42} -4 ${s*30} 4 Q${s*14} 2 0 -10 Z`),'#e5484f',s*20,-12,24);el(0,-10,9,9,'#c9353d')}});
// ondas de «tilín»
const tilin=(x,y,t,a)=>{const u=(t-a)/.7;if(u<0||u>1)return;for(const s of[-1,1])for(const k of[0,1]){g.beginPath();g.arc(x,y,56+k*26+u*26,s<0?PI-.5:-.5,s<0?PI+.5:.5);g.lineWidth=8;g.lineCap='round';g.strokeStyle=`rgba(255,201,60,${(1-u)*(k?.6:1)})`;g.stroke()}};
function cabra(o){const{t,q=0,and=0,lado=1,mir=[0,0],b=[1,0],incl=0,salto=0,sienta=0}=o,ma=q==='mama',K=ma?1.5:(o.tam??TAM[q]),F=and*2*PI,am=o.am??(and?1:0),E=EM(o,'oveja'),sd=ma?9:q,[c1,c2]=ma?['#7fd3b0','#58b690']:JER[q];performance_t=t;
  g.save();g.scale(lado*K,K);g.translate(0,-abs(sin(F))*16*am-salto*90);g.rotate(incl+sin(F)*.04*am);epos(E,t);
  // rabito
  con(-66,-112,-.5+sin(t*(E.on?9:3)+sd)*.18,1,()=>fv(S('M0 14 Q-34 10 -42 -20 Q-20 -26 4 -12 Z'),PC,-18,-6,26));
  for(const[x,f0]of[[32,F+PI],[-32,F]]){const pie=()=>fv(S('M-20 -6 Q-22 22 -18 24 L20 24 Q26 22 20 -6 Z'),PEZ,0,10,24);
    if(sienta)con(x*1.3,-46,0,1,()=>{li([[0,0],[x*.35,30]],32,PC);con(x*.4,38,0,1,()=>fv(EL(0,0,22,20),PEZ,0,0,24))});
    else con(x,-76,sin(f0)*.6*am,1,()=>{const l=max(0,cos(f0))*16*am;li([[0,0],[0,46-l]],32,PC);con(0,50-l,0,1,pie)})}
  const A=(s,m)=>{const a=[s*66,-184],e=[(a[0]+m[0])/2+s*(o.codo||16),(a[1]+m[1])/2+12];li([a,e,m],32,c1);const d=Math.hypot(m[0]-e[0],m[1]-e[1])||1;li([[m[0]-(m[0]-e[0])/d*17,m[1]-(m[1]-e[1])/d*17],[m[0]-(m[0]-e[0])/d*14,m[1]-(m[1]-e[1])/d*14]],37,c2);fv(EL(m[0],m[1],19,18),PC,m[0],m[1],20);f(S(`M${m[0]-10} ${m[1]+5} Q${m[0]} ${m[1]+20} ${m[0]+10} ${m[1]+5} Z`),PEZ)};
  const mI=o.manoI||[-102+sin(F)*26*am,-116],mD=o.mano||[102-sin(F)*26*am,-116],ar=m=>m[1]<-215;
  const c=ma?S('M-52 -216 Q0 -230 52 -216 C74 -180 96 -100 104 -44 Q0 -22 -104 -44 C-96 -100 -74 -180 -52 -216 Z'):S('M-54 -212 Q0 -226 54 -212 C80 -190 88 -110 74 -62 Q0 -38 -74 -62 C-88 -110 -80 -190 -54 -212 Z');
  fv(c,c1,0,-130,110,.2,.15);g.save();g.clip(c);
  if(ma){f(S('M-46 -180 L46 -180 L62 -60 Q0 -46 -62 -60 Z'),'#fffdf5');costura([[-54,-72],[0,-62],[54,-72]],'rgba(88,182,144,.8)');for(const[x,y]of[[-22,-112],[22,-112]])el(x,y,5,5,'#e5484f');f(RR(-120,-62,240,14,0),c2)}
  else{f(RR(-110,-84,220,60,0),c2);for(let x=-84;x<90;x+=18)li([[x,-78],[x,-52]],4,'rgba(255,255,255,.28)')}
  g.restore();li([[-44,-212],[0,-200],[44,-212]],18,c2);
  if(!ar(mI))A(-1,mI);if(!ar(mD))A(1,mD);
  if(ma&&o.camp!==0)campanilla(0,-194,.62,(o.tin||0)*sin(t*26)*.5);
  o.lleva&&con(mD[0],mD[1],0,1/K,o.lleva);
  con(0,-206+E.enc*12,(o.cab||0)+E.cab+sin(t*1.5+sd)*.02,ma?.86:1,()=>{const hy=-88,dx=mir[0]*13,dy=mir[1]*8;
    // cuernecitos como botones y orejas tumbadas
    for(const s of[-1,1]){const k=ma?1.5:1;fv(S(`M${s*26-15} ${hy-76} Q${s*30-14*k} ${hy-96-20*k} ${s*36} ${hy-100-20*k} Q${s*40+14*k} ${hy-96-14*k} ${s*26+17} ${hy-72} Z`),CUE,s*34,hy-104,26,.3,.16);if(ma)for(const y of[-96,-110])li([[s*30-11,hy+y],[s*32+13,hy+y+4]],4,CUO);
      con(s*88,hy-26,s*(.28+E.orj*.7+(o.oreja||0))+((t+s+sd*.7)%3.3<.18?.18*sin((t+s+sd*.7)%3.3/.18*PI):0),1,()=>{fv(S(`M0 -18 Q${s*60} -30 ${s*82} 4 Q${s*54} 30 0 20 Z`),PC,s*36,0,46,.1,.14);f(S(`M${s*10} -8 Q${s*52} -16 ${s*66} 4 Q${s*44} 18 ${s*10} 10 Z`),'#ffc2b8')})}
    const ca=S(`M0 ${hy-90} C74 ${hy-90} 106 ${hy-44} 104 ${hy+6} C102 ${hy+66} 62 ${hy+100} 0 ${hy+100} C-62 ${hy+100} -102 ${hy+66} -104 ${hy+6} C-106 ${hy-44} -74 ${hy-90} 0 ${hy-90} Z`);fv(ca,PC,0,hy,126,.15,.14);
    fv(EL(dx*1.3,hy+52+dy,50,38),HOC,dx*1.3,hy+48+dy,52,.2,.06);
    for(const s of[-1,1])el(s*72+dx,hy+34+dy,21,14,'rgba(255,110,120,.36)');
    const ci=max(pest(t,61+sd),o.ci||0);for(const s of[-1,1])ojoE(s*41+dx,hy-8+dy,23,30,ma?'#5f8f4a':'#6a4a2c',mir[0],mir[1],ci,'#efe2d0',E,s);
    if(ma)for(const s of[-1,1]){li([[s*64+dx,hy-12+dy],[s*72+dx,hy-13+dy],[s*77+dx,hy-19+dy]],4,'#6b4a38');li([[s*63+dx,hy-2+dy],[s*71+dx,hy-1+dy],[s*77+dx,hy-5+dy]],4,'#6b4a38')}
    for(const s of[-1,1]){const e=ecej(E,s);li([[s*62+dx,hy-48+dy+e[0]*.4],[s*43+dx,hy-58+dy+e[1]*.4],[s*25+dx,hy-50+dy+e[2]*.45]],8,'#a98d72')}
    const bx=dx*1.3,by=hy+64+dy;if(bocaE(bx,by-5,o,E,.58))0;else if(b[1]>.08){const w_=22*b[0],h_=6+23*b[1],z=S(`M${bx-w_} ${by-4} Q${bx} ${by-8} ${bx+w_} ${by-4} Q${bx+w_} ${by+h_} ${bx} ${by+h_} Q${bx-w_} ${by+h_} ${bx-w_} ${by-4} Z`);f(z,'#8c2233');g.save();g.clip(z);el(bx,by+h_,w_*.7,h_*.4,'#ff8d8d');g.restore()}else li([[bx-18,by-2],[bx,by+11],[bx+18,by-2]],6,'#a06a5a');
    fv(S(`M${dx*1.5-15} ${hy+31+dy} Q${dx*1.5} ${hy+24+dy} ${dx*1.5+15} ${hy+31+dy} Q${dx*1.5+6} ${hy+46+dy} ${dx*1.5} ${hy+46+dy} Q${dx*1.5-6} ${hy+46+dy} ${dx*1.5-15} ${hy+31+dy} Z`),'#f08a90',dx*1.5,hy+36+dy,16);
    // flequillo
    for(const[x,r,l]of ma?[[-34,-.55,40],[-12,-.15,50],[12,.2,50],[34,.55,40]]:[[-14,-.35,32],[4,.05,40],[20,.45,32]])con(x,hy-88,r,1,()=>fv(S(`M-15 -8 Q-15 ${l*.6} 2 ${l} Q16 ${l*.6} 15 -8 Z`),PCO,0,10,26,.4,.05));
    gota(-88,hy-40,t,E.sud)});
  if(ar(mI))A(-1,mI);if(ar(mD))A(1,mD);g.restore()}
// ============ LA CASA DE LAS CABRAS, por dentro. Suelo en 1470; de izquierda a derecha: ventana, maceta, sillón, mesa (reloj encima), cojín, cesta, silla baja y puerta
const CX={ven:-950,cor:-640,mac:-1330,sil:-60,mesa:440,coj:940,ces:1260,sib:1560,pue:2080};
const maceta=(x,y,e,t)=>con(x,y,0,e,()=>{sombra(0,2,70,.2);li([[0,-78],[sin(t*1.3)*3,-120]],8,'#4f9c46');for(const s of[-1,1])fv(S(`M0 -84 Q${s*34} -112 ${s*44} -86 Q${s*26} -70 0 -84 Z`),'#5cb85f',s*20,-90,24);con(sin(t*1.3)*3,-130,sin(t*1.3)*.06,1,()=>{for(let k=0;k<6;k++)el(cos(k*PI/3)*17,sin(k*PI/3)*17,12,12,'#ff7a9c');el(0,0,11,11,'#ffd94d')});fv(S('M-38 -74 L38 -74 L28 0 L-28 0 Z'),'#d9774a',0,-40,44,.2,.2);f(RR(-44,-86,88,22,8),'#c4653a')});
const sillonC=(x,y)=>con(x,y,0,1,()=>{sombra(0,6,300,.22);for(const s of[-1,1])f(RR(s*150-18,-30,36,34,8),'#8a532d');fv(RR(-180,-430,360,360,90),'#f08aa0',0,-260,260,.2,.14);fv(RR(-150,-190,300,130,40),'#f7a8b8',0,-130,180,.2,.1);for(const s of[-1,1])fv(RR(s*190-50,-240,100,220,46),'#e4738c',s*190,-130,120,.2,.16);for(const[a,b]of[[-70,-330],[70,-330],[0,-270]])el(a,b,10,10,'#d95f7b')});
const mesaC=(x,y,o={})=>con(x,y,0,1,()=>{const w_=o.w||330,H_=o.h||0;sombra(0,6,w_,.2);for(const s of[-1,1])li([[s*(w_-70),-170-H_],[s*(w_-50),0]],26,'#9a5c30');g.translate(0,-H_);const p=new Path2D();p.moveTo(-w_,-226);p.lineTo(w_,-226);p.lineTo(w_,-150);const n=Math.round(w_/33);for(let i=0;i<n;i++)p.quadraticCurveTo(w_-(i+.5)*2*w_/n,-118,w_-(i+1)*2*w_/n,-150);p.closePath();fv(p,'#fff8ee',0,-180,w_,.05,.08);g.save();g.clip(p);for(let i=0;i<n*2;i++)f(RR(-w_+i*w_/n,-230,w_/n/2,130,0),'rgba(90,190,160,.28)');f(RR(-w_,-196,2*w_,22,0),'rgba(90,190,160,.28)');g.restore();f(RR(-w_-14,-244,2*w_+28,30,13),'#fffdf6')});
const cojinC=(x,y,e=1,col=['#ffb84d','#e89a2c'])=>con(x,y,0,e,()=>{sombra(0,4,150,.2);fv(S('M-130 -20 Q-150 -120 -124 -220 Q0 -250 124 -220 Q150 -120 130 -20 Q0 6 -130 -20 Z'),col[0],0,-120,150,.25,.16);li([[-112,-206],[0,-120],[112,-206]],5,col[1]);li([[-116,-34],[0,-120],[116,-34]],5,col[1]);el(0,-122,17,17,col[1])});
const cestaC=(x,y)=>con(x,y,0,1,()=>{sombra(0,4,160,.2);for(const[a,b,c]of[[-64,-168,'#e5484f'],[10,-190,'#6fb2e6'],[70,-164,'#ffd35c']]){fv(EL(a,b,52,50),c,a,b,54,.25,.16);for(const k of[-.5,0,.5])con(a,b,.6+k,1,()=>{g.beginPath();g.ellipse(0,k*40,46,15,0,.3,2.8);g.lineWidth=4;g.strokeStyle='rgba(80,30,60,.2)';g.stroke()})}const p=S('M-140 -160 L140 -160 Q136 -30 112 0 L-112 0 Q-136 -30 -140 -160 Z');fv(p,'#d79a58',0,-80,150,.18,.18);g.save();g.clip(p);for(let j=0;j<4;j++)for(let i=0;i<9;i++)li([[-150+i*36+(j%2)*18,-138+j*38],[-128+i*36+(j%2)*18,-138+j*38]],11,'rgba(130,75,30,.32)');g.restore();f(RR(-152,-176,304,30,14),'#b5733c')});
const sillaC=(x,y)=>con(x,y,0,1,()=>{sombra(0,4,130,.2);for(const s of[-1,1])li([[s*80,-110],[s*88,0]],22,'#8a532d');fv(RR(-100,-280,200,170,40),'#8fd0c0',0,-200,120,.2,.14);con(0,-190,0,1,()=>f(S('M0 34 C-50 0 -34 -34 0 -14 C34 -34 50 0 0 34 Z'),'rgba(255,255,255,.7)'));f(RR(-112,-128,224,34,14),'#a5642f')});
const relojC=(x,y,t)=>con(x,y,0,1,()=>{fv(EL(0,0,92,92),'#c9783c',0,0,100,.2,.2);el(0,0,74,74,'#fffaf0');for(let k=0;k<12;k++)el(cos(k*PI/6)*60,sin(k*PI/6)*60,k%3?4:7,k%3?4:7,'#8a532d');li([[0,0],[26,-22]],9,'#5a3418');li([[0,0],[sin(t*.1)*46,-cos(t*.1)*46]],6,'#5a3418');el(0,0,8,8,'#e5484f')});
// ventana redondeada, baja; fuera() se pinta con el origen en el centro del alféizar
const ventanaC=(t,fuera)=>con(CX.ven,1170,0,1,()=>{const p=RR(-250,-560,500,560,70);f(RR(-280,-590,560,620,90),'#a5642f');g.save();g.clip(p);f(p,grad(-560,0,'#8fd0f5','#dff3fb'));nub(-110+sin(t*.1)*20,-430,.7);nub(140,-360,.5);f(S('M-300 -150 Q-60 -240 300 -130 L300 20 L-300 20 Z'),'#8fd07c');fuera&&fuera();g.restore();li([[-130,-500],[-190,-400]],14,'rgba(255,255,255,.35)');f(RR(-300,0,600,36,14),'#c9783c')});
// cortina azul hasta el suelo: x = borde izquierdo, an = ancho
const cortinaC=(t,x,an)=>{const y0=520,y1=1450,n=Math.max(3,Math.round(an/52));const p=new Path2D();p.moveTo(x,y0);p.lineTo(x+an,y0);for(let i=0;i<=n*2;i++){const u=i/(n*2);p.lineTo(x+an*(1-u)+sin(t*1.2+i)*3,y1-(i%2?0:20))}p.closePath();fv(p,'#4f86e0',x+an/2,980,700,.1,.12);g.save();g.clip(p);for(let i=0;i<n;i++)li([[x+(i+.5)*an/n,y0],[x+(i+.5)*an/n+sin(t*1.2+i)*5,y1]],an/n*.34,'rgba(20,50,130,.2)');g.restore()};
const barraC=()=>{li([[CX.ven-340,508],[CX.cor+190,508]],22,'#8a532d');for(const x of[CX.ven-346,CX.cor+196])el(x,508,24,24,'#8a532d')};
// puerta por dentro, con una rendija abajo. o: {ab 0..1, fuera, patas(t) al otro lado}
const puertaC=(t,o={})=>{const D=CX.pue,Y=1470,ab=o.ab||0,HU=S(`M${D-220} ${Y} L${D-220} 660 Q${D-220} 440 ${D} 440 Q${D+220} 440 ${D+220} 660 L${D+220} ${Y} Z`);f(S(`M${D-256} ${Y} L${D-256} 660 Q${D-256} 402 ${D} 402 Q${D+256} 402 ${D+256} 660 L${D+256} ${Y} Z`),'#a5642f');
  g.save();g.clip(HU);f(HU,grad(440,1470,'#9fd8f7','#dff3fb'));f(RR(D-300,1180,600,300,0),'#8fd07c');f(RR(D-300,1392,600,90,0),'#f0d29a');o.fuera&&o.fuera();o.patas&&o.patas();g.restore();
  g.save();g.translate(D+220,0);g.scale(1-ab*.84,1);g.translate(-(D+220),0);const hj=S(`M${D-220} ${Y-78} L${D-220} 660 Q${D-220} 440 ${D} 440 Q${D+220} 440 ${D+220} 660 L${D+220} ${Y-78} Z`);fv(hj,'#c9783c',D,920,540,.16,.16);for(const q of[-120,-40,40,120])li([[D+q,480+abs(q)*.5],[D+q,Y-88]],6,'rgba(90,45,15,.25)');el(D-165,1010,24,24,'#ffe08a');g.restore()};
const patasM=(t,x,golpe=0)=>{for(const s of[-1,1])con(x+s*78,1466-(s>0?golpe*16:0),0,1,()=>{fv(S('M-70 0 Q-74 -62 -10 -66 L-10 -260 L40 -260 L40 -64 Q84 -58 78 0 Z'),AZ,0,-40,90);for(const q of[-28,4,36])li([[q,-26],[q,-4]],8,AZO)})};
// la sala. o: {ab, fuera, patas, ven, cor 0 cerrada..1 descorrida, tras:{sil,mesa,coj,ces,sib,cor} (se pinta detrás de cada mueble), quita:{mesa:1}}
const salaC=(t,o={})=>{const T=o.tras||{},q=o.quita||{},c=(k,fn)=>{T[k]&&T[k]();if(!q[k])fn()};
  f(RR(-3000,-600,7600,2200,0),grad(300,1200,'#e3d8f6','#cfc0ec'));for(let k=0;k<62;k++)for(let j=0;j<5;j++)con(-2900+k*120+(j%2)*60,180+j*210,0,1,()=>{f(S('M0 12 C-18 0 -12 -12 0 -5 C12 -12 18 0 0 12 Z'),'rgba(255,255,255,.42)')});
  f(RR(-3000,1190,7600,230,0),'#fff6e6');for(let k=0;k<62;k++)f(RR(-2980+k*120,1212,96,176,10),'rgba(190,150,100,.1)');f(RR(-3000,1174,7600,24,0),'#fff');f(RR(-3000,1400,7600,44,0),'#fffdf8');
  f(RR(-3000,1444,7600,1100,0),grad(1444,2000,'#e0a56a','#bd7f49'));for(let k=0;k<6;k++)li([[-3000,1450+k*k*16+k*40],[4600,1450+k*k*16+k*40]],5,'rgba(120,65,25,.25)');
  sombra(430,1680,1000,.08);fv(EL(430,1690,1020,120),'#7fcdb8',430,1690,1000,.06,.06);fv(EL(430,1690,860,92),'#a6e0cf',430,1690,900,.06,.04);
  puertaC(t,o);ventanaC(t,o.ven);con(1560,620,sin(t*1.5)*.03,1,()=>{li([[0,-60],[0,10]],6,'#5c3a28');farol(t,.6)});relojC(CX.mesa,640,t);
  barraC();c('cor',()=>o.corI!==undefined?cortinaC(t,mix(CX.ven-110,-1215,o.corI),mix(430,120,o.corI)):cortinaC(t,mix(CX.ven-110,CX.cor,o.cor??1),mix(430,150,o.cor??1)));maceta(CX.mac,1500,1,t);c('sil',()=>sillonC(CX.sil,1520));c('mesa',()=>mesaC(CX.mesa,1540,{h:130}));c('coj',()=>cojinC(CX.coj,1560));c('ces',()=>cestaC(CX.ces,1540));c('sib',()=>sillaC(CX.sib,1530))};
// --- el huerto: lechugas, valla y matas altas
const lechuga=(x,y,e=1,a=0)=>con(x,y,a,e,()=>{for(const[q,r,c]of[[-.9,74,'#5fae4a'],[.9,74,'#5fae4a'],[-.45,80,'#76c45c'],[.45,80,'#76c45c'],[0,78,'#93d873']])con(0,0,q,1,()=>fv(S(`M-16 4 Q-52 ${-r*.5} -30 ${-r} Q-12 ${-r-16} 0 ${-r-4} Q14 ${-r-16} 30 ${-r} Q52 ${-r*.5} 16 4 Z`),c,0,-r*.6,r*.7,.2,.1));li([[0,0],[0,-60]],6,'rgba(255,255,255,.5)')});
const brazada=(e=1)=>con(0,0,0,e,()=>{for(const[x,y,a]of[[-70,-40,-.35],[70,-40,.35],[0,-64,0],[-38,0,-.2],[42,2,.2]])lechuga(x,y,1,a)});
const huertoC=(t,x,y)=>con(x,y,0,1,()=>{f(RR(-560,-60,1060,190,60),'#a9744a');for(let j=0;j<2;j++)for(let i=0;i<6;i++)lechuga(-460+i*170+j*50,20+j*84,.8);for(let i=0;i<9;i++)fv(S(`M${-560+i*130} 60 L${-560+i*130} -130 L${-540+i*130} -156 L${-520+i*130} -130 L${-520+i*130} 60 Z`),'#fff6e6',-540+i*130,-40,90);for(const q of[-96,-10])f(RR(-580,q,1120,22,8),'#f3e3c8')});
const matas=(t,x,y,e=1)=>{for(let k=0;k<5;k++)arbusto(x+(k-2)*150*e,y+(k%2)*16,e*(.72+.1*(k%2)),t+k)};
// --- por fuera: puerta en 760, ventana en 1500, banco de piedra
const casaCabras=(t,ab=0,o={})=>{const D=760,Y=1560;sombra(1000,Y+10,1000,.16);fv(S(`M200 ${Y} L200 640 Q200 570 280 570 L1740 570 Q1820 570 1820 640 L1820 ${Y} Z`),'#ffe1d6',1000,1000,1100,.12,.1);for(const[x,y]of[[260,780],[330,1230],[1140,690],[1690,820],[1180,1420],[1060,1180]])f(RR(x,y,110,46,18),'rgba(220,130,110,.25)');
  f(RR(1380,120,150,300,16),'#c97b5a');fv(S('M90 640 Q130 520 1000 150 Q1870 520 1910 640 Q1000 560 90 640 Z'),'#e0a92e',1000,420,900,.16,.16);for(let j=0;j<3;j++)for(let i=-6;i<7;i++){const x=1000+i*124+(j%2)*62,y=560-j*92-0*i+abs(i)*abs(i)*1.2;if(abs(x-1000)<760-j*190)li([[x-40,y-10],[x,y+14],[x+40,y-10]],8,'rgba(120,80,0,.22)')}
  const H_=S(`M${D-210} ${Y} L${D-210} 900 Q${D-210} 690 ${D} 690 Q${D+210} 690 ${D+210} 900 L${D+210} ${Y} Z`);f(S(`M${D-244} ${Y} L${D-244} 900 Q${D-244} 654 ${D} 654 Q${D+244} 654 ${D+244} 900 L${D+244} ${Y} Z`),'#a5642f');f(H_,grad(690,Y,'#e3d8f6','#cfc0ec'));if(ab>0){g.save();g.clip(H_);f(RR(D-210,1450,420,120,0),'#d99a5e');o.dentro&&o.dentro();g.restore()}
  g.save();g.translate(D-210,0);g.scale(1-ab*.82,1);g.translate(-(D-210),0);fv(H_,'#c9783c',D,1080,520,.16,.16);for(const q of[-120,-40,40,120])li([[D+q,720+abs(q)*.5],[D+q,Y-8]],6,'rgba(90,45,15,.25)');el(D+160,1120,24,24,'#ffe08a');g.restore();f(RR(D-280,Y-10,560,34,12),'#d8c0a0');
  con(1500,1270,0,1,()=>{f(RR(-250,-470,500,500,80),'#a5642f');const p=RR(-222,-442,444,442,60);g.save();g.clip(p);f(p,grad(-440,0,'#ffefb8','#ffe0a0'));o.ven&&o.ven();g.restore();li([[0,-440],[0,0]],14,'#a5642f');f(RR(-270,0,540,34,12),'#c9783c')});con(1130,880,sin(t*1.5)*.04,1,()=>{li([[0,-70],[0,10]],6,'#5c3a28');farol(t,.7)})};
const fueraC=(t,ab=0,o={})=>{prado(t);huertoC(t,-760,1560);casaCabras(t,ab,o)};
const empanada=(x,y,e=1,tro=0)=>con(x,y,0,e,()=>{f(RR(-150,-10,300,20,10),'#e9eef7');fv(S('M-130 -8 Q-126 -84 0 -88 Q126 -84 130 -8 Z'),'#e9a54c',0,-50,130,.25,.18);for(let i=-3;i<4;i++)li([[i*36-10,-70+abs(i)*7],[i*36+10,-30]],7,'#c98332');for(const s of[-1,1])el(s*124,-12,16,10,'#d9923c')});
const trozo=(x,y,e=1,a=0)=>con(x,y,a,e,()=>{fv(S('M-40 0 L40 0 L0 -62 Z'),'#e9a54c',0,-20,40,.25,.15);li([[-36,0],[36,0]],11,'#c98332');el(0,-16,11,7,'#76c45c')});
const platito=(x,y,e=1,mig=1)=>con(x,y,0,e,()=>{el(0,0,52,15,'#cfd9ea');el(0,-5,50,13,'#fff');if(mig)for(const[a,b]of[[-16,-6],[4,-3],[18,-8],[-2,-10]])el(a,b,5,4,'#d9923c')});
