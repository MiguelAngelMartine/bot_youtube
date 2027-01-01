"""MONTAJE NATURAL (a prueba desde el 1-ene-2027, Short de Ceuta): fotos con aspecto de móvil, cámara en mano y clips animados, sin decorado 3D.
  python montaje_hf/natural.py <fecha> <n> prueba [t1,t2,…]   fotogramas a hf_N/natural.jpg
  python montaje_hf/natural.py <fecha> <n> genera             vídeo con sonido a shorts/short_N.mp4 (pide el OK de la hoja de escenas)
hf_N/natural.json: {"fin", "remate", "musica", "tomas": [{"t", "img" (Imagenes/Decorados), "de": [cx,cy,zoom], "a": [cx,cy,zoom], "mano", "golpe", "clip", "clip_desde", "vel"}],
 "titulo": {"texto","hasta"}, "lista": [["texto", t]], "lista_hasta", "bandos": [["texto", x, t, color]], "sonidos": [[nombre, t, volumen, tono]]}"""
import json,math,re,shutil,subprocess,sys
from pathlib import Path
from multiprocessing import Pool
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent.parent;sys.path[:0]=[str(R),str(R/"montaje_hf")]
FF="/home/miguel/animacion/bin/ffmpeg";W,H,N=1080,1920,30;AM="#ffd23c";OSC=(12,12,16)
fecha,n,orden=sys.argv[1:4];SH=R/"dia"/fecha/"shorts";B=SH/f"hf_{n}";J=json.loads((B/"natural.json").read_text());S=json.loads((SH/f"short_{n}.json").read_text());PAL=json.loads((B/"pal.json").read_text())
TO=J["tomas"];FIN=J["fin"];OUT=B/"cuadros";_I={};_F={}
def F(f,z):
    if (f,z) not in _F:_F[f,z]=ImageFont.truetype(str(R/"fuentes"/f),z)
    return _F[f,z]
def foto(a):
    if a not in _I:
        i=cv2.imread(str(R/"Imagenes/Decorados"/f"{a}.png"));i=cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);_I[a]=cv2.addWeighted(i,1.5,cv2.GaussianBlur(i,(0,0),2.2),-.5,0)
    return _I[a]
