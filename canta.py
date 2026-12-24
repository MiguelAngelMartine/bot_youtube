"""TRISTÁN «CANTA» (24-dic-2026, el usuario: «Tristán podría cantar un villancico»). Azure no canta, así que:
  1. Tristán dice cada verso con su voz normal (voz._azure_mp3) y Whisper da el tiempo de cada palabra;
  2. cada palabra se parte en sílabas y cada sílaba se lleva a su nota con WORLD (pyworld): las consonantes conservan su
     duración, la vocal se estira hasta llenar la nota y el tono se fija en la nota (con un ligero vibrato), sin tocar
     el timbre (la envolvente espectral es la suya);
  3. debajo, un acompañamiento propio sintetizado aquí (bajo, acordes de la pista de acompañamiento del MIDI, campanillas
     y pandereta); la melodía es de un villancico TRADICIONAL de dominio público.
Uso: python canta.py cancion.json salida.wav
cancion.json = {"midi": ruta, "pista_melodia": 1, "pista_acomp": 2 (opcional), "bpm": 110, "transporte": -24,
                "orden": [[desde, hasta], ...] (tramos en pulsos del MIDI, para encadenar estrofas y estribillos),
                "versos": [{"silabas": "Pe-ro mi-ra có-mo...", "desde": nota, "hasta": nota}]} (índices de la melodía
                ya encadenada; las sílabas se reparten solas entre esas notas)
En «silabas», los guiones separan sílabas, los espacios palabras, y «_» une una sílaba con la nota siguiente (melisma)."""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
FP = 5.0                       # periodo de trama de WORLD, en ms


def notas_midi(ruta, pista):
    import mido
    m = mido.MidiFile(str(ruta))
    t, on, out = 0, {}, []
    for msg in m.tracks[pista]:
        t += msg.time
        if msg.type == "note_on" and msg.velocity > 0:
            on[msg.note] = t
        elif msg.type in ("note_off", "note_on") and msg.note in on:
            s = on.pop(msg.note)
            out.append((s / m.ticks_per_beat, (t - s) / m.ticks_per_beat, msg.note))
    return sorted(out)


def hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def _silabas_de(verso):
    """[(palabra, [sílabas], [notas que ocupa cada sílaba])] de «Pe-ro mi-ra_ có-mo»."""
    out = []
    for w in verso.split():
        sil = [s for s in w.split("-") if s]
        out.append((re.sub(r"[-_]", "", w), [s.rstrip("_") for s in sil], [1 + s.count("_") for s in sil]))
    return out


def _voz(texto, wav):
    sys.path.insert(0, str(Path(__file__).parent))
    import voz
    mp3 = Path(wav).with_suffix(".mp3")
    voz._azure_mp3(texto, mp3, vel="-5%")
    import subprocess
    import imageio_ffmpeg
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), str(wav)], check=True)
    return voz.alinea(wav, texto)


