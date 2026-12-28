"""Miniatura vertical del Short de Trump, con el estilo de las portadas de siempre: marca, frase literal, nombre y protagonista en grande."""
import sys;from pathlib import Path
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/"montaje_hf"))
import numpy as np;from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter,ImageChops;import integra as IN
F=lambda n,z:ImageFont.truetype(str(R/"fuentes"/n),z);W,H=1080,1920
b=Image.open(R/"Imagenes/Decorados/u_ley_2.png").convert("RGB");k=1.22;b=b.resize((int(W*k),int(1935*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
b=b.crop((60,20,60+W,20+H));im=ImageEnhance.Brightness(b).enhance(.86)
g=Image.new("L",(W,H));d=ImageDraw.Draw(g);[d.line([(0,y),(W,y)],fill=int(205*max(0,1-y/900))) for y in range(900)];im.paste((8,8,16),(0,0),g)
t=Image.open(R/"Imagenes/Políticos/IA/DonaldTrump.png").convert("RGBA");t=t.crop(t.getchannel("A").point(lambda v:255 if v>128 else 0).getbbox());z=2050/t.height*1.18;t=t.resize((int(t.width*z),int(t.height*z)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
c=Image.new("RGBA",(t.width+300,1700));c.paste(t,(150,150));t=c;x,y=-215,560
a=t.getchannel("A");h=Image.new("L",(W,H));h.paste(a,(x,y));im.paste((255,205,60),(0,0),h.filter(ImageFilter.GaussianBlur(38)).point(lambda v:int(v*.42)));im.paste((0,0,0),(18,24),ImageChops.multiply(h.filter(ImageFilter.GaussianBlur(20)),Image.new("L",(W,H),150)))
im.paste(t,(x,y),t);d=ImageDraw.Draw(im)
d.rectangle((0,0,W,9),fill="#c8102e");d.rectangle((0,9,W,17),fill="#ffcd17")
f=F("Inter-Black.ttf",38);A,B="EL HOY ","FORMATIVO";w=d.textlength(A+B,f);d.text(((W-w)/2,52),A,font=f,fill="white");d.text(((W-w)/2+d.textlength(A,f),52),B,font=f,fill="#ffcd17")
def lin(y,p,z):
    f=F("Bangers-Regular.ttf",z);w=sum(d.textlength(s,f) for s,_ in p);x=(W-w)/2
    for s,c in p:d.text((x,y),s,font=f,fill=c,stroke_width=15,stroke_fill="#0c0a14");x+=d.textlength(s,f)
lin(118,[("«LO VOY A",'white')],225);lin(330,[("FIRMAR»","#ffcd17")],270)
f=F("Inter-Black.ttf",44);s="TRUMP, EN NOCHEBUENA";w=d.textlength(s,f);d.rounded_rectangle((W-w-96,622,W-36,700),8,fill="#c8102e");d.text((W-w-66,634),s,font=f,fill="white")
q=Image.new("RGBA",(760,250));e=ImageDraw.Draw(q);e.rounded_rectangle((8,8,752,242),18,fill="#fffaf2",outline="#d3142f",width=16);e.text((380,128),"SIN FIRMAR",font=F("Bangers-Regular.ttf",168),fill="#d3142f",anchor="mm");q=q.rotate(8,expand=True,resample=Image.BICUBIC);sh=Image.new("RGBA",q.size,(0,0,0,0));sh.putalpha(q.getchannel("A").point(lambda v:v*150//255));sh=sh.filter(ImageFilter.GaussianBlur(14));im.paste(sh,(306,1282),sh);im.paste(q,(294,1262),q)
im.save(Path(__file__).with_name("short_1_miniatura.jpg"),quality=93);p=im.resize((540,960));m=Image.new("RGB",(740,960),"#222");m.paste(p,(0,0));m.paste(im.resize((180,320)),(550,20));m.save("/tmp/claude-1000/-home-miguel-bot-youtube/db00d4de-f0fa-429f-9b5b-20fff40ce85c/scratchpad/mini.jpg",quality=92)
