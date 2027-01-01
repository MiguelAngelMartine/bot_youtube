// CUENTO ANIMADO CON CÓDIGO (prueba, 1-ene-2027): personajes dibujados con formas, cada parte se mueve por separado. dibuja(t) pinta el segundo t.
const c=document.getElementById('c'),g=c.getContext('2d'),W=1080,H=1920,{sin,cos,PI,abs,min,max,exp}=Math;
const cl=(x,a=0,b=1)=>min(b,max(a,x)),som=x=>(x=cl(x),x*x*(3-2*x)),mix=(a,b,k)=>a+(b-a)*k,en=(t,a,b)=>som((t-a)/(b-a));
const reb=x=>x<=0?0:x>=1?1:1-cos(x*PI*2.5)*exp(-4*x)*(1-x);           // llega pasándose y vuelve
const rnd=s=>{const x=sin(s*127.1)*43758.5453;return x-Math.floor(x)};
const con=(x,y,r,e,f,ey=e)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(e,ey);f();g.restore()};
const S=d=>new Path2D(d);
const f=(p,col)=>{g.fillStyle=col;g.fill(p)};
const el=(x,y,rx,ry,col,r=0)=>{g.beginPath();g.ellipse(x,y,abs(rx),abs(ry),r,0,7);g.fillStyle=col;g.fill()};
const li=(pts,w,col)=>{g.beginPath();g.moveTo(...pts[0]);if(pts.length===3)g.quadraticCurveTo(...pts[1],...pts[2]);else pts.slice(1).forEach(q=>g.lineTo(...q));g.lineWidth=w;g.lineCap=g.lineJoin='round';g.strokeStyle=col;g.stroke()};
// volumen: luz arriba a la izquierda y sombra abajo a la derecha, dentro de la forma
const vol=(p,x,y,r,a=.2,b=.22)=>{g.save();g.clip(p);let q=g.createRadialGradient(x-r*.35,y-r*.45,r*.1,x,y,r*1.15);q.addColorStop(0,`rgba(255,255,255,${a})`);q.addColorStop(.5,'rgba(255,255,255,0)');q.addColorStop(.62,'rgba(40,15,60,0)');q.addColorStop(1,`rgba(40,15,60,${b})`);g.fillStyle=q;g.fillRect(x-r*2,y-r*2,r*4,r*4);g.restore()};
const fv=(p,col,x,y,r,a,b)=>{f(p,col);vol(p,x,y,r,a,b)};
const RR=(x,y,w,h,r)=>{const p=new Path2D();p.roundRect(x,y,w,h,r);return p};
const EL=(x,y,a,b,r=0)=>{const p=new Path2D();p.ellipse(x,y,abs(a),abs(b),r,0,7);return p};
const sombra=(x,y,rx,a=.22)=>{const q=g.createRadialGradient(0,0,0,0,0,rx);q.addColorStop(0,`rgba(40,20,60,${a})`);q.addColorStop(1,'rgba(40,20,60,0)');g.save();g.translate(x,y);g.scale(1,.2);g.fillStyle=q;g.beginPath();g.arc(0,0,rx,0,7);g.fill();g.restore()};
// ---- la boca sigue las vocales de la voz
const VOC={a:[1,1],e:[1.05,.65],i:[1.15,.35],o:[.62,.85],u:[.45,.55]};
const boca=(t,a,b)=>{if(t<a||t>b)return[1,0];for(const[w,x,y]of PAL){if(t>=x-.02&&t<y+.03){const v=[...w.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')].filter(q=>VOC[q]);if(!v.length)return[1,.2];const k=cl((t-x)/max(.08,y-x),0,.999)*v.length,i=Math.floor(k),q=VOC[v[i]];return[q[0],q[1]*(.25+.75*sin(PI*cl(k-i)))]}}return[1,0]};
const pest=(t,s=0)=>{for(let k=0;k<20;k++){const q=.9+k*2.7+rnd(k+s)*1.5,d=t-q;if(d>=0&&d<.17)return 1-abs(d/.085-1)}return 0};
function ojo(x,y,rx,ry,iris,mx,my,cierra,piel){
  const o=EL(x,y,rx,ry);f(o,'#fff');g.save();g.clip(o);const a=x+mx*rx*.45,b=y+my*ry*.4;el(a,b,rx*.62,rx*.66,iris);el(a,b,rx*.36,rx*.4,'#1d1230');el(a-rx*.2,b-rx*.25,rx*.17,rx*.17,'#fff');el(a+rx*.18,b+rx*.2,rx*.08,rx*.08,'rgba(255,255,255,.8)');
  f(RR(x-rx*1.3,y-ry*1.3,rx*2.6,ry*(.3+2.4*cierra),0),piel);g.restore();if(cierra>.5)li([[x-rx,y+ry*.25],[x,y+ry*.75],[x+rx,y+ry*.25]],6,'#5a2f22')}
const canasta=()=>{li([[-62,62],[0,-62],[62,62]],11,'#a8692f');for(let k=0;k<5;k++){el(-48+k*24,48-(k%2)*12,25,23,'#dc9b4e');el(-54+k*24,43-(k%2)*12,4,4,'#6b3a1c');el(-42+k*24,52-(k%2)*12,4,4,'#6b3a1c');el(-46+k*24,36-(k%2)*12,3.5,3.5,'#6b3a1c')}const p=S('M-82 54 L82 54 L64 128 Q0 142 -64 128 Z');fv(p,'#c98743',0,90,90);g.save();g.clip(p);for(let k=-4;k<5;k++)li([[k*22,50],[k*18,140]],4,'rgba(110,60,20,.35)');li([[-90,80],[90,80]],4,'rgba(110,60,20,.35)');li([[-90,106],[90,106]],4,'rgba(110,60,20,.35)');g.restore();f(RR(-88,46,176,17,8),'#dba35c');};
const farol=(t,q=.55)=>{const k=g.createRadialGradient(0,66,8,0,66,190);k.addColorStop(0,`rgba(255,214,110,${q+.1*sin(t*5)})`);k.addColorStop(1,'rgba(255,200,90,0)');g.fillStyle=k;g.fillRect(-200,-130,400,400);f(RR(-20,22,40,12,5),'#7a4a2b');fv(EL(0,66,42,37),'#ffe08a',0,66,50,.5,.12);for(const k of[-1,0,1])li([[k*20,38-abs(k)*-2],[k*34,66],[k*20,96]],3,'rgba(214,140,40,.6)');f(RR(-16,98,32,10,5),'#7a4a2b')};
const galleta=(x,y,e,m=0)=>con(x,y,0,e,()=>{g.save();if(m){const k=new Path2D();k.rect(-60,-60,120,120);k.arc(-26,-14,15,0,7,true);k.arc(-30,8,13,0,7,true);g.clip(k,'evenodd')}el(0,0,30,29,'#dc9b4e');el(-2,-3,24,22,'#e8ad63');[[-10,-8],[9,-10],[2,8],[-12,10],[14,8]].forEach(q=>el(q[0],q[1],4.5,4.5,'#6b3a1c'));g.restore()});
// ============ FAROLINA (pies en 0,0; unos 760 de alto)
const PI_='#ffd8b5',NAR='#f58220',NAO='#d9650f',PEL='#8d4a26',PEC='#a85d32';
function farolina(o){const{t,and=0,mir=[0,0],b=[1,0],ceja=0,mano=null,cesta=1,lado=1,salto=0,luz=1,incl=0}=o,F=and*2*PI,am=o.am??(and?1:0);
  const bota=(x,fa)=>{const a=sin(fa)*.5*am,l=max(0,cos(fa))*26*am;con(x,-215,a,1,()=>{li([[0,0],[0,120-l]],44,'#f0d3b2');con(0,110-l,-a*.5,1,()=>{const p=S('M-34 0 Q-34 -14 -20 -14 L20 -14 Q34 -14 34 0 L36 62 Q82 62 84 92 Q84 106 70 106 L-26 106 Q-38 106 -37 92 Z');fv(p,'#4c9a4b',10,40,80);f(RR(-38,-18,76,22,11),'#63b55f')})})};
  g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*14*am-salto*70);const sq=1+(salto?-.0:0);g.rotate(incl+sin(F)*.018*am);
  const v=sin(F*1+.8)*16*am+sin(t*1.7)*5;
  // capa por detrás
  const atr=S(`M-70 -470 C-150 -400 -190 -280 ${-205-v} -165 Q-100 -135 0 -150 Q100 -135 ${190-v} -165 C180 -280 140 -400 70 -470 Z`);fv(atr,NAO,0,-300,230);
  bota(34,F+PI);bota(-34,F);
  fv(S(`M-82 -345 L82 -345 L${116-v*.3} -192 Q0 -168 ${-116-v*.3} -192 Z`),'#8b5e43',0,-260,130);
  fv(RR(-84,-475,168,150,50),'#fff3dc',0,-400,120);for(let k=0;k<4;k++)li([[-70,-440+k*26],[0,-432+k*26],[70,-440+k*26]],3,'rgba(190,150,100,.28)');
  f(RR(-88,-356,176,26,10),'#5c3a28');f(RR(-16,-361,32,36,7),'#e9bb55');
  // farolillo del cinturón
  if(!o.farolMano)con(74,-338,sin(F+.5)*.25*am+sin(t*2)*.06,1,()=>{li([[0,0],[0,26]],5,'#5c3a28');if(luz){const q=g.createRadialGradient(0,66,8,0,66,150);q.addColorStop(0,`rgba(255,214,110,${.55+.1*sin(t*5)})`);q.addColorStop(1,'rgba(255,200,90,0)');g.fillStyle=q;g.fillRect(-160,-90,320,320)}f(RR(-20,22,40,12,5),'#7a4a2b');fv(EL(0,66,42,37),'#ffe08a',0,66,50,.5,.12);li([[-20,38],[-32,66],[-20,94]],3,'rgba(214,140,40,.6)');li([[0,32],[0,100]],3,'rgba(214,140,40,.6)');li([[20,38],[32,66],[20,94]],3,'rgba(214,140,40,.6)');f(RR(-16,98,32,10,5),'#7a4a2b')});
  // brazo de atrás (se mueve al andar) o el que señala
  const B=(s,m,w=46)=>{const a=[s*80,-430],e=[(a[0]+m[0])/2+s*26,(a[1]+m[1])/2+24];li([a,e,m],w,'#f4e2c4');el(m[0],m[1],27,27,PI_)};
  B(-1,o.manoI||[-118+sin(F)*40*am,-292-abs(sin(F))*12*am]);
  // capa por delante
  const del=s=>fv(S(s<0?`M-20 -478 C-120 -470 -150 -380 ${-196-v} -175 Q-150 -150 ${-112-v} -172 C-96 -300 -70 -400 -14 -452 Z`:`M20 -478 C120 -470 140 -380 ${180-v} -175 Q140 -150 ${108-v} -172 C96 -300 70 -400 14 -452 Z`),NAR,s*110,-320,170);del(-1);if(!mano)del(1);else fv(S('M20 -478 C120 -470 150 -400 160 -330 Q130 -330 104 -350 C80 -400 50 -430 14 -452 Z'),NAR,90,-400,120);
  const M=mano||[138-sin(F)*16*am,-300];B(1,M);
  if(o.farolMano)con(M[0],M[1],sin(t*2.4)*.08,1.15,()=>{li([[0,0],[0,26]],6,'#5c3a28');farol(t,.75);el(0,-2,25,25,PI_)});
  else if(cesta)con(M[0],M[1],sin(F+1)*.1*am,1,()=>{canasta();el(0,-4,27,27,PI_)});
  // capucha caída y lazo
  fv(S('M-112 -470 Q0 -540 112 -470 Q86 -416 0 -418 Q-86 -416 -112 -470 Z'),NAO,0,-470,110);el(-15,-432,11,11,'#e9bb55');el(15,-432,11,11,'#e9bb55');
  // cabeza
  con(0,-470,(o.cab||0)+sin(t*1.3)*.015,1,()=>{const hy=-132,bo=sin(F*2)*5*am;
    const R=(x,y,r,k)=>{el(x,y+bo*(k%3-1)*.6,r,r,k%2?PEL:PEC);g.beginPath();g.arc(x,y+bo*(k%3-1)*.6,r*.55,.6,3.6);g.lineWidth=6;g.strokeStyle='rgba(70,28,10,.28)';g.stroke()};
    for(let k=0;k<15;k++){const a=PI*.82+k*PI*1.36/14;R(cos(a)*150,hy+6+sin(a)*146,54,k)}R(-158,hy+72,50,1);R(158,hy+72,50,0);R(-132,hy+118,42,0);R(132,hy+118,42,1);
    el(-134,hy+26,26,30,'#f7c49c');el(134,hy+26,26,30,'#f7c49c');
    const ca=S(`M-136 ${hy-20} C-136 ${hy-170} 136 ${hy-170} 136 ${hy-20} C138 ${hy+92} 72 ${hy+136} 0 ${hy+136} C-72 ${hy+136} -138 ${hy+92} -136 ${hy-20} Z`);fv(ca,PI_,0,hy,165,.25,.12);
    const dx=mir[0]*16,dy=mir[1]*8;el(-88+dx,hy+62+dy,31,21,'rgba(255,120,100,.38)');el(88+dx,hy+62+dy,31,21,'rgba(255,120,100,.38)');
    [[-98,42],[-80,36],[-64,46],[98,42],[80,36],[64,46]].forEach(q=>el(q[0]+dx,hy+q[1]+dy,4,4,'#d98b5f'));
    const ci=pest(t,1);ojo(-56+dx,hy+4+dy,33,41*(1+ceja*.12),'#8a5226',mir[0],mir[1],ci,'#fbcda6');ojo(56+dx,hy+4+dy,33,41*(1+ceja*.12),'#8a5226',mir[0],mir[1],ci,'#fbcda6');
    for(const q of[-1,1])li([[q*86+dx,hy-50+dy-ceja*6],[q*60+dx,hy-76+dy-ceja*22],[q*30+dx,hy-62+dy-ceja*20]],11,'#7a3d1e');
    el(dx*1.3,hy+40+dy,15,11,'#f4b58c');
    const[bw,bh]=b,bx=dx*1.1,by=hy+78+dy;if(bh>.08){const w=40*bw,h=10+46*bh,p=S(`M${bx-w} ${by-6} Q${bx} ${by-14} ${bx+w} ${by-6} Q${bx+w*.95} ${by+h} ${bx} ${by+h} Q${bx-w*.95} ${by+h} ${bx-w} ${by-6} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h,w*.75,h*.42,'#ff8d8d');if(bw>.8)f(RR(bx-w*.7,by-14,w*1.4,15,5),'#fff');g.restore()}else li([[bx-36,by],[bx,by+24],[bx+36,by]],8,'#a2452f');
    for(let k=0;k<7;k++){const a=-PI*.9+k*PI*.8/6;R(cos(a)*104,hy-24+sin(a)*104,k===3?40:46,k+1)}R(-60,hy-96,36,0);R(66,hy-98,36,1);R(6,hy-108,34,0)});
  g.restore()}
// ============ MIGAS, EL LOBO (centro del cuello en 0,0; mira a la derecha)
const gorrito=t=>{const d=sin(t*2)*10;fv(S(`M-92 16 C-84 -80 -30 -136 50 -126 C130 -116 ${166+d} -50 ${176+d} 20 C130 -10 104 -14 88 16 Z`),'#c49be6',20,-50,140);el(178+d,34,25,25,'#f3e6ff');fv(RR(-106,0,208,42,21),'#e3cbf7',0,20,120,.2,.1)};
const AZ='#6d8fbf',AZO='#4f6f9f',CRE='#fbeed6';
function lobo(o){const{t,or=[1,1],mir=[.4,0],b=[1,0],cab=0,ceja=0,ol=0,gorro=1,quita=0,nz=1,ca=0,pup=1}=o;
  fv(S('M-130 40 C-150 200 -170 330 -160 460 L170 460 C170 320 140 180 120 40 Z'),AZ,0,230,240);fv(EL(20,300,104,190),CRE,20,280,170,.2,.1);
  con(0,-20,cab+sin(t*1.5)*.02,1,()=>{
    const ore=(x,r,k,z)=>con(x,-205,r+sin(t*9+z)*.02*(k>1.05?1:0)+((t+z)%2.3<.16?.12*sin((t+z)%2.3/.16*PI):0),1,()=>{fv(S(`M-52 34 C-54 ${-60*k} -28 ${-150*k} -4 ${-205*k} Q4 ${-214*k} 10 ${-203*k} C34 ${-140*k} 60 ${-60*k} 54 34 Z`),AZ,0,-80*k,130*k);f(S(`M-28 28 C-28 ${-50*k} -14 ${-112*k} 0 ${-158*k} C18 ${-112*k} 32 ${-50*k} 30 28 Z`),'#f3b2b4')});
    ore(-88-ca*34,-.2-ca*1.45,or[0],0);ore(74+ca*34,.16+ca*1.45,or[1],.3);
    const q=S('M-168 -96 C-172 -236 -84 -268 0 -268 C96 -268 168 -226 166 -110 C164 -10 110 44 0 46 C-60 46 -96 34 -122 12 L-196 24 L-158 -22 L-208 -34 L-164 -62 Z');fv(q,AZ,-10,-110,210);
    // gorro de dormir
    if(gorro>0)con(-2,-258-quita*190,-.06+sin(t*1.5+1)*.02+quita*.5,.66,()=>gorrito(t));
    // morro largo
    const[bw,bh]=b,ab=bh*48,sn=ol*9*sin(t*34);
    if(bh>.06){const p=S(`M4 -18 L196 -46 Q206 ${ab*.5} 170 ${ab-4} Q90 ${ab+34} 14 ${ab*.6+8} Z`);f(p,'#7c2036');g.save();g.clip(p);el(100,ab+6,66,20,'#ff8d8d');g.restore();f(S(`M-6 -12 Q34 ${ab+14} 176 ${ab-16} Q198 ${ab+2} 168 ${ab+18} Q40 ${ab+62} -28 4 Z`),'#f0dcbb')}
    const m=S(`M-58 -104 C-10 -150 60 -138 120 -122 C190 -104 ${252+sn} -92 ${262+sn} -60 C${266+sn} -26 210 -24 150 -14 C80 0 -4 12 -44 -14 C-84 -40 -84 -78 -58 -104 Z`);fv(m,CRE,70,-70,190,.3,.14);
    if(bh<=.06)li([[18,0],[110,16],[226,-34]],8,'#8c5a4a');li([[10,-14],[2,4],[-10,-4]],7,'#8c5a4a');f(S('M150 -18 l12 22 l14 -25 Z'),'#fff');f(S('M186 -26 l10 20 l13 -25 Z'),'#fff');
    con(252+sn,-98,0,nz,()=>{fv(EL(0,0,44,35),'#221a33',0,0,46,.1,0);el(-14,-14,13,8,'rgba(255,255,255,.75)',-.4)});
    [[92,-64],[116,-54],[104,-82]].forEach(q=>el(q[0],q[1],4,4,'#c9ab86'));el(-76,-50,36,24,'rgba(255,130,130,.35)');
    const ci=max(pest(t,5),o.ci||0);ojo(-52,-160,37*pup,44*pup,'#e9a11f',mir[0],mir[1],ci,AZO);ojo(44,-166,37*pup,44*pup,'#e9a11f',mir[0],mir[1],o.gui??ci,AZO);
    li([[-98,-206],[-64,-232-ceja*14],[-22,-222-ceja*22]],16,'#35507c');li([[14,-226-ceja*22],[56,-238-ceja*14],[92,-212]],16,'#35507c');if(o.sudor){const k=(t*.9)%1;con(-122,-190+k*70,.2,1,()=>f(S('M0 -26 C16 0 18 20 0 22 C-18 20 -16 0 0 -26 Z'),`rgba(120,200,245,${1-k*.7})`))}});
  // bufanda
  fv(S('M-142 18 Q0 92 138 14 Q158 62 132 92 Q0 150 -138 96 Q-162 60 -142 18 Z'),'#3f9f58',0,60,160);g.save();g.clip(S('M-142 18 Q0 92 138 14 Q158 62 132 92 Q0 150 -138 96 Q-162 60 -142 18 Z'));for(let k=-3;k<4;k++)li([[k*46-10,0],[k*42+8,150]],15,'#8fd48f');g.restore();
  if(o.mano){li([[-96,150],[-40,250],o.mano],66,AZ);fv(EL(o.mano[0],o.mano[1],44,38),AZ,o.mano[0],o.mano[1],50);galleta(o.mano[0]+26,o.mano[1]-26,1.35,o.mord)}}
const cola=(t,v=1)=>con(0,0,sin(t*4.2)*.16*v,1,()=>{const d=sin(t*4.2-.9)*34*v,p=S(`M-38 20 C-130 -110 ${-150+d} -300 ${-40+d} -430 Q${0+d} -476 ${44+d} -426 C${140+d} -290 110 -110 44 20 Z`);fv(p,AZ,0,-210,240);g.save();g.clip(p);f(S(`M-200 -300 L${-96+d} -268 L${-62+d} -310 L${-20+d} -262 L${26+d} -312 L${66+d} -264 L${110+d} -306 L240 -290 L240 -520 L-200 -520 Z`),AZO);g.restore();[[-52,-90],[18,-130],[-30,-190],[44,-210]].forEach(q=>li([[q[0]-13,q[1]],[q[0],q[1]+15],[q[0]+13,q[1]]],6,'rgba(50,80,130,.35)'))});
// ============ LA ABUELA (pies en 0,0)
const LI='#b98bdc',LIO='#a374ca';
function yaya(o){const{t,and=0,mir=[0,0],b=[1,0],ceja=0,lado=1,incl=0}=o,F=and*2*PI,am=o.am??(and?1:0);g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*12*am);g.rotate(incl+sin(F)*.02*am);
  for(const[x,q]of[[36,F+PI],[-36,F]])con(x,-150,sin(q)*.4*am,1,()=>{li([[0,0],[0,70]],46,'#ffd8b5');const p=S('M-38 48 L38 48 L40 108 Q88 108 90 138 Q90 152 74 152 L-30 152 Q-42 152 -41 138 Z');fv(p,'#f0bd35',10,100,80);f(RR(-43,36,86,24,12),'#ffd45e')});
  const A=(s,m,k=26)=>{const a=[s*92,-452],e=[(a[0]+m[0])/2+s*k,(a[1]+m[1])/2+26];li([a,e,m],58,LIO);el(m[0],m[1],30,30,PI_)};
  if(o.manoI)A(-1,o.manoI,o.codo);
  fv(S('M-96 -478 Q0 -520 96 -478 C124 -400 150 -260 168 -128 Q0 -92 -168 -128 C-150 -260 -124 -400 -96 -478 Z'),LI,0,-300,230);fv(S('M-70 -330 L70 -330 C96 -260 108 -200 112 -140 Q0 -116 -112 -140 C-108 -200 -96 -260 -70 -330 Z'),'#fff6e6',0,-230,140,.1,.1);f(RR(-98,-346,196,24,10),'#f3e4c8');f(RR(-44,-250,88,64,16),'#f7e8cf');el(0,-216,13,12,'#ef6a5b');
  fv(S('M-70 -486 Q0 -526 70 -486 Q50 -440 0 -452 Q-50 -440 -70 -486 Z'),'#fff',0,-480,70);
  if(!o.manoI)A(-1,[-140+sin(F)*30*am,-290]);A(1,o.mano||[140-sin(F)*30*am,-290],o.codo);
  con(0,-486,(o.cab||0)+sin(t*1.2)*.015,1,()=>{const hy=-118,dx=mir[0]*14,dy=mir[1]*8,bl='#f7f4ff';
    fv(EL(0,hy-172,62,58),bl,0,hy-172,66,.3,.16);[[-96,-70,62],[96,-70,62],[-124,-10,46],[124,-10,46],[0,-110,84],[-54,-104,66],[54,-104,66]].forEach(q=>fv(EL(q[0],hy+q[1],q[2],q[2]),bl,q[0],hy+q[1],q[2]*1.1,.3,.13));
    el(-122,hy+22,23,27,'#f7c49c');el(122,hy+22,23,27,'#f7c49c');fv(S(`M-122 ${hy-10} C-122 ${hy-140} 122 ${hy-140} 122 ${hy-10} C124 ${hy+84} 66 ${hy+122} 0 ${hy+122} C-66 ${hy+122} -124 ${hy+84} -122 ${hy-10} Z`),PI_,0,hy,150,.25,.12);
    el(-80+dx,hy+56+dy,29,20,'rgba(255,120,100,.4)');el(80+dx,hy+56+dy,29,20,'rgba(255,120,100,.4)');const ci=max(pest(t,9),o.ci||0);
    for(const q of[-1,1]){ojo(q*50+dx,hy+4+dy,24,30,'#8a5226',mir[0],mir[1],ci,'#fbcda6');g.beginPath();g.ellipse(q*50+dx,hy+6+dy,44,42,0,0,7);g.lineWidth=7;g.strokeStyle='#d39a3a';g.stroke();li([[q*78+dx,hy-52+dy-ceja*4],[q*52+dx,hy-68+dy-ceja*16],[q*28+dx,hy-56+dy-ceja*14]],12,'#fff');li([[q*104+dx*.5,hy+4],[q*114+dx*.5,hy-4]],4,'rgba(200,130,90,.6)')}
    li([[-8+dx,hy+2+dy],[dx,hy-4+dy],[8+dx,hy+2+dy]],7,'#d39a3a');el(dx*1.3,hy+36+dy,17,13,'#f4b58c');
    const[bw,bh]=b,by=hy+70+dy,bx=dx*1.1;if(bh>.08){const w=34*bw,h=8+34*bh,p=S(`M${bx-w} ${by-5} Q${bx} ${by-11} ${bx+w} ${by-5} Q${bx+w} ${by+h} ${bx} ${by+h} Q${bx-w} ${by+h} ${bx-w} ${by-5} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h,w*.7,h*.4,'#ff8d8d');g.restore()}else li([[bx-32,by],[bx,by+(o.seria?6:22)],[bx+32,by]],7,'#a2452f');
    fv(S(`M-126 ${hy-4} C-132 ${hy-130} -60 ${hy-156} 0 ${hy-152} C60 ${hy-156} 132 ${hy-130} 126 ${hy-4} C104 ${hy-70} 60 ${hy-96} 4 ${hy-98} C-56 ${hy-98} -104 ${hy-70} -126 ${hy-4} Z`),bl,0,hy-90,130,.3,.1)});g.restore()}
const calab=(x,y,e)=>con(x,y,0,e,()=>{li([[0,-60],[8,-86]],13,'#5b8f3c');[[-44,46],[44,46],[0,58]].forEach(q=>fv(EL(q[0],0,q[1],56),'#f58a2c',q[0],0,58,.25,.16))});
const tomat=(x,y,e,t,s)=>con(x,y,sin(t*1.2+s)*.025,e,()=>{li([[0,10],[0,-250]],9,'#a5744a');[[-40,-60,46],[40,-70,48],[-34,-130,44],[38,-150,44],[0,-210,46]].forEach((q,i)=>fv(EL(...q,q[2]*.85),i%2?'#5aa950':'#6cba5e',q[0],q[1],q[2],.15,.12));[[-46,-50],[34,-62],[-20,-120],[44,-140],[4,-196]].forEach(q=>{el(q[0],q[1],18,17,'#f2533f');el(q[0]-5,q[1]-6,5,4,'rgba(255,255,255,.6)')})});
function huerto(t,x=260){campo(t,x);f(RR(-200,1290,1500,700,0),grad(1290,1900,'#79c561','#5fae4f'));f(RR(-200,1850,1500,500,0),'#5fae4f');casa(190,1330,'#ffe4ee','#8d7be0',0);
  for(let k=-1;k<11;k++){const q=k*118;fv(S(`M${q} 1400 L${q} 1236 L${q+26} 1206 L${q+52} 1236 L${q+52} 1400 Z`),'#fff4dd',q+26,1300,110,.1,.1)}f(RR(-200,1272,1500,24,8),'#f3e2bd');f(RR(-200,1344,1500,24,8),'#f3e2bd');
  tomat(70,1420,1,t,0);tomat(1010,1420,1.05,t,2);tomat(890,1400,.85,t,4);calab(160,1470,.9);calab(960,1480,1)}
// ============ DECORADOS
const grad=(y0,y1,...cs)=>{const q=g.createLinearGradient(0,y0,0,y1);cs.forEach((x,i)=>q.addColorStop(i/(cs.length-1),x));return q};
const fl=(x,y,e,col,t,s)=>con(x,y,sin(t*1.4+s)*.07,e,()=>{li([[0,0],[2,-44]],6,'#4f9c46');for(let k=0;k<5;k++)el(cos(k*1.257)*14,-52+sin(k*1.257)*14,11,11,col);el(0,-52,9,9,'#ffd94d')});
const arb=(x,y,e,t,s)=>con(x,y,0,e,()=>{f(S('M-26 0 L-16 -190 L18 -190 L28 0 Z'),'#96633b');con(0,-180,sin(t*.9+s)*.02,1,()=>{[[-80,-50,86],[80,-50,86],[0,-130,112],[-46,-170,76],[52,-172,74]].forEach((q,i)=>fv(EL(q[0],q[1],q[2],q[2]),i%2?'#6cba5e':'#5aa950',q[0],q[1],q[2],.18,.14));[[-50,-90],[40,-140],[84,-50],[-10,-40]].forEach(q=>el(q[0],q[1],12,12,'#f4574b'))})});
const nub=(x,y,e)=>con(x,y,0,e,()=>{g.fillStyle='rgba(255,255,255,.92)';g.beginPath();[[0,0,60],[66,10,48],[-66,12,46],[26,-36,50],[-28,-28,44]].forEach(q=>{g.moveTo(q[0]+q[2],q[1]);g.arc(...q,0,7)});g.fill()});
function abuela(t){ // en el huerto, regando (pies en 0,0; 420 de alto)
  f(RR(-46,-52,38,52,12),'#f0bd35');f(RR(10,-52,38,52,12),'#f0bd35');fv(S('M-56 -250 Q0 -280 56 -250 L92 -46 Q0 -26 -92 -46 Z'),'#b98bdc',0,-150,120);f(S('M-36 -190 L36 -190 L50 -70 Q0 -56 -50 -70 Z'),'#fff6e6');
  con(0,-262,sin(t*2)*.03,1,()=>{el(0,-142,40,38,'#fff');el(0,-70,86,80,'#f6f4ff');fv(EL(0,-58,70,66),'#ffd8b5',0,-58,80,.2,.1);el(-34,-36,15,11,'rgba(255,120,100,.4)');el(40,-36,15,11,'rgba(255,120,100,.4)');[-22,28].forEach(x=>{el(x,-62,7,8,'#3a2230');g.beginPath();g.arc(x,-62,20,0,7);g.lineWidth=5;g.strokeStyle='#b8862f';g.stroke()});el(4,-42,8,7,'#f4b58c');li([[-16,-26],[4,-12],[24,-26]],5,'#a2452f');f(S('M-78 -76 Q-60 -140 0 -136 Q64 -140 80 -76 Q40 -116 0 -108 Q-40 -116 -78 -76 Z'),'#fff')});
  const a=sin(t*3)*.12;con(50,-220,a,1,()=>{li([[0,0],[40,40],[88,24]],28,'#a878cf');el(90,24,16,16,'#ffd8b5');fv(RR(84,10,72,64,12),'#58a9dd',120,42,60);li([[152,50],[206,14]],14,'#58a9dd');el(210,10,17,11,'#8fd0f2',.8)});
  for(let k=0;k<14;k++){const q=(t*1.6+k/14)%1;el(262+q*40+(k%3)*12,-196+q*q*190+a*200,4.5,8,`rgba(110,190,240,${.9-q*.5})`)}}
const QC=['#ffd35c','#6fb2e6','#fff0cf','#f79a6b','#8fcf8f'];
function cuarto(t){
  f(RR(-400,-300,1900,1750,0),grad(0,1400,'#cfe9cf','#b9dcc4'));for(let k=-4;k<16;k++)f(RR(k*120,-300,56,1750,0),'rgba(255,255,255,.16)');
  for(let k=0;k<26;k++)con((k%5)*236+(Math.floor(k/5)%2)*118-40,120+Math.floor(k/5)*250,0,1,()=>{for(let j=0;j<4;j++)el(cos(j*PI/2)*9,sin(j*PI/2)*9,7,7,'rgba(240,140,120,.3)');el(0,0,5,5,'rgba(255,255,255,.8)')});
  f(RR(-400,1400,1900,40,0),'#fff8ea');f(RR(-400,1440,1900,800,0),grad(1440,1950,'#d99a5e','#b97a44'));for(let k=0;k<5;k++)li([[-400,1440+k*k*22+k*40],[1500,1440+k*k*22+k*40]],5,'rgba(120,65,25,.3)');
  // ventana redonda: la abuela, sana y salva en el huerto
  con(720,500,0,1,()=>{el(0,0,262,262,'#a86a38');el(0,0,240,240,'#d19a5c');const v=EL(0,0,214,214);g.save();g.clip(v);f(v,grad(-210,210,'#8fd3f6','#dff5ff'));nub(90+((t*7)%60),-130,.7);el(-120,190,250,120,'#8ccf72');el(160,200,260,120,'#79c265');for(let k=0;k<5;k++){const x=40+k*38;li([[x,150],[x,98]],8,'#5b9b45');el(x,92,17,17,'#f2533f');el(x-10,118,12,12,'#f2533f')}if(t<33)con(-74,172,0,.74,()=>abuela(t));g.restore();li([[0,-214],[0,-180]],14,'#d19a5c');
    for(const s of[-1,1])con(s*214,-226,s*.02*sin(t*1.1),1,()=>fv(S(`M0 0 L${-s*110} 0 C${-s*96} 180 ${s*10} 250 ${s*6} 430 L${s*96} 430 L${s*88} 0 Z`),'#ffb4a0',0,200,260,.15,.14));li([[-330,-236],[330,-236]],20,'#8f5a2e');el(-336,-236,20,20,'#8f5a2e');el(336,-236,20,20,'#8f5a2e');f(RR(-180,236,360,30,12),'#a86a38')});
  con(190,330,-.03,1,()=>{f(RR(-92,-110,184,220,14),'#a86a38');f(RR(-74,-92,148,184,8),'#fff6df');const p=S('M0 48 C-90 -10 -50 -72 0 -28 C50 -72 90 -10 0 48 Z');fv(p,'#ef6a5b',0,0,70)});
}
function cama(t){ // cabecero a la izquierda
  fv(S('M-40 760 Q-40 660 60 660 L330 660 Q430 660 430 760 L430 1500 L-40 1500 Z'),'#b5733c',200,1000,520);f(S('M0 790 Q0 704 76 704 L314 704 Q390 704 390 790 L390 1200 L0 1200 Z'),'#c98a50');
  fv(S('M10 1010 Q20 900 200 905 Q400 900 410 1010 Q420 1160 220 1160 Q0 1160 10 1010 Z'),'#fff',200,1030,230,.1,.12)}
function colcha(t,y=0,cola=0){ // y: cuánto sube la colcha
  const o=sin(t*1.6)*5,p=S(`M-60 ${1215-y} Q100 ${1168-y+o} 250 ${1196-y} Q440 ${1215-y*.5-o} 640 1236 Q700 1242 706 1310 L716 1640 Q330 1690 -60 1640 Z`);f(p,'#ffd35c');g.save();g.clip(p);
  for(let r=0;r<7;r++)for(let k=0;k<8;k++){const x=-70+k*102+sin(r)*6,yy=1120-y*(1-r/7)+r*92+sin(k*1.3+r)*8+(k>3?30:0);const q=RR(x,yy,100,90,10);f(q,QC[(k*2+r*3)%5]);g.setLineDash([11,9]);g.lineWidth=3;g.strokeStyle='rgba(255,255,255,.75)';g.stroke(RR(x+9,yy+9,82,72,7));g.setLineDash([])}
  g.restore();vol(p,300,1380,470,.12,.28);li([[-60,1222-y],[120,1172-y+o],[262,1204-y]],26,'#fff8ea')}
const pies=()=>{f(RR(690,1180,50,500,20),'#a5642f');el(715,1178,36,36,'#c98a50')};
function campo(t,x){ // x: cuánto se ha andado
  f(RR(-20,-20,1120,1500,0),grad(0,1250,'#6fc6f2','#d8f3ff'));const so=g.createRadialGradient(880,230,20,880,230,330);so.addColorStop(0,'rgba(255,244,190,1)');so.addColorStop(.3,'rgba(255,226,120,.75)');so.addColorStop(1,'rgba(255,226,120,0)');g.fillStyle=so;g.fillRect(500,-100,700,700);el(880,230,86,86,'#ffe27a');
  nub(240-x*.05+t*6,250,1.25);nub(640-x*.06+t*5,440,.9);nub(1120-x*.05+t*6,330,1.1);
  const col=(y,a,v,c1,c2,s)=>{g.beginPath();g.moveTo(-20,1900);for(let i=-20;i<=1120;i+=20)g.lineTo(i,y+a*sin((i+x*v)*.0042+s)+a*.4*sin((i+x*v)*.009+s*2));g.lineTo(1120,1900);g.closePath();g.fillStyle=grad(y-a,y+500,c1,c2);g.fill()};
  col(1010,70,.15,'#a9dd96','#8ccf7c',0);[200,760,1300,1900].forEach((q,i)=>arb(q-x*.3,1120,.62,t,i));col(1170,40,.4,'#8ed07a','#6dbb5d',2);[-120,620,1500].forEach((q,i)=>arb(q-x*.55,1290,.95,t,i+4))}
const casa=(x,y,cp,ct,ab,fn)=>con(x,y,0,1,()=>{fv(RR(-250,-470,500,470,16),cp,0,-230,380,.15,.16);f(RR(110,-800,64,170,8),'#c97b5a');fv(S('M-310 -450 Q-300 -480 -270 -500 L-30 -742 Q0 -770 30 -742 L270 -500 Q300 -480 310 -450 Q0 -420 -310 -450 Z'),ct,0,-580,330,.18,.2);f(RR(-190,-320,150,320,70),'#8a532d');if(ab){f(RR(-176,-306,122,306,58),'#ffdf9a');fn&&fn()}else{fv(RR(-176,-306,122,306,58),'#c9783c',-115,-150,160);el(-76,-150,9,9,'#ffe08a')}f(RR(40,-330,150,140,20),'#fff8ea');f(RR(54,-316,122,112,12),'#9fdcf7');li([[115,-316],[115,-204]],9,'#fff8ea');li([[54,-260],[176,-260]],9,'#fff8ea');f(RR(34,-194,162,26,10),'#c9783c');for(let k=0;k<5;k++)el(54+k*31,-204,16,16,['#ff7a6b','#ffd94d','#ff9ac0'][k%3])});
function mama(t){const a=-1.1+sin(t*9)*.3;con(-115,-4,0,.74,()=>{fv(S('M-46 -240 Q0 -262 46 -240 L74 -10 Q0 4 -74 -10 Z'),'#5d9fe0',0,-120,120);li([[-44,-214],[-76,-160],[-62,-110]],26,'#4a89c8');con(42,-216,a,1,()=>{li([[0,0],[50,8],[92,0]],26,'#4a89c8');el(100,0,18,18,'#ffd8b5')});el(0,-318,84,90,PEL);el(-60,-262,34,52,PEL);el(60,-262,34,52,PEL);fv(EL(0,-308,64,66),PI_,0,-308,80,.2,.1);el(-24,-310,7,10,'#3a2230');el(26,-310,7,10,'#3a2230');el(-38,-286,13,9,'rgba(255,120,100,.4)');el(40,-286,13,9,'rgba(255,120,100,.4)');const p=S('M-18 -284 Q2 -258 22 -284 Z');f(p,'#a2354a');f(S('M-66 -316 Q-50 -388 4 -382 Q62 -384 68 -314 Q30 -356 -10 -352 Q-46 -350 -66 -316 Z'),PEC)})}
const mariposa=(x,y,t,col)=>con(x,y,sin(t*2)*.3,1,()=>{const a=abs(sin(t*13))*.9+.1;g.save();g.scale(a,1);[[-22,-12,22,18],[-16,14,15,13],[22,-12,22,18],[16,14,15,13]].forEach(q=>el(...q,col));g.restore();li([[0,-18],[0,20]],7,'#4a2f45')});
// ============ CÁMARA Y PLANOS
const cam=(cx,cy,z,fn)=>{g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-cx,-cy);fn();g.restore()};
const uys=(t,T,fin)=>T.forEach((a,i)=>{const e=reb(cl((t-a)/.45));if(t>=a)con([205,540,875][i],300-i%2*50+sin(t*4+i)*8,(i-1)*.1,e*(1-en(t,fin-.25,fin)),()=>rot('¡UY!',0,0,128,['#ffd94d','#ff9a3d','#ff7a9c'][i]))});
const brinca=(t,T)=>T.reduce((s,a)=>s+sin(PI*cl((t-a)/.27)),0);
const estrella=(x,y,r,col,a)=>con(x,y,a,r,()=>f(S('M0 -50 L15 -16 L50 -14 L23 9 L32 45 L0 25 L-32 45 L-23 9 L-50 -14 L-15 -16 Z'),col));
const camino=t=>{const u=(t-2.86)/6.09,x=u*1420,fx=mix(640,540,som(u*1.2)),z=t<5.45?mix(1,1.05,en(t,2.9,5.4)):t<7.25?mix(1.42,1.5,en(t,5.4,7.2)):mix(1,1.06,en(t,7.2,8.9));
  cam(z>1.3?fx:540,z>1.3?1190:960,z,()=>{campo(t,x);f(RR(-20,1330,1120,620,0),grad(1330,1900,'#79c561','#5fae4f'));
   for(let k=0;k<30;k++){const q=((k*173-x)%2400+2400)%2400-200;li([[q,1350+rnd(k)*40],[q+sin(t*2+k)*4,1325+rnd(k)*40]],6,'#4f9f43')}
   casa(300-x*.9,1420,'#fff0d2','#ef7a5a',1,()=>mama(t));casa(2170-x,1420,'#ffe4ee','#8d7be0',0);
   g.beginPath();g.moveTo(-20,1480);for(let i=-20;i<=1120;i+=20)g.lineTo(i,1470+12*sin((i+x)*.012));g.lineTo(1120,1720);for(let i=1120;i>=-20;i-=20)g.lineTo(i,1700+14*sin((i+x)*.01));g.closePath();g.fillStyle='#f0d29a';g.fill();
   for(let k=0;k<16;k++){const q=((k*211-x)%2300+2300)%2300-150;el(q,1520+rnd(k)*150,22+rnd(k+9)*16,9,'rgba(190,145,85,.45)')}
   sombra(fx,1640,190);con(fx,1640,0,1.15,()=>farolina({t,and:(t-2.86)*1.55,am:1,mir:t<4.3?[-.7,-.1]:t>5.6&&t<7?[.6,-.7]:[.55,sin(t*1.2)*.2],ceja:.15,cab:sin(t*3.1)*.04,b:t>5.5&&t<7.2?[1.1,.3+.25*sin(t*2)]:[1,0],manoI:t<4.9?[-250,-560+sin(t*9)*30]:null}));
   for(let k=0;k<12;k++){const q=((k*257-x*1.25)%2500+2500)%2500-200;fl(q,1790+rnd(k+3)*90,1.25,['#ff7a9c','#fff','#ffb03b','#b58cf0'][k%4],t,k)}
   if(z<1.3)mariposa(880+sin(t*1.3)*110,540+sin(t*2.3)*50,t,'#ff9d3d');else mariposa(fx+235+sin(t*2.2)*26,800+sin(t*3)*34,t,'#ff9d3d')})};
// el dormitorio con el lobo en la cama; enc: [cx,cy,zoom]; L: opciones del lobo; antes y des: lo que va detrás de la colcha y delante de todo
const dorm=(t,enc,L,col,antes,des)=>cam(...enc,()=>{const ag=sin(t*2.1)*5;cuarto(t);cama(t);antes&&antes();con(215,1090+ag+(L.hunde||0),0,1,()=>lobo({t,...L}));colcha(t,col);if(!L.sinZ)zarpas(t,col-10);pies();des&&des()});
const PL=[
 {a:0,b:2.86,p(t){const k=en(t,0,2.8),s=reb(cl((t-.28)/.75)),dx=t<1.3?0:t<1.95?-1:1;
   dorm(t,[mix(430,400,k),mix(880,930,k),mix(1.16,1.42,k)],{hunde:45,or:[.25+.8*s,.25+.8*reb(cl((t-.4)/.75))],mir:[mix(.1,dx*.9,en(t,1.25,1.4)),.1],ceja:.9},128)}},
 {a:2.86,b:8.95,c:1,p:camino},
 {a:8.95,b:13.36,c:1,p(t){const q=en(t,10.2,13.3),cr=reb(cl((t-10.1)/.8)),uy=brinca(t,[11.32,11.66,11.98]),an=en(t,8.9,9.75),x=mix(1250,822,an);
   dorm(t,[540,mix(965,985,q),mix(1,1.045,q)],{or:[1.05+.62*cr,1.05+.62*reb(cl((t-10.2)/.8))],mir:[.8,-.05],ceja:.4,cab:-.03},40,null,()=>{sombra(x,1735,190);con(x,1735,0,1.06,()=>farolina({t,lado:-1,and:an<1?an*1.6:0,am:1-en(t,9.6,9.75),mir:[.75,-.25],ceja:en(t,9.3,9.6),b:boca(t,9.2,13.25),salto:uy*.5,incl:-.03,cab:-.05*en(t,11.2,11.5)+.04*sin(t*3),
     manoI:t>9.95?[mix(-118,-215,reb(cl((t-9.95)/.5))),mix(-292,-490,reb(cl((t-9.95)/.5)))+sin(t*8)*16]:null}))});uys(t,[11.32,11.66,11.98],13.36)}},
 {a:13.36,b:16.5,p(t){const q=en(t,13.3,16.4);dorm(t,[mix(300,330,q),mix(905,915,q),mix(1.5,1.66,q)],{or:[1.55+.1*sin(t*3),1.55+.1*sin(t*3+1)],mir:[t<14.4?.85:t<15.2?-.3:.5,t>14.4&&t<15.2?-.6:0],ceja:.5+.5*sin(t*2.6),b:boca(t,13.4,16.35),cab:-.05+.05*sin(t*2.2)},30)}},
 // la nariz
 {a:16.5,b:20.55,p(t){const q=en(t,16.5,20.4),uy=brinca(t,[18.32,18.66,18.96]),ac=en(t,16.5,17.3);
   dorm(t,[mix(545,530,q),mix(1030,1020,q),mix(1.03,1.08,q)],{or:[1.35,1.35],mir:[.9,.45],ceja:.3,cab:.03*sin(t*3),nz:1+.75*reb(cl((t-17.35)/.7)),ol:t>17.5&&t<18.2?1:0},40,null,()=>{const x=mix(850,800,ac);sombra(x,1735,190);con(x,1735,0,1.06,()=>farolina({t,lado:-1,mir:[.85,0],ceja:.5+.5*en(t,17.3,17.6),b:boca(t,16.6,20.5),salto:uy*.5,incl:-.07*ac,cab:-.06+.04*sin(t*3),mano:[150,-300+sin(t*2)*6],manoI:t>17.3?[mix(-118,-205,reb(cl((t-17.3)/.5))),mix(-292,-470,reb(cl((t-17.3)/.5)))-uy*50]:null}))});uys(t,[18.32,18.66,18.96],20.55)}},
 {a:20.55,b:23.65,p(t){const q=en(t,20.5,23.6);dorm(t,[mix(370,420,q),mix(925,960,q),1.52],{or:[1.3,1.3+.12*sin(t*5)],mir:[.95,.75],ceja:.6,b:boca(t,20.65,23.5),cab:.07+.05*sin(t*2.6),nz:1.5,ol:(t%1.1)<.45?1:0},30,null,()=>{con(612,1222+sin(t*2)*5,.04,1.4,canasta);
     for(let k=0;k<3;k++){const u=(t*.7+k/3)%1;g.globalAlpha=sin(PI*u)*.75;g.beginPath();for(let i=0;i<=16;i++){const a=i/16*.34+u*.66,x=mix(600,520,a)+k*34,y=mix(1230,1010,a)+sin(a*9-t*4+k*2)*20;i?g.lineTo(x,y):g.moveTo(x,y)}g.lineWidth=10;g.lineCap='round';g.strokeStyle='#fff3c9';g.stroke();g.globalAlpha=1}})}},
 // la cola
 {a:23.65,b:27.95,p(t){const q=en(t,23.7,27.9),sube=reb(cl((t-23.85)/.6)),uy=brinca(t,[25.7,26.04,26.4]);
   dorm(t,[mix(575,585,q),mix(985,1000,q),mix(.97,1.03,q)],{or:[1.1,1.1],mir:[-.9,-.7],ceja:.9,sudor:1,cab:-.06},40,()=>con(555,1330+(1-sube)*480,-.02,1.08,()=>cola(t)),()=>{con(655,1640,0,1.05,canasta);sombra(890,1735,190);con(890,1735,0,1.06,()=>farolina({t,lado:-1,cesta:0,farolMano:1,mir:[.85,-.35],ceja:en(t,23.9,24.2),b:boca(t,23.8,27.85),salto:uy*.5,cab:-.04+.04*sin(t*3),mano:[mix(138,178,en(t,23.7,24.1)),mix(-300,-430,en(t,23.7,24.1))+sin(t*2.6)*8],manoI:t>24.2?[-190,-460+sin(t*8)*18]:null}))});uys(t,[25.7,26.04,26.4],27.95)}},
 {a:27.95,b:30.55,p(t){const q=en(t,28,30.4),baja=en(t,29.75,29.95);dorm(t,[mix(345,355,q),mix(900,915,q),mix(1.5,1.6,q)],{or:[1,1],mir:t<28.75?[-.8,-.5]:t<29.2?[1,-.5]:[0,0],ceja:1,sudor:1,b:boca(t,28,30.35),cab:t<28.75?-.08:.05+.05*sin(t*9)*(1-en(t,29.5,30)),pup:1.06},30,()=>con(560,1270+baja*460,.06,.98,()=>cola(t,1.4)))}},
 // no se queda: corre al huerto
 {a:30.55,b:32.45,p(t){const gi=t>31.45,an=en(t,31.45,32.5),x=mix(830,1400,an*an);dorm(t,[570,985,1.03],{or:[.95,.95],mir:[.9,0],ceja:.8,cab:0},40,null,()=>{sombra(x,1735,190);con(x,1735,0,1.06,()=>farolina({t,lado:gi?1:-1,and:gi?(t-31.45)*2.6:0,am:gi?1.35:0,incl:gi?.1:0,mir:gi?[.8,0]:[.7+.3*sin(t*13),0],cab:gi?0:sin(t*12)*.1,ceja:-.5,luz:1}))})}},
 {a:32.45,b:34.05,c:1,p(t){const u=en(t,32.3,34.2);huerto(t,260+u*60);const x=mix(60,430,u);sombra(x,1720,190);sombra(800,1700,210);con(800,1700,0,1.04,()=>yaya({t,lado:-1,mir:[.8,.1],ceja:en(t,33,33.3),b:[.7,en(t,33,33.3)*.5]}));con(x,1720,0,1.06,()=>farolina({t,and:(t-32.4)*2.7,am:1.4,incl:.1,mir:[.9,0],ceja:.7,b:[1,.55],manoI:[-170,-440]}));for(let k=0;k<4;k++){const d=(t*2.7+k/4)%1;el(x-120-d*110,1700-d*30,26*(1-d)+6,20*(1-d)+4,`rgba(255,250,230,${.8*(1-d)})`)}}},
 {a:34.05,b:36.15,p(t){const q=en(t,34,36.1);cam(mix(560,570,q),mix(1130,1120,q),mix(1.2,1.28,q),()=>{huerto(t,320);sombra(345,1720,190);sombra(790,1700,210);con(345,1720,0,1.06,()=>farolina({t,cesta:0,mir:[.85,-.35],ceja:1,b:[1,.2+.8*abs(sin(t*8.5))],cab:sin(t*6)*.05,salto:abs(sin(t*6))*.12,mano:[150+sin(t*7)*18,-470+cos(t*7)*26],manoI:[-205,-500+sin(t*7)*30]}));
     con(790,1700,0,1.04,()=>yaya({t,lado:-1,incl:-.05,mir:[.8,.55],ceja:en(t,34.5,34.8),b:t>35?[.55,.7]:[1,0],cab:-.05+(t>35.1?.03*sin(t*4):0),mano:t>34.9?[mix(140,64,en(t,34.9,35.2)),mix(-290,-500,en(t,34.9,35.2))]:null}));
     const e=reb(cl((t-34.25)/.5));con(560,730,0,e,()=>{fv(EL(0,0,150,112),'#fff',0,0,170,.1,.08);f(S('M-90 70 L-130 160 L-20 100 Z'),'#fff');g.save();g.clip(EL(0,0,150,112));g.translate(-22,62);g.scale(.42,.42);lobo({t,or:[1,1],gorro:1,mir:[.5,0],mini:1});g.restore()})})}},
 // entra la abuela y el lobo se quita el gorro
 {a:36.15,b:40.4,c:1,p(t){const an=en(t,36.1,37.5),q=en(t,37.6,40.3),kh=en(t,38.1,38.45),k=en(t,38.5,38.85),m=en(t,38.95,39.5),x=mix(1380,770,an),br=kh>0&&m<1;
   dorm(t,[mix(600,560,q),mix(985,975,q),mix(.96,1.04,q)],{sinZ:br,or:[1,1],gorro:m>.02?0:1,quita:k,mir:[.9,-.1],ceja:1,sudor:t<38.4,ca:en(t,39,39.7),cab:.05*en(t,39,39.7),pup:1+.08*en(t,39,39.7)},40,null,()=>{
     if(m>.02)con(mix(213,212,m),mix(1090-20-450,1120,m)-sin(m*PI)*60,mix(.44,-.1,m),.66+.1*m,()=>gorrito(t));if(br){const pata=(x,y)=>con(x,y,0,1,()=>{fv(EL(0,0,54,42),AZ,0,0,58);[-22,0,22].forEach(q=>li([[q,8],[q,30]],6,AZO))});const u=kh*(1-m),hx=mix(330,300,u)+sin(PI*u)*80+k*(1-m)*22,hy=mix(1166,800,u)-k*(1-m)*130;li([[352,1215],[352+u*190,mix(1190,930,u)],[hx,hy]],62,AZ);pata(hx,hy);pata(92,1166)}if(m>=1)zarpas(t,42);
     const xf=mix(1600,1010,en(t,36.3,37.8));sombra(xf,1700,170);con(xf,1700,0,.98,()=>farolina({t,lado:-1,cesta:0,and:t<37.8?(t-36)*1.5:0,am:1-en(t,37.6,37.8),mir:[.8,-.1],ceja:.6,b:t>38.9&&t<39.8?[.6,.6]:[1,0]}));
     sombra(x,1745,210);con(x,1745,0,1.06,()=>yaya({t,lado:-1,and:an<1?(t-36)*1.4:0,am:1-en(t,37.3,37.5),mir:[.8,-.05],ceja:.2,seria:t<39.3,manoI:an>.98?[-104,-318]:null,mano:an>.98?[104,-318]:null,codo:an>.98?80:26}))})}},
 {a:40.4,b:44.3,p(t){const q=en(t,40.4,44.2);dorm(t,[mix(285,300,q),mix(925,945,q),mix(1.45,1.6,q)],{or:[1,1],gorro:0,ca:1,mir:[t<41.6?.1:.7,t<41.6?.7:-.45],ceja:1.5,b:boca(t,40.5,44.1),cab:.1+.03*sin(t*2),pup:1.16},30,null,()=>{con(212,1196+sin(t*2.1)*4,-.06+.03*sin(t*3),.66,()=>gorrito(t));zarpas(t,10)})}},
 // la merienda
 {a:44.3,b:46.9,c:1,p(t){const q=en(t,44.3,46.9),ma=(a)=>[1,.25+.3*abs(sin(t*7+a))];cam(540,mix(1090,1110,q),mix(1.03,1.12,q),()=>{huerto(t,420);con(545,1660,0,1,()=>yaya({t,mir:[sin(t*1.6)*.8,.1],b:[1,.45],ci:.0,cab:sin(t*3)*.03}));con(222,1700,0,.94,()=>farolina({t,cesta:0,mir:[.8,0],b:ma(0),ceja:.3,cab:sin(t*4)*.05,mano:[150,-480+sin(t*5)*12]}));galleta(222+150,1700-.94*(500-sin(t*5)*12),1.1,1);
     con(905,1120,0,-.74,()=>lobo({t,or:[1,1],gorro:0,mir:[.6,.1],ceja:.3,b:[1,.12+.4*abs(sin(t*8))],cab:sin(t*4+1)*.05,mano:[150+sin(t*4)*10,70],mord:1}),.74);
     const p=S('M70 1330 Q540 1290 1010 1330 L1050 1760 Q540 1810 30 1760 Z');fv(p,'#fff',540,1540,560,.1,.12);g.save();g.clip(p);for(let k=0;k<9;k++)f(RR(40+k*124,1280,62,540,0),'rgba(240,100,90,.32)');for(let k=0;k<5;k++)f(RR(0,1330+k*100,1100,50,0),'rgba(240,100,90,.32)');g.restore();fv(EL(540,1330,472,44),'#fff',540,1330,500,.1,.08);
     fv(EL(540,1322,170,30),'#9fd3f2',540,1322,170);[[460,1300],[520,1292],[585,1296],[630,1304],[490,1270],[555,1264],[522,1240]].forEach(q=>galleta(q[0],q[1],1.05));[[250,1340],[770,1346],[690,1362]].forEach(q=>{fv(RR(q[0]-30,q[1]-92,60,96,10),'rgba(215,238,250,.85)',q[0],q[1]-40,60);f(RR(q[0]-26,q[1]-68,52,68,8),'#fff')});
     for(let k=0;k<5;k++){const u=(t*.45+k/5)%1;con(200+k*170+sin(t*2+k)*20,980-u*420,sin(t+k)*.2,.35+.2*(k%2),()=>{g.globalAlpha=sin(PI*u);f(S('M0 48 C-90 -10 -50 -72 0 -28 C50 -72 90 -10 0 48 Z'),'#ff7a8a');g.globalAlpha=1})}})}},
 // la lección
 {a:46.9,b:51.85,p(t){const q=en(t,47,51.8),ab=en(t,49.35,49.8);cam(mix(540,560,q),mix(1080,1090,q),mix(1.12,1.24,q),()=>{huerto(t,500);const xf=mix(330,420,ab);sombra(xf,1720,190);sombra(775,1700,210);
     con(775,1700,0,1.04,()=>yaya({t,lado:-1,mir:[.8,.5],ceja:.4*ab,cab:-.04+.04*sin(t*4)*ab,b:[1,0],incl:-.04*ab}));
     con(xf,1720,0,1.06,()=>farolina({t,cesta:0,mir:[.8*(ab>.5?1:sin(t*1.3)),ab>.5?-.5:-.4],ceja:1-ab*.6,b:ab>.5?[1,.15+.7*abs(sin(t*8))*(1-en(t,51.2,51.5))]:[.5,0],mano:[mix(40,170,ab),mix(-440,-380,ab)],manoI:null,cab:ab>.5?.05:.08*sin(t*2)}));
     if(ab>.02){li([[775-96*1.04,1700-450*1.04],[640,1290],[mix(700,xf+120,ab),mix(1400,1275,ab)]],60,LIO);el(mix(700,xf+120,ab),mix(1400,1275,ab),31,31,PI_)}
     const e=reb(cl((t-47.2)/.5)),e2=en(t,49.5,49.9);con(400,780,0,e,()=>{fv(EL(0,0,170,125),'#fff',0,0,190,.1,.08);el(10,150,26,20,'#fff');el(0,190,14,11,'#fff');if(e2<.5)con(0,8,sin(t*5)*.08,1-e2*2,()=>{rot('¿?',0,0,140,'#ff9a3d')});else con(0,6,0,(e2-.5)*2*(1+.07*sin(t*7)),()=>fv(S('M0 74 C-134 -14 -76 -108 0 -42 C76 -108 134 -14 0 74 Z'),'#ef5f6b',0,0,110))})})}},
 // le pregunta al niño
 {a:51.85,b:99,c:1,p(t){const q=en(t,51.9,56);cam(540,mix(1130,1085,q),mix(1.5,1.38,q),()=>{huerto(t,560);con(530,1760,0,1.12,()=>farolina({t,cesta:0,farolMano:1,mir:[0,0],ceja:.7,b:t<54.4?[1,0]:[1.1,.5*en(t,54.6,54.9)],cab:.08*sin(t*1.9),mano:[mix(138,262,reb(cl((t-51.9)/.7))),mix(-300,-545,reb(cl((t-51.9)/.7)))+sin(t*2.4)*8],manoI:[-262,-520+sin(t*(t>54.5?10:3))*34]}))});
   if(t>54.75){for(let k=0;k<16;k++){const u=cl((t-54.75-rnd(k)*.35)/1.5),a=k*.3927;if(u>0)estrella(540+cos(a)*560*som(u),430+sin(a)*360*som(u),(1.1+.8*rnd(k+5))*sin(PI*min(1,u*.9+.1)),['#ffd94d','#ff7a9c','#7ecbf5','#9be08a'][k%4],u*4+k)}con(540,430,-.04+sin(t*3)*.03,reb(cl((t-54.75)/.6)),()=>rot('¡FIN!',0,0,250,'#ffd94d'))}}}];
const zarpas=(t,y)=>{for(const x of[92,330])con(x,1196-y+sin(t*2.1+x)*3,0,1,()=>{fv(EL(0,0,54,42),AZ,0,0,58);[-22,0,22].forEach(q=>li([[q,8],[q,30]],6,AZO))})};
const rot=(s,x,y,z,col)=>{g.font=`${z}px Titan`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=z*.24;g.strokeStyle='#3b1d5a';g.strokeText(s,x,y+z*.05);g.lineWidth=z*.14;g.strokeStyle='#fff';g.strokeText(s,x,y);g.fillStyle=col;g.fillText(s,x,y)};
const sub=t=>{const q=SUB.find(s=>t>=s[0]&&t<s[1]);if(q){g.font='64px Titan';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';q[2].split('|').forEach((l,i,a)=>{const y=1800-(a.length-1-i)*74;g.lineWidth=18;g.strokeStyle='#3b1d5a';g.strokeText(l,540,y);g.fillStyle='#fff';g.fillText(l,540,y)})}};
window.dibuja=t=>{g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);let i=PL.findIndex(p=>t<p.b);if(i<0)i=PL.length-1;const p=PL[i];p.p(t);
  if(i&&p.c&&t-p.a<.45){ // cortinilla redonda entre sitios
    const r=som((t-p.a)/.45)*1350;if(r<1340){g.save();const k=new Path2D();k.rect(0,0,W,H);k.moveTo(540+r,960);k.arc(540,960,r,0,7,true);g.clip(k,'evenodd');PL[i-1].p(t);g.restore();g.beginPath();g.arc(540,960,r,0,7);g.lineWidth=26;g.strokeStyle='#fff';g.stroke()}}
  sub(t)};
