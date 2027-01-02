"""Sonidos de «Hansel y Gretel»: cada uno con lo que se ve, atado a la voz."""
from pathlib import Path
import arma
from tiempos import FIN,RI,RF,CARA
A=Path(__file__).parent;VOZ=str(A/"voz.wav");w=lambda i,k:[p for p in arma.P if p[3]==i][k][1]
L=lambda i:arma.LN[i][0];Z=lambda i:arma.LN[i][1]
MISTERIO=[(0,RI),(L(6)-.1,L(7)),(L(9)-.1,L(12)),(L(18)-.1,L(20)),(L(29)-.1,L(31)),(L(38)-.1,L(41))]
CALLA=[(0,1),(Z(14)+.1,.7),(L(16),.8),(L(17),1),(Z(29)-.1,1),(Z(29)+.1,.12),(Z(29)+.95,.12),(L(30)+.3,1),(FIN,1)]
NAM=lambda T,v=.15:[("crujido",t,v) for t in T]
pc=w(3,1)-.1;pd=w(3,3)-.1;n6=w(6,3)-.1
SONIDOS=[*NAM((.5,1.1,1.7)),("pop-medium-in",L(1)+.1,.1),
 ("pasos",RF+.3,.12),("pasitos",RF+1.9,.1),("pio",RF+2.6,.06),("pasos",RF+3.3,.1),
 ("toc",pc+.84,.28),("toc",pd+.84,.28),*[("pop-medium-in",w(4,2)+k*.16,.07) for k in range(2,7)],
 ("pop-medium-in",w(5,0)+.4,.15),("pop-medium-in",w(5,3)+.4,.15),
 ("pasitos",L(6)+.1,.09),*NAM((n6+.1,n6+.75,n6+1.4),.17),("roce",n6+.1,.05),("roce",n6+1.2,.05),("brillo",L(7)-.02,.14),
 *[("uy",w(i,k),.22) for i in(8,19,39) for k in(0,1,2)],("golpe",Z(8)+.1,.1),
 ("boing",L(11)-.1,.12),("sorbo",L(13)-.34,.17),("boing",w(13,5)-.08,.13),
 ("pop-medium-in",L(16)-.05,.14),("pasitos",Z(17)-.7,.06),("pop-medium-in",Z(17)+.05,.1),
 ("olfateo",w(18,5)+.25,.1),("olfateo",Z(18)+.02,.24),("pop-medium-in",Z(19)+.05,.13),("brillo",w(20,2)-.1,.14),("olfateo",Z(20)+.03,.12),
 ("whoosh-medium-soft",L(22)-.05,.11),("pasos",L(24)+.1,.12),("pasos",L(24)+1.7,.12),("olfateo",Z(24)+.02,.2),
 ("whoosh-medium-soft",w(25,2)-.1,.16),("brillo",w(25,2)+.95,.2),("pasitos",L(27)+.1,.13),("pasitos",L(27)+.9,.12),("alivio",Z(28)+.05,.16),
 ("pasos",L(29)-.1,.09),("crece",w(29,1),.07),("golpe",Z(29)+.7,.12),("pasos",L(30)-.05,.1),
 ("clinc",w(33,0)+.85,.13),("crujido",w(34,2)+.1,.1),("clinc",L(34)+.1,.1),("boing",Z(34)+.15,.13),
 ("pasos",L(35),.12),("pasitos",L(35)+1.5,.1),("toc",w(36,4)+.35,.24),("toc",L(37)+.05,.14),
 ("boing",w(38,4)-.05,.12),*[("toc",Z(39)+.12+k*.42,.11) for k in range(3)],("whoosh-medium-soft",L(41)-.35,.11),
 ("toc",Z(42)+.5,.3),("pasitos",Z(42)+.85,.13),("pasos",L(43)+.1,.09),
 *[("toc",Z(43)+.95+k*.5,.22) for k in range(3)],("brillo",Z(43)+.3,.15)]
SONIDOS.sort(key=lambda s:s[1])
