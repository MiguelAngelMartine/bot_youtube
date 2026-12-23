"""FICHAS Y MAPAS ANIMADOS CON EL GRAFISMO DEL CANAL (17-dic-2026, prueba del usuario: «animaciones con la noticia que se
cuenta»; «todo tiene que estar bien integrado y fluido»). La primera prueba (objetos de FLUX recortados, con borde de
pegatina) se descartó: «no queda nada profesional, las imágenes quedan muy raras». Ahora todo es grafismo de informativo,
dibujado por código, sin IA:

  - la MISMA tarjeta que las escenas de cifra (azul marino, filo amarillo, rótulo en rojo), en el mismo sitio y con la
    misma entrada; presentador.py la compone igual que una cifra;
  - iconos de línea de Tabler Icons (MIT, gratis; Imagenes/Iconos/*.svg) en amarillo, que se trazan solos al entrar;
  - textos que entran deslizando y sellos que caen como los de las listas.

En `escenas_dato` del guion:
  {"tipo": "ficha", "desde": "se planta con el móvil", "hasta": "Sarah Santaolalla", "rotulo": "EN LA PUERTA DE SU TRABAJO",
   "icono": "device-mobile", "rec": true,
   "texto": "LA CULPA: UN TACÓN", "texto_cuando": "culpa",
   "sello": {"texto": "SIN DECLARAR", "cuando": "de momento"}}
  {"tipo": "mapa", "desde": "a menos de 500 metros", "hasta": "por lo visto sí", "rotulo": "NO PUEDE ACERCARSE A SU CASA",
   "radio": "500 M", "centro": "SU CASA", "fuera": "SU TRABAJO", "fuera_cuando": "Al trabajo"}
"""
from __future__ import annotations

import math
import random
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

RAIZ = Path(__file__).parent
ICONOS = RAIZ / "Imagenes" / "Iconos"
TIPOS = ("ficha", "mapa", "logro", "cuenta", "camino", "verifica", "reloj", "jarra", "gato", "papel")
PANEL = (940, 720)                                    # el mismo tamaño que la tarjeta de cifra
NAVY = (10, 14, 28)
AMARILLO, ROJO, BLANCO = (255, 205, 0), (200, 16, 46), (255, 255, 255)
SS = 2                                                # supermuestreo de los trazos (bordes limpios)


def _P():
    import presentador as P
    return P


def _ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def _muelle(x):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    return 1 - math.exp(-7.0 * x) * math.cos(5.0 * x)


