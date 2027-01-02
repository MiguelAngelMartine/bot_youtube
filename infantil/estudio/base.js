// BIBLIOTECA DEL CANAL INFANTIL: personajes, decorados y herramientas. Única para todos los cuentos: una ficha aprobada no se toca sin permiso del usuario.
const c=document.getElementById('c'),g=c.getContext('2d'),W=1920,H=1080,{sin,cos,PI,abs,min,max,exp}=Math;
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
const pest=(t,s=0)=>{for(let k=0;k<62;k++){const q=.9+k*2.7+rnd(k+s)*1.5,d=t-q;if(d>=0&&d<.17)return 1-abs(d/.085-1)}return 0};
function ojo(x,y,rx,ry,iris,mx,my,cierra,piel){
  const o=EL(x,y,rx,ry);f(o,'#fff');g.save();g.clip(o);const a=x+mx*rx*.45,b=y+my*ry*.4;el(a,b,rx*.62,rx*.66,iris);el(a,b,rx*.36,rx*.4,'#1d1230');el(a-rx*.2,b-rx*.25,rx*.17,rx*.17,'#fff');el(a+rx*.18,b+rx*.2,rx*.08,rx*.08,'rgba(255,255,255,.8)');
  f(RR(x-rx*1.3,y-ry*1.3,rx*2.6,ry*(.3+2.4*cierra),0),piel);g.restore();if(cierra>.5)li([[x-rx,y+ry*.25],[x,y+ry*.75],[x+rx,y+ry*.25]],6,'#5a2f22')}
