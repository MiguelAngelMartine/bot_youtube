import wave,json,numpy as np,sys
R=sys.argv[1]
def lee(t):
    w=wave.open(f'{R}/t{t}/hf_1/voz.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels());s=open(f'{R}/t{t}/hf_1/datos.js').read();return w.getparams(),x,json.loads(s[s.index('=')+1:s.index(',CFG=')])
pa,A,PA=lee('1.1');pb,B,PB=lee('0.9');sr=pa.framerate;assert sr==pb.framerate and pa.nchannels==pb.nchannels
def corte(x,P):
    i=[p[0] for p in P].index('garantías.');a,b=P[i][2],P[i+1][1];n=int(.01*sr);best=min(np.arange(a+.05,b-.05,.01),key=lambda t:np.abs(x[int(t*sr)-n:int(t*sr)+n].astype(float)).mean());return i,float(best)
ia,ca=corte(A,PA);ib,cb=corte(B,PB)
v=lambda x,a,b:np.sqrt((x[int(a*sr):int(b*sr)].astype(float)**2).mean())
ra,rb,rb1=v(A,0,ca),v(B,cb,cb+8),v(B,0,cb);g=min(1.4,max(.7,rb1/ra));print('cortes',ca,cb,'nivel 1.1',round(ra),'0.9 misma frase',round(rb1),'resto',round(rb),'ganancia',round(g,2),'silencio',v(A,ca-.02,ca+.02),v(B,cb-.02,cb+.02))
x=np.vstack([np.clip(A[:int(ca*sr)].astype(float)*g,-32768,32767).astype(np.int16),B[int(cb*sr):]]);d=ca-cb
P=PA[:ia+1]+[[w,round(a+d,2),round(b+d,2),round(c+d,2)] for w,a,b,c in PB[ib+1:]];P[ia][3]=P[ia+1][1]
w=wave.open(f'{R}/mix/hf_1/voz.wav','wb');w.setparams(pa);w.writeframes(x.tobytes());w.close()
open(f'{R}/mix/hf_1/datos.js','w').write('const PAL='+json.dumps(P,ensure_ascii=False)+',CFG={};');print(len(x)/sr,'s')
