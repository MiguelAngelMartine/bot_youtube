"""Sonido del cuento: música de caja propia (tres partes: misterio divertido, huerto alegre y cierre tierno), efectos suaves y la voz delante. -14 LUFS."""
import json,re,subprocess,sys
from pathlib import Path
import numpy as np,soundfile as sf
A=Path(__file__).resolve().parent;R=A.parents[1];sys.path[:0]=[str(R),str(R/"montaje_hf"),str(A)]
import recita,tinysoundfont as tsf,importlib.util,librosa
q=importlib.util.spec_from_file_location("sm",R/"montaje_hf/sonido.py");sm=importlib.util.module_from_spec(q);q.loader.exec_module(sm)
SR=44100;FF="/home/miguel/animacion/bin/ffmpeg"
def musica(D,cortes):
    s=tsf.Synth(samplerate=SR);i=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"))
    for c,p in enumerate((45,8,70,48,10,73)):s.program_select(c,i,0,p)   # pizzicato, celesta, fagot, cuerdas, caja de música, flauta
    L=[cortes] if isinstance(cortes[0],(int,float)) else list(cortes);b=L[-1][1];ev=[];t=0;n=0;r=np.random.default_rng(4)
    ALE=[(48,(64,67,72)),(53,(65,69,72)),(55,(62,67,71)),(48,(64,67,72)),(57,(64,69,72)),(50,(65,69,74)),(55,(65,67,71)),(48,(64,67,72))];MIS=[(45,(60,64,69)),(45,(60,64,69)),(50,(62,65,69)),(52,(59,64,68))]
    mel=[(2,1,2),(1,0,1),(0,1,2),(2,None,1)]
    while t<D-2.2:
        mis=any(x<=t<y for x,y in L);B=.46 if mis else .42;ba,ac=(MIS if mis else ALE)[n%(4 if mis else 8)];nb=4 if mis else 3
        if mis:
            ev+=[(t,0,ba-5,80,.2),(t+2*B,0,ba,66,.2),(t,2,ba,58,B*.5),(t+1.5*B,2,ba+3 if n%4<2 else ba+2,46,B*.4),(t+3*B,2,ba+1,50,B*.4)]+[(t+(k*2+1)*B,0,x,44,.15) for k in range(2) for x in ac]
            if n%2:ev+=[(t+k*B/2,1,ac[m]+12,46,.3) for k,m in((1,0),(3,1),(6,2))]
        else:
            ev+=[(t,0,ba,78,.3)]+[(t+k*B,0,x,48,.2) for k in(1,2) for x in ac]+[(t,3,x,34,B*3) for x in ac]
            ev+=[(t+k*B,4 if t>=b else 1,ac[m]+12,62,B*1.2) for k,m in enumerate(mel[n%4]) if m is not None]
            if t>b and n%2==0:ev+=[(t,5,ac[2],40,B*2.6)]
        t+=B*nb;n+=1
    ev+=[(t,0,48,80,1.5)]+[(t+k*.07,4,x,62,2) for k,x in enumerate((72,76,79,84))]
    return recita._toca(ev,D,(s,i)).mean(1)
