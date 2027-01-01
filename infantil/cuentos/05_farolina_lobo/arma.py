"""Episodio 1 definitivo: reajusta las escenas aprobadas a las voces nuevas, les pone emoción y añade los planos nuevos. Deja index.html, dibujo.js y tiempos.json."""
import json,re,sys
from pathlib import Path
A=Path(__file__).parent;R=A.parents[2];sys.path[:0]=[str(R/"infantil/estudio"),str(R/"dia/2027-01-01-cuento-infantil/largo")];import pagina
O=R/"dia/2027-01-01-cuento-infantil/largo";V0=json.loads((O/"voz.json").read_text());V=json.loads((A/"voz.json").read_text());P=json.loads((A/"palabras.json").read_text())
MI=lambda i:i if i<24 else i+3 if i<32 else i+4
RI,RF=6.47,11.67          # ritual del farolillo
FINC,CARA,FIN=166.85,169.3,174.3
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
r(41,"T.forEach((a,i)=>{if","caracol(mix(640,760,en(t,135,139.7)),1728,1.15,t,{lleva:()=>estrellita()});T.forEach((a,i)=>{if")
r(2,"if(t<T0+.35){","if(0){")
js="const AN="+json.dumps([[round(a,3),round(b,3)] for a,b in AN])+f",RI={RI},RF={RF},FINC={FINC},CARA={CARA};\n"+"""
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
        if len(x)>24:
            c=min((j for j,ch in enumerate(x) if ch==" "),key=lambda j:abs(j-len(x)/2)+(0 if x[j-1] in ",.!?" else 2)+(6 if re.search(r" (la|el|una|un|de|su|a|se|y|mi|tan|los)$"," "+x[:j]) else 0));x=x[:c]+"|"+x[c+1:]
        SUB.append([round(a[0][1]-.06,2),round(tr[k+1][0][1]-.08 if k+1<len(tr) else min(m["t1"]+.25,V[i+1]["t0"]-.02 if i+1<len(V) else 999),2),x])
pagina.monta(A,{"PAL":P,"LN":LN,"PW":PW,"SUB":SUB})
