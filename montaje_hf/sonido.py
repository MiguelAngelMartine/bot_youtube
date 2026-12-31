"""Sonido del montaje nuevo: música propia tranquila (GeneralUser GS, uso comercial), pocos efectos (canal/sfx, CC0) y la voz
delante. La música se retira en las citas y antes del remate. −14 LUFS."""
import json,re,subprocess,sys,zlib
from pathlib import Path
import numpy as np,soundfile as sf
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R));SR=44100;FF="/home/miguel/animacion/bin/ffmpeg"
PROG=[[(45,(57,60,64)),(41,(53,57,60)),(43,(55,59,62)),(40,(52,56,59))],[(40,(52,55,59)),(36,(48,52,55)),(43,(55,59,62)),(38,(50,54,57))],[(38,(50,53,57)),(46,(58,62,65)),(41,(53,57,60)),(45,(57,61,64))]]
MEL=[[0,None,2,None,1,2,None,0,None,2,1,None,0,None,1,2],[2,None,None,1,None,0,None,2,None,None,1,0,None,2,None,None]]
def musica(D,calma,remate,semilla,tono=''):
    import recita,tinysoundfont as tsf
    ppm,mel_i,baj_i,fondo_i,bat,PR={'tensa':(84,46,43,44,.55,2),'sobria':(66,0,32,48,0,1),'epica':(96,60,43,48,1,0)}.get(tono,(92,45,33,48,1,semilla%3))   # programas GM
    B=60/ppm;s=tsf.Synth(samplerate=SR);i=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"))
    for ch,p in((0,mel_i),(1,baj_i),(2,fondo_i)):s.program_select(ch,i,0,p)
    s.program_select(9,i,128,0,True);prog=PROG[PR];mel=MEL[(semilla//3)%2];ev=[]
    q=lambda t:any(a<=t<b for a,b in calma)
    for k in range(int(D/B)+1):
        t=k*B;ba,ac=prog[(k//4)%4];c=q(t)
        if k%4==0:ev+=[(t,2,x,58 if c else 46,B*3.9) for x in ac]
        if c:continue
        if bat:
            ev.append((t,9,36,int(86*bat),.1) if k%2==0 else (t,9,37,int(70*bat),.1));ev+=[(t,9,42,int(40*bat),.05),(t+B/2,9,42,int(28*bat),.05)]
        ev+=[(t,1,ba-12,84,B*.42),(t+B/2,1,ba-12,62,B*.42)] if bat else ([(t,1,ba-12,64,B*3.6)] if k%4==0 else [])
        if tono=="sobria" and k%2:continue
        ev+=[(t+h*B/4,0,ac[mel[(k*4+h)%16]]+(0 if tono in("epica","sobria") else 12),50 if tono=="sobria" else 58,B*(.2 if tono!="sobria" else 1.6)) for h in range(4) if mel[(k*4+h)%16] is not None]
    ev=[e for e in ev if e[0]<(remate or D-1.4)]
    if remate:
        a=prog[0];ev+=[(remate,1,a[0]-12,105,1.3)]+[(remate,2,x,105,1.3) for x in a[1]]+[(remate,9,49,105,1)]
    return recita._toca(ev,D,(s,i)).mean(1)
def _gm(notas,dur):
    """Efecto con instrumentos sampleados: [(t,programa|'bat',nota,vel,dur)]"""
    import recita,tinysoundfont as tsf
    s=tsf.Synth(samplerate=SR);i=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"));P=sorted({p for _,p,*_ in notas if p!="bat"})
    for c,p in enumerate(P):s.program_select(c,i,0,p)
    s.program_select(9,i,128,0,True);return recita._toca([(t,9 if p=="bat" else P.index(p),n,v,d) for t,p,n,v,d in notas],dur,(s,i)).mean(1)
def _ruido(dur,graves,agudos,forma):
    from scipy.signal import butter,sosfilt
    n=int(dur*SR);x=np.random.default_rng(5).standard_normal(n);return sosfilt(butter(4,[graves,agudos],"band",fs=SR,output="sos"),x)*forma(np.linspace(0,1,n))
def propio(n):
    """Efectos propios (27-dic-2026: «que suene el frasco al llenarse o el libro al cerrarse»)."""
    g=np.random.default_rng(3);z=lambda d:np.zeros(int(d*SR))
    if n=="burbujas":
        x=z(1.5)
        for k in range(26):
            t0=.04+k*.05+g.uniform(0,.03);d=g.uniform(.05,.1);f=g.uniform(320,620)*(1+k*.035);t=np.arange(int(d*SR))/SR;b=np.sin(2*np.pi*(f*t+f*3.2*t**2))*np.exp(-t/d*3.2)*np.minimum(1,t/.004);a=int(t0*SR);x[a:a+len(b)]+=b[:len(x)-a]*g.uniform(.4,1)
        return x+_ruido(1.5,250,900,lambda u:.22*np.sin(np.pi*u))[:len(x)]
    if n=="aplauso":return _gm([(0,126,60,100,1.9)],2.3)*np.concatenate([np.ones(int(1.5*SR)),np.linspace(1,0,int(2.3*SR)-int(1.5*SR))])
    if n=="campanas":return _gm([(0,14,72,90,1.2),(.09,9,84,95,1),(.18,9,88,95,1),(.27,9,91,100,1.2)],1.9)
    if n=="campanada":   # reloj de plaza, un golpe grave (31-dic-2026, las campanadas de Nochevieja)
        t=np.arange(int(2.6*SR))/SR;x=sum(a*np.sin(2*np.pi*233*r*t+k)*np.exp(-t*d) for k,(r,a,d) in enumerate([(.5,.55,1.1),(1,.8,1.7),(1.19,.6,2.1),(1.5,.35,2.6),(2,.9,2.4),(2.51,.3,4),(3.01,.35,4.5),(4.17,.22,7),(5.43,.14,10)]))
        return x*np.minimum(1,t/.002)*np.minimum(1,(2.6-t)/.3)+np.pad(_ruido(.03,1200,6000,lambda u:.5*np.exp(-u*5)),(0,len(t)-int(.03*SR)))
    if n=="libro":
        x=_ruido(.5,60,900,lambda u:np.exp(-u*16));t=np.arange(len(x))/SR;return x+1.6*np.sin(2*np.pi*(95*t-60*t**2))*np.exp(-t*17)+np.pad(_ruido(.12,1500,6000,lambda u:.35*np.exp(-u*9)),(0,len(x)-int(.12*SR)))
    if n=="puerta":
        t=np.arange(int(1.1*SR))/SR;f=150+90*np.sin(2*np.pi*.9*t)+25*np.sin(2*np.pi*7*t);w=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*31*t));from scipy.signal import butter,sosfilt;return sosfilt(butter(2,[400,2600],"band",fs=SR,output="sos"),w)*np.sin(np.pi*t/1.1)**.7
    if n=="monedas":return _gm([(k*.055+g.uniform(0,.02),"bat",int(g.choice([81,80,53])),int(g.integers(50,95)),.1) for k in range(12)],1.4)
    if n=="reloj":return _gm([(k*.5,"bat",76 if k%2==0 else 77,95,.05) for k in range(4)],2)
    if n=="timbal":return _gm([(0,47,41,115,1.2)],1.8)
    if n=="tension":return _gm([(0,44,52,95,1.6),(0,44,53,80,1.6)],1.9)
    if n=="pajaros":return _gm([(0,123,74,70,1.6),(1.1,123,79,55,1.4)],2.9)
    if n=="viento":return _ruido(3.2,180,900,lambda u:np.sin(np.pi*u)**1.2*(.7+.3*np.sin(9*u)))
    if n=="sala":return _ruido(3.4,60,340,lambda u:np.sin(np.pi*u)**.5)
    if n=="silbato":return _gm([(0,"bat",71,110,.2),(.24,"bat",72,115,.6)],1)
    if n=="grua":
        t=np.arange(int(1.4*SR))/SR;m=np.sin(2*np.pi*70*t)+.5*np.sin(2*np.pi*141*t)+.25*np.sin(2*np.pi*283*t);return m*(.7+.3*np.sign(np.sin(2*np.pi*11*t)))*np.sin(np.pi*t/1.4)**.4+_ruido(1.4,300,1500,lambda u:.25*np.sin(np.pi*u))[:len(t)]
    return None
def mezcla(voz_wav,info,D,salida,semilla=""):
    import librosa
    from postpro import VOZ
    O=Path(salida).parent;cal=[tuple(c) for c in info["calma"]];rem=info.get("remate")
    if rem:cal.append((rem-1.0,rem))
    m=musica(D,cal,rem,zlib.crc32(semilla.encode()),info.get('musica') or '');fx=np.zeros(int(D*SR));C={}
    for n,t,g,pit in info["sonidos"]:
        f=R/"canal/sfx"/f"{n}.wav"
        if (n,pit) not in C:
            x=librosa.load(f,sr=SR,mono=True)[0] if f.exists() else propio(n)
            if x is None:print("AVISO sonido que no existe:",n);continue
            x=x/(abs(x).max()+1e-9);C[n,pit]=librosa.effects.pitch_shift(x,sr=SR,n_steps=pit) if pit else x
        x=C[n,pit];a=max(0,int(t*SR));b=min(len(fx),a+len(x))
        if b>a:fx[a:b]+=x[:b-a]*min(g,.8)
    v,_=librosa.load(voz_wav,sr=SR,mono=True);vv=np.zeros(int(D*SR));k=min(len(v),len(vv));vv[:k]=v[:k]
    for n,x in(("voz",vv),("mus",m[:len(vv)]),("fx",fx)):sf.write(O/f"p_{n}.wav",x/(abs(x).max()+1e-9)*(.8 if n!="fx" else min(1,abs(x).max())*.8),SR)
    f=(f"[0:a]{VOZ},aresample=48000,asplit=2[v][k];[1:a]aresample=48000,equalizer=f=2500:t=q:w=1.4:g=-4,volume=0.27[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=3:attack=8:release=160[m];"
       "[2:a]aresample=48000,acompressor=threshold=0.25:ratio=2.5:attack=2:release=120,volume=0.36[e];[v][m][e]amix=inputs=3:normalize=0,alimiter=limit=0.95[o]")
    ins=sum((["-i",str(O/f"p_{n}.wav")] for n in("voz","mus","fx")),[]);m0=O/"mix0.wav"
    subprocess.run([FF,"-y","-loglevel","error",*ins,"-filter_complex",f,"-map","[o]","-ac","2",str(m0)],check=True)
    r=subprocess.run([FF,"-i",str(m0),"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr;j=json.loads(re.findall(r"\{[^{}]+\}",r)[-1])
    subprocess.run([FF,"-y","-loglevel","error","-i",str(m0),"-af",f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}","-ar","48000",str(salida)],check=True)
