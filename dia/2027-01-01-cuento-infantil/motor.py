"""MONTADOR DE CUENTOS (a prueba, 1-ene-2027): cada plano es una ilustración entera que se mueve: cámara, boca que se abre con la voz (imagen _b), parpadeo (_o) y partes que se doblan o crecen.
Todo en coordenadas 0-1 de la ilustración. Los planos, en planos.py."""
import json,math,subprocess,sys
from multiprocessing import Pool
from pathlib import Path
import cv2,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
A=Path(__file__).resolve().parent;R=A.parents[1];FF="/home/miguel/animacion/bin/ffmpeg";W,H,FPS=1080,1920,30;SW,SH=1536,2752
cv2.setNumThreads(1)
som=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def rebote(x):x=min(1,max(0,x));return 1-math.cos(x*math.pi*2.6)*math.exp(-4.2*x)*(1-x)
def carga(n):
    i=cv2.imread(str(A/"img"/f"{n}.png"));i=cv2.resize(i,(SW,SH),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(i,1.35,cv2.GaussianBlur(i,(0,0),2.2),-.35,0)
def variante(base,n,caja=None):
    """Alinea la variante con su base y devuelve (imagen, máscara) solo de lo que cambia dentro de la caja: el resto no tiembla."""
    f=A/"img"/f"{n}.png"
    if not f.exists():return None
    v=carga(n);g=lambda i:cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(SW//4,SH//4)).astype(np.float32);M=np.eye(2,3,dtype=np.float32)
    try:
        _,M=cv2.findTransformECC(g(base),g(v),M,cv2.MOTION_AFFINE,(3,60,1e-5),None,5);M[:,2]*=4;v=cv2.warpAffine(v,M,(SW,SH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    except cv2.error:pass
    m=np.zeros((SH,SW),np.float32)
    if caja:
        for x0,y0,x1,y1 in ([caja] if not isinstance(caja[0],(list,tuple)) else caja):cv2.ellipse(m,(int((x0+x1)/2*SW),int((y0+y1)/2*SH)),(int((x1-x0)/2*SW),int((y1-y0)/2*SH)),0,0,360,1,-1)
        m=cv2.GaussianBlur(m,(0,0),14)
    return v,m[...,None]
class Peli:
    def __init__(s,P,voz,fin):
        s.P,s.fin=P,fin;x,sr=sf.read(voz);x=x.mean(1) if x.ndim>1 else x;n=sr//FPS
        e=np.array([math.sqrt(float((x[k*n:(k+1)*n]**2).mean())+1e-12) if k*n<len(x) else 0 for k in range(int(fin*FPS)+2)]);s.env=np.clip(np.convolve(e,[.25,.5,.25],"same")/(np.percentile(e[e>.01],80)+1e-9),0,1.2);s.C={}
        gy,gx=np.mgrid[0:H//4+1,0:W//4+1].astype(np.float32);s.gx,s.gy=gx*4,gy*4
    def img(s,n):
        if n not in s.C:
            p=next(q for q in s.P if q["img"]==n);b=carga(n);s.C[n]=(b,variante(b,n+"_b",p.get("boca")),variante(b,n+"_o",p.get("ojos")))
            if len(s.C)>3:s.C.pop(next(iter(s.C)))
        return s.C[n]
    def plano(s,p,t):
        b,bo,oj=s.img(p["img"]);u=(t-p["t0"])/(p["t1"]-p["t0"]);k=som(u) if p.get("suave",1) else u
        (cx0,cy0,z0),(cx1,cy1,z1)=p["cam"];cx,cy,z=cx0+(cx1-cx0)*k,cy0+(cy1-cy0)*k,z0+(z1-z0)*k
        for g in p.get("golpes",[]):
            if 0<=t-g<.5:z*=1+.05*math.exp(-(t-g)*9)*math.sin((t-g)*26+.6)
        e=(SW/W)/z;X=(s.gx-W/2)*e;Y=(s.gy-H/2)*e;mx,my=SW/2/z,H/2*e
        X+=min(max(cx*SW,mx),SW-mx);Y+=min(max(cy*SH,my),SH-my);X/=SW;Y/=SH;asp=SH/SW
        for q in p.get("mueve",[]):
            f=q["f"](t)
            if q["tipo"]=="gira":   # alrededor de (px,py); radio r en torno a (x,y)
                w=np.exp(-(((X-q["x"])/q["rx"])**2+((Y-q["y"])/q["ry"])**2)**2);a=-f*w;dx,dy=X-q["px"],(Y-q["py"])*asp;c,n=np.cos(a),np.sin(a);X,Y=q["px"]+c*dx-n*dy,q["py"]+(n*dx+c*dy)/asp
            elif q["tipo"]=="crece":   # estira hacia arriba desde y0, entre x0 y x1
                w=np.zeros_like(X)
                for x0,x1 in q["xs"]:w=np.maximum(w,np.exp(-((X-(x0+x1)/2)/((x1-x0)/2))**4))
                d=np.maximum(0,q["y0"]-Y);Y=Y+d*(1-1/(1+f*w))
            elif q["tipo"]=="lleva":   # desplaza una zona (dx,dy)
                w=np.exp(-(((X-q["x"])/q["rx"])**2+((Y-q["y"])/q["ry"])**2)**2);dx,dy=f;X=X-dx*w;Y=Y-dy*w
            elif q["tipo"]=="hincha":
                w=np.exp(-(((X-q["x"])/q["rx"])**2+((Y-q["y"])/q["ry"])**2));X=q["x"]+(X-q["x"])/(1+f*w);Y=q["y"]+(Y-q["y"])/(1+f*w)
        mX=cv2.resize((X*SW).astype(np.float32),(W+4,H+4),interpolation=cv2.INTER_LINEAR)[:H,:W];mY=cv2.resize((Y*SH).astype(np.float32),(W+4,H+4),interpolation=cv2.INTER_LINEAR)[:H,:W]
        src=b
        def mezcla(src,v,a):
            if v is None or a<=.01 or not v[1].any():return src
            m=v[1][...,0];r=np.where(m.max(1)>.01)[0];c=np.where(m.max(0)>.01)[0];y0,y1,x0,x1=r[0],r[-1]+1,c[0],c[-1]+1;o=src.copy();mm=v[1][y0:y1,x0:x1]*a;o[y0:y1,x0:x1]=(src[y0:y1,x0:x1]*(1-mm)+v[0][y0:y1,x0:x1]*mm).astype(np.uint8);return o
        if bo and any(a<=t<=c for a,c in p.get("habla",[])):
            l=s.env[int(t*FPS)];src=mezcla(src,bo,0 if l<.22 else .55 if l<.45 else 1)
        if oj:
            for q in p.get("pestaneo",[]):
                d=t-q
                if 0<=d<.2:src=mezcla(src,oj,.6 if d<.034 or d>.16 else 1)
        o=cv2.remap(src,mX,mY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        for l in p.get("luces",[]):   # farolillo que late
            i=l.get("f",lambda t:.5+.5*math.sin(t*3.1))(t)*l["g"];lx=(l["x"]*SW-min(max(cx*SW,mx),SW-mx))/e+W/2;ly=(l["y"]*SH-min(max(cy*SH,my),SH-my))/e+H/2;r=l["r"]*z*W
            g=np.exp(-(((s.gx-lx)/r)**2+((s.gy-ly)/r)**2))*i;g=cv2.resize(g,(W+4,H+4))[:H,:W,None];o=np.clip(o+g*np.array([60,150,230],np.float32),0,255).astype(np.uint8)
        return o
    def motas(s,o,t,p):
        """Motitas de luz que flotan: el aire no está quieto."""
        g=np.zeros((H//4,W//4),np.float32);r=np.random.default_rng(7)
        for _ in range(24):
            x,y,v,f=r.uniform(0,1),r.uniform(0,1),r.uniform(.008,.03),r.uniform(0,6.3);X=(x+.03*math.sin(t*.7+f))*W/4;Y=((y-v*t)%1)*H/4;cv2.circle(g,(int(X*16),int(Y*16)),int(r.uniform(.5,1.5)*16),.35+.3*math.sin(t*1.6+f),-1,cv2.LINE_AA,4)
        g=cv2.resize(cv2.GaussianBlur(g,(0,0),1.1),(W,H))[...,None];return np.clip(o+g*np.array([150,215,255],np.float32)*.8,0,255).astype(np.uint8)
    def cuadro(s,n):
        t=n/FPS;i=max(k for k,p in enumerate(s.P) if p["t0"]<=t+1e-6);p=s.P[i];o=s.plano(p,t);tr=p.get("entra")
        if tr and i and t-p["t0"]<.5:   # cortinilla redonda entre escenas
            a=s.plano(s.P[i-1],t);m=np.zeros((H,W),np.float32);cv2.circle(m,(int(tr[0]*W),int(tr[1]*H)),int(som((t-p["t0"])/.5)*2100),1,-1,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),7)[...,None];o=(a*(1-m)+o*m).astype(np.uint8)
        o=s.motas(o,t,p);return s.letras(o,t)
    def letras(s,o,t):
        im=None
        for L in s.TX:
            if L["t0"]<=t<L["t1"]:
                im=im or Image.fromarray(o[...,::-1]);L["f"](im,t)
        return o if im is None else np.asarray(im)[...,::-1]
def fuente(z,n="TitanOne-Regular"):return ImageFont.truetype(str(R/"fuentes"/f"{n}.ttf"),z)
_K={}
def letra(txt,z,col,borde,gr):
    k=(txt,z,col,borde,gr)
    if k not in _K:
        f=fuente(z);b=f.getbbox(txt,stroke_width=gr);i=Image.new("RGBA",(b[2]-b[0]+24,b[3]-b[1]+30));d=ImageDraw.Draw(i);d.text((12-b[0],20-b[1]),txt,font=f,fill=(0,0,0,70),stroke_width=gr,stroke_fill=(0,0,0,70));d.text((12-b[0],10-b[1]),txt,font=f,fill=col,stroke_width=gr,stroke_fill=borde);_K[k]=i
    return _K[k]
def pega(im,l,cx,cy,esc=1,giro=0):
    if esc<=.03:return
    q=l if esc==1 and not giro else l.resize((max(1,int(l.width*esc)),max(1,int(l.height*esc))),Image.BILINEAR).rotate(giro,Image.BICUBIC,expand=True);im.paste(q,(int(cx-q.width/2),int(cy-q.height/2)),q)
def _trozo(a):
    M,i,n0,n1=a;import planos;s=planos.peli();f=A/f"tmp_{i}.mp4"
    p=subprocess.Popen([FF,"-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","15","-threads","1","-pix_fmt","yuv420p",str(f)],stdin=subprocess.PIPE)
    for n in range(n0,n1):p.stdin.write(s.cuadro(n).tobytes())
    p.stdin.close();p.wait();return f
if __name__=="__main__":
    sys.path.insert(0,str(A));import planos;s=planos.peli()
    if sys.argv[1]=="hoja":   # fotogramas sueltos: hoja t1,t2,…
        ts=[float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else [p["t0"]+(p["t1"]-p["t0"])*.55 for p in s.P]
        q=[cv2.resize(s.cuadro(int(t*FPS)),(270,480),interpolation=cv2.INTER_AREA) for t in ts];c=7;q+=[np.zeros_like(q[0])]*(-len(q)%c);cv2.imwrite(str(A/"hoja.jpg"),np.vstack([np.hstack(q[k:k+c]) for k in range(0,len(q),c)]),[1,88])
    else:
        N=int(s.fin*FPS);k=3;c=[N*j//12 for j in range(13)]
        with Pool(k) as po:fs=po.map(_trozo,[(0,j,c[j],c[j+1]) for j in range(12)],1)
        (A/"tmp.txt").write_text("".join(f"file '{f}'\n" for f in fs));o=A/"cuento.mp4"
        subprocess.run([FF,"-y","-loglevel","error","-f","concat","-safe","0","-i",str(A/"tmp.txt"),"-i",str(A/"mezcla.wav"),"-c:v","copy","-c:a","aac","-b:a","224k","-shortest","-movflags","+faststart",str(o)],check=True);[f.unlink() for f in fs];(A/"tmp.txt").unlink();print(o)
