import json,re
D='/home/miguel/bot_youtube/dia/2027-01-01-cuento-infantil/';p=D+'codigo/dibujo.js';s=open(D+'codigo/dibujo_prueba17s.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# la cesta, pieza suelta
i=s.index("li([[-62,62],[0,-62],[62,62]],11");j=s.index("el(0,-4,27,27,PI_)});",i);ces=s[i:j];s=s[:i]+"canasta();"+s[j:]
r("// ============ FAROLINA","const canasta=()=>{"+ces+"};\nconst farol=(t,q=.55)=>{const k=g.createRadialGradient(0,66,8,0,66,190);k.addColorStop(0,`rgba(255,214,110,${q+.1*sin(t*5)})`);k.addColorStop(1,'rgba(255,200,90,0)');g.fillStyle=k;g.fillRect(-200,-130,400,400);f(RR(-20,22,40,12,5),'#7a4a2b');fv(EL(0,66,42,37),'#ffe08a',0,66,50,.5,.12);for(const k of[-1,0,1])li([[k*20,38-abs(k)*-2],[k*34,66],[k*20,96]],3,'rgba(214,140,40,.6)');f(RR(-16,98,32,10,5),'#7a4a2b')};\nconst galleta=(x,y,e,m=0)=>con(x,y,0,e,()=>{g.save();if(m){const k=new Path2D();k.rect(-60,-60,120,120);k.arc(-26,-14,15,0,7,true);k.arc(-30,8,13,0,7,true);g.clip(k,'evenodd')}el(0,0,30,29,'#dc9b4e');el(-2,-3,24,22,'#e8ad63');[[-10,-8],[9,-10],[2,8],[-12,10],[14,8]].forEach(q=>el(q[0],q[1],4.5,4.5,'#6b3a1c'));g.restore()});\n// ============ FAROLINA")
# Farolina: farolillo en la mano
r("con(74,-338,sin(F+.5)*.25*am+sin(t*2)*.06,1,()=>{","if(!o.farolMano)con(74,-338,sin(F+.5)*.25*am+sin(t*2)*.06,1,()=>{")
r("if(cesta)con(M[0],M[1]","if(o.farolMano)con(M[0],M[1],sin(t*2.4)*.08,1.15,()=>{li([[0,0],[0,26]],6,'#5c3a28');farol(t,.75);el(0,-2,25,25,PI_)});\n  else if(cesta)con(M[0],M[1]")
# lobo: gorro suelto, nariz que crece, orejas caídas, sudor, brazo
i=s.index("    con(-2,-258,-.06+sin(t*1.5+1)*.02,.66,()=>{const d");j=s.index("\n",i);gor=s[i:j];s=s[:i]+"    if(gorro>0)con(-2,-258-quita*190,-.06+sin(t*1.5+1)*.02+quita*.5,.66,()=>gorrito(t));"+s[j:]
cu=gor[gor.index("()=>{")+5:gor.rindex("});")]
r("const AZ='#6d8fbf'","const gorrito=t=>{"+cu+"};\nconst AZ='#6d8fbf'")
r("ol=0,asoma=0}=o","ol=0,gorro=1,quita=0,nz=1,ca=0,pup=1}=o")
r("ore(-88,-.2,or[0],0);ore(74,.16,or[1],.3);","ore(-88-ca*34,-.2-ca*1.45,or[0],0);ore(74+ca*34,.16+ca*1.45,or[1],.3);")
r("fv(EL(252+sn,-98,44,35),'#221a33',252+sn,-98,46,.1,0);el(238+sn,-112,13,8,'rgba(255,255,255,.75)',-.4);","con(252+sn,-98,0,nz,()=>{fv(EL(0,0,44,35),'#221a33',0,0,46,.1,0);el(-14,-14,13,8,'rgba(255,255,255,.75)',-.4)});")
r("ojo(-52,-160,37,44,","ojo(-52,-160,37*pup,44*pup,");r("ojo(44,-166,37,44,","ojo(44,-166,37*pup,44*pup,")
r("li([[14,-226-ceja*22],[56,-238-ceja*14],[92,-212]],16,'#35507c')});","li([[14,-226-ceja*22],[56,-238-ceja*14],[92,-212]],16,'#35507c');if(o.sudor){const k=(t*.9)%1;con(-122,-190+k*70,.2,1,()=>f(S('M0 -26 C16 0 18 20 0 22 C-18 20 -16 0 0 -26 Z'),`rgba(120,200,245,${1-k*.7})`))}});")
r("k<4;k++)li([[k*46-10,0],[k*42+8,150]],15,'#8fd48f');g.restore()}","k<4;k++)li([[k*46-10,0],[k*42+8,150]],15,'#8fd48f');g.restore();\n  if(o.mano){li([[-96,150],[-40,250],o.mano],66,AZ);fv(EL(o.mano[0],o.mano[1],44,38),AZ,o.mano[0],o.mano[1],50);galleta(o.mano[0]+26,o.mano[1]-26,1.35,o.mord)}}\nconst cola=(t,v=1)=>con(0,0,sin(t*4.2)*.16*v,1,()=>{const d=sin(t*4.2-.9)*34*v,p=S(`M-38 20 C-130 -110 ${-150+d} -300 ${-40+d} -430 Q${0+d} -476 ${44+d} -426 C${140+d} -290 110 -110 44 20 Z`);fv(p,AZ,0,-210,240);g.save();g.clip(p);f(S(`M-200 -300 L${-96+d} -268 L${-62+d} -310 L${-20+d} -262 L${26+d} -312 L${66+d} -264 L${110+d} -306 L240 -290 L240 -520 L-200 -520 Z`),AZO);g.restore();[[-52,-90],[18,-130],[-30,-190],[44,-210]].forEach(q=>li([[q[0]-13,q[1]],[q[0],q[1]+15],[q[0]+13,q[1]]],6,'rgba(50,80,130,.35)'))});")
# la abuela de cuerpo entero
yaya='''// ============ LA ABUELA (pies en 0,0)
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
'''
r("// ============ DECORADOS",yaya+"// ============ DECORADOS")
r("con(-74,172,0,.74,()=>abuela(t));","if(t<33)con(-74,172,0,.74,()=>abuela(t));")
i=s.index("const PL=[");j=s.index("const zarpas=")
s=s[:i]+open(D+'codigo/escenas.js').read()+s[j:]
r("if(i&&i<3&&t-p.a<.45)","if(i&&p.c&&t-p.a<.45)")
open(p,'w').write(s)
L=json.load(open(D+'shorts/escena_1_normal.json'));W=json.load(open(D+'shorts/palabras.json'));P=[]
for w,a,b in W:
    q=min(L,key=lambda l:0 if l['t0']-.1<=(a+b)/2<=l['t1']+.1 else min(abs(a-l['t0']),abs(b-l['t1'])));a=max(a,q['t0']);P.append([w,round(a,2),round(max(b,a+.25),2)])
SUB=[[0,2.8,'¡Hay un lobo en la cama|de la abuela!'],[3.1,5.3,'Farolina no lo sabe.'],[5.5,8.85,'Le trae galletas|desde la casa de al lado.'],[9.2,11.1,'¡Qué orejas tan largas!'],[11.3,13.3,'¡Uy, uy, uy,|aquí pasa algo!'],[13.5,16.4,'Son para oírte mejor.'],[16.7,18.15,'¡Qué nariz tan negra!'],[18.25,20.5,'¡Uy, uy, uy,|aquí pasa algo!'],[20.7,23.55,'Es para oler tus galletas.'],[23.9,25.5,'¡Qué cola tan peluda!'],[25.65,27.9,'¡Uy, uy, uy,|aquí pasa algo!'],[28.1,29.05,'¿Cola?'],[29.1,30.4,'¿Qué cola?'],[30.75,32.5,'Farolina no se queda.'],[32.65,36,'Corre al huerto|y se lo cuenta a la abuela.'],[36.35,37.75,'La abuela entra…'],[37.8,40.3,'…y el lobo se quita el gorro.'],[40.6,41.6,'Perdón.'],[41.7,44.2,'Solo quería una galleta.'],[44.5,46.8,'Y meriendan|los tres juntos.'],[47,49.2,'Si algo te parece raro,'],[49.3,51.7,'díselo a un mayor|que te cuide.'],[52,54.5,'¿Y tú, a quién|se lo dirías?']]
h=open(D+'codigo/index.html').read();h=re.sub(r"<script>const PAL=.*?</script>",lambda m:'<script>const PAL='+json.dumps(P,ensure_ascii=False)+',SUB='+json.dumps(SUB,ensure_ascii=False)+'</script>',h,count=1,flags=re.S);open(D+'codigo/index.html','w').write(h)
