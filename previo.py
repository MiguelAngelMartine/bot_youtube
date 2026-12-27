"""Control PREVIO al montaje de un Short (14-dic-2026, el usuario: «todo esto el control de calidad debería detectarlo, ya
que tarda tanto en montar el vídeo»). En segundos, antes de los ~12 min de render, avisa de lo que luego obliga a montar
otra vez:

- escenas de dato que el verificador quitará (cifras que no están en las fuentes, documentos no literales);
- anclas («desde», «hasta», «cuando») que no están en la voz;
- un documento que cae dentro de una cita con «quien_citas» (choca con ella y no sale);
- personajes nombrados que no saldrán porque una escena les quita el hueco;
- frases que la voz va a leer rápidas o lentas (sobre la toma de la caché: mide sílabas por segundo por frase).

Uso: previo.py <fecha> <n> [--sin-voz] [--telegram]
"""
import json
import os
import re
import statistics
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
RAPIDA, LENTA = 9.0, 0.72        # atropellada: más de 9 sílabas/s o un 20 % más rápida que el resto; lenta: 72 % del resto


def _n(s):
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFD", str(s).lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s)).strip()


def _pos(voz_n, frag):
    f = _n(frag)
    return voz_n.find(f) if f else -1


def escenas(S, fecha):
    import io
    import contextlib
    import presentador as P
    av = []
    lista = S.get("escenas_dato") or []
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        buenas = P.escenas_validas(lista, fecha, avisa=False)
    if len(buenas) < len(lista):
        quitadas = [e for e in lista if e not in buenas]
        motivo = " ".join(buf.getvalue().split())[:300]
        for e in quitadas:
            av.append(f"la escena {e.get('tipo')} «{e.get('rotulo') or e.get('titulo') or e.get('cifra')}» NO saldrá: "
                      f"el verificador la quita ({motivo or 'sus datos no están en las fuentes ni en el dossier'})")
    return av


def anclas(S):
    av, voz_n = [], _n(S.get("voz", ""))
    for e in S.get("escenas_dato") or []:
        for k in ("desde", "hasta"):
            if e.get(k) and _pos(voz_n, e[k]) < 0:
                av.append(f"escena {e.get('tipo')}: «{e[k]}» ({k}) no está en la voz")
    for g in S.get("golpes") or []:
        if _pos(voz_n, g.get("cuando", "")) < 0:
            av.append(f"golpe «{g.get('texto')}»: «{g.get('cuando')}» no está en la voz")
    # 15-dic-2026 (Short «Para Tebas, relato»: tres golpes «RELATO» no salieron): un golpe que cae dentro de una escena
    # de dato o pegado a su final (menos de ~1 s de voz) no sale; se avisa antes de montar
    tramos = []
    for e in S.get("escenas_dato") or []:
        a, b = _pos(voz_n, e.get("desde", "")), _pos(voz_n, e.get("hasta", ""))
        if a >= 0 and b >= a:
            tramos.append((a, b + len(_n(e.get("hasta", ""))), e))
    for g in S.get("golpes") or []:
        k = _pos(voz_n, g.get("cuando", ""))
        for a, b, e in tramos:
            # dentro de la escena, o pegado a su final con otra escena justo detrás (sin hueco para su segundo mínimo)
            otra = any(k < a2 <= k + 30 for a2, _b2, _e2 in tramos)
            if k >= 0 and (a <= k <= b or (b < k <= b + 18 and otra)):
                av.append(f"golpe «{g.get('texto')}»: cae dentro o justo detrás de la escena {e.get('tipo')} "
                          f"«{e.get('desde')}» y no saldrá (adelanta el «hasta» de la escena o mueve el golpe)")
                break
    citas = [_n(c) for c in (S.get("quien_citas") or {})]
    for e in S.get("escenas_dato") or []:
        if e.get("tipo") == "documento" and any(_n(e.get("desde", "")) in c for c in citas):
            av.append(f"documento «{e.get('titulo')}»: cae dentro de una cita con «quien_citas» y no saldrá "
                      "(quita la cita de «quien_citas» y ponla en «citas_de_contexto»)")
    return av


def huecos(S):
    """Persona con figura nombrada dentro de la frase en la que empieza (o dura) una escena: la mención no tendrá hueco."""
    import presentador as P
    av, voz = [], S.get("voz", "")
    voz_n = _n(voz)
    tramos = []
    for e in S.get("escenas_dato") or []:
        a, b = _pos(voz_n, e.get("desde", "")), _pos(voz_n, e.get("hasta", ""))
        if a >= 0:
            tramos.append((a, (b + len(_n(e.get("hasta", "")))) if b >= a else a + 1, e))
    vistos = set()
    for claves, _ruta, nombre in P._indice_menciones():
        for c in claves:
            frag = " ".join(c)
            for m in re.finditer(rf"\b{re.escape(frag)}\b", voz_n):
                if nombre in vistos:
                    continue
                ini = voz_n.rfind(" ", 0, max(0, m.start() - 1))
                # la frase del nombre: desde el nombre hasta el siguiente punto de la voz original (aprox. en _n)
                fin_frase = m.end() + 120
                for a, b, e in tramos:
                    if a <= m.start() <= b or (m.end() <= a <= fin_frase and _misma_frase(voz, frag, e.get("desde", ""))):
                        av.append(f"{nombre} no saldrá al nombrarle: la escena {e.get('tipo')} «{e.get('desde')}» le "
                                  "quita el hueco (muévela a otra frase o quítala)")
                        vistos.add(nombre)
                        break
                _ = ini
    return av


