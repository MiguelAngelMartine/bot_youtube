// ============ NICO, EL ZORRO (pies en 0,0; unos 560 de alto). Chubasquero turquesa, mochila roja, punta de la oreja izquierda doblada.
const ZO='#e8743b',ZOO='#c9572a',ZCR='#fff1dc',ZOS='#5b3226',TUR='#27b3ad',TURO='#1b928e',MOC='#e5484f';
function nico(o){const{t,and=0,lado=1,mir=[0,0],b=[1,0],ceja=0,pena=0,salto=0,incl=0,rie=0,or=1}=o,F=and*2*PI,am=o.am??(and?1:0),me=o.meneo??1,E=EM(o,'nico');performance_t=t;
  g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*14*am-salto*80);g.rotate(incl+sin(F)*.03*am);epos(E,t);
  // cola: grande, con la punta crema; se mueve siempre un poco
  con(-52,-120,-.62+sin(t*3.6)*.13*me,1,()=>{const d=sin(t*3.6-.8)*16*me,p=S(`M-16 18 C-92 -24 ${-118+d} -138 ${-78+d} -226 C${-62+d} -268 ${-22+d} -292 ${10+d} -304 C${34+d} -262 ${62+d} -214 ${60+d} -160 C58 -84 42 -18 22 20 Z`);fv(p,ZO,0,-140,170);g.save();g.clip(p);f(S(`M-200 -196 Q${-70+d} -228 ${-44+d} -192 Q${-18+d} -222 ${8+d} -190 Q${34+d} -218 200 -190 L200 -400 L-200 -400 Z`),ZCR);g.restore();vol(p,0,-140,170,.1,.16);pelitos(p,[[-60+d*.3,-90],[-20+d*.4,-130],[24+d*.5,-110],[-70+d*.6,-160],[6,-60],[-30+d*.8,-250],[10+d*.8,-236]],'rgba(150,60,20,.3)')});
  // patas
  for(const[x,q]of[[36,F+PI],[-36,F]])con(x,-118,sin(q)*.55*am,1,()=>{const l=max(0,cos(q))*20*am;li([[0,0],[0,84-l]],46,ZOS);fv(S(`M-30 ${92-l} Q-30 ${66-l} 4 ${66-l} Q56 ${68-l} 56 ${98-l} Q56 ${118-l} 34 ${118-l} L-14 ${118-l} Q-30 ${118-l} -30 ${92-l} Z`),ZOS,10,92-l,46)});
  // mochila y brazo de atrás
  fv(RR(-118,-268,90,132,34),MOC,-74,-200,84);f(RR(-112,-196,56,46,16),'#c9353d');
  const B=(s,m)=>{const a=[s*62,-246],e=[(a[0]+m[0])/2+s*22,(a[1]+m[1])/2+18];li([a,e,m],46,s<0?TURO:TUR);el(m[0],m[1],27,26,ZOS)};
  const i0=[-104+sin(F)*40*am,-158],d0=[104-sin(F)*40*am,-158],mI=o.manoI||(E.man&&emano(E.man[0],i0))||i0,mD=o.mano||(E.man&&emano(E.man[1],d0))||d0,enc=m=>m[1]<=-250&&E.on;if(!enc(mI)||o.manoI)B(-1,mI);
  // chubasquero
  fv(S('M-70 -272 Q0 -296 70 -272 C96 -214 104 -158 110 -112 Q0 -84 -110 -112 C-104 -158 -96 -214 -70 -272 Z'),TUR,0,-186,140);li([[0,-262],[2,-104]],4,'rgba(10,80,80,.35)');for(const y of[-226,-182,-138]){el(14,y,8,8,'#ffd94d');el(12,y-2,2.6,2.6,'#fff')}costura([[-98,-122],[0,-100],[98,-122]],'rgba(215,255,250,.6)');pliegue([[-72,-240],[-84,-190],[-86,-140]],'rgba(255,255,255,.2)',8);f(RR(-88,-160,56,34,12),TURO);f(RR(38,-160,54,34,12),TURO);
  li([[-50,-272],[-60,-214],[-54,-166]],17,MOC);li([[50,-272],[60,-214],[54,-166]],17,MOC);
  fv(S('M-90 -268 Q0 -322 90 -268 Q72 -232 0 -232 Q-72 -232 -90 -268 Z'),TURO,0,-268,90);
  if(mD[1]>-250)B(1,mD);
  // cabeza
  con(0,-262+E.enc*10,(o.cab||0)+E.cab+sin(t*1.4)*.018,1,()=>{const hy=-118,dx=mir[0]*15,dy=mir[1]*8;
    const ore=(s,dob)=>con(s*92,hy-88,s*(.2+.5*(1-or)+E.orj*.95)+((t+s)%3.1<.18?.12*sin((t+s)%3.1/.18*PI):0),1,()=>{const p=S('M-56 48 C-58 -18 -30 -86 2 -122 C32 -86 58 -18 52 48 Z');fv(p,ZO,0,-30,90);f(S('M-30 40 C-30 -10 -14 -50 2 -76 C18 -50 30 -10 28 40 Z'),'#ffc9b0');g.save();g.clip(p);if(dob)0;else f(RR(-60,-130,120,52,0),ZOS);g.restore();
      if(dob){f(S('M-44 -46 L-26 -84 L2 -124 L40 -72 L44 -46 L20 -140 L-30 -140 Z'),'rgba(0,0,0,0)');fv(S('M-31 -72 C-16 -94 -4 -110 6 -116 C30 -112 52 -84 60 -50 C34 -54 -4 -58 -31 -72 Z'),ZOS,10,-80,50)}});
    ore(-1,1);ore(1,0);
    const ca=S(`M0 ${hy-128} C92 ${hy-130} 150 ${hy-66} 152 ${hy+2} C154 ${hy+40} 186 ${hy+56} 176 ${hy+68} C140 ${hy+84} 86 ${hy+124} 0 ${hy+124} C-86 ${hy+124} -140 ${hy+84} -176 ${hy+68} C-186 ${hy+56} -154 ${hy+40} -152 ${hy+2} C-150 ${hy-66} -92 ${hy-130} 0 ${hy-128} Z`);fv(ca,ZO,0,hy,180,.2,.16);pelitos(ca,[[-118,hy-60],[-128,hy-22],[118,hy-60],[128,hy-22],[-96,hy-92],[96,hy-92]],'rgba(150,60,20,.3)');
    g.save();g.clip(ca);f(S(`M${dx*.6} ${hy+2} C${34+dx*.6} ${hy+14} 70 ${hy+34} 112 ${hy+26} C150 ${hy+20} 190 ${hy+40} 200 ${hy+70} L200 ${hy+160} L-200 ${hy+160} L-200 ${hy+70} C-190 ${hy+40} -150 ${hy+20} -112 ${hy+26} C-70 ${hy+34} ${-34+dx*.6} ${hy+14} ${dx*.6} ${hy+2} Z`),ZCR);g.restore();
    // mechón
    fv(S(`M-34 ${hy-118} C-30 ${hy-160} 6 ${hy-178} 30 ${hy-172} C16 ${hy-160} 18 ${hy-150} 20 ${hy-146} C38 ${hy-156} 52 ${hy-150} 58 ${hy-142} C40 ${hy-136} 34 ${hy-124} 32 ${hy-112} Z`),ZOO,10,hy-140,46);
    el(-98+dx,hy+52+dy,27,17,'rgba(255,120,100,.36)');el(98+dx,hy+52+dy,27,17,'rgba(255,120,100,.36)');
    const ci=max(pest(t,21),o.ci||0);if(rie&&!E.on)for(const q of[-1,1])li([[q*60-30+dx,hy-4+dy],[q*60+dx,hy-36+dy],[q*60+30+dx,hy-4+dy]],10,ZOS);
    else for(const q of[-1,1])ojoE(q*60+dx,hy-12+dy,32,39*(1+ceja*.12),'#8a5226',mir[0],mir[1],ci,ZOO,E,q);
    for(const q of[-1,1]){const e=ecej(E,q);li([[q*88+dx,hy-62+dy-ceja*8+pena*12+e[0]*.6],[q*62+dx,hy-76+dy-ceja*22-pena*4+e[1]*.6],[q*34+dx,hy-68+dy-ceja*20-pena*18+e[2]*.65]],11+E.on*3,ZOS)}gota(-130,hy-70,t,E.sud);
    // hocico
    fv(EL(dx*1.5,hy+30+dy,24,17),'#2a1a2e',dx*1.5,hy+30+dy,24,.12,0);el(-7+dx*1.5,hy+24+dy,8,5,'rgba(255,255,255,.75)');
    const[bw,bh]=b,bx=dx*1.3,by=hy+64+dy;li([[bx,hy+46+dy],[bx,by-4]],5,ZOS);
    if(bocaE(bx,by+2,o,E,1,'zorro'))0;else if(bh>.08){const w_=40*bw,h_=8+42*bh,p=S(`M${bx-w_} ${by-6} Q${bx} ${by-2} ${bx+w_} ${by-6} Q${bx+w_*.95} ${by+h_} ${bx} ${by+h_} Q${bx-w_*.95} ${by+h_} ${bx-w_} ${by-6} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h_,w_*.72,h_*.42,'#ff8d8d');g.restore();f(S(`M${bx+w_*.45} ${by-5} l9 15 l10 -16 Z`),'#fff')}
    else if(pena>.5)li([[bx-28,by+12],[bx,by-6],[bx+28,by+12]],7,ZOS);else{li([[bx-38,by-8],[bx-18,by+15],[bx,by-4]],7,ZOS);li([[bx,by-4],[bx+18,by+15],[bx+38,by-8]],7,ZOS)}});
  if(enc(mI)&&!o.manoI)B(-1,mI);if(mD[1]<=-250)B(1,mD);g.restore()}
