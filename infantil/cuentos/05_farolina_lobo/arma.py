"""Episodio 1 definitivo: reajusta las escenas aprobadas a las voces nuevas, les pone emoción y añade los planos nuevos. Deja index.html, dibujo.js y tiempos.json."""
import json,re,sys
from pathlib import Path
A=Path(__file__).parent;R=A.parents[2];sys.path[:0]=[str(R/"infantil/estudio"),str(R/"dia/2027-01-01-cuento-infantil/largo")];import pagina
O=R/"dia/2027-01-01-cuento-infantil/largo";V0=json.loads((O/"voz.json").read_text());V=json.loads((A/"voz_base.json").read_text());P=json.loads((A/"palabras_base.json").read_text())   # reloj de la voz base; las pausas las pone tiempos.py
MI=lambda i:i if i<24 else i+3 if i<32 else i+4
RI,RF=6.47,11.67          # ritual del farolillo
sys.path.insert(0,str(A));from tiempos import real,REL
FINC,CARA=166.85,169.3;FIN=round(real(174.3),2)
# --- reloj: (segundo nuevo, segundo antiguo)
AN=[(0,0)]
for i,m in enumerate(V0):
    n=V[MI(i)]
    if i==2:AN+=[(RI,7.35),(RF,7.35)]
    if i==24:AN+=[(99.45,95.3),(109.6,95.35)]
    if i==32:AN+=[(136.2,121.04),(139.42,121.05)]
    AN+=[(n["t0"],m["t0"]),(n["t1"],m["t1"])]
AN=AN[:1]+AN[2:] if AN[1]==(0,0) else AN
AN+=[(FINC,150.0),(FINC+100,250.0)]
assert all(a[0]<b[0] and a[1]<=b[1] for a,b in zip(AN,AN[1:])),[x for x in zip(AN,AN[1:]) if not(x[0][0]<x[1][0] and x[0][1]<=x[1][1])]
def nuevo(t):
    for (a,x),(b,y) in zip(AN,AN[1:]):
        if x<=t<y:return a+(t-x)*(b-a)/(y-x)
# --- emoción de cada escena antigua: F Farolina, D Migas en la cama, L Migas medio cuerpo, M Migas entero, Y abuela, N mamá
Q="quieto:1,sm:1,"
EMO={0:[("D","['sorpresa',en(t,.95,1.3)]","b:[1,0],")],1:[("D","['duda','alegria',en(t,5.3,5.8)]",Q+"b:[1,0],")],2:[("F","['alegria',.8]",Q),("N","['alegria',.5]",Q)],3:[("N","['alegria',.6]",Q)],6:[("L","'alegria'",Q)],
7:[("M","['alegria','pena',en(t,w(6,4)-.1,w(6,4)+.3)]",Q)],8:[("F","'alegria'",Q),("L","['sorpresa','alegria',en(t,32,32.5)]",Q),("N","['alegria',.5]",Q)],9:[("M","['duda','alegria',en(t,w(8,3)-.1,w(8,3)+.3)]","")],10:[("Y","['alegria',.5]",Q),("M","['apuro',.9]",Q)],
11:[("M","['apuro',.8]",Q)],12:[("M","['alegria',.8]",Q),("D","['alegria','apuro',en(t,w(11,11)-.1,w(11,11)+.4)]",Q)],13:[("F","['alegria',.8]",Q)],14:[("F","['alegria',.8]",Q)],
15:[("D","['alegria',.5]",Q),("F","['alegria','duda',en(t,w(13,2)-.1,w(13,2)+.3)]",Q)],16:[("D","['alegria',.7]",Q)],17:[("F","['sorpresa',.8]",Q),("D","['alegria',.5]",Q)],18:[("D","['alegria',.9]",Q)],
19:[("F","['sorpresa','duda',en(t,w(17,3),w(17,3)+.4)]",Q),("D","['alegria','apuro',en(t,72.2,72.8)]",Q)],20:[("D","'apuro'",Q)],21:[("F","['sorpresa',.8]",Q),("D","['apuro',.6]",Q)],22:[("D","['alegria','apuro',en(t,82,82.5)]",Q)],
23:[("F","['sorpresa','duda',en(t,w(21,4)-.1,w(21,4)+.4)]",Q),("D","'apuro'",Q)],24:[("D","'apuro'",Q)],25:[("F","t<95.33?'duda':['alegria',.55]",Q),("L","['apuro',.9]",Q)],26:[("F","['apuro',.6]",Q),("D","['apuro',.8]",Q)],
27:[("F","['apuro',.6]",Q)],28:[("F","['apuro',.6]",Q)],29:[("F","['miedo',.8]",Q),("Y","['sorpresa',en(t,105.5,105.9)*.8]",Q)],30:[("F","['miedo','alegria',en(t,108,108.9)*.75]",Q),("Y","['alegria',.35]",Q)],
31:[("F","['miedo',.75]",Q)],32:[("F","['miedo',.7]",Q),("Y","['duda',.85]",Q)],33:[("D","'miedo'",Q)],34:[("Y","['enfado',.5]",Q),("F","['duda',.9]",Q)],35:[("D","['miedo','sorpresa',en(t,w(31,4)+.35,w(31,4)+.6)]",Q)],
36:[("D","'tristeza'",Q)],37:[("D","'pena'",Q),("F","['pena',.6]",Q)],38:[("M","['alegria',.35]",Q)],39:[("M","'pena'",Q),("Y","['alegria',.4]",Q)],40:[("M","['pena',.7]",Q),("F","['alegria',.4]",Q)],
41:[("M","['apuro',.45]",Q)],42:[("M","['pena',.55]",Q),("F","['alegria',.8]",Q),("Y","['alegria',.4]",Q)],43:[("M","'alegria'","quieto:1,"),("F","'alegria'",Q),("Y","['alegria',.7]",Q)],44:[("F","'alegria'",Q),("Y","['alegria',.7]",Q),("N","['alegria',.7]",Q),("L","'alegria'",Q)]}
PAT={"F":r"(?:farolina\(\{t,|FX\(t,[^{]*?\{)","D":r"dorm\(t,[^{]*?\{","L":r"lobo\(\{t,","M":r"migas\(\{t,","Y":r"(?:yaya\(\{t,|FY\(t,[^{]*?\{)","N":r"madre\(\{t,"}
e=(O/"escenas.js").read_text();i=e.index("const PL=[");j=e.index("function FY(");k=e.index("// la ventana de la cocina, desde fuera");cu=e[i+len("const PL=["):j].rstrip();ve=e[k:]
assert cu.endswith("];");cu=cu[:-2];L=re.split(r"\n(?= \{a:)",cu);ca=[x for x in L if x.startswith(" {a:")];assert len(ca)==46,len(ca)
def pon(s,q):
    for c,em,x in q:
        s,n=re.subn(PAT[c],lambda m:m[0]+f"emo:{em},{x}",s);assert n,(c,s[:80])
    return s
