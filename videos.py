"""VÍDEOS TRANSCRITOS (30-nov-2026, el usuario: «muchos de estos diálogos salen de vídeos y hay que transcribirlos»).

Baja el vídeo de un tuit (o de una página) con yt-dlp, saca el audio y lo transcribe con Whisper large-v3 (en español, con
tiempos). Lo guarda en <dia>/articulos/NNN.txt con la cabecera de siempre (MEDIO, TITULAR, ENLACE, FECHA) para que el
guionista lo use y el control de citas literales lo encuentre. Solo vídeos cortos (≤ 3 min: declaraciones, audios del VAR,
cámaras del árbitro…): una rueda de prensa entera no cabe en un Short ni en el tiempo de la jornada.

Uso: python videos.py <carpeta del día, p. ej. dia/2026-11-30-futbol> <url> [«quién lo publica»]
     videos.transcribe(url, dia, medio="DAZN España (@DAZN_ES)", fecha=None) -> ruta del .txt o None"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).parent
FF = str(RAIZ / ".venv/lib/python3.10/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2")
MAX_S = 180
_MODELO = None


def _modelo():
    global _MODELO
    if _MODELO is None:
        from faster_whisper import WhisperModel
        _MODELO = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
    return _MODELO


def baja(url, carpeta):
    """(ruta del mp4, info) o (None, motivo)."""
    import yt_dlp
    opciones = {"quiet": True, "no_warnings": True, "noprogress": True, "format": "best[ext=mp4]/best", "outtmpl": str(Path(carpeta) / "v.%(ext)s"),
                "match_filter": yt_dlp.utils.match_filter_func(f"duration <= {MAX_S}")}
    try:
        with yt_dlp.YoutubeDL(opciones) as y:
            info = y.extract_info(url, download=True)
    except Exception as e:
        return None, f"no se baja ({str(e)[:120]})"
    if not info:
        return None, "sin información"
    archivos = sorted(Path(carpeta).glob("v.*"))
    if not archivos:
        return None, f"no se bajó (dura {info.get('duration')} s; tope {MAX_S} s)"
    return archivos[0], info


def transcribe(url, dia, medio="", fecha=None):
    dia = Path(dia)
    art = dia / "articulos"
    art.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        mp4, info = baja(url, tmp)
        if mp4 is None:
            print(f"vídeo {url}: {info}")
            return None
        wav = Path(tmp) / "a.wav"
        subprocess.run([FF, "-v", "error", "-y", "-i", str(mp4), "-ac", "1", "-ar", "16000", str(wav)], check=True)
        segs, _ = _modelo().transcribe(str(wav), language="es", beam_size=5, vad_filter=True)
        texto = "\n".join(s.text.strip() for s in segs if s.text.strip())
    if len(texto.split()) < 5:
        print(f"vídeo {url}: sin palabras que transcribir")
        return None
    quien = medio or f"{info.get('uploader') or ''} (@{info.get('uploader_id') or ''})"
    desc = re.sub(r"\s+", " ", info.get("description") or "").strip()
    if not fecha and info.get("timestamp"):
        from datetime import datetime, timezone
        fecha = datetime.fromtimestamp(info["timestamp"], timezone.utc).isoformat()
    base = max((int(f.stem) for f in art.glob("*.txt") if f.stem.isdigit()), default=-1) + 1
    sal = art / f"{base:03d}.txt"
    sal.write_text(f"MEDIO: {quien} (vídeo transcrito con Whisper large-v3)\nTITULAR: {desc[:200] or 'Vídeo'}\n"
                   f"ENLACE: {url}\nFECHA: {fecha or ''}\n\nTexto que acompaña al vídeo: {desc}\n\n"
                   f"Lo que se oye en el vídeo (transcripción):\n{texto}\n", encoding="utf-8")
    print(f"vídeo {url}: {len(texto.split())} palabras -> {sal}")
    return sal


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    transcribe(sys.argv[2], sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else "")
