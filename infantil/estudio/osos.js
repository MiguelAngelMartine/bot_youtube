// ============ LA FAMILIA DE OSOS (pies en 0,0). q: 'bruno' | 'mama' | 'papa'. Altos: 470, 690 y 980
const OSO={bruno:{e:1,an:100,al:0,hs:1,p:'#e3a65f',po:'#c98743',ho:'#f9e6c4',ce:'#8a5426'},mama:{e:1.28,an:116,al:66,hs:.97,p:'#c48552',po:'#a66a3b',ho:'#f7dfba',ce:'#6e3f20'},papa:{e:1.62,an:160,al:110,hs:.98,p:'#94603f',po:'#77492e',ho:'#eccfa6',ce:'#4d2c1a'}};
function oso(o){const{t,q='bruno',and=0,lado=1,mir=[0,0],b=[1,0],incl=0,salto=0,sienta=0}=o,K=OSO[q],F=and*2*PI,am=o.am??(and?1:0),E=EM(o,'oso'),{al,an,p,po,ho,ce}=K;performance_t=t;
  g.save();g.scale(lado*K.e,K.e);g.translate(0,-abs(sin(F))*12*am-salto*80);g.rotate(incl+sin(F)*.03*am);epos(E,t);
  el(-an+2,-96,26,24,po);
  // piernas: Bruno lleva un calcetín amarillo y otro azul
  for(const[x,f0,c]of[[an*.38,F+PI,'#4f9fe0'],[-an*.38,F,'#ffd03f']]){const pie=()=>{if(q==='bruno'){fv(S('M-32 4 Q-30 -26 0 -26 Q36 -24 38 2 Q40 24 10 24 L-22 24 Q-34 22 -32 4 Z'),c,2,0,40)}else{fv(EL(4,2,an*.33,25),p,4,0,an*.34);}};
    if(sienta)con(x*1.35,-46,0,1,()=>{li([[0,0],[x*.25,30]],an*.46,p);con(x*.3,40,0,1,()=>{if(q==='bruno'){fv(EL(0,0,34,32),c,0,0,36);}else{fv(EL(0,0,an*.3,an*.28),p,0,0,an*.3);el(0,4,an*.16,an*.13,ho)}})});
    else con(x,-78,sin(f0)*.5*am,1,()=>{const l=max(0,cos(f0))*14*am;li([[0,0],[0,40-l]],an*.5,p);if(q==='bruno'){li([[0,26-l],[0,48-l]],46,c);li([[-20,24-l],[20,24-l]],9,'rgba(255,255,255,.65)')}con(0,55-l,0,1,pie)})}
  const MA={bruno:'#e5484f',mama:'#e0a92e',papa:p}[q],MO={bruno:'#c9353d',mama:'#c38f1c',papa:po}[q],gr=q==='papa'?54:q==='mama'?44:42;
  const A=(s,m)=>{const a=[s*(an-24),-206-al],e=[(a[0]+m[0])/2+s*(o.codo||22),(a[1]+m[1])/2+16];li([a,e,m],gr,MA);if(q!=='papa'){const d=Math.hypot(m[0]-e[0],m[1]-e[1])||1;li([[m[0]-(m[0]-e[0])/d*20,m[1]-(m[1]-e[1])/d*20],[m[0]-(m[0]-e[0])/d*16,m[1]-(m[1]-e[1])/d*16]],gr+6,MO)}fv(EL(m[0],m[1],gr*.62,gr*.58),p,m[0],m[1],gr*.7)};
  const mI=o.manoI||[-an-14+sin(F)*26*am,-116-al*.4],mD=o.mano||[an+14-sin(F)*26*am,-116-al*.4],en_=m=>m[1]<-238-al;
  if(!en_(mI)&&!o.delI)A(-1,mI);
  const c1=S(`M${-an+26} ${-238-al} Q0 ${-272-al} ${an-26} ${-238-al} C${an+18} -176 ${an+16} -56 ${an-28} -40 Q0 -22 ${-an+28} -40 C${-an-16} -56 ${-an-18} -176 ${-an+26} ${-238-al} Z`);fv(c1,p,0,-140,an*1.5,.2,.14);
  g.save();g.clip(c1);const Y0=-280-al;
  if(q==='bruno'){f(RR(-170,Y0,340,214,0),'#e5484f');f(RR(-170,-88,340,20,0),'#c9353d');for(let x=-130;x<140;x+=22)li([[x,-86],[x,-70]],4,'rgba(255,255,255,.28)');f(RR(-170,-68,340,60,0),'#8fa3c9')}
  else if(q==='mama'){f(RR(-190,Y0,380,290,0),'#e0a92e');f(S(`M-44 ${Y0} L44 ${Y0} L0 ${-150} Z`),'#fff6e2');li([[0,-150],[0,-40]],5,'#c38f1c');for(const y of[-128,-88])el(16,y,8,8,'#fff3dc');f(RR(-190,-62,380,60,0),'#8a5fa8');for(const s of[-1,1])costura([[s*88,-112],[s*58,-106],[s*30,-112]],'rgba(255,255,255,.75)')}
  else{el(0,-130,an*.62,130,ho);for(const s of[-1,1])f(S(`M${s*200} ${Y0} L${s*26} ${Y0} C${s*50} -230 ${s*70} -150 ${s*56} -36 L${s*220} -30 Z`),'#2f4a86');for(const s of[-1,1])costura([[s*40,Y0+20],[s*78,-170],[s*68,-44]],'rgba(255,255,255,.6)');for(const y of[-190,-130])el(-82,y,10,10,'#ffd94d')}
  g.restore();vol(c1,0,-140,an*1.5,.1,.15);
  if(q==='bruno')li([[-46,-246],[0,-232],[46,-246]],22,'#c9353d');
  if(!en_(mD)&&!o.delD)A(1,mD);o.lleva&&con(mD[0],mD[1],0,1/K.e,o.lleva);
  con(0,-236-al+E.enc*10,(o.cab||0)+E.cab+sin(t*1.3)*.018,K.hs,()=>{const hy=-98,dx=mir[0]*14,dy=mir[1]*8;
    for(const s of[-1,1])con(s*98,hy-74+E.orj*26,s*E.orj*.3+((t+s+an)%3.7<.18?.1*sin((t+s+an)%3.7/.18*PI):0),1,()=>{fv(EL(0,0,42,42),p,0,0,46,.2,.14);el(0,4,25,25,q==='papa'?'#c99a72':'#f3c69a')});
    const ca=S(`M0 ${hy-104} C94 ${hy-104} 142 ${hy-50} 142 ${hy+12} C142 ${hy+78} 86 ${hy+108} 0 ${hy+108} C-86 ${hy+108} -142 ${hy+78} -142 ${hy+12} C-142 ${hy-50} -94 ${hy-104} 0 ${hy-104} Z`);fv(ca,p,0,hy,165,.24,.14);
    for(const s of[-1,1])el(s*98+dx,hy+40+dy,24,16,'rgba(255,95,90,.32)');
    fv(EL(dx*1.35,hy+50+dy,66,48),ho,dx*1.35,hy+46+dy,70,.25,.08);
    const ci=max(pest(t,an),o.ci||0),oj=q==='papa'?.9:1;for(const s of[-1,1])ojoE(s*52+dx,hy-14+dy,25*oj,31*oj,'#5a3418',mir[0],mir[1],ci,po,E,s);
    for(const s of[-1,1]){const e=ecej(E,s);li([[s*78+dx,hy-58+dy+e[0]*.45],[s*55+dx,hy-72+dy+e[1]*.45],[s*32+dx,hy-64+dy+e[2]*.5]],q==='papa'?14:9,ce)}
    const bx=dx*1.35,by=hy+66+dy;if(bocaE(bx,by-6,o,E,.72))0;else if(b[1]>.08){const w_=27*b[0],h_=7+27*b[1],z=S(`M${bx-w_} ${by-4} Q${bx} ${by-8} ${bx+w_} ${by-4} Q${bx+w_} ${by+h_} ${bx} ${by+h_} Q${bx-w_} ${by+h_} ${bx-w_} ${by-4} Z`);f(z,'#8c2233');g.save();g.clip(z);el(bx,by+h_,w_*.7,h_*.4,'#ff8d8d');g.restore()}else li([[bx-22,by-2],[bx,by+14],[bx+22,by-2]],7,ce);
    fv(EL(dx*1.6,hy+24+dy,27,19),'#5a2f22',dx*1.6,hy+22+dy,28,.3,.1);el(dx*1.6-8,hy+17+dy,8,5,'rgba(255,255,255,.55)');
    if(q==='bruno')for(const[x,r,l]of[[-12,-.5,30],[4,.05,38],[20,.5,28]])con(x,hy-100,r,1,()=>fv(S(`M-11 8 Q-8 ${-l} 6 ${-l} Q14 -10 11 8 Z`),p,0,-10,30));
    if(q==='mama')con(104,hy-92,sin(t*1.6)*.05,1,()=>{for(let k=0;k<8;k++)el(cos(k*PI/4)*22,sin(k*PI/4)*22,13,13,'#fff');el(0,0,13,13,'#ffc93c')});
    gota(-112,hy-50,t,E.sud)});
  if(en_(mI)||o.delI)A(-1,mI);if(en_(mD)||o.delD)A(1,mD);g.restore()}
