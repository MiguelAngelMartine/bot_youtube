import numpy as np,librosa,soundfile as sf,sys
S=sys.argv[1];SR=44100;L=lambda n,o=0,d=None:librosa.load(f'{S}/son/{n}.mp3',sr=SR,mono=True,offset=o,duration=d)[0]
from scipy.signal import butter,sosfilt
f=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);N=lambda x:x/(abs(x).max()+1e-9)
# campana: último golpe limpio
b=L('147913');h=441;e=np.array([np.sqrt((b[i:i+h]**2).mean()) for i in range(0,len(b)-h,h)]);d=e[5:]/(e[:-5]+1e-4);g=[i for i in range(len(d)) if 1<i*.01<15 and d[i]>1.8 and d[i]==d[max(0,i-40):i+40].max()];t0=g[-1]*.01+.02;print('golpes',[round(i*.01,2) for i in g],'uso',t0)
c=b[int(t0*SR):int((t0+3.2)*SR)];k=2**(-8/12);c=np.interp(np.arange(0,len(c)-1,k),np.arange(len(c)),c)
n=len(c);t=np.arange(n)/SR;c=N(c)*np.minimum(1,t/.0015)*np.exp(-t*.35)*np.minimum(1,(t[-1]-t)/.6);c=N(np.tanh(1.6*c));sf.write('canal/sfx/campanada_reloj.wav',c,SR)
D=56;w=f(L('869048',10,D),130,6500);y=np.zeros(D*SR);y[:len(w)]=N(w)*.55
for nom in('141253','201376','372088'):
    x=L(nom);r=librosa.feature.rms(y=x,frame_length=4096,hop_length=SR//2)[0];print(nom,round(len(x)/SR),np.round(20*np.log10(r+1e-6))[::6].astype(int))
sf.write(f'{S}/walla.wav',y,SR)
m=L('344965');r=librosa.feature.rms(y=m,frame_length=4096,hop_length=SR//4)[0];print('matasuegras',np.round(20*np.log10(r+1e-6)).astype(int))