def efecto(n):
    t=lambda d:np.arange(int(d*SR))/SR
    if n=="crece":x=t(.7);return np.sin(2*np.pi*np.cumsum(260+620*(x/.7)**1.5+18*np.sin(2*np.pi*9*x))/SR)*np.minimum(1,x/.03)*np.minimum(1,(.7-x)/.15)
    if n=="boing":x=t(.55);return np.sin(2*np.pi*np.cumsum(210+120*np.exp(-x*6)*np.sin(2*np.pi*14*x)+90*np.exp(-x*9))/SR)*np.exp(-x*6)
    if n=="olfateo":
        o=np.zeros(int(.8*SR))
        for k in range(3):z=sm._ruido(.16,900,4200,lambda u:np.sin(np.pi*u)**.8*(.5+.5*u));a=int((.02+k*.23)*SR);o[a:a+len(z)]+=z
        return o
    if n=="cola":
        o=np.zeros(int(.9*SR))
        for k in range(3):z=sm._ruido(.2,250,1400,lambda u:np.sin(np.pi*u)**2);a=int(k*.26*SR);o[a:a+len(z)]+=z
        return o
    if n=="pasitos":return efecto("pasos")[:int(.62*SR)]
    if n=="pasos":
        o=np.zeros(int(1.5*SR))
        for k in range(6):z=sm._ruido(.07,200,1100,lambda u:np.exp(-u*6));a=int(k*.22*SR);o[a:a+len(z)]+=z
        return o
    if n=="toc":x=t(.16);return (np.sin(2*np.pi*190*x)+.6*np.sin(2*np.pi*420*x))*np.exp(-x*38)+sm._ruido(.16,300,2200,lambda u:np.exp(-u*22))[:len(x)]*.5
    if n=="golpe":x=t(.3);return np.sin(2*np.pi*np.cumsum(90+70*np.exp(-x*30))/SR)*np.exp(-x*16)
    if n=="tripa":x=t(1.0);return np.sin(2*np.pi*np.cumsum(85+35*np.sin(2*np.pi*2.3*x)+22*np.sin(2*np.pi*13*x))/SR)*(.6+.4*np.sin(2*np.pi*17*x))*np.sin(np.pi*x/1.0)**.7
    if n=="puerta":x=t(.55);return np.sin(2*np.pi*np.cumsum(300+190*(x/.55)+60*np.sin(2*np.pi*23*x))/SR)*np.sin(np.pi*x/.55)*(.5+.5*np.sign(np.sin(2*np.pi*31*x)))*.6
    if n=="crujido":   # mordisco de galleta: tres chasquidos secos y suaves
        o=np.zeros(int(.34*SR))
        for a,g,d in((.0,1,.05),(.07,.6,.04),(.15,.75,.06),(.22,.35,.05)):z=sm._ruido(d,900,5200,lambda u:np.exp(-u*5))*g;i=int(a*SR);o[i:i+len(z)]+=z
        return o
    if n=="agua":x=t(2.2);r=sm._ruido(2.2,1400,6000,lambda u:np.sin(np.pi*u)**.4);return r[:len(x)]*(.55+.45*np.abs(np.sin(2*np.pi*3.1*x)*np.sin(2*np.pi*7.3*x)))
    if n=="paja":   # paja que se levanta y cae, blandita
        x=t(1.7);r=sm._ruido(1.7,1800,7000,lambda u:np.sin(np.pi*u)**.6);q=np.random.default_rng(3).random(90);e=np.repeat(.35+.65*q,int(1.7*SR/90)+1)[:len(r)];e=np.convolve(e,np.ones(300)/300,"same");return r*e
    if n=="tablas":   # tablas que se abren y se tumban en la hierba
        o=np.zeros(int(2.4*SR))
        for a,f0,g in((.0,330,.35),(.28,300,.4),(.62,350,.45),(1.0,260,.6),(1.3,290,.7),(1.52,240,.8),(1.72,270,.6),(1.95,230,.45)):x=t(.2);z=(np.sin(2*np.pi*f0*x)+.5*np.sin(2*np.pi*f0*2.7*x))*np.exp(-x*30)*g;i=int(a*SR);o[i:i+len(z)]+=z[:len(o)-i]
        return o
    if n=="pio":
        o=np.zeros(int(.6*SR))
        for a in(.0,.2):x=t(.13);z=np.sin(2*np.pi*np.cumsum(2300+900*np.sin(np.pi*x/.13))/SR)*np.sin(np.pi*x/.13);i=int(a*SR);o[i:i+len(z)]+=z
        return o
    if n=="aspira":x=t(1.9);return sm._ruido(1.9,500,2600,lambda u:u**1.4*np.minimum(1,(1-u)/.08))[:len(x)]
    if n.startswith("runrun"):   # molinillos girando: runrun_<segundos>
        d=float(n.split("_")[1]);x=t(d);v=np.minimum(1,x/2);r=sm._ruido(d,350,1500,lambda u:np.ones_like(u))[:len(x)];k=min(len(r),len(x));x,v=x[:k],v[:k];return r[:k]*(.45+.55*np.sin(np.pi*np.cumsum(5+8*v)/SR)**2)*np.minimum(1,x/1.2)*np.minimum(1,(d-x)/.8)
    if n=="roce":x=t(1.5);r=sm._ruido(1.5,250,2200,lambda u:np.sin(np.pi*u)**.5);return r[:len(x)]*(.5+.5*np.sin(2*np.pi*13*x))
    if n=="crac":   # madera que cede, sin susto: un chasquido y dos crujiditos
        o=np.zeros(int(.7*SR))
        for a,f0,g in((.0,420,1),(.06,300,.7),(.2,250,.45),(.34,200,.35)):x=t(.16);z=(np.sin(2*np.pi*f0*x)+.5*np.sin(2*np.pi*f0*2.3*x))*np.exp(-x*34)*g;i=int(a*SR);o[i:i+len(z)]+=z;z=sm._ruido(.05,700,4200,lambda u:np.exp(-u*6))*g*.7;o[i:i+len(z)]+=z
        return o
    if n=="bee":   # balido suave de ovejita
        x=t(.75);f0=520+30*np.sin(np.pi*x/.75);ph=2*np.pi*np.cumsum(f0*(1+.035*np.sin(2*np.pi*11*x)))/SR;y=sum(a*np.sin(k*ph) for k,a in((1,.5),(2,1),(3,.7),(4,.35),(5,.15)));return y*(.68+.32*np.sin(2*np.pi*11*x))*np.minimum(1,x/.05)*np.minimum(1,(.75-x)/.25)
    if n=="ronca":   # ronquido pequeñito: aire que entra y silbidito al salir
        o=np.zeros(int(1.0*SR));z=sm._ruido(.45,300,1300,lambda u:np.sin(np.pi*u)**.8);x=np.arange(len(z))/SR;o[:len(z)]+=z*(.5+.5*np.sin(2*np.pi*24*x));x=t(.38);z=np.sin(2*np.pi*np.cumsum(900-260*x/.38)/SR)*np.sin(np.pi*x/.38)**1.5*.32;i=int(.52*SR);o[i:i+len(z)]+=z;return o
    if n=="sorbo":x=t(.5);r=sm._ruido(.5,700,3400,lambda u:np.sin(np.pi*u)**.6);return r[:len(x)]*(.55+.45*np.sin(2*np.pi*(18+20*x[:len(r)])*x[:len(r)]))
    if n=="cortina":x=t(.8);r=sm._ruido(.8,900,5000,lambda u:np.sin(np.pi*u)**.7);return r[:len(x)]*(.7+.3*np.sin(2*np.pi*16*x[:len(r)]))
    if n=="tilin":   # campanilla pequeña: tres toques cortos
        o=np.zeros(int(1.1*SR))
        for k,(d,am) in enumerate(((0,1),(.11,.7),(.24,.9))):
            x=t(.8);z=sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*q) for f,a,q in((2093,1,6),(4210,.45,9),(6290,.2,14),(1046,.25,7)))*np.minimum(1,x/.002);i=int(d*SR);o[i:i+len(z)]+=z*am
        return o
    if n=="clinc":return sm._gm([(0,9,91,70,.4),(.03,9,98,45,.5)],.9)
    if n=="uy":return sm._gm([(0,12,76,90,.25),(0,9,88,60,.25)],.5)
    if n=="brillo":return sm._gm([(k*.06,9,x,70,.9) for k,x in enumerate((84,88,91,96,100))],1.6)
    if n=="alivio":return sm._gm([(0,11,67,70,1),(.14,11,72,75,1),(.28,11,76,80,1.4)],2)
    f=R/"canal/sfx"/f"{n}.wav";return librosa.load(f,sr=SR,mono=True)[0] if f.exists() else sm.propio(n)