// ============ RICITOS, la ovejita (pies en 0,0; 480 de alto antes de escalar: casi siempre se dibuja a .5)
const LAN='#fff8ea',ORO='#f6c343',OROO='#d99a1e',GRI='#8f8aa0';
// el rizo dorado, siempre igual
const rizo=(x,y,e=1,a=0)=>con(x,y,a,e,()=>{for(const[z,c]of[[17,OROO],[11,ORO]]){g.beginPath();for(let i=0;i<=40;i++){const u=i/40,r=7+u*25,an=u*PI*3.4;const X=cos(an)*r,Y=sin(an)*r;i?g.lineTo(X,Y):g.moveTo(X,Y)}g.lineWidth=z;g.lineCap=g.lineJoin='round';g.strokeStyle=c;g.stroke()}el(-14,-20,5,4,'rgba(255,255,255,.75)')});
function ricitos(o){const{t,and=0,lado=1,mir=[0,0],b=[1,0],incl=0,salto=0,sienta=0}=o,F=and*2*PI,am=o.am??(and?1:0),E=EM(o,'oveja');performance_t=t;
  g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*14*am-salto*80);g.rotate(incl+sin(F)*.04*am);epos(E,t);
  for(const[x,f0]of[[36,F+PI],[-36,F]]){if(sienta)con(x*1.3,-50,0,1,()=>{li([[0,0],[x*.3,34]],36,GRI);fv(EL(x*.35,46,25,20),'#6f6a82',0,46,26)});else con(x,-76,sin(f0)*.55*am,1,()=>{const l=max(0,cos(f0))*16*am;li([[0,0],[0,48-l]],34,GRI);fv(RR(-22,48-l,46,28,12),'#6f6a82',0,60-l,30)})}
  const A=(s,m)=>{const a=[s*80,-190],e=[(a[0]+m[0])/2+s*14,(a[1]+m[1])/2+14];li([a,e,m],32,GRI);fv(EL(m[0],m[1],21,20),'#6f6a82',m[0],m[1],22)};
  const mI=o.manoI||[-112+sin(F)*24*am,-130],mD=o.mano||[112-sin(F)*24*am,-130],en_=m=>m[1]<-226;
  // cuerpo de lana
  const L=[[-74,-96,48],[74,-96,48],[-94,-156,48],[94,-156,48],[-66,-212,46],[66,-212,46],[0,-76,54],[0,-222,50],[0,-150,92]];for(const[x,y,r]of L)el(x,y+4,r+5,r+5,'#e7d8ba');for(const[x,y,r]of L)el(x,y,r,r,LAN);
  for(const[x,y,e,a]of[[-52,-116,.62,0],[50,-104,.62,1],[0,-160,.62,2.2],[-78,-172,.55,3],[80,-170,.55,4]])rizo(x,y,e,a);
  if(!en_(mI))A(-1,mI);if(!en_(mD))A(1,mD);o.lleva&&con(mD[0],mD[1],0,1,o.lleva);
  con(0,-232+E.enc*12,(o.cab||0)+E.cab+sin(t*1.4)*.02,1,()=>{const hy=-92,dx=mir[0]*13,dy=mir[1]*8;
    for(const s of[-1,1])con(s*92,hy-16,s*(.34+E.orj*.75)+((t+s)%3.1<.18?.16*sin((t+s)%3.1/.18*PI):0),1,()=>{fv(EL(s*40,0,50,24),'#fbeee0',s*40,0,50,.1,.12);el(s*42,3,32,13,'#ffc2b8')});
    const ca=S(`M0 ${hy-92} C76 ${hy-92} 110 ${hy-46} 108 ${hy+10} C106 ${hy+74} 62 ${hy+104} 0 ${hy+104} C-62 ${hy+104} -106 ${hy+74} -108 ${hy+10} C-110 ${hy-46} -76 ${hy-92} 0 ${hy-92} Z`);fv(ca,'#fff3e4',0,hy,130,.2,.1);
    for(const s of[-1,1])el(s*72+dx,hy+40+dy,23,15,'rgba(255,110,120,.38)');
    const ci=max(pest(t,55),o.ci||0);for(const s of[-1,1])ojoE(s*42+dx,hy-2+dy,24,31,'#4a6f9a',mir[0],mir[1],ci,'#f1ddc8',E,s);
    for(const s of[-1,1]){const e=ecej(E,s);li([[s*64+dx,hy-44+dy+e[0]*.4],[s*44+dx,hy-54+dy+e[1]*.4],[s*25+dx,hy-46+dy+e[2]*.45]],8,'#b8893a')}
    const bx=dx*1.3,by=hy+62+dy;if(bocaE(bx,by-4,o,E,.62))0;else if(b[1]>.08){const w_=24*b[0],h_=7+24*b[1],z=S(`M${bx-w_} ${by-4} Q${bx} ${by-8} ${bx+w_} ${by-4} Q${bx+w_} ${by+h_} ${bx} ${by+h_} Q${bx-w_} ${by+h_} ${bx-w_} ${by-4} Z`);f(z,'#8c2233');g.save();g.clip(z);el(bx,by+h_,w_*.7,h_*.4,'#ff8d8d');g.restore()}else li([[bx-19,by],[bx,by+13],[bx+19,by]],6,'#a06a5a');
    fv(S(`M${dx*1.5-17} ${hy+33+dy} Q${dx*1.5} ${hy+26+dy} ${dx*1.5+17} ${hy+33+dy} Q${dx*1.5+6} ${hy+50+dy} ${dx*1.5} ${hy+50+dy} Q${dx*1.5-6} ${hy+50+dy} ${dx*1.5-17} ${hy+33+dy} Z`),'#f08a90',dx*1.5,hy+38+dy,18);
    if(o.bigote)for(const s of[-1,1])fv(EL(bx+s*17,by-6,21,10,s*.25),'#f2a84a',bx,by-6,24);
    for(const[x,y,e,a]of[[-84,-64,1.02,1],[84,-64,1.02,2.6],[-50,-104,1.14,0],[50,-104,1.14,3.4],[0,-118,1.24,5],[-16,-84,.9,2],[26,-82,.9,4.2]])rizo(x,hy+y,e,a);
    gota(-92,hy-40,t,E.sud)});
  if(en_(mI))A(-1,mI);if(en_(mD))A(1,mD);g.restore()}
