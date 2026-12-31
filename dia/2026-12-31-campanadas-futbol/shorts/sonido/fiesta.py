"""Ambiente de Nochevieja + mezcla definitiva de prueba"""
import sys,json,numpy as np,librosa,soundfile as sf
sys.path[:0]=['montaje_hf','.'];import sonido as Z
S,R=sys.argv[1:3];SR=44100;from scipy.signal import butter,sosfiltfilt
C=json.load(open(R+'/campanadas.json'));s=open(R+'/hf_1/datos.js').read();P=json.loads(s[s.index('=')+1:s.index(',CFG=')]);T=next(p[1] for p in P if p[0].startswith('Feliz'));fin=round(P[-1][2]+2.6,2);n=int(fin*SR)
bp=lambda x,a,b:sosfiltfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);N=lambda x:x/(np.percentile(abs(x),99.5)+1e-9)
def tr(f,o,d):return N(bp(librosa.load(f'{S}/son/{f}.mp3',sr=SR,mono=True,offset=o,duration=d)[0],160,7000))
def cinta(f,o,L,seg=9.):   # trozos fundidos hasta llenar L
    y=np.zeros(L+int(seg*SR));k=0;h=int((seg-1.5)*SR);w=np.minimum(1,np.minimum(np.arange(int(seg*SR)),np.arange(int(seg*SR))[::-1])/(1.5*SR))
    while k*h<L:x=tr(f,o+k*(seg-1.5),seg);x=np.pad(x,(0,max(0,len(w)-len(x))))[:len(w)];y[k*h:k*h+len(w)]+=x*w;k+=1
    return y[:L]
t=np.arange(n)/SR;gente=.55*cinta('869048',8,n)+.6*cinta('141253',45,n)+.45*cinta('201376',30,n)
g=np.full(n,.34)
g+=.5*np.exp(-((t-.6)/1.2)**2)                           # la plaza entera al empezar
for c in C:g+=.34*np.exp(-np.maximum(0,t-c)/.35)*(t>=c-.05)   # «¡eh!» en cada campanada
y=np.tanh(gente*.6)*g
v=np.zeros(n);a=int((T+.55)*SR)
for f,o in(('201376',93),('201376',99),('372088',68),('141253',84)):
    x=tr(f,o,min(6,fin-T-.3));b=min(n,a+len(x));v[a:b]+=x[:b-a]
v*=np.clip((t-T-.55)/.35,0,1)*np.clip((fin-t)/.8,0,1);y=y*np.clip((fin-t)/.8,0,1)+.55*np.tanh(v*.5)
y=y/abs(y).max();sf.write('canal/sfx/ambiente_campanadas.wav',y*.95,SR)
m=librosa.load(f'{S}/son/344965.mp3',sr=SR,mono=True)[0];i=int(3.7*SR);q=m[i:i+int(1.7*SR)];sf.write('canal/sfx/matasuegras.wav',q/abs(q).max()*np.minimum(1,(len(q)-np.arange(len(q)))/4000),SR)
fx=[['ambiente_campanadas',0,.5,0],['matasuegras',.15,.2,0],['matasuegras',round(T+1.0,2),.4,0],['cinematic-drum-big',T,.7,0]]+[['campanada_reloj',c,.8,0] for c in C]+[['cinematic-drum-big',c,.22,0] for c in C]
info={'calma':[],'remate':T,'musica':'epica','sonidos':fx};json.dump(info,open(R+'/info_sonido.json','w'))
Z.mezcla(R+'/hf_1/voz.wav',info,fin,R+'/mix.wav','campanadas');print('dura',fin,'T',T)
v,mu,e=[librosa.load(f'{R}/p_{k}.wav',sr=SR)[0] for k in('voz','mus','fx')];q=lambda x,a,b:round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
print('voz/fx entre campanadas',[(q(v,c+.9,c+1.9),q(e,c+.9,c+1.9)) for c in C[:4]],'golpe',[q(e,c,c+.3) for c in C[:4]])
