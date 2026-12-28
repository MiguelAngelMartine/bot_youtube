"""ENSAYO DE VOZ (27-dic-2026, el usuario aprueba: «ensayo antes de darte la voz» y «elegir entre tres tomas»). Tristán HD no lee dos
veces igual: se graba el guion ENTERO varias veces, se mide cada toma (voz_calidad: pausas, tono, ritmo, palabras que se come) y la mejor
queda en la caché, así que es la misma que oye el usuario y la que usa el montaje (NORMAS §9, «la toma que se aprueba es la que sale»).
Las demás se guardan en shorts/tomas_N/. Lo que falla en TODAS las tomas no es mala suerte: es el guion, y vuelve al guionista.

Uso: python voz_ensayo.py <carpeta del día> <N> [tomas=3]"""
import json
import os
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).parent
# 27-dic-2026, calibrado con el oído del usuario: lo que le molesta son las PARADAS («sin fluidez, con muchas paradas»), no que vaya deprisa
PESO = {"atropellado": 1, "corte sin signo": 8, "pausa rara": 8, "punto comido": 4, "se oye otra cosa": 3, "coma que suena a punto": 3,
        "coma demasiado larga": 3, "cambio de ritmo": 2, "corte largo": 2, "punto sin cerrar": 2, "sin respirar": 2, "plano": 2,
        "arrastrado": 2, "dudosa": .5, "pronunciación": 1}


def mide(wav, texto):
    """(nota, problemas): cuanto menos, mejor. Con Whisper small (rápido) y el tono; sin el control de fonemas."""
    import librosa
    import voz_calidad as VC
    VC.WHISPER = "small"
    y, _ = librosa.load(str(wav), sr=16000)
    pals = VC._palabras(texto)
    oido, dud, pro, med = VC.ritmo(y, texto, pals)
    P = [(p["tipo"], p["texto"][:60], p["detalle"]) for p in pro]
    P += [("se oye otra cosa", w, f"se entiende «{o or 'nada'}»") for w, o in VC._diferencias(texto, oido) if len(w) > 1 and not w[:1].isdigit()]
    P += [("dudosa", d["texto"], f"{d['prob']:.0%}") for d in dud]
    return sum(PESO.get(t, 1) for t, _, _ in P), P


def paradas(wav, texto):
    """Fluidez (27-dic-2026, el usuario: «es muy importante que la voz sea fluida»): (segundos por parada, paradas de más que signos).
    Las voces que le gustan paran cada 2,5 s o más; la que rechazó, cada 2,1."""
    import re
    import numpy as np
    import soundfile as sf
    x, sr = sf.read(str(wav))
    x = x if x.ndim == 1 else x.mean(1)
    h = int(.01 * sr)
    e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)])
    q, i, o = 20 * np.log10(e / e.max() + 1e-9) < -38, 0, []
    while i < len(q):
        j = i
        while j < len(q) and q[j]:
            j += 1
        if j - i >= 16 and i > 5 and j < len(q) - 5:
            o.append((j - i) / 100)
        i = max(j, i + 1)
    signos = len(re.findall(r"[,.:;!?…](?=\s)", texto))
    return len(x) / sr / max(1, len(o)), max(0, len(o) - signos)


def ensayo(carpeta, n, tomas=3):
    os.environ.setdefault("EH_IMAGENES", "futbol/imagenes" if carpeta.endswith("-futbol") else "Imagenes")
    import coletillas as COL
    import shorts_guion as SG
    import voz
    D = RAIZ / "dia" / carpeta / "shorts"
    S = json.loads((D / f"short_{n}.json").read_text(encoding="utf-8"))
    mal = SG.norma_voz(S["voz"])
    if mal and S.get("texto_usuario") == S["voz"]:         # 28-dic-2026: texto dictado y aprobado por el usuario, letra a letra: manda
        print("AVISO (texto del usuario, se graba igual):\n" + "\n".join(mal))
    elif mal:
        raise SystemExit("NO SE GRABA (NORMAS §4):\n" + "\n".join(mal))
    voz.AZURE_TEMP = str(S.get("voz_temperatura") or voz.AZURE_TEMP)
    voz.SIN_COMAS = bool(S.get("voz_sin_comas"))
    texto = COL.sin_exclamaciones(S["voz"])
    pasos = [{"di": texto}]
    clave = voz.clave_de(pasos, "normal", "plano", 0.0)
    T = D / f"tomas_{n}" / clave[:8]                      # un guion distinto, otra carpeta: nunca se mezclan tomas
    T.mkdir(parents=True, exist_ok=True)
    buena, res = voz.CACHE, []
    for k in range(1, tomas + 1):
        w, j = T / f"toma_{k}.wav", T / f"toma_{k}.json"
        if not (w.exists() and j.exists()):
            if k == 1 and (buena / f"{clave}.wav").exists():
                shutil.copy(buena / f"{clave}.wav", w)
                shutil.copy(buena / f"{clave}.json", j)
            else:
                voz.CACHE = T / f"c{k}"                   # caché aparte: obliga a grabar otra toma
                try:
                    voz.locuta(pasos, "normal", w, cola=0.0)
                    shutil.copy(voz.CACHE / f"{clave}.json", j)
                finally:
                    voz.CACHE = buena
        nota, P = mide(w, S["voz"])
        cada, extra = paradas(w, texto)
        nota += 6 * extra + max(0, 2.5 - cada) * 40
        P.append(("fluidez", f"una parada cada {cada:.1f} s", f"{extra} de más" if extra else "las del guion"))
        res.append((nota, k, P))
        print(f"toma {k}: nota {nota:g} (menos es mejor)" + "".join(f"\n   · {t}: «{x}» {d}" for t, x, d in P))
    nota, k, P = min(res)
    shutil.copy(T / f"toma_{k}.wav", buena / f"{clave}.wav")
    shutil.copy(T / f"toma_{k}.json", buena / f"{clave}.json")
    shutil.copy(T / f"toma_{k}.wav", D / "voz_prueba.wav")
    import imageio_ffmpeg
    import subprocess
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-y", "-i", str(D / "voz_prueba.wav"), "-b:a", "160k", str(D / "voz_prueba.mp3")])
    comunes = [x for x in res[0][2] if x[0] not in ("dudosa", "fluidez") and all(any(x[0] == y[0] and x[1][:14] == y[1][:14] for y in r[2]) for r in res)]
    (T / "ensayo.json").write_text(json.dumps({"elegida": k, "notas": [[a, b] for a, b, _ in res], "del_guion": comunes, "problemas": P}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ELEGIDA: toma {k} (nota {nota:g})")
    if comunes:
        print("FALLA EN TODAS (es el guion, para el guionista):" + "".join(f"\n   · {t}: «{x}» {d}" for t, x, d in comunes))
    return k, res, comunes


if __name__ == "__main__":
    ensayo(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 3)
