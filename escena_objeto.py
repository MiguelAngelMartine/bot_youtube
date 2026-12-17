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

from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).parent
ICONOS = RAIZ / "Imagenes" / "Iconos"
TIPOS = ("ficha", "mapa", "logro", "cuenta", "camino", "verifica")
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
    if c["tipo"] == "camino":                         # 18-dic-2026: el instante en que se llega a cada parada
        t0_ = pal[desde_k][1] if pal else 0
        ts, ult = [], t0_
        for x in c.get("paradas") or []:
            tx = cuando(x.get("cuando", ""))
            ult = tx if tx is not None and tx >= ult else ult + 0.8
            ts.append(ult)
        return {"t_paradas": ts, **_camino_fijo(len(ts))}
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
    fc = P.fuente("Inter-Black.ttf", 280)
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


CAMINO = (1010, 740)


def _camino_fijo(n):
    """Nodos de la carretera (de abajo arriba, en zigzag) y los puntos de cada tramo (curvas suaves)."""
    W_, H_ = CAMINO
    nodos = [(125 if k % 2 == 0 else 245, int(668 - k * (474 / max(1, n - 1)))) for k in range(n)]
    ini = (185, H_ + 20)
    tramos, prev = [], ini
    for nd in nodos:
        (x0, y0), (x1, y1) = prev, nd
        dy = (y0 - y1) * 0.45
        pts = []
        for i in range(41):
            u = i / 40
            a_, b_, c_, d_ = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
            pts.append((a_ * x0 + b_ * x0 + c_ * x1 + d_ * x1, a_ * y0 + b_ * (y0 - dy) + c_ * (y1 + dy) + d_ * y1))
        tramos.append(pts)
        prev = nd
    return {"nodos": nodos, "tramos": tramos}


def _carretera(d, pts, alfa=255):
    """Asfalto con arcén blanco y la línea discontinua amarilla del centro (coordenadas ya en supermuestreo)."""
    if len(pts) < 2:
        return
    d.line(pts, fill=(235, 238, 245, alfa), width=58 * SS, joint="curve")
    d.line(pts, fill=(48, 54, 80, alfa), width=48 * SS, joint="curve")
    acum, on = 0.0, True
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        acum += math.hypot(xb - xa, yb - ya)
        if on:
            d.line(((xa, ya), (xb, yb)), fill=AMARILLO + (alfa,), width=5 * SS)
        if acum > 22 * SS:
            acum, on = 0.0, not on


def _etiqueta_parada(x, activo):
    """Cartel de la parada: año en amarillo, qué pasó en blanco y el detalle en gris."""
    P = _P()
    w, h = 650, 100
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=(24, 32, 58, 250),
                        outline=(AMARILLO if activo else (70, 78, 110)) + (255,), width=4 if activo else 2)
    d.rounded_rectangle((0, 0, 12, h - 1), 6, fill=ROJO + (255,))
    fa = P.fuente("Inter-Black.ttf", 36)
    ano = str(x.get("ano", ""))
    wa = int(fa.getlength(ano)) + 26
    d.rounded_rectangle((28, 14, 28 + wa, 62), 10, fill=AMARILLO + (255,))
    d.text((28 + wa / 2, 38), ano, font=fa, fill=NAVY + (255,), anchor="mm")
    tit = str(x.get("texto", "")).upper()
    tam = 34
    ft = P.fuente("Inter-Black.ttf", tam)
    while ft.getlength(tit) > w - wa - 70 and tam > 22:
        tam -= 1
        ft = P.fuente("Inter-Black.ttf", tam)
    d.text((44 + wa, 38), tit, font=ft, fill=BLANCO + (255,), anchor="lm")
    det = str(x.get("detalle", ""))
    if det:
        tam = 27
        fd = P.fuente("Inter-SemiBold.ttf", tam)
        while fd.getlength(det) > w - 60 and tam > 18:
            tam -= 1
            fd = P.fuente("Inter-SemiBold.ttf", tam)
        d.text((30, 79), det, font=fd, fill=(175, 182, 205, 255), anchor="lm")
    return im


