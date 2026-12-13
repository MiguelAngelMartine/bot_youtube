"""Revisor automático de imagen (13-dic-2026, oficina/MEJORAS_PENDIENTES.md §2).

Durante el render (EH_REVISA=1) apunta, en uno de cada `CADA` fotogramas, todo lo que se pega encima de la imagen
(alpha_composite) y todo el texto que se escribe (ImageDraw.text), con su caja. Con eso detecta:
  - CHOQUES: algo que tapa un texto o un elemento que ya estaba (el sello «EL DOBLE» encima del +8).
  - ZONAS DE YOUTUBE: texto o rótulos bajo el título/canal de abajo o bajo los botones de la derecha.
Después, con el vídeo terminado (`python revisor_imagen.py <fecha> <n>`):
  - ESCENAS PERDIDAS: lo que pide el guion (escenas_dato, golpes) contra lo que se montó (short_N_plan.json).
  - HOJA DE CONTACTOS: un fotograma por escena y por golpe, con su segundo, en una sola imagen.
No toca el vídeo: solo informa (short_N_revision.json y short_N_contactos.jpg)."""
from __future__ import annotations

import json
import linecache
import sys
import weakref
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent
CADA = 5                       # 1 de cada 5 fotogramas (6 por segundo a 30 fps)
TAPA_TEXTO = 0.20              # un texto tapado más de un 20 % ya no se lee bien
TAPA_CAPA = 0.30               # un rótulo o golpe tapado más de un 30 %
CAPA_MAX = 0.25                # lo que ocupa más de un 25 % de la pantalla es fondo (figuras, paneles), no un rótulo
# Zonas que tapa la interfaz de YouTube Shorts en 1080x1920 (título, canal, descripción abajo; botones a la derecha)
ZONA_ABAJO = 1920 - 340
ZONA_DCHA = (1080 - 130, 960, 1700)

_activo = False
_tam = (1080, 1920)
_t = 0.0
_reg: dict[int, tuple] = {}    # id(imagen) -> (weakref, [elementos])
_hallazgos: list = []
_orig_comp = Image.Image.alpha_composite
_orig_text = ImageDraw.ImageDraw.text


def _quien():
    f = sys._getframe(2)
    linea = linecache.getline(f.f_code.co_filename, f.f_lineno).strip()
    nombre = f.f_code.co_name
    if nombre == "cuadro":
        return "subtítulo" if "(s," in linea else None          # en cuadro: fondo, figuras y sombras no cuentan
    return {"_golpe_en": "golpe", "_dibuja_figura_escena": "rótulo de personaje" if "(r," in linea else
            ("titular del gancho" if "(tit," in linea else None),
            "_columnas_en": "sello de la gráfica" if "im2" in linea else ("escudo" if "esc_" in linea else None),
            "_dibuja_escena": None, "encabezado": "cabecera" if "cab" in linea or "kick" in linea else "cifra",
            "_cierre": "cierre"}.get(nombre, nombre)


def _lista(im, crea=False):
    k = id(im)
    r = _reg.get(k)
    if r and r[0]() is im:
        return r[1]
    if not crea:
        return None
    _reg[k] = (weakref.ref(im), [])
    return _reg[k][1]


def _inter(a, b):
    x0, y0, x1, y1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    return (x0, y0, x1, y1) if x1 > x0 and y1 > y0 else None


def _anota(tipo, quien, a, b, frac):
    _hallazgos.append({"t": round(_t, 2), "tipo": tipo, "quien": quien, "a": a, "b": b, "tapado": round(frac, 2)})


def _comp(self, im, dest=(0, 0), source=(0, 0)):
    if not _activo or self.mode != "RGBA" or im.mode != "RGBA":
        return _orig_comp(self, im, dest, source)
    dx, dy = (dest[0], dest[1]) if len(dest) >= 2 else (0, 0)
    alfa = np.asarray(im.getchannel("A")) >= 96
    bb = im.getchannel("A").getbbox()
    previos = _lista(self, crea=True)
    if bb and alfa.any():
        caja = (dx + bb[0], dy + bb[1], dx + bb[2], dy + bb[3])
        quien = _quien()
        for p in previos:                                   # ¿lo nuevo tapa algo que ya estaba?
            q = _inter(caja, p["caja"])
            if not q or p.get("desde") is im:
                continue
            sub = alfa[q[1] - dy:q[3] - dy, q[0] - dx:q[2] - dx]
            area_p = max(1, (p["caja"][2] - p["caja"][0]) * (p["caja"][3] - p["caja"][1]))
            frac = float(sub.sum()) / area_p if p["clase"] == "texto" else float(sub.sum()) / max(1, p["px"])
            lim = TAPA_TEXTO if p["clase"] == "texto" else TAPA_CAPA
            if frac > lim and quien and quien != p["quien"]:
                _anota("choque", quien, p["quien"] + (f" «{p['texto']}»" if p.get("texto") else ""), "", frac)
        area = (bb[2] - bb[0]) * (bb[3] - bb[1])
        if quien and area < CAPA_MAX * self.width * self.height and (bb[2] - bb[0], bb[3] - bb[1]) != self.size:
            previos.append({"clase": "capa", "quien": quien, "caja": caja, "px": int(alfa.sum()), "desde": None})
        for p in _lista(im) or []:                          # los textos de lo que se pega suben con él
            c = p["caja"]
            previos.append(dict(p, caja=(c[0] + dx, c[1] + dy, c[2] + dx, c[3] + dy), desde=im))
    return _orig_comp(self, im, dest, source)


