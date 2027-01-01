"""CANTA (1-ene-2027): convierte versos hablados en una canción: coloca cada trozo en su golpe, con la MISMA voz del cuento, sobre un acompañamiento propio.
  python infantil/canta.py <cancion.json> <salida sin extensión>   -> <salida>_cantada.wav, _recitada.wav (voz+música) y _tiempos.json
cancion.json: {"ppm":132,"personaje":{voz de voz_escena},"versos":[{"di":"…","tono":"…","silabas":[["uy",0,1,67],…(texto, golpe, duración, nota)],"acordes":["C",…uno cada 2 golpes]}]}"""
import json,re,subprocess,sys,unicodedata
from pathlib import Path
import numpy as np,soundfile as sf,warnings;warnings.filterwarnings("ignore")
R=Path(__file__).resolve().parents[1];sys.path[:0]=[str(R),str(R/"montaje_hf")];import voz_escena as V,librosa
SR=48000;FF=V.FF;import tempfile;TMP=Path(tempfile.mkdtemp())
def letras(t):return re.sub(r"[^a-zñáéíóúü]","",t.lower())
def alinea(x,sil):
    """Segundo en que empieza cada sílaba: alineación forzada letra a letra con un modelo de voz en español (local y gratis)."""
    import torch,torchaudio
    B=torchaudio.pipelines.VOXPOPULI_ASR_BASE_10K_ES;m=alinea.m=getattr(alinea,"m",None) or B.get_model();D={c:i for i,c in enumerate(B.get_labels())}
    y=torch.tensor(librosa.resample(x,orig_sr=SR,target_sr=16000)).float()[None]
    with torch.inference_mode():e=torch.log_softmax(m(y)[0],-1)
    tk=[];dq=[]
    for k,s in enumerate(sil):
        for c in letras(s):
            c=c if c in D else unicodedata.normalize("NFD",c)[0]
            if c in D:tk.append(D[c]);dq.append(k)
    a,sc=torchaudio.functional.forced_align(e,torch.tensor([tk]),blank=0);sp=torchaudio.functional.merge_tokens(a[0],sc[0].exp());f=len(x)/SR/e.shape[1]
    ini=[None]*len(sil);fin=[0]*len(sil)
    for s,k in zip(sp,dq):
        if ini[k] is None:ini[k]=s.start*f
        fin[k]=s.end*f
    return ini,fin,float(np.mean([s.score for s in sp]))