for n,q in EMO.items():
    if n==8:continue
    ca[n]=pon(ca[n],q)
ve=pon(ve,EMO[8])
# el caracol, en las escenas de siempre
def r(n,a,b):
    assert ca[n].count(a)==1,(n,ca[n].count(a),a);ca[n]=ca[n].replace(a,b)
r(14,"flores(t,80)})","{const c=en(t,54.35,54.85),s=en(t,55.15,55.5);caracol(mix(560,600,en(t,54,55)),1612,1.15,t,{feliz:s>.9,lleva:s>=1?()=>estrellita():null});if(t>54.35&&s<1)con(mix(mix(790,690,c),584,s),mix(mix(1380,1592,c*c),1485,s)-sin(PI*s)*40,c*5,1.15,()=>estrellita())}flores(t,80)})")
r(25,"b:[.5,t<95.2?.25:.45],","")
r(29,"b:t>106?[.55,.6]:[1,0],","")
r(27,"FX(t,px,","caracol(1180-(t-99.9)*640,1688,1.3,t,{lleva:()=>estrellita()});FX(t,px,")
r(41,"T.forEach((a,i)=>{if","caracol(mix(640,760,en(t,135,139.7)),1652,1.15,t,{lleva:()=>estrellita()});T.forEach((a,i)=>{if")
r(2,"if(t<T0+.35){","if(0){")
# --- horizontal (1-ene-2027): encuadre de cada plano [zoom, dx, dy, personajes de la derecha] y retoques de sitio
KO={0:[.74,230,60,0],1:[.74,190,60,0],2:[.76,60,60,0],3:[.72,40,-10,0],4:[.76,0,110,0],5:[.76,90,10,0],6:[.74,0,0,0],7:[.7,0,30,0],8:[.74,20,20,0],9:[.78,60,-60,0],10:[.76,60,30,0],11:[.76,120,-30,0],12:[.76,150,110,0],13:[.68,0,40,0],14:[.68,60,30,0],
15:[.77,220,130,330],16:[.74,200,80,0],17:[.77,210,120,330],18:[.74,150,60,0],19:[.77,220,100,330],20:[.74,160,50,0],21:[.77,210,120,330],22:[.74,170,50,0],23:[.79,210,120,330],24:[.76,160,100,0],25:[.74,360,-20,420],26:[.77,210,130,330],27:[.7,0,30,0],28:[.78,60,150,0],29:[.71,20,-75,0],30:[.72,20,-10,0],
31:[.8,230,110,300],32:[.69,200,0,250],33:[.74,170,50,0],34:[.67,190,20,250],35:[.8,190,40,0],36:[.74,180,50,0],37:[.77,230,110,280],38:[.76,210,70,0],39:[.74,160,90,0],40:[.77,230,110,0],41:[.76,130,20,0],42:[.72,90,10,0],43:[.72,90,10,0],44:[.88,0,20,0]}
r(1,"mix(1500,560,en(t,5.35,6.1))","mix(2100,1180,en(t,5.35,6.1))");r(1,"mix(gx+190,540,gr),mix(820+sin(t*4)*14,960,gr)","mix(gx+190,960,gr),mix(470+sin(t*4)*14,540,gr)")
for n,x in((4,"tierra(t,x);casa"),(28,"huerto(t,260+u*60)")):
    assert ca[n].count(x)==1;ca[n]=ca[n].replace(x,"cam(540,960,1,()=>{"+x);z=ca[n];j=z.rindex("}},");ca[n]=z[:j]+"})"+z[j:]
