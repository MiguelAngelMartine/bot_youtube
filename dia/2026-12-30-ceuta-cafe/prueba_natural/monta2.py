import cv2,numpy as np,json,re,math,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
R='/home/miguel/bot_youtube/';FF='/home/miguel/animacion/bin/ffmpeg';W,H,N=1080,1920,30;DUR=17.0
f=lambda n,z:ImageFont.truetype(R+'fuentes/'+n,z);D=R+'Imagenes/Decorados/'
PAL=[json.loads(x) for x in re.findall(r'\["[^"]+", [\d.]+, [\d.]+, [\d.]+\]',open(R+'dia/2026-12-30-ceuta-cafe/shorts/hf_1/datos.js').read())]
# plano: inicio, fuente, centro x,y (0-1), zoom inicio, zoom fin, temblor, etiqueta
def titular():
    im=Image.new('RGB',(1500,1100),'#f4f2ec');d=ImageDraw.Draw(im);d.rectangle((0,0,1500,14),fill='#1f3f77')
    d.text((80,60),'El Faro de Ceuta',font=f('Inter-Bold.ttf',46),fill='#1f3f77');d.text((80,128),'17 de noviembre de 2026',font=f('Inter-SemiBold.ttf',34),fill='#777')
    y=230
    for l in ['Quejas por el endurecimiento','de medidas para cruzar de','Marruecos a Ceuta con visado']:d.text((80,y),l,font=f('Inter-Bold.ttf',88),fill='#1a1a1a');y+=122
    return im
S=[(0,D+'r_patada.png',.45,.55,1.0,1.06,1.0,'Recreación'),(1.06,D+'r_m_queja.png',.5,.5,1.0,1.07,1.1,'Recreación'),(3.25,'ees_g.jpg',.15,.62,1.0,1.05,.8,'Control de pasaportes, Santander'),
 (4.71,D+'r_m_queja.png',.62,.52,1.35,1.42,.9,'Recreación'),(6.75,'CeutaBorderFencejpg.jpg',.5,.62,1.0,1.09,1.0,'Valla de Ceuta'),(8.41,D+'r_patada.png',.42,.60,1.45,1.5,2.2,'Recreación'),(9.96,'TIT',0,0,1,1,.35,''),(11.47,D+'r_m_front.png',.5,.38,1.18,1.08,1.2,'Recreación'),
 (13.49,'fb',0,0,1,1,0,''),(14.69,D+'r_seguro.png',.5,.5,1.0,1.05,1.0,'Recreación'),(15.65,'fh',0,0,1,1,0,'')]
IM={}
def carga(s):
    if s in IM:return IM[s]
    if s=='TIT':a=np.asarray(titular())[...,::-1].copy()
    else:a=cv2.imread(s)
    IM[s]=a;return a
def vibra(t,a):  # pulso de mano: suma de ondas lentas
    return a*(5*math.sin(2.1*t+.4)+3*math.sin(5.3*t+1.7)+1.2*math.sin(11*t)),a*(4*math.sin(1.7*t+2)+3*math.sin(4.6*t+.3)+1.2*math.sin(12.3*t+1)),a*(.18*math.sin(1.3*t)+.08*math.sin(4.1*t))
def toma(img,cx,cy,k,t,a):
    h,w=img.shape[:2];b=max(W/w,H/h)*1.03*k;dx,dy,g=vibra(t,a);mw,mh=W/2/b,H/2/b;m=14/b
    X=min(max(cx*w,mw+m),w-mw-m);Y=min(max(cy*h,mh+m),h-mh-m)
    M=cv2.getRotationMatrix2D((X,Y),g,b);M[0,2]+=W/2-X+dx;M[1,2]+=H/2-Y+dy
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_AREA if b<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
GR=[];g=[]
for p in PAL:
    g.append(p)
    if p[0][-1] in '.?,' or len(' '.join(x[0] for x in g))>=15:GR.append(g);g=[]
