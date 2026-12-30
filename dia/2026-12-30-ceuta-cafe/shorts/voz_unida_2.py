import wave,json,numpy as np,sys
R=sys.argv[1]
def lee(t):
    w=wave.open(f'{R}/{t}/hf_1/voz.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels());s=open(f'{R}/{t}/hf_1/datos.js').read();return w.getparams(),x,json.loads(s[s.index('=')+1:s.index(',CFG=')])
pa,A,PA=lee('mix');pb,B,PB=lee('f0.8');sr=pa.framerate;assert sr==pb.framerate
def corte(x,P):
    i=[p[0] for p in P].index('perdón.');a,b=P[i][2],P[i+1][1];n=int(.01*sr);return i,float(min(np.arange(a+.05,b-.05,.01),key=lambda t:np.abs(x[int(t*sr)-n:int(t*sr)+n].astype(float)).mean()))
ia,ca=corte(A,PA);ib,cb=corte(B,PB);v=lambda x,a,b:np.sqrt((x[int(a*sr):int(b*sr)].astype(float)**2).mean())
g=min(1.4,max(.7,v(A,PA[ia+1][1],PA[-1][2])/v(B,PB[ib+1][1],PB[-1][2])));print('cortes',ca,cb,'ganancia',round(g,2),'silencio',v(A,ca-.02,ca+.02),v(B,cb-.02,cb+.02),'pausa',round(ca-PA[ia][2]+PB[ib+1][1]-cb,2))
x=np.vstack([A[:int(ca*sr)],np.clip(B[int(cb*sr):].astype(float)*g,-32768,32767).astype(np.int16)]);d=ca-cb
P=PA[:ia+1]+[[w,round(a+d,2),round(b+d,2),round(c+d,2)] for w,a,b,c in PB[ib+1:]];P[ia][3]=P[ia+1][1]
w=wave.open(f'{R}/fin/hf_1/voz.wav','wb');w.setparams(pa);w.writeframes(x.tobytes());w.close()
open(f'{R}/fin/hf_1/datos.js','w').write('const PAL='+json.dumps(P,ensure_ascii=False)+',CFG={};');print(len(x)/sr,'s')
