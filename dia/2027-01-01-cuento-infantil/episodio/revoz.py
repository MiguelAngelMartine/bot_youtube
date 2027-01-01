"""Voces limpias y narradora nueva en el episodio 1, cada frase en su mismo segundo: la imagen no cambia. Deja voz.wav y voz.json."""
import sys,json,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
A=Path(__file__).parent;R=A.parents[2];sys.path.insert(0,str(R/"infantil/estudio"));import reparto as Q,numpy as np,soundfile as sf
S=Q.S;L=json.loads((A.parent/"shorts/escena_3.json").read_text())["lineas"];M=json.loads((A.parent/"largo/voz.json").read_text());assert [l["di"] for l in L]==[m["di"] for m in M]
with ThreadPoolExecutor(5) as e:Y=list(e.map(lambda l:Q.una(l,Q.VOCES[{"LOBO":"MIGAS"}.get(l["quien"],l["quien"])]),L))
x=np.zeros(int(155*S));T=[]
for i,(m,y) in enumerate(zip(M,Y)):
    d=m["t1"]-m["t0"];h=(M[i+1]["t0"] if i+1<len(M) else 150)-m["t0"]-.12;k=len(y)/S/d;k=k if k>1 else max(k,.88)   # que dure como la antigua
    if len(y)/S/k>h:k=len(y)/S/h
    if abs(k-1)>.02:
        sf.write(A/"_a.wav",y,S);subprocess.run([Q.C.FF,"-y","-loglevel","error","-i",str(A/"_a.wav"),"-af",f"atempo={k:.4f}",str(A/"_b.wav")],check=True);y=sf.read(A/"_b.wav")[0]
    if not .87<k<1.18:print("  ritmo",round(k,2),m["quien"],m["di"])
    a=int(m["t0"]*S);x[a:a+len(y)]+=y;T.append(dict(m,t1=round(m["t0"]+len(y)/S,3)))
[(A/f).unlink(missing_ok=True) for f in("_a.wav","_b.wav")];sf.write(A/"voz.wav",x/abs(x).max()*.9,S);(A/"voz.json").write_text(json.dumps(T,ensure_ascii=False));print("voz lista")
