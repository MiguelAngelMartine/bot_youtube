"""CAMISETAS DE ROL (1-dic-2026, el usuario: «cuando no tenemos imagen de alguien, añadir un personaje que coja el rol de
ese medio o persona: una persona con una camiseta con el nombre del medio; si es un entrevistador, una camiseta que ponga
entrevistador»; elige la versión con la cara en sombra y el nombre bien integrado en la camiseta).

Personajes ficticios con la cara en penumbra (futbol/imagenes/Personajes/Roles/RolSombra*.png, generados con contraluz) y el
nombre ESTAMPADO por código (nunca lo escribe la IA): sigue la curva del pecho y los pliegues, toma las sombras de la tela
(tinta multiplicada sobre algodón) y queda por debajo de las manos."""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FUENTES = "/home/miguel/bot_youtube/fuentes/"


def mascara_camiseta(rgba):
    a = np.asarray(rgba).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    lum = rgb.mean(axis=2)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    m = ((lum > 70) & (sat < 45) & (al > 200)).astype(np.uint8) * 255
    h = m.shape[0]
    m[: int(h * 0.08)] = 0
    m[int(h * 0.66):] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        m = (lab == k).astype(np.uint8) * 255
    return m


def estampa(rgba, texto, tinta=(200, 16, 46), fuente="Inter-Black.ttf", ancho_rel=0.74, altura_rel=0.30):
    """rgba: PIL RGBA del personaje. Devuelve una copia con el texto estampado en el pecho."""
    m = mascara_camiseta(rgba)
    ys, xs = np.nonzero(m)
    if len(xs) < 500:
        return rgba
    anchos = (m > 0).sum(axis=1)
    filas = np.nonzero(anchos > 0.55 * anchos.max())[0]            # el torso: las filas anchas (el pelo y el cuello, no)
    y0, y1 = filas[0], filas[-1]
    sel = (ys >= y0) & (ys <= y0 + (y1 - y0) * 0.6)
    x0, x1 = np.percentile(xs[sel], 4), np.percentile(xs[sel], 96)
    cx, cy = (x0 + x1) / 2, y0 + (y1 - y0) * altura_rel
    m[: max(0, int(y0) - 4)] = 0                                    # nada de tinta por encima de los hombros
    ancho = (x1 - x0) * ancho_rel
    # 1) el texto, grande y nítido, en su propio lienzo
    lineas = texto.split("\n")                       # 1-dic-2026: dos líneas para nombres largos («LA FÓRMULA / DEL ÉXITO»)
    tam = 220
    f = ImageFont.truetype(FUENTES + fuente, tam)
    while max(f.getlength(l) for l in lineas) > ancho and tam > 20:
        tam -= 2
        f = ImageFont.truetype(FUENTES + fuente, tam)
    W, H = rgba.size
    capa = Image.new("L", (W, H), 0)
    dc = ImageDraw.Draw(capa)
    for i, l in enumerate(lineas):
        dc.text((cx, cy + (i - (len(lineas) - 1) / 2) * tam * 1.05), l, font=f, fill=255, anchor="mm")
    t = np.asarray(capa).astype(np.float32) / 255
    # 2) curva del pecho (cilindro): los bordes del texto se comprimen y bajan un poco
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = (x1 - x0) / 2
    u = np.clip((xx - cx) / r, -0.999, 0.999)
    th = 0.85
    src_x = cx + r * np.arcsin(u * np.sin(th)) / th
    src_y = yy - (1 - np.cos(u * th)) * (tam * 0.18)
    # 3) los pliegues: desplazamiento según el relieve de la tela (gradiente de la luz)
    lum = cv2.GaussianBlur(np.asarray(rgba.convert("L")).astype(np.float32), (0, 0), 6)
    gx, gy = cv2.Sobel(lum, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(lum, cv2.CV_32F, 0, 1, ksize=5)
    esc = 0.006 * tam / 100
    src_x += gx * esc
    src_y += gy * esc
    t = cv2.remap(t, src_x.astype(np.float32), src_y.astype(np.float32), cv2.INTER_LINEAR, borderValue=0)
    # 4) grano de serigrafía y borde suave
    rng = np.random.default_rng(1)
    t *= 0.9 + 0.1 * rng.random(t.shape, dtype=np.float32)
    t = cv2.GaussianBlur(t, (0, 0), 0.7)
    t *= cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2)          # solo en la tela: las manos quedan delante
    # 5) tinta sobre algodón: multiplicar (las sombras y pliegues de la tela se ven a través)
    a = np.asarray(rgba).astype(np.float32)
    tinta_n = np.array(tinta, np.float32) / 255
    mezcla = a[..., :3] * tinta_n
    a[..., :3] = a[..., :3] * (1 - t[..., None]) + mezcla * t[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


import hashlib
from pathlib import Path

RAIZ = Path(__file__).parent
ROLES = RAIZ / "futbol" / "imagenes" / "Personajes" / "Roles"
BASES = ["RolSombraHombre.png", "RolSombraMujer.png", "RolSombraVeterano.png"]
TINTAS = [(225, 105, 15), (150, 20, 50), (25, 25, 32), (20, 80, 170)]


def rol(texto, k=0):
    """Ruta (en caché) del personaje k con «texto» en la camiseta."""
    d = RAIZ / "cache" / "roles"
    d.mkdir(parents=True, exist_ok=True)
    base = BASES[k % len(BASES)]
    clave = hashlib.md5(f"{base}|{texto}|{k % len(TINTAS)}".encode()).hexdigest()[:10]
    ruta = d / f"rol_{clave}.png"
    if not ruta.exists():
        im = Image.open(ROLES / base).convert("RGBA")
        estampa(im, texto.upper(), TINTAS[k % len(TINTAS)]).save(ruta)
    return ruta
