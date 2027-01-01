// ============ PIEZAS NUEVAS DE LA VERSIÓN LARGA
let ABV=1; // la abuela se ve por la ventana del dormitorio
const w=(i,k)=>PW[i][k][0], h=(t,i)=>boca(t,LN[i][0],LN[i][1]);
const dient=k=>{g.globalAlpha=k;const p=S('M20 -6 Q110 10 230 -42 L222 14 Q120 62 34 42 Z');f(p,'#fff');g.save();g.clip(p);for(let j=1;j<8;j++)li([[20+j*27,-40],[24+j*26,70]],4,'#b9c4d6');li([[20,20],[120,34],[240,-14]],5,'#b9c4d6');g.restore();g.lineWidth=7;g.strokeStyle='#8c5a4a';g.lineJoin='round';g.stroke(p);g.globalAlpha=1};
const pata=(x,y,r=0,e=1)=>con(x,y,r,e,()=>{fv(EL(0,0,50,42),AZ,0,0,58);[-20,0,20].forEach(q=>li([[q,10],[q,29]],6,AZO))});
const brazo=(a,e,m,r=0)=>{li([a,e,m],60,AZ);pata(m[0],m[1],r)};
// Migas de cuerpo entero: pies en 0,0
function migas(o){const{t,and=0,lado=1,e=.86,incl=0,salto=0}=o,am=o.am??(and?1:0),F=and*2*PI;g.save();g.scale(lado*e,e);g.translate(0,-650-abs(sin(F))*14*am-salto);g.rotate(incl);
  con(-96,430,-.72,.78,()=>cola(t,o.meneo??.7));
  for(const[x,q]of[[86,F+PI],[-66,F]])con(x,430,sin(q)*.45*am,1,()=>{const l=max(0,cos(q))*26*am;li([[0,0],[0,170-l]],84,AZO);fv(S(`M-46 ${176-l} Q-46 ${138-l} 0 ${140-l} L50 ${142-l} Q104 ${150-l} 104 ${190-l} Q104 ${220-l} 74 ${220-l} L-24 ${220-l} Q-48 ${220-l} -46 ${176-l} Z`),AZ,20,180-l,80)});
  const I=o.mI||[-172+sin(F)*50*am,330],D=o.mD||[178-sin(F)*50*am,330];
  if(o.alto){li([[-104,150],[-250,-20],I],60,AZ);li([[112,140],[250,-40],D],60,AZ)}lobo({...o,mano:null});if(o.alto){o.lleva&&con(D[0],D[1],0,1,o.lleva);pata(...I);pata(...D);g.restore();return}brazo([-104,150],[(-104+I[0])/2-46,(150+I[1])/2+20],I);o.lleva&&con(D[0],D[1],0,1,o.lleva);brazo([112,140],[(112+D[0])/2+40,(140+D[1])/2+24],D);g.restore()}