const canasta=()=>{li([[-62,62],[0,-62],[62,62]],11,'#a8692f');for(let k=0;k<5;k++)con(-50+k*25,40-(k%2)*14,k*.7,1,()=>estrellita(.72));const p=S('M-82 54 L82 54 L64 128 Q0 142 -64 128 Z');fv(p,'#c98743',0,90,90);g.save();g.clip(p);for(let k=-4;k<5;k++)li([[k*22,50],[k*18,140]],4,'rgba(110,60,20,.35)');li([[-90,80],[90,80]],4,'rgba(110,60,20,.35)');li([[-90,106],[90,106]],4,'rgba(110,60,20,.35)');g.restore();f(RR(-88,46,176,17,8),'#dba35c');};
const farol=(t,q=.55)=>{const k=g.createRadialGradient(0,66,8,0,66,190);k.addColorStop(0,`rgba(255,214,110,${q+.1*sin(t*5)})`);k.addColorStop(1,'rgba(255,200,90,0)');g.fillStyle=k;g.fillRect(-200,-130,400,400);f(RR(-20,22,40,12,5),'#7a4a2b');fv(EL(0,66,42,37),'#ffe08a',0,66,50,.5,.12);for(const k of[-1,0,1])li([[k*20,38-abs(k)*-2],[k*34,66],[k*20,96]],3,'rgba(214,140,40,.6)');f(RR(-16,98,32,10,5),'#7a4a2b')};
const galleta=(x,y,e,m=0)=>con(x,y,0,e,()=>{g.save();if(m){const k=new Path2D();k.rect(-60,-60,120,120);k.arc(-26,-14,15,0,7,true);k.arc(-30,8,13,0,7,true);g.clip(k,'evenodd')}estrellita(.8);g.restore()});
//@@EMO
// ============ FAROLINA (pies en 0,0; unos 760 de alto)
const PI_='#ffd8b5',NAR='#f58220',NAO='#d9650f',PEL='#8d4a26',PEC='#a85d32';
function farolina(o){const{t,and=0,mir=[0,0],b=[1,0],ceja=0,mano=null,cesta=1,lado=1,salto=0,luz=1,incl=0}=o,F=and*2*PI,am=o.am??(and?1:0),E=EM(o,'farolina');performance_t=t;
  const bota=(x,fa,pie=0)=>{const a=sin(fa)*.5*am-pie*.13,l=max(0,cos(fa))*26*am+pie*13;con(x,-215,a,1,()=>{li([[0,0],[0,120-l]],44,'#f0d3b2');con(0,110-l,-a*.5,1,()=>{const p=S('M-34 0 Q-34 -14 -20 -14 L20 -14 Q34 -14 34 0 L36 62 Q82 62 84 92 Q84 106 70 106 L-26 106 Q-38 106 -37 92 Z');fv(p,'#4c9a4b',10,40,80);f(RR(-38,-18,76,22,11),'#63b55f')})})};
  g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*14*am-salto*70);const sq=1+(salto?-.0:0);g.rotate(incl+sin(F)*.018*am);epos(E,t);
  const v=sin(F*1+.8)*16*am+sin(t*1.7)*5;
  // capa por detrás
  const atr=S(`M-70 -470 C-150 -400 -190 -280 ${-205-v} -165 Q-100 -135 0 -150 Q100 -135 ${190-v} -165 C180 -280 140 -400 70 -470 Z`);fv(atr,NAO,0,-300,230);
  bota(34,F+PI,o.pie);bota(-34,F);
  fv(S(`M-82 -345 L82 -345 L${116-v*.3} -192 Q0 -168 ${-116-v*.3} -192 Z`),'#8b5e43',0,-260,130);for(const q of[-54,-18,18,54])pliegue([[q*.9,-330],[q*1.15,-260],[q*1.3-v*.2,-192]],'rgba(60,30,15,.2)',6);costura([[-104-v*.3,-204],[0,-190],[104-v*.3,-204]],'rgba(255,230,190,.5)');
  fv(RR(-84,-475,168,150,50),'#fff3dc',0,-400,120);for(let k=0;k<4;k++)li([[-70,-440+k*26],[0,-432+k*26],[70,-440+k*26]],3,'rgba(190,150,100,.28)');
  f(RR(-88,-356,176,26,10),'#5c3a28');f(RR(-16,-361,32,36,7),'#e9bb55');
  // farolillo del cinturón
  if(!o.farolMano)con(74,-338,sin(F+.5)*.25*am+sin(t*2)*.06,1,()=>{li([[0,0],[0,26]],5,'#5c3a28');if(luz){const q=g.createRadialGradient(0,66,8,0,66,150);q.addColorStop(0,`rgba(255,214,110,${.55+.1*sin(t*5)})`);q.addColorStop(1,'rgba(255,200,90,0)');g.fillStyle=q;g.fillRect(-160,-90,320,320)}f(RR(-20,22,40,12,5),'#7a4a2b');fv(EL(0,66,42,37),'#ffe08a',0,66,50,.5,.12);li([[-20,38],[-32,66],[-20,94]],3,'rgba(214,140,40,.6)');li([[0,32],[0,100]],3,'rgba(214,140,40,.6)');li([[20,38],[32,66],[20,94]],3,'rgba(214,140,40,.6)');f(RR(-16,98,32,10,5),'#7a4a2b')});
  // brazo de atrás (se mueve al andar) o el que señala
  const B=(s,m,w=46)=>{const a=[s*80,-430],R_=o.recto?0:1,e=[(a[0]+m[0])/2+s*26*R_,(a[1]+m[1])/2+24*R_];li([a,e,m],w,'#f4e2c4');el(m[0],m[1],27,27,PI_)};
  const bI=[-118+sin(F)*40*am,-292-abs(sin(F))*12*am],bD=[138-sin(F)*16*am,-300],libre=!cesta&&!o.farolMano&&!mano,mI=o.manoI||(E.man&&emano(E.man[0],bI))||bI,eD=libre&&E.man?emano(E.man[1],bD):null,enc=m=>E.on&&m[1]<-440;if(!enc(mI))B(-1,mI);
  // capa por delante
  const del=s=>{fv(S(s<0?`M-20 -478 C-120 -470 -150 -380 ${-196-v} -175 Q-150 -150 ${-112-v} -172 C-96 -300 -70 -400 -14 -452 Z`:`M20 -478 C120 -470 140 -380 ${180-v} -175 Q140 -150 ${108-v} -172 C96 -300 70 -400 14 -452 Z`),NAR,s*110,-320,170);pliegue([[s*62,-430],[s*112,-330],[s*(128-v*s*.5),-196]],'rgba(170,70,0,.2)');pliegue([[s*84,-438],[s*142,-330],[s*(166-v*s*.5),-200]],'rgba(255,225,170,.28)',7);costura([[s*(190-v*s),-196],[s*(150-v*s),-178],[s*(116-v*s),-190]],'rgba(255,236,200,.85)')};del(-1);if(!mano&&!(eD&&eD[1]<-340))del(1);else fv(S('M20 -478 C120 -470 150 -400 160 -330 Q130 -330 104 -350 C80 -400 50 -430 14 -452 Z'),NAR,90,-400,120);
  const M=mano||eD||bD;if(o.brazos2){for(const[s,m]of[[-1,mI],[1,M]]){li([[s*80,-430],[(s*80+m[0])/2+s*(o.codo??26),(-430+m[1])/2+(o.codoY??44)],m],56,'#cfae7c');el(m[0],m[1],31,31,'#e0a878');g.lineWidth=46;li([[s*80,-430],[(s*80+m[0])/2+s*(o.codo??26),(-430+m[1])/2+(o.codoY??44)],m],46,'#fff6e2');el(m[0],m[1],27,27,PI_)}}else if(!o.visera&&!o.cara&&(!enc(M)||mano))B(1,M);
  if(o.farolMano)con(M[0],M[1],sin(t*2.4)*.08,1.15,()=>{li([[0,0],[0,26]],6,'#5c3a28');farol(t,.75);el(0,-2,25,25,PI_)});
  else if(cesta)con(M[0],M[1],sin(F+1)*.1*am,1,()=>{canasta();el(0,-4,27,27,PI_)});
  // capucha caída y lazo
  fv(S('M-112 -470 Q0 -540 112 -470 Q86 -416 0 -418 Q-86 -416 -112 -470 Z'),NAO,0,-470,110);el(-15,-432,11,11,'#e9bb55');el(15,-432,11,11,'#e9bb55');
  // cabeza
  con(0,-470+E.enc*12+(o.cabY||0),(o.cab||0)+E.cab+sin(t*1.3)*.015,1,()=>{const hy=-132,bo=sin(F*2)*5*am;
    const R=(x,y,r,k)=>{el(x,y+bo*(k%3-1)*.6,r,r,k%2?PEL:PEC);g.beginPath();g.arc(x,y+bo*(k%3-1)*.6,r*.55,.6,3.6);g.lineWidth=6;g.strokeStyle='rgba(70,28,10,.28)';g.stroke();g.beginPath();g.arc(x-r*.06,y+bo*(k%3-1)*.6-r*.05,r*.7,3.7,4.9);g.lineWidth=5;g.strokeStyle='rgba(255,205,150,.38)';g.stroke()};
    for(let k=0;k<15;k++){const a=PI*.82+k*PI*1.36/14;R(cos(a)*150,hy+6+sin(a)*146,54,k)}R(-158,hy+72,50,1);R(158,hy+72,50,0);R(-132,hy+118,42,0);R(132,hy+118,42,1);
    el(-134,hy+26,26,30,'#f7c49c');el(134,hy+26,26,30,'#f7c49c');
    const ca=S(`M-136 ${hy-20} C-136 ${hy-170} 136 ${hy-170} 136 ${hy-20} C138 ${hy+92} 72 ${hy+136} 0 ${hy+136} C-72 ${hy+136} -138 ${hy+92} -136 ${hy-20} Z`);fv(ca,PI_,0,hy,165,.25,.12);
    const dx=mir[0]*16,dy=mir[1]*8,CEJ=[];for(const q of[-1,1])el(q*88+dx,hy+62+dy,31+E.rub*10,21+E.rub*7,`rgba(255,110,90,${.38+E.rub*.3})`);
    [].forEach(q=>el(q[0]+dx,hy+q[1]+dy,4,4,'#d98b5f'));
    const ci=pest(t,1);for(const q of[-1,1])ojoE(q*56+dx,hy+4+dy,33,41*(1+ceja*.12),'#8a5226',mir[0],mir[1],ci,'#fbcda6',E,q);
    for(const q of[-1,1]){const e=ecej(E,q);CEJ.push([[q*86+dx,hy-50+dy-ceja*6+e[0]*.55],[q*60+dx,hy-76+dy-ceja*22+e[1]*.6],[q*30+dx,hy-62+dy-ceja*20+e[2]*.6]])}
    el(dx*1.3,hy+40+dy,15,11,'#f4b58c');
    const[bw,bh]=b,bx=dx*1.1,by=hy+78+dy;if(bocaE(bx,by-4,o,E,1))0;else if(bh>.08){const w=40*bw,h=10+46*bh,p=S(`M${bx-w} ${by-6} Q${bx} ${by-14} ${bx+w} ${by-6} Q${bx+w*.95} ${by+h} ${bx} ${by+h} Q${bx-w*.95} ${by+h} ${bx-w} ${by-6} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h,w*.75,h*.42,'#ff8d8d');if(bw>.8)f(RR(bx-w*.7,by-14,w*1.4,15,5),'#fff');g.restore()}else li([[bx-36,by],[bx,by+24],[bx+36,by]],8,'#a2452f');
    for(let k=0;k<7;k++){const a=-PI*.9+k*PI*.8/6;R(cos(a)*104,hy-24+sin(a)*104,k===3?40:46,k+1)}R(-60,hy-96,36,0);R(66,hy-98,36,1);R(6,hy-108,34,0);for(const q of CEJ)li(q,E.on?14:11,'#7a3d1e');gota(-118,hy-70,t,E.sud)});if(enc(mI))B(-1,mI);if(o.visera){const k=o.visera,e=[mix(150,262,k),mix(-350,-580,k)],m=[mix(138,92,k),mix(-300,-704,k)];li([[80,-430],e,m],56,'#cfae7c');li([[80,-430],e,m],46,'#fff6e2');con(m[0],m[1],-.06*k,1,()=>{f(EL(-30*k,0,31+41*k,31-3*k),'#e0a878');f(EL(-30*k,0,27+41*k,27-3*k),PI_)})}else if(o.cara||enc(M)&&!mano){if(o.dedo&&o.dedoV){const q=[[M[0]-6,M[1]-8],[M[0]+o.dedoV[0]*o.dedo,M[1]+o.dedoV[1]*o.dedo]];B(1,M);el(M[0],M[1],32,32,'#d99a68');li(q,37,'#d99a68');el(M[0],M[1],27,27,PI_);li(q,27,PI_)}else if(o.dedo)li([[M[0]-6,M[1]-8],[M[0]+(o.dedoV||[-22,-52])[0]*o.dedo,M[1]+(o.dedoV||[-22,-52])[1]*o.dedo]],25,PI_);if(!(o.dedo&&o.dedoV))B(1,M)}
  g.restore()}
// ============ MIGAS, EL LOBO (centro del cuello en 0,0; mira a la derecha)
const gorrito=t=>{const d=sin(t*2)*10;fv(S(`M-92 16 C-84 -80 -30 -136 50 -126 C130 -116 ${166+d} -50 ${176+d} 20 C130 -10 104 -14 88 16 Z`),'#c49be6',20,-50,140);el(178+d,34,25,25,'#f3e6ff');fv(RR(-106,0,208,42,21),'#e3cbf7',0,20,120,.2,.1)};
const AZ='#6d8fbf',AZO='#4f6f9f',CRE='#fbeed6';
function lobo(o){const{t,or=[1,1],mir=[.4,0],b=[1,0],cab=0,ceja=0,ol=0,gorro=1,quita=0,nz=1,pup=1}=o,E=EM(o,'migas');E.baj=0;const ca=max(o.ca||0,E.orj);performance_t=t;
  fv(S('M-130 40 C-150 200 -170 330 -160 460 L170 460 C170 320 140 180 120 40 Z'),AZ,0,230,240);pelitos(S('M-130 40 C-150 200 -170 330 -160 460 L170 460 C170 320 140 180 120 40 Z'),[[-112,200],[-128,290],[-108,372],[-132,420],[142,230],[146,320],[132,400],[126,160],[-98,128]],'rgba(45,75,125,.33)');f(EL(0,26,116,76),AZO);{const T=o.tripa||0;if(T>0)fv(EL(10,270,170+T*26,190),AZ,0,250,230);fv(EL(20,284,104+T*52,172+T*14),CRE,20,280,170,.2,.1)}pelitos(EL(20,284,104,172),[[-30,190],[40,176],[72,250],[-46,280],[14,300],[60,350],[-20,380],[30,410]],'rgba(190,160,115,.4)',13,4);
  con(0,-20+E.enc*26,cab+E.cab+sin(t*1.5)*.02,1,()=>{
    const ore=(x,r,k,z)=>con(x,-205,r+sin(t*9+z)*.02*(k>1.05?1:0)+((t+z)%2.3<.16?.12*sin((t+z)%2.3/.16*PI):0),1,()=>{fv(S(`M-52 34 C-54 ${-60*k} -28 ${-150*k} -4 ${-205*k} Q4 ${-214*k} 10 ${-203*k} C34 ${-140*k} 60 ${-60*k} 54 34 Z`),AZ,0,-80*k,130*k);f(S(`M-28 28 C-28 ${-50*k} -14 ${-112*k} 0 ${-158*k} C18 ${-112*k} 32 ${-50*k} 30 28 Z`),'#f3b2b4')});
    ore(-88-ca*34,-.2-ca*1.45,or[0]*E.ort,0);ore(74+ca*34,.16+ca*1.45,or[1]*E.ort,.3);
    const q=S('M-168 -96 C-172 -236 -84 -268 0 -268 C96 -268 168 -226 166 -110 C164 -10 110 44 0 46 C-60 46 -96 34 -122 12 L-196 24 L-158 -22 L-208 -34 L-164 -62 Z');fv(q,AZ,-10,-110,210);pelitos(q,[[-4,-244],[-34,-232],[28,-234],[-136,-140],[-140,-92],[-124,-46],[126,-176]],'rgba(45,75,125,.35)');
    // gorro de dormir
    if(gorro>0)con(-2,-258-quita*190,-.06+sin(t*1.5+1)*.02+quita*.5,.66,()=>gorrito(t));
    // morro largo
    const habla=o.b!==undefined,bw=b[0],bh=E.on?(habla?max(b[1],b[1]>0?E.ab*.3:0):E.ab*(E.O>.5?1.05:1.25)):b[1],ab=bh*48,sn=ol*9*sin(t*34)+(o.nx||0);
    if(E.O>.5&&!habla){fv(EL(128,14,50,52),'#f0dcbb',128,14,56,.1,.12);const p=EL(130,16,34,38);f(p,'#7c2036');g.save();g.clip(p);el(130,46,26,18,'#ff8d8d');g.restore()}else if(bh>.06){const p=S(`M4 -18 L196 -46 Q206 ${ab*.5} 170 ${ab-4} Q90 ${ab+34} 14 ${ab*.6+8} Z`);f(p,'#7c2036');g.save();g.clip(p);el(100,ab+6,66,20,'#ff8d8d');g.restore();f(S(`M-6 -12 Q34 ${ab+14} 176 ${ab-16} Q198 ${ab+2} 168 ${ab+18} Q40 ${ab+62} -28 4 Z`),'#f0dcbb')}
    const m=S(`M-58 -104 C-10 -150 60 -138 120 -122 C190 -104 ${252+sn} -92 ${262+sn} -60 C${266+sn} -26 210 -24 150 -14 C80 0 -4 12 -44 -14 C-84 -40 -84 -78 -58 -104 Z`);fv(m,CRE,70,-70,190,.3,.14);
    if(o.sopla>.05){}else if(bh<=.06){if(E.on&&E.onda>.5){g.beginPath();for(let i=0;i<=22;i++){const x=12+i*9.5,y=-6-i*1.1+sin(i*1.2+t*16)*6;i?g.lineTo(x,y):g.moveTo(x,y)}g.lineWidth=8;g.lineCap='round';g.strokeStyle='#8c5a4a';g.stroke()}else if(E.on&&E.cu<0)li([[4,6],[104,-44],[218,-34]],8,'#8c5a4a');else{g.lineWidth=8;g.lineCap='round';g.strokeStyle='#8c5a4a';g.stroke(S('M-36 -34 C-30 2 30 8 90 2 C140 -3 190 -16 226 -34'))}}else if(!(E.on&&(E.O>.5||E.cu<0)))li([[4,-16],[-22,-14],[-34,-40]],8,'#8c5a4a');if(!(E.on&&E.cu<0)&&!(o.sopla>.05))f(S('M164 -19 Q172 2 182 -23 Z'),'#fff');if(o.sopla>.05){const q=o.sopla;el(232,-26,25*q+7,23*q+8,'#8c5a4a');el(235,-26,15*q+2,14*q+2,'#7c2036')}if(o.hincha>.02){const q=min(1.2,o.hincha);f(EL(22,-46,70+44*q,46+46*q),CRE);el(16,-44,40+22*q,26+18*q,'rgba(255,120,120,.5)');li([[92+40*q,-88-14*q],[108+44*q,-46],[92+38*q,-6+14*q]],6,'rgba(150,105,80,.55)')}
    o.den&&dient(o.den);con(252+sn,-98+(o.ny||0),0,nz,()=>{fv(EL(0,0,44,35),'#221a33',0,0,46,.1,0);el(-14,-14,13,8,'rgba(255,255,255,.75)',-.4)});
    g.save();g.clip(m);if(!(o.hincha>.02))el(-22,-62,34+E.rub*12,22+E.rub*8,`rgba(255,120,120,${.42+E.rub*.3})`);g.restore();
    const ci=max(o.fijo?0:pest(t,5),o.ci||0);ojoE(-52,-160,37*pup,44*pup,'#e9a11f',o.biz?mix(mir[0],1,o.biz):mir[0],o.biz?mix(mir[1],.55,o.biz):mir[1],ci,AZO,E,-1);ojoE(44,-166,37*pup,44*pup,'#e9a11f',o.biz?mix(mir[0],-.75,o.biz):mir[0],o.biz?mix(mir[1],.6,o.biz):mir[1],o.gui??ci,AZO,E,1);
    const eI=ecej(E,-1),eD=ecej(E,1);li([[-98,-206+eI[0]*.8],[-64,-232-ceja*14+eI[1]*.7],[-22,-222-ceja*22+eI[2]*.8]],16+E.on*4,'#35507c');li([[14,-226-ceja*22+eD[2]*.8],[56,-238-ceja*14+eD[1]*.7],[92,-212+eD[0]*.8]],16+E.on*4,'#35507c');gota(-140,-170,t,E.sud);if(o.sudor){const k=(t*.9)%1;con(-122,-190+k*70,.2,1,()=>f(S('M0 -26 C16 0 18 20 0 22 C-18 20 -16 0 0 -26 Z'),`rgba(120,200,245,${1-k*.7})`))}});
  // bufanda
  fv(S('M-142 18 Q0 92 138 14 Q158 62 132 92 Q0 150 -138 96 Q-162 60 -142 18 Z'),'#3f9f58',0,60,160);g.save();g.clip(S('M-142 18 Q0 92 138 14 Q158 62 132 92 Q0 150 -138 96 Q-162 60 -142 18 Z'));for(let k=-3;k<4;k++)li([[k*46-10,0],[k*42+8,150]],15,'#8fd48f');g.restore();
  if(o.mano){li([[-96,150],[-40,250],o.mano],66,AZ);fv(EL(o.mano[0],o.mano[1],44,38),AZ,o.mano[0],o.mano[1],50);galleta(o.mano[0]+26,o.mano[1]-26,1.35,o.mord)}}
const cola=(t,v=1)=>con(0,0,sin(t*4.2)*.16*v,1,()=>{const d=sin(t*4.2-.9)*34*v,p=S(`M-38 20 C-130 -110 ${-150+d} -300 ${-40+d} -430 Q${0+d} -476 ${44+d} -426 C${140+d} -290 110 -110 44 20 Z`);fv(p,AZ,0,-210,240);g.save();g.clip(p);f(S(`M-200 -300 L${-96+d} -268 L${-62+d} -310 L${-20+d} -262 L${26+d} -312 L${66+d} -264 L${110+d} -306 L240 -290 L240 -520 L-200 -520 Z`),AZO);g.restore()});
// ============ LA ABUELA (pies en 0,0)
const LI='#b98bdc',LIO='#a374ca';
function yaya(o){const{t,and=0,mir=[0,0],b=[1,0],ceja=0,lado=1,incl=0}=o,F=and*2*PI,am=o.am??(and?1:0),E=EM(o);performance_t=t;g.save();g.scale(lado,1);g.translate(0,-abs(sin(F))*12*am);g.rotate(incl+sin(F)*.02*am);epos(E,t);
  for(const[x,q]of[[36,F+PI],[-36,F]])con(x,-150,sin(q)*.4*am,1,()=>{li([[0,0],[0,70]],46,'#ffd8b5');const p=S('M-38 48 L38 48 L40 108 Q88 108 90 138 Q90 152 74 152 L-30 152 Q-42 152 -41 138 Z');fv(p,'#f0bd35',10,100,80);f(RR(-43,36,86,24,12),'#ffd45e')});
  const A=(s,m,k=26)=>{const a=[s*92,-452],e=[(a[0]+m[0])/2+s*k,(a[1]+m[1])/2+26];li([a,e,m],58,LIO);el(m[0],m[1],30,30,PI_)};
  if(o.manoI)A(-1,o.manoI,o.codo);
  fv(S('M-96 -478 Q0 -520 96 -478 C124 -400 150 -260 168 -128 Q0 -92 -168 -128 C-150 -260 -124 -400 -96 -478 Z'),LI,0,-300,230);fv(S('M-70 -330 L70 -330 C96 -260 108 -200 112 -140 Q0 -116 -112 -140 C-108 -200 -96 -260 -70 -330 Z'),'#fff6e6',0,-230,140,.1,.1);f(RR(-98,-346,196,24,10),'#f3e4c8');f(RR(-44,-250,88,64,16),'#f7e8cf');el(0,-216,13,12,'#ef6a5b');
  fv(S('M-70 -486 Q0 -526 70 -486 Q50 -440 0 -452 Q-50 -440 -70 -486 Z'),'#fff',0,-480,70);
  if(!o.manoI)A(-1,[-140+sin(F)*30*am,-290]);A(1,o.mano||[140-sin(F)*30*am,-290],o.codo);
  con(0,-486,(o.cab||0)+E.cab+sin(t*1.2)*.015,1,()=>{const hy=-118,dx=mir[0]*14,dy=mir[1]*8,bl='#f7f4ff';
    fv(EL(0,hy-172,62,58),bl,0,hy-172,66,.3,.16);[[-96,-70,62],[96,-70,62],[-124,-10,46],[124,-10,46],[0,-110,84],[-54,-104,66],[54,-104,66]].forEach(q=>fv(EL(q[0],hy+q[1],q[2],q[2]),bl,q[0],hy+q[1],q[2]*1.1,.3,.13));
    el(-122,hy+22,23,27,'#f7c49c');el(122,hy+22,23,27,'#f7c49c');fv(S(`M-122 ${hy-10} C-122 ${hy-140} 122 ${hy-140} 122 ${hy-10} C124 ${hy+84} 66 ${hy+122} 0 ${hy+122} C-66 ${hy+122} -124 ${hy+84} -122 ${hy-10} Z`),PI_,0,hy,150,.25,.12);
    el(-80+dx,hy+56+dy,29,20,'rgba(255,120,100,.4)');el(80+dx,hy+56+dy,29,20,'rgba(255,120,100,.4)');const ci=max(pest(t,9),o.ci||0);
    for(const q of[-1,1]){ojoE(q*50+dx,hy+4+dy,24,30,'#8a5226',mir[0],mir[1],ci,'#fbcda6',E,q);const e=ecej(E,q);g.beginPath();g.ellipse(q*50+dx,hy+6+dy,44,42,0,0,7);g.lineWidth=5;g.strokeStyle='#d39a3a';g.stroke();li([[q*78+dx,hy-52+dy-ceja*4+e[0]*.45],[q*52+dx,hy-68+dy-ceja*16+e[1]*.45],[q*28+dx,hy-56+dy-ceja*14+e[2]*.5]],12,'#fff');li([[q*104+dx*.5,hy+4],[q*114+dx*.5,hy-4]],4,'rgba(200,130,90,.6)')}
    li([[-8+dx,hy+2+dy],[dx,hy-4+dy],[8+dx,hy+2+dy]],7,'#d39a3a');el(dx*1.3,hy+36+dy,17,13,'#f4b58c');
    const[bw,bh]=b,by=hy+70+dy,bx=dx*1.1;if(bocaE(bx,by-4,o,E,.85))0;else if(bh>.08){const w=34*bw,h=8+34*bh,p=S(`M${bx-w} ${by-5} Q${bx} ${by-11} ${bx+w} ${by-5} Q${bx+w} ${by+h} ${bx} ${by+h} Q${bx-w} ${by+h} ${bx-w} ${by-5} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+h,w*.7,h*.4,'#ff8d8d');g.restore()}else li([[bx-32,by],[bx,by+(o.seria?6:22)],[bx+32,by]],7,'#a2452f');
    fv(S(`M-126 ${hy-4} C-132 ${hy-130} -60 ${hy-156} 0 ${hy-152} C60 ${hy-156} 132 ${hy-130} 126 ${hy-4} C104 ${hy-70} 60 ${hy-96} 4 ${hy-98} C-56 ${hy-98} -104 ${hy-70} -126 ${hy-4} Z`),bl,0,hy-90,130,.3,.1)});g.restore()}
