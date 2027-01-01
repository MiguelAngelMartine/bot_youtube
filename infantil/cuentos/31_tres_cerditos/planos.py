"""Sonidos de «Farolina y los tres cerditos»: cada uno con lo que se ve."""
from pathlib import Path
import arma
from tiempos import FIN,RI,RF,CARA
A=Path(__file__).parent;VOZ=str(A/"voz.wav");w=lambda i,k:[p for p in arma.P if p[3]==i][k][1]
S1,S2,S3=58.75,86.2,147.75   # los tres soplidos
MISTERIO=[(0,RI),(52.0,76.0),(82.6,109.0),(135.3,147.0)]
CALLA=[(0,1),(147.1,1),(147.5,.25),(149.9,.25),(150.1,0),(150.9,0),(153.5,.45),(157.9,1),(FIN,1)]
SONIDOS=[("paja",1.6,.3),("golpe",3.3,.18),("pop-medium-in",4.45,.16),
 ("roce",16.9,.06),("toc",19.3,.4),("toc",w(5,2)+.65,.45),
 ("pasitos",24.5,.2),("pasitos",25.1,.18),("pasitos",25.7,.18),("clinc",26.9,.2),("brillo",27.3,.2),("brillo",30.1,.18),
 ("pop-medium-in",37.75,.18),("pop-medium-in",38.5,.18),("pop-medium-in",39.3,.18),("brillo",49.1,.24),("pop-medium-in",51.2,.12),
 ("pasitos",52.1,.2),("pasitos",52.8,.18),("paja",S1+.75,.42),("golpe",60.4,.14),
 *[("uy",w(i,k),.22 if i==40 else .34) for i in(17,25,40) for k in(0,1,2)],
 ("pop-medium-in",65.5,.14),("puerta",66.45,.16),("pasitos",66.9,.16),("golpe",68.35,.22),
 ("pio",72.0+2.45,.16),("pio",75.1,.18),("pasitos",77.2,.18),("pasitos",77.9,.16),
 ("toc",81.61,.3),("toc",81.93,.3),("toc",82.25,.3),("tablas",S2+1.0,.36),("puerta",89.1,.14),("pasitos",89.4,.16),("golpe",90.25,.2),
 ("alivio",107.95,.2),("brillo",109.5,.24),("pasos",111.3,.18),("pasos",112.62,.16),
 ("toc",116.4,.42),("toc",119.08,.42),*[("toc",w(32,k)+.05,.46) for k in(0,2,4)],
 *[("toc",123.05+.3*k,.26) for k in range(8)],("pop-medium-in",124.0,.18),("pop-medium-in",124.45,.18),("toc",125.5,.3),("toc",125.8,.3),("toc",126.1,.34),("brillo",126.5,.3),
 ("pop-medium-in",130.5,.16),("pop-medium-in",130.9,.16),("pop-medium-in",131.3,.16),
 ("aspira",141.0,.2),("pop-medium-in",w(38,0),.14),("pop-medium-in",w(38,1),.14),("pop-medium-in",w(38,3),.14),
 (f"runrun_{CARA-150.9:.2f}",150.9,.16),("brillo",153.5,.26),("brillo",158.0,.34),("boing",161.3,.16),("boing",162.3,.16),
 ("boing",166.1,.18),("paja",166.43,.2),("golpe",166.5,.2),("brillo",169.4,.28),("alivio",170.5,.24)]
SONIDOS.sort(key=lambda s:s[1])
