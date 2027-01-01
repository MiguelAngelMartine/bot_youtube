"""Episodio 1: el cuento largo de Farolina con el ritual del farolillo."""
import json,re,sys
from pathlib import Path
A=Path(__file__).parent;R=A.parents[2];sys.path.insert(0,str(R/"infantil/estudio"));import pagina
h=(A.parent/"largo/index.html").read_text();D=json.JSONDecoder();x={k:D.raw_decode(h[h.index(k+"=")+len(k)+1:])[0] for k in("PAL","LN","PW","SUB")}
pagina.monta(A,x);p=A/"dibujo.js";s=p.read_text();a="  sub(t)};";assert s.count(a)==1;p.write_text(s.replace(a,"  };"))   # los rótulos los pone el episodio, con su propio tiempo
