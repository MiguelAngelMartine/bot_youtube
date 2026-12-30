"""MINIATURA VERTICAL DE UN SHORT (28-dic-2026), con el estilo de las portadas: marca, 2-4 palabras, rótulo y protagonista en grande. subir.py la pone sola.
  python montaje_hf/miniatura_short.py <carpeta del día> <n>   lee shorts/short_N.json, campo «miniatura»:
  {"fondo": decorado, "encuadre": [aumento,x,y], "figura": ruta desde la raíz, "talla": 1, "fx": x, "fy": y, "lineas": [["TEXTO", tamaño, amarilla 0/1], …], "rotulo": "…", "sello": "…" o "",
   "mastil": [x, y arriba, y abajo], "objetos": [[ruta, ancho, x, y, giro], …],
   "duelo": dos cifras enfrentadas con VS (ejemplo: dia/2026-12-29-subsidio52)}   «…» en el texto solo si es literal"""
import json,sys;from pathlib import Path
R=Path(__file__).resolve().parents[1];from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter,ImageChops
F=lambda n,z:ImageFont.truetype(str(R/"fuentes"/n),z);W,H=1080,1920
def haz(carpeta,n):
    sh=R/"dia"/carpeta/"shorts";M=json.loads((sh/f"short_{n}.json").read_text(encoding="utf-8"))["miniatura"];g47=carpeta.endswith("-futbol")
    k,ox,oy=M.get("encuadre") or [1.1,50,40];b=Image.open(R/"Imagenes/Decorados"/f"{M['fondo']}.png").convert("RGB");b=b.resize((int(W*k),int(1935*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2)).crop((ox,oy,ox+W,oy+H));im=ImageEnhance.Brightness(b).enhance(M.get("brillo",.9))
    g=Image.new("L",(W,H));d=ImageDraw.Draw(g);[d.line([(0,y),(W,y)],fill=int(205*max(0,1-y/900))) for y in range(900)];im.paste((8,8,16),(0,0),g)
    def pega(t,x,y,halo):
        h=Image.new("L",(W,H));h.paste(t.getchannel("A"),(x,y))
        if halo:im.paste((255,205,60),(0,0),h.filter(ImageFilter.GaussianBlur(38)).point(lambda v:int(v*.42)))
        im.paste((0,0,0),(18,24),ImageChops.multiply(h.filter(ImageFilter.GaussianBlur(20)),Image.new("L",(W,H),150)));im.paste(t,(x,y),t)
    if M.get("mastil"):   # [x, y arriba, y abajo]
        x,y0,y1=M["mastil"];d=ImageDraw.Draw(im);[d.line([(x+i,y0),(x+i,y1)],fill=c) for i,c in enumerate(("#6d6a66","#8f8b86","#c9c5bf","#f1eee8","#f1eee8","#e2ded8","#c4c0ba","#a5a19b","#8b8781","#6f6c67","#57544f","#4c4a47"))];d.ellipse((x-7,y0-22,x+19,y0+4),fill="#d9a52c")
    for ruta,an,x,y,gi in M.get("objetos") or []:
        t=Image.open(R/ruta).convert("RGBA");t=t.resize((an,int(t.height*an/t.width)),Image.LANCZOS).rotate(gi,expand=True,resample=Image.BICUBIC);pega(t,x,y,False)
    if M.get("figura"):
        t=Image.open(R/M["figura"]).convert("RGBA");t=t.crop(t.getchannel("A").point(lambda v:255 if v>128 else 0).getbbox());z=M.get("talla",1)*1000/t.width;t=t.resize((int(t.width*z),int(t.height*z)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2));pega(t,M["fx"],M["fy"],True)
    d=ImageDraw.Draw(im);d.rectangle((0,0,W,9),fill="#c8102e");d.rectangle((0,9,W,17),fill="#ffcd17");f=F("Inter-Black.ttf",38);A,B,cb=("GRADA ","47","#9be22d") if g47 else ("EL HOY ","FORMATIVO","#ffcd17")
    w=d.textlength(A+B,f);d.text(((W-w)/2,52),A,font=f,fill="white");d.text(((W-w)/2+d.textlength(A,f),52),B,font=f,fill=cb);y=118
    if M.get("duelo"):   # 30-dic-2026 (el usuario: «más como un 4060 vs 480»): dos cifras enfrentadas, [[cifra, tamaño, amarilla, x centro, y, [líneas del rótulo], color], …] y VS en [x, y]
        for s,z,am,x,y0,rot,col in M["duelo"]:
            f=F("Bangers-Regular.ttf",z);d.text((x,y0),s,font=f,fill="#ffcd17" if am else "white",anchor="mt",stroke_width=16,stroke_fill="#0d0b18")
            f=F("Inter-Black.ttf",40);an=max(d.textlength(q,f) for q in rot)+48;y1=y0+z*.86+20;d.rounded_rectangle((x-an/2,y1,x+an/2,y1+len(rot)*50+26),12,fill=col)
            [d.text((x,y1+15+i*50),q,font=f,fill="white",anchor="mt") for i,q in enumerate(rot)]
        x,y0=M["vs"];d.ellipse((x-88,y0-88,x+88,y0+88),fill="#c8102e",outline="white",width=9);d.text((x,y0+4),"VS",font=F("Bangers-Regular.ttf",120),fill="white",anchor="mm")
    for s,z,am in M["lineas"]:
        f=F("Bangers-Regular.ttf",z)
        while d.textlength(s,f)>W-90:z-=5;f=F("Bangers-Regular.ttf",z)
        d.text(((W-d.textlength(s,f))/2,y),s,font=f,fill="#ffcd17" if am else "white",stroke_width=15,stroke_fill="#0c0a14");y+=int(z*.95)
    if M.get("rotulo"):
        z=44;f=F("Inter-Black.ttf",z)
        while d.textlength(M["rotulo"],f)>W-150:z-=1;f=F("Inter-Black.ttf",z)
        w=d.textlength(M["rotulo"],f);y+=36;d.rounded_rectangle(((W-w)/2-30,y,(W+w)/2+30,y+78),8,fill="#c8102e");d.text((W/2,y+40),M["rotulo"],font=f,fill="white",anchor="mm")
    if M.get("sello"):
        q=Image.new("RGBA",(760,250));e=ImageDraw.Draw(q);e.rounded_rectangle((8,8,752,242),18,fill="#fffaf2",outline="#d3142f",width=16);z=168;f=F("Bangers-Regular.ttf",z)
        while e.textlength(M["sello"],f)>660:z-=4;f=F("Bangers-Regular.ttf",z)
        e.text((380,128),M["sello"],font=f,fill="#d3142f",anchor="mm");q=q.rotate(8,expand=True,resample=Image.BICUBIC);s=Image.new("RGBA",q.size,(0,0,0,0));s.putalpha(q.getchannel("A").point(lambda v:v*150//255));s=s.filter(ImageFilter.GaussianBlur(14));X,Y=M.get("sello_xy") or [294,1262];im.paste(s,(X+12,Y+20),s);im.paste(q,(X,Y),q)
    o=sh/f"short_{n}_miniatura.jpg";im.save(o,quality=93);print(o.relative_to(R));return o
if __name__=="__main__":haz(sys.argv[1],sys.argv[2])