def _misma_frase(voz, nombre, desde):
    for fr in re.split(r"(?<=[.!?])\s+", voz):
        if _n(nombre) in _n(fr) and _n(desde) and _n(desde) in _n(fr):
            return True
    return False


def frases_largas(S):
    av = []
    for trozo in re.split(r"[.,;:!?«»]", S.get("voz", "")):
        w = trozo.split()
        if len(w) > 15:
            av.append(f"«{' '.join(w[:8])}…»: {len(w)} palabras sin pausa; Tristán acelera a partir de ~15 (pon un punto)")
    return av


def ritmo(S):
    """Sílabas por segundo de cada frase en la toma de la caché (la misma que usará el render)."""
    import voz
    import coletillas as COL
    if S.get("voz_temperatura"):
        voz.AZURE_TEMP = str(S["voz_temperatura"])
    texto = COL.sin_exclamaciones(S["voz"])
    tmp = RAIZ / "cache" / "previo.wav"
    pal, _ = voz.locuta([{"di": texto}], "normal", tmp, cola=0.0)
    comidas = voz.palabras_comidas(pal)
    if comidas:                       # 15-dic-2026: la toma de la caché se saltó palabras (no es de ritmo: está rota)
        return [f"la voz se ha SALTADO «{comidas[:90]}»: hay que repetir la toma (borrar su caché)"]
    frases, cur = [], []
    for p in pal:
        cur.append(p)
        if re.search(r"[.!?:]$", str(p[2])):
            frases.append(cur)
            cur = []
    if cur:
        frases.append(cur)
    med = [(sum(voz.silabas(w) for _, _, w in f) / max(0.3, f[-1][1] - f[0][0]), f) for f in frases if len(f) >= 4]
    if not med:
        return []
    mediana = statistics.median(v for v, _ in med)
    av = []
    for v, f in med:
        txt = " ".join(str(w) for _, _, w in f)
        if v > max(RAPIDA, mediana * 1.2):
            av.append(f"«{txt[:70]}» (s. {f[0][0]:.0f}): {v:.1f} sílabas/s, se oirá ATROPELLADA (resto {mediana:.1f}): "
                      "pártela con un punto")
        elif v < mediana * LENTA:
            av.append(f"«{txt[:70]}» (s. {f[0][0]:.0f}): {v:.1f} sílabas/s, se oirá FRENADA (resto {mediana:.1f})")
    return av


def citas_cortas(S):
    """20-dic-2026 (el usuario: «imágenes que no son fluidas cuando las citas son cortas y entra el personaje»): una cita
    de 4-5 palabras con personaje dura menos de 2 s en pantalla y parpadea; las de 1-3 ya las lee el presentador."""
    return [f"cita corta «{c}» ({len(c.split())} palabras): el personaje entra y sale en menos de 2 s; alárgala (6+ "
            "palabras, entera y presentada) o quítale las comillas para que la cuente el presentador"
            for c in re.findall(r"«([^»]+)»", S.get("voz", "")) if 4 <= len(c.split()) <= 5
            and (len(c.split()) == 5 or c in (S.get("quien_citas") or {}))]   # las de 4 sin autor ya las lee el presentador


def revisa(fecha, n, con_voz=True):
    S = json.loads((RAIZ / "dia" / fecha / "shorts" / f"short_{n}.json").read_text(encoding="utf-8"))
    import shorts_guion as SG                            # 26-dic-2026: citas a media frase (corte de sonido)
    out = {"escenas": escenas(S, fecha) + anclas(S) + huecos(S),
           "guion": frases_largas(S) + citas_cortas(S) + SG.citas_sin_presentar(S.get("voz", ""))
           + SG.norma_voz(S.get("voz", ""))}
    if con_voz:
        out["voz"] = ritmo(S)
    return out


def en_llano(fecha, n, r):
    lin = [f"Control previo del Short {n} ({fecha}), antes de montar:"]
    for k, t in (("escenas", "ESCENAS"), ("guion", "GUION"), ("voz", "VOZ")):
        if k in r:
            lin.append(t)
            lin += [f"· {x}" for x in r[k]] or ["· bien"]
    return "\n".join(lin)


if __name__ == "__main__":
    os.environ.setdefault("EH_IMAGENES", "futbol/imagenes" if sys.argv[1].endswith("-futbol") else "Imagenes")
    fecha, n = sys.argv[1], int(sys.argv[2])
    r = revisa(fecha, n, "--sin-voz" not in sys.argv)
    txt = en_llano(fecha, n, r)
    print(txt)
    if "--telegram" in sys.argv:
        import notifica
        notifica.aviso(fecha, txt)
