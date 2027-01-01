"""Une las voces del cuento con la canción en su sitio y recorta los silencios largos de dentro de las frases.
  python infantil/une_voz.py <carpeta shorts> <n> <orden.json> <cancion.wav> <salida.wav>   -> salida.wav + salida.json (tiempos de cada línea)"""
import json,sys
from pathlib import Path
import numpy as np,soundfile as sf
S,n,o,can,sal=Path(sys.argv[1]),sys.argv[2],*sys.argv[3:6];SR=48000;MAX=.36
x=sf.read(S/f"escena_{n}_normal.wav")[0].mean(1);M=json.loads((S/f"escena_{n}_normal.json").read_text());O=json.loads(Path(o).read_text());P=[l.get("pausa",.4) for l in json.loads((S/f"escena_{n}.json").read_text())["lineas"]]
def aprieta(y):
    e=np.sqrt(np.convolve(y**2,np.ones(960)/960,"same"))<10**(-43/20);R=[];a=0;i=0;d=np.flatnonzero(np.diff(np.r_[0,e.astype(int),0]))
    for s,f in zip(d[::2],d[1::2]):
        if (f-s)/SR>MAX and s>0 and f<len(y):
            m=int(MAX*SR/2);w=np.linspace(1,0,240);p=y[a:s+m].copy();p[-240:]*=w;R.append(p);a=f-m
    R.append(y[a:]);return np.concatenate(R)
T=[];out=[];t=0;k=0
for d in O:
    if d:
        m=M[k];y=aprieta(x[int(m["t0"]*SR):int(m["t1"]*SR)]);p=P[k];k+=1;q=m["quien"]
    else:y=sf.read(can)[0];y=y*.9/abs(y).max()*.62;p=.0;q="CANCION"
    T.append({"quien":q,"di":d,"t0":round(t,3),"t1":round(t+len(y)/SR,3)});out+=[y,np.zeros(int(p*SR))];t+=(len(y)+int(p*SR))/SR
y=np.concatenate(out);sf.write(sal,y*min(1,.9/abs(y).max()),SR);Path(sal).with_suffix(".json").write_text(json.dumps(T,ensure_ascii=False,indent=1));print(Path(sal).name,round(t,1),"s; canción en",[(q["t0"],q["t1"]) for q in T if q["quien"]=="CANCION"])
