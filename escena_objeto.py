"""ESCENAS DE OBJETO Y DE MAPA (17-dic-2026, prueba del usuario: «animaciones con la noticia que se cuenta»; «todo tiene que
estar bien integrado y fluido»). Van en el sitio del presentador, como la cifra, en `escenas_dato` del guion:

  {"tipo": "objeto", "desde": "se planta con el móvil", "hasta": "Sarah Santaolalla", "imagen": "Móvil grabando.png",
   "anima": "entra" | "cae" | "tiembla", "rec": true,
   "extra": [{"imagen": "Zapato de tacón negro.png", "cuando": "un tacón", "anima": "cae", "x": 0.72, "y": 0.30, "escala": 0.45}],
   "sello": {"texto": "SIN DECLARAR", "cuando": "declarar"}}
  {"tipo": "mapa", "desde": "a menos de 500 metros", "hasta": "por lo visto sí", "radio": "500 M", "centro": "SU CASA",
   "fuera": "SU TRABAJO", "fuera_cuando": "Al trabajo"}

Las imágenes salen de Imagenes/Objetos (objetos sueltos con fondo transparente; se reutilizan). El plano del mapa se dibuja
por código (sin texto inventado). Todo entra con curvas suaves (muelle amortiguado), flota levemente mientras está en
pantalla y lleva la misma luz que las figuras de la historia, con borde blanco de pegatina y sombra suave."""
from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

RAIZ = Path(__file__).parent
OBJETOS = RAIZ / "Imagenes" / "Objetos"
CAJA = (900, 700)                                     # hueco del panel (debajo del subtítulo, encima de la franja de YouTube)


