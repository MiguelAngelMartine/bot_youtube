"""Voz definitiva del cuento largo + tiempos de cada frase y palabra (alineación letra a letra)."""
import json,sys,subprocess,re
from pathlib import Path
R=Path(__file__).resolve().parents[3];sys.path[:0]=[str(R/"infantil"),str(R)];import canta as C,numpy as np,soundfile as sf
S=R/"dia/2027-01-01-cuento-infantil/shorts";L=Path(__file__).parent
J=json.loads((S/"escena_2.json").read_text());o=[]
for l in J["lineas"]:
    if l["di"] in("¡Canta conmigo!","Si algo te parece raro, díselo a un mayor que te cuide."):continue
    if l["di"].startswith("Has hecho muy bien"):l=dict(l,di="Tú, detrás de mí.",tono="protectora, firme y cariñosa")
    if "Salió corriendo" in l["di"]:l=dict(l,pausa=5.4)
    o.append(l)
(S/"escena_3.json").write_text(json.dumps(dict(J,lineas=o),ensure_ascii=False,indent=1));(S/"orden_3.json").write_text(json.dumps([l["di"] for l in o],ensure_ascii=False))
subprocess.run([sys.executable,"-W","ignore","voz_escena.py","2027-01-01-cuento-infantil","3","normal"],cwd=R,check=True,stdout=subprocess.DEVNULL)
subprocess.run([sys.executable,"-W","ignore",str(R/"infantil/une_voz.py"),str(S),"3",str(S/"orden_3.json"),"-",str(L/"voz.wav")],cwd=R,check=True)
M=json.loads((L/"voz.json").read_text());x=sf.read(L/"voz.wav")[0];P=[]
for i,m in enumerate(M):
    y=x[int(m["t0"]*C.SR):int(m["t1"]*C.SR)];w=m["di"].split();w=[q for q in w if C.letras(q)];a,b,q=C.alinea(y.astype(np.float32),w)
    for k,z in enumerate(w):
        s=a[k] if a[k] is not None else (b[k-1] if k else 0);P.append([z,round(m["t0"]+s,2),round(m["t0"]+max(b[k],s+.12),2),i])
    if q<.55:print("  alineación floja",round(q,2),m["di"])
(L/"palabras.json").write_text(json.dumps(P,ensure_ascii=False))
for i,m in enumerate(M):print(i,m["t0"],m["t1"],m["quien"][:4],m["di"][:60])
