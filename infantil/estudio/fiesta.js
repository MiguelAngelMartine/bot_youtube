// ============ CENICIENTA, EL HADA HORTELANA Y SU FIESTA (cuento 3). Pies en 0,0
const MOR='#cf9265',MORO='#b47749',CAS='#4b2f23',CASO='#382119',CEN='#a9adbb',CENO='#888d9f',AMA='#ffd24a',AMAO='#e3a92a',LIM='#a9cf4f',LIMO='#86ad36',NEG='#33272f',NEGO='#4a3a44';
// pie descalzo: tobillo en 0,0, apunta a la derecha. m: dedos que se mueven 0..1
const pieD=(t,piel=PI_,m=0,e=1)=>con(0,0,0,e,()=>{fv(S('M-26 -14 Q-30 30 -24 38 Q20 48 60 43 Q76 30 58 8 Q36 2 22 -14 Z'),piel,10,14,54,.2,.12);for(let k=0;k<5;k++){const a=m*sin(t*11+k*1.1)*7;fv(EL([66,70,67,60,52][k],[34,23,14,7,2][k]-a,[12,9.5,9,8.5,8][k],[10,8.5,8,7.5,7][k],-.25),piel,66,24-k*6-a,15,.24,.16)}});
// zapato bajo con botón. Suela en 0,0, apunta a la derecha
const zapato=(x,y,e,col,bot,r=0)=>con(x,y,r,e,()=>{fv(S('M-46 -62 Q-54 -20 -50 -6 L72 -6 Q84 -12 78 -28 Q64 -46 30 -48 Q12 -50 4 -62 Q-20 -46 -46 -62 Z'),col,8,-32,72,.28,.14);f(S('M-46 -62 Q-20 -46 4 -62 Q-20 -76 -46 -62 Z'),'rgba(70,35,30,.55)');f(RR(-54,-10,136,14,7),'rgba(120,70,40,.85)');if(bot){li([[-30,-44],[2,-34],[26,-46]],8,'rgba(255,255,255,.45)');fv(EL(20,-38,11,11),bot,20,-38,12,.3,.1)}});
const zapCal=(x,y,e,r=0)=>con(x,y,r,e,()=>{fv(S('M-78 -92 Q-96 -30 -84 -8 L96 -8 Q128 -30 108 -62 Q84 -88 42 -82 Q26 -80 20 -94 Q-28 -72 -78 -92 Z'),'#f58a2c',10,-46,110,.28,.16);for(const q of[-44,0,48])li([[q,-80],[q*1.15-6,-46],[q,-10]],6,'rgba(190,80,10,.35)');f(S('M-78 -92 Q-28 -72 20 -94 Q-28 -112 -78 -92 Z'),'rgba(110,45,10,.7)');li([[104,-64],[118,-84],[110,-100]],13,'#5b8f3c');fv(EL(84,-72,22,11,-.4),'#7cc95f',84,-72,22)});
// calz: 'z' zapato | 'd' descalzo
const pier=(t,x,f0,am,y0,l0,col,anc,calz)=>con(x,y0,sin(f0)*.45*am,1,()=>{const l=max(0,cos(f0))*20*am;li([[0,0],[0,l0-l]],anc,col);con(0,l0-l,-sin(f0)*.2*am,1,calz)});
// CENICIENTA, 6 años, ~650. o.pD/o.pI:'d' pie descalzo (derecho/izquierdo), dedos 0..1, sienta, esconde 0..1
function ceni(o){const{t,and=0,lado=1,mir=[0,0],b=[1,0],incl=0,salto=0}=o,F=and*2*PI,am=o.am??(and?1:0),E=EM(o);performance_t=t;const col=o.color||0;
  g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*13*am-salto*75);g.rotate(incl+sin(F)*.025*am);epos(E,t);
  const cz=d=>()=>d?pieD(t,MOR,o.dedos||0,.86):zapato(0,38,.78,AMA,RO);
  const P=[[44,F+PI,o.pD==='d'],[-46,F,o.pI==='d']];
  if(o.sienta)for(const[x,,d]of P){const k=x>0?1-(o.esconde||0):1;con(x*1.25,-118,0,1,()=>{li([[0,0],[x*.35+14*k,40+32*k]],34,MOR);con(x*.35+16*k,44+34*k,0,1,()=>{g.scale(k*.5+.5,k*.5+.5);cz(d)()})})}
  else for(const[x,f0,d]of P)pier(t,x,f0,am,-160,118,MOR,34,cz(d));
  const A=(s,m)=>{const a=[s*66,-352],e=[(a[0]+m[0])/2+s*(o.codo??20),(a[1]+m[1])/2+20];li([a,e,m],32,MOR);li([a,[a[0]+(e[0]-a[0])*.55,a[1]+(e[1]-a[1])*.55]],46,CENO);el(m[0],m[1],23,23,MOR)};
  const i0=[-106+sin(F)*34*am,-222],d0=[106-sin(F)*34*am,-222],mI=o.mI||i0,mD=o.mD||d0,ar=m=>m[1]<-392;
  const v=sin(F+.6)*12*am+sin(t*1.6)*3;
  fv(S(`M-62 -384 Q0 -408 62 -384 C84 -310 ${112+v} -220 ${130+v} -138 Q0 -104 ${-130+v} -138 C${-112+v} -220 -84 -310 -62 -384 Z`),CEN,0,-260,160);f(S(`M${-127+v} -152 Q0 -118 ${127+v} -152 L${130+v} -138 Q0 -104 ${-130+v} -138 Z`),CENO);
  li([[-78,-296],[0,-280],[78,-296]],12,CENO);for(const s of[-1,1]){f(RR(s*56-24,-250,48,50,12),CENO);li([[s*56-24,-240],[s*56+24,-240]],8,AMA)}
  fv(S('M-56 -388 Q0 -410 56 -388 Q60 -350 26 -346 Q8 -350 0 -366 Q-8 -350 -26 -346 Q-60 -350 -56 -388 Z'),AMA,0,-376,60,.2,.08);
  if(!ar(mI))A(-1,mI);if(!ar(mD))A(1,mD);o.lleva&&con(mD[0],mD[1],0,1,o.lleva);f(RR(-22,-406,44,30,12),MORO);
  con(0,-382+E.enc*12,(o.cab||0)+E.cab+sin(t*1.4)*.018,1,()=>{const hy=-122,dx=mir[0]*15,dy=mir[1]*8;
    fv(S(`M-134 ${hy+74} C-172 ${hy-186} 172 ${hy-186} 134 ${hy+74} Q128 ${hy+100} 96 ${hy+92} L-96 ${hy+92} Q-128 ${hy+100} -134 ${hy+74} Z`),CAS,0,hy-50,175,.14,.14);
    for(const s of[-1,1])el(s*116,hy+22,20,24,MORO);
    fv(S(`M-117 ${hy-10} C-118 ${hy-134} 118 ${hy-134} 117 ${hy-10} C119 ${hy+82} 62 ${hy+118} 0 ${hy+118} C-62 ${hy+118} -119 ${hy+82} -117 ${hy-10} Z`),MOR,0,hy,150,.2,.12);
    for(const s of[-1,1]){el(s*76+dx,hy+54+dy,27+E.rub*4+col*6,18+E.rub*3+col*4,`rgba(240,74,74,${.3+E.rub*.1+col*.3})`);}
    const ci=max(pest(t,71),o.ci||0);for(const s of[-1,1]){ojoE(s*48+dx,hy+4+dy,28,36,'#5b3a22',mir[0],mir[1],ci,'#c48659',E,s);const e=ecej(E,s);li([[s*74+dx,hy-42+dy+e[0]*.45],[s*52+dx,hy-56+dy+e[1]*.45],[s*28+dx,hy-46+dy+e[2]*.5]],11,CASO)}
    el(dx*1.3,hy+34+dy,13,10,'#b0703f');const bx=dx*1.1,by=hy+70+dy;
    if(bocaE(bx,by-4,o,E,.85))0;else if(b[1]>.08){const w_=34*b[0],h_=8+40*b[1],p=S(`M${bx-w_} ${by-5} Q${bx} ${by-12} ${bx+w_} ${by-5} Q${bx+w_*.95} ${by+h_} ${bx} ${by+h_} Q${bx-w_*.95} ${by+h_} ${bx-w_} ${by-5} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h_,w_*.72,h_*.42,'#ff8d8d');g.restore()}else li([[bx-30,by-2],[bx,by+20],[bx+30,by-2]],7,'#8e3b2c');
    // flequillo recto y melena corta por delante
    for(const s of[-1,1])fv(S(`M${s*92} ${hy-92} Q${s*146} ${hy-64} ${s*142} ${hy+30} L${s*138} ${hy+80} Q${s*122} ${hy+86} ${s*110} ${hy+72} Q${s*116} ${hy-4} ${s*104} ${hy-44} Z`),CAS,s*118,hy-10,80,.16,.1);
    fv(S(`M-116 ${hy-34} C-128 ${hy-168} 128 ${hy-168} 116 ${hy-34} Q104 ${hy-50} 88 ${hy-44} Q70 ${hy-56} 46 ${hy-46} Q24 ${hy-58} 0 ${hy-46} Q-24 ${hy-58} -46 ${hy-46} Q-70 ${hy-56} -88 ${hy-44} Q-104 ${hy-50} -116 ${hy-34} Z`),CAS,0,hy-96,130,.2,.06);
    for(const q of[-60,-10,44])li([[q,hy-128],[q*1.12,hy-90],[q*1.16,hy-60]],5,'rgba(255,200,150,.14)');
    gota(-100,hy-60,t,E.sud)});
  if(ar(mI))A(-1,mI);if(ar(mD))A(1,mD);g.restore()}
// varita de avellano con una hoja: mano en 0,0
const varita=(t,k=0)=>{li([[-6,26],[10,-40],[2,-112]],11,'#9a6a3c');fv(S('M2 -112 Q-34 -134 -16 -172 Q26 -158 2 -112 Z'),'#7cc95f',-4,-144,30);if(k>.02){const q=g.createRadialGradient(0,-140,0,0,-140,120*k+1);q.addColorStop(0,'rgba(255,244,170,.9)');q.addColorStop(1,'rgba(255,244,170,0)');g.fillStyle=q;g.fillRect(-130,-270,260,260)}};
const chispas=(x,y,t,a,d=1,R=150,n=12)=>{const u=(t-a)/d;if(u<0||u>1)return;for(let i=0;i<n;i++){const an=i*2.4,r=R*(.35+.65*rnd(i))*en(u,0,.8);g.globalAlpha=sin(PI*cl(u*1.05));estrella(x+cos(an)*r,y+sin(an)*r*.8-30*u,.26+.3*rnd(i+4),i%3?'#ffe27a':'#fff',u*3+i);g.globalAlpha=1}};
// EL HADA, hortelana, ~960. o.pD:'d', mano, manoI, vara (k del brillo), sienta
function hada(o){const{t,and=0,lado=1,mir=[0,0],b=[1,0],incl=0}=o,F=and*2*PI,am=o.am??(and?1:0),E=EM(o);performance_t=t;g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*12*am);g.rotate(incl+sin(F)*.02*am);epos(E,t);
  for(const s of[-1,1])con(s*64,-500,s*(.2+sin(t*7)*.1),1,()=>{for(const[x,y,a,c]of[[88,-54,82,.5],[74,46,58,-.4]]){g.globalAlpha=.86;fv(EL(s*x,y,a,a*.72,s*-c),'#fff6c8',s*x,y,a,.4,.05);g.globalAlpha=1;g.lineWidth=5;g.strokeStyle='#f0d98a';g.stroke(EL(s*x,y,a,a*.72,s*-c))}});
  for(const[x,f0,d]of[[50,F+PI,o.pD==='d'],[-56,F,0]])pier(t,x,f0,am,-150,104,PI_,38,()=>d?pieD(t,PI_,o.dedos||0,1.02):zapato(0,46,.94,'#a5683c','#ffe0a0'));
  const A=(s,m)=>{const a=[s*84,-522],e=[(a[0]+m[0])/2+s*(o.codo??30),(a[1]+m[1])/2+28];li([a,e,m],40,PI_);li([a,[a[0]+(e[0]-a[0])*.7,a[1]+(e[1]-a[1])*.7]],56,LIMO);el(m[0],m[1],29,29,PI_)};
  const mI=o.manoI||[-146+sin(F)*26*am,-318],mD=o.mano||[146-sin(F)*26*am,-318],v=sin(F)*14*am+sin(t*1.5)*4;
  fv(S(`M-80 -556 Q0 -590 80 -556 C104 -470 ${146+v} -300 ${168+v} -130 Q0 -92 ${-168+v} -130 C${-146+v} -300 -104 -470 -80 -556 Z`),LIM,0,-330,250,.2,.14);
  fv(S('M-56 -500 L56 -500 L70 -400 C100 -320 108 -240 110 -168 Q0 -142 -110 -168 C-108 -240 -100 -320 -70 -400 Z'),'#e9c38f',0,-300,180,.12,.1);f(RR(-98,-410,196,20,10),'#c99a5e');fv(S('M-58 -300 L58 -300 L52 -226 Q0 -206 -52 -226 Z'),'#d8ab70',0,-260,60);for(const[q,a]of[[-26,-.14],[2,.05],[28,.2]])con(q,-292,a,1,()=>{fv(S('M-10 0 Q0 46 10 0 Q0 -12 -10 0 Z'),'#f58a2c',0,8,20);li([[0,-8],[-5,-30]],7,'#5b8f3c');li([[0,-8],[7,-28]],7,'#7cc95f')});f(RR(-58,-304,116,14,7),'#c99a5e');
  const dI=mI[1]>-590,dD=mD[1]>-590;if(dI)A(-1,mI);const V=()=>{con(mD[0],mD[1],.16,1.1,()=>varita(t,o.vara||0));};if(dD){if(o.vara!==undefined)V();A(1,mD)}o.lleva&&con(mD[0],mD[1],0,1,o.lleva);f(RR(-24,-600,48,46,16),'#f7c49c');
  con(0,-568+E.enc*12,(o.cab||0)+E.cab+sin(t*1.1+2)*.015,1,()=>{const hy=-118,dx=mir[0]*14,dy=mir[1]*8,R=(x,y,r,k)=>{fv(EL(x,hy+y,r,r),k%2?NEG:NEGO,x,hy+y,r*1.1,.14,.12);g.beginPath();g.arc(x,hy+y,r*.5,.5,3.7);g.lineWidth=5;g.strokeStyle='rgba(255,220,240,.14)';g.stroke()};
    [[-20,-204,46],[26,-210,50],[4,-236,44],[-52,-188,38],[58,-190,40]].forEach((q,i)=>R(...q,i));[[-112,-44,40],[112,-44,40],[-122,6,34],[122,6,34]].forEach((q,i)=>R(...q,i));
    for(const s of[-1,1]){el(s*116,hy+24,20,25,'#f7c49c');el(s*118,hy+56,9,9,AMA)}
    fv(S(`M-114 ${hy-14} C-114 ${hy-134} 114 ${hy-134} 114 ${hy-14} C116 ${hy+84} 62 ${hy+126} 0 ${hy+126} C-62 ${hy+126} -116 ${hy+84} -114 ${hy-14} Z`),PI_,0,hy,150,.25,.12);
    for(const s of[-1,1])el(s*74+dx,hy+56+dy,30,21,'rgba(255,110,100,.42)');
    const ci=max(pest(t,83),o.ci||0);for(const s of[-1,1]){ojoE(s*46+dx,hy+4+dy,25,32,'#4f8f5a',mir[0],mir[1],ci,'#fbcda6',E,s);const e=ecej(E,s);li([[s*70+dx,hy+2+dy],[s*82+dx,hy-5+dy]],6,NEG);li([[s*74+dx,hy-46+dy+e[0]*.45],[s*50+dx,hy-62+dy+e[1]*.45],[s*26+dx,hy-52+dy+e[2]*.5]],10,NEG)}
    el(dx*1.3,hy+36+dy,13,11,'#f0a884');const bx=dx*1.1,by=hy+72+dy;
    if(bocaE(bx,by-4,o,E,.9))0;else if(b[1]>.08){const w_=36*b[0],h_=10+40*b[1],p=S(`M${bx-w_} ${by-5} Q${bx} ${by-12} ${bx+w_} ${by-5} Q${bx+w_*.95} ${by+h_} ${bx} ${by+h_} Q${bx-w_*.95} ${by+h_} ${bx-w_} ${by-5} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h_,w_*.72,h_*.42,'#ff8d8d');g.restore()}else li([[bx-34,by-2],[bx,by+23],[bx+34,by-2]],8,'#b33c33');
    // pañuelo de lunares con lazo
    const K=S(`M-120 ${hy-34} C-130 ${hy-176} 130 ${hy-176} 120 ${hy-34} Q62 ${hy-92} 0 ${hy-94} Q-62 ${hy-92} -120 ${hy-34} Z`);fv(K,'#ff7d8f',0,hy-96,130,.2,.08);g.save();g.clip(K);for(let j=0;j<4;j++)for(let i=0;i<8;i++)el(-120+i*36+(j%2)*18,hy-150+j*32,7.5,7.5,'#fff');g.restore();con(104,hy-76,.5,1,()=>{for(const s of[-1,1])fv(S(`M0 0 Q${s*16} -40 ${s*50} -26 Q${s*54} 16 0 0 Z`),'#ff7d8f',s*28,-14,34);el(0,-4,11,11,'#e85e74')})});
  if(!dI)A(-1,mI);if(!dD){if(o.vara!==undefined)V();A(1,mD)}g.restore()}
