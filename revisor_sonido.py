"""Revisor automático de sonido (13-dic-2026, oficina/MEJORAS_PENDIENTES.md §3).

Sobre el vídeo terminado mide, sin oídos humanos:
  - volumen integrado (YouTube normaliza a −14 LUFS: más bajo suena flojo frente a otros Shorts);
  - pico real (por encima de −1 dB, el códec de YouTube satura);
  - silencios raros (más de 0,6 s sin nada mientras debería hablarse);
  - si hay pistas (EH_PISTAS): cuánto queda la voz por encima de la música (menos de 12 dB, la música estorba).
La pronunciación la sigue mirando voz_calidad.py (Whisper) sobre la voz limpia.

Uso: python revisor_sonido.py <video.mp4> [carpeta_pistas] [duración_hablada]"""
from __future__ import annotations

import re
import subprocess
import sys
import wave
from pathlib import Path

import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()


def volumen(mp4):
    r = subprocess.run([FF, "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    res = r[r.rfind("Summary:"):]
    num = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", res).group(1))
    return {"lufs": num("I"), "lra": num("LRA"), "pico": num("Peak")}


def silencios(mp4, hasta, umbral=-42, dur=0.6):
    r = subprocess.run([FF, "-hide_banner", "-i", str(mp4), "-af", f"silencedetect=noise={umbral}dB:d={dur}",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]
    fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)] + [hasta + 99]
    return [(a, b) for a, b in zip(ini, fin) if a < hasta - 0.3]


def _wav(ruta):
    with wave.open(str(ruta)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
        return x.reshape(-1, w.getnchannels()).mean(axis=1), w.getframerate()


def voz_sobre_musica(pistas):
    """dB de la voz sobre la música mientras se habla (ventanas de 50 ms con voz activa)."""
    v, sr = _wav(Path(pistas) / "voz.wav")
    m, _ = _wav(Path(pistas) / "musica.wav")
    n = min(len(v), len(m)) // (sr // 20) * (sr // 20)
    rv = np.sqrt((v[:n].reshape(-1, sr // 20) ** 2).mean(axis=1))
    rm = np.sqrt((m[:n].reshape(-1, sr // 20) ** 2).mean(axis=1))
    habla = rv > 0.02
    if not habla.any():
        return None
    return float(20 * np.log10(np.median(rv[habla]) / max(np.median(rm[habla]), 1e-6)))


def revisa(mp4, pistas=None, hablado=None):
    if hablado is None:
        r = subprocess.run([FF, "-hide_banner", "-i", str(mp4)], capture_output=True, text=True).stderr
        h, mi, se = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r).groups()
        hablado = int(h) * 3600 + int(mi) * 60 + float(se) - 1.0
    out = {"volumen": volumen(mp4), "silencios": silencios(mp4, hablado)}
    if pistas and Path(pistas, "voz.wav").exists():
        out["voz_sobre_musica_db"] = voz_sobre_musica(pistas)
    return out


def en_llano(r):
    v, avisos = r["volumen"], []
    if abs(v["lufs"] + 14) > 1.0:
        avisos.append(f"· volumen {v['lufs']:.1f} LUFS (YouTube pide −14): " +
                      ("suena flojo" if v["lufs"] < -14 else "YouTube lo bajará"))
    if v["pico"] > -1.0:
        avisos.append(f"· pico de {v['pico']:.1f} dB: puede saturar al recomprimir YouTube")
    for a, b in r["silencios"]:
        avisos.append(f"· silencio de {b - a:.1f} s en el segundo {a:.1f}")
    d = r.get("voz_sobre_musica_db")
    if d is not None and d < 12:
        avisos.append(f"· la voz solo va {d:.0f} dB por encima de la música: la música estorba")
    base = (f"volumen {v['lufs']:.1f} LUFS · pico {v['pico']:.1f} dB · rango {v['lra']:.1f} LU"
            + (f" · voz {d:.0f} dB sobre la música" if d is not None else ""))
    return base + "\n" + ("\n".join(avisos) if avisos else "· sin fallos de sonido")


if __name__ == "__main__":
    print(en_llano(revisa(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)))
