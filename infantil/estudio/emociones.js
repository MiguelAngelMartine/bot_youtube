// EMOCIONES, comunes a todos los personajes (1-ene-2027). o.emo = 'tristeza' | ['tristeza',k 0..1] | [de,a,k]. Sin emo, el personaje sale como siempre.
// ojo/pup: tamaño · lid/lin: párpado e inclinación (+ triste, - enfado) · baj: mejilla sube · bi/bo: ceja por dentro/fuera · cu: curva de la boca · ab/an: abierta/ancha
const E0={on:0,ojo:1,pup:1,lid:0,lin:0,baj:0,arco:0,bi:0,bo:0,asim:0,cu:1,ab:0,an:1,O:0,onda:0,tuer:0,lag:0,sud:0,rub:0,cab:0,tiem:0,orj:0,ort:1,enc:0,bota:0,mx:0,my:0,br:0};
const EMO={
 alegria:{ojo:1.1,pup:1.2,baj:.24,bi:10,bo:12,cu:1.9,ab:.72,an:1.2,rub:.25,ort:1.08,bota:1,br:1},
 risa:{arco:1,bi:16,bo:16,cu:1.9,ab:1.05,an:1.3,rub:.35,bota:1.6,cab:-.07},
 tristeza:{ojo:1.06,pup:1.28,lid:.24,lin:.9,bi:30,bo:-16,cu:-1.5,an:.85,lag:1,cab:.1,orj:1,enc:1,my:.55,br:1},
 enfado:{ojo:1,pup:.86,lid:.34,lin:-.85,bi:-30,bo:14,cu:-1.1,an:.72,rub:.5,orj:.3,cab:.03},
 miedo:{ojo:1.3,pup:.5,bi:30,bo:2,cu:-.5,onda:1,sud:1,tiem:1,orj:.62,enc:.6},
 sorpresa:{ojo:1.36,pup:.74,bi:38,bo:34,ab:1.1,O:1,ort:1.16,cab:-.04},
 // matices para los cuentos
 pena:{ojo:1.06,pup:1.25,lid:.2,lin:.8,bi:26,bo:-12,cu:-1.1,an:.85,cab:.07,orj:.9,enc:.5,my:.3,br:1},
 apuro:{ojo:1.16,pup:.82,bi:28,bo:4,cu:-.7,an:.85,sud:.9,orj:.35},
 verguenza:{ojo:1.05,pup:1.1,lid:.22,lin:.6,bi:26,bo:-8,cu:-.6,an:.7,rub:1,orj:1,cab:.13,enc:.8,mx:.3,my:.5},
 // la escalera de la sospecha: curiosa, sospecha, seria, preocupada
 curiosa:{ojo:1.16,pup:1.05,bi:20,bo:18,cu:.05,an:.7,cab:-.03},
 sospecha:{ojo:1,lid:.17,asim:1.1,cu:-.25,an:.72,cab:.08},
 seria:{ojo:1.1,pup:.92,bi:6,bo:-2,cu:-.75,an:.78},
 preocupada:{ojo:1.24,pup:.78,bi:30,bo:0,cu:-.9,an:.8,cab:.03},
 duda:{ojo:1.04,lid:.1,asim:1,tuer:1,cab:.12,mx:.65,my:-.6}};
// dónde van las manos, en medidas de cada personaje (x, y): [izquierda, derecha]
const EMAN={farolina:{alegria:[[-246,-640],[246,-640]],risa:[[-52,-330],[52,-330]],tristeza:[[-62,-262],[62,-262]],enfado:[[-82,-338],[82,-338]],miedo:[[-62,-498],[62,-498]],sorpresa:[[-142,-540],[142,-540]],duda:[null,[46,-492]]},
 nico:{alegria:[[-176,-400],[176,-400]],risa:[[-44,-166],[44,-166]],tristeza:[[-50,-112],[50,-112]],enfado:[[-98,-176],[98,-176]],miedo:[[-58,-272],[58,-272]],sorpresa:[[-166,-296],[166,-296]],duda:[null,[52,-268]]},
 migas:{alegria:[[-290,-150],[330,-150]],risa:[[-50,300],[90,300]],tristeza:[[-70,372],[96,372]],enfado:[[-170,262],[190,262]],miedo:[[-96,70],[120,76]],sorpresa:[[-236,-60],[250,20]],duda:[null,[92,58]]}};
