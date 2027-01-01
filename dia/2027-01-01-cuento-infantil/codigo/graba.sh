cd /home/miguel/bot_youtube; D=dia/2027-01-01-cuento-infantil/codigo
.venv/bin/python -c "
import sys,subprocess;sys.path.insert(0,'montaje_hf');import hf
subprocess.run(['node','montaje_hf/graba_lienzo.mjs','$D','video','56.6','$D/mudo.mp4','3'],env=hf._env(),check=True)"
/home/miguel/animacion/bin/ffmpeg -y -loglevel error -i $D/mudo.mp4 -i $D/mezcla.wav -c:v copy -c:a aac -b:a 224k -shortest -movflags +faststart $D/farolina_completo.mp4 && rm $D/mudo.mp4; ls -la $D/farolina_completo.mp4
