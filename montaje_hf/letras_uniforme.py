"""LETRAS DEL UNIFORME bien escritas (1-ene-2027): la IA deja «GUARDIA CIVIL» borroso; se tapa con la tela de alrededor y se rotula de verdad.
  python montaje_hf/letras_uniforme.py <alias> [<alias>…]   (recortes de Imagenes/Personajes; el original queda en _originales)"""
import shutil,sys
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent.parent;D=R/"Imagenes/Personajes";K=3
def pon(al,txt="GUARDIA CIVIL"):
    f=D/f"{al}.png";o=D/"_originales"/f"{al}.png"
    if not o.exists():shutil.copy(f,o)
    im=Image.open(o).convert("RGBA");a=np.asarray(im).copy();h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV)
    m=((h[...,0]>24)&(h[...,0]<48)&(h[...,1]>85)&(h[...,2]>105)&(a[...,3]>200)).astype(np.uint8);H=a.shape[0];m[int(H*.32):]=0;m[:int(H*.1)]=0
    n,_,S,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,9),np.uint8)))
    c=[S[i] for i in range(1,n) if S[i][2]>S[i][3]*1.8 and S[i][4]>60]
    if not c:raise SystemExit(f"{al}: no encuentro las letras")
    x,y,w,hh,_=max(c,key=lambda q:q[2]);q=np.zeros_like(m);q[y:y+hh,x:x+w]=m[y:y+hh,x:x+w];yy,xx=np.nonzero(q)
    p=np.polyfit(xx,yy,1);ang=np.degrees(np.arctan(p[0]));cx,cy=(xx.min()+xx.max())/2,np.polyval(p,(xx.min()+xx.max())/2);an=(xx.max()-xx.min())/np.cos(np.radians(ang))
    b=cv2.dilate(q,np.ones((5,5),np.uint8));rgb=cv2.inpaint(a[...,:3],b,4,cv2.INPAINT_TELEA);I=Image.fromarray(np.dstack([rgb,a[...,3]])).resize((im.width*K,im.height*K),Image.LANCZOS)
    t=10
    F=lambda t:ImageFont.truetype(str(R/"fuentes/Inter-Bold.ttf"),t)
    while F(t).getlength(txt)<an*K*1.04:t+=1
    L=Image.new("RGBA",(int(an*K*1.5),t*4),(214,226,70,0));ImageDraw.Draw(L).text((L.width//2,L.height//2),txt,font=F(t),fill=(214,226,70,240),anchor="mm");L=L.rotate(-ang,Image.BICUBIC,expand=True)
    I.alpha_composite(L,(int(cx*K-L.width/2),int(cy*K-L.height/2)));I.save(f);print(al,"ángulo",round(ang,1),"ancho",round(an),"letra",t);return I.crop((int((x-60)*K),int((y-60)*K),int((x+w+110)*K),int((y+hh+60)*K)))
if __name__=="__main__":
    Z=[pon(a) for a in sys.argv[1:]];W=Image.new("RGB",(700*len(Z),500),(120,120,120))
    for k,z in enumerate(Z):z.thumbnail((700,500));W.paste(z,(k*700,0),z)
    W.save(R/"cache/letras_uniforme.jpg")
