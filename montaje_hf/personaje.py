"""PERSONAJES RECORTADOS de la noticia interpretada (1-ene-2027, NORMAS §6): inventados, de cuerpo entero y sin fondo, como el presentador.
  python montaje_hf/personaje.py <alias> "<quién es y qué hace, en inglés>" [alias de su retrato, para repetir a la misma persona] [uniforme: con sus letras y su bandera]
Guarda el original en Imagenes/Decorados/<alias>.png y el recorte en Imagenes/Personajes/<alias>.png"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent));import decorado
R=decorado.RAIZ;REC=R/"Imagenes/Personajes"
ESTUDIO=("Full-body studio shot of ONE single character, standing, whole body visible from above the head to below the shoes with margin on every side, hands fully visible, facing the camera, on a plain seamless flat light-grey "
         "studio backdrop with nothing else, soft even studio light with a slight key from the left, no cast shadow on the backdrop. ")
CERCA=("Waist-up medium studio shot of ONE single character, from just above the head to the waist, face large and perfectly sharp, hands fully visible inside the frame with margin on both sides, facing the camera, on a plain seamless flat light-grey studio backdrop with nothing else, soft even light with a slight key from the left. ")
def crea(alias,desc,ref="",uniforme=""):   # alias acabado en _c: de cintura para arriba, para los primeros planos
    if uniforme:decorado.FORMA_P=decorado.FORMA_P.replace("Absolutely no text, letters, numbers, logos, flags or coats of arms; any paper or cheque is blank. ","The only lettering and emblems allowed are those of the uniform described, spelled and drawn correctly. ")
    from PIL import Image
    from rembg import new_session,remove
    o=decorado.genera(alias,(CERCA if alias.endswith("_c") else ESTUDIO)+desc,personaje=ref);REC.mkdir(exist_ok=True);s=REC/f"{alias}.png"
    if not o:raise SystemExit(f"{alias}: Gemini no lo ha dado")
    if not s.exists():
        im=remove(Image.open(o).convert("RGB"),session=new_session("isnet-general-use"));im.crop(im.getchannel("A").point(lambda v:255*(v>40)).getbbox()).save(s)
    print(s);return s
if __name__=="__main__":crea(*sys.argv[1:5])