def _muelle(x):
    """0 → 1 con un pequeño rebote amortiguado (entra, se pasa un poco y se asienta): más vivo que un ease simple."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    return 1 - math.exp(-7.0 * x) * math.cos(5.0 * x)   # rebote corto (~3 %): no se pasa de largo ni asoma cortado


def _suave(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def _pegatina(im, borde=12):
    """Borde blanco alrededor de la silueta y sombra suave: el objeto se lee bien sobre cualquier fondo."""
    im = im.convert("RGBA")
    pad = borde * 3
    base = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    base.alpha_composite(im, (pad, pad))
    a = base.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    gordo = a.filter(ImageFilter.MaxFilter(borde * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2))
    blanco = Image.new("RGBA", base.size, (255, 255, 255, 0))
    blanco.putalpha(gordo)
    sombra = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sombra.putalpha(gordo.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.55)))
    out = Image.new("RGBA", (base.width + 24, base.height + 30), (0, 0, 0, 0))
    out.alpha_composite(sombra, (18, 26))
    out.alpha_composite(blanco, (0, 0))
    out.alpha_composite(base, (0, 0))
    return out


def _carga(nombre, alto_max, ancho_max, tono=""):
    import presentador as P
    im = Image.open(OBJETOS / nombre).convert("RGBA")
    k = min(alto_max / im.height, ancho_max / im.width)
    im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    try:
        im = P._con_luz(im, tono)                     # la misma luz y tono de color que las figuras de la historia
    except Exception:
        pass
    return _pegatina(im)


def _plano(seed=7):
    """Plano de calles visto desde arriba, dibujado (manzanas, calles, un parque), sin ningún texto."""
    W, H = CAJA
    rnd = random.Random(seed)
    im = Image.new("RGBA", (W, H), (236, 226, 204, 255))
    d = ImageDraw.Draw(im)
    xs, ys = [0], [0]
    while xs[-1] < W:
        xs.append(xs[-1] + rnd.randint(110, 170))
    while ys[-1] < H:
        ys.append(ys[-1] + rnd.randint(100, 150))
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            x0, y0, x1, y1 = xs[i] + 14, ys[j] + 14, xs[i + 1] - 14, ys[j + 1] - 14
            col = (205, 232, 190, 255) if rnd.random() < 0.10 else (222, 208, 182, 255)
            d.rounded_rectangle((x0, y0, x1, y1), 10, fill=col)
            if col[1] == 232:                         # parque: unos árboles
                for _ in range(6):
                    cx, cy = rnd.randint(x0 + 12, max(x0 + 13, x1 - 12)), rnd.randint(y0 + 12, max(y0 + 13, y1 - 12))
                    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(150, 196, 130, 255))
    d.line((0, H * 0.15, W, H * 0.72), fill=(255, 255, 255, 255), width=22)   # una avenida en diagonal
    d.line((W * 0.12, H, W * 0.55, 0), fill=(255, 255, 255, 255), width=16)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - 1), 36, fill=255)
    im.putalpha(m)
    ImageDraw.Draw(im).rounded_rectangle((0, 0, W - 1, H - 1), 36, outline=(255, 255, 255, 255), width=8)
    return im


def _icono_casa(tam=70):
    im = Image.new("RGBA", (tam, tam), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(tam * 0.5, 2), (tam - 2, tam * 0.45), (2, tam * 0.45)], fill=(200, 16, 46, 255))
    d.rectangle((tam * 0.18, tam * 0.44, tam * 0.82, tam - 4), fill=(255, 255, 255, 255), outline=(200, 16, 46, 255), width=4)
    d.rectangle((tam * 0.42, tam * 0.64, tam * 0.58, tam - 4), fill=(200, 16, 46, 255))
    return im


def _alfiler(tam=86, color=(255, 205, 0, 255)):
    im = Image.new("RGBA", (tam, int(tam * 1.35)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = tam / 2
    d.polygon([(r * 0.35, r * 1.35), (r * 1.65, r * 1.35), (r, tam * 1.33)], fill=color)
    d.ellipse((2, 2, tam - 2, tam - 2), fill=color, outline=(30, 30, 30, 255), width=4)
    d.ellipse((r - r * 0.35, r - r * 0.35, r + r * 0.35, r + r * 0.35), fill=(30, 30, 30, 255))
    return im


def _etiqueta(texto, tam=40, fondo=(12, 14, 26, 235), color=(255, 255, 255, 255)):
    import presentador as P
    f = P.fuente("Inter-Black.ttf", tam)
    w = int(f.getlength(texto)) + 36
    im = Image.new("RGBA", (w, tam + 26), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, tam + 25), 14, fill=fondo)
    d.text((18, 8), texto, font=f, fill=color)
    return im


def _sello(texto):
    import presentador as P
    f = P.fuente("Inter-Black.ttf", 96)
    w = int(f.getlength(texto)) + 70
    im = Image.new("RGBA", (w, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, w - 7, 153), 18, outline=(214, 22, 40, 255), width=10)
    d.text((35, 22), texto, font=f, fill=(214, 22, 40, 255))
    # tinta irregular, como un sello de goma
    ruido = Image.effect_noise(im.size, 60).point(lambda v: 255 if v > 70 else 120)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), ruido))
    return im.rotate(-9, resample=Image.BICUBIC, expand=True)


def prepara(c, pal, busca, tono=""):
    """Imágenes y tiempos de la escena (a partir de las palabras dichas)."""
    a = busca(pal, c.get("desde", ""))
    e = {}
    desde_k = a[0] if a else 0

    def cuando(frase):
        h = busca(pal, frase, desde_k) if frase else None
        return pal[h[0]][1] if h else None

    if c["tipo"] == "mapa":
        e["plano"] = _plano()
        e["casa"], e["pin"] = _icono_casa(), _alfiler()
        e["et_radio"] = _etiqueta(c.get("radio", ""), 46, fondo=(200, 16, 46, 240))
        e["et_centro"] = _etiqueta(c.get("centro", ""), 34)
        e["et_fuera"] = _etiqueta(c.get("fuera", ""), 34, fondo=(255, 205, 0, 245), color=(20, 20, 20, 255))
        e["t_fuera"] = cuando(c.get("fuera_cuando", ""))
        return e
    e["img"] = _carga(c["imagen"], CAJA[1] * c.get("escala", 0.9), CAJA[0] * c.get("escala", 0.9), tono)
    e["extras"] = []
    for x in c.get("extra") or []:
        e["extras"].append(dict(x, img=_carga(x["imagen"], CAJA[1] * x.get("escala", 0.45), CAJA[0] * x.get("escala", 0.45),
                                              tono), t=cuando(x.get("cuando", ""))))
    if c.get("sello"):
        e["sello_img"], e["t_sello"] = _sello(c["sello"]["texto"]), cuando(c["sello"].get("cuando", ""))
    return e


def _pon(fr, im, cx, cy, ang=0.0, k=1.0, alfa=1.0):
    if k != 1.0:
        im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BILINEAR)
    if abs(ang) > 0.05:
        im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alfa < 1.0:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v: int(v * alfa)))
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def _anima(anima, dt, t_rel_fin):
    """(dx, dy, ángulo, escala) del objeto principal en el instante dt desde que entra."""
    flota_y = 7 * math.sin(dt * 2.2)                  # respira mientras está en pantalla
    flota_a = 1.6 * math.sin(dt * 1.7 + 0.8)
    if anima == "cae":
        p = _muelle(min(1.0, dt / 0.55))
        return 0, -900 * (1 - p) + flota_y, 25 * (1 - p) + flota_a, 1.0
    if anima == "tiembla":
        p = _muelle(min(1.0, dt / 0.45))
        temb = 9 * math.sin(dt * 38) * math.exp(-1.2 * max(0.0, dt - 0.4)) if dt > 0.35 else 0
        return temb, 0 + flota_y, flota_a, 0.55 + 0.45 * p
    p = _muelle(min(1.0, dt / 0.5))                   # «entra»: desde la derecha con un giro que se asienta
    return 1000 * (1 - p), flota_y, -12 * (1 - p) + flota_a, 1.0


def dibuja(fr, e, t, W, H, y0):
    """Dibuja la escena en el hueco que empieza en y0 (debajo del subtítulo)."""
    dt = t - e["t0"]
    sale = max(0.0, t - (e["t1"] - 0.22)) / 0.22      # salida: se encoge y se desvanece en 0,22 s
    k_sal, a_sal = 1.0 - 0.25 * _suave(sale), 1.0 - _suave(sale)
    cx, cy = W / 2, y0 + CAJA[1] / 2
    if e["tipo"] == "mapa":
        p = _muelle(min(1.0, dt / 0.5))
        _pon(fr, e["plano"], cx, cy + 300 * (1 - p), ang=-2.0 + 3 * (1 - p), k=(0.9 + 0.1 * p) * k_sal, alfa=a_sal)
        if a_sal <= 0.02:
            return
        # la casa en el centro, el círculo de 500 m que crece y la etiqueta del radio
        ccx, ccy = cx - 70, cy + 10
        r = 230 * _suave(min(1.0, max(0.0, dt - 0.35) / 0.7))
        if r > 2:
            capa = Image.new("RGBA", fr.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(capa)
            d.ellipse((ccx - r, ccy - r, ccx + r, ccy + r), fill=(200, 16, 46, int(60 * a_sal)))
            n = 48                                    # borde a trazos
            for i in range(n):
                if i % 2 == 0:
                    a0, a1 = 360 * i / n + dt * 12, 360 * (i + 1) / n + dt * 12
                    d.arc((ccx - r, ccy - r, ccx + r, ccy + r), a0, a1, fill=(200, 16, 46, int(255 * a_sal)), width=7)
            if r > 200:
                d.line((ccx, ccy, ccx + r * 0.94, ccy - r * 0.34), fill=(200, 16, 46, int(255 * a_sal)), width=5)
            fr.alpha_composite(capa)
        _pon(fr, e["casa"], ccx, ccy, alfa=a_sal)
        _pon(fr, e["et_centro"], ccx, ccy + 70, alfa=a_sal)
        if r > 200:
            q = _muelle(min(1.0, (dt - 1.05) / 0.4))
            _pon(fr, e["et_radio"], ccx + r * 0.55, ccy - r * 0.5, k=0.6 + 0.4 * q, alfa=a_sal * min(1.0, q * 3))
        if e.get("t_fuera") and t >= e["t_fuera"]:   # el alfiler del trabajo cae FUERA del círculo, con bote
            q = _muelle(min(1.0, (t - e["t_fuera"]) / 0.5))
            px, py = ccx + 330, ccy + 175
            _pon(fr, e["pin"], px, py - 500 * (1 - q) - 40, alfa=a_sal)
            _pon(fr, e["et_fuera"], px - 10, py + 45, k=0.7 + 0.3 * q, alfa=a_sal * min(1.0, q * 2))
        return
    dx, dy, ang, k = _anima(e.get("anima", "entra"), dt, e["t1"] - e["t0"])
    _pon(fr, e["img"], cx + dx, cy + dy, ang=ang, k=k * k_sal, alfa=a_sal)
    if e.get("rec") and dt > 0.45 and int(dt * 2.2) % 2 == 0 and a_sal > 0.5:   # «REC» que parpadea
        rec = _etiqueta("● REC", 36, fondo=(0, 0, 0, 170), color=(255, 50, 50, 255))
        _pon(fr, rec, cx + dx - e["img"].width * 0.28, cy + dy - e["img"].height * 0.36)
    for x in e["extras"]:
        if x["t"] is None or t < x["t"]:
            continue
        ddx, ddy, dang, dk = _anima(x.get("anima", "cae"), t - x["t"], 9)
        _pon(fr, x["img"], W * x.get("x", 0.72) + ddx, y0 + CAJA[1] * x.get("y", 0.3) + ddy,
             ang=dang + (360 * (1 - _suave(min(1.0, (t - x["t"]) / 0.55))) if x.get("anima", "cae") == "cae" else 0),
             k=dk * k_sal, alfa=a_sal)
    if e.get("t_sello") is not None and t >= e["t_sello"]:
        q = min(1.0, (t - e["t_sello"]) / 0.16)       # el sello baja grande y se estampa
        temb = 10 * math.sin((t - e["t_sello"]) * 60) * max(0.0, 1 - (t - e["t_sello"]) / 0.35)
        _pon(fr, e["sello_img"], cx + temb, cy + 40, k=(1.9 - 0.9 * _suave(q)) * k_sal, alfa=min(1.0, q * 1.5) * a_sal)


def efectos(e):
    """Sonidos reales: soplo al entrar, golpe al caer un objeto o el alfiler, impacto del sello."""
    out = []
    for x in e.get("extras") or []:
        if x.get("t") is not None:
            out += [(x["t"] - 0.05, "sfx:whoosh-medium-soft:0.4"), (x["t"] + 0.42, "sfx:impact-medium-hard:0.45")]
    if e.get("t_sello") is not None:
        out.append((e["t_sello"] + 0.12, "sfx:impact-heavy-hard:0.6"))
    if e.get("t_fuera") is not None:
        out += [(e["t_fuera"] - 0.05, "sfx:whoosh-medium-soft:0.4"), (e["t_fuera"] + 0.4, "sfx:pop-large-in:0.45")]
    if e["tipo"] == "mapa":
        out.append((e["t0"] + 0.45, "sfx:writing-marker-draw:0.35"))   # el círculo que se traza
    return out
