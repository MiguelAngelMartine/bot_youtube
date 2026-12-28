"""Monta cada fondo como saldría en el Short: título en la caja, presentador (con la luz del fondo) en la mesa."""
import sys;from pathlib import Path
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/"montaje_hf"),str(Path(__file__).parent)]
import numpy as np,cv2;from PIL import Image,ImageDraw,ImageFont;import integra as IN;from genera import E
O=Path(__file__).parent;B=lambda z:ImageFont.truetype(str(R/"fuentes/Bangers-Regular.ttf"),z)
def T(i,t,y,z,c="#ffcd17"):ImageDraw.Draw(i).text((540,y),t,font=B(z),fill=c,anchor="mt",stroke_width=max(6,z//14),stroke_fill="#15121f")
P=Image.open(R/"Imagenes/Presentador/Presentador2_brazos_cruzados.png").convert("RGBA");P=P.crop(P.getchannel("A").getbbox())
det=cv2.FaceDetectorYN.create(str(R/"cache/modelos/face_detection_yunet_2023mar.onnx"),"",P.size,.6);g=Image.new("RGB",P.size,(128,)*3);g.paste(P,mask=P.getchannel("A"));f=max(det.detect(np.asarray(g)[...,::-1].copy())[1],key=lambda q:q[3])
z=300/f[3];P=P.resize((int(P.width*z),int(P.height*z)),Image.LANCZOS);cx,cy=(f[0]+f[2]/2)*z,(f[1]+f[3]/2)*z;H=[]
for n,(nom,_) in enumerate(E,1):
    par=[]
    for k in("tomates","mesa"):
        i=Image.open(R/f"Imagenes/Decorados/estilo_{k}_{n}.png").convert("RGB").resize((1080,1935),Image.LANCZOS).crop((0,7,1080,1927))
        if k=="tomates":T(i,"SE LOS QUEDA",190,190)
        else:
            c=Image.new("RGBA",(P.width+300,1500));c.paste(P,(150,150));b=np.asarray(i.resize((1600,2600))).astype(np.float32)/255
            q=Image.fromarray((np.clip(IN.integra(np.asarray(c).astype(np.float32)/255,b,cx+150,cy+150,True,1,None),0,1)*255).astype(np.uint8));i.paste(q,(int(540-cx-150),int(800-cy-150)),q)
        par.append(i)
    h=Image.new("RGB",(2160,2060),"#15121f");h.paste(par[0],(0,140));h.paste(par[1],(1080,140));ImageDraw.Draw(h).text((1080,70),f"{n}. {nom.upper()}",font=B(100),fill="white",anchor="mm");h=h.resize((1080,1030),Image.LANCZOS);h.save(O/f"estilo_{n}.jpg",quality=90);H.append(h)
s=Image.new("RGB",(2160,2060))
for a in range(2):
    s=Image.new("RGB",(2160,2060));[s.paste(h,((j%2)*1080,(j//2)*1030)) for j,h in enumerate(H[a*4:a*4+4])];s.resize((1620,1545)).save(O/f"hoja_{a+1}.jpg",quality=88)
