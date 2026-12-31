"""HOJA DE ESCENAS ANTES DE MONTAR (31-dic-2026, NORMAS §6): todas las escenas de un Short en una imagen, con la frase que suena.
  python montaje_hf/hoja_escenas.py <fecha> <n>         hace shorts/hf_N/escenas.jpg
  python montaje_hf/hoja_escenas.py <fecha> <n> manda   la hace y la envía por Telegram
  python montaje_hf/hoja_escenas.py <fecha> <n> ok      apunta el OK del usuario (sin él, hf.py genera no monta)
hf_N/escenas.json: [{"dice": "primeras palabras tal cual de la voz", "imagen": "alias de Imagenes/Decorados o ruta", "pasa": "qué se ve"}]"""
import hashlib,json,math,re,sys,textwrap
from pathlib import Path
RAIZ=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(RAIZ))
from PIL import Image,ImageDraw,ImageFont
W,H,TX,C=380,676,190,4
_n=lambda s:re.sub(r"[^a-z0-9áéíóúüñ]+"," ",s.lower()).strip()
def ruta(x):
    for p in (RAIZ/"Imagenes/Decorados"/f"{x}.png",RAIZ/x,Path(x)):
        if p.is_file():return p
    raise SystemExit(f"no existe la imagen «{x}»")
def hoja(w,S):
    D=json.loads((w/"escenas.json").read_text(encoding="utf-8"));voz=_n(S["voz"]);pos=0
    F=lambda t,b="Bold":ImageFont.truetype(str(RAIZ/"fuentes"/f"Inter-{b}.ttf"),t)
    O=Image.new("RGB",(C*(W+20)+20,math.ceil(len(D)/C)*(H+TX+20)+20),"#101C34");d=ImageDraw.Draw(O)
    for i,e in enumerate(D):
        p=voz.find(_n(e["dice"]),pos)
        if p<0:raise SystemExit(f"escena {i+1}: la voz no dice «{e['dice']}» (o no en ese orden)")
        pos=p+1;im=Image.open(ruta(e["imagen"])).convert("RGB");k=max(W/im.width,H/im.height);im=im.resize((math.ceil(im.width*k),math.ceil(im.height*k)));a=(im.width-W)//2;b=(im.height-H)//2
        x,y=20+(i%C)*(W+20),20+(i//C)*(H+TX+20);O.paste(im.crop((a,b,a+W,b+H)),(x,y));d.ellipse((x+10,y+10,x+80,y+80),fill="#FACC15");d.text((x+45,y+45),str(i+1),font=F(40,"Black"),fill="#101C34",anchor="mm")
        z=y+H+12
        for q in textwrap.wrap(f"«{e['dice']}…»",26)[:3]:d.text((x,z),q,font=F(28),fill="#FACC15");z+=36
        for q in textwrap.wrap(e.get("pasa",""),30)[:4]:d.text((x,z),q,font=F(24,"SemiBold"),fill="white");z+=31
    O.save(w/"escenas.jpg",quality=88);return w/"escenas.jpg",len(D)
if __name__=="__main__":
    f,n=sys.argv[1:3];o=sys.argv[3] if len(sys.argv)>3 else "";sh=RAIZ/"dia"/f/"shorts";w=sh/f"hf_{n}"
    if o=="ok":
        if not (w/"escenas.enviada").exists():raise SystemExit("la hoja no se ha enviado: primero «manda»")
        if hashlib.md5((w/"escenas.jpg").read_bytes()).hexdigest()!=(w/"escenas.enviada").read_text():raise SystemExit("la hoja ha cambiado desde que se envió: mándala otra vez")
        (w/"escenas.ok").write_text("ok del usuario");print("apuntado");sys.exit()
    S=json.loads((sh/f"short_{n}.json").read_text(encoding="utf-8"));j,k=hoja(w,S);(w/"escenas.ok").unlink(missing_ok=True);print(j,k,"escenas")
    if o=="manda":
        import notifica
        notifica.manda_foto(f,j,f"HOJA DE ESCENAS ({k}): {S.get('titulo','')[:80]}. Aún no está montado: dime qué cambias o dame el OK.");(w/"escenas.enviada").write_text(hashlib.md5(j.read_bytes()).hexdigest());print("enviada")
