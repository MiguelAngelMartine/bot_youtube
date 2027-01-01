"""Sonidos del episodio 1, reajustados al reloj nuevo, más los de los planos nuevos."""
import importlib.util,json,sys
from pathlib import Path
A=Path(__file__).parent;R=A.parents[2];sys.path.insert(0,str(A))
import arma
q=importlib.util.spec_from_file_location("planos_antiguos",R/"dia/2027-01-01-cuento-infantil/largo/planos.py");v=importlib.util.module_from_spec(q);q.loader.exec_module(v)
FIN=arma.FIN;VOZ=str(A/"voz.wav");w=lambda i,k:[p for p in arma.P if p[3]==i][k][1]
from tiempos import real,INS
N=arma.nuevo;GANA={"crece":.10};QUITA=[(54.8,55.6),(111.95,112.05),(102.25,102.35),(147.95,148.05)]   # la voz, siempre por delante; la galleta que cae suena en su plano nuevo
MISTERIO=[(0,arma.RI),(N(42.1),106.9),(N(109.6),136.2)]
SONIDOS=[(n,N(t),{.42:.2,.56:.15,84.15:.2}.get(t,GANA.get(n,g))) for n,t,g in v.SONIDOS if t<150 and n!="uy" and not(143.9<t<145.1) and not any(a<=t<=b for a,b in QUITA)]
SONIDOS+=[("uy",w(i,k),.4) for i in(13,17,21) for k in((6,7,8) if i==13 else(4,5,6))]
SONIDOS+=[("clinc",N(11.45),.22),("pop-medium-in",59.95,.2),("boing",99.75,.28),("agua",104.75,.07),("pajaros",105.0,.16),("brillo",107.0,.38),("roce",N(111.95),.13),("boing",136.4,.3),("pop-medium-in",138.05,.22),("brillo",162.2,.4),("alivio",162.5,.25),
 ("crujido",164.25,.2),("crujido",165.1,.2),("crujido",166.55,.45),("whoosh-medium-soft",166.85,.2),("crujido",168.27,.35),("crujido",168.75,.3),("brillo",168.35,.22)]
SONIDOS=[(n,t,g) for n,t,g in SONIDOS if not arma.RI-.1<t<arma.RF and not any(x<0 and p<t<p-x for p,x,_ in INS)]
SONIDOS=[(n,real(t),g) for n,t,g in SONIDOS];C=real(60.62);SONIDOS+=[("pop-medium-in",C+.72,.2),("brillo",C+1.02,.28),("pasitos",122.12,.28)]   # el caracol se pone la galleta
SONIDOS.sort(key=lambda s:s[1]);MISTERIO=[(real(a),real(b)) for a,b in MISTERIO]
