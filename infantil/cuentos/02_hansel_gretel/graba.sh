#!/bin/bash
# graba.sh [trozos]: los siete Hansel y Gretel completo -> cuento_02_h.mp4
set -e; cd /home/miguel/bot_youtube; A=infantil/cuentos/02_hansel_gretel; FIN=$(cd $A && python3 -c "import tiempos;print(tiempos.FIN)")
.venv/bin/python $A/arma.py; .venv/bin/python -c "
import sys,subprocess;sys.path.insert(0,'montaje_hf');import hf
subprocess.run(['nice','node','montaje_hf/graba_lienzo.mjs','$A','video','$FIN','$A/mudo.mp4','${1:-3}'],env=hf._env(),check=True)"
/home/miguel/animacion/bin/ffmpeg -y -loglevel error -i $A/mudo.mp4 -i $A/mezcla.wav -c:v copy -c:a aac -b:a 224k -shortest -movflags +faststart $A/cuento_02_h.mp4 && rm $A/mudo.mp4; ls -la $A/cuento_02_h.mp4
