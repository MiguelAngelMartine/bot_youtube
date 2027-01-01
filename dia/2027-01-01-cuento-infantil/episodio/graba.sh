#!/bin/bash
# Episodio 1: graba solo lo nuevo (encendido y apagado) y lo une al cuento ya grabado. Cortes en fotogramas clave del original.
set -e; cd /home/miguel/bot_youtube; E=dia/2027-01-01-cuento-infantil/episodio; O=dia/2027-01-01-cuento-infantil/largo/farolina_largo.mp4; FF=/home/miguel/animacion/bin/ffmpeg; T=$E/trozos; mkdir -p $T
g(){ .venv/bin/python -c "
import sys,subprocess;sys.path.insert(0,'montaje_hf');import hf
subprocess.run(['node','montaje_hf/graba_lienzo.mjs',*sys.argv[1:]],env=hf._env(),check=True)" "$@"; }
g $E video 19.566667 $T/b.mp4 3 7.3
g $E video 160.2 $T/d.mp4 3 154.666667
$FF -y -loglevel error -i $O -an -c copy -f segment -segment_times 7.29,14.36,149.46 -reset_timestamps 1 $T/o%d.mp4
printf "file 'o0.mp4'\nfile 'b.mp4'\nfile 'o2.mp4'\nfile 'd.mp4'\n" > $T/l.txt
$FF -y -loglevel error -f concat -safe 0 -i $T/l.txt -i $E/mezcla.wav -c:v copy -c:a aac -b:a 224k -shortest -movflags +faststart $E/episodio_1.mp4
for f in $T/*.mp4 $E/episodio_1.mp4; do echo $f $(/home/miguel/animacion/bin/ffprobe -v error -select_streams v -show_entries stream=nb_frames,duration -of csv=p=0 $f); done
