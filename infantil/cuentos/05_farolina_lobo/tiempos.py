"""Pausas y recortes del episodio 1 sobre la voz aprobada (voz_base.wav, sin tocar): (segundo de la voz base, segundos que se añaden o se quitan, medio hueco).
real(t): de la voz base al vídeo. Deja voz.wav, voz.json y palabras.json ya con las pausas."""
import json
from pathlib import Path
A=Path(__file__).parent
INS=[(60.85,1.5,.03),(66.92,1.26,.05),(71.87,.15,.1),(79.33,1.26,.02),(85.23,.15,.1),(92.50,1.26,.02),(115.7,-.9,0),(118.25,-.55,0),(149.95,.2,.06),(151.40,.2,.1),(161.28,.8,.14)]
def real(t):
    d=0
    for p,x,g in INS:
        if x<0:d-=min(-x,max(0,t-p))
        elif t>=p+g:d+=x
        elif t>p-g:d+=x*(t-p+g)/(2*g)
    return t+d
REL=[[0,0]]
for p,x,g in INS:
    for q in((p-g,p+g) if x>0 else (p,p-x)):REL.append([real(q),q])
REL.append([real(400),400])
if __name__=="__main__":
    import numpy as np,soundfile as sf
    x,S=sf.read(A/"voz_base.wav");T=[];u=0
    for p,d,g in INS:
        i=int(p*S);T.append(x[u:i])
        if d>0:T.append(np.zeros((int(d*S),)+x.shape[1:]));u=i
        else:
            u=int((p-d)*S);assert abs(x[i:u]).max()<.02,(p,abs(x[i:u]).max())
        z=x[max(0,i-480):i+480];print(p,"nivel en el corte",round(float(abs(z).max()),4))
    T.append(x[u:]);sf.write(A/"voz.wav",np.concatenate(T),S)
    V=json.loads((A/"voz_base.json").read_text())
    for m in V:m["t0"],m["t1"]=round(real(m["t0"]),3),round(real(m["t1"]),3)
    P=json.loads((A/"palabras_base.json").read_text())
    for p in P:p[1],p[2]=round(real(p[1]),3),round(real(p[2]),3)
    (A/"voz.json").write_text(json.dumps(V,ensure_ascii=False,indent=1));(A/"palabras.json").write_text(json.dumps(P,ensure_ascii=False));print("fin",round(real(174.3),2))