def _text(self, xy, text, fill=None, font=None, anchor=None, *a, **k):
    if _activo and str(text).strip():
        try:
            bb = self.textbbox(xy, text, font=font, anchor=anchor, *a, **{x: v for x, v in k.items()
                                                                         if x in ("spacing", "align", "stroke_width")})
            _lista(self._image, crea=True).append({"clase": "texto", "quien": f"texto «{str(text)[:24]}»",
                                                   "texto": str(text)[:24], "caja": tuple(int(v) for v in bb),
                                                   "desde": None})
        except Exception:
            pass
    return _orig_text(self, xy, text, fill, font, anchor, *a, **k)


_orig_line = ImageDraw.ImageDraw.line


def _line(self, xy, fill=None, width=0, *a, **k):
    """13-dic-2026 (fallo real: la raya discontinua de la gráfica cruzaba el «+3»): una raya que atraviesa un texto."""
    if _activo:
        try:
            pts = [(float(xy[i]), float(xy[i + 1])) for i in range(0, len(xy), 2)] if not isinstance(xy[0], (tuple, list)) \
                else [(float(x), float(y)) for x, y in xy]
            w = max(1, width) / 2
            caja = (min(x for x, _ in pts) - w, min(y for _, y in pts) - w, max(x for x, _ in pts) + w,
                    max(y for _, y in pts) + w)
            for p in _lista(self._image) or []:
                if p["clase"] != "texto":
                    continue
                c = p["caja"]
                # se mira el cuerpo del texto (sin los márgenes de la caja): la raya tiene que pasar POR la letra
                cuerpo = (c[0] + 2, c[1] + (c[3] - c[1]) * 0.2, c[2] - 2, c[3] - (c[3] - c[1]) * 0.15)
                q = _inter(caja, cuerpo)
                if q:
                    _anota("choque", "raya de la gráfica", p["quien"], "", 1.0)
        except Exception:
            pass
    return _orig_line(self, xy, fill, width, *a, **k)


def instala(tam):
    global _tam
    _tam = tam
    Image.Image.alpha_composite = _comp
    ImageDraw.ImageDraw.text = _text
    ImageDraw.ImageDraw.line = _line


def empieza(t):
    global _activo, _t
    _activo, _t = True, t
    _reg.clear()


def termina(fr):
    """Fin del fotograma: zonas de YouTube con lo que quedó en la imagen final."""
    global _activo
    _activo = False
    if fr.size != (1080, 1920):
        _reg.clear()
        return
    for p in _lista(fr) or []:
        c = p["caja"]
        if p["quien"] in ("cabecera",):
            continue
        abajo = c[3] > ZONA_ABAJO + 20
        dcha = c[2] > ZONA_DCHA[0] + 40 and c[1] < ZONA_DCHA[2] and c[3] > ZONA_DCHA[1]
        if abajo or dcha:
            _anota("zona_youtube", p["quien"], "abajo (título y canal)" if abajo else "derecha (botones)", "", 0)
    _reg.clear()


def hallazgos():
    return list(_hallazgos)


# ---------------------------------------------------------------- informe (después del render)
def _agrupa(lista):
    """Junta los hallazgos iguales y seguidos en tramos «del segundo a al b»."""
    out = {}
    for h in sorted(lista, key=lambda h: h["t"]):
        k = (h["tipo"], h["quien"], h["a"])
        tramos = out.setdefault(k, [])
        if tramos and h["t"] - tramos[-1][1] <= 0.4:
            tramos[-1][1] = h["t"]
            tramos[-1][2] = max(tramos[-1][2], h["tapado"])
        else:
            tramos.append([h["t"], h["t"], h["tapado"]])
    # lo que dura un solo instante (un golpe que cae desde grande y en 0,2 s ya está en su sitio) no cuenta
    return [{"tipo": k[0], "quien": k[1], "donde": k[2], "t0": a, "t1": b, "tapado": tp}
            for k, tr in out.items() for a, b, tp in tr if b - a >= 0.3]