const EM=(o,quien)=>{let q=o.emo;if(!q)return E0;if(typeof q==='string')q=[q,1];if(q.length===2)q=[null,...q];const[a,b,kk]=q,k=cl(kk),A=a?{...E0,...EMO[a],on:1}:E0,B={...E0,...EMO[b],on:1},R={};
  for(const n in E0)R[n]=mix(A[n],B[n],k);R.on=k>0||a?1:0;R.k=k;R.b=b;
  const M=EMAN[quien];if(M)R.man=[0,1].map(i=>{const x=a&&M[a]&&M[a][i],y=M[b]&&M[b][i];return y?(x?[mix(x[0],y[0],k),mix(x[1],y[1],k)]:[...y,k]):x?[...x,1-k]:null});if(o.quieto)R.bota=0;if(o.sm)R.man=null;return R};
const emano=(m,base)=>m?(m.length>2?[mix(base[0],m[0],m[2]),mix(base[1],m[1],m[2])]:m):null;
// postura: bota de alegría, tiembla de miedo, se encoge de pena. Se aplica con los pies en 0,0
const epos=(E,t)=>{if(!E.on)return;const q=E.bota*abs(sin(t*6.5));g.translate(E.tiem*sin(t*46)*3.2,-q*16);const s=1-E.enc*.035-(E.bota?.02*E.bota*(1-abs(sin(t*6.5))):0);g.scale(1+(1-s)*.7,s)};
// ojo con párpados, pupila y mejilla. s: -1 izquierdo, 1 derecho
function ojoE(x,y,rx,ry,iris,mx,my,ci,piel,E,s){
  if(!E.on)return ojo(x,y,rx,ry,iris,mx,my,ci,piel);
  if(E.arco>.5)return li([[x-rx,y+ry*.3],[x,y-ry*.75],[x+rx,y+ry*.3]],11,'#5a2f22');
  if(ci>.8){const u=E.cu>1?-1:1;return li([[x-rx,y+ry*.2*-u+6],[x,y+ry*.65*u],[x+rx,y+ry*.2*-u+6]],11,'#3a2436')}   // cerrado del todo: un arco, no una mancha
  const X=rx*(1+(E.ojo-1)*.75),Y=ry*E.ojo,o=EL(x,y,X,Y),p=E.pup;mx=cl(mx+E.mx,-1,1);my=cl(my+E.my,-1,1);f(o,'#fff');g.save();g.clip(o);
  const a=x+mx*X*.42,b=y+my*Y*.36;el(a,b,rx*.64*p,rx*.68*p,iris);el(a,b,rx*.4*p,rx*.44*p,'#1d1230');el(a-rx*.22*p,b-rx*.26*p,rx*.2*p,rx*.2*p,'#fff');el(a+rx*.2*p,b+rx*.22*p,rx*.1*p,rx*.1*p,'rgba(255,255,255,.85)');if(E.br>.5)el(a-rx*.05,b+rx*.4*p,rx*.2,rx*.08,'rgba(255,255,255,.5)');
  const de=cl(E.lid*(1-E.lin)+ci,0,1.05),fu=cl(E.lid*(1+E.lin)+ci,0,1.05),T=y-Y,yd=T+de*2*Y,yf=T+fu*2*Y,xd=x-s*X*1.1,xf=x+s*X*1.1;
  if(de+fu>.02){g.beginPath();g.moveTo(xd,T-20);g.lineTo(xd,yd);g.quadraticCurveTo(x,(yd+yf)/2-4,xf,yf);g.lineTo(xf,T-20);g.fillStyle=piel;g.fill();li([[xd,yd],[x,(yd+yf)/2-4],[xf,yf]],6,'rgba(70,35,30,.75)')}
  if(E.baj>.02)el(x,y+Y*(2-E.baj*1.5),X*1.5,Y,piel);g.restore();
  if(E.lag>.3){const u=(performance_t*.55+(s>0?.5:0))%1;el(x+s*X*.55,y+Y*.82,9*E.lag,7*E.lag,'rgba(150,215,255,.95)');if(s>0||E.lag>.9)con(x+s*X*.62,y+Y+u*58,0,E.lag*(1-u*.35),()=>{f(S('M0 -22 C14 2 17 20 0 21 C-17 20 -14 2 0 -22 Z'),`rgba(130,205,250,${.95*(1-u)})`);el(-4,8,3,5,`rgba(255,255,255,${.8*(1-u)})`)})}}