def clip(x,t):
    k=x["clip"]
    if k not in _I:
        c=cv2.VideoCapture(str(B/"clips"/f"{k}.mp4"));L=[]
        while True:
            o,f=c.read()
            if not o:break
            L.append(f)
        _I[k]=(L,c.get(cv2.CAP_PROP_FPS) or 16)
    L,fps=_I[k];p=min(max(0,(x.get("clip_desde",0)+(t-x["t"])*x.get("vel",1))*fps),len(L)-1);a=int(p);q=p-a;f=L[a] if q<.05 or a+1>=len(L) else cv2.addWeighted(L[a],1-q,L[a+1],q,0)
    f=cv2.resize(f,(1536,2752),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(f,1.45,cv2.GaussianBlur(f,(0,0),3),-.45,0)
hay=lambda x:x.get("clip") and (B/"clips"/f"{x['clip']}.mp4").exists()
def toma(i,c,t,a):
    h,w=i.shape[:2];b=max(W/w,H/h)*1.03*c[2];dx=a*(5*math.sin(2.1*t+.4)+3*math.sin(5.3*t+1.7)+1.2*math.sin(11*t));dy=a*(4*math.sin(1.7*t+2)+3*math.sin(4.6*t+.3)+1.2*math.sin(12.3*t+1));g=min(a,2)*(.18*math.sin(1.3*t)+.08*math.sin(4.1*t))
    mw,mh=W/2/b+14/b,H/2/b+14/b;X=min(max(c[0]*w,mw),w-mw);Y=min(max(c[1]*h,mh),h-mh);M=cv2.getRotationMatrix2D((X,Y),g,b);M[0,2]+=W/2-X+dx;M[1,2]+=H/2-Y+dy
    return cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_AREA if b<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
GR=[];_g=[]
for p in PAL:
    _g.append(p)
    if p[0][-1] in ".?," or len(" ".join(x[0] for x in _g))>=14:GR.append(_g);_g=[]
if _g:GR.append(_g)
for j in range(len(GR)-1,0,-1):   # ninguna palabra suelta: se une a las anteriores o se lleva una
    if len(GR[j])==1 and GR[j-1][-1][0][-1] not in ".?,":
        if len(" ".join(x[0] for x in GR[j-1]+GR[j]))<=21:GR[j-1]+=GR.pop(j)
        elif len(GR[j-1])>1:GR[j].insert(0,GR[j-1].pop())
def caja(d,x,y,tx,f,fondo,color,a="la",p=(22,12)):
    b=d.textbbox((x,y),tx,font=f,anchor=a);d.rounded_rectangle((b[0]-p[0],b[1]-p[1],b[2]+p[0],b[3]+p[1]),12,fill=fondo);d.text((x,y),tx,font=f,fill=color,anchor=a)
def cuadro(i):
    cv2.setNumThreads(1);t=i/N;k=max(j for j,x in enumerate(TO) if x["t"]<=t+1e-6);x=TO[k];fin=TO[k+1]["t"] if k+1<len(TO) else FIN;u=(t-x["t"])/(fin-x["t"]);e=u*u*(3-2*u) if x.get("suave") else u
    c=[p+(q-p)*e for p,q in zip(x["de"],x.get("a",x["de"]))];m=x.get("mano",1)
    for g in [y["golpe"] for y in TO if y.get("golpe") is not None]:
        if g<=t<g+.7:z=math.exp(-7*(t-g));m+=5*z;c[2]*=1+.07*z
    im=toma(clip(x,t) if hay(x) else foto(x["img"]),c,t,m).astype(np.int16);im+=np.random.default_rng(i).normal(0,2.2,(H//2,W//2,1)).repeat(2,0).repeat(2,1).astype(np.int16);im=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1])
    ov=Image.new("RGBA",(W,H),(0,0,0,0));d=ImageDraw.Draw(ov);lo=Image.open(B/"img/logo.png").convert("RGBA").resize((104,104));ov.paste(lo,(40,40),lo)
    if S.get("kicker"):caja(d,170,92,S["kicker"],F("Inter-Bold.ttf",38),(12,16,28,200),"white","lm")
    caja(d,W-62,92,"Recreación",F("Inter-SemiBold.ttf",32),(0,0,0,130),(255,255,255,235),"rm",(16,10))
    q=J.get("titulo")
    if q and t<q["hasta"]:
        f=F("Bangers-Regular.ttf",250);d.text((W/2-14,250),q["texto"],font=f,fill=AM,anchor="mt",stroke_width=14,stroke_fill=OSC)
    L=[z for z in J.get("lista",[]) if z[1]<=t]
    if L and t<J["lista_hasta"]:
        alto=40+len(J["lista"])*96;d.rounded_rectangle((60,196,1020,196+alto),20,fill=(10,14,26,205))
        for j,(tx,ti) in enumerate(L):a=min(1,(t-ti)/.18);d.text((110-30*(1-a),222+j*96),tx,font=F("Inter-Black.ttf",66),fill=(255,210,60,255) if t-ti<.9 else (255,255,255,255))
    for tx,bx,ti,co in J.get("bandos",[]):
        if t>=ti:
            a=min(1,(t-ti)/.16);z=int(62*(1.25-.25*a))
            for j,l in enumerate(tx.split("\n")):caja(d,bx,330+j*96,l,F("Inter-Black.ttf",z),tuple(co),"white","mm",(20,14))
    G=next((g for j,g in enumerate(GR) if g[0][1]<=t<(GR[j+1][0][1] if j+1<len(GR) else 99)),None)
    if G and t<G[-1][2]+.9:
        f=F("Inter-Black.ttf",72);sp=18;ws=[d.textlength(p[0],font=f) for p in G];X=(W-sum(ws)-sp*(len(G)-1))/2
        for p,w in zip(G,ws):d.text((X,1290),p[0],font=f,fill=AM if p[1]<=t<p[3] else "white",stroke_width=8,stroke_fill=OSC);X+=w+sp
    v=S["fuente_visible"];a=J["fuente"]
    if a[0]<=t<a[1]:caja(d,W/2,1470,"Fuente: "+v["texto"],F("Inter-SemiBold.ttf",38),(13,16,28,220),"white","mm")
    im.paste(ov,(0,0),ov);im.save(OUT/f"{i:04d}.jpg",quality=95,subsampling=0);return i
def main():
    fr=list(range(round(FIN*N)))
    if orden=="genera" and not (B/"escenas.ok").exists():raise SystemExit("NO SE GENERA: falta el OK a la hoja de escenas")
    if orden=="prueba":fr=[int(float(z)*N) for z in sys.argv[4].split(",")] if len(sys.argv)>4 else [int((x["t"]+(( TO[j+1]["t"] if j+1<len(TO) else FIN)-x["t"])*.75)*N) for j,x in enumerate(TO)]
    shutil.rmtree(OUT,ignore_errors=True);OUT.mkdir()
    with Pool(4) as p:p.map(cuadro,fr,chunksize=1 if orden=="prueba" else 10)
    if orden=="prueba":
        C=min(8,len(fr));o=Image.new("RGB",(270*C,480*math.ceil(len(fr)/C)))
        for j,i in enumerate(fr):o.paste(Image.open(OUT/f"{i:04d}.jpg").resize((270,480)),((j%C)*270,(j//C)*480))
        o.save(B/"natural.jpg",quality=90);return print(B/"natural.jpg",len(fr))
    import sonido
    sonido.mezcla(B/"voz.wav",{"calma":J.get("calma",[]),"remate":J.get("remate"),"musica":J.get("musica"),"sonidos":J["sonidos"]},FIN,B/"mix.wav",fecha+n);t=B/"final.mp4"
    subprocess.run([FF,"-y","-loglevel","error","-framerate",str(N),"-i",str(OUT/"%04d.jpg"),"-i",str(B/"mix.wav"),"-c:v","libx264","-preset","medium","-crf","18","-maxrate","14M","-bufsize","28M","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart",str(t)],check=True)
    s=SH/f"short_{n}.mp4"
    if s.exists():s.replace(B/f"anterior_{int(s.stat().st_mtime)}.mp4")
    t.replace(s);shutil.rmtree(OUT);print("HECHO",s)
if __name__=="__main__":main()