const calab=(x,y,e)=>con(x,y,0,e,()=>{li([[0,-60],[8,-86]],13,'#5b8f3c');[[-44,46],[44,46],[0,58]].forEach(q=>fv(EL(q[0],0,q[1],56),'#f58a2c',q[0],0,58,.25,.16))});
const tomat=(x,y,e,t,s)=>con(x,y,sin(t*1.2+s)*.025,e,()=>{li([[0,10],[0,-250]],9,'#a5744a');[[-40,-60,46],[40,-70,48],[-34,-130,44],[38,-150,44],[0,-210,46]].forEach((q,i)=>fv(EL(...q,q[2]*.85),i%2?'#5aa950':'#6cba5e',q[0],q[1],q[2],.15,.12));[[-46,-50],[34,-62],[-20,-120],[44,-140],[4,-196]].forEach(q=>{el(q[0],q[1],18,17,'#f2533f');el(q[0]-5,q[1]-6,5,4,'rgba(255,255,255,.6)')})});
function huerto(t,x=260){campo(t,x);f(RR(-1400,1290,4600,700,0),grad(1290,1900,'#79c561','#5fae4f'));f(RR(-1400,1850,4600,600,0),'#5fae4f');casa(190,1330,'#ffe4ee','#8d7be0',0);
  for(let k=-12;k<27;k++){const q=k*118;fv(S(`M${q} 1400 L${q} 1236 L${q+26} 1206 L${q+52} 1236 L${q+52} 1400 Z`),'#fff4dd',q+26,1300,110,.1,.1)}f(RR(-1400,1272,4600,24,8),'#f3e2bd');f(RR(-1400,1344,4600,24,8),'#f3e2bd');
  for(const[a,b,e]of[[-560,1440,1.05],[-330,1410,.9],[1290,1410,.95],[1520,1445,1.1],[1740,1410,.9]])tomat(a,b,e,t,a);for(const[a,b,e]of[[-440,1490,1.1],[1400,1490,.9],[1640,1510,1.15]])calab(a,b,e);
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
// lo que llena los lados del dormitorio en horizontal: mesilla con lámpara, alfombra y estantería baja con juguetes
function muebles(t){
  fv(EL(1240,1690,560,92),'#f6b7a2',1240,1690,560,.14,.1);g.lineWidth=12;g.setLineDash([26,20]);g.strokeStyle='#fff3e2';g.stroke(EL(1240,1690,510,74));g.setLineDash([]);
  fv(RR(-390,1130,270,370,18),'#c98a50',-255,1300,250,.14,.18);f(RR(-408,1108,306,36,14),'#a86a38');for(const y of[1172,1326]){f(RR(-364,y,218,130,12),'#b5733c');el(-255,y+65,15,15,'#ffe08a')}
  const q=g.createRadialGradient(-255,930,10,-255,930,300);q.addColorStop(0,'rgba(255,236,170,.6)');q.addColorStop(1,'rgba(255,236,170,0)');g.fillStyle=q;g.fillRect(-560,620,620,620);f(RR(-266,960,22,140,8),'#a86a38');el(-255,1102,62,14,'#a86a38');fv(S('M-310 830 L-200 830 L-158 975 Q-255 1000 -352 975 Z'),'#ffc978',-255,900,120,.25,.12);
  fv(RR(1560,960,520,480,20),'#c98a50',1820,1200,420,.12,.18);f(RR(1540,936,560,38,14),'#a86a38');for(const y of[1000,1222])f(RR(1590,y,460,190,10),'#9c6231');
  [['#6fb2e6',150,34],['#ef6a5b',130,40],['#ffd35c',160,30],['#8fcf8f',140,38],['#b98bdc',152,32]].reduce((x,z)=>{fv(RR(x,1190-z[1],z[2],z[1],5),z[0],x+z[2]/2,1120,90,.15,.12);return x+z[2]+5},1606);fv(EL(1900,1138,52,52),'#ff9c8a',1900,1138,60,.3,.2);li([[1852,1128],[1900,1152],[1948,1128]],8,'#fff8ea');
  fv(RR(1620,1290,120,122,12),'#8fd0f2',1680,1350,90,.2,.15);con(1680,1352,0,.7,()=>estrella(0,0,1,'#fff',0));fv(RR(1780,1330,210,82,12),'#ffd35c',1885,1370,110,.2,.15);for(const k of[0,1,2])el(1826+k*58,1372,13,13,'#fff');
  fv(S('M1860 860 L1960 860 Q1972 912 1946 940 L1874 940 Q1848 912 1860 860 Z'),'#6fb2e6',1910,900,60,.25,.2);[[1876,0],[1910,2],[1946,4]].forEach((z,i)=>fl(z[0],866,1.5,['#ff7a9c','#fff','#ffb03b'][i],t,z[1]));
}
function cuarto(t){
  f(RR(-1200,-300,4200,1750,0),grad(0,1400,'#cfe9cf','#b9dcc4'));for(let k=-10;k<25;k++)f(RR(k*120,-300,56,1750,0),'rgba(255,255,255,.16)');
  for(let k=0;k<84;k++)con((k%14)*236+(Math.floor(k/14)%2)*118-1100,120+Math.floor(k/14)*250,0,1,()=>{for(let j=0;j<4;j++)el(cos(j*PI/2)*9,sin(j*PI/2)*9,7,7,'rgba(240,140,120,.3)');el(0,0,5,5,'rgba(255,255,255,.8)')});
  f(RR(-1200,1400,4200,40,0),'#fff8ea');f(RR(-1200,1440,4200,900,0),grad(1440,1950,'#d99a5e','#b97a44'));for(let k=0;k<5;k++)li([[-1200,1440+k*k*22+k*40],[3000,1440+k*k*22+k*40]],5,'rgba(120,65,25,.3)');muebles(t);
  // ventana redonda: la abuela, sana y salva en el huerto
  con(930,645,0,1,()=>{el(0,0,262,262,'#a86a38');el(0,0,240,240,'#d19a5c');const v=EL(0,0,214,214);g.save();g.clip(v);f(v,grad(-210,210,'#8fd3f6','#dff5ff'));nub(90+((t*7)%60),-130,.7);el(-120,190,250,120,'#8ccf72');el(160,200,260,120,'#79c265');for(let k=-6;k<7;k++){const q=k*36;f(S(`M${q-13} 100 L${q-13} 22 L${q} 8 L${q+13} 22 L${q+13} 100 Z`),'#fff4dd')}f(RR(-230,38,460,10,3),'#f3e2bd');f(RR(-230,72,460,10,3),'#f3e2bd');tomat(-176,166,.66,t,0);tomat(176,160,.68,t,2);if(ABV)con(-70+(typeof ABX==='number'?ABX:0),182,0,.74,()=>abuela(t));tomat(98,182,.6,t,4);calab(30,186,.52);g.restore();li([[0,-214],[0,-180]],14,'#d19a5c');
    for(const s of[-1,1])con(s*214,-226,s*.02*sin(t*1.1),1,()=>fv(S(`M0 0 L${-s*110} 0 C${-s*96} 180 ${s*10} 250 ${s*6} 430 L${s*96} 430 L${s*88} 0 Z`),'#ffb4a0',0,200,260,.15,.14));li([[-330,-236],[330,-236]],20,'#8f5a2e');el(-336,-236,20,20,'#8f5a2e');el(336,-236,20,20,'#8f5a2e');f(RR(-180,236,360,30,12),'#a86a38')});
  con(200,490,-.03,.9,()=>{f(RR(-92,-110,184,220,14),'#a86a38');f(RR(-74,-92,148,184,8),'#fff6df');const p=S('M0 48 C-90 -10 -50 -72 0 -28 C50 -72 90 -10 0 48 Z');fv(p,'#ef6a5b',0,0,70)});
}
function cama(t){ // cabecero a la izquierda
  fv(S('M-40 760 Q-40 660 60 660 L330 660 Q430 660 430 760 L430 1500 L-40 1500 Z'),'#b5733c',200,1000,520);f(S('M0 790 Q0 704 76 704 L314 704 Q390 704 390 790 L390 1200 L0 1200 Z'),'#c98a50');for(const[x,a]of[[60,8],[120,-6],[196,9],[268,-8],[330,6]])li([[x,730],[x+a,860],[x-a*.5,1000]],5,'rgba(120,65,25,.22)');el(300,800,13,18,'rgba(120,65,25,.18)');
  fv(S('M10 1010 Q20 900 200 905 Q400 900 410 1010 Q420 1160 220 1160 Q0 1160 10 1010 Z'),'#fff',200,1030,230,.1,.12)}
function colcha(t,y=0,cola=0){ // y: cuánto sube la colcha
  const o=sin(t*1.6)*5,p=S(`M-60 ${1215-y} Q100 ${1168-y+o} 250 ${1196-y} Q440 ${1215-y*.5-o} 640 1236 Q700 1242 706 1310 L716 1640 Q330 1690 -60 1640 Z`);f(p,'#ffd35c');g.save();g.clip(p);
  for(let r=0;r<7;r++)for(let k=0;k<8;k++){const x=-70+k*102+sin(r)*6,yy=1120-y*(1-r/7)+r*92+sin(k*1.3+r)*8+(k>3?30:0);const q=RR(x,yy,100,90,10);f(q,QC[(k*2+r*3)%5]);g.setLineDash([11,9]);g.lineWidth=3;g.strokeStyle='rgba(255,255,255,.75)';g.stroke(RR(x+9,yy+9,82,72,7));g.setLineDash([])}
  g.restore();vol(p,300,1380,470,.12,.28);li([[-60,1222-y],[120,1172-y+o],[262,1204-y]],26,'#fff8ea')}
let GOR=0,CES=0,CESY=0;   // la cesta de Farolina en el suelo, junto a la cama
const pies=()=>{if(GOR)con(650,1575,.55,.95,()=>gorrito(0));if(CES){sombra(868,1628,95,.2);con(868,1500-CESY,0,1.05,canasta)}f(RR(690,1180,50,500,20),'#a5642f');el(715,1178,36,36,'#c98a50')};
function campo(t,x){ // x: cuánto se ha andado
  f(RR(-1400,-300,4600,1800,0),grad(250,1250,'#6fc6f2','#d8f3ff'));const so=g.createRadialGradient(1500,560,20,1500,560,330);so.addColorStop(0,'rgba(255,244,190,1)');so.addColorStop(.3,'rgba(255,226,120,.75)');so.addColorStop(1,'rgba(255,226,120,0)');g.fillStyle=so;g.fillRect(1100,200,800,720);el(1500,560,80,80,'#ffe27a');
  for(const[a,b,e]of[[-620,600,1.1],[-60,500,1.2],[560,610,.85],[1060,510,1.05],[1960,620,1.1],[2500,520,1]])nub(a-x*.05+t*6,b,e);
  const col=(y,a,v,c1,c2,s)=>{g.beginPath();g.moveTo(-1400,2300);for(let i=-1400;i<=3200;i+=20)g.lineTo(i,y+a*sin((i+x*v)*.0042+s)+a*.4*sin((i+x*v)*.009+s*2));g.lineTo(3200,2300);g.closePath();g.fillStyle=grad(y-a,y+500,c1,c2);g.fill()};
  col(1010,70,.15,'#a9dd96','#8ccf7c',0);[-900,-340,200,760,1300,1900,2480].forEach((q,i)=>arb(q-x*.3,1120,.62,t,i));col(1170,40,.4,'#8ed07a','#6dbb5d',2);[-860,-120,620,1500,2230].forEach((q,i)=>arb(q-x*.55,1290,.95,t,i+4))}
const casa=(x,y,cp,ct,ab,fn)=>con(x,y,0,1,()=>{fv(RR(-250,-470,500,470,16),cp,0,-230,380,.15,.16);f(RR(110,-800,64,170,8),'#c97b5a');fv(S('M-310 -450 Q-300 -480 -270 -500 L-30 -742 Q0 -770 30 -742 L270 -500 Q300 -480 310 -450 Q0 -420 -310 -450 Z'),ct,0,-580,330,.18,.2);f(RR(-190,-320,150,320,70),'#8a532d');if(ab){f(RR(-176,-306,122,306,58),'#ffdf9a');fn&&fn()}else{fv(RR(-176,-306,122,306,58),'#c9783c',-115,-150,160);el(-76,-150,9,9,'#ffe08a')}f(RR(40,-330,150,140,20),'#fff8ea');f(RR(54,-316,122,112,12),'#9fdcf7');li([[115,-316],[115,-204]],9,'#fff8ea');li([[54,-260],[176,-260]],9,'#fff8ea');f(RR(34,-194,162,26,10),'#c9783c');for(let k=0;k<5;k++)el(54+k*31,-204,16,16,['#ff7a6b','#ffd94d','#ff9ac0'][k%3])});
let mama=function(t){const a=-1.1+sin(t*9)*.3;con(-115,-4,0,.74,()=>{fv(S('M-46 -240 Q0 -262 46 -240 L74 -10 Q0 4 -74 -10 Z'),'#5d9fe0',0,-120,120);li([[-44,-214],[-76,-160],[-62,-110]],26,'#4a89c8');con(42,-216,a,1,()=>{li([[0,0],[50,8],[92,0]],26,'#4a89c8');el(100,0,18,18,'#ffd8b5')});el(0,-318,84,90,PEL);el(-60,-262,34,52,PEL);el(60,-262,34,52,PEL);fv(EL(0,-308,64,66),PI_,0,-308,80,.2,.1);el(-24,-310,7,10,'#3a2230');el(26,-310,7,10,'#3a2230');el(-38,-286,13,9,'rgba(255,120,100,.4)');el(40,-286,13,9,'rgba(255,120,100,.4)');const p=S('M-18 -284 Q2 -258 22 -284 Z');f(p,'#a2354a');f(S('M-66 -316 Q-50 -388 4 -382 Q62 -384 68 -314 Q30 -356 -10 -352 Q-46 -350 -66 -316 Z'),PEC)})};
const mariposa=(x,y,t,col)=>con(x,y,sin(t*2)*.3,1,()=>{const a=abs(sin(t*13))*.9+.1;g.save();g.scale(a,1);[[-22,-12,22,18],[-16,14,15,13],[22,-12,22,18],[16,14,15,13]].forEach(q=>el(...q,col));g.restore();li([[0,-18],[0,20]],7,'#4a2f45')});
// ============ CÁMARA Y PLANOS
// KA: ajuste del encuadre de un plano [zoom, dx, dy, desplazamiento de los personajes de la derecha]
let KA=[1,0,0,0];
const cam=(cx,cy,z,fn)=>{cx+=KA[1];cy+=KA[2];z*=KA[0];g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-cx,-cy);fn();g.restore()};
const uys=(t,T,fin,PO=[[1500,150],[1740,262],[1530,386]])=>T.forEach((a,i)=>{const e=reb(cl((t-a)/.45));if(t>=a)con(PO[i][0],PO[i][1]+sin(t*4+i)*8,(i-1)*.1,e*(1-en(t,fin-.25,fin)),()=>rot('¡UY!',0,0,124,['#ffd94d','#ff9a3d','#ff7a9c'][i]))});
const brinca=(t,T)=>T.reduce((s,a)=>s+sin(PI*cl((t-a)/.27)),0);
const estrella=(x,y,r,col,a)=>con(x,y,a,r,()=>f(S('M0 -50 L15 -16 L50 -14 L23 9 L32 45 L0 25 L-32 45 L-23 9 L-50 -14 L-15 -16 Z'),col));
// el dormitorio con el lobo en la cama; enc: [cx,cy,zoom]; L: opciones del lobo; antes y des: lo que va detrás de la colcha y delante de todo
const dorm=(t,enc,L,col,antes,des)=>cam(...enc,()=>{const ag=sin(t*2.1)*5;cuarto(t);cama(t);antes&&antes();g.save();{const k=new Path2D();k.rect(-900,-900,3000,2420);g.clip(k)}con(215,1090+ag+(L.hunde||0),0,1,()=>lobo({t,...L}));g.restore();colcha(t,col);if(!L.sinZ)zarpas(t,col-10);pies();des&&des()});
// ============ PIEZAS NUEVAS DE LA VERSIÓN LARGA
let ABV=1; // la abuela se ve por la ventana del dormitorio
const w=(i,k)=>PW[i][k][0], h=(t,i)=>boca(t,LN[i][0],LN[i][1]);
const dient=k=>{g.globalAlpha=k;const p=S('M20 -6 Q110 10 230 -42 L222 14 Q120 62 34 42 Z');f(p,'#fff');g.save();g.clip(p);for(let j=1;j<8;j++)li([[20+j*27,-40],[24+j*26,70]],4,'#b9c4d6');li([[20,20],[120,34],[240,-14]],5,'#b9c4d6');g.restore();g.lineWidth=7;g.strokeStyle='#8c5a4a';g.lineJoin='round';g.stroke(p);g.globalAlpha=1};
const pata=(x,y,r=0,e=1)=>con(x,y,r,e,()=>{fv(EL(0,0,50,42),AZ,0,0,58);[-20,0,20].forEach(q=>li([[q,10],[q,29]],6,AZO))});
const brazo=(a,e,m,r=0)=>{li([a,e,m],60,AZ);pata(m[0],m[1],r)};
// Migas de cuerpo entero: pies en 0,0
function migas(o){const{t,and=0,lado=1,e=.86,incl=0,salto=0}=o,am=o.am??(and?1:0),F=and*2*PI,E=EM(o,'migas');g.save();g.scale(lado*e,e);epos(E,t);const sen=o.sienta||0;g.translate(0,-650+190*sen-abs(sin(F))*14*am-salto);g.rotate(incl);
  con(-96,430,-.72,.78,()=>cola(t,o.meneo??.7));
  for(const[x,q]of[[86,F+PI],[-66,F]])con(x+(x>0?40:-40)*sen,430-50*sen,sin(q)*.45*am+(x>0?-1.12:1.12)*sen,1,()=>{const l=max(0,cos(q))*26*am;li([[0,0],[0,170-l]],84,AZO);fv(S(`M-46 ${176-l} Q-46 ${138-l} 0 ${140-l} L50 ${142-l} Q104 ${150-l} 104 ${190-l} Q104 ${220-l} 74 ${220-l} L-24 ${220-l} Q-48 ${220-l} -46 ${176-l} Z`),AZ,20,180-l,80)});
  const i0=[-172+sin(F)*50*am,330],d0=[178-sin(F)*50*am,330],I=o.mI||(E.man&&emano(E.man[0],i0))||i0,D=o.mD||(E.man&&emano(E.man[1],d0))||d0;
  if(o.alto){li([[-104,150],[-250,-20],I],60,AZ);li([[112,140],[250,-40],D],60,AZ)}lobo({...o,mano:null});if(o.alto){o.lleva&&con(D[0],D[1],0,1,o.lleva);pata(...I);pata(...D);g.restore();return}brazo([-104,150],[(-104+I[0])/2-46,(150+I[1])/2+20],I);o.lleva&&con(D[0],D[1],0,1,o.lleva);brazo([112,140],[(112+D[0])/2+40,(140+D[1])/2+24],D);g.restore()}