r(4,"casa(300-x,1420,'#fff0d2','#ef7a5a',0);","casa(300-x,1420,'#fff0d2','#ef7a5a',0);")
r(10,"if(t>38.9){const x=mix(1230,120,(t-38.9)/3.3)","{const x=mix(1950,300,(t-37.85)/4.3)")
r(23,"con(655,1640","con(915,1590")
r(25,"con(-330,0,0,1","con(0,0,0,1");r(26,"mix(790,1500,an*an)","mix(790,1900,an*an)");r(28,"mix(40,410,u)","mix(-450,410,u)")
r(32,"con(-90,0,0,1","con(0,0,0,1")
r(34,"cuarto(t);FX","cuarto(t);cama(t);con(215,1160,0,1,()=>lobo({t,emo:'miedo',quieto:1,or:[1,1],mir:[.9,-.2],sudor:1}));colcha(t,165);zarpas(t,155);pies();FX")
r(40,"mix(640,1420,u)","mix(700,2150,u)");r(40,"(t-132.8)*1.15","(t-132.8)*1.7")
r(41,"[420,340,420][i]","[660,625,660][i]");r(41,"[300,545,790][i]","[1000,1290,1580][i]")
assert ve.count("f(RR(-300,-300,1700,2400,0)")==1 and ve.count("for(let k=0;k<22;k++)f(RR((k*263)%1200-60")==1 and ve.count("f(RR(-300,1640,1700,500,0)")==1
# la pared de fuera de la cocina, a lo ancho, con arbustos a los lados
ve=ve.replace("f(RR(-300,-300,1700,2400,0)","f(RR(-1400,-300,4600,2400,0)").replace("for(let k=0;k<22;k++)f(RR((k*263)%1200-60","for(let k=0;k<56;k++)f(RR((k*263)%3300-1100").replace("f(RR(-300,1640,1700,500,0),'#79c561');","f(RR(-1400,1640,4600,700,0),'#79c561');arbusto(-420,1690,1.5,t);arbusto(1640,1700,1.4,t);for(const x of[-640,-180,1330,1840])fl(x,1700,1.8,['#ff7a9c','#fff'][abs(x)%3?1:0],t,x);")
# --- mejoras del equipo de revisión (1-ene-2027)
r(3,"cocina(t,1)","cocina(t,1,1)");KO[4]=[.95,0,70,0]
r(9,"con(400,2060,0,1","con(250,1900,0,1")
r(10,"el(650+mx*1.04,1700+my*1.04,0,0,PI_)","if(co>.28&&co<.78)for(const[a,b]of[[-25,-22],[-29,-8],[24,-14]])el(650+mx*1.04+a,1700+my*1.04+b,10,14,PI_)")
r(18,"con(430+sw*245,1262+cos(t*5.8)*10,sw*-.18,1.35,()=>{canasta();vaho(0,-10,t,3,.8)})","{const M=[168+sw*62,-450+cos(t*5.8)*8];FX(t,1010-sw*70,{emo:['curiosa',.9],quieto:1,sm:1,lado:-1,incl:sw*.05,mir:[.8,0],mano:M,manoI:[-150,-300]},1.06,1735);vaho(1010-sw*70-M[0]*1.06,1735+M[1]*1.06-30,t,3,.7)}");KO[18]=[.74,170,85,0]
r(23,"()=>con(555,1330+(1-s)*480,-.02,1.08,()=>cola(t))","()=>{g.save();const k=new Path2D();k.rect(-900,-900,3000,2460);g.clip(k);con(555,1330+(1-s)*480,-.02,1.08,()=>cola(t));g.restore()}")
r(23,"con(915,1590,0,1.05,canasta);","")
for n,a,b in((17,"['sorpresa',.8]","'curiosa'"),(19,"['sorpresa','duda',en(t,w(17,3),w(17,3)+.4)]","'sospecha'"),(21,"['sorpresa',.8]","'seria'"),(23,"['sorpresa','duda',en(t,w(21,4)-.1,w(21,4)+.4)]","'preocupada'"),(25,"t<95.33?'duda':['alegria',.55]","t<95.33?'preocupada':['alegria',.5]")):r(n,a,b)
KO[16]=[.84,110,60,0];KO[20]=[.86,90,50,0];KO[22]=[.84,100,50,0];KO[24]=[.84,90,80,0]
# la carrera, por el huerto de la abuela, al lado de la casa
assert "tierra(t,x);senda(t,x);" in ca[27];ca[27]=ca[27].replace("tierra(t,x);senda(t,x);","con(-(t-99.5)*330,0,0,1,()=>huerto(t,300));").replace("caracol(1180-(t-99.9)*640,1688,1.3,t","caracol(1250-(t-99.5)*330,1700,1.3,t").replace("flores(t,x);mariposa","mariposa")
# la abuela no tapa a Farolina
r(29,"FX(t,345,","FX(t,290,");r(29,"FY(t,790,","FY(t,830,");r(30,"mix(345,520,d)","mix(290,430,d)");r(30,"mix(790,740,d)","mix(830,790,d)")
r(31,"mix(1620,1030,en(t,110.2,111.7))","mix(1690,1120,en(t,110.2,111.7))");r(32,"FX(t,1060,","FX(t,1130,");r(34,"FX(t,1030,","FX(t,1120,")
r(35,"s=sube(t,119,.5)","s=1");KO[34]=[.61,120,-10,250];KO[32]=[.66,140,0,250]
# arreglar la cama y devolver el gorro: las dos siguen ahí, a la derecha
LAS="FX(t,%d,{emo:['alegria',.35],quieto:1,sm:1,lado:-1,cesta:0,mir:[.8,.05]},.9,1690);"
r(38,"sombra(690,1725,230)",LAS%1480+"FY(t,1180,{emo:['alegria',.4],quieto:1,sm:1,lado:-1,mir:[.8,.1],cab:.03*sin(t*2)},1.0,1690);sombra(600,1725,230)");r(38,"con(690,1725","con(600,1725")
r(39,"sombra(340,1725,230)",LAS%1350+"sombra(340,1725,230)");r(39,"FY(t,870,","FY(t,975,");r(39,".6,()=>gorrito",".84,()=>gorrito");r(39,"[mix(200,258,s),mix(260,90,s)]","[mix(200,262,s),mix(200,-60,s)]")
ca[40]=ca[40].replace("FX(t,210,{","FX(t,1400,{lado:1,").replace("cesta:0","cesta:1").replace("FY(t,430,{","FY(t,1160,{lado:u>.35?1:-1,emo:['alegria',.5],quieto:1,sm:1,manoI:u>.35?null:[-150,-300],mano:u>.35?[236,-470]:[140,-290],").replace("},.9,1660)","},.9,1660)").replace("x=mix(700,2150,u)","x=mix(560,2250,u)");KO[40]=[.76,200,80,0]
r(41,"caracol(mix(640,760,en(t,135,139.7)),1652,","caracol(mix(640,790,en(t,135,139.7)),1606,");r(41,"[1000,1290,1580][i]","[915,1190,1460][i]");r(41,"[660,625,660][i]","[690,600,690][i]")
r(42,"con(mix(790,900,sa),mix(1598,1690,sa),0,mix(.74,.8,sa)","con(mix(845,930,sa),mix(1610,1690,sa),0,mix(.74,.8,sa)");r(42,"lado:-1,cesta:0,and:sa","lado:-1,cesta:1,and:sa");r(42,"const pu=t>141.5;","caracol(mix(mix(790,1080,en(t,139.72,140.25)),1230,en(t,140.2,143.78)),1606+20*en(t,140,141),1.15,t,{lleva:()=>estrellita()});const pu=t>141.5;")
# Migas sale por detrás de las dos, sin taparles la cara
z=ca[40];i=z.index("FX(t,1400");j=z.index("const x=mix(560,2250,u)");k=z.rindex("})}},");ca[40]=z[:i]+z[j:k]+";"+z[i:j]+z[k:];r(40,"sombra(x,1760,230);con(x,1760,","sombra(x,1625,230);con(x,1625,")
r(32,"con(215,1275,0,1,()=>lobo({t,or:[1,1]}));","hasta(1520,()=>con(215,1275,0,1,()=>lobo({t,or:[1,1]})));")
r(27,"mariposa(px+150+sin(t*5)*30,700+sin(t*7)*40","mariposa(px+440+sin(t*5)*30,560+sin(t*7)*40");r(24,"li([[345,1205],[470,1180],[x,y]],60,AZ)","li([[345,1205],[470,1180],[x,y]],74,AZO);li([[345,1205],[470,1180],[x,y]],60,AZ)")   # detalles leves de la última revisión
r(27,"caracol(1250-(t-99.5)*330,1700,","caracol(1250-(t-99.5)*330,1775,")
r(22,"mix(1500,1062,ce)","1062");r(25,"lado:t<95.4?1:-1","lado:1");r(25,"[.8,-.05]","[-.45,-.05]")
for n in range(15,27):ca[n]=ca[n].replace("ABV=1;","")   # en las bromas, la abuela no sale; aparece en «¿dónde está la abuela?»
for a,b in(("con(330,mix(2250,1740,s),-.1,1.05","con(-60,mix(2250,1560,s),-.06,1.05"),("con(770,1560,0,1,()=>madre","con(790,1600,0,1.18,()=>madre")):
    assert ve.count(a)==1,a;ve=ve.replace(a,b)
