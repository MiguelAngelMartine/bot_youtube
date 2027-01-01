const PL=[{a:0,b:5,p:ENCIENDE},
 // PRESENTACIÓN DE NICO
 {a:5,b:15,c:1,p(t){const an=en(t,5.1,6.4),L=LN,H_=i=>h(t,i),x=mix(-160,540,an),uy=brinca(t,[w(2,0),w(2,1),w(2,2)]),z=mix(1,1.12,en(t,6.4,9));cam(540,mix(1000,1130,en(t,6.4,9)),z,()=>{tierra(t,300+an*300);senda(t,300+an*300);const s=t>L[0][0]-.1&&t<L[0][1]+.3,v=t>L[1][0]-.15&&t<L[1][1]+.5;sombra(x,1660,190);
   con(x,1660,0,1.55,()=>nico({t,and:(t-5)*1.7,am:1-en(t,6.2,6.4),mir:s?[0,0]:v?[.8,-.1]:[.2+.5*sin(t*1.4),-.1],ceja:t>L[2][0]-.2&&t<L[2][1]?1.3:.5,b:t<L[0][0]?[1,.3]:t>L[2][1]+.3?[1.1,.6]:t<L[1][0]-.1?H_(0):t<L[2][0]-.1?H_(1):H_(2),rie:t>L[2][1]+.35?1:0,salto:uy*.45+(t>L[2][1]+.4?abs(sin(t*6))*.5:0),cab:.05*sin(t*2.4),mano:s?[176,-330+sin(t*11)*34]:v?[196,-250]:null,manoI:t>L[2][0]-.1&&t<L[2][1]?[-170,-300+sin(t*9)*12]:null,meneo:v?2:1.2}));flores(t,300+an*300)});uys(t,[w(2,0),w(2,1),w(2,2)],L[2][1]+.5);if(t<L[0][1]+.8)con(540,330,-.03,sube(t,w(0,2),.5)*(1-en(t,L[0][1]+.5,L[0][1]+.8)),()=>rot('NICO',0,0,230,'#27d0c8'))}},
 // APAGADO (5 s): se despiden, el farolillo se va apagando y queda ¡FIN!
 {a:15,b:99,c:1,p:APAGA}];
