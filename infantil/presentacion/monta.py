"""Muestra de identidad (20 s): encendido del farolillo, presentación de Nico y apagado. Deja index.html, dibujo.js y mezcla.wav."""
import sys,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[2];A=Path(__file__).parent;sys.path[:0]=[str(R/"infantil/estudio"),str(R/"infantil"),str(R),str(R/"montaje_hf"),str(R/"dia/2027-01-01-cuento-infantil")]
import canta as C,pagina,numpy as np,soundfile as sf,librosa,recita,tinysoundfont as tsf,importlib.util
q=importlib.util.spec_from_file_location("sonido_cuento",R/"dia/2027-01-01-cuento-infantil/sonido.py");sc=importlib.util.module_from_spec(q);q.loader.exec_module(sc)
S=C.SR;FIN=20.;v=sf.read(A/"nico_B_limpia.wav")[0];N=int(FIN*S);voz=np.zeros(N);T=["¡Hola! ¡Soy Nico!","¿Vamos a ver?","¡Uy, uy, uy, aquí pasa algo!"];D=None;P=[];LN=[];PW=[];c=0
K=np.convolve(abs(v),np.ones(480)/480,'same')>.004;Z=np.flatnonzero(np.diff(np.r_[0,K,0]));U=[[Z[0],Z[1]]]
for p0,p1 in zip(Z[2::2],Z[3::2]):
    if p0-U[-1][1]<.42*S:U[-1][1]=p1
    else:U.append([p0,p1])
assert len(U)==3,[(a/S,b/S) for a,b in U]
for i,((u0,u1),t0) in enumerate(zip(U,(6.55,8.95,11.0))):
    y=v[u0:u1];d=len(y)/S;a=int(t0*S);voz[a:a+len(y)]+=y;W=T[i].split();I,F,_=C.alinea(y.astype(np.float32),W);LN.append([t0,t0+d]);p=[[W[k],round(t0+I[k],2),round(t0+max(F[k],I[k]+.12),2),i] for k in range(len(W))];P+=p;PW.append([[z[1],z[2]] for z in p])
pagina.monta(A,{"PAL":P,"LN":LN,"PW":PW,"SUB":[[LN[0][0]-.05,LN[0][1]+.3,T[0]],[LN[1][0]-.05,LN[1][1]+.4,T[1]],[LN[2][0]-.05,LN[2][1]+.5,"¡Uy, uy, uy,|aquí pasa algo!"]]})
# melodía del farolillo: seis notes propias; subiendo al encenderse, bajando al apagarse
s=tsf.Synth(samplerate=44100);f=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"));[s.program_select(k,f,0,p) for k,p in enumerate((10,45,48,73,8))]
ev=[];M=(67,72,76,74,79,84)
for k,(n,t) in enumerate(zip(M,(1.62,1.86,2.1,2.46,2.7,3.06))):ev+=[(t,0,n,92,1.4),(t,4,n+12,46,1.2)]
ev+=[(3.06,2,x,46,1.9) for x in(60,64,67)]+[(3.06,1,48,84,.5),(1.62,2,55,34,1.4),(1.62,2,62,34,1.4)]
B=.42;AC=[(48,(64,67,72)),(53,(65,69,72)),(55,(62,67,71)),(48,(64,67,72))];t=5.1;n=0
while t<14.6:
    b,a=AC[n%4];ev+=[(t,1,b,78,.3)]+[(t+k*B,1,x,46,.2) for k in(1,2) for x in a]+[(t+k*B,0,a[(n+k)%3]+12,50,.6) for k in range(3)];t+=3*B;n+=1
for k,(m,t) in enumerate(zip((84,79,76,74,72,67,72),(16.6,16.95,17.3,17.75,18.2,18.65,19.05))):ev+=[(t,0,m,84-k*4,1.8)]
ev+=[(15.1,2,x,40,3.4) for x in(60,64,67)]+[(18.6,2,x,34,1.3) for x in(48,60,64)]
m=librosa.resample(recita._toca(ev,FIN,(s,f)).mean(1),orig_sr=44100,target_sr=S)[:N];m=np.pad(m,(0,N-len(m)));fx=np.zeros(N)
for z,t,g in[("whoosh-medium-soft",.15,.18),("brillo",1.6,.35),("pop-large-in",3.0,.35),("whoosh-medium-soft",5,.25),("pasos",5.2,.25),("pop-medium-in",PW[0][2][0],.35),("whoosh-medium-soft",15,.25),("pop-large-in",15.5,.35)]+[("uy",PW[2][k][0],.4) for k in range(3)]+[("boing",14.0,.25)]:
    e=librosa.resample(np.asarray(sc.efecto(z),dtype=float),orig_sr=44100,target_sr=S);e=e/(abs(e).max()+1e-9)*g;a=int(t*S);k=min(len(e),N-a);fx[a:a+k]+=e[:k]
env=np.convolve(abs(voz),np.ones(9600)/9600,"same");duck=1-.6*np.clip(env/.03,0,1);o=voz*1.0+m/abs(m).max()*.42*duck+fx*.5;o[-int(.4*S):]*=np.linspace(1,0,int(.4*S));sf.write(A/"_o.wav",o/max(1,abs(o).max()),S)
subprocess.run([C.FF,"-y","-loglevel","error","-i",str(A/"_o.wav"),"-af","loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.5dB,alimiter=limit=0.84:level=0","-ac","2","-ar","48000",str(A/"mezcla.wav")],check=True);(A/"_o.wav").unlink();print("ok",P)
