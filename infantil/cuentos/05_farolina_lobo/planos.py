"""Sonidos del episodio 1, reajustados al reloj nuevo, más los de los planos nuevos."""
import importlib.util,json,sys
from pathlib import Path
A=Path(__file__).parent;R=A.parents[2];sys.path.insert(0,str(A))
import arma
q=importlib.util.spec_from_file_location("planos_antiguos",R/"dia/2027-01-01-cuento-infantil/largo/planos.py");v=importlib.util.module_from_spec(q);q.loader.exec_module(v)
FIN=arma.FIN;VOZ=str(A/"voz.wav");w=lambda i,k:[p for p in arma.P if p[3]==i][k][1]
MISTERIO=[(0,arma.RI),(arma.nuevo(42.1),106.9),(arma.nuevo(109.6),136.2)]
SONIDOS=[(n,arma.nuevo(t),g) for n,t,g in v.SONIDOS if t<150 and n!="uy" and not(143.9<t<145.1)]
SONIDOS+=[("uy",w(i,k),.45) for i in(13,17,21) for k in((6,7,8) if i==13 else(4,5,6))]
SONIDOS+=[("pop-medium-in",arma.nuevo(54.85),.22),("pop-medium-in",arma.nuevo(55.5),.2),("boing",99.75,.28),("pajaros",105.0,.2),("brillo",107.0,.38),("boing",136.4,.3),("pop-medium-in",138.05,.22),("brillo",162.2,.4),("alivio",162.5,.25),("pop-medium-in",165.5,.2),("whoosh-medium-soft",166.85,.22),("pop-medium-in",168.25,.3),("brillo",168.35,.25)]
SONIDOS=sorted(s for s in SONIDOS if not arma.RI-.1<s[1]<arma.RF)
