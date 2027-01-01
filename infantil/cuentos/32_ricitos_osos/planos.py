"""Sonidos de «Farolina, Ricitos y los tres osos»: cada uno con lo que se ve, atado a la voz."""
from pathlib import Path
import arma
from tiempos import FIN,RI,RF,CARA
A=Path(__file__).parent;VOZ=str(A/"voz.wav");w=lambda i,k:[p for p in arma.P if p[3]==i][k][1]
L=lambda i:arma.LN[i][0];Z=lambda i:arma.LN[i][1]
MISTERIO=[(0,RI),(L(15)-.1,L(19)),(L(28)-.2,L(33)),(L(35)-.1,L(38)),(Z(46),L(48))]
CALLA=[(0,1),(w(0,0),.6),(3,1),(L(34)-.2,1),(L(34)+.3,.5),(L(35)-.3,.55),(L(35),1),(L(36),.45),(L(37)-.3,.5),(L(37)+.5,1),(FIN,1)]
c=w(23,4)+.38;e_=w(15,3)-.25;f0=w(43,5)+.35;D_=L(44)-.2-f0;m=f0+D_*.42;k32=w(32,1)-.1;a48=Z(48)+.1
SONIDOS=[("crac",w(0,0)+.48,.34),("golpe",w(0,0)+1.35,.2),("pop-medium-in",3.75,.14),("pop-medium-in",L(1)+.1,.14),
 ("pasitos",RF+.3,.14),("pasitos",RF+1.0,.14),("pasitos",RF+1.7,.14),("golpe",L(4)+.35,.4),("golpe",L(5)+.25,.22),("pop-medium-in",L(6)+.2,.14),
 ("brillo",Z(10)-.2,.18),*[("pop-medium-in",w(8,k),.13) for k in(1,3,6)],("pasos",L(12)+.1,.14),("pasos",L(12)+1.6,.13),("pasos",L(12)+3.0,.1),
 ("pasitos",L(13)-.1,.12),("pasitos",L(13)+.7,.12),("pasitos",L(13)+1.5,.12),("bee",Z(13)+.0,.12),("tripa",w(14,1)+.35,.22),
 ("pasitos",e_+.25,.11),("pop-medium-in",Z(15)-.05,.12),
 ("sorbo",w(19,2)+.05,.2),("brillo",Z(19)+.05,.16),
 ("cola",L(21)-.05,.14),("crac",c-.02,.42),("golpe",c+.72,.3),("toc",L(24)+.55,.22),("toc",L(24)+1.5,.3),("pasitos",L(25)-.75,.12),
 ("pop-medium-in",w(25,2),.14),("cola",L(26),.16),("golpe",L(26)+1.02,.2),("roce",L(27)+.35,.05),("cortina",Z(27)+.2,.12),
 ("pasos",L(28)-.1,.13),*[("uy",w(i,k),.32) for i in(29,35,47) for k in(0,1,2)],
 ("pop-medium-in",k32+.3,.14),("pop-medium-in",k32+.6,.12),("brillo",Z(34)+.75,.24),
 ("ronca",Z(36)+.02,.2),("ronca",Z(36)+.98,.18),("cortina",L(37)-1.0,.2),("ronca",Z(37)+.15,.13),("ronca",Z(37)+1.05,.13),("brillo",Z(38)-.1,.2),
 ("roce",w(39,4),.05),("pasos",Z(39)-.1,.1),("bee",Z(40)+.55,.3),("pasitos",Z(40)+1.95,.12),("roce",Z(40)+2.0,.05),
 ("toc",L(42)+1.2,.34),("toc",L(42)+1.7,.36),("brillo",L(42)+1.95,.18),("cola",L(43)+.2,.15),("cola",L(43)+1.1,.13),("pop-medium-in",L(43)+2.2,.14),
 ("boing",m+.05,.16),("boing",m+.5,.13),("brillo",m+.8,.2),
 ("clinc",w(44,2)+.52,.24),*[("pop-medium-in",w(45,k),.14) for k in(0,1,2)],("brillo",w(45,4)+.1,.26),
 ("pasitos",L(46),.14),("pasitos",L(46)+.8,.14),("pasitos",L(46)+1.6,.12),("golpe",w(46,4)+.5,.4),("toc",w(46,4)+.5,.24),
 ("toc",Z(47)+1.64,.5),("toc",Z(47)+1.96,.5),("puerta",a48+.02,.14),("pasitos",a48+.45,.14),("bee",a48+.6,.1),
 ("golpe",L(49)-.06,.16),("clinc",Z(49)+.4,.14),("sorbo",Z(49)+.9,.1),("clinc",Z(49)+1.6,.12),("alivio",Z(49)+1.9,.22)]
SONIDOS.sort(key=lambda s:s[1])
