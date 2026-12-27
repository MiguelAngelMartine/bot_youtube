"""LA FIGURA, DENTRO DEL SITIO (27-dic-2026, el usuario: «que las siluetas de los personajes queden mejor integradas con las imágenes del vídeo»;
aprobados los puntos 2 a 5; NO se pone nada del decorado por delante). Para cada figura en cada fondo:
  2. el borde se limpia (fuera la línea oscura del recorte) y recoge un poco de la luz del fondo;
  3. el color y la luz del lugar, a medias, sin tocar la cara (nunca en sombra); el cuerpo se oscurece hacia abajo;
  4. la sombra cae del lado contrario a la luz de la escena;
  5. fondo y figura llevan la misma curva de contraste y el mismo grano."""
import cv2
import numpy as np
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
_lab = lambda x: cv2.cvtColor(np.clip(x, 0, 1).astype(np.float32), cv2.COLOR_RGB2LAB)
_rgb = lambda x: np.clip(cv2.cvtColor(x.astype(np.float32), cv2.COLOR_LAB2RGB), 0, 1)
ESC = 1400 / 1700                                         # el fondo está 300 px por detrás (perspectiva de 1400)


def acabado(o, semilla=1, alfa=None):
    o = np.clip(o, 0, 1)
    o = o + (o * o * (3 - 2 * o) - o) * .24
    return np.clip(o * np.array([1.008, 1, .99]) + np.random.default_rng(semilla).normal(0, .010, o.shape[:2] + (1,)), 0, 1).astype(np.float32)


def limpia(a):
    """El color de los 3 px del borde se toma de dentro: así no arrastra el fondo de la foto original."""
    e = cv2.erode((a[..., 3] > .95).astype(np.uint8), np.ones((5, 5), np.uint8))
    if not e.any():
        return a
    _, l = cv2.distanceTransformWithLabels(1 - e, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    o = a.copy()
    for i in range(3):
        v = np.zeros(l.max() + 1, np.float32)
        v[l[e > 0]] = a[..., i][e > 0]
        o[..., i] = np.where(e > 0, a[..., i], v[l])
    o[..., 3] = np.clip((G(a[..., 3], .9) - .2) / .8, 0, 1)
    return o


def integra(a, fondo, cx, cy, persona=True, tam=1.0, luz=None):
    """luz: la de un decorado propio {lado: 1 izquierda/-1 derecha, tinte: [r,g,b] 0-1, fuerza, sombra}. tam: 1 = plano medio (cara de 300 px); 2 = primer plano. a: figura RGBA 0-1 (con margen); fondo: RGB 0-1 de 1600x2600; (cx, cy): centro de la cara en la figura. Se calcula para la
    colocación normal (persona en el centro, cara a 40 % de la altura): la luz del fondo va muy difuminada, así que vale para las demás."""
    h, w = a.shape[:2]
    f = limpia(a)
    A = f[..., 3]
    # el trozo de fondo que queda detrás de la figura
    M = np.float32([[ESC, 0, cx - 800 * ESC], [0, ESC, cy - (1300 - 260 / ESC) * ESC]])
    b = cv2.warpAffine(fondo, M, (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    L, B = _lab(f[..., :3]), _lab(b)
    m, an = A > .9, (G(A, 90) > .03) & (A < .05)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # de qué lado viene la luz: la mitad más clara del fondo
    lz = float(np.clip((B[:, :w // 2, 0].mean() - B[:, w // 2:, 0].mean()) / 22, -1, 1))   # + izquierda, - derecha
    if luz:
        lz = float(luz.get('lado', 1))
    if m.any() and an.any() and persona:
        mb, mf = B[an].mean(0), L[m].mean(0)
        L[..., 1] += (mb[1] - mf[1]) * .08
        L[..., 2] += (mb[2] - mf[2]) * .10
        L[..., 0] *= 1 + min(0., float(np.clip(mb[0] / max(mf[0], 1), .7, 1) - 1)) * .25
        lado = 1 - (luz or {}).get('sombra', .10) * np.clip((xx - cx) / (420 * tam) * lz, 0, 1)
        L[..., 0] *= lado * (1 - .40 * np.clip((yy - (cy + 480 * tam)) / (850 * tam), 0, 1))
    c = _rgb(L)
    borde = np.clip((1 - G(A, 7)) * 1.7 - .15, 0, 1) * A
    lf = G(b, 20)
    k = (borde * np.clip(lf.mean(-1) * 1.8, .10, .8) * .50)[..., None]
    if luz:                                               # el color de la escena baña la figura, y un filo de esa luz por su lado
        t = np.float32(luz.get('tinte', [1, 1, 1]))
        c = c * (1 + (t / max(t.mean(), .01) - 1) * luz.get('fuerza', .25)) * luz.get('brillo', 1.0)
        filo = np.clip(A - G(cv2.warpAffine(A, np.float32([[1, 0, lz * 9], [0, 1, 5]]), (w, h)), 5), 0, 1) * A
        c = 1 - (1 - np.clip(c, 0, 1)) * (1 - np.clip(t * filo[..., None] * luz.get('filo', .55), 0, 1))
        k = k * .4
    c = 1 - (1 - c) * (1 - lf * k)
    c = acabado(c, 2)
    dx, dy = int(lz * 46), 30                             # sombra: al lado contrario de la luz y un poco abajo
    s = np.clip(G(cv2.warpAffine(A, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h)), 34) * .40 + G(A, 12) * .20, 0, .55) * (1 - A) * (.35 if luz else 1)
    al = A + s
    return np.dstack([np.where(al[..., None] > 1e-4, c * A[..., None] / np.maximum(al, 1e-4)[..., None], 0), al]).astype(np.float32)
