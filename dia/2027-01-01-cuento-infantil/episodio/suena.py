"""Mezcla del episodio 1: la del cuento, abierta en 7,35 s para el encendido y cerrada en 150 s con el apagado."""
import sys,subprocess
from pathlib import Path
import numpy as np,soundfile as sf
A=Path(__file__).parent;sys.path.insert(0,str(A.parents[2]/"infantil/estudio"));import ritual as T
S=48000;x=sf.read(A.parent/"largo/mezcla.wav")[0].mean(1);o=np.zeros(int(160.2*S))
def pon(y,t,e=.02,s=.02):
    y=y.copy();a,b=int(e*S),int(s*S);y[:a]*=np.linspace(0,1,a);y[-b:]*=np.linspace(1,0,b);i=int(t*S);y=y[:len(o)-i];o[i:i+len(y)]+=y
pon(x[:int(7.6*S)],0,s=.35);pon(T.enciende(),7.35);pon(x[int(7.35*S):int(150.35*S)],12.55,e=.15,s=.5);pon(T.apaga(),155.2)
sf.write(A/"mezcla.wav",np.stack([np.clip(o,-.89,.89)]*2,1),S)
