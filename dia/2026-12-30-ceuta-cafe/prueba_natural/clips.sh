#!/bin/bash
# Animaciones gratis de Ceuta: se intentan cuando se renueva el cupo diario; las que faltan, cada hora (4 intentos). clips.sh [HH:MM]
cd /home/miguel/bot_youtube; T=dia/2026-12-30-ceuta-cafe/prueba_natural; D=Imagenes/Decorados; O=dia/2026-12-30-ceuta-cafe/shorts/hf_1/clips; mkdir -p $O; P=.venv/bin/python
[ -n "$1" ] && s=$(( $(date -d "$1" +%s) - $(date +%s) )) && [ $s -gt 0 ] && sleep $s
for k in 1 2 3 4; do
 [ -f $O/patada.mp4 ] || timeout 110 $P $T/anima_dos_fotos.py r3gm/wan2-2-fp8da-aoti-preview $D/f_patada1.png $O/patada.mp4 2 "Handheld phone video from behind: the young man in the centre kicks the blue metal gate hard, the gate bursts open, both leaves swing inwards and bend, the chain breaks and falls. Fast, violent, realistic motion, seen from behind." $D/f_patada2.png
 [ -f $O/corren.mp4 ] || timeout 110 $P $T/anima.py zerogpu-aoti/wan2-2-fp8da-aoti-faster $D/f_corren.png $O/corren.mp4 1.5 "Handheld phone video from behind: the crowd of young men sprints fast towards the closed blue border gate, legs and arms pumping, the Spanish flag waving. All seen from behind. Realistic motion."
 [ -f $O/cafe.mp4 ] || timeout 110 $P $T/anima.py r3gm/wan2-2-fp8da-aoti-preview $D/f_cafe.png $O/cafe.mp4 3 "Handheld phone video: the man in the beige raincoat complains indignantly, his mouth talks, he shakes his head, hand on his chest, raises his eyebrows, the coffee glass stays in his other hand. The Spanish flag waves behind. Realistic natural motion."
 ls $O; [ $(ls $O/*.mp4 2>/dev/null | wc -l) = 3 ] && echo LISTAS && exit 0; [ $k -lt 4 ] && sleep 3600
done; echo FALTAN; exit 1
