import sys,subprocess,os
from pathlib import Path
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'montaje_hf'));import hf
from PIL import Image
D=Path(__file__).parent;H=Path(sys.argv[2]);T=sys.argv[1].split(',');n=int(sys.argv[3]) if len(sys.argv)>3 else 4;W=int(1944/n)
r=subprocess.run(['node',str(R/'montaje_hf/graba_lienzo.mjs'),str(D),'hoja',sys.argv[1]],env=hf._env(),capture_output=True,text=True,timeout=100);print(r.stderr[:600])
F=[D/'hoja'/f'{float(t):.2f}'.__add__('.jpg') if float(t)>=10 else D/'hoja'/f'{float(t):05.2f}.jpg' for t in T];h=W*16//9;I=Image.new('RGB',(W*n,h*((len(F)+n-1)//n)))
for i,f in enumerate(F):I.paste(Image.open(f).resize((W,h)),(i%n*W,i//n*h))
I.save(H)
