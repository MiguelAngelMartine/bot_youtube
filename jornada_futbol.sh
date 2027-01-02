#!/bin/bash
# Jornada diaria de Grada 47 (canal de fútbol). Cron en UTC; con --si-hora HH solo actúa si en Madrid son las HH.
#   jornada_futbol.sh [--si-hora HH] [AAAA-MM-DD] [num_shorts]
# 2-dic-2026: va a las 7:30 (Madrid), ANTES que la de política, para que su largo salga a las 14:00. Comparte candado con
# la de política: dos Whisper a la vez agotan la memoria del servidor (jornada.sh la espera si aún sigue).
set -u
RAIZ="$(cd "$(dirname "$0")" && pwd)"
cd "$RAIZ" || exit 1
[ -f archivo/CANALES_PARADOS ] && { echo "Canales parados por orden del usuario (NORMAS §5)"; exit 0; }
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
export TZ=Europe/Madrid
SI_HORA=""
if [ "${1:-}" = "--si-hora" ]; then SI_HORA="$2"; shift 2; fi
if [ -n "$SI_HORA" ] && [ "$(date +%H)" != "$SI_HORA" ]; then exit 0; fi
FECHA="${1:-$(date +%F)}"
NUM="${2:-0}"   # 22-dic-2026 (el usuario): los Shorts de Grada 47, a demanda; la jornada solo hace el largo
DIA="dia/$FECHA-futbol"
mkdir -p "$DIA"
LOG="$DIA/jornada.log"
exec 8>"$RAIZ/.jornada_futbol.lock"
if ! flock -n 8; then echo "[$(date +%FT%T)] ya hay una jornada de fútbol en marcha" >> "$LOG"; exit 0; fi
# 1-dic-2026: solo se salta si ya están subidos TODOS los Shorts del día (uno subido a mano no para la jornada)
SUBIDOS=$("$RAIZ/.venv/bin/python" -c "import json,sys; print(len(json.load(open(sys.argv[1]))))" "$DIA/shorts/youtube.json" 2>/dev/null || echo 0)
# 2-dic-2026: y el largo (dia/<fecha>-futbol/youtube.json)
if [ "$SUBIDOS" -ge "$NUM" ] && { [ -f "$DIA/youtube.json" ] || [ -f "$DIA/revision.json" ]; }; then echo "[$(date +%FT%T)] $FECHA ya tiene su largo y sus $SUBIDOS Shorts subidos; no se repite" >> "$LOG"; exit 0; fi
# hasta 2 h esperando a que acabe la jornada de política
exec 9>"$RAIZ/.jornada.lock"
flock -w 7200 9 || echo "[$(date +%FT%T)] la jornada de política sigue; se empieza igualmente" >> "$LOG"
while pgrep -f "presentador.py $FECHA " >/dev/null || pgrep -f "prevuelo_voz.py $FECHA" >/dev/null; do sleep 60; done
echo "[$(date +%FT%T)] empieza la jornada de Grada 47" >> "$LOG"
timeout 4h "$RAIZ/.venv/bin/python" -u jornada_futbol.py "$FECHA" "$NUM" >> "$DIA/jornada_py.log" 2>&1
COD=$?
[ $COD -ne 0 ] && "$RAIZ/.venv/bin/python" notifica.py "$FECHA-futbol" --error "la jornada de Grada 47 terminó con error ($COD): mira $DIA/jornada_py.log" >> "$LOG" 2>&1
exit 0