LI=[('Unos 1.000 euros',13.73),('Seguro médico',14.79),('Un sitio donde dormir',15.77)]
def sub(d,t):
    G=next((x for i,x in enumerate(GR) if x[0][1]<=t<(GR[i+1][0][1] if i+1<len(GR) else 99)),None)
    if not G:return
    F=f('Inter-Black.ttf',60);sp=17;ws=[d.textlength(p[0],font=F) for p in G];x=(W-sum(ws)-sp*(len(G)-1))/2;y=1330
    for p,w in zip(G,ws):
        on=p[1]<=t<p[3];d.text((x,y),p[0],font=F,fill='#ffd23c' if on else 'white',stroke_width=6,stroke_fill=(12,12,16));x+=w+sp
def cuadro(i):
    cv2.setNumThreads(1);t=i/N;k=max(j for j,s in enumerate(S) if s[0]<=t+1e-6);s=S[k];fin=S[k+1][0] if k+1<len(S) else DUR;u=(t-s[0])/(fin-s[0])
    if s[1]=='fb' or s[1]=='fh':L=sorted(os.listdir(s[1]));a=cv2.imread(f"{s[1]}/{L[min(int((t-s[0])*N),len(L)-1)]}")
    elif s[1]=='TIT':
        z=carga('aduana.jpg');a=(toma(z,.33,.42,1.0,t,.35)*.42).astype(np.uint8);im=titular();q=Image.new('RGBA',im.size,(0,0,0,0));e=ImageDraw.Draw(q)
        v=min(1,max(0,(t-10.75)/.45));w=e.textlength('Marruecos a Ceuta con visado',font=f('Inter-Bold.ttf',88));w0=e.textlength('Marruecos a Ceuta ',font=f('Inter-Bold.ttf',88))
        if v>0:e.rectangle((80+w0-8,230+244+6,80+w0+(w-w0)*v+8,230+244+112),fill=(255,214,40,255))
        im=np.asarray(im).astype(np.float32);qa=np.asarray(q).astype(np.float32);al=qa[...,3:]/255;im=(im*(1-al)+im*qa[...,:3]/255*al).astype(np.uint8)[...,::-1].copy()   # rotulador: multiplica, como la tinta
        im=im[:720];ent=min(1,(t-9.96)/.25);ent=1-(1-ent)**3;b=.66*(1+.03*u);dx,dy,gi=vibra(t,.5);M=cv2.getRotationMatrix2D((750,360),1.6+gi,b);M[0,2]+=540-750+dx;M[1,2]+=720-360+dy+(1-ent)*900
        c=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpAffine(np.full(im.shape[:2],255,np.uint8),M,(W,H));so=cv2.GaussianBlur(m,(0,0),22)[...,None]/255*.45;a=(a*(1-so)).astype(np.uint8);m=m[...,None]/255.;a=(a*(1-m)+c*m).astype(np.uint8)
    else:
        e=s[4]+(s[5]-s[4])*u;am=s[6]
        if abs(s[0]-8.41)<.01:am=.8+4*math.exp(-6*abs(t-8.65)) if t>=8.65 else .8;e=1.0 if t<8.65 else 1.45+.03*u
        if s[0]==0:am=1+4*math.exp(-6*t);e=1.0+.10*math.exp(-9*t)+.05*u
        a=toma(carga(s[1]),s[2],s[3],e,t,am)
    im=Image.fromarray(a[...,::-1]).convert('RGB');ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
    if s[7]:
        F=f('Inter-SemiBold.ttf',34);w=d.textlength(s[7],font=F);d.rounded_rectangle((48,150,48+w+36,206),8,fill=(0,0,0,130));d.text((66,158),s[7],font=F,fill=(255,255,255,235))
    if t<1.06:
        F=f('Bangers-Regular.ttf',250);d.text((W/2,330),'TE INVADEN',font=F,fill='#ffd23c',anchor='mt',stroke_width=14,stroke_fill=(12,10,20))
    n=[x for x in LI if x[1]<=t]
    if t>=13.49 and n:
        F=f('Inter-Bold.ttf',58);d.rounded_rectangle((48,230,830,230+40+len(n)*92),16,fill=(10,12,18,185))
        for j,(x,_) in enumerate(n):d.text((84,254+j*92),x,font=F,fill='white')
    sub(d,t);im.paste(ov,(0,0),ov);cv2.imwrite(f'out/{i:04d}.jpg',np.asarray(im)[...,::-1],[1,95])
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    fr=[int(float(x)*N) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else range(int(DUR*N))
    with Pool(4) as p:p.map(cuadro,fr,chunksize=8 if len(sys.argv)<2 else 1)
