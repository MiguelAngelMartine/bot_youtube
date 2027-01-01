"""Monta la página de un trabajo: base.js + nico.js (y los demás personajes) + sus escenas. python pagina.py <carpeta con escenas.js>"""
import json,shutil,sys
from pathlib import Path
E=Path(__file__).parent;PERS=["nico.js","ritual.js"]
def monta(d,datos=None,extra=()):   # extra: personajes y piezas de un solo cuento, p. ej. ["cerditos.js"]
    d=Path(d);x=datos or {};s=(E/"base.js").read_text().replace("//@@EMO",(E/"emociones.js").read_text());i=s.index("const zarpas=")
    (d/"dibujo.js").write_text(s[:i]+"".join((E/p).read_text() for p in [*PERS,*extra])+(d/"escenas.js").read_text()+"\n"+s[i:]);shutil.copy(E/"TitanOne-Regular.ttf",d)
    (d/"index.html").write_text("<!doctype html><meta charset=utf-8><style>@font-face{font-family:Titan;src:url(TitanOne-Regular.ttf)}body{margin:0}</style><canvas id=c width=1920 height=1080></canvas><script>const "+",".join(f"{k}={json.dumps(x.get(k,[]),ensure_ascii=False)}" for k in("PAL","LN","PW","SUB"))+"</script><script src=dibujo.js></script>")
if __name__=="__main__":monta(sys.argv[1])