if __name__=="__main__":   # sonido.py [carpeta con su planos.py]: deja ahí mezcla.wav
    if len(sys.argv)>1:A=Path(sys.argv[1]).resolve();sys.path.insert(0,str(A))
    import planos
    D=planos.FIN;m=musica(D,planos.MISTERIO)
    if getattr(planos,"CALLA",None):m=m*np.interp(np.arange(len(m))/SR,*zip(*planos.CALLA))   # tramos en los que calla la música
    fx=np.zeros(int(D*SR));v=np.zeros(int(D*SR));x=librosa.load(planos.VOZ,sr=SR,mono=True)[0];v[:len(x)]=x
    for n,t,g in planos.SONIDOS:
        e=efecto(n);e=e/(abs(e).max()+1e-9)*g;a=int(t*SR);k=min(len(e),len(fx)-a);fx[a:a+k]+=e[:k]
    for n,y in(("v",v),("m",m[:len(v)]),("f",fx)):sf.write(A/f"_{n}.wav",y/(abs(y).max()+1e-9)*.8 if n!="f" else y,SR)
    f=("[0:a]highpass=f=75,acompressor=threshold=0.12:ratio=2:attack=8:release=120:makeup=1.3,aresample=48000,asplit=2[v][k];[1:a]aresample=48000,equalizer=f=2500:t=q:w=1.4:g=-4,volume=0.34[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=3:attack=10:release=260[m];[2:a]aresample=48000,volume=0.5[e];[v][m][e]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]")
    subprocess.run([FF,"-y","-loglevel","error","-i",str(A/"_v.wav"),"-i",str(A/"_m.wav"),"-i",str(A/"_f.wav"),"-filter_complex",f,"-map","[o]","-ac","2","-ar","48000",str(A/"mezcla.wav")],check=True);[(A/f"_{n}.wav").unlink() for n in "vmf"];print("mezcla",round(D,1),"s")
