"""camp.py <toma> <salida> [pausa]: deja la voz igual y alarga solo el silencio antes de cada uno de los 12 líos; añade mezcla con campanadas"""
import sys,json,wave,numpy as np
sys.path[:0]=['montaje_hf','.'];import sonido
from pathlib import Path
R,O=sys.argv[1:3];G=float(sys.argv[3]) if len(sys.argv)>3 else .62
w=wave.open(R+'/hf_1/voz.wav');sr=w.getframerate();ch=w.getnchannels();X=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,ch);s=open(R+'/hf_1/datos.js').read();P=json.loads(s[s.index('=')+1:s.index(',CFG=')])
fin=[i for i,p in enumerate(P) if p[0].endswith('.')];assert len(fin)==14,len(fin)
mono=np.abs(X[:,0].astype(float));n=int(.01*sr);out=[];Q=[];ult=0;d=0;C=[];j=0
for k,i in enumerate(fin):
    Q+=[[a,round(b+d,2),round(c+d,2),round(e+d,2)] for a,b,c,e in P[j:i+1]];j=i+1
    if k==13:break
    a,b=P[i][2],P[i+1][1];c=min(np.arange(max(a-.02,0),max(b-.01,a+.02),.01),key=lambda t:mono[max(0,int(t*sr)-n):int(t*sr)+n].mean())
    extra=max(0,(G if k<12 else .8)-(b-a));out+=[X[ult:int(c*sr)],np.zeros((int(extra*sr),ch),np.int16)];ult=int(c*sr);d+=int(extra*sr)/sr
    if k<12:C.append(round(P[i][2]+d-int(extra*sr)/sr+.03,3))
    Q[-1][3]=round(b+d,2)
out.append(X[ult:]);Y=np.vstack(out);Path(O+'/hf_1').mkdir(parents=True,exist_ok=True)
v=wave.open(O+'/hf_1/voz.wav','wb');v.setparams(w.getparams());v.writeframes(Y.tobytes());v.close()
open(O+'/hf_1/datos.js','w').write('const PAL='+json.dumps(Q,ensure_ascii=False)+',CFG={};');json.dump(C,open(O+'/campanadas.json','w'))
import soundfile as sf
from scipy.signal import resample_poly
b=sonido.propio('campanada');b=b/np.abs(b).max();b=resample_poly(b,sr,sonido.SR);m=Y[:,0]/32768;m=np.concatenate([m,np.zeros(int(1.5*sr))])
for t in C:
    k=int(t*sr);q=b[:len(m)-k];m[k:k+len(q)]+=.3*q
sf.write(O+'/mezcla.wav',m/max(1,np.abs(m).max()/.97),sr);print('dura',round(len(Y)/sr,1),'campanadas',C)
