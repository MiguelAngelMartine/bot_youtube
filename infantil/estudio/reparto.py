"""REPARTO DE VOCES FIJO del canal infantil y grabación de un cuento.
  python infantil/estudio/reparto.py infantil/cuentos/<cuento>   lee voces.json -> voz.wav, voz.json (frases), palabras.json (tiempos)
voces.json: [{"quien","di","tono","pausa","semilla"?,"vel"?}]; «SOPLIDO» es un efecto (di = segundos). «CERDITOS» y «CABRITILLOS» hablan a coro."""
import sys,json,subprocess,uuid
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/"infantil"),str(R)];import canta as C,numpy as np,soundfile as sf,librosa
S=C.SR;ES="acento castellano de España"
VOCES={"NARRADORA":{"voz":"Kore","dir":"una cuentacuentos española de 40 años nacida en Valladolid, con acento castellano del norte de España muy marcado: pronuncia la z y la c como en Madrid, con la lengua entre los dientes, y la s castellana; entonación de España, nada latinoamericana. Voz cálida, dulce y expresiva, que cuenta un cuento a niños de 3 años, con misterio y sonrisa","semilla":11,"vel":1.05,"idioma":"es-ES"},   # elegida por el usuario el 1-ene-2027
"FAROLINA":{"voz":"Leda","dir":f"una niña española de 6 años, {ES}, voz infantil aguda, curiosa, viva y muy expresiva, en un cuento infantil","semilla":21,"semitonos":2.5,"vel":1.05},
"MIGAS":{"voz":"Algenib","dir":"un lobo de cuento infantil, español de España, grandote, gracioso y mal mentiroso, voz grave y blandita, cómico, nada terrorífico","semilla":31,"semitonos":-1,"vel":1.05},
"NICO":{"voz":"Laomedeia","dir":f"un niño español de 5 años, {ES}, voz infantil aguda, curiosa, entusiasta y con chispa, en un cuento infantil","semilla":61,"semitonos":1,"limpio":1},
"MAMÁ":{"voz":"Aoede","dir":f"una madre española de 35 años, {ES}, voz joven, clara y cariñosa, en un cuento infantil","semilla":41,"vel":1.05},
"ABUELA":{"voz":"Gacrux","dir":f"una abuela española de 75 años, {ES}, voz mayor, un poco ronca, pausada, sabia y muy cariñosa, en un cuento infantil","semilla":51,"semitonos":-1,"vel":1.05},
"PAPÁ OSO":{"voz":"Charon","dir":f"un papá oso de cuento infantil, español de España, {ES}, enorme, tímido y muy tierno; voz muy grave, redonda y suave, habla despacio, nada terrorífico","semilla":81,"semitonos":-2,"vel":1},
"MAMÁ OSA":{"voz":"Sulafat","dir":f"una mamá osa de cuento infantil, {ES}, tranquila, práctica y cariñosa, voz media, cálida y redonda","semilla":82,"semitonos":-2.5,"vel":1.03},
"BRUNO":{"voz":"Puck","dir":f"un osito, niño español de 5 años, {ES}, voz infantil blandita, cariñosa y despistada, habla con calma y mucha ternura, en un cuento infantil","semilla":83,"semitonos":4,"limpio":1,"vel":.93},
"MAMÁ CABRA":{"voz":"Callirrhoe","dir":f"una mamá cabra de cuento infantil, {ES}, joven, risueña y un poco cantarina, voz clara, cercana y muy cariñosa","semilla":91,"vel":1.03},
"TÍA":{"voz":"Autonoe","dir":f"una tía repostera de cuento infantil, española de 50 años, {ES}, jovial, redonda y de risa fácil, voz media tirando a grave, cálida y muy viva","semilla":101,"semitonos":-1,"vel":1.05},
"CENICIENTA":{"voz":"Achernar","dir":f"una niña española de 6 años, {ES}, voz infantil dulce y suave, un poco tímida y de risa fácil, muy clara, en un cuento infantil","semilla":121,"semitonos":2.5,"limpio":1},
"HADA":{"voz":"Despina","dir":f"un hada hortelana de cuento infantil, española de 45 años, {ES}, alegre, campechana y con chispa, voz adulta, ligera y muy clara","semilla":131,"vel":1.03}}
CORO=[{"voz":v,"dir":f"un cerdito de cuento, niño español de 4 años, {ES}, voz infantil aguda y muy alegre","semilla":71+k,"semitonos":s,"limpio":1} for k,(v,s) in enumerate((("Zephyr",2),("Leda",3.5),("Puck",5)))]
CORO7=[{"voz":v,"dir":f"un cabritillo de cuento, niño español de 3 o 4 años, {ES}, voz infantil muy aguda, blandita y juguetona","semilla":94+k,"semitonos":s,"limpio":1} for k,(v,s) in enumerate((("Leda",4.5),("Zephyr",3.5),("Laomedeia",4)))]
CORO2=[{"voz":v,"dir":f"{d}, {ES}, voz infantil natural, alegre y muy clara, en un cuento infantil","semilla":111+k,"semitonos":s,"limpio":1} for k,(v,d,s) in enumerate((("Puck","un niño español de 5 años",4),("Zephyr","una niña española de 4 años",2.5)))]
COROS={"CERDITOS":CORO,"CABRITILLOS":CORO7,"HERMANOS":CORO2}
def una(l,p):
    x=C.V._nivel(C.V.linea(dict(l,quien="X"),{"X":p},"normal"));st,ve=p.get("semitonos",0),p.get("vel",1)*l.get("vel",1)   # "vel" en la frase: esa frase más despacio (<1)
    # tono cambiando la velocidad y ritmo con atempo: nada de rubberband, que dejaba un sonido metálico (Nico y Farolina, 1-ene-2027)
    if st:x=librosa.resample(x,orig_sr=int(S*2**(st/12)),target_sr=S);ve=l.get("vel",1) if p.get("limpio") else ve/2**(st/12)
    if abs(ve-1)>.01:
        a=C.V.CA/f"_{uuid.uuid4().hex}.wav";b=a.with_suffix(".b.wav");sf.write(a,x,S);subprocess.run([C.FF,"-y","-loglevel","error","-i",str(a),"-af",f"atempo={ve:.4f}",str(b)],check=True);x=sf.read(b)[0];a.unlink();b.unlink()
    return aprieta(x)
