"""DECORADOS PROPIOS (a prueba, versión D del 27-dic-2026): una foto vertical pensada para UN plano, con su hueco para la persona y el texto, una sola luz
y, si hace falta, el objeto ya dentro. DE PAGO con Gemini en Vertex (unos 0,12 € por imagen): solo con permiso del usuario, ver pago_google.py. Sitios genéricos, sin personas ni textos. Se guarda en Imagenes/Decorados/<alias>.png
  python montaje_hf/decorado.py <alias> "<escena en inglés>" [alias de base]
PERSONAJES INVENTADOS (30-dic-2026, NORMAS §6): para que la noticia se entienda, con la MISMA cara en todas las escenas
  python montaje_hf/decorado.py <alias> "<escena en inglés>" --personaje [alias de su retrato, para repetir a la misma persona; dos retratos, con coma: a,b]"""
import base64,io,sys,time
from pathlib import Path
RAIZ=Path(__file__).resolve().parent.parent;DIR=RAIZ/"Imagenes/Decorados"
FORMA=("Vertical 9:16 cinematic editorial PHOTOGRAPH, photorealistic, shot on a full-frame camera with a 35mm lens at eye level, everything in crisp focus from front to back, natural materials, "
       "one single coherent light source, rich but believable colours. Absolutely no people, no faces, no text, no letters, no numbers, no logos, no flags, no coats of arms. Not an illustration, not a 3D render. Scene: ")
FORMA_P=("Vertical 9:16 cinematic editorial PHOTOGRAPH, photorealistic, full-frame camera, 35mm lens, crisp focus, natural skin and materials, one coherent light source, rich believable colours. "
         "The person is a completely FICTIONAL invented character who must not resemble any real politician, celebrity or public figure. Nobody else in frame unless described. "
         "Absolutely no text, letters, numbers, logos, flags or coats of arms; any paper or cheque is blank. Not an illustration. Scene: ")
MODELOS=("gemini-3-pro-image","gemini-2.5-flash-image")
def genera(alias,desc,base=None,intentos=6,personaje=None):
    """base: alias de otro decorado que se retoca (la misma sala con la puerta abierta, por ejemplo). personaje: "" (se inventa) o el alias de su retrato (misma cara y ropa)"""
    import requests
    from PIL import Image
    sal=DIR/f"{alias}.png"
    if sal.exists():return sal
    sys.path.insert(0,str(RAIZ));import pago_google;pago_google.exige("imagen, unos 0,12 €")
    kv=dict(l.split("=",1) for l in (RAIZ/".env").read_text(encoding="utf-8").splitlines() if "=" in l and not l.startswith("#"))
    M=list(MODELOS)
    ref=base or personaje;pide=("Edit this photograph. Keep the room, camera, framing and light exactly the same. Change only this: " if base else FORMA)+desc
    if personaje is not None:pide=("Each attached photo is the reference of one character: keep exactly the same face, age, hair and clothes, but make a completely NEW photograph. " if personaje else "")+FORMA_P+desc
    for _ in range(intentos):
        m=M[0];ic={"aspectRatio":"9:16"}
        if "3-pro" in m:ic["imageSize"]="2K"
        r=requests.post(f"https://aiplatform.googleapis.com/v1/projects/{kv['VERTEX_PROYECTO'].strip()}/locations/global/publishers/google/models/{m}:generateContent",params={"key":kv["VERTEX_API_KEY"].strip()},timeout=300,
          json={"contents":[{"role":"user","parts":([{"inlineData":{"mimeType":"image/png","data":base64.b64encode((DIR/f"{q}.png").read_bytes()).decode()}} for q in ref.split(",")] if ref else [])+[{"text":pide}]}],"generationConfig":{"responseModalities":["IMAGE","TEXT"],"imageConfig":ic}})
        if r.status_code in(400,403,404) and len(M)>1:print(alias,m,"no disponible",r.status_code,flush=True);M.pop(0);continue
        if not r.ok:print(alias,m,"HTTP",r.status_code,flush=True);time.sleep(60);continue
        for c in r.json().get("candidates",[]):
            for q in c.get("content",{}).get("parts",[]):
                if "inlineData" in q:DIR.mkdir(exist_ok=True);im=Image.open(io.BytesIO(base64.b64decode(q["inlineData"]["data"]))).convert("RGB");im.save(sal);print(alias,m,im.size,flush=True);return sal
if __name__=="__main__":
    if "--personaje" in sys.argv:genera(*sys.argv[1:3],personaje=(sys.argv[4:] or [""])[0])
    else:genera(*sys.argv[1:4])
