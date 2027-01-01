// ============ PLANOS NUEVOS (segundos del vídeo)
const redonda=(u,antes)=>{const r=som(u)*1350;if(r<1340){g.save();const k=new Path2D();k.rect(0,0,W,H);k.moveTo(W/2+r,H/2);k.arc(W/2,H/2,r,0,7,true);g.clip(k,'evenodd');antes();g.restore();g.beginPath();g.arc(W/2,H/2,r,0,7);g.lineWidth=26;g.strokeStyle='#fff';g.stroke()}};
const viejo=T=>{let i=CU.findIndex(p=>T<p.b);if(i<0)i=CU.length-1;const p=CU[i],va=j=>{KA=KO[min(j,KO.length-1)];CU[j].p(T);KA=[1,0,0,0]};va(i);if(i!==2&&i&&p.c&&T-p.a<.45)redonda((T-p.a)/.45,()=>va(i-1))};
// cara de Farolina en grande, en el dormitorio
// la cama con Migas dentro, para los planos en los que se ve al fondo
const camaMigas=(t,o={})=>{cama(t);con(215,1094,0,1,()=>lobo({t,or:[1.1,1.1],emo:['apuro',.8],quieto:1,sm:1,mir:[.9,0],...o}));colcha(t,40);zarpas(t,30);pies()};
const caraF=(t,o,z=1.95,cy=1120,mo)=>cam(1290,cy,z*.74,()=>{cuarto(t);camaMigas(t,mo);FX(t,1290,{cesta:0,...o},1.06,1735)});
const EXTRA=[
 // ¡Uy, uy, uy!: la cara de Farolina al sospechar
 {a:63.84,b:66.99,p(t){const U=[w(13,6),w(13,7),w(13,8)],uy=brinca(t,U),q=en(t,63.8,66.9);caraF(t,{emo:['sorpresa','duda',en(t,65.2,65.6)],b:h(t,13),quieto:1,lado:-1,mir:[.5,0],salto:uy*.3,cab:-.05+.05*sin(t*3)},mix(1.72,1.86,q),1080,{emo:['alegria',.6],or:[1.6,1.6]});uys(t,U,66.99)}},
 // se asusta: la cara quieta, para que dé tiempo a leerla
 {a:99.5,b:102.55,p(t){const k=en(t,99.6,100.3);caraF(t,{emo:['sorpresa','miedo',k],farolMano:1,mano:[60,mix(-380,-352,k)],lado:-1,mir:[mix(.7,.2,k),0]},mix(1.8,1.98,en(t,99.5,101)),1115)}},
 // ¿dónde está la abuela? Mira al niño y espera; en la ventana se la ve regando
 {a:102.55,b:106.85,p(t){ABV=1;const q=en(t,102.6,106.8),b=pulso(t,105.3,.5);cam(mix(1060,1075,q),mix(985,965,q),mix(.88,.93,q),()=>{cuarto(t);camaMigas(t);FX(t,1370,{cesta:0,farolMano:1,emo:['miedo','duda',en(t,102.6,103.2)],quieto:1,b:t<104.9?h(t,25):[1,0],mir:[-.62,.55],cab:-.1*b,mano:[150,-320],manoI:[mix(-118,-205,en(t,103,103.4)),mix(-292,-400,en(t,103,103.4))]},1.06,1800)})}},
 // ¡ahí está!: del susto a la alegría, y la señala
 {a:106.85,b:109.6,p(t){ABV=1;const k=en(t,106.9,107.25),s=sube(t,107.0,.5),q=en(t,106.9,109.5);cam(mix(1100,1115,q),mix(960,945,q),mix(.98,1.03,q),()=>{cuarto(t);camaMigas(t);FX(t,1370,{cesta:0,farolMano:1,emo:['miedo','alegria',k],b:h(t,26),mir:[mix(0,t<108.3?-.7:-.1,k),mix(0,t<108.3?-.7:0,k)],mano:[150,-320],manoI:[mix(-118,-222,s),mix(-292,-560,s)+sin(t*8)*10]},1.06,1760)})}},
 // qué vergüenza: se tapa los ojos y mira entre los dedos
 {a:136.2,b:139.42,p(t){ABV=0;const k=en(t,136.3,136.8),ta=en(t,136.9,137.25),mi=en(t,138.0,138.3)*(1-en(t,138.9,139.1)),q=en(t,136.2,139.3);dorm(t,[mix(440,420,q),mix(985,975,q),mix(1.18,1.3,q)],{gorro:0,ca:k,emo:['sorpresa','verguenza',k],or:[1,1],mir:[mi>.5?.7:0,mi>.5?0:.3],sinZ:1},30,null,()=>{for(const s of[-1,1]){const x=mix(s<0?60:380,(s<0?150:262)+s*mi*62,ta),y=mix(1196,918+mi*34,ta)+sin(t*3)*3;if(ta>0)li([[s<0?80:360,1240],[s<0?20:420,1090],[x,y+20]],60,AZ);pata(x,y,s*.25*ta,mix(1,1.3,ta))}})}},
 // «Ahora sí»: a Migas se le ilumina la cara
 {a:161.3,b:162.9,p(t){const k=en(t,162.15,162.5),q=en(t,161.3,162.9);cam(mix(470,460,q),mix(1010,990,q),mix(1.15,1.24,q),()=>{fachada(t,1,()=>con(725,1600,0,.99,()=>yaya({t,lado:-1,mir:[.75,.05],b:h(t,41),emo:['alegria',.7],quieto:1,sm:1})));con(235,1670,0,1,()=>migas({t,gorro:0,e:.98,meneo:2,mir:[.7,-.2],emo:['pena','alegria',k],quieto:k<.5}))})}},
 // el mordisco
 {a:165.35,b:166.85,p(t){const q=en(t,165.3,166.8);cam(560,mix(1080,1070,q),mix(1.12,1.2,q),()=>{huerto(t,420);con(480,1170,0,1,()=>lobo({t,gorro:0,or:[1,1],ca:.25,emo:'alegria',quieto:1,ci:1,b:[1,.1+.35*abs(sin(t*8))],cab:-.05+.05*sin(t*4),mano:[150+sin(t*4)*6,64],mord:1}));mantel();comelon(t,180,900,1)})}},
 // el secreto: el caracol llega por fin a la merienda
 {a:FINC,b:CARA,c:1,p(t){const q=en(t,167,169),x=mix(250,470,en(t,166.8,167.9)),co=t>168.25;cam(mix(500,540,q),1680,mix(1.5,1.6,q),()=>{huerto(t,420);con(0,-20,0,1,mantel);f(RR(-1400,1772,4600,700,0),'#5fae4f');for(let k=-7;k<18;k++)fl(300+k*66,1880+k%3*14,.8,['#ff7a9c','#fff','#ffb03b','#b58cf0'][(k+8)%4],t,k);caracol(x,1822,1.7,t,{quieto:t>167.9,feliz:co,come:co,lleva:co?null:()=>estrellita()});if(co){con(x+168,1752,.3+sin(t*9)*.05,1.25,()=>{g.save();const k=new Path2D();k.rect(-60,-60,120,120);k.arc(-40,4,20,0,7,true);g.clip(k,'evenodd');estrellita();g.restore()});comelon(t,x-120,1660,.5)}})}}];
