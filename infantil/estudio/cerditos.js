// ============ LOS TRES CERDITOS (pies en 0,0; unos 480 de alto). q: 'pepo' | 'lalo' | 'rita'
const CER='#ffb9c0',CERO='#f493a2',PUE={pepo:'#ffcf3f',lalo:'#5cb85f',rita:'#e5484f'};
function cerdo(o){const{t,q='pepo',and=0,lado=1,mir=[0,0],b=[1,0],incl=0,salto=0,sienta=0}=o,F=and*2*PI,am=o.am??(and?1:0),E=EM(o,'cerdo'),al=q==='lalo'?46:0,an=q==='lalo'?80:q==='pepo'?112:98;performance_t=t;
  g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*12*am-salto*80);g.rotate(incl+sin(F)*.03*am);epos(E,t);
  // rabito
  con(-an+6,-120,sin(t*3)*.15,1,()=>{g.beginPath();g.moveTo(8,0);g.bezierCurveTo(-34,-4,-40,-46,-14,-42);g.bezierCurveTo(6,-38,-6,-8,-34,-22);g.lineWidth=11;g.lineCap='round';g.strokeStyle=CERO;g.stroke()});
  for(const[x,f0]of[[34,F+PI],[-34,F]]){if(sienta)con(x*1.3,-46,0,1,()=>{li([[0,0],[x*.25,34]],46,CER);fv(EL(x*.3,44,32,24),'#a8605c',0,44,34)});else con(x,-70,sin(f0)*.55*am,1,()=>{const l=max(0,cos(f0))*14*am;li([[0,0],[0,36-l]],44,CER);fv(RR(-27,34-l,56,36,16),'#a8605c',0,50-l,40)})}
  const A=(s,m)=>{const a=[s*(an-22),-208-al],e=[(a[0]+m[0])/2+s*20,(a[1]+m[1])/2+14];li([a,e,m],40,CER);el(m[0],m[1],24,23,CERO)};
  const mI=o.manoI||[-an-12+sin(F)*26*am,-122],mD=o.mano||[an+12-sin(F)*26*am,-122],en_=m=>m[1]<-250-al;
  if(!en_(mI))A(-1,mI);
  const c1=S(`M${-an+20} ${-236-al} Q0 ${-270-al} ${an-20} ${-236-al} C${an+12} -180 ${an+12} -60 ${an-26} -44 Q0 -28 ${-an+26} -44 C${-an-12} -60 ${-an-12} -180 ${-an+20} ${-236-al} Z`);fv(c1,CER,0,-140,150,.25,.14);
  g.save();g.clip(c1);
  if(q==='pepo'){f(RR(-150,-270,300,176,0),'#ffe08a');for(const y of[-214,-160,-106])f(RR(-150,y,300,22,0),'#fff6da')}
  else if(q==='lalo'){f(RR(-150,-330,300,216,0),'#a9dba0');f(RR(-150,-126,300,110,0),'#b98352');for(const x of[-44,44])li([[x*1.1,-310],[x,-110]],17,'#7d4f2c');for(const x of[-44,44])el(x,-118,9,9,'#ffd94d')}
  else{f(RR(-150,-280,300,270,0),'#ef6a66');costura([[-98,-62],[0,-46],[98,-62]],'rgba(255,255,255,.8)');for(const y of[-196,-150])el(0,y,8,8,'#fff3dc')}
  g.restore();vol(c1,0,-140,150,.12,.14);
  if(!en_(mD))A(1,mD);o.lleva&&con(mD[0],mD[1],0,1,o.lleva);
  con(0,-236-al+E.enc*10,(o.cab||0)+E.cab+sin(t*1.3)*.018,1,()=>{const hy=-100,dx=mir[0]*14,dy=mir[1]*8;
    for(const s of[-1,1])con(s*86,hy-70,s*(.28+E.orj*.7)+((t+s+an)%3.3<.18?.14*sin((t+s+an)%3.3/.18*PI):0),1,()=>{fv(S('M-44 30 C-46 -20 -20 -62 16 -78 C40 -50 50 -6 42 30 Z'),CER,0,-20,60,.2,.14);f(S('M-22 24 C-22 -12 -4 -38 14 -48 C26 -28 28 -2 22 24 Z'),CERO)});
    const ca=S(`M0 ${hy-106} C92 ${hy-106} 136 ${hy-54} 136 ${hy+8} C136 ${hy+74} 84 ${hy+106} 0 ${hy+106} C-84 ${hy+106} -136 ${hy+74} -136 ${hy+8} C-136 ${hy-54} -92 ${hy-106} 0 ${hy-106} Z`);fv(ca,CER,0,hy,160,.26,.14);
    for(const s of[-1,1])el(s*88+dx,hy+42+dy,25,17,'rgba(255,95,110,.36)');
    const ci=max(pest(t,an),o.ci||0);for(const s of[-1,1]){ojoE(s*50+dx,hy-18+dy,25,31,'#7a4a2a',mir[0],mir[1],ci,CERO,E,s);if(q==='rita'){g.beginPath();g.ellipse(s*50+dx,hy-16+dy,39,39,0,0,7);g.lineWidth=7;g.strokeStyle='#5b6fd0';g.stroke()}}
    if(q==='rita')li([[-11+dx,hy-20+dy],[dx,hy-26+dy],[11+dx,hy-20+dy]],7,'#5b6fd0');
    for(const s of[-1,1]){const e=ecej(E,s);li([[s*74+dx,hy-62+dy+e[0]*.45],[s*52+dx,hy-76+dy+e[1]*.45],[s*30+dx,hy-68+dy+e[2]*.5]],9,'#b0596a')}
    const bx=dx*1.2,by=hy+66+dy;if(o.lengua){li([[bx-22,by],[bx,by+12],[bx+22,by]],7,'#a8404e');fv(EL(bx+15,by+13,12,15),'#ff7f8c',bx+15,by+13,16)}
    else if(bocaE(bx,by-4,o,E,.8))0;else if(b[1]>.08){const w_=30*b[0],h_=8+32*b[1],p=S(`M${bx-w_} ${by-4} Q${bx} ${by-8} ${bx+w_} ${by-4} Q${bx+w_} ${by+h_} ${bx} ${by+h_} Q${bx-w_} ${by+h_} ${bx-w_} ${by-4} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h_,w_*.7,h_*.4,'#ff8d8d');g.restore()}else li([[bx-28,by-2],[bx,by+18],[bx+28,by-2]],7,'#a8404e');
    fv(EL(dx*1.5,hy+24+dy,44,31),'#ff98a6',dx*1.5,hy+22+dy,46,.25,.14);for(const s of[-1,1])el(s*15+dx*1.5,hy+24+dy,7.5,11,'#b0596a');
    if(q==='pepo'){fv(EL(0,hy-88,172,34),'#f2c14e',0,hy-90,170,.2,.16);fv(S(`M-92 ${hy-92} C-92 ${hy-176} -50 ${hy-194} 0 ${hy-194} C50 ${hy-194} 92 ${hy-176} 92 ${hy-92} Q0 ${hy-72} -92 ${hy-92} Z`),'#f7cf66',0,hy-140,100,.2,.14);g.beginPath();g.moveTo(-92,hy-108);g.quadraticCurveTo(0,hy-86,92,hy-108);g.lineWidth=20;g.strokeStyle='#e0684a';g.stroke();for(const[x,y]of[[-46,-150],[0,-168],[44,-146]])li([[x-12,hy+y],[x+12,hy+y+8]],4,'rgba(170,110,20,.5)')}
    if(q==='lalo'){fv(S(`M-30 ${hy-98} C-34 ${hy-140} -4 ${hy-160} 12 ${hy-152} C4 ${hy-138} 12 ${hy-132} 18 ${hy-130} C32 ${hy-140} 44 ${hy-130} 46 ${hy-122} C34 ${hy-116} 30 ${hy-106} 30 ${hy-96} Z`),'#b0596a',6,hy-122,40)}
    if(q==='rita')con(0,hy-112,sin(t*1.9)*.04,1,()=>{for(const s of[-1,1])fv(S(`M0 0 C${s*26} -46 ${s*84} -44 ${s*78} 0 C${s*84} 40 ${s*26} 36 0 0 Z`),'#e5343c',s*44,0,56,.25,.16);fv(EL(0,-2,18,20),'#c9252e',0,-2,22)});
    gota(-104,hy-56,t,E.sud)});
  if(en_(mI))A(-1,mI);if(en_(mD))A(1,mD);g.restore()}
// ============ MOLINILLO, VIENTO, PAJA Y TABLAS
const MC=[['#ff5f6d','#ffd94d'],['#ffb03b','#4fb8e8'],['#a66be0','#7ed36f'],['#27c4bd','#ff8fb0']];
const molino=(x,y,r,a=0,palo=0,k=0)=>con(x,y,0,r/100,()=>{if(palo)li([[0,0],[0,palo*100/r]],13,'#b5733c');g.save();g.rotate(a);for(let j=0;j<4;j++){g.save();g.rotate(j*PI/2);const c=MC[(j+k)%4];f(S('M0 0 L0 -100 C46 -96 74 -66 72 -34 Z'),c[0]);f(S('M0 0 L72 -34 C60 -12 30 0 0 0 Z'),c[1]);li([[0,0],[0,-98]],4,'rgba(255,255,255,.6)');g.restore()}g.restore();el(0,0,15,15,'#fff3dc');el(0,0,7,7,'#c9783c')});
// soplido dibujado: cintas blancas que van de un punto a otro; k: cuánto han avanzado (0..1), al: transparencia
const viento=(t,x0,y0,x1,y1,k,al=1,n=5,ab=150)=>{if(k<=0||al<=0)return;for(let i=0;i<n;i++){const s=(i-(n-1)/2)/max(1,(n-1)/2),ini=max(0,k-.75-i%2*.1);g.beginPath();for(let j=0;j<=30;j++){const u=mix(ini,k,j/30),x=mix(x0,x1,u),y=mix(y0,y1,u)+s*ab*(.12+u)+sin(u*7+t*9+i*1.7)*17*u;j?g.lineTo(x,y):g.moveTo(x,y)}g.lineWidth=i%2?13:20;g.lineCap='round';g.strokeStyle=`rgba(255,255,255,${(i%2?.75:.9)*al})`;g.stroke()}for(let j=0;j<5;j++){const u=(t*1.5+j/5)%1;if(u<k)con(mix(x0,x1,u),mix(y0,y1,u)+sin(u*8+j*2)*ab*u*.8,0,.5+u*.6,()=>{g.beginPath();g.arc(0,0,26,.4,5.2);g.lineWidth=12;g.lineCap='round';g.strokeStyle=`rgba(255,255,255,${.75*al*(1-u*.5)})`;g.stroke()})}};
const haz=(s)=>{const c=['#f4c95a','#eebb45','#f8d675'][Math.floor(rnd(s)*3)];f(S('M-58 52 Q-70 -6 -46 -58 L48 -58 Q70 -4 56 54 Q0 64 -58 52 Z'),c);for(let j=0;j<7;j++){const x=-46+j*15;li([[x,-56+rnd(s+j)*12],[x+(rnd(s+j*3)-.5)*12,0],[x+(rnd(s+j)-.5)*16,54]],4,j%2?'rgba(165,105,15,.42)':'rgba(255,244,190,.65)')}};
const pajita=(x,y,a,e=1)=>con(x,y,a,e,()=>{li([[-34,0],[0,-5],[34,2]],9,'#d9a02f');li([[-32,-2],[0,-7],[32,0]],4,'#ffe28a')});
const monton=(x,y,e=1,k=1)=>{if(k<=0)return;sombra(x,y+6,270*e,.2);con(x,y,0,e,()=>{g.scale(1,k);[[-150,-44,.3],[150,-44,-.3],[-80,-54,-.1],[80,-54,.1],[0,-50,0],[-96,-118,.25],[96,-118,-.25],[0,-130,.05],[-36,-186,.3],[42,-184,-.2]].forEach((q,i)=>con(q[0],q[1],q[2],1.35,()=>haz(i+40)));for(let i=0;i<12;i++)pajita(-210+i*38,-8-rnd(i)*26,rnd(i+4)*2-1,.9)})};
const sofa=(x,y,col,e=1)=>con(x,y,0,e,()=>{fv(RR(-150,-200,300,170,44),col,0,-120,190,.16,.16);fv(RR(-176,-130,62,126,28),col,-146,-70,80,.2,.2);fv(RR(114,-130,62,126,28),col,146,-70,80,.2,.2);fv(RR(-118,-84,236,66,22),col,0,-50,130,.32,.05);li([[0,-80],[0,-24]],4,'rgba(60,30,20,.18)');for(const s of[-130,130])f(RR(s-12,-8,24,18,5),'#8a532d')});
// puerta con su marco: se sostiene sola. ab: cuánto está abierta; mo: [ángulo, número] del molinillo; em: cuánto ha aparecido
const PH=440;const puerta=(x,y,col,ab=0,mo=null,em=1,dentro=0)=>con(x,y,0,1,()=>{const P=S(`M-96 0 L-96 ${-PH+96} Q-96 ${-PH} 0 ${-PH} Q96 ${-PH} 96 ${-PH+96} L96 0 Z`);if(dentro)f(P,'#8a5a3c');g.save();g.translate(-96,0);g.scale(1-ab*.82,1);g.translate(96,0);fv(P,col,0,-210,260,.18,.16);for(const q of[-34,32])li([[q,-PH+26],[q,-8]],4,'rgba(60,20,10,.18)');el(66,-190,12,12,'#fff3dc');if(mo&&em>0)molino(0,-292,76*em,mo[0],96,mo[1]);g.restore();g.lineWidth=26;g.lineJoin='round';g.lineCap='round';g.strokeStyle='#a5692f';g.stroke(S(`M-96 0 L-96 ${-PH+96} Q-96 ${-PH} 0 ${-PH} Q96 ${-PH} 96 ${-PH+96} L96 0`));f(RR(-122,-10,244,20,8),'#c98a50')});
// --- casa de paja: centro en 0,0; muro de -320 a 320. k: 0 entera, 1 sin paja. tie: temblor. dentro(): sofá y cerdito
const HAZ=(()=>{const r=[];for(let j=0;j<11;j++){const y=-46-j*78,m=j<6?300:300-(j-6)*70+30,n=Math.round(m*2/92)+1;for(let i=0;i<n;i++)r.push([-m+i*(2*m/max(1,n-1)),y,j])}return r})();
const VEN=[-286,-420,250,250];   // ventana de las casas de paja y de madera
const agujeros=()=>{const p=new Path2D();p.rect(-900,-1400,1800,1500);p.roundRect(...VEN,30);p.addPath(S(`M34 20 L34 ${-PH+96} Q34 ${-PH} 130 ${-PH} Q226 ${-PH} 226 ${-PH+96} L226 20 Z`));return p};
const marcoV=()=>{g.lineWidth=20;g.strokeStyle='#a5692f';g.stroke(RR(...VEN,30));f(RR(VEN[0]-20,VEN[1]+VEN[3]-4,VEN[2]+40,24,10),'#c98a50')};
const recorte=(k,fn)=>{g.save();const e=k*900,p=new Path2D();p.roundRect(VEN[0]-e,VEN[1]-e,VEN[2]+2*e,VEN[3]+e+e,30);g.clip(p);fn();g.restore()};
function casaPaja(t,k,tie,dentro){const sh=sin(t*44)*5*tie;con(sh,0,0,1,()=>{if(k<.06)f(RR(-300,-500,600,500,30),'#a9743c');if(k<.02)recorte(0,dentro);else recorte(1,dentro);
    HAZ.forEach((q,i)=>{const d=rnd(i+7)*.35+(q[0]+330)/660*.3,u=cl((k-d)/.35);if(u>=1)return;const X=q[0]+u*u*1500+u*120,Y=q[1]-sin(u*PI*.8)*(260+rnd(i)*260)+sin(t*3+i)*4*tie;if(u<=0){g.save();g.clip(agujeros(),'evenodd');con(q[0],Y,(rnd(i)-.5)*.3,1.12,()=>haz(i));g.restore()}else con(X,Y,(rnd(i)-.5)*.3+u*5*(rnd(i)-.3),1.12-u*.3,()=>haz(i))});if(k<.3)marcoV()})}
// --- casa de madera: las tablas se abren como pétalos. k: 0 entera, 1 abierta
const MAD=['#c98a50','#bd7c42','#d3985f'];
const TAB=[...Array(9).keys()].map(i=>{const x=-324+i*72;return{x,s:i>=1&&i<=3?[[-560,-424],[-166,0]]:i>=5&&i<=7?[[-560,-444]]:[[-560,0]],i}});
const panel=()=>{for(let j=0;j<3;j++)fv(RR(-262,-66+j*44,524,42,10),['#b5733c','#a86a38','#bd7c42'][j],0,-40+j*44,300,.14,.1)};
function casaMadera(t,k,tie,dentro,falta=0){const sh=sin(t*40)*4*tie;con(sh,0,0,1,()=>{if(k<.02)f(RR(-310,-540,620,540,10),'#8a5a34');{const u=som(cl((k-.02)/.5));if(u<1)con(0,-540,0,1,()=>{g.scale(1,1-u);f(S('M-320 0 L0 -300 L320 0 Z'),'#a87040');for(let q=-3;q<4;q++)li([[q*78+39,-4],[q*78+39,-292+abs(q*78+39)*.92]],4,'rgba(80,40,15,.3)');fv(EL(0,-120,40,40),'#ffe6b0',0,-120,44,.1,.1);g.lineWidth=12;g.strokeStyle='#8a532d';g.stroke(EL(0,-120,40,40))})}
    for(const s of[-1,1]){const u=som(cl((k-.02)/.6));con(mix(s*182,s*560,u),mix(-690,-34,u)-sin(PI*u)*70,mix(s*.74,s*.04,u),1,()=>{g.scale(1,mix(1,.55,u));panel()})}
    TAB.forEach(({x,s,i})=>{if(falta&&i===8)return;const de=i<5?-1:1,o_=i<5?i:8-i,u=som(cl((k-.06-o_*.09)/.5)),a=de*1.46*u;con(x+(de>0?72*u:0),0,a,1,()=>{g.scale(1,mix(1,.72,u));for(const[y0,y1]of s)if(u<.02||s.length<2||y1===0||1)fv(RR(2,y0,68,y1-y0,8),MAD[i%3],36,(y0+y1)/2,y1-y0>200?300:120,.12,.12);if(s[0][0]===-560)el(36,-500,5,5,'#7d4f2c')})});
    if(k<.02){f(S('M-352 -540 L352 -540 L330 -566 L-330 -566 Z'),'#8a532d');recorte(0,()=>{f(RR(-400,-600,500,600,0),'#a87548');dentro()});marcoV()}else recorte(cl(k*3),dentro)})}
// --- casa de ladrillo con tres puertas. k: 0 el muro a medias de Rita, 1 entera; te: tejado 0..1
const LAD=(()=>{const r=[];for(let j=0;j<14;j++)for(let i=0;i<12;i++){const x=-550+i*92+(j%2)*46;if(x<530)r.push([x,-42*(j+1),min(92,552-x),j,x>150&&j<6&&!(j===5&&x<300)])}return r.sort((a,b)=>(b[4]-a[4])||a[3]-b[3]||b[0]-a[0])})();
const LADN=LAD.filter(q=>q[4]).length,PX=[-340,0,340];
const ladrillo=(w_=92,c=0)=>{fv(RR(2,2,w_-4,38,6),['#e0795a','#d56c4f','#e88868'][c%3],w_/2,20,60,.16,.12)};
function casaLadrillo(t,k,te,ab,mo,em,pu=[0,0,1],dentro){const n=Math.round(mix(LADN,LAD.length,k)),H_=new Path2D();H_.rect(-900,-1400,1800,1500);PX.forEach((x,i)=>{if(pu[i])H_.addPath(S(`M${x-96} 20 L${x-96} ${-PH+96} Q${x-96} ${-PH} ${x} ${-PH} Q${x+96} ${-PH} ${x+96} ${-PH+96} L${x+96} 20 Z`))});for(const x of[-170,170])H_.roundRect(x-58,-400,116,170,24);
    if(k>.75){for(const x of[-170,170])f(RR(x-60,-402,120,176,24),'#ffe6b0');dentro&&dentro()}
    g.save();g.clip(H_,'evenodd');for(let i=0;i<n;i++){const q=LAD[i];con(q[0],q[1],0,1,()=>{f(RR(0,0,q[2],42,0),'#f3d9c4');ladrillo(q[2],(i*7+q[3])%3)})}g.restore();
    if(k>.75)for(const x of[-170,170]){g.lineWidth=14;g.strokeStyle='#fff3dc';g.stroke(RR(x-58,-400,116,170,24))}
    PX.forEach((x,i)=>{if(pu[i])puerta(x,0,Object.values(PUE)[i],ab[i],mo&&mo[i],em?em[i]:1,1)});
    if(te>0)for(let j=0;j<5;j++){const u=cl(te*5-j);if(u>0){const a=610-j*88,y=-588-j*62-(1-u)*260;g.globalAlpha=min(1,u*3);fv(S(`M${-a} ${y} L${a} ${y} L${a-84} ${y-66} L${-a+84} ${y-66} Z`),['#b5733c','#a86a38','#bd7c42'][j%3],0,y-30,620,.14,.1);for(let q=-4;q<5;q++)li([[q*a/4.6,y-4],[q*a/5,y-60]],4,'rgba(80,40,15,.22)');g.globalAlpha=1}}}
// la abuela hace punto en su silla (pies en 0,0)
const silla=(t,o={})=>{sombra(0,10,200,.2);for(const s of[-1,1])li([[s*104,-540],[s*112,0]],20,'#a5642f');for(const y of[-520,-440,-360])f(RR(-106,y,212,26,10),'#c98a50');const dedo=sin(t*6)*8;
  g.save();const k=new Path2D();k.rect(-400,-1200,800,1116);g.clip(k);con(0,86,0,1,()=>yaya({t,mir:[.1,.7],emo:['alegria',.35],quieto:1,sm:1,b:[1,0],manoI:[-46,-330+dedo],mano:[46,-330-dedo],...o}));g.restore();
  if(!o.deja){li([[-70,-196+dedo],[34,-292-dedo]],8,'#8b95a8');li([[70,-196-dedo],[-34,-292+dedo]],8,'#8b95a8');fv(S('M-52 -226 L52 -226 L60 -110 Q0 -92 -60 -110 Z'),'#ff8fb0',0,-160,80);for(const y of[-196,-164,-132])costura([[-50,y],[0,y+6],[50,y]],'rgba(255,255,255,.7)')}
  for(const s of[-1,1]){li([[s*120,-236],[s*122,-10]],20,'#b5733c');f(RR(s*120-34,-252,68,22,10),'#c98a50')}f(RR(-130,-104,260,26,10),'#b5733c');for(const s of[-40,40])fv(S(`M${s-30} -84 L${s+28} -84 L${s+30} -22 Q${s+62} -20 ${s+62} 0 L${s-32} 0 Z`),'#f0bd35',s,-40,60)};
const pajarito=(x,y,e,t,giro=0)=>con(x,y,0,e,()=>{li([[-10,-4],[-10,14]],5,'#d98b2b');li([[10,-4],[10,14]],5,'#d98b2b');f(S('M-44 -40 L-92 -62 L-84 -28 Z'),'#3f9fd0');fv(EL(0,-38,50,40),'#5fbdec',0,-38,56,.25,.15);el(8,-26,30,24,'#fff3dc');con(16,-82,giro*.18,1,()=>{fv(EL(0,0,36,34),'#5fbdec',0,0,40,.25,.12);const d=giro*14;f(S(`M${14+d} -4 L${48+d*.4} 6 L${14+d} 14 Z`),'#ffb03b');for(const s of[-1,1])if(s*1>-2)el(s*12+d,-6,6,7,'#2b1a26');li([[-22+d,-20],[-12+d,-24],[-2+d,-19]],4,'#2a6d94');li([[4+d,-19],[14+d,-24],[22+d,-20]],4,'#2a6d94')});li([[-20,-44],[-40,-30],[-16,-22]],9,'#3f9fd0')});
