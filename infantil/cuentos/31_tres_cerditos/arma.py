"""Cuento 31: junta escenas, voz, palabras y subtítulos. Deja index.html y dibujo.js."""
import json,re,sys
from pathlib import Path
A=Path(__file__).parent;R=A.parents[2];sys.path[:0]=[str(R/"infantil/estudio"),str(A)];import pagina
from tiempos import *
V=json.loads((A/"voz.json").read_text());P=json.loads((A/"palabras.json").read_text())
LN=[[m["t0"],m["t1"]] for m in V];PW=[[[p[1],p[2]] for p in P if p[3]==i] for i in range(len(V))];SUB=[]
def monta():
    for i,m in enumerate(V):
        W=[p for p in P if p[3]==i];tr=[];a=[]
        for k,p in enumerate(W):
            a.append(p);n=sum(len(q[0])+1 for q in a);fin=re.search(r"[.!?]$",p[0]) and not p[0].endswith("...");resto=sum(len(q[0])+1 for q in W[k+1:])
            if k==len(W)-1 or (fin and (n>14 or resto>30)) or (n>34 and resto>12):tr.append(a);a=[]
        for k,a in enumerate(tr):SUB.append([round(a[0][1]-.06,2),round(tr[k+1][0][1]-.08 if k+1<len(tr) else min(m["t1"]+.3,V[i+1]["t0"]-.02 if i+1<len(V) else 999),2)," ".join(q[0] for q in a)])
    for s in SUB:   # un corte más natural que el automático
        if s[2].endswith("hicieron sus"):s[2]="Un día, tres cerditos";c=V[2];k=[p for p in P if p[3]==2];s[1]=round(k[4][1]-.08,2);SUB[SUB.index(s)+1][0]=round(k[4][1]-.06,2);SUB[SUB.index(s)+1][2]="hicieron sus casas en el valle."
    (A/"escenas.js").write_text(f"const RI={RI},RF={RF},CARA={CARA};\n"+(A/"planos.js").read_text());pagina.monta(A,{"PAL":P,"LN":LN,"PW":PW,"SUB":SUB},["cerditos.js"])
if __name__=="__main__":
    monta()
    for i in(0,1,5,13,18,25,26,27,28,31,32,38,44):print(i,[(p[0],p[1]) for p in P if p[3]==i])
    print(*[x for x in SUB if len(x[2])>42],sep="\n")
