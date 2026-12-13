"""Postproducción (13-dic-2026, oficina/MEJORAS_PENDIENTES.md §4b). Fase propia después del render.

Toma la imagen del Short (renderizada sin pérdida con EH_SIN_PERDIDA=1) y las pistas por separado (EH_PISTAS: voz,
música y efectos) y hace el acabado en una sola pasada:
  - voz «de radio»: quita graves sucios, ecualiza (menos barro, más presencia), suaviza las eses y comprime suave;
  - música: se le abre un hueco en las frecuencias de la voz (no compite con ella);
  - efectos: compresión ligera para que ninguno salte por encima de la voz;
  - volumen final de YouTube en DOS pasadas (−14 LUFS, pico real −1,5 dB): la primera mide, la segunda ajusta;
  - imagen: contraste y color un punto más vivos, nitidez ligera y UNA sola compresión final de alta calidad.
Se puede repetir sobre un vídeo ya montado en 1-2 minutos, sin volver a renderizar.

Uso: python postpro.py <fecha> <n> [salida.mp4]"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

RAIZ = Path(__file__).resolve().parent
FF = imageio_ffmpeg.get_ffmpeg_exe()

VOZ = ("highpass=f=75,"
       "equalizer=f=230:t=q:w=1.0:g=-2.5,"          # menos barro
       "equalizer=f=3200:t=q:w=1.2:g=2.5,"          # presencia: se entiende mejor en el móvil
       "treble=g=1.5:f=9000,"                       # aire
       "deesser=i=0.35,"
       "acompressor=threshold=0.1:ratio=3:attack=5:release=90:makeup=1.5")
MUSICA = "equalizer=f=2500:t=q:w=1.4:g=-3.5"        # hueco para la voz
EFECTOS = "acompressor=threshold=0.25:ratio=2.5:attack=2:release=120"
IMAGEN = "eq=contrast=1.04:saturation=1.07,unsharp=5:5:0.35:5:5:0"
LUFS, PICO, LRA = -14, -1.5, 11


def _imagen():
    """13-dic-2026 (prueba «salto de calidad», EH_1440=1): se sube a 1440x2560. YouTube da a los vídeos de más de 1080p
    un códec y una tasa mejores, y en el móvil los textos y las caras llegan más limpios."""
    import os
    if os.environ.get("EH_1440") == "1":
        return "scale=1440:2560:flags=lanczos," + IMAGEN
    return IMAGEN


def _mezcla(pistas, k=0):
    """Entradas y grafo de la mezcla; k = cuántas entradas van antes (el vídeo)."""
    entradas = []
    for nom in ("voz", "musica", "efectos"):
        entradas += ["-i", str(pistas / f"{nom}.wav")]
    grafo = (f"[{k}:a]{VOZ}[v];[{k + 1}:a]{MUSICA}[m];[{k + 2}:a]{EFECTOS}[e];"
             "[v][m][e]amix=inputs=3:normalize=0:duration=longest[mx]")
    return entradas, grafo


def mide(pistas):
    entradas, grafo = _mezcla(pistas)
    r = subprocess.run([FF, "-hide_banner", *entradas, "-filter_complex",
                        grafo + f";[mx]loudnorm=I={LUFS}:TP={PICO}:LRA={LRA}:print_format=json[o]", "-map", "[o]",
                        "-f", "null", "-"], capture_output=True, text=True)
    return json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])


def postpro(fecha, n, salida=None):
    sh = RAIZ / "dia" / fecha / "shorts"
    mp4, pistas = sh / f"short_{n}.mp4", sh / f"pistas_{n}"
    salida = Path(salida) if salida else sh / f"short_{n}_post.mp4"
    m = mide(pistas)
    entradas, grafo = _mezcla(pistas, 1)
    norm = (f"loudnorm=I={LUFS}:TP={PICO}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
            f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
            "linear=true")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(mp4), *entradas, "-filter_complex",
                    grafo + f";[mx]{norm},aresample=48000[a];[0:v]{_imagen()}[vo]",
                    "-map", "[vo]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
                    "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
                    "-movflags", "+faststart", "-shortest", str(salida)], check=True)
    return salida


if __name__ == "__main__":
    print(postpro(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "1", sys.argv[3] if len(sys.argv) > 3 else None))