def _canta_silaba(x, f0, sp, ap, a, b, dur, nota, nota_prev, rng):
    """La sílaba [a, b) (tramas de WORLD) estirada a dur s y afinada en la nota."""
    import pyworld as pw
    fr = np.arange(a, b)
    if len(fr) == 0:
        fr = np.array([max(0, a - 1)])
    son = f0[fr] > 0
    n_out = max(2, int(dur * 1000 / FP))
    n_sordo = int((~son).sum())
    n_sordo_out = min(n_sordo, int(n_out * 0.45))
    # índices de salida: las tramas sordas (consonantes) a su ritmo, las sonoras estiradas
    idx = []
    sordas = list(fr[~son])[:n_sordo_out]
    sonoras = fr[son] if son.any() else fr
    ini_sordas = [i for i in sordas if i < (sonoras[0] if len(sonoras) else 1e9)]
    fin_sordas = [i for i in sordas if i not in ini_sordas]
    resto = n_out - len(ini_sordas) - len(fin_sordas)
    idx = ini_sordas + list(np.interp(np.linspace(0, 1, max(1, resto)), np.linspace(0, 1, len(sonoras)), sonoras)) + fin_sordas
    idx = np.clip(np.array(idx), 0, len(f0) - 1)
    i0 = np.floor(idx).astype(int)
    i1 = np.minimum(i0 + 1, len(f0) - 1)
    q = (idx - i0)[:, None]
    sp2 = sp[i0] * (1 - q) + sp[i1] * q
    ap2 = ap[i0] * (1 - q) + ap[i1] * q
    sonora = f0[np.round(idx).astype(int)] > 0
    t = np.arange(len(idx)) * FP / 1000
    meta = hz(nota)
    desde = hz(nota_prev) if nota_prev else meta
    glide = np.clip(t / 0.045, 0, 1)
    tono = desde * (meta / desde) ** glide
    vib = 1 + 0.012 * np.sin(2 * np.pi * 5.6 * t + rng.uniform(0, 6)) * np.clip((t - 0.22) / 0.2, 0, 1)
    f02 = np.where(sonora, tono * vib, 0.0)
    y = pw.synthesize(np.ascontiguousarray(f02), np.ascontiguousarray(sp2), np.ascontiguousarray(ap2), SR, FP)
    n = int(dur * SR)
    y = y[:n] if len(y) >= n else np.pad(y, (0, n - len(y)))
    env = np.minimum(1, np.minimum(np.arange(n) / (0.008 * SR), (n - np.arange(n)) / (0.02 * SR)))
    return y * np.clip(env, 0, 1)


def _instrumento(f, dur, tipo="piano"):
    t = np.arange(int(dur * SR)) / SR
    if tipo == "campana":
        y = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * d) for k, a, d in ((1, 1, 3), (2.76, .4, 6), (5.4, .2, 9)))
    elif tipo == "bajo":
        y = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
        y *= np.exp(-t * 2.5)
    else:
        y = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1), (2, .5), (3, .25), (4, .12))) * np.exp(-t * 3.2)
    a = min(len(t), int(0.004 * SR))
    y[:a] *= np.linspace(0, 1, a)
    r = min(len(t), int(0.03 * SR))
    y[-r:] *= np.linspace(1, 0, r)
    return y


def acompana(notas_mel, notas_acomp, bpm, transporte, total):
    seg = 60.0 / bpm
    out = np.zeros(int(total * SR) + SR)
    def pon(y, t0, g):
        i = int(t0 * SR)
        j = min(len(out), i + len(y))
        out[i:j] += g * y[: j - i]
    for s, d, n in notas_acomp:
        pon(_instrumento(hz(n + transporte + 24), d * seg + 0.25, "bajo" if n < 52 else "piano"), s * seg,
            0.10 if n < 52 else 0.045)
    for s, d, n in notas_mel:                         # la melodía, suave en campanillas, para que el oído la reconozca
        pon(_instrumento(hz(n + transporte + 24), 0.9, "campana"), s * seg, 0.035)
    rng = np.random.default_rng(7)
    fin_b = int(total / seg) + 1
    for b in range(fin_b * 2):                        # pandereta en cada corchea, más fuerte en los tiempos
        t0 = b * seg / 2
        n = int(0.06 * SR)
        ruido = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.012 * SR))
        ruido = np.diff(ruido, prepend=0)             # agudo, metálico
        pon(ruido, t0, 0.05 if b % 2 == 0 else 0.025)
    return out


def _ordena(notas, orden):
    """Encadena tramos de la canción ([[desde_tiempo, hasta_tiempo], ...], en pulsos del MIDI): estrofa, estribillo..."""
    if not orden:
        return notas
    out, base = [], 0.0
    for a, b in orden:
        out += [(s - a + base, d, n) for s, d, n in notas if a <= s < b]
        base += b - a
    return out


