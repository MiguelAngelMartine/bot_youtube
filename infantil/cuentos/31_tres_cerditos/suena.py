"""Mezcla final del cuento 31: cuento + ritual del farolillo."""
import subprocess,sys
from pathlib import Path
import numpy as np,soundfile as sf
A=Path(__file__).parent;R=A.parents[2];subprocess.run([sys.executable,"-W","ignore",str(R/"dia/2027-01-01-cuento-infantil/sonido.py"),str(A)],check=True)
sys.path[:0]=[str(R/"infantil/estudio"),str(A)];import ritual as T,arma
CARA=arma.CARA;S=48000;x=sf.read(A/"mezcla.wav")[0].mean(1);N=int(arma.FIN*S);x=np.pad(x,(0,max(0,N-len(x))))[:N];t=np.arange(N)/S
g=np.interp(t,[0,arma.RI-.05,arma.RI+.3,arma.RF-.1,arma.RF+.1,CARA-.05,CARA+.45,arma.FIN],[1,1,0,0,1,1,0,0]);o=x*g
for y,a in((T.enciende(),arma.RI),(T.apaga()*.56,CARA)):i=int(a*S);y=y[:N-i];o[i:i+len(y)]+=y
o*=np.interp(t,[0,arma.FIN-.5,arma.FIN],[1,1,0])
sf.write(A/"mezcla.wav",np.stack([np.clip(o,-.84,.84)]*2,1),S)
