"""OBJETOS REALISTAS (a prueba, 27-dic-2026: el usuario pide comparar objetos dibujados y realistas). Genera gratis con Gemini (Vertex) un
objeto de estudio SIN texto, lo recorta y lo guarda en Imagenes/Objetos/<alias>.png para volver a usarlo. Nunca personas reales.
  python montaje_hf/objeto.py <alias> "<descripción en inglés>" [proporción=1:1]"""
import base64,io,sys,time
from pathlib import Path
RAIZ=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(RAIZ));DIR=RAIZ/"Imagenes/Objetos"
FORMA=("Professional studio product photograph, photorealistic, natural materials with real texture, soft key light from the upper left, gentle shading, "
       "sharp focus, whole subject visible with generous margin, centred, isolated on a perfectly uniform flat {f} background with no floor line and no cast shadow. "
       "No text, no letters, no numbers, no logos, no people, no hands. Not an illustration, not a cartoon, not a 3D render look. Subject: ")
def genera(alias,desc,prop="1:1",fondo="light grey",intentos=5):
    import requests
    from PIL import Image
    sal=DIR/f"{alias}.png"
    if sal.exists():return sal
    sys.path.insert(0,str(RAIZ));import pago_google;pago_google.exige("imagen, unos 0,12 €")
    kv=dict(l.split("=",1) for l in (RAIZ/".env").read_text(encoding="utf-8").splitlines() if "=" in l and not l.startswith("#"))
    u=f"https://aiplatform.googleapis.com/v1/projects/{kv['VERTEX_PROYECTO'].strip()}/locations/global/publishers/google/models/gemini-2.5-flash-image:generateContent"
    for _ in range(intentos):
        r=requests.post(u,params={"key":kv["VERTEX_API_KEY"].strip()},timeout=240,json={"contents":[{"role":"user","parts":[{"text":FORMA.format(f=fondo)+desc}]}],"generationConfig":{"responseModalities":["IMAGE","TEXT"],"imageConfig":{"aspectRatio":prop}}})
        if not r.ok:print(alias,"HTTP",r.status_code,flush=True);time.sleep(65);continue
        for c in r.json().get("candidates",[]):
            for q in c.get("content",{}).get("parts",[]):
                if "inlineData" in q:
                    from rembg import new_session,remove
                    im=Image.open(io.BytesIO(base64.b64decode(q["inlineData"]["data"]))).convert("RGB");DIR.mkdir(exist_ok=True)
                    (DIR/"_originales").mkdir(exist_ok=True);im.save(DIR/"_originales"/f"{alias}.png")
                    o=remove(im,session=new_session("isnet-general-use"));o=o.crop(o.getchannel("A").point(lambda v:255 if v>60 else 0).getbbox());o.save(sal);print(alias,o.size,flush=True);return sal
    return None
if __name__=="__main__":genera(*sys.argv[1:4])
