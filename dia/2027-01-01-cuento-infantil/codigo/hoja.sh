cd /home/miguel/bot_youtube; rm -f dia/2027-01-01-cuento-infantil/codigo/hoja/*.jpg
.venv/bin/python - "$1" <<'P'
import sys,subprocess;sys.path.insert(0,'montaje_hf');import hf
from PIL import Image;from pathlib import Path
D=Path('dia/2027-01-01-cuento-infantil/codigo');r=subprocess.run(['node','montaje_hf/graba_lienzo.mjs',str(D),'hoja',sys.argv[1]],env=hf._env(),capture_output=True,text=True,timeout=90);print(r.stderr[:500])
F=sorted((D/'hoja').glob('*.jpg'));H=Image.new('RGB',(486*4,864*((len(F)+3)//4)))
for i,f in enumerate(F):H.paste(Image.open(f).resize((486,864)),(i%4*486,i//4*864))
H.save('/tmp/claude-1000/s/494504383427/scratchpad/p.jpg')
P
