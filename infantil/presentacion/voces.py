"""Pruebas de voz de Nico: tres candidatas con las mismas frases."""
import sys,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/"infantil"),str(R)];import canta as C,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor as P
A=Path(__file__).parent;V={"A":{"voz":"Puck","semitonos":4.5,"vel":1.02},"B":{"voz":"Laomedeia","semitonos":1,"vel":1.0},"C":{"voz":"Zephyr","semitonos":2,"vel":1.0}}
D="un niño español de 5 años, acento castellano de España, voz infantil aguda, curiosa, entusiasta y con chispa, en un cuento infantil"
for q in V.values():q["dir"]=D;q["semilla"]=61
L=[("¡Hola! ¡Soy Nico!","niño pequeño, contentísimo de conocerte"),("¿Vamos a ver?","niño pequeño curioso, con muchas ganas de aventura"),("¡Uy, uy, uy, aquí pasa algo!","niño pequeño sorprendidísimo, cantarín y juguetón")]
def una(q):
    k,i=q;p=V[k];x=C.V._nivel(C.V.linea({"quien":"X","di":L[i][0],"tono":L[i][1]},{"X":{**p}},"normal"));a,b=A/f"_{k}{i}a.wav",A/f"_{k}{i}b.wav";sf.write(a,x,C.SR)
    subprocess.run([C.FF,"-y","-loglevel","error","-i",str(a),"-af",f"rubberband=pitch={2**(p['semitonos']/12):.4f}:tempo={p['vel']}:pitchq=quality:formant=shifted",str(b)],check=True);y=sf.read(b)[0];a.unlink();b.unlink();return y
Q=[(k,i) for k in V for i in range(3)]
with P(3) as e:Y=dict(zip(Q,e.map(una,Q)))
S=C.SR
for k in V:
    o=[];
    for i in range(3):o+=[Y[k,i],np.zeros(int(.45*S))]
    sf.write(A/f"nico_{k}.wav",np.concatenate(o),S);print(k,[round(len(Y[k,i])/S,2) for i in range(3)],[round(C.alinea(Y[k,i].astype(np.float32),[z for z in L[i][0].split()])[2],2) for i in range(3)])