js="const REL="+json.dumps([[round(a,4),round(b,4)] for a,b in REL])+";let TR=0;const VB=t=>{for(let i=1;i<REL.length;i++)if(t<REL[i][0]){const[a,x]=REL[i-1],[b,y]=REL[i];return x+(t-a)*(y-x)/(b-a)}return t};\nconst KO="+json.dumps([KO[i] for i in range(45)])+",AN="+json.dumps([[round(a,3),round(b,3)] for a,b in AN])+f",RI={RI},RF={RF},FINC={FINC},CARA={CARA};\n"+"""
// reloj del cuento: del segundo nuevo al de la escena original
const TT=t=>{for(let i=1;i<AN.length;i++)if(t<AN[i][0]){const[a,x]=AN[i-1],[b,y]=AN[i];return x+(t-a)*(y-x)/(b-a)}return 250};
let TN=0;const MI=i=>i<24?i:i<32?i+3:i+4,wo=(i,k)=>TT(PW[MI(i)][k][0]),ho=(t,i)=>h(TN,MI(i));
const CU=((w,h)=>{const T0=7.35;const L=["""+"\n".join(ca)+"\n];\n"+ve+"""
return L})(wo,ho);
"""+(A/"planos.js").read_text()
(A/"escenas.js").write_text(js)
# --- rótulos
LN=[[m["t0"],m["t1"]] for m in V];PW=[[[p[1],p[2]] for p in P if p[3]==i] for i in range(len(V))];SUB=[]
for i,m in enumerate(V):
    W=[p for p in P if p[3]==i];tr=[];a=[]
    for k,p in enumerate(W):
        a.append(p);n=sum(len(q[0])+1 for q in a);fin=re.search(r"[.!?…]$",p[0]) and not re.search(r"^(que\.\.\.|Es\.\.\.|¡Uy)",p[0]);resto=sum(len(q[0])+1 for q in W[k+1:])
        if k==len(W)-1 or (fin and (n>12 or resto>30)) or (p[0].endswith(",") and n>20 and resto>14) or (n>34 and resto>12 and W[k+1][0] in("y","por","en","con","desde")):tr.append(a);a=[]
    for k,a in enumerate(tr):
        x=" ".join(q[0] for q in a)
        if len(x)>48:
            c=min((j for j,ch in enumerate(x) if ch==" "),key=lambda j:abs(j-len(x)/2)+(0 if x[j-1] in ",.!?" else 2)+(6 if re.search(r" (la|el|una|un|de|su|a|se|y|mi|tan|los)$"," "+x[:j]) else 0));x=x[:c]+"|"+x[c+1:]
        SUB.append([round(a[0][1]-.06,2),round(tr[k+1][0][1]-.08 if k+1<len(tr) else min(m["t1"]+.25,V[i+1]["t0"]-.02 if i+1<len(V) else 999),2),x])
SUB=[[round(real(a),2),round(min(real(b),real(b-.25)+.3) if x.startswith("Mamá la") else real(b),2),x] for a,b,x in SUB]
pagina.monta(A,{"PAL":P,"LN":LN,"PW":PW,"SUB":SUB})