// la mamá (pies en 0,0), un solo diseño para todo el cuento
const AM='#5d9fe0',AMO='#4a89c8',RO='#e5484f';
function madre(o){const{t,and=0,mir=[0,0],b=[1,0],ceja=0,lado=1,incl=0,manoplas=0}=o,E=EM(o);performance_t=t;g.save();g.scale(lado,1);g.rotate(incl);epos(E,t);
  const F=and*2*PI,am=and?1:0;g.translate(0,-abs(sin(F))*12*am);for(const x of[36,-36]){const q=x>0?F+PI:F,l=max(0,cos(q))*16*am;con(x,-150,sin(q)*.34*am,1,()=>{li([[0,0],[0,70-l]],44,PI_);g.translate(0,-l);fv(S('M-38 60 L38 60 L40 108 Q84 108 86 138 Q86 152 70 152 L-30 152 Q-42 152 -41 138 Z'),RO,10,100,80)})}
  const A=(s,m)=>{const a=[s*88,-500],e=[(a[0]+m[0])/2+s*30,(a[1]+m[1])/2+26];li([a,e,m],54,AMO);if(manoplas){fv(EL(m[0],m[1],42,46),RO,m[0],m[1],52);el(m[0]-s*36,m[1]-12,16,22,RO);li([[m[0]-26,m[1]+38],[m[0]+26,m[1]+38]],12,'#fff')}else el(m[0],m[1],28,28,PI_)};
  if(o.manoI)A(-1,o.manoI);
  fv(S('M-88 -530 Q0 -570 88 -530 C112 -440 96 -390 100 -350 C140 -260 152 -190 158 -130 Q0 -96 -158 -130 C-152 -190 -140 -260 -100 -350 C-96 -390 -112 -440 -88 -530 Z'),AM,0,-330,240);
  fv(S('M-54 -500 L54 -500 L66 -362 C104 -270 108 -220 112 -152 Q0 -124 -112 -152 C-108 -220 -104 -270 -66 -362 Z'),'#ffd45e',0,-310,190,.15,.12);f(RR(-98,-372,196,22,10),'#f0b93a');f(RR(-42,-290,84,62,16),'#ffe28c');li([[-54,-500],[-62,-536]],12,'#f0b93a');li([[54,-500],[62,-536]],12,'#f0b93a');
  if(!o.manoI)A(-1,[-140,-330+sin(t*1.6)*4]);A(1,o.mano||[140,-330+sin(t*1.6)*4]);f(RR(-24,-570,48,50,16),'#f7c49c');
  con(0,-540,(o.cab||0)+E.cab+sin(t*1.2)*.015,1,()=>{const hy=-120,dx=mir[0]*14,dy=mir[1]*8,R=(x,y,r,k)=>{fv(EL(x,hy+y,r,r),k?PEL:PEC,x,hy+y,r*1.1,.14,.14)};
    R(0,-186,64,0);R(-26,-206,30,1);R(30,-196,28,1);[[-104,-56,54],[104,-56,54],[-118,0,38],[118,0,38],[0,-100,84],[-56,-96,66],[56,-96,66]].forEach((q,i)=>R(...q,i%2));
    el(-118,hy+22,22,26,'#f7c49c');el(118,hy+22,22,26,'#f7c49c');el(-118,hy+52,8,8,'#ffd45e');el(118,hy+52,8,8,'#ffd45e');
    fv(S(`M-118 ${hy-10} C-118 ${hy-136} 118 ${hy-136} 118 ${hy-10} C120 ${hy+82} 62 ${hy+122} 0 ${hy+122} C-62 ${hy+122} -120 ${hy+82} -118 ${hy-10} Z`),PI_,0,hy,150,.25,.12);
    el(-76+dx,hy+54+dy,27,18,'rgba(255,120,100,.38)');el(76+dx,hy+54+dy,27,18,'rgba(255,120,100,.38)');const ci=max(pest(t,13),o.ci||0);
    for(const q of[-1,1]){ojoE(q*48+dx,hy+4+dy,26,33,'#8a5226',mir[0],mir[1],ci,'#fbcda6',E,q);const e=ecej(E,q);li([[q*73+dx,hy+2+dy],[q*86+dx,hy-3+dy]],6,'#5a2f22');li([[q*76+dx,hy-46+dy-ceja*4+e[0]*.45],[q*52+dx,hy-64+dy-ceja*16+e[1]*.45],[q*26+dx,hy-52+dy-ceja*14+e[2]*.5]],9+E.on*2,'#7a3d1e')}
    el(dx*1.3,hy+34+dy,13,10,'#f4b58c');const[bw,bh]=b,by=hy+70+dy,bx=dx*1.1;
    if(bocaE(bx,by-4,o,E,.85))0;else if(bh>.08){const W_=34*bw,H_=8+36*bh,p=S(`M${bx-W_} ${by-5} Q${bx} ${by-11} ${bx+W_} ${by-5} Q${bx+W_} ${by+H_} ${bx} ${by+H_} Q${bx-W_} ${by+H_} ${bx-W_} ${by-5} Z`);f(p,'#8c2233');g.save();g.clip(p);el(bx,by+H_,W_*.7,H_*.4,'#ff8d8d');g.restore()}else li([[bx-32,by],[bx,by+22],[bx+32,by]],7,'#c0392f');
    [[-94,-78,36,0],[-52,-110,40,1],[4,-118,40,0],[58,-108,40,1],[98,-74,34,0]].forEach(q=>R(...q))});g.restore()}
