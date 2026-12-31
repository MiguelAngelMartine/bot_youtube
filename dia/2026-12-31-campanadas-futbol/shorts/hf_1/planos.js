musica('epica');son('ambiente_campanadas',0,.5);son('matasuegras',.15,.2);
// LAS DOCE UVAS: tira fija arriba. En cada campanada cae la uva siguiente con su número, y debajo, un rótulo con el lío y el año
const CAMP=/*CAMP*/[2.83, 6.76, 8.98, 12.78, 16.0, 20.02, 23.5, 26.28, 29.98, 33.02, 37.54, 41.14]/*FIN*/;
const LIOS=[['FICHAR MENORES','2014'],['PITADA AL HIMNO','2015 · MULTA PROPUESTA'],['NEYMAR: 5,5 MILLONES','2016 · ADMITE DOS DELITOS'],['GRIEZMANN','2019 · MULTA'],['BARÇAGATE','2021 · EN INVESTIGACIÓN'],['CASO NEGREIRA','2023 · INVESTIGADO'],['PALANCAS: 500.000 €','2023 · UEFA'],['HACIENDA: 23 MILLONES','2024 · RECURRIDO'],['UEFA: 15 MILLONES','2025'],['ESTADIO: +300 MILLONES','DE JULIO DE 2026 A 2028'],['DEUDA: 910 MILLONES','2026 · DEUDA BRUTA'],['LA QUERELLA','2026 · PRESUNTO FRAUDE']];
// 31-dic (el usuario: «visualmente pierdes el foco de que hablamos del Barça»): escudo fijo a la izquierda, marco azulgrana y el presentador de azulgrana
E(`<div data-r="cartel" style="position:absolute;z-index:4;left:30px;top:150px;width:1020px;height:250px;border-radius:26px;background:linear-gradient(90deg,#a50044 0 25%,#004d98 25% 50%,#a50044 50% 75%,#004d98 75%);box-shadow:0 20px 50px rgba(0,0,0,.6)"></div>`,pelis);
E(`<div style="position:absolute;z-index:4;left:40px;top:160px;width:1000px;height:230px;border-radius:18px;background:rgba(12,10,26,.93)"></div>`,pelis);
const ESC=E(`<img src="img/escudo.png" style="position:absolute;z-index:5;left:52px;top:172px;width:204px;height:207px">`,pelis);
const G=E(`<div style="position:absolute;z-index:5;left:268px;top:178px;width:1020px;height:250px;transform:scale(.755);transform-origin:0 0"></div>`,pelis);
const uva=(i,on)=>`<svg viewBox="0 0 100 100" style="position:absolute;left:${24+(i%6)*163}px;top:${i<6?14:130}px;width:156px;height:108px" preserveAspectRatio="xMidYMid meet"><defs><radialGradient id="u${i}${on}" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="${on?'#f0ffb0':'#3b3950'}"/><stop offset=".45" stop-color="${on?'#a9cf3a':'#2a283d'}"/><stop offset="1" stop-color="${on?'#4f7a14':'#1b192b'}"/></radialGradient></defs><ellipse cx="50" cy="50" rx="47" ry="48" fill="url(#u${i}${on})" stroke="${on?'#e9ffb0':'#5a5775'}" stroke-width="3"/><text x="50" y="70" text-anchor="middle" font-family="Bangers" font-size="58" fill="${on?'#17230a':'#77739a'}">${i+1}</text></svg>`;
LIOS.forEach((_,i)=>E(`<div>${uva(i,0)}</div>`,G));
CAMP.forEach((t,i)=>{const u=E(`<div style="position:absolute;left:0;top:0;width:1020px;height:250px;transform-origin:${102+(i%6)*163}px ${i<6?68:184}px">${uva(i,1)}</div>`,G);tl.fromTo(u,{scale:1.9,opacity:0},{scale:1,opacity:1,duration:.24,ease:'back.out(1.6)',immediateRender:true},t);son('campanada_reloj',t,.8);tl.fromTo(ESC,{scale:1.16},{scale:1,duration:.35,ease:'power2.out',immediateRender:false},t);son('cinematic-drum-big',t,.22);
 const fin=i<11?CAMP[i+1]:T_FIN(),[a,b]=LIOS[i],r=E(`<div data-r="rotulo" style="position:absolute;z-index:4;left:0;top:424px;width:1080px;text-align:center;visibility:hidden"><div style="display:inline-block;background:#c4162c;color:#fff;font:400 ${Math.min(112,Math.floor(2050/a.length))}px/1.12 Bangers;letter-spacing:2px;padding:8px 34px 2px;border-radius:12px;box-shadow:0 14px 34px rgba(0,0,0,.55);white-space:nowrap">${a}</div><br><div style="display:inline-block;margin-top:10px;background:#17122a;color:#ffd23c;font:400 54px/1.15 Bangers;letter-spacing:2px;padding:6px 26px 2px;border-radius:10px;white-space:nowrap">${b}</div></div>`,pelis);
 tl.set(r,{visibility:'visible'},t+.12).fromTo(r,{scale:.7,rotation:-3},{scale:1,rotation:-1.5,duration:.22,ease:'back.out(2)'},t+.12).set(r,{visibility:'hidden'},fin)});
