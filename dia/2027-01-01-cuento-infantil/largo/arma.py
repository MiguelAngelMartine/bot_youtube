"""Junta el cuento largo: personajes y decorados del corto (codigo/dibujo.js) + piezas.js + escenas.js -> dibujo.js e index.html."""
import json,re
from pathlib import Path
L=Path(__file__).parent;s=(L.parent/"codigo/dibujo.js").read_text()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("for(let k=0;k<20;k++){const q=.9+k*2.7","for(let k=0;k<62;k++){const q=.9+k*2.7");r("if(t<33)con(-74,172","if(ABV)con(-74,172")
r("function mama(t){","let mama=function(t){");i=s.index("let mama=");j=s.index("\n",i);s=s[:j]+";"+s[j:]
r("fv(EL(20,300,104,190),CRE","f(EL(0,26,116,76),AZO);fv(EL(20,284,104,172),CRE");r("con(215,1090+ag+(L.hunde||0),0,1,()=>lobo({t,...L}));","g.save();{const k=new Path2D();k.rect(-900,-900,3000,2420);g.clip(k)}con(215,1090+ag+(L.hunde||0),0,1,()=>lobo({t,...L}));g.restore();")
r("con(252+sn,-98,0,nz,","o.den&&dient(o.den);con(252+sn,-98,0,nz,")
i=s.index("const camino=t=>");j=s.index("// el dormitorio con el lobo");s=s[:i]+s[j:]
i=s.index("const PL=[");j=s.index("const zarpas=");s=s[:i]+"//@@\n"+s[j:]
s=s.replace("//@@",(L/"piezas.js").read_text()+(L/"escenas.js").read_text());(L/"dibujo.js").write_text(s)
P=json.loads((L/"palabras.json").read_text());M=json.loads((L/"voz.json").read_text());LN=[[m["t0"],m["t1"]] for m in M];PW=[[[p[1],p[2]] for p in P if p[3]==i] for i in range(len(M))]
# rótulos: por frases, dos renglones como mucho
SUB=[]
for i,m in enumerate(M):
    W=[p for p in P if p[3]==i];tr=[];a=[]
    for k,p in enumerate(W):
        a.append(p);n=sum(len(q[0])+1 for q in a);fin=re.search(r"[.!?…]$",p[0]) and not re.search(r"^(que\.\.\.|Es\.\.\.|¡Uy)",p[0]);resto=sum(len(q[0])+1 for q in W[k+1:])
        if k==len(W)-1 or (fin and (n>12 or resto>30)) or (p[0].endswith(",") and n>20 and resto>14) or (n>34 and resto>12 and W[k+1][0] in("y","por","en","con","desde")):tr.append(a);a=[]
    for k,a in enumerate(tr):
        x=" ".join(q[0] for q in a);
        if len(x)>24:
            c=min((j for j,ch in enumerate(x) if ch==" "),key=lambda j:abs(j-len(x)/2)+(0 if x[j-1] in ",.!?" else 2)+(6 if re.search(r" (la|el|una|un|de|su|a|se|y|mi|tan|los)$"," "+x[:j]) else 0));x=x[:c]+"|"+x[c+1:]
        SUB.append([round(a[0][1]-.06,2),round(tr[k+1][0][1]-.08 if k+1<len(tr) else min(m["t1"]+.25,M[i+1]["t0"]-.02 if i+1<len(M) else 999),2),x])
(L/"index.html").write_text("<!doctype html><meta charset=utf-8><style>@font-face{font-family:Titan;src:url(TitanOne-Regular.ttf)}body{margin:0}</style><canvas id=c width=1080 height=1920></canvas><script>const PAL="+json.dumps(P,ensure_ascii=False)+",LN="+json.dumps(LN)+",PW="+json.dumps(PW)+",SUB="+json.dumps(SUB,ensure_ascii=False)+"</script><script src=dibujo.js></script>")
if __name__=="__main__":
    for q in SUB:print(*q)
