"""Sonido del Short: musica propia con ritmo (GeneralUser GS), efectos en cada corte y la voz aprobada delante."""
import sys,subprocess,numpy as np,soundfile as sf,librosa
from pathlib import Path
R=Path("/home/miguel/bot_youtube");sys.path.insert(0,str(R));O=Path(__file__).parent
import recita,tinysoundfont as tsf
from postpro import VOZ
SR=44100;D=36.2;FF="/home/miguel/animacion/bin/ffmpeg"
# --- musica: 124 ppm, la menor, bajo sintetico, pizzicato burlon y bateria electronica
B=60/92;s=tsf.Synth(samplerate=SR);i=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"))
for ch,p in((0,45),(1,33),(2,48),(3,81)):s.program_select(ch,i,0,p)
s.program_select(9,i,128,0,True)
ev=[];CAL=[(7.35,10.4),(33.2,34.3)];calma=lambda t:any(a<=t<b for a,b in CAL)
prog=[(45,(57,60,64)),(41,(53,57,60)),(43,(55,59,62)),(40,(52,56,59))]
mel=[0,None,2,None,1,2,None,0,None,2,1,None,0,None,1,2]
n=int(D/B)+1
for k in range(n):
    t=k*B;ba,ac=prog[(k//4)%4];q=calma(t)
    if k%4==0:
        for x in ac:ev.append((t,2,x,46 if not q else 58,B*3.9))
    if q:continue
    ev.append((t,9,36,86 if k%2==0 else 0,.1)) if k%2==0 else None
    if k%2:ev.append((t,9,37,70,.1))
    for h in(0,2):ev.append((t+h*B/4,9,42,[40,0,28,0][h],.05))
    pass
    for d,v in((0,84),(.5,62)):ev.append((t+d*B,1,ba-12,v,B*.42))
    for h in range(4):
        m=mel[(k*4+h)%16]
        if m is not None:ev.append((t+h*B/4,0,ac[m]+12,58,B*.2))
ev=[e for e in ev if e[0]<D-.9]
for x in(33,45,57,60,64,69):ev.append((34.34,2 if x>50 else 1,x,110,1.2))
ev.append((34.34,9,49,120,1));ev.append((34.34,9,36,127,.2))
mus=recita._toca(ev,D,(s,i)).mean(1)
# --- efectos
fx=np.zeros(int(D*SR));X=R/"canal/sfx";C={}
def p(n,t,g,pit=0):
    if (n,pit) not in C:
        x,_=librosa.load(X/f"{n}.wav",sr=SR,mono=True);x=x/(abs(x).max()+1e-9);C[n,pit]=librosa.effects.pitch_shift(x,sr=SR,n_steps=pit) if pit else x
    x=C[n,pit];a=max(0,int(t*SR));b=min(len(fx),a+len(x));fx[a:b]+=x[:b-a]*g
W,WF="whoosh-medium-soft","whoosh-fast-soft"
p("impact-medium-hard",0,.35)
for k in range(8):p("pop-medium-in",.62+k*.33,.16)
p(W,4.0,.35);p(W,10.75,.4);p(W,12.5,.3);p("impact-medium-hard",16.22,.4)
for k in range(12):p("pop-medium-in",18.02+k*.15,.17+.006*k,k*.4)
p("impact-medium-hard",20.68,.35);p("impact-medium-hard",20.95,.4);p("writing-marker-draw",22.7,.35);p("pop-large-in",23.14,.25)
p(W,24.2,.3);p("impact-medium-hard",26.22,.45);p("writing-marker-draw",28.3,.3);p("impact-medium-hard",28.87,.4)
p("pop-large-in",33.44,.3);p("cinematic-drum-big",34.32,.75)
v,_=librosa.load(R/"dia/2026-12-26-futbol/shorts/voz_prueba.wav",sr=SR,mono=True);vv=np.zeros(int(D*SR));vv[:len(v)]=v
for n,x in(("voz",vv),("mus",mus[:len(vv)]),("fx",fx)):sf.write(O/f"p_{n}.wav",x/abs(x).max()*.8,SR)
f=(f"[0:a]{VOZ},aresample=48000,asplit=2[v][k];[1:a]aresample=48000,equalizer=f=2500:t=q:w=1.4:g=-4,volume=0.27[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=3:attack=8:release=160[m];"
   "[2:a]aresample=48000,acompressor=threshold=0.25:ratio=2.5:attack=2:release=120,volume=0.36[e];[v][m][e]amix=inputs=3:normalize=0,alimiter=limit=0.95[o]")
ins=sum((["-i",str(O/f"p_{n}.wav")] for n in("voz","mus","fx")),[])
subprocess.run([FF,"-y","-loglevel","error",*ins,"-filter_complex",f,"-map","[o]","-ac","2",str(O/"mix0.wav")],check=True)
import json,re
r=subprocess.run([FF,"-i",str(O/"mix0.wav"),"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(re.search(r"\{[^{}]+\}",r[r.rfind("{"):]).group())
subprocess.run([FF,"-y","-loglevel","error","-i",str(O/"mix0.wav"),"-af",f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}","-ar","48000",str(O/"mix.wav")],check=True)
def rms(a):
    x,_=sf.read(a);x=x if x.ndim==1 else x.mean(1);return x
print("antes",j["input_i"],"LUFS")
