"""CANTA (1-ene-2027): convierte versos hablados en una canción: coloca cada sílaba en su nota (WORLD) sobre un acompañamiento propio.
  python infantil/canta.py <cancion.json> <salida sin extensión>   -> <salida>_cantada.wav, _recitada.wav (voz+música) y _tiempos.json
cancion.json: {"ppm":132,"personaje":{voz de voz_escena},"versos":[{"di":"…","tono":"…","silabas":[["uy",0,1,67],…(texto, golpe, duración, nota)],"acordes":["C",…uno cada 2 golpes]}]}"""
import json,re,subprocess,sys,unicodedata
from pathlib import Path
import numpy as np,soundfile as sf,warnings;warnings.filterwarnings("ignore")
R=Path(__file__).resolve().parents[1];sys.path[:0]=[str(R),str(R/"montaje_hf")];import voz_escena as V,pyworld as pw,librosa
SR=48000;FF=V.FF;FORM=1.1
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
def verso(x,sil,B,melodia):
    """x hablado -> los mismos sonidos con cada sílaba en su golpe; con melodía o con su entonación natural."""
    x=x.astype(np.float64);f0,t=pw.harvest(x,SR,f0_floor=120,f0_ceil=900,frame_period=5);sp=pw.cheaptrick(x,f0,t,SR);ap=pw.d4c(x,f0,t,SR)
    ini,fin,q=alinea(x.astype(np.float32),[s[0] for s in sil]);ini=[max(0,i-.02) for i in ini];N=int((max(s[1]+s[2] for s in sil)*B+.35)/.005);idx=np.zeros(N);no=np.zeros(N);viva=np.zeros(N)
    for k,(tx,g,d,n) in enumerate(sil):
        a=ini[k];b=min(ini[k+1] if k+1<len(sil) else len(x)/SR-.03,fin[k]+.16);du=d*B*(.97 if k+1<len(sil) and abs(sil[k+1][1]-g-d)<.01 else .9);p0=int(g*B/.005);p1=min(N,int((g*B+du)/.005));m=p1-p0;L=b-a;c=min(.07,L*.35)
        u=np.arange(m)*.005;w=np.where(u<c,a+u,a+c+(u-c)*(L-c)/max(.01,du-c)) ;idx[p0:p1]=w/.005;no[p0:p1]=n;viva[p0:p1]=np.minimum(1,np.minimum((np.arange(m)+1)/3,(m-np.arange(m))/(8 if d<1 else 22)))
    i0=np.clip(idx.astype(int),0,len(f0)-2);fr=(idx-i0)[:,None];nb=sp.shape[1];bb=np.clip(np.arange(nb)/FORM,0,nb-1);b0=np.minimum(bb.astype(int),nb-2);bf=bb-b0;sp=sp[:,b0]*(1-bf)+sp[:,b0+1]*bf;ap=ap[:,b0]*(1-bf)+ap[:,b0+1]*bf;S=sp[i0]*(1-fr)+sp[i0+1]*fr;P=np.clip(ap[i0]*(1-fr)+ap[i0+1]*fr,0,1);v=f0[i0]>0
    if melodia:
        n=no.copy();z=n>0;n=np.interp(np.arange(N),np.where(z)[0],n[z]);k=np.hanning(13);n=np.convolve(np.pad(n,6,"edge"),k/k.sum(),"valid");tt=np.arange(N)*.005;vib=np.zeros(N)
        for s in sil:
            if s[2]>=1.5:a=int((s[1]*B+.28)/.005);b=min(N,int((s[1]+s[2])*B/.005));vib[a:b]=.28*np.minimum(1,np.arange(b-a)/40)*np.sin(2*np.pi*5.6*tt[:b-a])
        F=440*2**((n+vib-69)/12)*v
    else:F=f0[i0]*v*1.155
    y=pw.synthesize(F.copy(order="C"),(S*viva[:,None]**2+1e-16).copy(order="C"),P.copy(order="C"),SR,5);g=np.ones(len(y));E=[float(np.sqrt((y[int(s[1]*B*SR):int((s[1]+s[2])*B*SR)]**2).mean()))+1e-6 for s in sil];me=np.median(E)
    for s,e in zip(sil,E):g[int(s[1]*B*SR):int((s[1]+s[2])*B*SR)]=np.clip(me/e,.55,2.4)
    k=np.hanning(1200);g=np.convolve(np.pad(g,600,"edge"),k/k.sum(),"same")[600:600+len(y)];return (y*g).astype(np.float32),q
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
    for q in J["versos"]:
        w=V.linea({"quien":"X","di":q["di"],"tono":q["tono"]},P,"normal");x=V._nivel(w)
        X.append(x)
    T=[]
    for nom,mel in(("cantada",1),("recitada",0)):
        y=np.zeros(N)
        for v,(x,q) in enumerate(zip(X,J["versos"])):
            z,c=verso(x,q["silabas"],B,mel);z=z/np.sqrt((z[abs(z)>.01]**2).mean())*.13;a=int((t0+v*8*B)*SR);e=min(N,a+len(z));y[a:e]+=z[:e-a]
            if mel:print(f"verso {v+1}: alineación {c:.2f}");T+=[[s[0],round(t0+(v*8+s[1])*B,3),round(t0+(v*8+s[1]+s[2]*.9)*B,3),v] for s in q["silabas"]]
        eco=np.zeros(N)
        for d,g in((.031,.16),(.053,.12),(.087,.09),(.131,.06)):k=int(d*SR);eco[k:]+=y[:-k]*g
        sf.write(f"{sal}_{nom}_voz.wav",y,SR);o=y+eco+m;sf.write(f"{sal}_{nom}.wav",o*min(1,.9/abs(o).max()),SR)
    Path(f"{sal}_tiempos.json").write_text(json.dumps(T,ensure_ascii=False));print("dura",round(D,1),"s")
if __name__=="__main__":main(*sys.argv[1:3])