def aprieta(y,MAX=.36):
    """Recorta los silencios largos de dentro de la frase."""
    e=np.sqrt(np.convolve(y**2,np.ones(960)/960,"same"))<10**(-43/20);r=[];a=0;d=np.flatnonzero(np.diff(np.r_[0,e.astype(int),0]))
    for s,f in zip(d[::2],d[1::2]):
        if (f-s)/S>MAX and s>0 and f<len(y):m=int(MAX*S/2);p=y[a:s+m].copy();p[-240:]*=np.linspace(1,0,240);r.append(p);a=f-m
    return np.concatenate(r+[y[a:]])
def soplido(d,g=.16):
    """Aire que crece y se va: ruido suave con dos bandas, sin susto."""
    from scipy.signal import butter,sosfilt
    n=int(d*S);r=np.random.default_rng(3).standard_normal(n);u=np.arange(n)/n;a=sosfilt(butter(2,(260,900),"band",fs=S,output="sos"),r);b=sosfilt(butter(2,(900,2600),"band",fs=S,output="sos"),r);y=(a/a.std()+.45*b/b.std()*(.5+.5*np.sin(2*np.pi*3*u*d)))*np.sin(np.pi*u**.7)**1.3;return y/abs(y).max()*g*2
def linea(l):
    if l["quien"]=="SOPLIDO":return soplido(float(l["di"]))
    if l["quien"] not in COROS:return una(l,VOCES[l["quien"]])
    Y=[una(l,p) for p in COROS[l["quien"]]];n=len(Y[0]);o=np.zeros(n+2400)
    for k,y in enumerate(Y):   # el primero lleva la frase y los demás se ajustan a su ritmo: así se entiende lo que dicen
        if k:y=librosa.effects.time_stretch(y,rate=float(np.clip(len(y)/n,.75,1.35)))[:n]
        o[k*300:k*300+len(y)]+=y*(.92,.3,.26)[k]
    o[n-3400:n]*=np.linspace(1,0,3400);o[n:]=0   # sin corte seco al final
    return o*(1.14 if l["quien"]=="HERMANOS" else 1)   # dos voces solas quedaban algo flojas
if __name__=="__main__":
    A=Path(sys.argv[1]);import os;os.environ.setdefault("EH_VIDEO",A.resolve().name);L=json.loads((A/"voces.json").read_text())
    with ThreadPoolExecutor(4) as e:Y=list(e.map(linea,L))
    T=[];o=[];t=0;P=[]
    for i,(l,y) in enumerate(zip(L,Y)):
        T.append({"quien":l["quien"],"di":l["di"],"t0":round(t,3),"t1":round(t+len(y)/S,3)})
        if l["quien"]!="SOPLIDO":
            w=[q for q in l["di"].split() if C.letras(q)];a,b,q=C.alinea(y.astype(np.float32),w)
            for k,z in enumerate(w):s=a[k] if a[k] is not None else (b[k-1] if k else 0);P.append([z,round(t+s,2),round(t+max(b[k],s+.12),2),i])
            if q<.55:print("  alineación floja",round(q,2),l["di"])
        p=int(l.get("pausa",.35)*S);o+=[y,np.zeros(p)];t+=(len(y)+p)/S
    x=np.concatenate(o);sf.write(A/"voz.wav",x*min(1,.9/abs(x).max()),S);(A/"voz.json").write_text(json.dumps(T,ensure_ascii=False,indent=1));(A/"palabras.json").write_text(json.dumps(P,ensure_ascii=False))
    for i,m in enumerate(T):print(i,m["t0"],m["t1"],m["quien"][:4],m["di"])
