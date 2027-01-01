#!/bin/bash
# graba.sh [trozos]: episodio 1 completo -> episodio_1.mp4
set -e; cd /home/miguel/bot_youtube; A=infantil/cuentos/05_farolina_lobo
.venv/bin/python -c "
import sys,subprocess;sys.path.insert(0,'montaje_hf');import hf
subprocess.run(['nice','node','montaje_hf/graba_lienzo.mjs','$A','video','179.63','$A/mudo.mp4','${1:-3}'],env=hf._env(),check=True)"
/home/miguel/animacion/bin/ffmpeg -y -loglevel error -i $A/mudo.mp4 -i $A/mezcla.wav -c:v copy -c:a aac -b:a 224k -shortest -movflags +faststart $A/episodio_1_h.mp4 && rm $A/mudo.mp4; ls -la $A/episodio_1_h.mp4
