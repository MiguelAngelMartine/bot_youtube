"""Pone los fotogramas transparentes de Blender sobre su foto. python une.py <foto.png> <carpeta> <salida.jpg|mp4> [n,n…]"""
import sys,subprocess;from pathlib import Path;from PIL import Image
foto,car,sal=sys.argv[1:4];F=sorted(Path(car).glob("a*.png"));F=[f for f in F if len(sys.argv)<5 or f.stem[1:] in [x.zfill(3) for x in sys.argv[4].split(",")]]
def uno(f):
    a=Image.open(f).convert("RGBA");b=Image.open(foto).convert("RGB").resize(a.size,Image.LANCZOS);b.paste(a,mask=a);return b
if sal.endswith(".mp4"):
    im=uno(F[0]);w,h=im.size[0]//2*2,im.size[1]//2*2
    p=subprocess.Popen(["/home/miguel/animacion/bin/ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{w}x{h}","-r","30","-i","-","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-movflags","+faststart",sal],stdin=subprocess.PIPE)
    for f in F:p.stdin.write(uno(f).crop((0,0,w,h)).tobytes())
    p.stdin.close();p.wait()
else:
    I=[uno(f) for f in F];w,h=I[0].size;c=min(4,len(I));H=Image.new("RGB",(w*c,h*-(-len(I)//c)))
    for k,i in enumerate(I):H.paste(i,(k%c*w,k//c*h))
    H.save(sal,quality=90)