def _encaja(n_sil, notas):
    """Reparte n_sil sílabas en las notas de la frase: si sobran notas, las últimas sílabas las alargan (melisma); si
    faltan, se parten en dos las notas más largas. Devuelve una lista de grupos de notas, uno por sílaba."""
    notas = list(notas)
    while len(notas) < n_sil:
        k = max(range(len(notas)), key=lambda i: notas[i][1])
        s, d, n = notas[k]
        notas[k:k + 1] = [(s, d / 2, n), (s + d / 2, d / 2, n)]
    grupos = [[x] for x in notas[:n_sil]]
    for x in notas[n_sil:]:
        grupos[-1].append(x)
    sobra = len(notas) - n_sil
    if sobra > 1:                      # mejor repartir los melismas entre las últimas sílabas
        grupos = [[x] for x in notas[:n_sil - sobra]]
        resto = notas[n_sil - sobra:]
        for i in range(sobra):
            grupos.append(resto[2 * i:2 * i + 2])
        grupos = [g for g in grupos if g][:n_sil]
        usados = sum(len(g) for g in grupos)
        grupos[-1] += notas[usados:]
    return grupos


def canta(cfg, salida):
    rng = np.random.default_rng(3)
    import pyworld as pw
    mel = _ordena(notas_midi(cfg["midi"], cfg.get("pista_melodia", 1)), cfg.get("orden"))
    tr = cfg.get("transporte", -24)
    seg = 60.0 / cfg.get("bpm", 100)
    total = (max(s + d for s, d, _ in mel) + 1) * seg
    voz_out = np.zeros(int(total * SR) + SR)
    ultima = 0.0
    tmp = Path(tempfile.mkdtemp(prefix="canta_"))
    for kv, v in enumerate(cfg["versos"]):
        pal = _silabas_de(v["silabas"])
        texto = " ".join(p for p, _, _ in pal)
        wav = tmp / f"v{kv}.wav"
        tiempos = _voz(texto, wav)
        x, _ = sf.read(str(wav))
        x = np.ascontiguousarray(x.astype(np.float64))
        f0, tt = pw.harvest(x, SR, f0_floor=60, f0_ceil=400, frame_period=FP)
        sp = pw.cheaptrick(x, f0, tt, SR)
        ap = pw.d4c(x, f0, tt, SR)
        n_sil = sum(len(sil) for _, sil, _ in pal)
        grupos = iter(_encaja(n_sil, mel[v["desde"]:v["hasta"]]))
        prev = None
        for (w, sil, _), (a, b, _) in zip(pal, tiempos):
            letras = [max(1, len(s)) for s in sil]
            cortes = np.concatenate([[0], np.cumsum(letras)]) / sum(letras)
            for js, s in enumerate(sil):
                fa = int((a + (b - a) * cortes[js]) * 1000 / FP)
                fb = int((a + (b - a) * cortes[js + 1]) * 1000 / FP)
                grupo = next(grupos, None)
                if not grupo:
                    break
                for s0, d0, n0 in grupo:             # melisma: la misma sílaba, nota a nota
                    dur = d0 * seg * 0.97
                    y = _canta_silaba(x, f0, sp, ap, fa, fb, dur, n0 + tr, prev, rng)
                    i = int(s0 * seg * SR)
                    voz_out[i:i + len(y)] += y
                    prev = n0 + tr
                    ultima = max(ultima, s0 * seg + dur)
    acomp = []
    if cfg.get("pista_acomp") is not None:
        acomp = _ordena(notas_midi(cfg["midi"], cfg["pista_acomp"]), cfg.get("orden"))
    musica = acompana(mel, acomp, cfg.get("bpm", 100), tr, total)
    n = min(len(voz_out), len(musica))
    v = voz_out[:n] / (np.abs(voz_out).max() + 1e-9) * 0.8
    mezcla = v + musica[:n]
    fin = int((ultima + 1.2) * SR)
    pico = np.abs(mezcla[:fin]).max() + 1e-9
    sf.write(str(salida), mezcla[:fin] / pico * 0.9, SR)
    # 24-dic-2026: también por separado (la voz, para convertirla en voz de cantante con Seed-VC; y la música)
    base = Path(salida)
    sf.write(str(base.with_name(base.stem + "_voz.wav")), v[:fin] / pico * 0.9, SR)
    sf.write(str(base.with_name(base.stem + "_musica.wav")), musica[:fin] / pico * 0.9, SR)
    return salida


if __name__ == "__main__":
    print(canta(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2]))