// ============ OBJETOS
// calabaza gorda con gajos. Base en 0,0
const calG=(x,y,e,t=0)=>con(x,y,0,e,()=>{sombra(0,4,190,.2);for(const[q,a]of[[-96,70],[96,70],[-52,84],[52,84],[0,76]])fv(EL(q,-84,a,88),'#f58a2c',q,-84,100,.24,.16);li([[0,-164],[6,-196],[30,-212]],22,'#5b8f3c');fv(S('M10 -178 Q60 -214 104 -176 Q60 -148 10 -178 Z'),'#7cc95f',56,-180,46)});
// mata con hojas y calabazas; guía con forma de muelle
const mata=(x,y,e,t,s=0)=>con(x,y,0,e,()=>{for(const[a,b,r]of[[-120,-34,62],[-40,-62,74],[60,-52,70],[140,-28,54]])con(a,b,sin(t*1.1+s+a)*.03,1,()=>fv(S(`M0 ${r*.5} Q${-r*1.1} ${r*.3} ${-r*.9} ${-r*.3} Q${-r*.5} ${-r*.8} 0 ${-r*.6} Q${r*.5} ${-r*.8} ${r*.9} ${-r*.3} Q${r*1.1} ${r*.3} 0 ${r*.5} Z`),a>0?'#6fbb55':'#5fa84a',0,0,r));calG(-76,14,.5,t);calG(84,24,.66,t)});
const muelle=(x,y,e,k=0,lado=1)=>con(x,y,0,e,()=>{g.scale(lado,1);g.beginPath();for(let i=0;i<=140;i++){const a=i/140,q=a*PI*9+PI,r=27*(1-a*.25);const px=-180+a*(210+k*50)+cos(q)*r,py=-26-sin(a*PI)*16-sin(q)*r;i?g.lineTo(px,py):g.moveTo(px,py)}g.lineWidth=11;g.lineCap='round';g.strokeStyle='#5b9a45';g.stroke()});
// arco de flores: hueco de 520 de ancho, base en 0,0
const arcoF=(x,y,e,t)=>con(x,y,0,e,()=>{g.lineWidth=34;g.lineCap='round';g.strokeStyle='#b98352';g.beginPath();g.moveTo(-290,0);g.lineTo(-290,-620);g.bezierCurveTo(-290,-980,290,-980,290,-620);g.lineTo(290,0);g.stroke();for(let k=0;k<46;k++){const a=k/45,q=a<.3?[-290,-a/.3*620]:a>.7?[290,-(1-a)/.3*620]:[-290*cos((a-.3)/.4*PI),-620-270*sin((a-.3)/.4*PI)];const r=30+rnd(k)*16;fv(EL(q[0]+(rnd(k+2)-.5)*46,q[1]+(rnd(k+7)-.5)*40,r,r*.8,k),k%2?'#6fbb55':'#5fa84a',q[0],q[1],r)}for(let k=0;k<30;k++){const a=(k+.5)/30,q=a<.3?[-290,-a/.3*620]:a>.7?[290,-(1-a)/.3*620]:[-290*cos((a-.3)/.4*PI),-620-270*sin((a-.3)/.4*PI)],c=['#ff7a9c','#fff','#ffb03b','#b58cf0'][k%4];con(q[0]+(rnd(k+3)-.5)*56,q[1]+(rnd(k+5)-.5)*50,k+sin(t+k)*.05,.95,()=>{for(let i=0;i<5;i++)el(cos(i*1.257)*17,sin(i*1.257)*17,14,14,c);el(0,0,10,10,c==='#ffb03b'?'#fff':'#ffcf4a')})}});
// caja de música: tapa que se abre con a 0..1 y notas
const cajaM=(x,y,e,t,a=1)=>con(x,y,0,e,()=>{con(-78,-92,-1.25*a,1,()=>fv(RR(0,-22,156,26,10),'#c26a86',78,-10,90));if(a>.3){const s=t*2;con(0,-98,0,a,()=>{el(0,0,34,8,'#ffe9a8');li([[0,-4],[0,-44]],7,'#e9bb55');con(0,-58,0,1,()=>{g.scale(cos(s),1);estrella(0,0,.55,'#ffd24a',0)})})}fv(RR(-84,-92,168,92,14),'#e0879f',0,-46,110,.2,.14);for(const q of[-46,0,46])estrella(q,-46,.3,'#fff3dc',.2);con(92,-46,t*3*a,1,()=>{li([[0,0],[0,-30]],8,'#e9bb55');el(0,-34,10,10,'#e9bb55')})});
const notas=(x,y,t,k=1,n=4)=>{for(let i=0;i<n;i++){const u=(t*.3+i/n)%1;g.globalAlpha=sin(PI*u)*k;con(x+sin(u*6+i*2)*60+(i-1.5)*50,y-u*330,sin(t+i)*.2,1,()=>{const c=['#ff7a9c','#7a6ff0','#ffb03b','#3fb0a0'][i%4];el(-12,0,17,13,c,-.3);li([[3,-3],[3,-62]],7,c);li([[3,-62],[30,-50]],9,c)});g.globalAlpha=1}};
const mesaF=(x,y)=>con(x,y,0,1,()=>{sombra(0,4,230,.18);for(const q of[-150,150])li([[q,-190],[q,0]],22,'#a5713f');fv(RR(-200,-214,400,40,16),'#c98f56',0,-196,200);const p=S('M-204 -216 L204 -216 L196 -150 Q150 -126 98 -150 Q50 -126 0 -150 Q-50 -126 -98 -150 Q-150 -126 -196 -150 Z');fv(p,'#fff',0,-180,210,.1,.06);g.save();g.clip(p);for(let i=0;i<14;i++)el(-196+i*30,-182+(i%2)*26,7,7,'#8fd0c0');g.restore()});
// ============ DECORADOS. Suelo de los personajes en 1740
const cieloF=t=>{f(RR(-2200,-800,6600,2700,0),grad(100,1200,'#86ccf7','#cdeafc','#fff1d2'));for(const[a,b,e]of[[-600,380,1.2],[420,280,1],[1380,420,1.15],[2400,320,1.1]])nub(a+t*5,b,e)};
const lomas=(t,x)=>{for(const[y,c,a,v]of[[1060,'#b7dfa0',120,.15],[1180,'#9fd48b',90,.3]]){g.beginPath();g.moveTo(-2200,2200);for(let i=-2200;i<=4400;i+=40)g.lineTo(i,y+sin((i+x*v)*.0021+y)*a);g.lineTo(4400,2200);g.fillStyle=c;g.fill()}};
// 1. camino de las calabazas. o.arco: x del arco (o null)
const caminoC=(t,o={})=>{cieloF(t);lomas(t,0);for(const[x,s]of[[-900,1],[-250,2],[560,3],[1900,4],[2700,5]])arb(x,1330,1.5,t,s);
  f(RR(-2200,1330,6600,1200,0),grad(1330,1950,'#8fd06e','#63b552'));for(const[x,y,e]of[[-700,1440,.8],[-180,1420,.72],[820,1432,.8],[1330,1420,.72],[1900,1440,.84],[2500,1425,.8]])mata(x,y,e,t,x);
  g.beginPath();g.moveTo(-2200,1520);for(let i=-2200;i<=4400;i+=30)g.lineTo(i,1514+9*sin(i*.01));g.lineTo(4400,1800);for(let i=4400;i>=-2200;i-=30)g.lineTo(i,1788+10*sin(i*.011));g.closePath();g.fillStyle='#f3dcae';g.fill();for(let k=0;k<30;k++)el(-1900+k*205,1570+rnd(k)*180,20+rnd(k+9)*16,8,'rgba(200,155,90,.35)');
  if(o.arco!==null)arcoF(o.arco??120,1560,1,t);for(let k=0;k<20;k++)fl(-1900+k*300+rnd(k)*80,1900+rnd(k+3)*70,1.2,['#ff7a9c','#fff','#ffb03b','#b58cf0'][k%4],t,k)};