def escenas_perdidas(S, plan):
    faltan = []
    hechas = [e["tipo"] for e in plan.get("escenas", [])]
    for e in S.get("escenas_dato") or []:
        if e.get("tipo") not in hechas:
            faltan.append(f"escena «{e.get('tipo')}» del guion no sale en el vídeo")
    golpes = {g["texto"] for g in plan.get("golpes", [])}
    for g in S.get("golpes") or []:
        if g.get("texto", "").upper() not in golpes:
            faltan.append(f"golpe «{g.get('texto')}» del guion no sale en el vídeo")
    return faltan


def contactos(mp4, plan, salida, marcas=()):
    """Hoja de contactos: un fotograma a mitad de cada escena y de cada golpe, con su segundo."""
    import subprocess
    import tempfile
    import imageio_ffmpeg
    from PIL import ImageFont
    FF = imageio_ffmpeg.get_ffmpeg_exe()
    momentos = [(0.7, "portada")]
    for e in plan.get("escenas", []):
        momentos.append(((e["t0"] + e["t1"]) / 2, e["tipo"]))
    for g in plan.get("golpes", []):
        momentos.append((g["t0"] + 0.5, g["texto"][:16]))
    momentos += [(h["t0"], "AVISO") for h in marcas]
    momentos = sorted({round(t, 1): s for t, s in momentos}.items())
    ancho, alto = 270, 480
    cols = 6
    filas = -(-len(momentos) // cols)
    hoja = Image.new("RGB", (cols * ancho, filas * (alto + 40)), (16, 18, 26))
    f = ImageFont.truetype(str(RAIZ / "fuentes" / "Inter-Bold.ttf"), 24) if (RAIZ / "fuentes" / "Inter-Bold.ttf").exists() \
        else ImageFont.load_default()
    d = ImageDraw.Draw(hoja)
    with tempfile.TemporaryDirectory() as tmp:
        for k, (t, etq) in enumerate(momentos):
            png = Path(tmp) / f"{k}.png"
            subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1",
                            str(png)], check=False)
            if not png.exists():
                continue
            im = Image.open(png).convert("RGB").resize((ancho, alto), Image.LANCZOS)
            x, y = (k % cols) * ancho, (k // cols) * (alto + 40)
            hoja.paste(im, (x, y + 40))
            dd = ImageDraw.Draw(hoja)
            # zonas de YouTube, en rojo fino, para ver de un vistazo lo que quedaría tapado
            s = ancho / 1080
            dd.rectangle((x, y + 40 + int(ZONA_ABAJO * s), x + ancho - 1, y + 40 + alto - 1), outline=(255, 60, 60))
            dd.rectangle((x + int(ZONA_DCHA[0] * s), y + 40 + int(ZONA_DCHA[1] * s), x + ancho - 1,
                          y + 40 + int(ZONA_DCHA[2] * s)), outline=(255, 60, 60))
            d.text((x + 8, y + 6), f"{t:5.1f}s  {etq}", font=f, fill=(255, 210, 0) if etq == "AVISO" else (235, 235, 240))
    hoja.save(salida, quality=88)
    return salida


def informe(fecha, n):
    sh = RAIZ / "dia" / fecha / "shorts"
    S = json.loads((sh / f"short_{n}.json").read_text(encoding="utf-8"))
    plan = json.loads((sh / f"short_{n}_plan.json").read_text(encoding="utf-8"))
    crudo = json.loads((sh / f"short_{n}_cajas.json").read_text(encoding="utf-8")) \
        if (sh / f"short_{n}_cajas.json").exists() else []
    avisos = _agrupa(crudo)
    rev = {"choques": [a for a in avisos if a["tipo"] == "choque"],
           "zonas_youtube": [a for a in avisos if a["tipo"] == "zona_youtube"],
           "escenas_perdidas": escenas_perdidas(S, plan)}
    (sh / f"short_{n}_revision_imagen.json").write_text(json.dumps(rev, ensure_ascii=False, indent=1), encoding="utf-8")
    contactos(sh / f"short_{n}.mp4", plan, sh / f"short_{n}_contactos.jpg", rev["choques"] + rev["zonas_youtube"])
    return rev


def en_llano(rev):
    out = []
    for c in rev["choques"]:
        out.append(f"· {c['t0']:.1f}-{c['t1']:.1f} s: {c['quien']} tapa {c['donde']} ({int(c['tapado'] * 100)} %)")
    for z in rev["zonas_youtube"]:
        out.append(f"· {z['t0']:.1f}-{z['t1']:.1f} s: {z['quien']} queda {z['donde']}: YouTube lo tapa")
    out += [f"· {x}" for x in rev["escenas_perdidas"]]
    return "\n".join(out) or "· sin fallos de imagen"


if __name__ == "__main__":
    r = informe(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "1")
    print(en_llano(r))