def _camino(e, t):
    """18-dic-2026 (Short de oro de Grada 47, concepto «el buen camino de la ética»): la carretera sube en zigzag; al
    nombrar cada parada, el tramo se asfalta, el coche llega, cae el mazo rojo y entra su cartel. Por delante, el camino
    que falta, en tenue. {"tipo": "camino", "desde", "hasta", "rotulo", "paradas": [{"ano", "texto", "detalle",
    "cuando"}…], "fuente"}"""
    P = _P()
    W_, H_ = CAMINO
    pan = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d0 = ImageDraw.Draw(pan)
    d0.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 44, fill=NAVY + (240,), outline=AMARILLO + (255,), width=6)
    paradas, ts = e.get("paradas") or [], e.get("t_paradas") or []
    capa = Image.new("RGBA", (W_ * SS, H_ * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    esc = lambda pts: [(x * SS, y * SS) for x, y in pts]
    todo = [p_ for tr in e["tramos"] for p_ in tr]
    _carretera(d, esc(todo), alfa=55)                 # el camino que queda, en tenue
    hecho, cabeza = [], None
    for k, tr in enumerate(e["tramos"]):
        tk = ts[k] if k < len(ts) else 1e9
        u = _ease((t - tk) / 0.5) if t >= tk else 0.0
        if u <= 0:
            break
        m = max(2, int(len(tr) * u))
        hecho += tr[:m]
        cabeza = tr[m - 1]
    _carretera(d, esc(hecho))
    for k, (nx, ny) in enumerate(e["nodos"]):          # mazo rojo en cada parada alcanzada
        if k < len(ts) and t >= ts[k] + 0.5:
            q = _muelle(min(1.0, (t - ts[k] - 0.5) / 0.35))
            r = 40 * max(0.05, q) * SS
            d.ellipse((nx * SS - r, ny * SS - r, nx * SS + r, ny * SS + r), fill=ROJO + (255,),
                      outline=BLANCO + (255,), width=5 * SS)
    if cabeza is not None and not (len(ts) and t >= ts[-1] + 0.5):   # el coche: punto amarillo en la punta
        cx_, cy_ = cabeza[0] * SS, cabeza[1] * SS
        r = 20 * SS
        d.ellipse((cx_ - r, cy_ - r, cx_ + r, cy_ + r), fill=AMARILLO + (255,), outline=NAVY + (255,), width=4 * SS)
    pan.alpha_composite(capa.resize((W_, H_), Image.LANCZOS))
    if "_mazo" not in e:
        e["_mazo"] = icono("gavel", 44, color=BLANCO, grosor=2.4)
    for k, (nx, ny) in enumerate(e["nodos"]):
        if k < len(ts) and t >= ts[k] + 0.5 + 0.12:
            _pon(pan, e["_mazo"], nx, ny)
    actual = max([k for k, tk in enumerate(ts) if t >= tk + 0.3] or [-1])
    for k, (nx, ny) in enumerate(e["nodos"]):          # carteles: entran deslizando desde la derecha
        if k < len(ts) and t >= ts[k] + 0.3 and k < len(paradas):
            q = _muelle(min(1.0, (t - ts[k] - 0.3) / 0.45))
            et = _etiqueta_parada(paradas[k], k == actual)
            pan.alpha_composite(et, (int(330 + 260 * (1 - q)), int(ny - et.height / 2)))
    rot = (e.get("rotulo") or "").upper()             # el rótulo, encima de todo
    if rot:
        f = P.fuente("Inter-Black.ttf", 46)
        w = int(f.getlength(rot)) + 60
        d1 = ImageDraw.Draw(pan)
        d1.rounded_rectangle(((W_ - w) // 2, 30, (W_ + w) // 2, 104), 20, fill=ROJO + (255,))
        d1.text((W_ / 2, 67), rot, font=f, fill=BLANCO + (255,), anchor="mm")
    if e.get("fuente"):                               # bajo el rótulo (abajo pisaba el cartel de la primera parada)
        ImageDraw.Draw(pan).text((W_ / 2, 124), f"Fuente: {e['fuente']}", font=P.fuente("Inter-SemiBold.ttf", 22),
                                 fill=(150, 156, 178, 255), anchor="mm")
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
        for tt in e.get("t_paradas") or []:
            out += [(tt, "sfx:whoosh-medium-soft:0.3"), (tt + 0.5, "sfx:impact-medium-hard:0.45")]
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
