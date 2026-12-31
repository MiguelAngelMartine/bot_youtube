import wave,json,numpy as np,sys
from pathlib import Path
S=sys.argv[1]
def lee(t):
    w=wave.open(f'{S}/{t}/hf_1/voz.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels());s=open(f'{S}/{t}/hf_1/datos.js').read();return w.getparams(),x,json.loads(s[s.index('=')+1:s.index(',CFG=')])
pa,A,PA=lee('g1.2');pb,B,PB=lee('g1.5');sr=pa.framerate;assert sr==pb.framerate
def corte(x,P):
    i=next(k for k,p in enumerate(P) if p[0].endswith('.'));a,b=P[i][2],P[i+1][1];n=int(.01*sr);return i,float(min(np.arange(a+.03,b-.03,.01),key=lambda t:np.abs(x[int(t*sr)-n:int(t*sr)+n].astype(float)).mean()))
ia,ca=corte(A,PA);ib,cb=corte(B,PB);v=lambda x,a,b:np.sqrt((x[int(a*sr):int(b*sr)].astype(float)**2).mean())
g=min(1.4,max(.7,v(B,PB[ib+1][1],PB[-1][2])/v(A,0,PA[-1][2])))
x=np.vstack([np.clip(A[:int(ca*sr)].astype(float)*g,-32768,32767).astype(np.int16),B[int(cb*sr):]]);d=ca-cb
P=PA[:ia+1]+[[w,round(a+d,2),round(b+d,2),round(c+d,2)] for w,a,b,c in PB[ib+1:]];P[ia][3]=P[ia+1][1]
Path(f'{S}/gu/hf_1').mkdir(parents=True,exist_ok=True)
w=wave.open(f'{S}/gu/hf_1/voz.wav','wb');w.setparams(pa);w.writeframes(x.tobytes());w.close();open(f'{S}/gu/hf_1/datos.js','w').write('const PAL='+json.dumps(P,ensure_ascii=False)+',CFG={};');print('ganancia',round(g,2),'corte',ca,cb,round(v(A,ca-.01,ca+.01)),round(v(B,cb-.01,cb+.01)))