mama=t=>con(-115,-4,0,.43,()=>madre({t,mir:[.7,.1],b:[1,.3],ceja:.3,mano:[190+sin(t*8)*34,-690]}));
const masa=(x,y,e,col='#f2d3a0')=>con(x,y,0,e,()=>f(S('M0 -50 L15 -16 L50 -14 L23 9 L32 45 L0 25 L-32 45 L-23 9 L-50 -14 L-15 -16 Z'),col));
const vaho=(x,y,t,n=3,e=1)=>{for(let k=0;k<n;k++){const u=(t*.5+k/n)%1;g.globalAlpha=sin(PI*u)*.7;g.beginPath();for(let i=0;i<=14;i++){const a=i/14,yy=y-u*130*e-a*110*e,xx=x+(k-(n-1)/2)*58*e+sin(a*6+t*3+k*2)*15*e;i?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.lineWidth=13*e;g.lineCap='round';g.strokeStyle='#fff3c9';g.stroke();g.globalAlpha=1}};
const bandeja=(t)=>{f(RR(-190,-16,380,34,14),'#8b95a8');f(RR(-176,-22,352,22,10),'#aeb7c7');for(let k=0;k<5;k++)galleta(-132+k*66,-38,1.12);vaho(0,-62,t,3,.42)};
// los lados de la cocina: alacena con platos a la izquierda y nevera a la derecha
function alacena(t){
  fv(RR(-700,600,470,900,24),'#8cc5be',-465,1050,520,.14,.18);f(RR(-722,576,514,44,16),'#4fa7a0');f(RR(-664,650,398,390,14),'#5f9f98');for(const y of[828,1020]){f(RR(-664,y,398,20,4),'#a86a38');for(let k=0;k<3;k++){if(y<900){fv(EL(-596+k*130,760,54,62),'#fff',-596+k*130,760,64,.1,.14);g.lineWidth=7;g.strokeStyle=['#ef6a5b','#ffb03b','#6fb2e6'][k];g.stroke(EL(-596+k*130,760,34,40))}else{fv(RR(-638+k*130,930,84,90,18),['#ffd35c','#ef6a5b','#8fcf8f'][k],-596+k*130,975,60,.2,.16);g.lineWidth=12;g.strokeStyle=['#ffd35c','#ef6a5b','#8fcf8f'][k];g.stroke(EL(-548+k*130,974,18,24))}}}
  for(const x of[-668,-458]){f(RR(x,1080,196,380,14),'#4fa7a0');el(x<-500?-494:-436,1270,13,13,'#fff8ea')}
  fv(RR(1262,640,400,880,40),'#ffb4a0',1460,1050,520,.18,.18);li([[1266,960],[1658,960]],10,'rgba(150,60,50,.35)');for(const y of[820,1030])f(RR(1300,y,22,110,10),'#fff8ea');con(1500,800,.06,1,()=>{f(RR(-62,-52,124,104,6),'#fff');masa(0,2,.75,'#ffb03b')});el(1500,745,11,11,'#6fb2e6');con(1540,1120,-.05,1,()=>{f(RR(-54,-60,108,120,6),'#fff');const p=S('M0 30 C-60 -6 -34 -48 0 -18 C34 -48 60 -6 0 30 Z');f(p,'#ef6a5b')});
  fv(RR(1740,1080,500,420,16),'#8cc5be',1990,1290,400,.14,.18);f(RR(1720,1050,540,44,14),'#a86a38');
}
function cocina(t,ab=0,vac=0){ // ab: horno abierto
  f(RR(-1200,-300,4200,1800,0),grad(0,1400,'#ffe9c4','#ffdcae'));for(let r=0;r<5;r++)for(let k=-9;k<20;k++)f(RR(k*118+(r%2)*8,980+r*92,108,82,12),(k+r)%2?'#fff6e2':'#bfe3dc');f(RR(-1200,1430,4200,36,0),'#fff8ea');f(RR(-1200,1466,4200,900,0),grad(1466,1950,'#e08f62','#c9744a'));for(let k=-8;k<17;k++)li([[k*190,1466],[k*260-260,1950]],5,'rgba(120,50,20,.22)');li([[-1200,1600],[3000,1600]],5,'rgba(120,50,20,.22)');alacena(t);
  // ventana abierta
  con(300,640,0,1,()=>{f(RR(-210,-230,420,450,26),'#a86a38');const v=RR(-184,-204,368,398,14);f(v,grad(-204,194,'#8fd3f6','#dff5ff'));g.save();g.clip(v);nub(-60+(t*7)%90,-110,.7);el(-120,210,240,110,'#8ccf72');el(140,220,250,110,'#79c265');arb(110,150,.5,t,1);g.restore();for(const s of[-1,1])fv(S(`M${s*200} -236 L${s*84} -236 C${s*96} -90 ${s*150+sin(t*1.3)*6} 20 ${s*206} 90 Z`),'#ff9c8a',s*150,-90,180,.15,.14);f(RR(-250,-254,500,24,12),'#8f5a2e');f(RR(-234,206,468,32,12),'#a86a38');fl(-120,212,1.3,'#ff7a9c',t,1);fl(110,212,1.3,'#ffb03b',t,2)});
  // estante
  f(RR(610,560,420,26,10),'#a86a38');[['#6fb2e6',650],['#ef6a5b',760],['#8fcf8f',866],['#ffd35c',968]].forEach((q,i)=>{fv(RR(q[1]-38,470-(i%2)*24,78,90+(i%2)*24,18),q[0],q[1],515,70);f(RR(q[1]-30,456-(i%2)*24,62,20,8),'#fff8ea')});
  // horno
  fv(RR(700,1000,470,520,34),'#4fa7a0',930,1240,420,.14,.18);f(RR(680,976,520,44,16),'#3b8a84');[780,880,980].forEach(x=>{el(x,1066,20,20,'#fff8ea');li([[x,1066],[x+8,1054]],5,'#3b8a84')});f(RR(744,1120,370,290,26),'#2f6f6a');const q=g.createRadialGradient(930,1290,20,930,1290,230);q.addColorStop(0,'#ffd774');q.addColorStop(1,'#e2691f');f(RR(768,1144,322,242,18),q);if(!vac)for(let k=0;k<4;k++)galleta(816+k*74,1310,1);li([[760,1346],[1096,1346]],8,'rgba(70,40,30,.55)');if(ab>0){f(S(`M744 1410 L1114 1410 L${1114+60*ab} ${1410+90*ab} L${744-60*ab} ${1410+90*ab} Z`),'#3b8a84')}else li([[800,1108],[1050,1108]],14,'#fff8ea')}
function mesa(t,k){ // mesa con masa; k: golpe del molde 0..1
  const p=S('M-120 1470 L560 1470 L600 1560 L-120 1560 Z');fv(p,'#d79a5c',240,1510,380,.1,.1);f(RR(-120,1556,722,44,10),'#b5733c');f(RR(520,1590,46,420,10),'#a5642f');f(RR(-86,1590,46,420,10),'#a5642f');
  con(290,1508,0,1,()=>{g.save();g.scale(1,.42);el(0,0,240,110,'#f6deb2');[[-150,-10],[-70,40],[60,46],[150,-6]].forEach(q=>masa(q[0],q[1],1,'#e3b878'));g.restore()});con(70,1466,-.1,1,()=>{fv(RR(-44,-96,88,100,16),'#fff',0,-50,70);f(RR(-44,-70,88,30,0),'#ef6a5b')})}
const molde=(x,y)=>con(x,y,0,1,()=>{g.lineWidth=10;g.strokeStyle='#c9d1de';g.lineJoin='round';g.stroke(S('M0 -38 L12 -12 L40 -10 L18 7 L26 36 L0 20 L-26 36 L-18 7 L-40 -10 L-12 -12 Z'))});
const arbusto=(x,y,e,t)=>con(x,y,0,e,()=>con(0,0,sin(t*1.3)*.015,1,()=>{[[-130,-60,90],[130,-60,92],[-60,-130,104],[70,-136,100],[0,-60,120],[-170,-20,60],[176,-20,60]].forEach((q,i)=>fv(EL(...q,q[2]*.95),i%2?'#57a84e':'#66b85a',q[0],q[1],q[2],.17,.16));[[-120,-90],[-40,-150],[60,-110],[130,-70],[0,-50],[-80,-30],[90,-170]].forEach(q=>{el(q[0],q[1],11,11,'#f2533f');el(q[0]-3,q[1]-4,4,3,'#fff')})}));
const tierra=(t,x)=>{campo(t,x);f(RR(-1400,1330,4600,1100,0),grad(1330,1900,'#79c561','#5fae4f'));for(let k=0;k<44;k++){const q=((k*173-x)%3800+3800)%3800-1000;li([[q,1350+rnd(k)*40],[q+sin(t*2+k)*4,1325+rnd(k)*40]],6,'#4f9f43')}};
const senda=(t,x)=>{g.beginPath();g.moveTo(-1400,1480);for(let i=-1400;i<=3200;i+=20)g.lineTo(i,1470+12*sin((i+x)*.012));g.lineTo(3200,1720);for(let i=3200;i>=-1400;i-=20)g.lineTo(i,1700+14*sin((i+x)*.01));g.closePath();g.fillStyle='#f0d29a';g.fill();for(let k=0;k<28;k++){const q=((k*211-x)%3800+3800)%3800-1000;el(q,1520+rnd(k)*150,22+rnd(k+9)*16,9,'rgba(190,145,85,.45)')}};
const flores=(t,x)=>{for(let k=0;k<22;k++){const q=((k*257-x*1.25)%3900+3900)%3900-1050;fl(q,1790+rnd(k+3)*90,1.25,['#ff7a9c','#fff','#ffb03b','#b58cf0'][k%4],t,k)}};
// fachada de la casa de la abuela: puerta en x 500-900, y 700-1600. ab: cuánto está abierta; dentro(): lo que se ve en el hueco
function fachada(t,ab,dentro){campo(t,700);f(RR(-1400,1480,4600,1000,0),grad(1480,1950,'#79c561','#5fae4f'));
  fv(RR(60,330,2900,1230,24),'#ffe4ee',700,900,1100,.1,.1);for(let k=0;k<32;k++)el(130+(k%8)*250+(k%3)*40,470+Math.floor(k/8)*290,9,9,'rgba(240,150,180,.35)');
  f(S('M-60 400 L3000 400 L3000 -300 L220 -300 Z'),'#8d7be0');for(let r=0;r<6;r++)for(let k=0;k<26;k++){const x=-60+k*116+(r%2)*58+(5-r)*0,y=390-r*96;if(x>250-(y+300)*.45)el(x,y,60,52,r%2?'#9a89ea':'#8170d4')}f(RR(-80,392,3100,30,14),'#fff8ea');con(1000,0,0,1,()=>{f(RR(130,820,250,290,26),'#fff8ea');f(RR(152,842,206,246,14),'#9fdcf7');li([[255,842],[255,1088]],12,'#fff8ea');li([[152,960],[358,960]],12,'#fff8ea');f(RR(118,1096,274,54,14),'#a86a38');[150,200,255,310,360].forEach((x,i)=>fl(x,1104,1.2,['#ffb03b','#fff','#b58cf0'][i%3],t,i+3))});arbusto(1560,1600,.9,t);arbusto(1830,1620,1.1,t);
  // ventana con flores
  f(RR(130,820,250,290,26),'#fff8ea');f(RR(152,842,206,246,14),'#9fdcf7');li([[255,842],[255,1088]],12,'#fff8ea');li([[152,960],[358,960]],12,'#fff8ea');
  const P=S('M500 1600 L500 900 Q500 700 700 700 Q900 700 900 900 L900 1600 Z');g.lineWidth=46;g.strokeStyle='#a86a38';g.lineJoin='round';g.stroke(P);f(P,grad(700,1600,'#ffdf9a','#f2b56a'));g.save();g.clip(P);f(RR(480,1540,440,80,0),'#c98a50');dentro&&dentro();g.restore();
  const k=1-ab*.84;g.save();g.translate(900,0);g.scale(k,1);g.translate(-900,0);if(ab<.99){fv(P,'#c9783c',700,1150,420);for(const x of[600,700,800])li([[x,730],[x,1596]],5,'rgba(100,50,15,.3)');const H_=S('M700 980 C640 930 664 890 700 918 C736 890 760 930 700 980 Z');f(H_,'#fff3dc');el(548,1190,20,20,'#ffe08a')}g.restore();
  f(RR(450,1590,500,52,14),'#d8c7b0');f(S('M470 1640 L930 1640 L1120 2000 L240 2000 Z'),'#f0d29a');
  for(const x of[420,985]){fv(S(`M${x-58} 1560 L${x+58} 1560 L${x+44} 1660 L${x-44} 1660 Z`),'#d9744a',x,1610,70);[-34,0,34].forEach((d,i)=>fl(x+d,1566,1.5,['#ff7a9c','#ffd94d','#b58cf0'][i],t,x+i))}f(RR(118,1096,274,54,14),'#a86a38');[150,200,255,310,360].forEach((x,i)=>fl(x,1104,1.2,['#ff7a9c','#fff','#ffb03b'][i%3],t,i))}
// cinta del olor: fn(u) -> [x,y]
const cinta=(fn,a,b,t)=>{if(b<=a)return;for(const[z,al,d]of[[96,.5,0],[66,.95,0],[20,.95,64]]){g.beginPath();for(let i=0;i<=60;i++){const u=mix(a,b,i/60),q=fn(u);i?g.lineTo(q[0],q[1]+d):g.moveTo(q[0],q[1]+d)}g.lineWidth=z;g.lineCap=g.lineJoin='round';g.strokeStyle=z>90?`rgba(255,255,255,${al})`:`rgba(255,214,120,${al})`;g.stroke()}const q=fn(b);for(let k=0;k<3;k++){const p=fn(max(a,b-.06-k*.12));galleta(p[0],p[1]-20-k%2*14,1.35)}};
const nube=(x,y,e,fn)=>con(x,y,0,e,()=>{[[-150,40,92],[150,40,92],[-80,-60,110],[84,-60,110],[0,60,120],[0,-10,140]].forEach(q=>el(...q,q[2],'#fff'));fn()});
const zarpa1=(t,y)=>pata(92,1196-y+sin(t*2.1+92)*3);
const hasta=(y,fn)=>{g.save();const k=new Path2D();k.rect(-900,-900,3000,y+900);g.clip(k);fn();g.restore()};
const sube=(t,a,d=.5)=>reb(cl((t-a)/d)), pulso=(t,a,d)=>t<a||t>a+d?0:sin(PI*(t-a)/d);
const FX=(t,x,o,e=1.06,y=1735)=>{x+=KA[3];sombra(x,y,190);con(x,y,0,e,()=>farolina({t,...o}))};
const alza=(t,a,r=1)=>[mix(-118,-212,sube(t,a)),mix(-292,-486,sube(t,a))+sin(t*8)*14*r];
const comelon=(t,x,y,e)=>{for(let k=0;k<5;k++){const u=(t*.45+k/5)%1;con(x+k*170+sin(t*2+k)*20,y-u*420,sin(t+k)*.2,e*(.35+.2*(k%2)),()=>{g.globalAlpha=sin(PI*u);f(S('M0 48 C-90 -10 -50 -72 0 -28 C50 -72 90 -10 0 48 Z'),'#ff7a8a');g.globalAlpha=1})}};
// el secreto de la serie: un caracol. Pies en 0,0, mira a la derecha. lleva(): lo que carga encima de la concha
const caracol=(x,y,e,t,o={})=>con(x,y,0,1,()=>{const s=o.quieto?0:sin(t*3.4)*5;sombra(0,2,95,.16);g.scale((o.lado||1)*e,e);fv(S(`M${-88-s} 2 Q${-92-s} -16 -62 -20 L30 -24 Q40 -72 62 -82 Q98 -88 ${98+s*.4} -52 Q${98+s*.4} -8 ${78+s} 2 Z`),'#f4cd92',0,-30,100,.2,.14);
  const c=EL(-14,-60,54,50);fv(c,'#e98bb0',-14,-60,62,.3,.2);g.beginPath();for(let k=0;k<=40;k++){const a=k*.34,r=46-k*1.08;const px=-14+cos(a)*r,py=-60+sin(a)*r*.93;k?g.lineTo(px,py):g.moveTo(px,py)}g.lineWidth=7;g.lineCap='round';g.strokeStyle='#c9628b';g.stroke();
  for(const[a,b]of[[62,50],[84,100]])con(0,0,0,1,()=>{const m=sin(t*2.3+a)*4;li([[a,-78],[b+m,-122]],13,'#fff1d6');el(b+m,-124,12,12,'#fff1d6');li([[a,-78],[b+m,-122]],7,'#b9703a');el(b+m,-124,9,9,'#8f4a24')});
  if(o.feliz)li([[66,-60],[73,-68],[80,-60]],5,'#4a2a22');else{el(73,-60,8,10,'#2b1a26');el(70,-64,3,3,'#fff')}el(60,-44,9,6,'rgba(255,110,110,.45)');if(o.come)el(88,-40,6,4+4*abs(sin(t*9)),'#8c2233');else li([[74,-40],[83,-34],[92,-42]],5,'#a2452f');
  o.lleva&&con(-14,-110,sin(t*3.4)*.05,1,o.lleva)});
const estrellita=(e=1)=>{masa(0,0,.95*e,'#c98542');masa(0,-3*e,.82*e,'#e8ad63');for(const[x,y]of[[-10,-8],[12,-4],[0,12]])el(x*e,y*e,4*e,4*e,'#6b3a1c')};
// Migas al lado de la cama (sin nadie dentro)
const sola=(t,enc,col,antes,des)=>cam(...enc,()=>{cuarto(t);cama(t);antes&&antes();colcha(t,col);pies();des&&des()});
function FY(t,x,o,e=1.04,y=1700){x+=KA[3];sombra(x,y,210);con(x,y,0,e,()=>yaya({t,...o}))}
const zarpas=(t,y)=>{for(const x of[92,330])con(x,1196-y+sin(t*2.1+x)*3,0,1,()=>{fv(EL(0,0,54,42),AZ,0,0,58);[-22,0,22].forEach(q=>li([[q,8],[q,30]],6,AZO))})};
const rot=(s,x,y,z,col)=>{g.font=`${z}px Titan`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=z*.24;g.strokeStyle='#3b1d5a';g.strokeText(s,x,y+z*.05);g.lineWidth=z*.14;g.strokeStyle='#fff';g.strokeText(s,x,y);g.fillStyle=col;g.fillText(s,x,y)};
const sub=t=>{const q=SUB.find(s=>t>=s[0]&&t<s[1]);if(q){g.font='64px Titan';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';q[2].split('|').forEach((l,i,a)=>{const y=1008-(a.length-1-i)*70;g.lineWidth=18;g.strokeStyle='#3b1d5a';g.strokeText(l,W/2,y);g.fillStyle='#fff';g.fillText(l,W/2,y)})}};
window.dibuja=t=>{g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W,H);let i=PL.findIndex(p=>t<p.b);if(i<0)i=PL.length-1;const p=PL[i];p.p(t);
  if(i&&p.c&&t-p.a<.45){ // cortinilla redonda entre sitios
    const r=som((t-p.a)/.45)*1350;if(r<1340){g.save();const k=new Path2D();k.rect(0,0,W,H);k.moveTo(W/2+r,H/2);k.arc(W/2,H/2,r,0,7,true);g.clip(k,'evenodd');PL[i-1].p(t);g.restore();g.beginPath();g.arc(W/2,H/2,r,0,7);g.lineWidth=26;g.strokeStyle='#fff';g.stroke()}}
  sub(t)};
