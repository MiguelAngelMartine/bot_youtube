"""guarda.py <vídeo.mp4> "<Título>" [español|inglés]
Guarda un vídeo terminado en su carpeta con el número de orden que le toca («01 - Título.mp4»).
Si ese título ya está, lo sustituye y conserva su número."""
import os,re,shutil,sys
from pathlib import Path
v,tit=Path(sys.argv[1]),re.sub(r'[/\\:*?"<>|¿]','',sys.argv[2]).strip();idi=sys.argv[3] if len(sys.argv)>3 else "español"
assert idi in("español","inglés"),"el idioma es español o inglés";assert v.is_file() and tit
d=Path(__file__).parent/idi;hay={m[2]:int(m[1]) for f in d.glob("*.mp4") if (m:=re.fullmatch(r"(\d+) - (.+)\.mp4",f.name))}
n=hay.get(tit) or max(hay.values(),default=0)+1;f=d/f"{n:02d} - {tit}.mp4";t=f.with_suffix(".copiando")
shutil.copyfile(v,t);assert t.stat().st_size==v.stat().st_size;os.replace(t,f);print(f)