function T_FIN(){const p=PAL.find(x=>x[0].startsWith('Feliz'));return p[1]-.25}
const TY=70,Q={esc:1.12,x:0,y:70};
const cam=(c,a,b,k0,k1,g,fx=.5,f=.5)=>mira(c,Q,a,b,[fx,f,k0],[fx,f,k1],{ease:'sine.inOut',ty:TY,giro:g});
const uno=(d,al,k0,k1,g,f)=>plano(d,{fondo:al,velo:0,camara:1,seco:1,enc:Q},(e,T)=>{cam(e.c,e.t0,e.t1+.34,k0,k1,g);f&&f(e,T)});
const dos=(d,al,seg,al2,i,f)=>plano(d,{fondo:al,velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=CAMP[i]-.02;cam(e.c,e.t0,t,1.0,1.12,[-1.5,1]);const c=corte(e,t,al2,Q);cam(c.c,t,e.t1+.34,1.14,1.0,[1.5,-1]);f&&f(e,T)});
// 1. El reloj marca las doce
uno('Doce campanadas','plaza',1.14,1.0,[-1,1],e=>{motas(e,60,{v:260})});
// 2. FIFA → pitada
dos('La FIFA','fifa','Piden','himno',1);
// 3. Neymar y Hacienda
uno('Admite dos','multa',1.0,1.14,[-1,1.5],(e,T)=>son('monedas',T('paga'),.4));
// 4. Griezmann
uno('Negocia con','griez',1.14,1.0,[2,-1]);
// 5. Barçagate
uno('El Barçagate','calabozo',1.0,1.16,[-1,1],(e,T)=>son('puerta',T('calabozo'),.35));
// 6. Negreira
uno('El club sigue','folios',1.14,1.0,[1,-1.5],(e,T)=>son('libro',T('investigado'),.4));
// 7. Palancas → Hacienda (un plano: máximo 11)
dos('La UEFA cobra','palancas','Hacienda','agentes',7,(e,T)=>son('impact-heavy-hard',T('palancas'),.5));
// 8. 15 millones
uno('Vuelve la UEFA','uefa',1.0,1.14,[1.5,-1.5],(e,T)=>son('monedas',T('15'),.45));
// 9. Estadio; 10. deuda (separados: juntos pasaban de 7 s)
uno('El estadio','estadio',1.0,1.14,[-1.5,1.5],e=>lluvia(e,{n:90,fuerza:.35}));
uno('La deuda','deuda',1.14,1.0,[1.5,-1]);
// 11. La querella → feliz año
plano('Un juez',{fondo:'juez',velo:0,camara:1,seco:1,enc:Q},(e,T)=>{const t=T('Feliz')-.12;cam(e.c,e.t0,t,1.0,1.14,[-1,1.5]);const c=corte(e,t,'brindis',Q);cam(c.c,t,e.t1,1.12,1.0,[1,0]);titulo(e,'FELIZ <em>AÑO NUEVO</em>',{y:440,tam:190,cuando:'Feliz'});golpe(e,T('Feliz'));son('matasuegras',T('Feliz')+1,.4);motas(e,70,{v:300})});