def corta(x,a,b):
    y=x[int(max(0,a)*SR):int(b*SR)].copy();n=min(300,len(y)//4);y[:n]*=np.linspace(0,1,n);y[-n*2:]*=np.linspace(1,0,n*2);return y
def estira(y,k):
    if abs(k-1)<.03:return y
    sf.write(TMP/"a.wav",y,SR);subprocess.run([FF,"-y","-loglevel","error","-i",str(TMP/"a.wav"),"-af",f"rubberband=tempo={1/k:.4f}:pitchq=quality",str(TMP/"b.wav")],check=True);return sf.read(TMP/"b.wav")[0]
def hablado(x,v,B):
    """Su voz tal cual, sin sintetizar: solo se coloca cada trozo en su golpe (estirándolo como mucho un 18 %)."""
    sil=v["silabas"];ini,fin,q=alinea(x.astype(np.float32),[s[0] for s in sil]);o=np.zeros(int(8.6*B*SR));G=v["trozos"]
    for k,(a,g,mx) in enumerate(G):
        b=G[k+1][0]-1 if k+1<len(G) else len(sil)-1;f=fin[b]+.16;f=min(f,ini[b+1]-.02 if b+1<len(sil) else len(x)/SR);y=corta(x,ini[a]-.05,f);y=estira(y,float(np.clip(mx*B/(len(y)/SR),.82,1.18)));p=int(max(0,g*B-.05)*SR);y=y[:len(o)-p];o[p:p+len(y)]+=y
    return o,q
def cantado(x,v,B):
    """La misma voz con melodía (PSOLA: conserva el timbre): la nota y la duración cambian, el sonido de la voz no."""
    import parselmouth as pm;from parselmouth.praat import call
    sil=v["silabas"];ini,fin,q=alinea(x.astype(np.float32),[s[0] for s in sil]);S=pm.Sound(x.astype(np.float64),SR);M=call(S,"To Manipulation",.005,150,700);pt=call("Create PitchTier","p",0,S.xmax);dt=call("Create DurationTier","d",0,S.xmax);o=np.zeros(int(8.6*B*SR));sal=[]
    for k,(tx,g,d,n) in enumerate(sil):
        a=max(0,ini[k]-.03);b=min(ini[k+1]-.03 if k+1<len(sil) else len(x)/SR,fin[k]+.14);h=440*2**((n-69)/12);r=float(np.clip(d*B*.96/max(.05,b-a),.6,2.2));pv=440*2**((sil[k-1][3]-69)/12) if k else h
        call(pt,"Add point",a+.001,(h+pv)/2);call(pt,"Add point",a+min(.05,(b-a)*.3),h);call(pt,"Add point",b-.002,h*.995);call(dt,"Add point",a+.001,r);call(dt,"Add point",b-.001,r);sal.append((a,b,g,r))
    call([pt,M],"Replace pitch tier");call([dt,M],"Replace duration tier");y=call(M,"Get resynthesis (overlap-add)").values[0]
    tt=lambda t:call(dt,"Get target duration",0,t) if t>0 else 0
    for a,b,g,r in sal:
        z=corta(y,tt(a),tt(b));p=int(max(0,g*B-.03)*SR);z=z[:len(o)-p];o[p:p+len(z)]+=z
    return o,q
AC={"C":(48,(64,67,72)),"F":(41,(65,69,72)),"G":(43,(62,67,71)),"Am":(45,(64,69,72)),"Dm":(50,(62,65,69))}
def musica(J,B,D,t0):
    import recita,tinysoundfont as tsf
    s=tsf.Synth(samplerate=44100);i=s.sfload(str(R/"cache/sf2/GeneralUser-GS.sf2"))
    for c,p in enumerate((32,45,24,9,73)):s.program_select(c,i,0,p)
    s.program_select(9,i,128,0,True);ev=[];add=lambda *a:ev.append(a)
    for k in range(4):add(k*B,9,37 if k<3 else 38,70,.1);add(k*B,1,(60,64,67,71)[k],70,.2)   # un compás de entrada
    for v,q in enumerate(J["versos"]):
        a=t0+v*8*B
        for h in range(8):
            ba,ac=AC[q["acordes"][h//2]];t=a+h*B;add(t,0,ba-12 if h%2==0 else ba-5,88,B*.8);[add(t+B/2,2,x-12,48,B*.3) for x in ac];add(t,9,36 if h%2==0 else 38,62 if h%2==0 else 48,.1);add(t+B/2,9,42,34,.05)
            if h%2:add(t,9,39,66,.1)
        for tx,g,d,n in q["silabas"]:add(a+g*B,3,n+12,50,d*B*.8)
        if v==2:[add(a+h*B,1,AC[q["acordes"][h//2]][1][h%3],52,.2) for h in range(8)]
    e=t0+len(J["versos"])*8*B;[add(e,c,n,90,1.2) for c,n in((0,36),(1,72),(1,76),(3,96),(2,60))];add(e,9,49,60,1)
    m=recita._toca(ev,D,(s,i)).mean(1);return librosa.resample(m,orig_sr=44100,target_sr=SR)
def main(j,sal):
    J=json.loads(Path(j).read_text(encoding="utf-8"));tr=J.get("transpone",0);AC.update({k:(b+tr,tuple(x+tr for x in a)) for k,(b,a) in AC.items()});[q.update(silabas=[[a,g,d,n+tr] for a,g,d,n in q["silabas"]]) for q in J["versos"]];B=60/J["ppm"];t0=4*B;D=t0+len(J["versos"])*8*B+1.6;N=int(D*SR);m=musica(J,B,D,t0)[:N];m=np.pad(m,(0,N-len(m)));m*=.16/np.sqrt((m**2).mean())*.55;P={"X":J["personaje"]};X=[]
    C=J["personaje"]
    for q in J["versos"]:   # exactamente la misma cadena que voz_escena: misma voz, mismo tono, mismo timbre
        x=V._nivel(V.linea({"quien":"X","di":q["de"],"tono":q["tono"],**({"semilla":q["semilla"]} if "semilla" in q else {})},P,"normal"));sf.write(TMP/"c.wav",x,SR)
        subprocess.run([FF,"-y","-loglevel","error","-i",str(TMP/"c.wav"),"-af",f"rubberband=pitch={2**(C.get('semitonos',0)/12):.4f}:tempo={C.get('vel',1)}:pitchq=quality:formant=shifted",str(TMP/"d.wav")],check=True);x=sf.read(TMP/"d.wav")[0]
        if q["de"]!=q["di"]:pre=q["de"][:q["de"].index(q["di"])];ini,_,_=alinea(x.astype(np.float32),[pre]+[z[0] for z in q["silabas"]]);x=x[int((ini[1]-.08)*SR):]   # solo el estribillo de esa frase del cuento
        X.append(x)
    T=[]
    for nom,fn in(("cantada",cantado),("recitada",hablado)):
        y=np.zeros(N)
        for v,(x,q) in enumerate(zip(X,J["versos"])):
            z,c=fn(x,q,B);z=z/np.sqrt((z[abs(z)>.01]**2).mean())*.13;a=int((t0+v*8*B)*SR);e=min(N,a+len(z));y[a:e]+=z[:e-a]
            if nom=="cantada":print(f"verso {v+1}: alineación {c:.2f}");T+=[[s[0],round(t0+(v*8+s[1])*B,3),round(t0+(v*8+s[1]+s[2]*.9)*B,3),v] for s in q["silabas"]]
        sf.write(f"{sal}_{nom}_voz.wav",y,SR);o=y+m;sf.write(f"{sal}_{nom}.wav",o*min(1,.9/abs(o).max()),SR)
    Path(f"{sal}_tiempos.json").write_text(json.dumps(T,ensure_ascii=False));print("dura",round(D,1),"s")
if __name__=="__main__":main(*sys.argv[1:3])
