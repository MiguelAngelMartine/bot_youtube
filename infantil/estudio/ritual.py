"""Sonido fijo del ritual del farolillo: enciende() dura 5,2 s y apaga() 5 s. Mono a 48000, a unos -17 LUFS. La imagen, en ritual.js."""
import sys,importlib.util
from pathlib import Path
import numpy as np,librosa,pyloudnorm as pl,tinysoundfont as tsf
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R),str(R/"montaje_hf")];import recita
q=importlib.util.spec_from_file_location("sonido_cuento",R/"dia/2027-01-01-cuento-infantil/sonido.py");sc=importlib.util.module_from_spec(q);q.loader.exec_module(sc);S=48000
def _haz(ev,fx,D,lufs=-17):
    s=tsf.Synth(samplerate=44100);f=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"));[s.program_select(k,f,0,p) for k,p in enumerate((10,45,48,73,8))]
    N=int(D*S);m=librosa.resample(recita._toca(ev,D,(s,f)).mean(1),orig_sr=44100,target_sr=S)[:N];m=np.pad(m,(0,N-len(m)));m=m/abs(m).max()*.42
    for n,t,g in fx:e=librosa.resample(np.asarray(sc.efecto(n),dtype=float),orig_sr=44100,target_sr=S);e=e/(abs(e).max()+1e-9)*g*.5;a=int(t*S);k=min(len(e),N-a);m[a:a+k]+=e[:k]
    m*=10**((lufs-pl.Meter(S).integrated_loudness(m))/20);k=int(.15*S);m[-k:]*=np.linspace(1,0,k);return np.clip(m,-.84,.84)
def enciende():
    ev=[]
    for n,t in zip((67,72,76,74,79,84),(1.62,1.86,2.1,2.46,2.7,3.06)):ev+=[(t,0,n,92,1.4),(t,4,n+12,46,1.2)]
    ev+=[(3.06,2,x,46,1.9) for x in(60,64,67)]+[(3.06,1,48,84,.5),(1.62,2,55,34,1.4),(1.62,2,62,34,1.4)]
    return _haz(ev,[("whoosh-medium-soft",.15,.18),("brillo",1.6,.35),("pop-large-in",3.0,.35),("whoosh-medium-soft",4.95,.25)],5.2)
def apaga():
    ev=[(t,0,m,84-k*4,1.8) for k,(m,t) in enumerate(zip((84,79,76,74,72,67,72),(1.6,1.95,2.3,2.75,3.2,3.65,4.05)))]+[(.1,2,x,40,3.4) for x in(60,64,67)]+[(3.6,2,x,34,1.3) for x in(48,60,64)]
    return _haz(ev,[("whoosh-medium-soft",.02,.25),("pop-large-in",.5,.35)],5)
