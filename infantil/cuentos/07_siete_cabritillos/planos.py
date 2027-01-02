"""Sonidos de «El lobo y los siete cabritillos»: cada uno con lo que se ve, atado a la voz."""
from pathlib import Path
import arma
from tiempos import FIN,RI,RF,CARA
A=Path(__file__).parent;VOZ=str(A/"voz.wav");w=lambda i,k:[p for p in arma.P if p[3]==i][k][1]
L=lambda i:arma.LN[i][0];Z=lambda i:arma.LN[i][1]
MISTERIO=[(0,RI),(L(14)-.1,L(19)),(L(27)-.1,L(32)),(Z(38),L(42))]
CALLA=[(0,1),(Z(8)-.05,.5),(L(9),1),(Z(25)+.1,.8),(L(26),1),(Z(38),.55),(L(39),1),(FIN,1)]
p7=w(33,1);d34=w(34,3)-.1;m46=w(46,4)-.05
pares=lambda T,v:[("toc",T,v),("toc",T+.25,v*.95)]
SONIDOS=[("tilin",.12,.26),("tilin",.75,.2),("pasos",w(0,6)+.4,.13),("pop-medium-in",w(1,0)+.1,.13),
 ("pasitos",RF+.3,.13),("pasitos",RF+1.1,.12),("pasitos",RF+1.9,.1),("pop-medium-in",L(3),.13),
 *[("pop-medium-in",w(4,k),.14) for k in range(6)],("pasitos",L(5)-.1,.15),("golpe",L(5)+.5,.2),("brillo",Z(5)-.15,.18),
 ("tilin",Z(8)+.02,.3),("boing",L(9),.1),("tilin",Z(9)-.1,.13),
 ("pasos",L(10)-.4,.12),("tilin",w(10,3)+.42,.24),("pasos",L(11)-.1,.14),("roce",L(11)+1.1,.05),("tilin",L(12)+.1,.13),("tripa",Z(13)+.02,.22),
 *pares(w(14,0)+.35,.34),("tilin",w(14,2)+.2,.2),("tilin",w(14,3)+.25,.18),("pasitos",L(15)-.1,.14),("pasitos",L(15)+.6,.11),
 *[("uy",w(i,k),.22) for i in(16,30,39) for k in(0,1,2)],("brillo",Z(16)-.05,.12),
 ("roce",L(18),.05),("pasos",w(18,7)+.3,.13),("pasos",Z(19)+.65,.1),("tilin",w(21,4),.14),
 ("pasitos",w(22,5)-.1,.17),("pasitos",w(22,5)+.5,.15),("cortina",L(23)-.05,.16),("roce",w(23,4)-.1,.06),("pop-medium-in",w(23,4)+.35,.13),("pop-medium-in",Z(23)+.2,.1),("pop-medium-in",Z(23)+.45,.1),
 ("cola",w(25,1),.13),("boing",Z(25)+.05,.14),("pop-medium-in",Z(25)+.4,.12),("ronca",Z(26)+.05,.17),
 ("pasos",L(27)-.2,.12),*pares(w(27,5)+.3,.34),("pop-medium-in",L(29)-.05,.13),
 ("pasos",L(31)-.1,.13),("cortina",Z(31)+.15,.2),("roce",Z(31)+.85,.07),("brillo",L(32)+.0,.18),
 ("golpe",Z(32)+.28,.15),("puerta",p7,.14),("pasos",Z(33)+.1,.13),("pasitos",Z(33)+.25,.14),("tilin",d34+.1,.13),("tilin",Z(34)+.35,.26),
 *[("boing",w(i,k)-.05,.12) for i in(36,37,38) for k in(0,1)],("pop-medium-in",L(40),.12),
 ("brillo",w(42,0),.17),("boing",L(43),.15),("brillo",w(43,1),.2),("pasitos",Z(43)+.15,.16),("golpe",L(44)+.4,.14),("pasitos",L(44)+1.2,.12),
 ("boing",L(45)-.1,.12),("boing",w(45,2),.1),("crece",m46,.05),("pop-medium-in",Z(46)+.05,.13),("pop-medium-in",Z(48)+.2,.15),
 ("golpe",L(49)-.05,.14),("clinc",L(49)+.5,.12),("sorbo",w(49,4),.1),("clinc",w(49,6),.13),("alivio",Z(49)+.9,.22)]
SONIDOS.sort(key=lambda s:s[1])
