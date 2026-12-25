"""VILLANCICO RECITADO (24-dic-2026, el usuario: «¿con Tristán, en lugar de cantado, recitado y con música?»; ninguna IA
canta en castellano de España). La música: la melodía popular («Los peces en el río», dominio público) con instrumentos
sampleados del banco libre GeneralUser GS (uso comercial permitido; cache/sf2), con flauta y campanillas en la melodía,
guitarra, bajo, pandereta y cascabeles. Encima, Tristán dice cada verso a compás: cada verso entra al principio de su frase
musical y se ajusta a su duración (se acelera o frena un poco, sin cambiar el tono).
Uso: python recita.py guia.json salida.wav [segundos_max]   (guia.json, el de canta.py: midi, orden, bpm y versos)"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

RAIZ = Path(__file__).parent
SF2 = RAIZ / "cache" / "sf2" / "GeneralUser-GS.sf2"
SR = 44100
sys.path.insert(0, str(RAIZ))
import canta  # noqa: E402


def _toca(eventos, total, sfid_synth):
    """eventos: [(t, canal, nota, vel, dur)] -> audio estéreo."""
    synth, _ = sfid_synth
    ev = []
    for t, ch, n, v, d in eventos:
        ev.append((t, 1, ch, n, v))
        ev.append((t + d, 0, ch, n, 0))
    ev.sort()
    out, pos = [], 0
    for t, on, ch, n, v in ev + [(total, 2, 0, 0, 0)]:
        k = int(t * SR) - pos
        if k > 0:
            out.append(np.frombuffer(synth.generate(k), dtype=np.float32).reshape(-1, 2).copy())
            pos += k
        if on == 1:
            synth.noteon(ch, n, v)
        elif on == 0:
            synth.noteoff(ch, n)
    return np.concatenate(out) if out else np.zeros((1, 2), np.float32)


def musica(cfg, ganancia_mel=1.0):
    import tinysoundfont as tsf
    synth = tsf.Synth(samplerate=SR)
    sid = synth.sfload(str(SF2))
    for ch, prog in ((0, 73), (1, 9), (2, 24), (3, 32)):     # flauta, glockenspiel, guitarra de nailon, bajo acústico
        synth.program_select(ch, sid, 0, prog)
    synth.program_select(9, sid, 128, 0, True)               # percusión
    seg = 60.0 / cfg["bpm"]
    mel = canta._ordena(canta.notas_midi(cfg["midi"], 1), cfg.get("orden"))
    ac = canta._ordena(canta.notas_midi(cfg["midi"], 2), cfg.get("orden"))
    fin = max(s + d for s, d, _ in mel) * seg + 1.5
    ev = []
    for s, d, n in mel:
        ev.append((s * seg, 0, n - 12, int(70 * ganancia_mel), d * seg * 0.9))
        ev.append((s * seg, 1, n, int(45 * ganancia_mel), d * seg * 0.5))
    for s, d, n in ac:
        ch = 3 if n < 52 else 2
        ev.append((s * seg, ch, n, 72 if ch == 3 else 52, d * seg * 0.95))
    pulsos = int(fin / seg * 2)
    fuerte = cfg.get("percusion") == "fuerte"               # «más pandereta y zambomba» (24-dic-2026)
    for b in range(pulsos):                                  # pandereta en corcheas y cascabeles en cada tiempo
        t = b * seg / 2
        ev.append((t, 9, 54, (85 if fuerte else 70) if b % 2 == 0 else (62 if fuerte else 45), 0.1))
        if b % 2 == 0:
            ev.append((t, 9, 83, 70 if fuerte else 55, 0.2))
        if b % (2 if fuerte else 4) == 0:
            ev.append((t, 9, 36, 80 if fuerte else 60, 0.2))  # bombo (la zambomba)
        if fuerte and b % 4 == 2:
            ev.append((t, 9, 39, 60, 0.1))                   # palmas a contratiempo
    return _toca(ev, fin, (synth, sid)), mel, seg


def recita(cfg, salida, maximo=None):
    sys.path.insert(0, str(RAIZ))
    import librosa
    import voz
    m, mel, seg = musica(cfg, 0.8)
    v_out = np.zeros(len(m))
    tmp = Path(tempfile.mkdtemp(prefix="recita_"))
    tiempos = []
    fin_prev = 0.0
    for k, v in enumerate(cfg["versos"]):
        texto = v["silabas"].replace("-", "").replace("_", "")
        t0 = max(mel[v["desde"]][0] * seg, fin_prev + 0.06)   # si el anterior no cabía, este entra justo después
        s, d, _ = mel[v["hasta"] - 1]
        hueco = (s + d) * seg - t0
        if k + 1 < len(cfg["versos"]):                       # si el siguiente verso entra más tarde, puede usar ese hueco
            sig = mel[cfg["versos"][k + 1]["desde"]][0] * seg - 0.12  # (sin acelerarse: acelerar sonaba raro, 24-dic)
            hueco = max(hueco, sig - t0)
        else:
            hueco = max(hueco, 3.0)
        mp3 = tmp / f"v{k}.mp3"
        import os
        if os.environ.get("RECITA_EXCLAMA") == "1":          # más alegre: cada verso, exclamado (solo para la voz)
            texto = "¡" + texto.strip(" ,.;") + "!"
        voz._azure_mp3(texto, mp3, vel=os.environ.get("RECITA_VEL", "+16%"), temp=os.environ.get("RECITA_TEMP"))
        import imageio_ffmpeg
        wav = mp3.with_suffix(".wav")
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", str(mp3), "-ac", "1", "-ar",
                        str(SR), str(wav)], check=True)
        x, _ = sf.read(str(wav))
        x, _ = librosa.effects.trim(x, top_db=35)
        r = len(x) / SR / max(0.3, hueco * 0.97)
        r = 1.0                                              # nunca se acelera ni se frena: sonaba raro (24-dic-2026)
        if abs(r - 1) > 0.03:
            x = librosa.effects.time_stretch(x, rate=r)
        i = int(t0 * SR)
        j = min(len(v_out), i + len(x))
        v_out[i:j] += x[: j - i]
        print(f"verso {k + 1}: frase {hueco:.1f} s, voz x{r:.2f}")
        fin_prev = t0 + len(x) / SR
        tiempos.append({"verso": texto.strip("¡!"), "t0": round(t0, 3), "dur": round(len(x) / SR, 3)})
    mm = m.mean(axis=1)
    # la música baja un poco mientras habla Tristán
    env = np.convolve((np.abs(v_out) > 0.01).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    mezcla = v_out / (np.abs(v_out).max() + 1e-9) * 0.85 + mm / (np.abs(mm).max() + 1e-9) * (0.55 - 0.25 * np.clip(env, 0, 1))
    if maximo:
        mezcla = mezcla[:int(maximo * SR)]
        mezcla[-int(0.4 * SR):] *= np.linspace(1, 0, int(0.4 * SR))
    sf.write(str(salida), mezcla / np.abs(mezcla).max() * 0.9, SR)
    Path(salida).with_suffix(".tiempos.json").write_text(json.dumps({"bpm": cfg["bpm"], "versos": tiempos},
                                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    return salida


if __name__ == "__main__":
    a = sys.argv[1:]
    print(recita(json.loads(Path(a[0]).read_text(encoding="utf-8")), a[1], float(a[2]) if len(a) > 2 else None))
