"""Hojas de 4 fotogramas por segundo del cuento entero, antes de grabar (1 min). previa.py <carpeta del cuento> <carpeta de salida> <segundos>"""
import sys,subprocess,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor as E
sys.path.insert(0,'/home/miguel/bot_youtube/montaje_hf');import hf
from PIL import Image,ImageDraw
R=Path('/home/miguel/bot_youtube');A=Path(sys.argv[1]).resolve();D=Path(sys.argv[2]);D.mkdir(exist_ok=True)
T=[f'{i/4:.2f}' for i in range(int(float(sys.argv[3])*4))]
def g(k):return subprocess.run(['node',str(R/'montaje_hf/graba_lienzo.mjs'),str(A),'hoja',','.join(T[k::4])],env=hf._env(),capture_output=True,text=True,timeout=400).stderr[:300]
print([*E(4).map(g,range(4))])
def h(j):
    I=Image.new('RGB',(5*400,8*225))
    for i,t in enumerate(T[j*40:(j+1)*40]):
        m=Image.open(A/'hoja'/f'{float(t):05.2f}.jpg').resize((400,225));ImageDraw.Draw(m).text((6,4),t,fill='red');I.paste(m,(i%5*400,i//5*225))
    I.save(D/f'hoja_{j:02d}_{j*10:03d}s.jpg',quality=88)
[*E(4).map(h,range((len(T)+39)//40))]