// ============ LA CASA DE LOS OSOS. Color de cada uno: azul papá, mostaza mamá, rojo Bruno, dorado Ricitos
const COL={papa:['#3f63ad','#2f4a86'],mama:['#e0a92e','#c38f1c'],bruno:['#e5484f','#c9353d'],rici:['#f6c343','#d99a1e']};
// --- tazón: base en 0,0; 170 de ancho y 100 de alto. o: {lleno 0..1, humo 0..1, rizo, lado}
const tazon=(t,x,y,e,q,o={})=>con(x,y,o.giro||0,e,()=>{const[c1,c2]=COL[q],ll=o.lleno??1;if(!o.aire)sombra(0,2,100,.2);f(RR(-36,-14,72,16,6),c2);const p=S('M-85 -96 C-84 -30 -54 -8 0 -8 C54 -8 84 -30 85 -96 Z');fv(p,c1,0,-54,90,.28,.2);li([[-70,-54],[0,-40],[70,-54]],6,'rgba(255,255,255,.55)');el(0,-96,85,19,c2);el(0,-96,76,15,ll>.02?'#8a4a24':'#fff3dc');if(ll>.02){el(0,-94,72*mix(.8,1,ll),13,'#f2a24a');for(const[a,b]of[[-34,-96],[14,-91],[42,-97]])el(a,b,8,4,'#e5713a')}else el(0,-91,54,8,'rgba(150,110,70,.25)');
  if(o.humo>.02){g.save();g.globalAlpha=1;for(let k=0;k<3;k++){const u=(t*.42+k/3)%1,a=sin(PI*u)*.85*o.humo;g.beginPath();for(let i=0;i<=14;i++){const v=i/14,yy=-104-(u*70+v*80)*(o.alto||1),xx=(k-1)*44+sin(v*6+t*2.6+k*2)*12;i?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.lineWidth=13;g.lineCap='round';g.strokeStyle=`rgba(255,255,255,${a})`;g.stroke()}g.restore()}
  o.rizo&&rizo(62,-104,.62/Math.sqrt(e),.4)});
const TE={papa:2.1,mama:1.45,bruno:.95,rici:.55};
// --- silla de frente: suelo en 0,0. k: 0 entera, 1 rota. o: {dentro, cojin 0..1, rizo, sinD (le falta la pata derecha), hunde}
const SE={papa:1.95,mama:1.4,bruno:.92};
const sillaO=(t,x,y,q,o={})=>con(x,y,0,SE[q],()=>{const k=o.k||0,[c1,c2]=COL[q],baja=118*k*k,M='#b5733c',MO='#8a532d',sa=som(k);sombra(0,4,170,.22);
  con(0,baja,sa*-.05,1,()=>{for(const s of[-1,1])li([[s*92,-150],[s*86,-20-baja*.9]],20,MO);
    fv(S('M-112 -140 L-112 -330 Q-112 -396 -46 -396 L46 -396 Q112 -396 112 -330 L112 -140 Z'),M,0,-280,170,.16,.16);fv(RR(-86,-368,172,190,38),c1,0,-280,130,.2,.16);f(S('M0 -262 C-46 -292 -26 -326 0 -302 C26 -326 46 -292 0 -262 Z'),'rgba(255,255,255,.65)')});
  // patas de delante
  for(const s of[-1,1]){if(s>0&&o.sinD)continue;con(s*mix(96,120,sa),mix(-140,-18,sa),s*-1.42*sa,1,()=>{fv(RR(-14,0,28,mix(140,118,sa),8),M,0,60,70,.16,.16);f(RR(-16,mix(122,100,sa),32,18,7),MO)})}
  con(0,baja,sa*-.05,1,()=>{fv(RR(-126,-166,252,40,14),M,0,-148,140,.18,.12);if(q==='mama'){fv(S('M-116 -160 Q-124 -214 -70 -214 L70 -214 Q124 -214 116 -160 Z'),c1,0,-186,120,.25,.12)}else fv(RR(-112,-186,224,28,13),c1,0,-172,120,.25,.12);
    if(o.cojin>0)con(0,-184,0,o.cojin,()=>cojin(t));
    if(o.dentro){g.save();if(o.hunde)g.clip(RR(-300,-900,600,748,0));o.dentro();g.restore()}
    if(q==='mama'&&o.hunde)fv(S('M-116 -152 Q-130 -250 -60 -238 Q0 -206 60 -238 Q130 -250 116 -152 Z'),c1,0,-190,120,.25,.12);
    for(const s of[-1,1])if(q!=='bruno'){li([[s*120,-250],[s*122,-150]],20,MO);fv(RR(s*122-26,-268,52,26,12),M,s*122,-256,30)}o.rizo&&rizo(54,-196,.62/Math.sqrt(SE[q]),1)})});
const cojin=(t,e=1)=>con(0,0,0,e,()=>{fv(S('M-104 0 Q-122 -58 -84 -62 Q0 -74 84 -62 Q122 -58 104 0 Q0 12 -104 0 Z'),OROO,0,-30,110,.2,.1);for(let i=0;i<9;i++)rizo(-84+i*21,-32+(i%2?12:-12),.72,i*1.3)});
// la pata suelta de la silla de Bruno
const pataS=(x,y,a,e=.92)=>con(x,y,a,e,()=>{fv(RR(-14,-65,28,130,8),'#b5733c',0,0,70,.16,.16);f(RR(-16,48,32,18,7),'#8a532d')});
// --- cama de lado: cabecero a la izquierda, suelo en 0,0; 400 de largo. o: {dentro, bulto 0..1, sube (colcha), rizo}
const CE_={papa:1.95,mama:1.42,bruno:1};
const camaO=(t,x,y,q,o={})=>con(x,y,0,CE_[q],()=>{const[c1,c2]=COL[q],M='#b5733c',MO='#8a532d',bu=o.bulto||0,su=o.sube||0,re=sin(t*1.9)*5*bu;sombra(210,6,280,.22);f(RR(-4,-34,24,38,5),MO);f(RR(392,-34,24,38,5),MO);
  fv(S('M-16 -20 L-16 -240 Q-16 -300 20 -300 Q56 -300 56 -240 L56 -20 Z'),M,10,-160,160,.16,.16);f(RR(0,-112,410,86,10),MO);fv(RR(8,-150,400,62,20),'#fff6e6',200,-120,220,.1,.1);
  if(!o.sinAlm){fv(S('M34 -142 Q24 -214 76 -212 L128 -212 Q164 -210 156 -142 Z'),'#fff',96,-176,70,.2,.12);f(S('M44 -150 Q92 -138 148 -150 L146 -162 Q92 -152 46 -162 Z'),c1)}
  o.dentro&&o.dentro();
  const h1=-160-su-bu*58-re,p=S(`M${150-su*.5} ${-150-su} Q${200} ${h1-10} ${262} ${h1+bu*14} Q330 ${mix(-160,-166,bu)} 408 -152 Q420 -110 416 -46 L${146-su*.5} -46 Q${138-su*.5} -100 ${150-su*.5} ${-150-su} Z`);f(p,c1);g.save();g.clip(p);for(let i=0;i<7;i++)for(let j=0;j<4;j++)if((i+j)%2)f(RR(140+i*42,-240+j*50+su*-.2,42,50,4),'rgba(255,255,255,.2)');g.restore();vol(p,290,-110,200,.12,.16);li([[152-su*.5,-148-su],[150-su*.5,-92],[150-su*.5,-50]],16,'#fff6e6');
  fv(S('M388 -14 L388 -170 Q388 -206 408 -206 Q430 -206 430 -170 L430 -14 Z'),M,410,-100,90,.16,.16);o.delante&&o.delante();o.rizo&&rizo(112,-218,.62/Math.sqrt(CE_[q]),2)});
// ovejita tumbada en su almohada (coordenadas de la cama); e: escala propia de la cama
const tumbada=(t,q,o={})=>{const k=.5/CE_[q];con(262,-166,-1.38,k,()=>ricitos({t,ci:1,quieto:1,mir:[0,0],b:[1,0],manoI:[-70,-150],mano:[60,-140],...o}))};
// --- cortina verde, de x0 a x1. ab: 0 cerrada, 1 abierta; ro: ronquido 0..1 (se hincha)
const cortina=(t,x0,x1,ab=0,ro=0)=>{const y0=470,y1=1610,m=(x0+x1)/2;li([[x0-60,y0-14],[x1+60,y0-14]],26,'#8a532d');el(x0-66,y0-14,26,26,'#8a532d');el(x1+66,y0-14,26,26,'#8a532d');
  for(const s of[-1,1]){const an=(x1-x0)/2*mix(1,.14,som(ab)),a=s<0?x0:x1-an,b=a+an,n=Math.max(4,Math.round(mix(9,5,ab)));const p=new Path2D();p.moveTo(a,y0);p.lineTo(b,y0);for(let i=0;i<=n*2;i++){const u=i/(n*2),xx=mix(b,a,u),hi=ro*exp(-Math.pow((xx-(x1-420))/330,2));p.lineTo(xx+sin(t*1.1+i)*4,y1-(i%2?0:26)+hi*-30)}p.closePath();fv(p,'#58b07c',(a+b)/2,1000,1000,.08,.1);g.save();g.clip(p);for(let i=0;i<n;i++){const X=a+(i+.5)*an/n,hi=ro*60*exp(-Math.pow((X-(x1-420))/330,2));g.beginPath();g.moveTo(X,y0);g.quadraticCurveTo(X+sin(t*1.1+i)*6+hi,1150,X+hi*.6,y1+10);g.lineWidth=an/n*.34;g.strokeStyle='rgba(20,90,60,.22)';g.stroke();g.beginPath();g.moveTo(X+an/n*.34,y0);g.quadraticCurveTo(X+an/n*.34+sin(t*1.1+i)*6+hi,1150,X+an/n*.34+hi*.6,y1+10);g.lineWidth=an/n*.16;g.strokeStyle='rgba(255,255,255,.2)';g.stroke()}g.restore();for(let i=0;i<n;i++){g.beginPath();g.arc(a+(i+.5)*an/n,y0-12,20,0,7);g.lineWidth=7;g.strokeStyle='#ffd94d';g.stroke()}}};
// --- la oveja mayor, pastando (pies en 0,0)
const ovejaM=(x,y,e,t,lado=1)=>con(x,y,0,e,()=>{g.scale(lado,1);for(const q of[-70,-40,46,76])li([[q,-60],[q,0]],22,'#8f8aa0');const L=[[-70,-120,58],[0,-140,66],[70,-118,58],[-30,-88,54],[40,-86,54]];for(const[a,b,r]of L)el(a,b+4,r+5,r+5,'#e7d8ba');for(const[a,b,r]of L)el(a,b,r,r,'#fff8ea');for(const[a,b,r]of[[-60,-120,0],[6,-140,2],[62,-110,4],[-10,-84,1]])rizo(a,b,.7,r);con(122,-130+sin(t*1.1)*10,.35+sin(t*1.1)*.12,1,()=>{for(const s of[-1,1])con(-10,-26,s*.5,1,()=>el(s*26,0,30,13,'#ffdccf'));fv(EL(10,0,46,38),'#fff3e4',10,0,50);for(let i=0;i<4;i++)rizo(-26+i*14,-32,.62,i);el(18,-8,6,8,'#3a2436');el(46,6,7,5,'#f08a90')})});
// --- de espaldas y pequeños, paseando por la colina (pies en 0,0)
const espaldas=(t,q)=>{const a=sin(t*5),K={papa:['#94603f','#2f4a86',1.05,250],mama:['#c48552','#e0a92e',.78,200],bruno:['#e3a65f','#e5484f',.52,180],farolina:['#8d4a26','#f58220',.78,190],madre:['#8d4a26','#5d9fe0',.9,160]}[q];con(0,-abs(a)*6,a*.03,K[2],()=>{for(const s of[-1,1])li([[s*34,-50],[s*34,-4-max(0,s*a)*14]],34,q==='farolina'?'#4c9a4b':q==='madre'?'#8a532d':K[0]);fv(S(`M-60 -230 Q0 -256 60 -230 L${K[3]/2} -44 Q0 -24 ${-K[3]/2} -44 Z`),K[1],0,-140,120);for(const s of[-1,1])li([[s*64,-206],[s*(88+s*a*6),-150],[s*94,-104]],26,K[1]);
  if(q==='farolina'){for(let i=0;i<12;i++)el(cos(i*.53)*62,-304+sin(i*.53)*56,34,34,i%2?PEL:PEC);el(0,-300,66,62,PEL)}else if(q==='madre'){el(0,-300,70,72,PEL);el(0,-384,36,32,PEC)}else{for(const s of[-1,1])el(s*62,-372,28,28,K[0]);fv(EL(0,-312,90,80),K[0],0,-312,100)}})};
// --- el prado con camino (suelo de los personajes hacia 1700)
const prado=(t,x=300)=>{con(-237,-332,0,1.25,()=>campo(t,x));f(RR(-2400,1330,6800,1100,0),grad(1330,1900,'#79c561','#5fae4f'));for(let k=0;k<72;k++){const q=-2300+k*92;li([[q,1400+rnd(k)*60],[q+sin(t*2+k)*4,1374+rnd(k)*60]],6,'#4f9f43')}
  g.beginPath();g.moveTo(-2400,1620);for(let i=-2400;i<=4400;i+=40)g.lineTo(i,1614+10*sin(i*.011));g.lineTo(4400,1830);for(let i=4400;i>=-2400;i-=40)g.lineTo(i,1822+12*sin(i*.009));g.closePath();g.fillStyle='#f0d29a';g.fill();for(let k=0;k<36;k++)el(-2300+k*187,1660+rnd(k)*120,24+rnd(k+9)*14,9,'rgba(190,145,85,.4)');
  for(let k=0;k<36;k++)fl(-2330+k*187,1900+rnd(k+3)*80,1.25,['#ff7a9c','#fff','#ffb03b','#b58cf0'][k%4],t,k)};
// --- fuera: la casa. Puerta en x=760 (460 de ancho), ventana en 1590, farolillo en 1110. ab: 0 cerrada, 1 abierta. o: {rizo, tiembla}
const casaOsos=(t,ab=1,o={})=>{const D=760,Y=1560;sombra(1000,Y+10,1000,.16);
  fv(S(`M150 ${Y} L150 620 Q150 540 240 540 L1760 540 Q1850 540 1850 620 L1850 ${Y} Z`),'#f6e3c2',1000,1000,1100,.12,.12);for(const[x,y]of[[230,760],[330,1180],[1240,640],[1700,760],[1640,1330],[1220,1420],[260,1440],[1040,700]])f(RR(x,y,110,46,18),'rgba(205,160,105,.38)');
  f(RR(1420,60,170,330,16),'#d98f6a');f(RR(1400,40,210,46,14),'#b9704c');
  fv(S('M40 600 Q60 540 130 480 Q520 130 1000 120 Q1480 130 1870 480 Q1940 540 1960 600 Q1000 500 40 600 Z'),'#3f9f98',1000,340,1000,.16,.18);for(let j=0;j<3;j++)for(let i=-7;i<8;i++){const x=1000+i*(118-j*10)+(j%2)*58,y=516-j*108-abs(i)*abs(i)*-(2.2)-(j*-4);if(abs(x-1000)<820-j*170)li([[x-40,y-10],[x,y+16],[x+40,y-10]],8,'rgba(15,80,80,.28)')}
  const AR=S(`M${D-250} ${Y} L${D-250} 860 Q${D-250} 604 ${D} 604 Q${D+250} 604 ${D+250} 860 L${D+250} ${Y} Z`),HU=S(`M${D-216} ${Y} L${D-216} 866 Q${D-216} 640 ${D} 640 Q${D+216} 640 ${D+216} 866 L${D+216} ${Y} Z`);f(AR,'#a5642f');f(HU,grad(540,Y,'#c9dcf0','#e9cf9f'));
  if(ab>0){g.save();g.clip(HU);f(RR(D-216,1440,432,130,0),'#d99a5e');o.dentro&&o.dentro();g.restore()}
  g.save();g.translate(D-216,0);g.transform(1-ab*.78,ab*.0,0,1,0,0);g.translate(-(D-216),0);fv(HU,'#c9783c',D,1040,560,.16,.16);for(const q of[-120,-40,40,120])li([[D+q,672+abs(q)*.5],[D+q,Y-8]],6,'rgba(90,45,15,.25)');el(D+160,1070,24,24,'#ffe08a');f(S(`M${D} 930 C${D-80} 870 ${D-46} 806 ${D} 850 C${D+46} 806 ${D+80} 870 ${D} 930 Z`),'#ffe08a');o.rizo&&con(D+196,1290,0,1,()=>{g.scale(1/(1-ab*.78),1);rizo(0,0,o.rizo,0)});g.restore();
  f(RR(D-300,Y-14,600,44,16),'#d9c3a0');f(RR(D-330,Y+18,660,34,14),'#c5ab83');
  con(1110,830,sin(t*1.5)*.04+(o.tiembla||0)*sin(t*38)*.16,1.5,()=>{li([[-50,-40],[-50,-46],[0,-46],[0,0]],8,'#5c3a28');farol(t,.75)});
  con(1590,960,0,1,()=>{el(0,0,200,200,'#a5642f');el(0,0,174,174,'#ffe9b8');li([[0,-174],[0,174]],14,'#a5642f');li([[-174,0],[174,0]],14,'#a5642f');f(RR(-200,196,400,44,14),'#b5733c');for(let k=0;k<7;k++)fl(-168+k*56,206,1.1,['#ff7a9c','#fff','#ffb03b'][k%3],t,k)})};
// --- dentro: puerta en -1000, mesa de -600 a 1050 (tablero en 1330), ventana en 1500, sillas en 1950/2420/2790, camas desde 3150
const MX={papa:-300,mama:150,bruno:600,rici:860},SX={papa:1960,mama:2440,bruno:2810},CX_={papa:3190,mama:4090,bruno:4770};const VX=1480,VY=800;
const sala=(t,o={})=>{
  f(RR(-1900,-400,7800,1900,0),grad(200,1400,'#dbe8f7','#c6d9ef'));for(let k=0;k<66;k++)f(RR(-1900+k*120,-400,5,1840,0),'rgba(90,120,170,.14)');for(let k=0;k<60;k++)con(-1840+(k%30)*260+(k>29?130:0),k>29?420:180,0,1,()=>{for(let j=0;j<5;j++)el(cos(j*1.257)*10,sin(j*1.257)*10,8,8,'rgba(255,255,255,.55)');el(0,0,6,6,'rgba(240,190,90,.6)')});
  f(RR(-1900,1180,7800,230,0),'#eef4fb');for(let k=0;k<66;k++)f(RR(-1880+k*120,1204,96,180,10),'rgba(120,150,195,.12)');f(RR(-1900,1164,7800,24,0),'#fff');f(RR(-1900,1400,7800,44,0),'#fff');
  f(RR(-1900,1444,7800,1000,0),grad(1444,2000,'#e0a56a','#bd7f49'));for(let k=0;k<6;k++)li([[-1900,1450+k*k*16+k*40],[5900,1450+k*k*16+k*40]],5,'rgba(120,65,25,.25)');
  // puerta por dentro. ab: abierta
  const ab=o.ab||0,D=-1000,Y=1470,HU=S(`M${D-216} ${Y} L${D-216} 690 Q${D-216} 460 ${D} 460 Q${D+216} 460 ${D+216} 690 L${D+216} ${Y} Z`);f(S(`M${D-250} ${Y} L${D-250} 690 Q${D-250} 424 ${D} 424 Q${D+250} 424 ${D+250} 690 L${D+250} ${Y} Z`),'#a5642f');
  if(ab>0){g.save();g.clip(HU);con(-2060,120,0,.8,()=>{prado(t,700)});o.fuera&&o.fuera();g.restore()}g.save();g.translate(D-216,0);g.scale(1-ab*.8,1);g.translate(-(D-216),0);fv(HU,'#c9783c',D,960,560,.16,.16);for(const q of[-120,-40,40,120])li([[D+q,500+abs(q)*.5],[D+q,Y-8]],6,'rgba(90,45,15,.25)');el(D+160,1010,24,24,'#ffe08a');g.restore();
  // ventana redonda que da a la colina
  con(VX,VY,0,1,()=>{el(0,0,322,322,'#a5642f');el(0,0,298,298,'#c98a50');const v=EL(0,0,270,270);g.save();g.clip(v);f(v,grad(-270,270,'#8fd3f6','#e4f6ff'));nub(-120+(t*5)%50,-170,.7);nub(150,-120,.55);f(S('M-300 90 Q-60 -30 300 60 L300 320 L-300 320 Z'),'#a3da8e');arb(190,70,.42,t,1);f(S('M-300 150 Q40 20 300 150 L300 320 L-300 320 Z'),'#7cc767');ovejaM(-150,150,.42,t);if(o.paseo){const u=o.paseoX??((t*6)%40);[['papa',-60],['mama',18],['madre',84],['farolina',146],['bruno',204]].forEach(([q,x],i)=>con(x-20+u,(q==='papa'?140:150)+i*4,0,.52,()=>espaldas(t+i*.4,q)))}o.venta&&o.venta();g.restore();li([[0,-298],[0,-262]],14,'#c98a50');for(const s of[-1,1])con(s*262,-284,s*.02*sin(t*1.1),1,()=>fv(S(`M0 0 L${-s*130} 0 C${-s*112} 180 ${s*10} 270 ${s*6} 500 L${s*96} 500 L${s*88} 0 Z`),'#ffc25e',0,220,290,.14,.12));li([[-390,-294],[390,-294]],22,'#8f5a2e');for(const s of[-1,1])el(s*396,-294,22,22,'#8f5a2e');f(RR(-220,300,440,34,12),'#a5642f')});
  // estante con miel y farolillo
  con(300,640,0,1,()=>{f(RR(-330,0,660,26,8),'#b5733c');for(const[x,c]of[[-240,'#ffb03b'],[-130,'#e5713a'],[-20,'#ffb03b']]){fv(RR(x-42,-100,84,100,22),c,x,-50,60,.3,.14);f(RR(x-46,-118,92,26,10),'#fff3dc');f(RR(x-26,-66,52,34,8),'rgba(255,255,255,.7)')}con(150,-96,0,.95,()=>farol(t,.7));fv(RR(236,-84,60,84,12),'#8d7be0',266,-40,50);fl(266,-80,1.3,'#ff7a9c',t,1)});
  // alfombra, sillas y camas con su cortina
  el(2390,1660,760,84,'#8d7be0');el(2390,1660,690,68,'#b3a5ef');el(2390,1660,520,48,'#8d7be0');
  if(!o.sinCamas){const h=o.camas||{};f(RR(3060,500,2300,960,0),'rgba(60,70,120,.12)');el(4200,1672,1080,60,'#f3a8b6');for(const q of['papa','mama','bruno'])camaO(t,CX_[q],1610,q,h[q]||{});cortina(t,3060,5360,o.co??0,o.ro||0)}
  if(!o.sinSillas){const h=o.sillas||{};for(const q of['papa','mama','bruno'])if(h[q]!==0)sillaO(t,SX[q],1620,q,h[q]||{})}};
// la mesa, con mantel. Lo de detrás se pinta antes
const mesaO=(t,o={})=>{const x0=-600,x1=1050,Y=1330;sombra(225,1690,900,.18);for(const x of[x0+70,x1-70])f(RR(x-24,1500,48,180,10),'#8a532d');const p=new Path2D();p.moveTo(x0-10,Y);p.lineTo(x1+10,Y);p.lineTo(x1+4,1560);for(let i=0;i<=22;i++)p.quadraticCurveTo(x1+4-(i-.5)*75.4,1592,x1+4-i*75.4,1560);p.closePath();fv(p,'#fff8ee',225,1440,900,.05,.08);g.save();g.clip(p);for(let i=0;i<23;i++)f(RR(x0-10+i*76,Y,38,280,0),'rgba(240,120,110,.24)');for(let j=0;j<4;j++)f(RR(x0-20,Y+24+j*66,1700,33,0),'rgba(240,120,110,.24)');g.restore();f(RR(x0-24,Y-18,x1-x0+48,34,14),'#fffdf6');f(RR(x0-24,Y+8,x1-x0+48,8,4),'rgba(200,120,100,.25)');
  const T=o.tz||{};for(const q of['papa','mama','bruno','rici'])if(T[q])tazon(t,MX[q],Y-8,TE[q]*(T[q].e||1),q,T[q])};