let performance_t=0;
// TEXTURA suave (1-ene-2027): pelitos y costuras dentro de una forma, para que se vea más rico sin distraer
const pelitos=(p,pts,col,l=15,w=5)=>{g.save();g.clip(p);for(const[x,y,a=0]of pts)con(x,y,a,1,()=>li([[-l*.6,0],[0,l],[l*.6,0]],w,col));g.restore()};
const costura=(pts,col,w=4)=>{g.save();g.setLineDash([13,13]);li(pts,w,col);g.restore()};
const pliegue=(pts,col,w=9)=>li(pts,w,col);
// desplazamiento de una ceja: [fuera, medio, dentro]
const ecej=(E,s)=>{const z=E.asim*(s>0?26:-7);return[-E.bo-z*.6,-(E.bi+E.bo)*.55-z*1.15,-E.bi-z]};
// boca de cara humana o de zorro. Devuelve false si no hay emoción (el personaje dibuja la suya)
function bocaE(bx,by,o,E,esc,diente){
  if(!E.on||E.k<.25&&!Array.isArray(o.emo))return false;const habla=o.b!==undefined,b=o.b||[1,0],ab=habla?max(b[1],E.ab*.3*(b[1]>0?1:.9)):E.ab,w=40*esc*E.an*(habla?mix(1,b[0],.7):1),c=E.cu,N='#8c2233',L='#8a3a2a';
  if(E.O>.5&&!habla){const p=EL(bx,by+16*esc,24*esc*(.7+.3*ab),34*esc*ab);f(p,N);g.save();g.clip(p);el(bx,by+44*esc,22*esc,18*esc,'#ff8d8d');g.restore();return true}
  if(ab<.09){
    if(E.onda>.5){g.beginPath();for(let i=0;i<=16;i++){const x=bx-36*esc+i*4.5*esc,y=by+10*esc+sin(i*1.25+performance_t*16)*6*esc;i?g.lineTo(x,y):g.moveTo(x,y)}g.lineWidth=8*esc;g.lineCap=g.lineJoin='round';g.strokeStyle=L;g.stroke();return true}
    if(E.tuer>.5){li([[bx-24*esc,by+8*esc],[bx+6*esc,by+12*esc],[bx+36*esc,by-10*esc]],8*esc,L);return true}
    li([[bx-w*.9,by+8*esc-c*9*esc],[bx,by+8*esc+c*17*esc],[bx+w*.9,by+8*esc-c*9*esc]],8*esc,L);if(c<-1)li([[bx-9*esc,by+22*esc],[bx,by+26*esc],[bx+9*esc,by+22*esc]],5*esc,'rgba(138,58,42,.4)');return true}
  const h=(12+46*ab)*esc,cy=by-c*7*esc,p=S(`M${bx-w} ${cy} Q${bx} ${by+c*10*esc} ${bx+w} ${cy} Q${bx+w*.92} ${by+h} ${bx} ${by+h} Q${bx-w*.92} ${by+h} ${bx-w} ${cy} Z`);f(p,N);g.save();g.clip(p);el(bx,by+h,w*.72,h*.42,'#ff8d8d');if(diente==='zorro')f(S(`M${bx+w*.42} ${by-4} l10 20 l11 -22 Z`),'#fff');else if(c>1)f(RR(bx-w,by-14*esc,w*2,20*esc,6),'#fff');g.restore();
  if(c>1.3)for(const s of[-1,1])li([[bx+s*(w+1),cy+5],[bx+s*(w+9*esc),cy-4*esc],[bx+s*(w+7*esc),cy-11*esc]],5*esc,'rgba(138,58,42,.55)');return true}
const gota=(x,y,t,k)=>{if(k<.3)return;const u=(t*.8)%1;con(x,y+u*50,.15,k*1.1,()=>f(S('M0 -26 C16 0 18 20 0 22 C-18 20 -16 0 0 -26 Z'),`rgba(110,195,245,${1-u*.75})`))};