const mantel=()=>{const p=S('M50 1330 Q540 1290 1030 1330 L1070 1760 Q540 1810 10 1760 Z');fv(p,'#fff',540,1540,560,.1,.12);g.save();g.clip(p);for(let k=0;k<9;k++)f(RR(20+k*126,1280,62,540,0),'rgba(240,100,90,.32)');for(let k=0;k<5;k++)f(RR(0,1330+k*100,1100,50,0),'rgba(240,100,90,.32)');g.restore();fv(EL(540,1330,492,44),'#fff',540,1330,500,.1,.08);fv(EL(530,1322,170,30),'#9fd3f2',530,1322,170);[[450,1300],[510,1292],[575,1296],[620,1304],[480,1270],[545,1264],[512,1240]].forEach(q=>galleta(q[0],q[1],1.05))};
const plano=t=>{const x=EXTRA.find(p=>t>=p.a&&t<p.b);if(!x)return viejo(TT(t));x.p(t);if(x.c&&t-x.a<.45)redonda((t-x.a)/.45,()=>EXTRA[EXTRA.length-2].p(t))};
const PL=[{a:0,b:9999,p(t){TN=t;
  if(t>=RI&&t<RF){const u=t-RI;ENCIENDE(u);if(u<.35){g.save();g.globalAlpha=1-u/.35;con(W/2,H/2,0,62,()=>galleta(0,0,1));g.restore()}}
  else if(t>=CARA){const u=t-CARA;APAGA(15+u);if(u<.45)redonda(u/.45,()=>EXTRA[EXTRA.length-1].p(t))}
  else{plano(t);if(t>=RF&&t<RF+.45)redonda((t-RF)/.45,()=>ENCIENDE(t-RI))}}}];