# ---------------------------------------------------------------- iconos de línea (SVG de Tabler → trazos)
def _trazos(nombre):
    """Polilíneas del icono en coordenadas 0-24 (la rejilla de Tabler)."""
    from svg.path import Close, Move, parse_path
    raiz = ET.parse(ICONOS / f"{nombre}.svg").getroot()
    polis = []
    for el in raiz.iter():
        tag = el.tag.split("}")[-1]
        if el.get("stroke") == "none":
            continue
        if tag == "path":
            actual = []
            for seg in parse_path(el.get("d", "")):
                if isinstance(seg, Move):
                    if len(actual) > 1:
                        polis.append(actual)
                    actual = [seg.end]
                    continue
                n = 1 if type(seg).__name__ in ("Line", "Close") else 14
                if not actual:
                    actual = [seg.start]
                actual += [seg.point(k / n) for k in range(1, n + 1)]
                if isinstance(seg, Close) and len(actual) > 1:
                    polis.append(actual)
                    actual = []
            if len(actual) > 1:
                polis.append(actual)
        elif tag == "line":
            polis.append([complex(float(el.get("x1")), float(el.get("y1"))),
                          complex(float(el.get("x2")), float(el.get("y2")))])
        elif tag in ("circle", "ellipse"):
            cx, cy = float(el.get("cx")), float(el.get("cy"))
            rx = float(el.get("r") or el.get("rx"))
            ry = float(el.get("r") or el.get("ry"))
            polis.append([complex(cx + rx * math.cos(a), cy + ry * math.sin(a))
                          for a in (2 * math.pi * k / 40 for k in range(41))])
        elif tag == "rect":
            x, y, w, h = (float(el.get(k, 0)) for k in ("x", "y", "width", "height"))
            polis.append([complex(x, y), complex(x + w, y), complex(x + w, y + h), complex(x, y + h), complex(x, y)])
        elif tag in ("polyline", "polygon"):
            nums = [float(v) for v in re.findall(r"-?\d*\.?\d+", el.get("points", ""))]
            pts = [complex(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]
            polis.append(pts + (pts[:1] if tag == "polygon" else []))
    return polis


def _largo(poli):
    return sum(abs(b - a) for a, b in zip(poli, poli[1:]))


def icono(nombre, tam, p=1.0, color=AMARILLO, grosor=1.6):
    """El icono a `tam` px, trazado hasta la fracción p (0-1) de su recorrido: se dibuja solo, como a mano."""
    polis = _trazos(nombre)
    total = sum(max(_largo(x), 0.05) for x in polis) or 1
    k = tam * SS / 24
    g = max(2, int(grosor * k))
    im = Image.new("RGBA", (tam * SS, tam * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    resto = total * min(max(p, 0.0), 1.0)
    for poli in polis:
        if resto <= 0:
            break
        pts = [poli[0]]
        for a, b in zip(poli, poli[1:]):
            l_ = abs(b - a)
            if l_ >= resto:
                pts.append(a + (b - a) * (resto / l_ if l_ else 1))
                resto = 0
                break
            pts.append(b)
            resto -= l_
        resto -= 0.05 if _largo(poli) < 0.05 else 0
        xy = [(z.real * k, z.imag * k) for z in pts]
        if len(xy) > 1:
            d.line(xy, fill=color + (255,), width=g, joint="curve")
        for x_, y_ in (xy[0], xy[-1]):               # puntas redondeadas
            d.ellipse((x_ - g / 2, y_ - g / 2, x_ + g / 2, y_ + g / 2), fill=color + (255,))
    return im.resize((tam, tam), Image.LANCZOS)


# ---------------------------------------------------------------- piezas de la tarjeta
def _tarjeta(rotulo):
    """La tarjeta de las escenas de cifra (presentador._panel_cifra) sin número: fondo, filo y rótulo rojo."""
    P = _P()
    W_, H_ = PANEL
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 40, fill=NAVY + (238,), outline=AMARILLO + (255,), width=5)
    rot = (rotulo or "").upper()
    if rot:
        tam = 54
        f = P.fuente("Inter-Black.ttf", tam)
        while f.getlength(rot) > W_ - 140 and tam > 30:
            tam -= 2
            f = P.fuente("Inter-Black.ttf", tam)
        w = int(f.getlength(rot)) + 60
        d.rounded_rectangle(((W_ - w) // 2, 44, (W_ + w) // 2, 44 + tam + 34), 18, fill=ROJO + (255,))
        d.text((W_ / 2, 44 + (tam + 34) / 2), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    return im


def _pastilla(texto, tam=40, fondo=NAVY + (240,), color=BLANCO + (255,)):
    f = _P().fuente("Inter-Black.ttf", tam)
    w = int(f.getlength(texto)) + 40
    h = tam + 28
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=fondo)
    d.text((w / 2, h / 2), texto, font=f, fill=color, anchor="mm")
    return im


def _sello(texto):
    """Sello rojo macizo con letras blancas, algo girado: se lee bien sobre el azul de la tarjeta."""
    f = _P().fuente("Inter-Black.ttf", 92)
    w, h = int(f.getlength(texto)) + 90, 150
    out = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    ImageDraw.Draw(out).rounded_rectangle((20, 28, w + 20, h + 28), 20, fill=(0, 0, 0, 150))
    out = out.filter(ImageFilter.GaussianBlur(10))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=(214, 22, 40, 250), outline=BLANCO + (255,), width=8)
    d.text((w / 2, h / 2 + 2), texto, font=f, fill=BLANCO + (255,), anchor="mm")
    out.alpha_composite(im, (20, 20))
    return out.rotate(-8, resample=Image.BICUBIC, expand=True)


def _pon(base, im, cx, cy, k=1.0, alfa=1.0):
    if k != 1.0:
        im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    if alfa < 1.0:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v: int(v * alfa)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def _plano(caja, seed=7):
    """Plano de calles en los tonos del canal (manzanas azul oscuro, calles más claras), sin ningún texto."""
    x0, y0, x1, y1 = caja
    W, H = x1 - x0, y1 - y0
    rnd = random.Random(seed)
    im = Image.new("RGBA", (W, H), (34, 44, 72, 255))
    d = ImageDraw.Draw(im)
    xs, ys = [-20], [-20]
    while xs[-1] < W:
        xs.append(xs[-1] + rnd.randint(95, 140))
    while ys[-1] < H:
        ys.append(ys[-1] + rnd.randint(80, 120))
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            col = (26, 52, 52, 255) if rnd.random() < 0.08 else (20, 27, 48, 255)
            d.rounded_rectangle((xs[i] + 9, ys[j] + 9, xs[i + 1] - 9, ys[j + 1] - 9), 6, fill=col)
    d.line((0, H * 0.22, W, H * 0.80), fill=(58, 72, 108, 255), width=20)   # dos avenidas
    d.line((W * 0.18, H, W * 0.62, 0), fill=(58, 72, 108, 255), width=15)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - 1), 26, fill=255)
    im.putalpha(m)
    return im


def _alfiler(tam=70, color=ROJO):
    s = SS * 2
    im = Image.new("RGBA", (tam * s, int(tam * 1.4) * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = tam * s / 2
    d.polygon([(r * 0.28, r * 1.3), (r * 1.72, r * 1.3), (r, tam * 1.38 * s)], fill=color + (255,))
    d.ellipse((0, 0, tam * s, tam * s), fill=color + (255,), outline=BLANCO + (255,), width=4 * s)
    d.ellipse((r - r * 0.36, r - r * 0.36, r + r * 0.36, r + r * 0.36), fill=BLANCO + (255,))
    return im.resize((tam, int(tam * 1.4)), Image.LANCZOS)


# ---------------------------------------------------------------- preparación y dibujo
def prepara(c, pal, busca, tono=""):
    """Piezas fijas y tiempos de la escena (a partir de las palabras dichas)."""
    a = busca(pal, c.get("desde", ""))
    desde_k = a[0] if a else 0

    def cuando(frase):
        h = busca(pal, frase, desde_k) if frase else None
        return pal[h[0]][1] if h else None

    if c["tipo"] == "logro":
        return {}
    if c["tipo"] == "papel":                          # 18-dic-2026: cuándo se escribe cada renglón y cuándo cae el sello
        t0_ = pal[desde_k][1] if pal else 0
        tl, ult = [], t0_ + 0.5
        for i_, x in enumerate(c.get("lineas") or []):
            tx = cuando(x.get("cuando", "")) if x.get("cuando") else None
            # 22-dic-2026 (el ensayo lo vio: papel en blanco 2-3 s): el primer renglón, en cuanto entra el papel
            ult = (t0_ + 0.25) if i_ == 0 else (tx if tx is not None and tx >= ult else ult + 0.6)
            tl.append(ult)
        e = {"t_lineas": tl}
        if c.get("sello"):
            e["t_sello"] = cuando(c["sello"].get("cuando", "")) or (tl[-1] + 0.8 if tl else t0_ + 1.5)
            e["sello_img"] = _sello(c["sello"]["texto"].upper())
        return e
    if c["tipo"] == "gato":                           # 18-dic-2026: cuándo revienta (texto) y cuánto dura el engorde
        t0_ = pal[desde_k][1] if pal else 0
        tt = cuando(c.get("texto_cuando", "")) if c.get("texto") else None
        return {"t_texto": tt, "t_lleno": (tt or t0_ + 4.0) - 0.3}
    if c["tipo"] == "jarra":                          # 18-dic-2026: cuándo cae el sello y cuándo entra el texto
        t0_ = pal[desde_k][1] if pal else 0
        ts = cuando((c.get("sello") or {}).get("cuando", ""))
        e = {"t_lleno": t0_ + 1.5}
        if c.get("sello"):
            e["t_sello"] = max(ts or 0.0, t0_ + 1.5)
            e["sello_img"] = _sello(c["sello"]["texto"].upper())
        if c.get("texto"):
            e["t_texto"] = cuando(c.get("texto_cuando", "")) or t0_ + 2.2
        return e
    if c["tipo"] == "reloj":                          # 18-dic-2026: cuándo se enciende lo que falta y su texto
        tt = cuando(c.get("texto_cuando", "")) if c.get("texto") else None
        return {"t_texto": tt}
    if c["tipo"] == "camino":                         # 18-dic-2026: el instante en que se llega a cada parada
        t0_ = pal[desde_k][1] if pal else 0
        ts, ult = [], t0_
        for x in c.get("paradas") or []:
            tx = cuando(x.get("cuando", ""))
            ult = tx if tx is not None and tx >= ult else ult + 0.8
            ts.append(ult)
        return {"t_paradas": ts, "t_inicio": t0_, "t_zoom": cuando(c.get("zoom_cuando", "")),
                **_camino_fijo(len(ts))}
    if c["tipo"] == "verifica":                       # 18-dic-2026: cuándo se tacha la palabra y cuándo cae el sello
        ob = c.get("objetivo") or {}
        e = {"t_obj": cuando(ob.get("cuando", "")) if ob else None}
        if ob and e["t_obj"] is None:
            e["t_obj"] = (pal[desde_k][1] if pal else 0) + 0.8
        if c.get("sello"):
            e["t_sello"] = cuando(c["sello"].get("cuando", ""))
            e["sello_img"] = _sello(c["sello"]["texto"].upper())
        return e
    if c["tipo"] == "cuenta":                         # los instantes de cada paso de la cuenta atrás y del sello
        t0_ = pal[desde_k][1] if pal else 0
        ts, ult = [], t0_
        for x in c.get("pasos") or []:
            tx = cuando(x.get("cuando", ""))
            ult = tx if tx is not None and tx >= ult else ult
            ts.append(ult)
        e = {"t_pasos": ts}
        if c.get("sello"):
            e["t_sello"] = cuando(c["sello"].get("cuando", ""))
            e["sello_img"] = _sello(c["sello"]["texto"].upper())
        return e
    e = {"base": _tarjeta(c.get("rotulo", ""))}
    if c["tipo"] == "mapa":
        e["caja"] = (40, 150, PANEL[0] - 40, PANEL[1] - 40)
        e["plano"] = _plano(e["caja"])
        e["casa"] = icono("home", 60, color=NAVY, grosor=2.2)
        e["pin"] = _alfiler()
        e["et_radio"] = _pastilla(c.get("radio", ""), 42, fondo=AMARILLO + (255,), color=NAVY + (255,))
        e["et_centro"] = _pastilla(c.get("centro", ""), 32)
        e["et_fuera"] = _pastilla(c.get("fuera", ""), 32, fondo=ROJO + (255,))
        e["t_fuera"] = cuando(c.get("fuera_cuando", ""))
        return e
    e["t_texto"] = cuando(c.get("texto_cuando", "")) if c.get("texto") else None
    if c.get("texto") and e["t_texto"] is None:
        e["t_texto"] = (pal[desde_k][1] if pal else 0) + 0.9
    if c.get("sello"):
        e["sello_img"], e["t_sello"] = _sello(c["sello"]["texto"].upper()), cuando(c["sello"].get("cuando", ""))
    return e


LOGRO = (1010, 720)


def _cifra_txt(valor, frac):
    """«1.333» contando: el número en el instante frac (0-1), con el punto de los miles."""
    import re as _re
    if not _re.fullmatch(r"[\d.]+", str(valor).strip()):   # «8-0» y similares: se muestran tal cual, sin contar
        return str(valor)
    v = _re.sub(r"[^\d]", "", str(valor))
    n = int(round(int(v) * _ease(frac)))
    return f"{n:,}".replace(",", ".")


def _logro(e, t):
    """17-dic-2026 (el usuario: «se ven muchos datos pero no tienen impacto… te vas perdiendo»): UN logro a pantalla
    completa, como en un videojuego. Barra «LOGRO DESBLOQUEADO n/total» con trofeo que cae de arriba, la cifra gigante que
    cuenta, el texto debajo y «+100» al terminar. Con "bloqueado": true, el logro que nadie consigue: gris, candado, «0».
      {"tipo": "logro", "desde", "hasta", "n": 1, "total": 3, "cifra": "78", "texto": "JORNADAS SIN PENALTI EN CONTRA",
       "detalle": "Con uno menos: 471", "fuente": "Fútbolgate"}"""
    P = _P()
    W_, H_ = LOGRO
    dt = t - e["t0"]
    bloq = bool(e.get("bloqueado"))
    acento = (150, 156, 175) if bloq else AMARILLO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(pan)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,), outline=acento + (255,), width=6)
    # la barra del logro cae desde arriba con rebote
    q = _muelle(min(1.0, dt / 0.35))
    yb = int(-150 * (1 - q)) + 34
    barra = Image.new("RGBA", (W_ - 60, 118), (0, 0, 0, 0))
    db = ImageDraw.Draw(barra)
    db.rounded_rectangle((0, 0, W_ - 61, 117), 30, fill=acento + (255,))
    db.ellipse((14, 9, 114, 109), fill=NAVY + (255,))
    if "_ic" not in e:
        e["_ic"] = icono("lock" if bloq else "trophy", 66, color=acento, grosor=2.2)
    barra.alpha_composite(e["_ic"], (31, 26))
    fb = P.fuente("Inter-Black.ttf", 50)
    db.text((140, 59), "LOGRO BLOQUEADO" if bloq else "LOGRO DESBLOQUEADO", font=fb, fill=NAVY + (255,), anchor="lm")
    if e.get("n") and e.get("total"):
        db.text((W_ - 90, 59), f"{e['n']}/{e['total']}", font=P.fuente("Inter-Black.ttf", 44), fill=NAVY + (255,),
                anchor="rm")
    pan.alpha_composite(barra, (30, max(0, yb)) if yb >= 0 else (30, 0))
    # la cifra gigante, contando
    fr = min(1.0, max(0.0, dt - 0.3) / 0.9)
    txt = "0" if bloq else _cifra_txt(e.get("cifra", ""), fr)
    tam = 250
    fc = P.fuente("Inter-Black.ttf", tam)
    fin = "0" if bloq else _cifra_txt(e.get("cifra", ""), 1.0)
    while fc.getlength(fin) > W_ - 120 and tam > 120:
        tam -= 10
        fc = P.fuente("Inter-Black.ttf", tam)
    k = 1.0
    dl = dt - 1.2                                      # al llegar, la cifra rebota (crece y vuelve)
    if 0 <= dl < 0.3 and not bloq:
        k = 1.0 + 0.1 * math.sin(math.pi * dl / 0.3) * (1 - dl / 0.3)
    if dt >= 0.3 or bloq:
        num = Image.new("RGBA", (W_, tam + 60), (0, 0, 0, 0))
        ImageDraw.Draw(num).text((W_ / 2, (tam + 60) / 2), txt, font=fc, fill=acento + (255,), anchor="mm")
        if k != 1.0:
            num = num.resize((int(num.width * k), int(num.height * k)), Image.LANCZOS)
        pan.alpha_composite(num, (int((W_ - num.width) / 2), int(330 - num.height / 2)))
    # el texto debajo, en una o dos líneas
    if dt >= 0.5:
        a_ = min(1.0, (dt - 0.5) / 0.2)
        tx = str(e.get("texto", "")).upper()
        tt = 62
        ft = P.fuente("Inter-Black.ttf", tt)
        while len(P.envuelve(tx, ft, W_ - 100)) > 2 and tt > 36:
            tt -= 2
            ft = P.fuente("Inter-Black.ttf", tt)
        lineas = P.envuelve(tx, ft, W_ - 100)[:2]
        for i_, l_ in enumerate(lineas):
            d.text((W_ / 2, 545 + (i_ - (len(lineas) - 1) / 2) * tt * 1.1), l_, font=ft,
                   fill=BLANCO + (int(255 * a_),), anchor="mm")
        if e.get("detalle"):
            d.text((W_ / 2, 650), str(e["detalle"]), font=P.fuente("Inter-Bold.ttf", 38),
                   fill=(190, 196, 214, int(255 * a_)), anchor="mm")
    if not bloq and dt >= 1.2:                         # «+100» que sube al terminar de contar
        qp = min(1.0, (dt - 1.2) / 0.35)
        d.text((W_ - 50, 200 + int(20 * (1 - _ease(qp)))), "+100", font=P.fuente("Inter-Black.ttf", 56),
               fill=(40, 200, 90, int(255 * qp)), anchor="rm")
    if e.get("fuente"):
        d.text((W_ / 2, H_ - 30), f"Fuente: {e['fuente']}", font=P.fuente("Inter-SemiBold.ttf", 26),
               fill=(160, 166, 186, 255), anchor="mm")
    return pan


def _cuenta(e, t):
    """17-dic-2026 (Short de Tebas: «20 denuncias, 5 al TAD, 3 expedientes, 1 sanción»): cuenta atrás que va cayendo. Cada
    paso entra de golpe (grande, se encoge y tiembla) con su texto debajo; abajo, el recorrido con los pasos anteriores
    tachados en rojo; al final, el sello. {"tipo": "cuenta", "desde", "hasta", "rotulo", "pasos": [{"cifra", "texto",
    "cuando"}…], "sello": {"texto", "cuando"}, "fuente"}"""
    P = _P()
    W_, H_ = LOGRO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(pan)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,), outline=AMARILLO + (255,), width=6)
    rot = (e.get("rotulo") or "").upper()
    if rot:
        f = P.fuente("Inter-Black.ttf", 50)
        w = int(f.getlength(rot)) + 60
        d.rounded_rectangle(((W_ - w) // 2, 34, (W_ + w) // 2, 116), 20, fill=ROJO + (255,))
        d.text((W_ / 2, 75), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    pasos, ts = e.get("pasos") or [], e.get("t_pasos") or []
    k = max([i for i, tt in enumerate(ts) if t >= tt] or [0])
    paso, dt = pasos[k] if pasos else {}, t - (ts[k] if ts else e["t0"])
    # la cifra del paso: entra grande y cae a su sitio con un temblor
    q = min(1.0, max(0.0, dt) / 0.16)
    esc = 1.8 - 0.8 * _ease(q)
    tb = 10 * math.sin(dt * 60) * (1 - (dt - 0.16) / 0.3) if 0.16 <= dt < 0.46 else 0
    final = k == len(pasos) - 1
    col = ROJO if final else AMARILLO
    # 23-dic-2026 (fallo real: «200 M€» se salía del panel por los dos lados): la cifra encoge hasta caber, con el
    # tamaño de la cifra más ancha para que todos los pasos vayan igual
    tam_c = 280
    fc = P.fuente("Inter-Black.ttf", tam_c)
    ancho_max = max([fc.getlength(str(x.get("cifra", ""))) for x in pasos] or [0])
    if ancho_max > W_ - 110:
        tam_c = max(120, int(tam_c * (W_ - 110) / ancho_max))
        fc = P.fuente("Inter-Black.ttf", tam_c)
    num = Image.new("RGBA", (W_, 320), (0, 0, 0, 0))
    ImageDraw.Draw(num).text((W_ / 2, 160), str(paso.get("cifra", "")), font=fc, fill=col + (255,), anchor="mm")
    num = num.resize((int(W_ * esc), int(320 * esc)), Image.LANCZOS)
    num.putalpha(num.getchannel("A").point(lambda v: int(v * min(1.0, q * 1.5))))
    dx_s = 0
    if e.get("t_sello") is not None and t >= e["t_sello"]:   # con el sello, la cifra se aparta a la izquierda
        dx_s = -230 * _ease((t - e["t_sello"]) / 0.2)
    pan.alpha_composite(num, (int((W_ - num.width) / 2 + tb + dx_s), int(320 - num.height / 2)))
    tx = str(paso.get("texto", "")).upper()
    ft = P.fuente("Inter-Black.ttf", 58)
    while ft.getlength(tx) > W_ - 100 and ft.size > 34:
        ft = P.fuente("Inter-Black.ttf", ft.size - 2)
    d.text((W_ / 2, 500), tx, font=ft, fill=BLANCO + (int(255 * min(1.0, dt / 0.2)) if dt > 0 else 0,), anchor="mm")
    # el recorrido: 20 › 5 › 3 › 1, con los pasos ya superados tachados
    fr = P.fuente("Inter-Black.ttf", 50)
    piezas = [str(x.get("cifra", "")) for x in pasos]
    sep = "  ›  "
    total = sum(fr.getlength(x) for x in piezas) + fr.getlength(sep) * (len(piezas) - 1)
    x = (W_ - total) / 2
    for i, pz in enumerate(piezas):
        visto = i <= k
        c_ = (AMARILLO if i == k else (120, 126, 150)) if visto else (55, 60, 80)
        d.text((x, 610), pz, font=fr, fill=c_ + (255,), anchor="lm")
        wpz = fr.getlength(pz)
        if i < k:                                      # superado: raya roja
            d.line((x - 6, 612, x + wpz + 6, 606), fill=ROJO + (255,), width=7)
        x += wpz
        if i < len(piezas) - 1:
            d.text((x, 610), sep, font=fr, fill=(55, 60, 80, 255), anchor="lm")
            x += fr.getlength(sep)
    if e.get("t_sello") is not None and t >= e["t_sello"]:   # el sello cae grande, se estampa y tiembla
        qs = min(1.0, (t - e["t_sello"]) / 0.18)
        dl = t - e["t_sello"] - 0.18
        tb2 = 9 * math.sin(dl * 60) * (1 - dl / 0.3) if 0 <= dl < 0.3 else 0
        _pon(pan, e["sello_img"], W_ / 2 + 150 + tb2, 320, k=(2.0 - 1.25 * _ease(qs)), alfa=min(1.0, qs * 1.6))
    if e.get("fuente"):
        d.text((W_ / 2, H_ - 30), f"Fuente: {e['fuente']}", font=P.fuente("Inter-SemiBold.ttf", 26),
               fill=(160, 166, 186, 255), anchor="mm")
    return pan


CAMINO = (1010, 740)                                  # tamaño del panel de «verifica»
CAMINO_V = (1010, 810)                                # 18-dic-2026 (v2): el camino sube justo bajo el subtítulo y crece
PASO_C, X_C, INICIO_C = 330, (165, 345), (255, 330)   # mundo del camino: distancia entre paradas, zigzag y salida
CABEZA_C = 0.46                                       # a qué altura del panel va el coche (la cámara lo sigue)


def _bezier(a, b, n=48):
    (x0, y0), (x1, y1) = a, b
    dy = (y0 - y1) * 0.5
    pts = []
    for i in range(n + 1):
        u = i / n
        a_, b_, c_, d_ = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        pts.append((a_ * x0 + b_ * x0 + c_ * x1 + d_ * x1, a_ * y0 + b_ * (y0 - dy) + c_ * (y1 + dy) + d_ * y1))
    return pts


def _camino_fijo(n):
    """El camino en coordenadas de «mundo» (la parada 0 en y=0 y las siguientes hacia arriba, en zigzag); la cámara
    lo recorre y al final se aleja para verlo entero."""
    nodos = [(X_C[k % 2], -k * PASO_C) for k in range(n)]
    tramos, prev = [], INICIO_C
    for nd in nodos:
        tramos.append(_bezier(prev, nd))
        prev = nd
    return {"nodos": nodos, "tramos": tramos}


def _carretera(d, pts, alfa=255, k=1.0):
    """Asfalto con arcén blanco y la línea discontinua amarilla del centro (coordenadas ya en supermuestreo)."""
    if len(pts) < 2:
        return
    d.line(pts, fill=(235, 238, 245, alfa), width=max(4, int(84 * k * SS)), joint="curve")
    d.line(pts, fill=(48, 54, 80, alfa), width=max(3, int(70 * k * SS)), joint="curve")
    acum, on = 0.0, True
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        acum += math.hypot(xb - xa, yb - ya)
        if on:
            d.line(((xa, ya), (xb, yb)), fill=AMARILLO + (alfa,), width=max(2, int(6 * k * SS)))
        if acum > 26 * k * SS:
            acum, on = 0.0, not on


def _lineas(texto, f, ancho):
    out, cur = [], ""
    for w in texto.split():
        prueba = (cur + " " + w).strip()
        if cur and f.getlength(prueba) > ancho:
            out.append(cur)
            cur = w
        else:
            cur = prueba
    return out + ([cur] if cur else [])


def _etiqueta_parada(x, activo):
    """Cartel grande de la parada (se lee en el móvil): año en amarillo, qué pasó en blanco, el detalle en gris."""
    P = _P()
    w = 600
    fa, ft, fd = P.fuente("Inter-Black.ttf", 46), P.fuente("Inter-Black.ttf", 42), P.fuente("Inter-SemiBold.ttf", 29)
    tit = _lineas(str(x.get("texto", "")).upper(), ft, w - 60)[:2]
    det = _lineas(str(x.get("detalle", "")), fd, w - 60)[:2]
    h = 30 + 62 + 16 + 50 * len(tit) + (8 + 36 * len(det) if det else 0) + 24
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=(24, 32, 58, 248),
                        outline=(AMARILLO if activo else (70, 78, 110)) + (255,), width=5 if activo else 2)
    d.rounded_rectangle((0, 0, 14, h - 1), 7, fill=ROJO + (255,))
    ano = str(x.get("ano", ""))
    wa = int(fa.getlength(ano)) + 34
    d.rounded_rectangle((34, 30, 34 + wa, 92), 12, fill=AMARILLO + (255,))
    d.text((34 + wa / 2, 61), ano, font=fa, fill=NAVY + (255,), anchor="mm")
    y = 108
    for ln in tit:
        d.text((34, y), ln, font=ft, fill=BLANCO + (255,))
        y += 50
    y += 8
    for ln in det:
        d.text((34, y), ln, font=fd, fill=(178, 185, 208, 255))
        y += 36
    return im


def _resumen_parada(x):
    """La parada en una línea, para el plano general final: «2014  LA FIFA PROHÍBE FICHAR AL BARÇA»."""
    P = _P()
    fa, ft = P.fuente("Inter-Black.ttf", 40), P.fuente("Inter-Black.ttf", 36)
    ano, tit = str(x.get("ano", "")), str(x.get("corto") or x.get("texto", "")).upper()
    wa = int(fa.getlength(ano)) + 24
    while ft.size > 24 and ft.getlength(tit) > 800 - wa - 40:
        ft = P.fuente("Inter-Black.ttf", ft.size - 1)
    w = wa + int(ft.getlength(tit)) + 44
    im = Image.new("RGBA", (w, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 69), 16, fill=(24, 32, 58, 245))
    d.rounded_rectangle((7, 7, 7 + wa, 62), 11, fill=AMARILLO + (255,))
    d.text((7 + wa / 2, 35), ano, font=fa, fill=NAVY + (255,), anchor="mm")
    d.text((wa + 24, 35), tit, font=ft, fill=BLANCO + (255,), anchor="lm")
    return im


def _avatar(nombre, tam=118):
    """El «estás aquí» del camino: la cara del protagonista en un círculo con aro amarillo y pico, como en un mapa."""
    P = _P()
    try:
        ruta = P.figura_de(nombre, P.catalogo()[2], {}) if nombre else None
    except Exception:
        ruta = None
    s = SS * 2
    T = tam * s
    out = Image.new("RGBA", (T + 8 * s, int(T * 1.28)), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    cx = out.width / 2
    d.polygon([(cx - T * 0.2, T * 0.86), (cx + T * 0.2, T * 0.86), (cx, T * 1.25)], fill=AMARILLO + (255,))
    d.ellipse((4 * s, 0, 4 * s + T, T), fill=AMARILLO + (255,))
    if ruta is not None:
        im = Image.open(ruta).convert("RGBA")
        bb = im.getchannel("A").getbbox() or (0, 0, im.width, im.height)
        ancho = bb[2] - bb[0]
        lado = int(ancho * 0.30)                       # la cabeza de una figura de cuerpo entero
        cxh = bb[0] + ancho * 0.5
        top = bb[1]
        cab = im.crop((int(cxh - lado / 2), top, int(cxh + lado / 2), top + lado))
        fondo = Image.new("RGBA", cab.size, (34, 44, 72, 255))
        fondo.alpha_composite(cab)
        ti = T - 14 * s
        cara = fondo.resize((ti, ti), Image.LANCZOS)
        m = Image.new("L", (ti, ti), 0)
        ImageDraw.Draw(m).ellipse((0, 0, ti - 1, ti - 1), fill=255)
        out.paste(cara, (int(4 * s + 7 * s), 7 * s), m)
    return out.resize((out.width // s, out.height // s), Image.LANCZOS)


def _camino(e, t):
    """18-dic-2026 (Short de oro de Grada 47, «el buen camino de la ética»; v2 tras el visto bueno del usuario a la
    idea: «me gusta más, pero ¿se puede mejorar?»). La carretera ocupa el panel y la cámara la recorre: el protagonista
    (su cara en un marcador) conduce de parada en parada, llega cuando la voz la nombra, cae el mazo rojo y entra su
    cartel grande. Al final la cámara se aleja y se ve el camino entero, con todas las paradas en una línea.
    {"tipo": "camino", "desde", "hasta", "rotulo", "fuente", "quien", "zoom_cuando",
     "paradas": [{"ano", "texto", "corto", "detalle", "cuando"}…]}"""
    P = _P()
    W_, H_ = CAMINO_V
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    paradas, ts = e.get("paradas") or [], e.get("t_paradas") or []
    nodos, tramos = e["nodos"], e["tramos"]
    n = len(nodos)
    # dónde va el coche: sale al empezar la escena y llega a cada parada justo cuando se nombra
    hecho, cabeza = [], INICIO_C
    for k, tr in enumerate(tramos):
        tk = ts[k] if k < len(ts) else 1e9
        ini = e["t_inicio"] if k == 0 else max(ts[k - 1] + 0.8, tk - 1.3)   # conduce justo antes de llegar: mientras
        ini = min(ini, tk - 0.45)                                               # se habla de una parada, se queda en ella
        if t <= ini:
            break
        u = min(1.0, (t - ini) / max(0.3, tk - ini))
        u = u * u * (3 - 2 * u)                       # arranca y frena, como un coche
        m = max(2, int(round((len(tr) - 1) * u)) + 1)
        hecho += tr[:m]
        cabeza = tr[m - 1]
        if u < 1:
            break
    # la cámara: sigue al coche y, al final, se aleja hasta ver el camino entero
    tz = e.get("t_zoom")
    z = _ease((t - tz) / 1.0) if tz is not None and t >= tz else 0.0
    z = z * z * (3 - 2 * z) if z < 1 else 1.0
    cam = min(cabeza[1], 150.0)                      # al salir, el coche entra desde abajo; luego la cámara lo sigue
    s1, ox1, oy1 = 1.0, 0.0, H_ * CABEZA_C - cam
    y_arr, y_ab = nodos[-1][1] - 170, 120            # arriba, sitio para el marcador en la cima
    sf = min(0.5, (H_ - 175 - 40) / (y_ab - y_arr))
    ox2, oy2 = 120 - 255 * sf, 175 - y_arr * sf
    s = s1 + (sf - s1) * z
    ox, oy = ox1 + (ox2 - ox1) * z, oy1 + (oy2 - oy1) * z
    T = lambda p: (ox + p[0] * s, oy + p[1] * s)
    capa = Image.new("RGBA", (W_ * SS, H_ * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    esc = lambda pts: [(T(p)[0] * SS, T(p)[1] * SS) for p in pts]
    sigue = _bezier(nodos[-1], (X_C[n % 2], nodos[-1][1] - PASO_C))
    resto = [INICIO_C] + [p_ for tr in tramos for p_ in tr] + sigue
    _carretera(d, esc(resto), alfa=60, k=s)           # el camino que queda, en tenue (sigue más allá del final)
    _carretera(d, esc([(INICIO_C[0], INICIO_C[1] + 600), INICIO_C] + hecho), k=s)
    for k, nd in enumerate(nodos):                    # mazo rojo en cada parada alcanzada (rebota en el plano final)
        if k < len(ts) and t >= ts[k]:
            q = _muelle(min(1.0, (t - ts[k]) / 0.35))
            tp = (tz + 1.0 + 0.16 * k) if tz is not None else None
            pulso = 1 + 0.35 * math.sin(math.pi * min(1.0, (t - tp) / 0.3)) if tp is not None and tp <= t < tp + 0.3 else 1
            r = 54 * max(0.05, q) * max(s, 0.62) * pulso * SS
            X, Y = T(nd)
            d.ellipse((X * SS - r, Y * SS - r, X * SS + r, Y * SS + r), fill=ROJO + (255,),
                      outline=BLANCO + (255,), width=int(6 * max(s, 0.62) * SS))
    pan.alpha_composite(capa.resize((W_, H_), Image.LANCZOS))
    if "_mazo" not in e:
        e["_mazo"] = icono("gavel", 60, color=BLANCO, grosor=2.4)
    for k, nd in enumerate(nodos):
        if k < len(ts) and t >= ts[k] + 0.1:
            _pon(pan, e["_mazo"], *T(nd), k=max(s, 0.62))
    actual = max([k for k, tk in enumerate(ts) if t >= tk] or [-1])
    if z < 0.34:                                      # carteles grandes, al lado opuesto de la curva
        if "_et" not in e:
            e["_et"] = {}
        for k, nd in enumerate(nodos):
            if k < len(ts) and k < len(paradas) and t >= ts[k] + 0.15:
                clave = (k, k == actual)
                if clave not in e["_et"]:
                    e["_et"][clave] = _etiqueta_parada(paradas[k], k == actual)
                et = e["_et"][clave]
                q = _muelle(min(1.0, (t - ts[k] - 0.15) / 0.45))
                X, Y = T(nd)
                im = et if k == actual else et.copy()
                if k != actual:
                    im.putalpha(im.getchannel("A").point(lambda v: int(v * 0.55)))
                a = max(0.0, 1 - 3 * z)                 # se apartan enseguida para el plano general
                if a < 1:
                    im = im.copy()
                    im.putalpha(im.getchannel("A").point(lambda v, a=a: int(v * a)))
                # 19-dic-2026 (Short de Puigdemont: el cartel de 2018 se cortaba por la derecha y el de 2017 se salía
                # por abajo): el cartel cabe siempre en el panel; el de una parada anterior que ya no cabe, no sale
                x_ = int(min(395, W_ - im.width - 24))       # entra con fundido, sin deslizar (no asoma cortado),
                if q < 1:                                                         # sin asomar cortado por el borde
                    im = im.copy()
                    im.putalpha(im.getchannel("A").point(lambda v, f_=max(0.0, min(1.0, q * 1.6)): int(v * f_)))
                y_ = int(Y - 46)
                if y_ + im.height > H_ - 20:
                    if k != actual:
                        continue
                    y_ = H_ - 20 - im.height
                pan.alpha_composite(im, (x_, max(140, y_)))
    if z > 0:                                         # plano general: cada parada en una línea
        if "_res" not in e:
            e["_res"] = [_resumen_parada(x) for x in paradas]
        for k, nd in enumerate(nodos):
            if k < len(e["_res"]):
                X, Y = T(nd)
                _pon(pan, e["_res"][k], X + 60 + e["_res"][k].width / 2 + 40 * (1 - z), Y, alfa=z)
    if "_av" not in e:
        e["_av"] = _avatar(e.get("quien", ""))
    av = e["_av"]
    X, Y = T(cabeza)
    bote = 4 * math.sin(t * 9) if hecho and (actual < len(ts) - 1 or t < ts[-1]) else 0
    k_av = max(s, 0.6)
    _pon(pan, av, X, Y - av.height * 0.55 * k_av + bote, k=k_av)
    banda = Image.new("RGBA", (W_, 175), (0, 0, 0, 0))   # el camino pasa por debajo del rótulo, fundido
    bd = ImageDraw.Draw(banda)
    for y in range(175):
        bd.line((0, y, W_, y), fill=NAVY + (int(250 * min(1.0, (175 - y) / 70)),))
    pan.alpha_composite(banda)
    m = Image.new("L", (W_, H_), 0)                   # nada se sale del marco
    ImageDraw.Draw(m).rounded_rectangle((5, 5, W_ - 6, H_ - 6), 40, fill=255)
    pan.putalpha(ImageChops.multiply(pan.getchannel("A"), m))
    base = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    ImageDraw.Draw(base).rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,))
    base.alpha_composite(pan)
    pan = base
    ImageDraw.Draw(pan).rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, outline=AMARILLO + (255,), width=6)
    rot = (e.get("rotulo") or "").upper()             # el rótulo, encima de todo
    if rot:
        f = P.fuente("Inter-Black.ttf", 46)
        w = int(f.getlength(rot)) + 60
        d1 = ImageDraw.Draw(pan)
        d1.rounded_rectangle(((W_ - w) // 2, 30, (W_ + w) // 2, 104), 20, fill=ROJO + (255,))
        d1.text((W_ / 2, 67), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    if e.get("fuente"):
        ImageDraw.Draw(pan).text((W_ / 2, 128), f"Fuente: {e['fuente']}", font=P.fuente("Inter-SemiBold.ttf", 23),
                                 fill=(150, 156, 178, 255), anchor="mm")
    return pan


def _reloj(e, t):
    """18-dic-2026 (Short de oro de Grada 47, Endrick: «quiero tener minutos»): los minutos jugados contados en
    partidos enteros. La cifra cuenta hasta el total y, a la vez, se llenan relojes de 90' uno tras otro; el último
    se queda a medias y lo que le falta se enciende en rojo cuando entra el texto. {"tipo": "reloj", "desde", "hasta",
    "rotulo", "minutos": 260, "por_partido": 90, "texto": "NI TRES PARTIDOS ENTEROS", "texto_cuando", "fuente"}"""
    P = _P()
    W_, H_ = CAMINO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(pan)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,), outline=AMARILLO + (255,), width=6)
    rot = (e.get("rotulo") or "").upper()
    if rot:
        f = P.fuente("Inter-Black.ttf", 48)
        w = int(f.getlength(rot)) + 60
        d.rounded_rectangle(((W_ - w) // 2, 30, (W_ + w) // 2, 108), 20, fill=ROJO + (255,))
        d.text((W_ / 2, 69), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    total, pp = float(e.get("minutos", 0)), float(e.get("por_partido", 90))
    dt = t - e["t0"] - 0.35
    u = _ease(max(0.0, dt) / 3.2)
    m = total * u
    fc = P.fuente("Inter-Black.ttf", 150)
    num = f"{int(round(m))}'"
    lleg = dt - 3.2
    k_n = 1 + 0.1 * math.sin(math.pi * lleg / 0.3) * (1 - lleg / 0.3) if 0 <= lleg < 0.3 else 1
    capa_n = Image.new("RGBA", (W_, 190), (0, 0, 0, 0))
    ImageDraw.Draw(capa_n).text((W_ / 2, 95), num, font=fc, fill=AMARILLO + (255,), anchor="mm")
    _pon(pan, capa_n, W_ / 2, 215, k=k_n)
    d.text((W_ / 2, 312), "MINUTOS JUGADOS", font=P.fuente("Inter-Black.ttf", 34), fill=(178, 185, 208, 255), anchor="mm")
    n = max(1, math.ceil(total / pp))
    r = min(108, int((W_ - 120) / n / 2) - 18)
    cy = 452
    tt = e.get("t_texto")
    falta = tt is not None and t >= tt
    capa = Image.new("RGBA", (W_ * SS, H_ * SS), (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    for i in range(n):
        cx = W_ / 2 + (i - (n - 1) / 2) * (2 * r + 46)
        lleno = min(1.0, max(0.0, (m - i * pp) / pp))
        caja = ((cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS)
        dc.ellipse(caja, fill=(34, 44, 72, 255), outline=(90, 98, 130, 255), width=4 * SS)
        if lleno > 0:
            dc.pieslice(caja, -90, -90 + 360 * lleno, fill=AMARILLO + (255,))
        if falta and lleno < 1 and u >= 1:            # lo que le falta para el partido entero, en rojo
            q = _ease((t - tt) / 0.3)
            dc.pieslice(caja, -90 + 360 * lleno, -90 + 360 * lleno + 360 * (1 - lleno) * q, fill=ROJO + (255,))
        dc.ellipse(caja, outline=BLANCO + (255,), width=5 * SS)
    pan.alpha_composite(capa.resize((W_, H_), Image.LANCZOS))
    fl = P.fuente("Inter-Black.ttf", 30)
    for i in range(n):
        cx = W_ / 2 + (i - (n - 1) / 2) * (2 * r + 46)
        lleno = min(1.0, max(0.0, (m - i * pp) / pp))
        if lleno >= 1:
            d.text((cx, cy), f"{int(pp)}'", font=P.fuente("Inter-Black.ttf", 64), fill=NAVY + (255,), anchor="mm")
        d.text((cx, cy + r + 26), f"PARTIDO {i + 1}", font=fl, fill=(178, 185, 208, 255), anchor="mm")
        if falta and lleno < 1 and u >= 1:
            ft_ = f"-{int(round(pp * (1 - lleno)))}'"
            d.text((cx, cy), ft_, font=P.fuente("Inter-Black.ttf", 58), fill=NAVY + (255,), anchor="mm")
    if falta and e.get("texto"):
        q = min(1.0, (t - tt) / 0.16)
        if "_tx" not in e:
            e["_tx"] = _pastilla(e["texto"].upper(), 42, fondo=ROJO + (255,))
        _pon(pan, e["_tx"], W_ / 2, 655, k=1.6 - 0.6 * _ease(q), alfa=min(1.0, q * 1.6))
    if e.get("fuente"):
        d.text((W_ / 2, H_ - 18), f"Fuente: {e['fuente']}", font=P.fuente("Inter-SemiBold.ttf", 22),
               fill=(150, 156, 178, 255), anchor="mm")
    return pan


def _jarra(e, t):
    """18-dic-2026 (Short de Grada 47, «cerveza para todos» de Tebas): una jarra de cerveza dibujada que se llena
    desde abajo con burbujas, la espuma sube y rebosa por el borde, cae el sello y entra el remate.
    {"tipo": "jarra", "desde", "hasta", "fin_extra", "rotulo", "sello": {"texto", "cuando"}, "texto", "texto_cuando"}"""
    P = _P()
    W_, H_ = CAMINO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(pan)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,), outline=AMARILLO + (255,), width=6)
    rot = (e.get("rotulo") or "").upper()
    if rot:
        f = P.fuente("Inter-Black.ttf", 48)
        w = int(f.getlength(rot)) + 60
        d.rounded_rectangle(((W_ - w) // 2, 30, (W_ + w) // 2, 108), 20, fill=ROJO + (255,))
        d.text((W_ / 2, 69), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    dt = t - e["t0"] - 0.35
    u = _ease(max(0.0, dt) / 1.5)                     # nivel de la cerveza (0 vacía, 1 llena)
    cx, yt, yb, wt, wb = W_ / 2 - 30, 225, 590, 330, 250
    S = SS
    capa = Image.new("RGBA", (W_ * S, H_ * S), (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)

    def xs(y):                                         # bordes interiores del vaso a la altura y
        a = (y - yt) / (yb - yt)
        hw = (wt + (wb - wt) * a) / 2
        return cx - hw, cx + hw
    # asa a la derecha
    ax = cx + (wt + wb) / 4 + 6
    dc.rounded_rectangle(((ax - 10) * S, 300 * S, (ax + 95) * S, 510 * S), 60 * S, outline=(235, 240, 255, 200), width=22 * S)
    dc.rounded_rectangle(((ax - 10) * S, 300 * S, (ax + 95) * S, 510 * S), 60 * S, outline=NAVY + (255,), width=8 * S)
    # vidrio
    l0, r0 = xs(yt); l1, r1 = xs(yb)
    dc.polygon([(l0 * S, yt * S), (r0 * S, yt * S), (r1 * S, yb * S), (l1 * S, yb * S)], fill=(200, 215, 255, 34))
    # cerveza
    nivel = yb - (yb - yt - 18) * u
    if u > 0.01:
        for y in range(int(nivel), yb):
            a = (y - nivel) / max(1, yb - nivel)
            col = (int(250 - 40 * a), int(176 - 70 * a), int(28 - 10 * a), 255)
            l, r = xs(y)
            dc.line(((l + 6) * S, y * S, (r - 6) * S, y * S), fill=col, width=S)
        rnd = random.Random(3)                         # burbujas que suben
        for i in range(34):
            bx = rnd.uniform(-0.38, 0.38)
            ph = rnd.random()
            vel = rnd.uniform(0.35, 0.7)
            y = yb - 10 - ((ph + dt * vel) % 1.0) * (yb - yt)
            if y < nivel + 10:
                continue
            l, r = xs(y)
            x = cx + bx * (r - l)
            rr = rnd.uniform(2.5, 5.5)
            dc.ellipse(((x - rr) * S, (y - rr) * S, (x + rr) * S, (y + rr) * S), fill=(255, 236, 170, 200))
    # contorno del vaso y brillo
    dc.line([(l0 * S, yt * S), (l1 * S, yb * S), (r1 * S, yb * S), (r0 * S, yt * S)], fill=(235, 240, 255, 230), width=7 * S, joint="curve")
    dc.rounded_rectangle(((l1 - 6) * S, (yb - 4) * S, (r1 + 6) * S, (yb + 22) * S), 10 * S, fill=(235, 240, 255, 230))
    dc.line(((l0 + 28) * S, (yt + 50) * S, (l1 + 24) * S, (yb - 60) * S), fill=(255, 255, 255, 120), width=7 * S)
    # espuma: crece al final del llenado y rebosa
    fq = _ease((dt - 1.0) / 0.9)
    if fq > 0:
        alto = 26 + 54 * fq
        top = nivel - alto * 0.55
        l, r = xs(max(yt, nivel))
        rnd = random.Random(11)
        n = 9
        for i in range(n):
            x = l - 8 * fq + (r - l + 16 * fq) * (i + 0.5) / n
            rr = (r - l) / n * (0.75 + 0.25 * fq) + rnd.uniform(-4, 6)
            yy = top - 8 * fq * math.sin(i * 1.7 + 1)
            dc.ellipse(((x - rr) * S, (yy - rr * 0.9) * S, (x + rr) * S, (yy + rr * 0.9) * S), fill=(252, 250, 240, 255))
        dc.rectangle(((l + 4) * S, top * S, (r - 4) * S, (nivel + 8) * S), fill=(252, 250, 240, 255))
        gq = _ease((dt - 1.6) / 1.2)                   # chorretones por fuera del vaso
        for (fx, lg) in ((0.18, 170), (0.72, 110)):
            if gq <= 0:
                continue
            y0_ = top + 10
            x0_ = l + (r - l) * fx
            lado = -1 if fx < 0.5 else 1
            x0_ = (l - 4) if lado < 0 else (r + 4)
            y1_ = y0_ + lg * gq
            def xb(y):
                ll, rr_ = xs(min(yb, max(yt, y)))
                return (ll - 2) if lado < 0 else (rr_ + 2)
            pts = [(xb(y) * S, y * S) for y in range(int(y0_), int(y1_) + 1, 4)]
            if len(pts) > 1:
                dc.line(pts, fill=(252, 250, 240, 255), width=20 * S, joint="curve")
                xe, ye = pts[-1]
                dc.ellipse((xe - 11 * S, ye - 6 * S, xe + 11 * S, ye + 16 * S), fill=(252, 250, 240, 255))
    pan.alpha_composite(capa.resize((W_, H_), Image.LANCZOS))
    if e.get("t_sello") is not None and t >= e["t_sello"]:
        q = min(1.0, (t - e["t_sello"]) / 0.18)
        dl = t - e["t_sello"] - 0.18
        tb = 9 * math.sin(dl * 60) * (1 - dl / 0.3) if 0 <= dl < 0.3 else 0
        _pon(pan, e["sello_img"], W_ / 2 + 150 + tb, 450, k=(2.0 - 1.2 * _ease(q)) * 0.85, alfa=min(1.0, q * 1.6))
    if e.get("t_texto") is not None and t >= e["t_texto"] and e.get("texto"):
        q = min(1.0, (t - e["t_texto"]) / 0.16)
        if "_tx" not in e:
            e["_tx"] = _pastilla(e["texto"].upper(), 58, fondo=AMARILLO + (255,), color=NAVY + (255,))
        _pon(pan, e["_tx"], W_ / 2, 672, k=1.6 - 0.6 * _ease(q), alfa=min(1.0, q * 1.6))
    return pan


def _gato(e, t):
    """18-dic-2026 (Short de Grada 47, el gato de Laporta y el «gato gordo» de Negreira): un gato que engorda mientras
    corren los años y la cifra, respira, y al final tiembla a punto de reventar. {"tipo": "gato", "desde", "hasta",
    "rotulo", "anios": [2001, 2018], "cifra": 7.3, "unidad": "M€", "texto": "VA A REVENTAR", "texto_cuando"}"""
    P = _P()
    W_, H_ = CAMINO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(pan)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,), outline=AMARILLO + (255,), width=6)
    rot = (e.get("rotulo") or "").upper()
    if rot:
        f = P.fuente("Inter-Black.ttf", 48)
        w = int(f.getlength(rot)) + 60
        d.rounded_rectangle(((W_ - w) // 2, 30, (W_ + w) // 2, 108), 20, fill=ROJO + (255,))
        d.text((W_ / 2, 69), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    dt = t - e["t0"] - 0.2
    dur = max(1.0, e.get("t_lleno", e["t0"] + 4) - e["t0"] - 0.2)
    u = _ease(max(0.0, dt) / dur)
    tt = e.get("t_texto")
    revienta = tt is not None and t >= tt
    # 18-dic-2026 (el usuario: «tiene que ser la mascota real», «los iconos de gatos son muy cutres»): CAT, la mascota
    # real del Barça (recorte de su foto oficial, futbol/imagenes/Personajes/CAT.png), que se ensancha con los años
    if "_cat" not in e:
        im0 = Image.open(RAIZ / "futbol" / "imagenes" / "Personajes" / "CAT.png").convert("RGBA")
        k0 = 430 / im0.height
        e["_cat"] = im0.resize((int(im0.width * k0), 430), Image.LANCZOS)
        e["_sombra"] = e["_cat"].getchannel("A").point(lambda v: int(v * 0.55)).filter(ImageFilter.GaussianBlur(14))
    q0 = _muelle(min(1.0, dt / 0.5))
    resp = 1 + 0.025 * math.sin(dt * 6.0)
    tb, hin = 0.0, 1.0
    if revienta:
        q = t - tt
        hin = 1.08 + 0.05 * math.sin(q * 38)
        tb = 10 * math.sin(q * 55)
    sx = (0.85 + 0.75 * u) * resp * hin * max(0.05, q0)
    sy = (1.0 + 0.06 * u) * (2 - resp) * max(0.05, q0)
    cat = e["_cat"].resize((max(1, int(e["_cat"].width * sx)), max(1, int(e["_cat"].height * sy))), Image.LANCZOS)
    som = e["_sombra"].resize(cat.size)
    x0, y0 = int(W_ / 2 - cat.width / 2 + tb), int(640 - cat.height)
    pan.paste((0, 0, 0), (x0 + 16, y0 + 18), som)
    pan.alpha_composite(cat, (x0, y0))
    # años y cifra que corren
    a0, a1 = (e.get("anios") or [2001, 2018])[:2]
    anio = int(round(a0 + (a1 - a0) * u))
    fa = P.fuente("Inter-Black.ttf", 60)
    d = ImageDraw.Draw(pan)
    d.text((70, 160), str(anio), font=fa, fill=BLANCO + (255,), anchor="lm")
    d.text((70, 212), f"{anio - a0} AÑO" + ("" if anio - a0 == 1 else "S"), font=P.fuente("Inter-Black.ttf", 30), fill=(178, 185, 208, 255), anchor="lm")
    cifra = float(e.get("cifra", 0)) * u
    txt = f"{cifra:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".") + " " + e.get("unidad", "M€")
    fc = P.fuente("Inter-Black.ttf", 66)
    d.text((W_ - 70, 160), txt, font=fc, fill=AMARILLO + (255,), anchor="rm")
    d.text((W_ - 70, 212), "PAGADOS", font=P.fuente("Inter-Black.ttf", 30), fill=(178, 185, 208, 255), anchor="rm")
    if revienta and e.get("texto"):
        q = min(1.0, (t - tt) / 0.16)
        if "_tx" not in e:
            e["_tx"] = _pastilla(e["texto"].upper(), 56, fondo=ROJO + (255,))
        _pon(pan, e["_tx"], W_ / 2 + tb * 0.5, 650, k=1.7 - 0.7 * _ease(q), alfa=min(1.0, q * 1.6))
    return pan


def _papel(e, t):
    """18-dic-2026 (el usuario: «haz algo profesional»): un documento en papel (factura, auto judicial) que entra
    deslizando; cada renglón se escribe a máquina al decirse y al final cae el sello. {"tipo": "papel", "desde",
    "hasta", "cabecera": "FACTURA", "fecha": "30/11/2005", "lineas": [{"etiqueta": "CONCEPTO", "texto": "...",
    "cuando": "..."}], "sello": {"texto", "cuando"}, "pie": "Fuente: ..."}"""
    P = _P()
    W_, H_ = CAMINO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    dt = t - e["t0"]
    q = _ease(dt / 0.45)
    pw, ph = 900, 660
    if "_hoja" not in e:
        hoja = Image.new("RGBA", (pw, ph), (247, 244, 236, 255))
        d = ImageDraw.Draw(hoja)
        for y in range(ph):                            # papel con un leve degradado
            d.line([(0, y), (pw, y)], fill=(250 - y // 60, 247 - y // 60, 239 - y // 50, 255))
        d.rectangle([0, 0, pw, 96], fill=(232, 226, 212, 255))
        ff = P.fuente("CourierPrime-Regular.ttf", 34)
        hueco = pw - 88 - (int(ff.getlength(e["fecha"])) + 30 if e.get("fecha") else 0)
        tc = 54                                         # 22-dic-2026: la cabecera encoge para no pisar la fecha
        while tc > 28 and P.fuente("CourierPrime-Bold.ttf", tc).getlength(e.get("cabecera", "DOCUMENTO")) > hueco:
            tc -= 2
        d.text((44, 50), e.get("cabecera", "DOCUMENTO"), font=P.fuente("CourierPrime-Bold.ttf", tc), fill=(30, 34, 48),
               anchor="lm")
        if e.get("fecha") and P.fuente("CourierPrime-Bold.ttf", tc).getlength(e.get("cabecera", "DOCUMENTO")) <= hueco:
            d.text((pw - 44, 50), e["fecha"], font=ff, fill=(90, 92, 104), anchor="rm")   # si no cabe, sin fecha
        d.line([(44, 118), (pw - 44, 118)], fill=(200, 194, 180), width=3)
        e["_hoja"] = hoja
    hoja = e["_hoja"].copy()
    d = ImageDraw.Draw(hoja)
    y = 150
    for k, ln in enumerate(e.get("lineas") or []):
        tk = (e.get("t_lineas") or [])[k] if k < len(e.get("t_lineas") or []) else None
        if tk is None or t < tk:
            y += 150
            continue
        d.text((44, y), ln.get("etiqueta", "").upper(), font=P.fuente("CourierPrime-Regular.ttf", 28), fill=(120, 120, 130))
        txt = ln.get("texto", "")
        n = max(1, int(len(txt) * min(1.0, (t - tk) / max(0.35, 0.045 * len(txt)))))   # a máquina
        tam = int(ln.get("tam", 62))
        f = P.fuente("CourierPrime-Bold.ttf", tam)
        while f.getlength(txt) > pw - 88 and tam > 30:
            tam -= 2
            f = P.fuente("CourierPrime-Bold.ttf", tam)
        col = (200, 16, 46) if ln.get("rojo") else (24, 28, 40)
        d.text((44, y + 40), txt[:n], font=f, fill=col)
        y += 70 + int(tam * 1.2)
    if e.get("pie"):
        if len(e.get("lineas") or []) >= 3 and e.get("sello"):   # 22-dic-2026: el sello va abajo; el pie, bajo la cabecera
            d.text((pw - 44, 136), e["pie"], font=P.fuente("Inter-SemiBold.ttf", 18), fill=(140, 140, 150), anchor="rm")
        else:
            d.text((pw / 2, ph - 26), e["pie"], font=P.fuente("Inter-SemiBold.ttf", 20), fill=(140, 140, 150), anchor="mm")
    sombra = Image.new("RGBA", (pw + 80, ph + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rectangle([46, 52, pw + 40, ph + 46], fill=(0, 0, 0, 150))
    sombra = sombra.filter(ImageFilter.GaussianBlur(18))
    sombra.alpha_composite(hoja, (40, 40))
    if e.get("t_sello") is not None and t >= e["t_sello"]:
        qs = min(1.0, (t - e["t_sello"]) / 0.18)
        dl = t - e["t_sello"] - 0.18
        tb = 9 * math.sin(dl * 60) * (1 - dl / 0.3) if 0 <= dl < 0.3 else 0
        n_l = len(e.get("lineas") or [])               # 22-dic-2026: con 3 renglones o más, el sello va en el borde de abajo
        k_fin = min(0.85, 0.85 * (pw * 0.62) / max(1, e["sello_img"].width))   # 22-dic-2026: un sello largo no se sale
        _pon(sombra, e["sello_img"], sombra.width / 2 + (150 if k_fin >= 0.85 else 60) + tb,
             sombra.height - (75 if n_l >= 3 else 170),
             k=k_fin + (2.0 - 0.85) * (1 - _ease(qs)), alfa=min(1.0, qs * 1.6))
    hj = sombra.rotate(-3 + 3 * (1 - q), resample=Image.BICUBIC, expand=True)
    _pon(pan, hj, W_ / 2 + (1 - q) * 500, H_ / 2, alfa=q)
    return pan


def _tokens_cita(cita):
    """«…con [educación] y…» → [(palabra, es_objetivo)] (los corchetes marcan las palabras que se verifican)."""
    out = []
    for m in re.finditer(r"\[([^\]]+)\]([^\s\[]*)|(\S+)", cita):
        if m.group(1):
            out.append((m.group(1), True))
            if m.group(2):
                out.append((m.group(2), None))         # la puntuación pegada, sin espacio delante
        else:
            out.append((m.group(3), False))
    return out


def _verifica(e, t):
    """18-dic-2026 (Short de oro de Grada 47, concepto «verificador frase a frase»): la frase literal, con las palabras de
    las que presume en amarillo. La que se está verificando se subraya; al decir el dato, una raya roja la tacha y abajo
    cae la prueba (cifra y qué pasó). Las ya tachadas siguen tachadas. Al final, el sello.
      {"tipo": "verifica", "desde", "hasta", "rotulo", "cita": "«…de la [ética]…»", "tachadas": ["ética"],
       "objetivo": {"palabra", "cuando", "cifra", "texto", "fuente"}, "sello": {"texto", "cuando"}}"""
    P = _P()
    W_, H_ = CAMINO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(pan)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,), outline=AMARILLO + (255,), width=6)
    rot = (e.get("rotulo") or "").upper()
    if rot:
        f = P.fuente("Inter-Black.ttf", 46)
        w = int(f.getlength(rot)) + 60
        d.rounded_rectangle(((W_ - w) // 2, 30, (W_ + w) // 2, 104), 20, fill=ROJO + (255,))
        d.text((W_ / 2, 67), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    ob = e.get("objetivo") or {}
    t_ob = e.get("t_obj")
    tachadas = {x.lower() for x in e.get("tachadas") or []}
    fn, fo = P.fuente("Inter-Bold.ttf", 50), P.fuente("Inter-Black.ttf", 52)
    # composición de la frase en renglones (centrados)
    toks = _tokens_cita(e.get("cita", ""))
    lineas, cur, ancho = [], [], 0.0
    esp = fn.getlength(" ")
    for w_, obj in toks:
        f_ = fo if obj else fn
        wl = f_.getlength(w_)
        extra = 0 if obj is None or not cur else esp
        if cur and ancho + extra + wl > W_ - 120:
            lineas.append((cur, ancho))
            cur, ancho, extra = [], 0.0, 0
        cur.append((w_, obj, wl, extra))
        ancho += extra + wl
    if cur:
        lineas.append((cur, ancho))
    alto_l = 72
    y = 150 + max(0, (330 - alto_l * len(lineas)) / 2)
    rayas = []
    for cur, ancho in lineas:
        x = (W_ - ancho) / 2
        for w_, obj, wl, extra in cur:
            x += extra
            pal_ = w_.lower()
            if obj:
                es_act = bool(ob) and pal_ == str(ob.get("palabra", "")).lower()
                tachada = pal_ in tachadas or (es_act and t_ob is not None and t >= t_ob)
                col = (140, 146, 170) if tachada else AMARILLO
                if es_act and not tachada:            # la que se verifica: subrayado que late
                    a_ = int(170 + 85 * math.sin((t - e["t0"]) * 7))
                    d.rounded_rectangle((x - 8, y - 8, x + wl + 8, y + alto_l - 14), 10, outline=AMARILLO + (a_,), width=4)
                d.text((x, y), w_, font=fo, fill=col + (255,))
                if tachada:
                    p_ = 1.0 if pal_ in tachadas else _ease((t - t_ob) / 0.28)
                    rayas.append((x - 10, y + 34, x - 10 + (wl + 20) * p_, y + 26))
            else:
                d.text((x, y), w_, font=fn, fill=BLANCO + (255,))
            x += wl
        y += alto_l
    for x0, y0, x1, y1 in rayas:                       # las rayas rojas, por encima del texto
        d.line((x0, y0, x1, y1), fill=ROJO + (255,), width=11)
    # la prueba: entra de golpe al tacharse
    if ob and t_ob is not None and t >= t_ob + 0.15:
        q = _muelle(min(1.0, (t - t_ob - 0.15) / 0.4))
        caja = Image.new("RGBA", (W_ - 80, 210), (0, 0, 0, 0))
        dc = ImageDraw.Draw(caja)
        dc.rounded_rectangle((0, 0, caja.width - 1, caja.height - 1), 24, fill=(36, 10, 20, 245),
                             outline=ROJO + (255,), width=5)
        cif, txt = str(ob.get("cifra", "")), str(ob.get("texto", "")).upper()
        if cif:
            fc = P.fuente("Inter-Black.ttf", 112)
            dc.text((30, 105), cif, font=fc, fill=AMARILLO + (255,), anchor="lm")
            x_t, w_t = 30 + fc.getlength(cif) + 34, caja.width - (30 + fc.getlength(cif) + 34) - 26
        else:
            x_t, w_t = 30, caja.width - 60
        tam = 46
        ft = P.fuente("Inter-Black.ttf", tam)
        partes = txt.split()

        def corta(ft):
            ls, c_ = [], ""
            for p_ in partes:
                if ft.getlength((c_ + " " + p_).strip()) > w_t and c_:
                    ls.append(c_)
                    c_ = p_
                else:
                    c_ = (c_ + " " + p_).strip()
            return ls + [c_]
        ls = corta(ft)
        while (len(ls) > 3 or any(ft.getlength(l_) > w_t for l_ in ls)) and tam > 26:
            tam -= 2
            ft = P.fuente("Inter-Black.ttf", tam)
            ls = corta(ft)
        y_t = 105 - (len(ls) - 1) * (tam + 8) / 2
        for l_ in ls:
            dc.text((x_t, y_t), l_, font=ft, fill=BLANCO + (255,), anchor="lm")
            y_t += tam + 8
        if ob.get("fuente"):
            dc.text((caja.width - 24, caja.height - 18), f"Fuente: {ob['fuente']}", font=P.fuente("Inter-SemiBold.ttf", 21),
                    fill=(200, 170, 180, 255), anchor="rm")
        _pon(pan, caja, W_ / 2, 590 + 40 * (1 - q), k=max(0.05, 0.85 + 0.15 * q), alfa=min(1.0, q * 2.5))
    if e.get("t_sello") is not None and t >= e["t_sello"]:   # el sello cae grande, se estampa y tiembla
        qs = min(1.0, (t - e["t_sello"]) / 0.18)
        dl = t - e["t_sello"] - 0.18
        tb2 = 9 * math.sin(dl * 60) * (1 - dl / 0.3) if 0 <= dl < 0.3 else 0
        _pon(pan, e["sello_img"], W_ / 2 + tb2, 560, k=(2.0 - 1.1 * _ease(qs)), alfa=min(1.0, qs * 1.6))
    return pan


def panel(e, t):
    """La tarjeta en el instante t; presentador.py la coloca, con la misma entrada y sombra que una cifra."""
    if e["tipo"] == "logro":
        return _logro(e, t)
    if e["tipo"] == "cuenta":
        return _cuenta(e, t)
    if e["tipo"] == "camino":
        return _camino(e, t)
    if e["tipo"] == "verifica":
        return _verifica(e, t)
    if e["tipo"] == "reloj":
        return _reloj(e, t)
    if e["tipo"] == "jarra":
        return _jarra(e, t)
    if e["tipo"] == "gato":
        return _gato(e, t)
    if e["tipo"] == "papel":
        return _papel(e, t)
    pan = e["base"].copy()
    dt = t - e["t0"]
    W_, H_ = PANEL
    if e["tipo"] == "mapa":
        x0, y0, x1, y1 = e["caja"]
        pan.alpha_composite(e["plano"], (x0, y0))
        ccx, ccy = x0 + (x1 - x0) * 0.40, y0 + (y1 - y0) * 0.50
        r = 175 * _ease(max(0.0, dt - 0.30) / 0.75)  # el radio de 500 m se traza alrededor de la casa
        if r > 2:
            capa = Image.new("RGBA", (W_ * SS, H_ * SS), (0, 0, 0, 0))
            d = ImageDraw.Draw(capa)
            R, cx, cy = r * SS, ccx * SS, ccy * SS
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=AMARILLO + (38,))
            n = 44
            for i in range(0, n, 2):                  # borde a trazos que gira despacio
                a0 = 360 * i / n + dt * 10
                d.arc((cx - R, cy - R, cx + R, cy + R), a0, a0 + 360 / n, fill=AMARILLO + (255,), width=6 * SS)
            pan.alpha_composite(capa.resize((W_, H_), Image.LANCZOS))
        ImageDraw.Draw(pan).ellipse((ccx - 42, ccy - 42, ccx + 42, ccy + 42), fill=AMARILLO + (255,))
        _pon(pan, e["casa"], ccx, ccy - 2)
        _pon(pan, e["et_centro"], ccx, ccy + 80)
        if r >= 174:                                  # la etiqueta del radio, en el borde del círculo
            q = _muelle(min(1.0, (dt - 1.05) / 0.35))
            if q > 0:
                _pon(pan, e["et_radio"], ccx + r * 0.72, ccy - r * 0.72, k=max(0.05, 0.6 + 0.4 * q),
                     alfa=min(1.0, q * 3))
        if e.get("t_fuera") is not None and t >= e["t_fuera"]:   # el trabajo, FUERA del círculo: el alfiler cae
            q = _muelle(min(1.0, (t - e["t_fuera"]) / 0.45))
            px, py = x1 - 150, y1 - 160
            ImageDraw.Draw(pan).ellipse((px - 22 * q, py + 46 - 7 * q, px + 22 * q, py + 46 + 7 * q),
                                        fill=(0, 0, 0, int(120 * min(q, 1.0))))
            _pon(pan, e["pin"], px, py - 260 * (1 - q))
            _pon(pan, e["et_fuera"], px, py + 92, k=max(0.05, 0.7 + 0.3 * q), alfa=min(1.0, q * 2))
        return pan
    tiene_texto = bool(e.get("texto"))
    tam = 300 if tiene_texto else 380
    icy = 345 if tiene_texto else 410
    p = _ease((dt - 0.12) / 0.75)                     # el icono se traza solo
    if p > 0:
        ic = e.get("_ic") if p >= 1 else None
        if ic is None:
            ic = icono(e["icono"], tam, p)
            if p >= 1:
                e["_ic"] = ic
        _pon(pan, ic, W_ / 2, icy)
    if e.get("rec") and p >= 1 and int((dt - 0.9) * 2.4) % 2 == 0:   # «● REC» que parpadea en la pantalla
        if "_rec" not in e:
            e["_rec"] = _pastilla("● REC", 30, fondo=(0, 0, 0, 0), color=(255, 60, 70, 255))
        _pon(pan, e["_rec"], W_ / 2, icy - tam * 0.18)
    if tiene_texto and e.get("t_texto") is not None and t >= e["t_texto"]:
        P = _P()
        a_ = _ease((t - e["t_texto"]) / 0.22)
        txt = e["texto"].upper()
        tam_t = 66
        f = P.fuente("Inter-Black.ttf", tam_t)
        while f.getlength(txt) > W_ - 100 and tam_t > 40:
            tam_t -= 2
            f = P.fuente("Inter-Black.ttf", tam_t)
        ImageDraw.Draw(pan).text((W_ / 2 - 40 * (1 - a_), 590), txt, font=f, fill=BLANCO + (int(255 * a_),),
                                 anchor="mm")
    if e.get("t_sello") is not None and t >= e["t_sello"]:   # el sello cae grande, se estampa y tiembla
        q = min(1.0, (t - e["t_sello"]) / 0.18)
        dl = t - e["t_sello"] - 0.18
        tb = 9 * math.sin(dl * 60) * (1 - dl / 0.3) if 0 <= dl < 0.3 else 0
        _pon(pan, e["sello_img"], W_ / 2 + tb, icy + 10,
             k=2.2 - 1.2 * _ease(q), alfa=min(1.0, q * 1.6))
    return pan


def efectos(e):
    """Sonidos reales: rotulador al trazar el icono o el círculo, soplo y «pop» del alfiler, golpe del sello; en los
    logros, la barra que cae, el contador, el aterrizaje de la cifra y el «ding» del +100 (o el golpe del bloqueado)."""
    out = []
    if e["tipo"] == "camino":                         # el coche arranca (soplo) y el mazo cae (golpe)
        ts = e.get("t_paradas") or []                 # v2: arranca tras cada parada, el mazo cae al llegar
        for k, tt in enumerate(ts):
            ini = e.get("t_inicio", tt) if k == 0 else max(ts[k - 1] + 0.8, tt - 1.3)
            out += [(min(ini, tt - 0.45), "sfx:whoosh-medium-soft:0.25"), (tt, "sfx:impact-medium-hard:0.45")]
        if e.get("t_zoom") is not None:               # la cámara se aleja y las paradas rebotan una a una
            out.append((e["t_zoom"], "sfx:whoosh-medium-soft:0.35"))
            out += [(e["t_zoom"] + 1.0 + 0.16 * k, "sfx:pop-medium-in:0.3") for k in range(len(ts))]
        return out
    if e["tipo"] == "papel":                          # entra el papel (soplo), cada renglón a máquina, golpe del sello
        out = [(e["t0"], "sfx:whoosh-fast-soft:0.35")]
        out += [(tl, "sfx:writing-marker-draw:0.3") for tl in e.get("t_lineas") or []]
        if e.get("t_sello") is not None:
            out.append((e["t_sello"] + 0.16, "sfx:impact-heavy-hard:0.6"))
        return out
    if e["tipo"] == "gato":                           # rotulador al trazarse, contador mientras engorda, golpe al reventar
        out = [(e["t0"] + 0.2, "sfx:pop-large-in:0.35"), (e["t0"] + 0.5, "sfx:data-countup-medium:0.3")]
        if e.get("t_texto") is not None:
            out += [(e["t_texto"], "sfx:impact-heavy-hard:0.6"), (e["t_texto"] + 0.05, "sfx:cinematic-drum-big:0.4")]
        return out
    if e["tipo"] == "jarra":                          # se sirve (soplo), la espuma rebosa (pop), sello y remate
        out = [(e["t0"] + 0.35, "sfx:whoosh-medium-soft:0.3"), (e["t0"] + 1.6, "sfx:pop-large-in:0.35")]
        if e.get("t_sello") is not None:
            out.append((e["t_sello"] + 0.16, "sfx:impact-heavy-hard:0.6"))
        if e.get("t_texto") is not None:
            out.append((e["t_texto"], "sfx:pop-medium-in:0.4"))
        return out
    if e["tipo"] == "reloj":                          # el contador corre y, al llegar, golpe; lo que falta, golpe seco
        out = [(e["t0"] + 0.35, "sfx:data-countup-medium:0.35"), (e["t0"] + 3.55, "sfx:data-number-land:0.5")]
        if e.get("t_texto") is not None:
            out.append((e["t_texto"], "sfx:impact-heavy-hard:0.55"))
        return out
    if e["tipo"] == "verifica":                       # rotulador al tachar, golpe al caer la prueba, golpe del sello
        if e.get("t_obj") is not None and e.get("objetivo"):
            out += [(e["t_obj"], "sfx:writing-marker-draw:0.45"), (e["t_obj"] + 0.2, "sfx:impact-medium-hard:0.5")]
        if e.get("t_sello") is not None:
            out.append((e["t_sello"] + 0.16, "sfx:impact-heavy-hard:0.6"))
        return out
    if e["tipo"] == "cuenta":
        out = [(tt + 0.14, "sfx:impact-medium-hard:0.5") for tt in e.get("t_pasos") or []]
        if e.get("t_sello") is not None:
            out.append((e["t_sello"] + 0.16, "sfx:impact-heavy-hard:0.6"))
        return out
    if e["tipo"] == "logro":
        if e.get("bloqueado"):
            return [(e["t0"] + 0.3, "sfx:impact-heavy-hard:0.55")]
        return [(e["t0"] + 0.25, "sfx:data-countup-medium:0.35"), (e["t0"] + 1.2, "sfx:data-number-land:0.5"),
                (e["t0"] + 1.25, "sfx:tone-ding-high:0.35")]
    if e["tipo"] == "mapa":
        out.append((e["t0"] + 0.40, "sfx:writing-marker-draw:0.3"))
        if e.get("t_fuera") is not None:
            out += [(e["t_fuera"] - 0.05, "sfx:whoosh-medium-soft:0.35"), (e["t_fuera"] + 0.3, "sfx:pop-large-in:0.45")]
        return out
    out.append((e["t0"] + 0.15, "sfx:writing-marker-draw:0.25"))
    if e.get("t_texto") is not None:
        out.append((e["t_texto"], "sfx:pop-medium-in:0.4"))
    if e.get("t_sello") is not None:
        out.append((e["t_sello"] + 0.16, "sfx:impact-heavy-hard:0.6"))
    return out
