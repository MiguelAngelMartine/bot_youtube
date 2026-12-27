"""Sonido del montaje nuevo: música propia tranquila (GeneralUser GS, uso comercial), pocos efectos (canal/sfx, CC0) y la voz
delante. La música se retira en las citas y antes del remate. −14 LUFS."""
import json,re,subprocess,sys,zlib
from pathlib import Path
import numpy as np,soundfile as sf
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R));SR=44100;FF="/home/miguel/animacion/bin/ffmpeg"
PROG=[[(45,(57,60,64)),(41,(53,57,60)),(43,(55,59,62)),(40,(52,56,59))],[(40,(52,55,59)),(36,(48,52,55)),(43,(55,59,62)),(38,(50,54,57))],[(38,(50,53,57)),(46,(58,62,65)),(41,(53,57,60)),(45,(57,61,64))]]
MEL=[[0,None,2,None,1,2,None,0,None,2,1,None,0,None,1,2],[2,None,None,1,None,0,None,2,None,None,1,0,None,2,None,None]]
def musica(D,calma,remate,semilla):
    import recita,tinysoundfont as tsf
    B=60/92;s=tsf.Synth(samplerate=SR);i=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"))
    for ch,p in((0,45),(1,33),(2,48)):s.program_select(ch,i,0,p)
    s.program_select(9,i,128,0,True);prog=PROG[semilla%3];mel=MEL[(semilla//3)%2];ev=[]
    q=lambda t:any(a<=t<b for a,b in calma)
    for k in range(int(D/B)+1):
        t=k*B;ba,ac=prog[(k//4)%4];c=q(t)
        if k%4==0:ev+=[(t,2,x,58 if c else 46,B*3.9) for x in ac]
        if c:continue
        ev.append((t,9,36,86,.1) if k%2==0 else (t,9,37,70,.1));ev+=[(t,9,42,40,.05),(t+B/2,9,42,28,.05),(t,1,ba-12,84,B*.42),(t+B/2,1,ba-12,62,B*.42)]
        ev+=[(t+h*B/4,0,ac[mel[(k*4+h)%16]]+12,58,B*.2) for h in range(4) if mel[(k*4+h)%16] is not None]
    ev=[e for e in ev if e[0]<(remate or D-1.4)]
    if remate:
        a=prog[0];ev+=[(remate,1,a[0]-12,105,1.3)]+[(remate,2,x,105,1.3) for x in a[1]]+[(remate,9,49,105,1)]
    return recita._toca(ev,D,(s,i)).mean(1)
def mezcla(voz_wav,info,D,salida,semilla=""):
    import librosa
    from postpro import VOZ
    O=Path(salida).parent;cal=[tuple(c) for c in info["calma"]];rem=info.get("remate")
    if rem:cal.append((rem-1.0,rem))
    m=musica(D,cal,rem,zlib.crc32(semilla.encode()));fx=np.zeros(int(D*SR));C={}
    for n,t,g,pit in info["sonidos"]:
        f=R/"canal/sfx"/f"{n}.wav"
        if not f.exists():print("AVISO sonido que no existe:",n);continue
        if (n,pit) not in C:
            x,_=librosa.load(f,sr=SR,mono=True);x=x/(abs(x).max()+1e-9);C[n,pit]=librosa.effects.pitch_shift(x,sr=SR,n_steps=pit) if pit else x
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