// la mamá (pies en 0,0), un solo diseño para todo el cuento
const AM='#5d9fe0',AMO='#4a89c8',RO='#e5484f';
function madre(o){const{t,and=0,mir=[0,0],b=[1,0],ceja=0,lado=1,incl=0,manoplas=0}=o;g.save();g.scale(lado,1);g.rotate(incl);
  for(const x of[36,-36]){li([[x,-150],[x,-80]],44,PI_);con(x,-150,0,1,()=>{fv(S('M-38 60 L38 60 L40 108 Q84 108 86 138 Q86 152 70 152 L-30 152 Q-42 152 -41 138 Z'),RO,10,100,80)})}
  const A=(s,m)=>{const a=[s*88,-500],e=[(a[0]+m[0])/2+s*30,(a[1]+m[1])/2+26];li([a,e,m],54,AMO);if(manoplas){fv(EL(m[0],m[1],42,46),RO,m[0],m[1],52);el(m[0]-s*36,m[1]-12,16,22,RO);li([[m[0]-26,m[1]+38],[m[0]+26,m[1]+38]],12,'#fff')}else el(m[0],m[1],28,28,PI_)};
  if(o.manoI)A(-1,o.manoI);
  fv(S('M-88 -530 Q0 -570 88 -530 C112 -440 96 -390 100 -350 C140 -260 152 -190 158 -130 Q0 -96 -158 -130 C-152 -190 -140 -260 -100 -350 C-96 -390 -112 -440 -88 -530 Z'),AM,0,-330,240);
  fv(S('M-54 -500 L54 -500 L66 -362 C104 -270 108 -220 112 -152 Q0 -124 -112 -152 C-108 -220 -104 -270 -66 -362 Z'),'#ffd45e',0,-310,190,.15,.12);f(RR(-98,-372,196,22,10),'#f0b93a');f(RR(-42,-290,84,62,16),'#ffe28c');li([[-54,-500],[-62,-536]],12,'#f0b93a');li([[54,-500],[62,-536]],12,'#f0b93a');
  if(!o.manoI)A(-1,[-140,-330+sin(t*1.6)*4]);A(1,o.mano||[140,-330+sin(t*1.6)*4]);f(RR(-24,-570,48,50,16),'#f7c49c');
  con(0,-540,(o.cab||0)+sin(t*1.2)*.015,1,()=>{const hy=-120,dx=mir[0]*14,dy=mir[1]*8,R=(x,y,r,k)=>{fv(EL(x,hy+y,r,r),k?PEL:PEC,x,hy+y,r*1.1,.14,.14)};
    R(0,-186,64,0);R(-26,-206,30,1);R(30,-196,28,1);[[-104,-56,54],[104,-56,54],[-118,0,38],[118,0,38],[0,-100,84],[-56,-96,66],[56,-96,66]].forEach((q,i)=>R(...q,i%2));
    el(-118,hy+22,22,26,'#f7c49c');el(118,hy+22,22,26,'#f7c49c');el(-118,hy+52,8,8,'#ffd45e');el(118,hy+52,8,8,'#ffd45e');
    fv(S(`M-118 ${hy-10} C-118 ${hy-136} 118 ${hy-136} 118 ${hy-10} C120 ${hy+82} 62 ${hy+122} 0 ${hy+122} C-62 ${hy+122} -120 ${hy+82} -118 ${hy-10} Z`),PI_,0,hy,150,.25,.12);
    el(-76+dx,hy+54+dy,27,18,'rgba(255,120,100,.38)');el(76+dx,hy+54+dy,27,18,'rgba(255,120,100,.38)');const ci=max(pest(t,13),o.ci||0);
    for(const q of[-1,1]){ojo(q*48+dx,hy+4+dy,26,33,'#8a5226',mir[0],mir[1],ci,'#fbcda6');li([[q*73+dx,hy+2+dy],[q*86+dx,hy-3+dy]],6,'#5a2f22');li([[q*76+dx,hy-46+dy-ceja*4],[q*52+dx,hy-64+dy-ceja*16],[q*26+dx,hy-52+dy-ceja*14]],9,'#7a3d1e')}
    el(dx*1.3,hy+34+dy,13,10,'#f4b58c');const[bw,bh]=b,by=hy+70+dy,bx=dx*1.1;
    if(bh>.08){const W_=34*bw,H_=8+36*bh,p=S(`M${bx-W_} ${by-5} Q${bx} ${by-11} ${bx+W_} ${by-5} Q${bx+W_} ${by+H_} ${bx} ${by+H_} Q${bx-W_} ${by+H_} ${bx-W_} ${by-5} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+H_,W_*.7,H_*.4,'#ff8d8d');g.restore()}else li([[bx-32,by],[bx,by+22],[bx+32,by]],7,'#c0392f');
    [[-94,-78,36,0],[-52,-110,40,1],[4,-118,40,0],[58,-108,40,1],[98,-74,34,0]].forEach(q=>R(...q))});g.restore()}
mama=t=>con(-115,-4,0,.43,()=>madre({t,mir:[.7,.1],b:[1,.3],ceja:.3,mano:[190+sin(t*8)*34,-690]}));
const masa=(x,y,e,col='#f2d3a0')=>con(x,y,0,e,()=>f(S('M0 -50 L15 -16 L50 -14 L23 9 L32 45 L0 25 L-32 45 L-23 9 L-50 -14 L-15 -16 Z'),col));
const vaho=(x,y,t,n=3,e=1)=>{for(let k=0;k<n;k++){const u=(t*.5+k/n)%1;g.globalAlpha=sin(PI*u)*.7;g.beginPath();for(let i=0;i<=14;i++){const a=i/14,yy=y-u*130*e-a*110*e,xx=x+(k-(n-1)/2)*58*e+sin(a*6+t*3+k*2)*15*e;i?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.lineWidth=13*e;g.lineCap='round';g.strokeStyle='#fff3c9';g.stroke();g.globalAlpha=1}};
const bandeja=(t)=>{f(RR(-190,-16,380,34,14),'#8b95a8');f(RR(-176,-22,352,22,10),'#aeb7c7');for(let k=0;k<5;k++)galleta(-132+k*66,-38,1.12);vaho(0,-62,t,3,.42)};
function cocina(t,ab=0){ // ab: horno abierto
  f(RR(-300,-300,1700,1800,0),grad(0,1400,'#ffe9c4','#ffdcae'));for(let r=0;r<5;r++)for(let k=-2;k<12;k++)f(RR(k*118+(r%2)*8,980+r*92,108,82,12),(k+r)%2?'#fff6e2':'#bfe3dc');f(RR(-300,1430,1700,36,0),'#fff8ea');f(RR(-300,1466,1700,900,0),grad(1466,1950,'#e08f62','#c9744a'));for(let k=-2;k<9;k++)li([[k*190,1466],[k*260-260,1950]],5,'rgba(120,50,20,.22)');li([[-300,1600],[1400,1600]],5,'rgba(120,50,20,.22)');
  // ventana abierta
  con(300,640,0,1,()=>{f(RR(-210,-230,420,450,26),'#a86a38');const v=RR(-184,-204,368,398,14);f(v,grad(-204,194,'#8fd3f6','#dff5ff'));g.save();g.clip(v);nub(-60+(t*7)%90,-110,.7);el(-120,210,240,110,'#8ccf72');el(140,220,250,110,'#79c265');arb(110,150,.5,t,1);g.restore();for(const s of[-1,1])fv(S(`M${s*200} -236 L${s*84} -236 C${s*96} -90 ${s*150+sin(t*1.3)*6} 20 ${s*206} 90 Z`),'#ff9c8a',s*150,-90,180,.15,.14);f(RR(-250,-254,500,24,12),'#8f5a2e');f(RR(-234,206,468,32,12),'#a86a38');fl(-120,212,1.3,'#ff7a9c',t,1);fl(110,212,1.3,'#ffb03b',t,2)});
  // estante
  f(RR(610,560,420,26,10),'#a86a38');[['#6fb2e6',650],['#ef6a5b',760],['#8fcf8f',866],['#ffd35c',968]].forEach((q,i)=>{fv(RR(q[1]-38,470-(i%2)*24,78,90+(i%2)*24,18),q[0],q[1],515,70);f(RR(q[1]-30,456-(i%2)*24,62,20,8),'#fff8ea')});
  // horno
  fv(RR(700,1000,470,520,34),'#4fa7a0',930,1240,420,.14,.18);f(RR(680,976,520,44,16),'#3b8a84');[780,880,980].forEach(x=>{el(x,1066,20,20,'#fff8ea');li([[x,1066],[x+8,1054]],5,'#3b8a84')});f(RR(744,1120,370,290,26),'#2f6f6a');const q=g.createRadialGradient(930,1290,20,930,1290,230);q.addColorStop(0,'#ffd774');q.addColorStop(1,'#e2691f');f(RR(768,1144,322,242,18),q);if(ab<.5)for(let k=0;k<4;k++)galleta(816+k*74,1310,1);li([[760,1346],[1096,1346]],8,'rgba(70,40,30,.55)');if(ab>0){f(S(`M744 1410 L1114 1410 L${1114+60*ab} ${1410+90*ab} L${744-60*ab} ${1410+90*ab} Z`),'#3b8a84')}else li([[800,1108],[1050,1108]],14,'#fff8ea')}
function mesa(t,k){ // mesa con masa; k: golpe del molde 0..1
  const p=S('M-120 1470 L560 1470 L600 1560 L-120 1560 Z');fv(p,'#d79a5c',240,1510,380,.1,.1);f(RR(-120,1556,722,44,10),'#b5733c');f(RR(520,1590,46,420,10),'#a5642f');
  con(290,1508,0,1,()=>{g.save();g.scale(1,.42);el(0,0,240,110,'#f6deb2');[[-150,-10],[-70,40],[60,46],[150,-6]].forEach(q=>masa(q[0],q[1],1,'#e3b878'));g.restore()});con(70,1466,-.1,1,()=>{fv(RR(-44,-96,88,100,16),'#fff',0,-50,70);f(RR(-44,-70,88,30,0),'#ef6a5b')})}
const molde=(x,y)=>con(x,y,0,1,()=>{g.lineWidth=10;g.strokeStyle='#c9d1de';g.lineJoin='round';g.stroke(S('M0 -38 L12 -12 L40 -10 L18 7 L26 36 L0 20 L-26 36 L-18 7 L-40 -10 L-12 -12 Z'))});
const arbusto=(x,y,e,t)=>con(x,y,0,e,()=>con(0,0,sin(t*1.3)*.015,1,()=>{[[-130,-60,90],[130,-60,92],[-60,-130,104],[70,-136,100],[0,-60,120],[-170,-20,60],[176,-20,60]].forEach((q,i)=>fv(EL(...q,q[2]*.95),i%2?'#57a84e':'#66b85a',q[0],q[1],q[2],.17,.16));[[-120,-90],[-40,-150],[60,-110],[130,-70],[0,-50],[-80,-30],[90,-170]].forEach(q=>{el(q[0],q[1],11,11,'#f2533f');el(q[0]-3,q[1]-4,4,3,'#fff')})}));
const tierra=(t,x)=>{campo(t,x);f(RR(-300,1330,1700,1100,0),grad(1330,1900,'#79c561','#5fae4f'));for(let k=0;k<30;k++){const q=((k*173-x)%2400+2400)%2400-300;li([[q,1350+rnd(k)*40],[q+sin(t*2+k)*4,1325+rnd(k)*40]],6,'#4f9f43')}};
const senda=(t,x)=>{g.beginPath();g.moveTo(-300,1480);for(let i=-300;i<=1400;i+=20)g.lineTo(i,1470+12*sin((i+x)*.012));g.lineTo(1400,1720);for(let i=1400;i>=-300;i-=20)g.lineTo(i,1700+14*sin((i+x)*.01));g.closePath();g.fillStyle='#f0d29a';g.fill();for(let k=0;k<16;k++){const q=((k*211-x)%2300+2300)%2300-250;el(q,1520+rnd(k)*150,22+rnd(k+9)*16,9,'rgba(190,145,85,.45)')}};
const flores=(t,x)=>{for(let k=0;k<12;k++){const q=((k*257-x*1.25)%2500+2500)%2500-300;fl(q,1790+rnd(k+3)*90,1.25,['#ff7a9c','#fff','#ffb03b','#b58cf0'][k%4],t,k)}};
// fachada de la casa de la abuela: puerta en x 500-900, y 700-1600. ab: cuánto está abierta; dentro(): lo que se ve en el hueco
function fachada(t,ab,dentro){campo(t,700);f(RR(-300,1480,1700,1000,0),grad(1480,1950,'#79c561','#5fae4f'));
  fv(RR(60,330,1500,1230,24),'#ffe4ee',700,900,1100,.1,.1);for(let k=0;k<16;k++)el(130+(k%4)*250+(k%3)*40,470+Math.floor(k/4)*290,9,9,'rgba(240,150,180,.35)');
  f(S('M-60 400 L1700 400 L1700 -300 L220 -300 Z'),'#8d7be0');for(let r=0;r<6;r++)for(let k=0;k<16;k++){const x=-60+k*116+(r%2)*58+(5-r)*0,y=390-r*96;if(x>250-(y+300)*.45)el(x,y,60,52,r%2?'#9a89ea':'#8170d4')}f(RR(-80,392,1800,30,14),'#fff8ea');
  // ventana con flores
  f(RR(130,820,250,290,26),'#fff8ea');f(RR(152,842,206,246,14),'#9fdcf7');li([[255,842],[255,1088]],12,'#fff8ea');li([[152,960],[358,960]],12,'#fff8ea');
  const P=S('M500 1600 L500 900 Q500 700 700 700 Q900 700 900 900 L900 1600 Z');g.lineWidth=46;g.strokeStyle='#a86a38';g.lineJoin='round';g.stroke(P);f(P,grad(700,1600,'#ffdf9a','#f2b56a'));g.save();g.clip(P);f(RR(480,1540,440,80,0),'#c98a50');dentro&&dentro();g.restore();
  const k=1-ab*.84;g.save();g.translate(900,0);g.scale(k,1);g.translate(-900,0);if(ab<.99){fv(P,'#c9783c',700,1150,420);for(const x of[600,700,800])li([[x,730],[x,1596]],5,'rgba(100,50,15,.3)');const H_=S('M700 980 C640 930 664 890 700 918 C736 890 760 930 700 980 Z');f(H_,'#fff3dc');el(548,1190,20,20,'#ffe08a')}g.restore();
  f(RR(450,1590,500,52,14),'#d8c7b0');f(S('M470 1640 L930 1640 L1120 2000 L240 2000 Z'),'#f0d29a');
  for(const x of[420,985]){fv(S(`M${x-58} 1560 L${x+58} 1560 L${x+44} 1660 L${x-44} 1660 Z`),'#d9744a',x,1610,70);[-34,0,34].forEach((d,i)=>fl(x+d,1566,1.5,['#ff7a9c','#ffd94d','#b58cf0'][i],t,x+i))}f(RR(118,1096,274,54,14),'#a86a38');[150,200,255,310,360].forEach((x,i)=>fl(x,1104,1.2,['#ff7a9c','#fff','#ffb03b'][i%3],t,i))}
// cinta del olor: fn(u) -> [x,y]
const cinta=(fn,a,b,t)=>{if(b<=a)return;for(const[z,al,d]of[[46,.35,0],[24,.8,0],[12,.6,34]]){g.beginPath();for(let i=0;i<=60;i++){const u=mix(a,b,i/60),q=fn(u);i?g.lineTo(q[0],q[1]+d):g.moveTo(q[0],q[1]+d)}g.lineWidth=z;g.lineCap=g.lineJoin='round';g.strokeStyle=`rgba(255,240,190,${al})`;g.stroke()}const q=fn(b);for(let k=0;k<3;k++){const p=fn(max(a,b-.06-k*.12));galleta(p[0],p[1]-26-k%2*10,.62)}};
const nube=(x,y,e,fn)=>con(x,y,0,e,()=>{[[-150,40,92],[150,40,92],[-80,-60,110],[84,-60,110],[0,60,120],[0,-10,140]].forEach(q=>el(...q,q[2],'#fff'));fn()});
const zarpa1=(t,y)=>pata(92,1196-y+sin(t*2.1+92)*3);
const hasta=(y,fn)=>{g.save();const k=new Path2D();k.rect(-900,-900,3000,y+900);g.clip(k);fn();g.restore()};
const sube=(t,a,d=.5)=>reb(cl((t-a)/d)), pulso=(t,a,d)=>t<a||t>a+d?0:sin(PI*(t-a)/d);