// 2. prado del baile. o: {mesa:x, cal:x, abre:0..1, sinG: sin guirnalda}
const guirn=(t,y=560,farola=null)=>{for(const[a,b]of[[-1700,-500],[-500,700],[700,1900],[1900,3100]]){g.beginPath();g.moveTo(a,y);g.quadraticCurveTo((a+b)/2,y+210,b,y);g.lineWidth=7;g.strokeStyle='#8a5b36';g.stroke();for(let k=1;k<6;k++){const u=k/6,px=mix(a,b,u),py=y+2*u*(1-u)*210;con(px,py-4,sin(t*1.3+k+a)*.07,.78,()=>{const c=['#ffd24a','#ff9fb0','#a9dcf5','#c5e68a','#ffc08a'][k%5],q=g.createRadialGradient(0,56,6,0,56,120);q.addColorStop(0,'rgba(255,226,140,.55)');q.addColorStop(1,'rgba(255,226,140,0)');g.fillStyle=q;g.fillRect(-130,-70,260,260);li([[0,0],[0,18]],5,'#8a5b36');fv(EL(0,58,38,42),c,0,58,48,.5,.1);f(RR(-16,12,32,11,5),'#8a5b36');f(RR(-13,96,26,9,4),'#8a5b36')})}}};
const prado=(t,o={})=>{cieloF(t);lomas(t,700);for(const[x,s]of[[-1150,1],[-520,2],[1250,3],[2420,5],[3000,6]])arb(x,1340,1.9,t,s);for(const a of[-1700,-500,700,1900,3100]){li([[a,1420],[a,556]],26,'#b98352');el(a,550,20,20,'#ffd24a')}guirn(t);
  f(RR(-2200,1340,6600,1200,0),grad(1340,1950,'#a5dd7d','#6fc05a'));for(let k=0;k<60;k++){const q=-2100+k*108,y=1390+rnd(k)*330;li([[q,y],[q+sin(t*2+k)*4,y-26]],6,'#8bcf69')}for(let k=0;k<26;k++)fl(-2000+k*240+rnd(k)*90,1400+rnd(k+2)*40,.8,['#fff','#ffb03b','#ff9fb0'][k%3],t,k);
  if(o.mesa!==null){const x=o.mesa??-120;mesaF(x,1560);cajaM(x,1346,1.15,t,o.abre??1);if((o.abre??1)>.8)notas(x+20,1200,t,o.nota??1)}if(o.cal!==null)calG(o.cal??1760,1660,1.7,t);
  for(let k=0;k<24;k++)fl(-2000+k*250+rnd(k)*80,1880+rnd(k+3)*80,1.2,['#ff7a9c','#fff','#ffb03b','#b58cf0'][k%4],t,k)};
const numG=(n,x,y,t,a)=>{const e=reb(cl((t-a)/.4));if(e>0)con(x,y,0,e,()=>rot(n,0,0,190,n==='1'?'#ffd24a':'#ff8f6b'))};
// ponen a cada uno en su sitio, con su sombra
const Ce=(t,x,y,o={})=>{sombra(x,y,150,.2);con(x,y,0,1.06,()=>ceni({t,...o}))},Ha=(t,x,y,o={})=>{sombra(x,y,190,.2);con(x,y,0,1,()=>hada({t,...o}))};
