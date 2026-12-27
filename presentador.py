"""FORMATO «PRESENTADOR» (21-nov-2026, decisión del usuario: «a partir de ahora se hace este formato siempre»).

- Fondos: SOLO los de Imagenes/Fondos, el que mejor corresponde a cada noticia (nada de la biblioteca ni FLUX).
- Presentador (Imagenes/Presentador): presente a la IZQUIERDA mientras el narrador lee el guion.
- Cita literal de un personaje: el presentador sale (fundido + desliz, nunca brusco) y entra el personaje
  (Imagenes/Políticos) con su frase en un bocadillo (karaoke: la palabra que suena, en amarillo) y su rótulo.
- Cruce de declaraciones: el que ataca se queda a la izquierda y el que replica entra por la DERECHA con su réplica; los
  dos bocadillos se ajustan al hueco entre ambos. Al terminar, salen y vuelve el presentador.
- La voz se graba POR TRAMOS (narración / cita) y entre tramos hay pausas medidas, para que cada cambio de imagen caiga en
  un silencio y el vídeo tenga ritmo.
- Si un personaje no tiene imagen en Imagenes/Políticos, el presentador se queda y aparece solo el bocadillo con su rótulo.

Uso: python presentador.py AAAA-MM-DD largo|N      (N = número de Short)
     python presentador.py catalogo                  (lista lo que hay en Imagenes/)"""
from __future__ import annotations

import json
import math
import os
import re
import subprocess
import sys
import time
import zlib
import unicodedata
import wave
import linecache
linecache.getlines(__file__)   # 13-dic-2026: el revisor de imagen identifica cada elemento por su línea de código; se
#                                guarda el texto al arrancar, así editar el fichero con un render en marcha no lo confunde
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

RAIZ = Path(__file__).parent
# 23-dic-2026 (fallo real: un Short de Grada 47 montado a mano salió con la marca de El Hoyformativo): si la carpeta del día
# es de Grada 47 (<fecha>-futbol), el entorno del canal se pone solo, igual que el ENV_MONTAJE de jornada_futbol.py
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1].endswith("-futbol"):
    for _k, _v in {"EH_IMAGENES": "futbol/imagenes", "EH_SIN_MARCA": "1", "EH_VELO": "1", "EH_SIN_FIGURA_IA": "1"}.items():
        os.environ.setdefault(_k, _v)
IMG = Path(os.environ.get("EH_IMAGENES") or (RAIZ / "Imagenes"))   # 27-nov-2026: otra carpeta (canal de fútbol)
PERSONAJES = "Políticos" if (IMG / "Políticos").exists() else "Personajes"
FUENTES = RAIZ / "fuentes"
FPS = 30
ROJO, AMARILLO = (200, 16, 46), (255, 205, 0)
MIN_PAL_CITA = 5          # citas más cortas («vivienda», «que es el PP») se quedan en la narración
MIN_PAL_CITA_SIEMPRE = 4  # 20-dic-2026: por debajo, la cita la lee el presentador aunque el guion diga quién la dice
PAUSA = {"P>Q": 0.55, "Q>puente": 0.25, "puente>Q": 0.3, "Q>Q": 0.4, "Q>P": 0.6, "seccion": 0.5}
TRANS = 0.4               # duración de entradas y salidas
# 28-nov-2026: ESTÁNDAR VISUAL (el usuario, tras las pruebas 1-3c: «aplica estas mejoras para que los vídeos a partir de
# ahora sigan estos cambios y tengan esta calidad»): subtítulos por frases sobre franja, cita larga por partes, relevos con
# corte seco a la vez que el fondo, cambio de pose y plano del presentador en los tramos de más de 5 s, poses extra por cita
# (IA/poses), acercamiento lento y continuo del fondo, palabras del remate en grande («golpes»), efectos de sonido suaves
# y etiqueta fuera de la zona de iconos. EH_VISUAL_CLASICO=1 vuelve al montaje anterior (solo para comparar).
VISUAL = os.environ.get("EH_VISUAL_CLASICO") != "1"
# 13-dic-2026 (el usuario aprueba la prueba del 8-0: «queda un poco mejor»), POR DEFECTO en los Shorts de los dos canales
# (cada una se apaga con su variable a "0"):
#  - intermedios sin pérdida: la única compresión con pérdida la hace postpro.py al final (solo Shorts)
#  - zonas seguras: lo que hay que leer queda por encima de la franja de abajo (título y canal de YouTube Shorts)
#  - revisor automático de imagen (revisor_imagen.py) y sonido v2 («tic» por columna, música fuera antes del remate)
SIN_PERDIDA = os.environ.get("EH_SIN_PERDIDA", "1") == "1"
ZONAS_SEGURAS = os.environ.get("EH_ZONAS_SEGURAS", "1") == "1"
ALTO_COLUMNAS = 920 if ZONAS_SEGURAS else 1040
# 13-dic-2026 (prueba «salto de calidad», todo gratis y en el servidor): fondo con profundidad real (la cámara se mece y
# lo cercano se mueve más que lo lejano), personajes con la misma luz que el fondo y desenfoque de movimiento en los golpes
CINE = os.environ.get("EH_CINE") == "1"
# 24-dic-2026 (prueba pedida por el usuario: ¿mejora un fondo en movimiento de Pexels/Pixabay?): EH_FONDO_VIDEO = ruta a
# un JSON {"nombre del fondo.png": "ruta/clip.mp4"}; ese fondo se pinta con el clip (ya recortado a vertical y en bucle de
# ida y vuelta, sin salto) en lugar de la imagen fija. Sin la variable, todo igual que siempre.
try:
    FONDO_VIDEO = json.loads(Path(os.environ["EH_FONDO_VIDEO"]).read_text(encoding="utf-8")) \
        if os.environ.get("EH_FONDO_VIDEO") else {}
except (OSError, ValueError):
    FONDO_VIDEO = {}


class _Clip:
    """Lee un clip fotograma a fotograma (en orden, rápido; salta solo si hace falta) y lo repite en bucle."""
    def __init__(self, ruta, W, H):
        import cv2
        self.cap, self.W, self.H = cv2.VideoCapture(str(ruta)), W, H
        self.n = max(2, int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT)))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
        self.i, self.im = -1, None

    def en(self, tt):
        import cv2
        k = int(max(0.0, tt) * self.fps) % (self.n - 1)
        if not (self.i <= k <= self.i + 3):
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k)
            self.i = k - 1
        while self.i < k:
            ok, fr = self.cap.read()
            if not ok:
                break
            self.i, self.im = self.i + 1, fr
        if self.im is None:
            return Image.new("RGB", (self.W, self.H))
        im = Image.fromarray(cv2.cvtColor(self.im, cv2.COLOR_BGR2RGB))
        return im if im.size == (self.W, self.H) else ImageOps.fit(im, (self.W, self.H), Image.BILINEAR)
PARALAJE = os.environ.get("EH_PARALAJE") == "1"   # 22-dic-2026: cámara con profundidad (largo() lo enciende)
TONO_FIG = ""                                          # el tono de la historia, también para las figuras de las escenas


BANDA_SR = 640                                         # ancho (px del original) de la franja que se ve en vertical


def _nitido(ruta, banda=BANDA_SR):
    """13-dic-2026: los fondos miden 1672x941 y en vertical se ampliaban al doble (borrosos). Se amplía x2 con IA
    (Swin2SR ligero, en CPU, por trozos de 256 px con solape; ~8 min la primera vez) SOLO la franja central que se ve en
    un Short, y se guarda en la caché. Devuelve (imagen x2, x0 de la franja en el original)."""
    import hashlib
    import numpy as np
    ruta = Path(ruta)
    im = Image.open(ruta).convert("RGB")
    x0 = max(0, (im.width - banda) // 2)
    clave = hashlib.sha1(f"{ruta.resolve()}:{ruta.stat().st_mtime_ns}:{banda}".encode()).hexdigest()[:16]
    cache = RAIZ / "cache" / "nitido" / f"{clave}.png"
    if cache.exists():
        return Image.open(cache).convert("RGB"), x0
    import torch
    from transformers import Swin2SRForImageSuperResolution
    from transformers import Swin2SRImageProcessorPil as Proc
    torch.set_num_threads(max(1, (os.cpu_count() or 2)))
    m = "caidas/swin2SR-lightweight-x2-64"
    proc, mod = Proc.from_pretrained(m), Swin2SRForImageSuperResolution.from_pretrained(m).eval()
    src = im.crop((x0, 0, x0 + min(banda, im.width), im.height))
    T, S_ = 256, 16
    out = np.zeros((src.height * 2, src.width * 2, 3), np.float32)
    for y in range(0, src.height, T - 2 * S_):
        for x in range(0, src.width, T - 2 * S_):
            a, b = max(0, x - S_), max(0, y - S_)
            tile = src.crop((a, b, min(src.width, a + T), min(src.height, b + T)))
            with torch.no_grad():
                r = mod(**proc(tile, return_tensors="pt")).reconstruction
            r = r.squeeze().clamp(0, 1).permute(1, 2, 0).numpy()[: tile.height * 2, : tile.width * 2]
            # se pega solo el centro del trozo (el solape se descarta: sin costuras)
            ix0, iy0 = (x - a) * 2, (y - b) * 2
            w_ = min(T - 2 * S_, src.width - x) * 2
            h_ = min(T - 2 * S_, src.height - y) * 2
            out[y * 2:y * 2 + h_, x * 2:x * 2 + w_] = r[iy0:iy0 + h_, ix0:ix0 + w_]
    res = Image.fromarray((out * 255).round().astype(np.uint8))
    cache.parent.mkdir(parents=True, exist_ok=True)
    res.save(cache)
    return res, x0


def _profundidad(ruta):
    """Mapa de profundidad del fondo (Depth Anything V2 Small, en CPU, ~40 s la primera vez; luego, de la caché).
    0 = lejos, 1 = cerca; suavizado para que el paralaje no rompa bordes."""
    import hashlib
    import numpy as np
    ruta = Path(ruta)
    clave = hashlib.sha1(f"{ruta.resolve()}:{ruta.stat().st_mtime_ns}".encode()).hexdigest()[:16]
    cache = RAIZ / "cache" / "profundidad" / f"{clave}.npy"
    if cache.exists():
        return np.load(cache)
    from transformers import pipeline
    pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device="cpu")
    d = pipe(Image.open(ruta).convert("RGB"))["predicted_depth"]
    a = (d.squeeze().numpy() if hasattr(d, "numpy") else np.array(d)).astype("float32")
    lo, hi = np.percentile(a, 2), np.percentile(a, 98)
    a = np.clip((a - lo) / max(hi - lo, 1e-6), 0, 1) ** 0.7
    cache.parent.mkdir(parents=True, exist_ok=True)
    np.save(cache, a.astype("float16"))
    return a


# ---------------------------------------------------------------- catálogo de imágenes
def _n(s):
    s = unicodedata.normalize("NFKD", (s or "").lower()).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s)).strip()


def _alfa(im):
    return im.mode == "RGBA" and im.getchannel("A").getextrema()[0] < 20


def _poses(ruta):
    """Una imagen puede traer varias poses en fila (lámina): se separan por las columnas vacías."""
    im = Image.open(ruta).convert("RGBA")
    a = np.asarray(im.getchannel("A")) > 20
    cols = a.any(axis=0)
    segs, ini = [], None
    for x, c in enumerate(list(cols) + [False]):
        if c and ini is None:
            ini = x
        elif not c and ini is not None:
            if x - ini > im.width * 0.06:
                segs.append((ini, x))
            ini = None
    if len(segs) <= 1:
        return [im]
    med = sorted(x1 - x0 for x0, x1 in segs)[len(segs) // 2]
    partidos = []
    for x0, x1 in segs:                                # dos poses que se tocan: se cortan por donde hay menos figura
        while x1 - x0 > med * 1.6:
            dens = a[:, x0:x1].sum(axis=0)
            lo, hi = int((x1 - x0) * 0.3), int((x1 - x0) * 0.7)
            c = x0 + lo + int(np.argmin(dens[lo:hi]))
            partidos.append((x0, c)); x0 = c
        partidos.append((x0, x1))
    segs = partidos
    return [im.crop((x0, 0, x1, im.height)) for x0, x1 in segs]


NOMBRES_POSES = []      # 22-dic-2026: el nombre de cada pose (p. ej. «brazos_cruzados»), en el orden de catalogo()


def catalogo():
    import imagen_fondo
    fondos = sorted(p for p in (IMG / "Fondos").glob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")
                    and not imagen_fondo.vetado(p.name))           # 26-dic-2026: los vetados por el usuario, nunca
    pres, laminas = [], []
    nom, nom_l = [], []
    for p in sorted((IMG / "Presentador").glob("*.png")):
        im = Image.open(p)
        if _alfa(im):
            ps = _poses(p)
            (pres if len(ps) == 1 else laminas).extend(ps)   # las sueltas (más resolución) primero
            (nom if len(ps) == 1 else nom_l).extend([re.sub(r"^Presentador\d+_?", "", p.stem).lower()] * len(ps))
    pres += laminas
    NOMBRES_POSES[:] = nom + nom_l
    pols = {}
    for p in sorted((IMG / PERSONAJES).rglob("*.png")):   # también subcarpetas (p. ej., «Nuevas»)
        if "poses" in p.relative_to(IMG / PERSONAJES).parts or "_originales" in p.parts:
            continue                                   # 28-nov-2026: poses extra (solo VISUAL) y originales con fondo
        im = Image.open(p)
        if not _alfa(im):
            continue                                   # sin fondo transparente (p. ej., fotos de grupo): no vale
        toks = _nombre_archivo(p)
        if toks and len(toks) <= 4:
            pols.setdefault(toks[-1], []).append(p)    # clave = apellido (última palabra del nombre)
            _NOMBRE[p] = toks
    # 19-dic-2026 (el usuario: «la biblioteca de imágenes tiene que ser común para ambos canales»; en el Short de
    # Puigdemont se creó con IA una figura que ya estaba en Imagenes/Políticos): si una persona no está en la biblioteca
    # del canal, se busca en la del otro (sin roles, siluetas ni instituciones, que son de cada canal)
    for otra in (RAIZ / "Imagenes" / "Políticos", RAIZ / "futbol" / "imagenes" / "Personajes"):
        if otra.resolve() == (IMG / PERSONAJES).resolve() or not otra.exists():
            continue
        for p in sorted(otra.rglob("*.png")):
            partes = p.relative_to(otra).parts
            if {"poses", "_originales", "Roles", "Instituciones", "Siluetas"} & set(partes):
                continue
            toks = _nombre_archivo(p)
            if not toks or len(toks) > 4 or any(_NOMBRE.get(r) == toks for r in pols.get(toks[-1], [])):
                continue                               # el canal ya tiene a esa misma persona: manda la suya
            try:
                if not _alfa(Image.open(p)):
                    continue
            except Exception:
                continue
            pols.setdefault(toks[-1], []).append(p)
            _NOMBRE[p] = toks
    return fondos, pres, pols


_NOMBRE = {}
# Apellidos que llevan varios políticos conocidos: solo se pone imagen si la cita trae también el nombre de pila.
APELLIDOS_AMBIGUOS = {"montero", "munoz", "garcia", "lopez", "martin", "perez", "gonzalez", "fernandez", "rodriguez"}


def _nombre_archivo(p):
    """«Feijoo_cuerpo_entero» → [feijoo]; «PedroSanchez» → [pedro, sanchez]; «IsabelDiazAyuso» → [isabel, diaz, ayuso]; «Mariano Rajoy» → [mariano, rajoy]."""
    base = re.sub(r"-\d+$", "", p.stem.split("_")[0])
    return _n(re.sub(r"(?<=[a-záéíóúñü])(?=[A-ZÁÉÍÓÚÑ])", " ", base)).split()


# 30-nov-2026 (el usuario elige la maqueta «6A · solo un filo de luz»): en un Short SIN caras, cada parte que habla (un
# medio, un club, LaLiga, un comité…) es una silueta de perfil con un filo de luz de su color, cara a cara en cruce.
_SILUETAS = {}
COLORES_SILUETA = [(255, 140, 40), (200, 30, 60), (40, 130, 230), (70, 180, 100)]
SILUETA_BASE = RAIZ / "futbol" / "imagenes" / "Personajes" / "Instituciones" / "PortavozPerfil.png"


def silueta(k):
    """Ruta de la silueta k (color k; las pares miran a la derecha, las impares a la izquierda), hecha una vez y guardada."""
    from PIL import ImageChops
    color = COLORES_SILUETA[k % len(COLORES_SILUETA)]
    mira = "der"                                      # siempre mirando a la derecha; a la derecha del cruce se voltea
    d = RAIZ / "cache" / "siluetas"
    d.mkdir(parents=True, exist_ok=True)
    ruta = d / f"perfil_{k % len(COLORES_SILUETA)}_{mira}.png"
    if not ruta.exists():
        base = Image.open(SILUETA_BASE).convert("RGBA")
        if mira == "izq":
            base = ImageOps.mirror(base)
        pad = 12
        im = Image.new("RGBA", (base.width + 2 * pad, base.height + 2 * pad), (0, 0, 0, 0))
        im.alpha_composite(base, (pad, pad))
        a = im.getchannel("A")
        filo = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(7)), a).filter(ImageFilter.GaussianBlur(1.5))
        luz = Image.new("RGBA", im.size, color + (0,))
        luz.putalpha(filo.point(lambda v: int(min(255, v * 0.95))))
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        out.alpha_composite(luz)
        out.alpha_composite(im)
        out.save(ruta)
    return ruta


_ROLES = {}
# 13-dic-2026 (el usuario: «recorta a Laporta con chubasquero y ponlo en la portada y donde salga en el vídeo»): el guion
# puede fijar la imagen de una persona solo para ese vídeo con «figuras» {nombre: ruta relativa al día}; manda sobre el
# catálogo y no entra en él (no aparece en otros vídeos)
_FIJAS = {}


def _fija_de(nombre):
    """Imagen fijada por el guion para alguien cuyo nombre del catálogo es «Laporta» o «Joan Laporta»."""
    n = _n(nombre)
    return next((r for q, r in _FIJAS.items() if q == n or q.split()[-1] == n.split()[-1]), None)


def fija_figuras(S, dia):
    _FIJAS.clear()
    for q, r in (S.get("figuras") or {}).items():
        if (Path(dia) / r).exists():
            _FIJAS[_n(q)] = Path(dia) / r


def siluetas_para(tramos, S=None):
    """1-dic-2026 (el usuario elige los personajes de ROL: cara en sombra y el nombre en la camiseta, «la misma estructura
    que para todos los personajes»): si en el Short hablan 2+ partes sin figura (aunque hable también alguien con cara), o
    el guion pone a alguien en «camisetas» {quien: texto}, cada una es un personaje de rol de pie, con su nombre (o su
    papel: «ENTREVISTADOR») estampado en la camiseta. Las siluetas de perfil (30-nov) quedan sin usar."""
    _SILUETAS.clear()
    _ROLES.clear()
    # 2-dic-2026 (el usuario: «no se monta ningún vídeo con un personaje con cara con sombra; si no tenemos el personaje
    # se crea y se hace el vídeo con él; si no se puede crear, su frase la dice el presentador»). Fallo real: Garamendi y
    # Quero salieron de rol porque el rol se ponía ANTES de intentar su figura con IA. Ya no hay roles ni siluetas:
    # sin_imagen() crea la figura que falta y, si no puede, la cita pasa al presentador.
    if os.environ.get("EH_ROLES") != "1":
        return
    import camisetas
    S = S or {}
    _, _, pols = catalogo()
    qs = list(dict.fromkeys(g["quien"] for g in tramos if g["tipo"] == "Q"))
    con = [q for q in qs if figura_de(q, pols, {})]
    camis = {_n(k): v for k, v in (S.get("camisetas") or {}).items()}
    sin = [q for q in qs if q not in con]
    elegidos = sin if len(sin) >= 2 else [q for q in sin if _n(q) in camis]
    for k, q in enumerate(elegidos):
        _ROLES[_n(q)] = camisetas.rol(camis.get(_n(q)) or q, k)
    if elegidos:
        print("ROLES con camiseta:", ", ".join(f"{q} ({camis.get(_n(q)) or q})" for q in elegidos))


# 20-dic-2026 (el usuario): un club que habla o al que se cita como institución sale con su ESCUDO, nunca con una persona
# (antes «FC Barcelona» se convirtió en una figura IA con la cara de Flick). Clave: nombre normalizado → fichero de Escudos.
CLUBES_ESCUDO = {"fc barcelona": "Barcelona", "barca": "Barcelona", "el barca": "Barcelona", "futbol club barcelona": "Barcelona",
          "club barcelona": "Barcelona", "real madrid": "RealMadrid", "real madrid cf": "RealMadrid",
          "el real madrid": "RealMadrid", "bayern": "Bayern", "inter": "Inter", "psg": "PSG",
          "paris saint germain": "PSG", "sunderland": "Sunderland"}


def escudo_de(nombre):
    f = CLUBES_ESCUDO.get(_n(nombre))
    ruta = ESCUDOS / f"{f}.png" if f else None
    return ruta if ruta and ruta.exists() else None


def figura_de(nombre, pols, uso):
    """Imagen del político (por apellido, sin tildes); si hay varias, va rotando para dar variedad."""
    if escudo_de(nombre):
        return escudo_de(nombre)
    if _n(nombre) == _n(PRES_CRUCE):                    # 5-dic-2026: el presentador como parte de un cruce
        poses = catalogo()[1]
        return poses[0] if poses else None
    if _FIJAS.get(_n(nombre)):
        return _FIJAS[_n(nombre)]
    if _ROLES.get(_n(nombre)):
        return _ROLES[_n(nombre)]
    if _SILUETAS.get(_n(nombre)):
        return _SILUETAS[_n(nombre)]
    toks = _n(nombre).split()
    for clave, rutas in pols.items():
        if clave in toks:
            # Apellidos comunes (Muñoz, Díaz…): si el archivo trae nombre de pila y la cita también, tienen que coincidir.
            resto = set(toks) - {clave}
            if clave in APELLIDOS_AMBIGUOS and not resto:
                continue                               # «Montero» a secas puede ser Irene o María Jesús: sin imagen
            # 24-nov-2026: con varias personas del mismo apellido (Irene y María Jesús Montero), la imagen es la del
            # nombre de pila que trae la cita (antes solo se miraba la primera imagen y la otra se perdía)
            if resto:
                rutas = [r for r in rutas if not set(_NOMBRE.get(r, [clave])[:-1]) or set(_NOMBRE.get(r, [clave])[:-1]) & resto]
                if not rutas:
                    continue
            # 23-nov-2026 (el usuario: «la imagen que siempre utilizas de Sánchez no es la mejor»): las recortadas de una
            # foto de grupo (Grupo/*_grupo.png, poca resolución) solo si no hay otra de esa persona
            buenas = [r for r in rutas if "_grupo" not in Path(str(r)).stem] or rutas
            k = uso.get(clave, 0)
            uso[clave] = k + 1
            return buenas[k % len(buenas)]
    return None


def _fondos_nuevos(idx, nuevos, fondos):
    """30-nov-2026: genera (OpenAI -> Gemini -> FLUX) los fondos que pidió el realizador para las noticias con -1, los
    guarda en <catálogo>/Fondos/ con su nombre descriptivo (biblioteca, para reutilizarlos) y los añade a `fondos`. Lo
    que no se pueda generar se queda en -1 (lo resuelve la elección por palabras clave)."""
    import imagen_fondo
    hechos = 0
    for k, x in enumerate(idx):
        pide = nuevos.get(str(k)) or nuevos.get(k) or {}
        if x != -1 or not pide.get("descripcion") or hechos >= 2:
            continue
        nombre = re.sub(r"[^\w\sáéíóúñüÁÉÍÓÚÑÜ,.'-]", "", str(pide.get("nombre") or "Fondo nuevo")).strip()[:80]
        destino = IMG / "Fondos" / (nombre.removesuffix(".png") + ".png")
        if destino in fondos:
            idx[k] = fondos.index(destino)
            continue
        try:
            motor = imagen_fondo.fondo_catalogo(pide["descripcion"], destino)
        except Exception as e:
            motor = None
            print(f"fondo nuevo «{destino.name}»: {type(e).__name__}")
        if motor:
            fondos.append(destino)
            idx[k] = len(fondos) - 1
            hechos += 1
            print(f"fondo nuevo «{destino.name}» ({motor}), guardado en {destino.parent}")
    return idx


CAMPO = "A pie de campo con el césped verde.png"
# 5-dic-2026 (el usuario: «las promesas las cita Laporta y las realidades el presentador, como un cruce de declaraciones,
# ambos en pantalla»): en «quien_citas», el nombre «Presentador» hace que esa frase la diga el presentador DENTRO del
# cruce (a la derecha, con su globo y su rótulo), sin comillas en pantalla. Ver «fondos_tramos» en short().
PRES_CRUCE = "Presentador"
_FUTBOLISTA = re.compile(r"\b(jugador|jugadora|futbolista|lateral|delantero|delantera|portero|portera|defensa|central|"
                         r"centrocampista|mediocentro|extremo|capit[aá]n|interior|pivote)\b", re.I)


def son_futbolistas(S):
    """Los protagonistas del Short (los que tienen cita) son futbolistas, según su cargo en `cargos`."""
    cargos = S.get("cargos") or {}
    quienes = set((S.get("quien_citas") or {}).values()) or {S.get("quien", "")}
    cs = [cargos.get(q, "") for q in quienes if q]
    return bool(cs) and sum(bool(_FUTBOLISTA.search(c)) for c in cs) * 2 >= len(cs)


def elige_fondos(textos, fondos, cache=None):
    """El fondo que mejor corresponde a cada noticia (Gemini mira los nombres; si no responde, por palabras clave).
    Evita repetir el mismo fondo en noticias seguidas."""
    if cache and cache.exists():
        try:
            el = json.loads(cache.read_text(encoding="utf-8"))
            if len(el) == len(textos) and all((IMG / "Fondos" / x).exists() for x in el):
                return [IMG / "Fondos" / x for x in el]
        except ValueError:
            pass
    nombres = [f.stem for f in fondos]
    idx = None
    futbol = PERSONAJES == "Personajes"
    try:
        import gem
        # 30-nov-2026 (el usuario: «cuando necesites un personaje o fondo puedes utilizar OpenAI para generarlo; todo lo
        # que se genere se guarda en nuestra biblioteca; igual para ambos canales»): si NINGÚN fondo muestra el lugar de
        # la noticia, -1 y la descripción de uno nuevo, que se genera y se queda en el catálogo para reutilizarlo
        r = gem.pide(("Eres realizador de un canal de fútbol español. Para cada NOTICIA elige el FONDO (por su número) "
                      "que mejor corresponde al lugar de la que habla (estadio, sala de prensa, ciudad deportiva, sede de "
                      "un club o de LaLiga, juzgado...). Es el fondo del PRESENTADOR: SIEMPRE un sitio de fútbol "
                      "relacionado con lo que se cuenta, nunca un lugar político ni ajeno al fútbol aunque la noticia "
                      "toque la política; si los protagonistas son futbolistas, «A pie de campo con el césped verde». "
                      if futbol else
                      "Eres realizador de un informativo de política española. Para cada NOTICIA elige el FONDO (por su "
                      "número) que mejor corresponde al lugar o institución de la que habla (Gobierno/Moncloa, Congreso, "
                      "Senado, Parlamento Europeo, rueda de prensa, sede de un partido...). ") +
                     "No repitas el mismo fondo en dos noticias seguidas si hay otro que encaje. Si NINGÚN fondo muestra "
                     "el lugar o la institución de una noticia (p. ej., el Senado, un parlamento autonómico, la sede de un "
                     "partido, un estadio concreto), pon -1 y descríbelo en «nuevos» (como mucho 2): «nombre», en español "
                     "y descriptivo como los de la lista, y «descripcion», en inglés, del edificio o el lugar REAL tal como "
                     "es por fuera (dónde está, estilo, materiales, elementos que lo distinguen y que NO tiene: p. ej., el "
                     "Senado no tiene los leones del Congreso), sin personas ni texto.\nFONDOS:\n" +
                     "\n".join(f"{i}. {n}" for i, n in enumerate(nombres)) + "\n\nNOTICIAS:\n" +
                     "\n".join(f"{i}. {t[:500]}" for i, t in enumerate(textos)) +
                     '\n\nResponde SOLO JSON: {"fondos": [numero_de_fondo_por_cada_noticia], "nuevos": {"numero_de_noticia":'
                     ' {"nombre": "...", "descripcion": "..."}}}', como_json=True)
        idx = [int(x) for x in (r or {}).get("fondos", [])]
        if len(idx) != len(textos) or any(not -1 <= x < len(fondos) for x in idx):
            idx = None
        else:
            idx = _fondos_nuevos(idx, (r or {}).get("nuevos") or {}, fondos)
    except Exception:
        idx = None
    if idx is None or -1 in idx:
        claves = {"moncloa": "moncloa gobierno presidente ministro consejo", "congreso": "congreso diputados sesion pleno",
                  "hemiciclo": "pleno hemiciclo votacion diputados debate", "europeo": "europa bruselas europeo ue",
                  "podio": "rueda prensa comparecencia anuncia", "senado": "senado senadores"}
        pal, prev = [], -1
        nombres = [f.stem for f in fondos]             # con los recién generados
        for t in textos:
            nt = _n(t)
            pts = []
            for i, n in enumerate(nombres):
                nn = _n(n)
                p = sum(nt.count(w) for k, ws in claves.items() if k in nn for w in ws.split())
                pts.append((p - (5 if i == prev else 0), -i))
            prev = max(range(len(fondos)), key=lambda i: pts[i])
            pal.append(prev)
        idx = pal if idx is None else [p if x == -1 else x for x, p in zip(idx, pal)]   # lo que no se pudo generar
    out = [fondos[i] for i in idx]
    if cache:
        cache.write_text(json.dumps([f.name for f in out], ensure_ascii=False), encoding="utf-8")
    return out


# ---------------------------------------------------------------- guion -> tramos
def _quien_de_cita(texto, m, defecto, conocidas):
    """Quién dice la cita m (re.Match sobre texto): el hablante explícito de su frase; si no, el de por defecto."""
    import render_ambiente as RA

    class _T:
        @staticmethod
        def en(k):
            return k
    qs = RA._citas_timeline(texto, 0, texto, _T, conocidas, defecto)
    for a, b, p in qs:
        if a <= m.start() + 1 and m.end() - 1 <= b + 1:
            return p
    return defecto


_NO_PILA = {"y", "e", "o", "ni", "pero", "ademas", "tambien", "mientras", "ahora", "hoy", "ayer", "luego", "entonces",
            "presidente", "presidenta", "ministro", "ministra", "lider", "portavoz", "candidato", "candidata", "el", "la",
            "vicepresidenta", "vicepresidente", "secretario", "secretaria", "expresidente", "exministro", "alcalde",
            "alcaldesa", "senor", "senora", "don", "dona"}


def _apellidos(frag, conocidas):
    """Personas conocidas nombradas en frag que NO son destinatario («a/contra/sobre Fulano»), en orden de aparición."""
    out = []
    for mm in re.finditer(r"\b([A-ZÁÉÍÓÚÑ][\wáéíóúñ]+)\b", frag):
        w = mm.group(1)
        if re.search(r"\b(?:a|al|contra|para|sobre|con|que|imitando a|de)\s+(?:\w+\s+){0,2}$", frag[:mm.start()]):
            continue
        previa = re.search(r"\b([A-ZÁÉÍÓÚÑ][\wáéíóúñ]+)\s+$", frag[:mm.start()])
        # 22-nov-2026: «Cayetana Álvarez» no es «Pepe Álvarez»: si delante va un nombre de pila, tiene que ser el suyo
        pila = _n(previa.group(1)) if previa and _n(previa.group(1)) not in _NO_PILA else None
        n = next((n for n, _ in conocidas if _n(n).split()[-1:] == [_n(w)] and (pila is None or pila in _n(n).split())),
                 None)
        if n and n not in out:
            out.append(n)
    return out


def _quien_antes(texto, m, conocidas):
    """Formato presentador: quién dice la cita va JUSTO ANTES, como sujeto de la frase que la introduce
    («Feijóo saca las entradas en Ceuta, y añade: «…»»). Si en esa frase hay más de un posible hablante, no se adivina."""
    ini = max([texto.rfind(x, 0, m.start()) for x in (". ", "! ", "? ", "». ")] + [-1]) + 1
    frag = re.sub(r"«[^»]*»", " ", texto[ini:m.start()])
    if not frag.strip():
        return None
    ns = _apellidos(frag, conocidas)
    return ns[0] if len(ns) == 1 else None


def _quien_despues(texto, m, conocidas):
    """El gancho abre la pieza y quién lo dice va justo DESPUÉS («…». Sánchez ataca a Feijóo). SOLO si la cita abre su
    frase (si no, la frase siguiente habla de otra cosa)."""
    ini = max([texto.rfind(x, 0, m.start()) for x in (". ", "! ", "? ", "». ", ": ")] + [-1]) + 1
    if texto[ini:m.start()].strip():
        return None
    sig = texto[m.end():m.end() + 90]
    sig = re.split(r"[.!?]\s", sig, maxsplit=1)[0]
    for w in re.findall(r"\b([A-ZÁÉÍÓÚÑ][\wáéíóúñ]+)\b", sig)[:2]:
        if re.search(r"\b(?:a|al|contra|para|sobre)\s+(?:\w+\s+){0,2}" + re.escape(w), sig):
            continue
        for n, _ in conocidas:
            if _n(n).split()[-1:] == [_n(w)]:
                return n
    return None


def tramos_de(texto, defecto="", conocidas=(), quien_de=None):
    """Parte el texto que lee la voz en tramos: {"tipo": "P"|"Q", "di", "quien"?}. Una cita literal de 4+ palabras de
    alguien identificado es un tramo Q (sale el personaje); lo demás es narración del presentador (P)."""
    out, pos = [], 0
    for m in re.finditer(r"«([^»]+)»[.,;:]?", texto):
        cita = m.group(1)
        explicita = quien_de(cita) if quien_de else None     # 23-nov-2026: si el guion dice quién la dice, vale aunque
        if len(cita.split()) < MIN_PAL_CITA and not explicita:  # sea corta («Educación socialista»)
            continue
        # 20-dic-2026 (el usuario: «hay imágenes que no son fluidas, sobre todo cuando las citas son cortas y entra el
        # personaje»; NORMAS: «Citas de menos de 4 palabras se quedan en la narración» y 9-dic: una cita corta hace saltar
        # del presentador al personaje y vuelta): AUNQUE el guion diga quién la dice, con menos de 4 palabras la lee el
        # presentador («Voy con España» entraba y salía Laporta en 0,6 s)
        if len(cita.split()) < MIN_PAL_CITA_SIEMPRE:
            continue
        # 22-nov-2026 (fallo real: «Vamos a seguir votando al PSOE», de 8 veteranos, salió con Sánchez; y la ironía de
        # Urtasun «con Rufián» salió con Rufián): si la cita la introduce una frase («X firman:», «Y Fulano ironiza…:»)
        # y en ella no consta un único hablante conocido, NO se adivina: la lee el presentador. Las conjeturas
        # (_quien_de_cita, _quien_despues) solo valen cuando la cita abre su frase.
        ini_f = max([texto.rfind(x, 0, m.start()) for x in (". ", "! ", "? ", "». ")] + [-1]) + 1
        presentada = bool(re.sub(r"«[^»]*»", " ", texto[ini_f:m.start()]).strip())
        quien = (quien_de(cita) if quien_de else None) or _quien_antes(texto, m, conocidas) \
            or (None if presentada else (_quien_de_cita(texto, m, defecto, conocidas) or _quien_despues(texto, m, conocidas)))
        if not quien and presentada and out and out[-1]["tipo"] == "Q":
            # 23-nov-2026: «…». Les acusa de «…»: la frase siguiente a una cita, sin nombre nuevo y con un verbo de
            # continuidad, es del MISMO hablante (nunca con «responde/contesta/replica», que indican a otro)
            frag = re.sub(r"«[^»]*»", " ", texto[ini_f:m.start()])
            entre = texto[pos:m.start()]
            if not _apellidos(frag, conocidas) and len(re.findall(r"[.!?]\s", entre)) <= 1 \
                    and re.search(r"\b(acusa|acusan|añade|insiste|remata|sigue|advierte|avisa|critica|pide|exige|"
                                  r"denuncia|recuerda|asegura|zanja|subraya|tacha|llama)\b", frag, re.I) \
                    and not re.search(r"\b(responde|contesta|replica|le dice)\b", frag, re.I) \
                    and not re.search(r"\b(PSOE|PP|Vox|Sumar|Podemos|ERC|Junts|Bildu|PNV|Frente Amplio|Gobierno|Ferraz|"
                                      r"G[eé]nova|Moncloa|partido|ministerio|fuentes|comunicado)\b", frag):
                # 26-nov-2026 (fallo real: «El PSOE le pide desde Ferraz: «…»» salió en el globo de Feijóo): si la frase
                # trae otro sujeto (un partido, el Gobierno, una sede…), la cita NO es del hablante anterior
                quien = out[-1]["quien"]
        if not quien:
            continue
        antes = texto[pos:m.start()].strip()
        if antes:
            out.append({"tipo": "P", "di": antes})
        di = m.group(0).strip()
        if not di.endswith((".", "»")):                   # 28-nov-2026: «…», salía «…»» (se le añadía otra comilla)
            di = di.rstrip(",;:")
            di = di if di.endswith("»") else di + "»"
        out.append({"tipo": "Q", "di": di.rstrip(",;:") if di.endswith(("»,", "»;", "»:")) else di, "quien": quien,
                    "cita": cita})
        pos = m.end()
    resto = texto[pos:].strip()
    if resto:
        out.append({"tipo": "P", "di": resto})
    # 23-nov-2026 (el usuario: «parte de la cita quedó fuera del globo»): si la cita va en MITAD de una frase («Les acusa de
    # «…» con el voto útil.»), la frase entera va en el globo (las comillas marcan lo literal) y el presentador no vuelve
    # solo para decir la cola. Antes: el trozo sin puntuación justo delante de las comillas; después: la cola que sigue
    # en minúscula hasta el punto (8 palabras como mucho).
    for i, g in enumerate(out):
        if g["tipo"] != "Q":
            continue
        if i > 0 and out[i - 1]["tipo"] == "P":
            prev = out[i - 1]["di"]
            corte = max(prev.rfind(x) for x in (". ", "! ", "? ", ": ", "». ", "; "))
            frag = prev[corte + 2:] if corte >= 0 else prev
            if frag and len(frag.split()) <= 5 and not frag.rstrip().endswith((":", ".", "!", "?", ";")):
                g["di"] = frag.strip() + " " + g["di"]
                out[i - 1]["di"] = prev[:corte + 1].strip() if corte >= 0 else ""
        if i + 1 < len(out) and out[i + 1]["tipo"] == "P" and not g["di"].rstrip().endswith((".", "!", "?")):
            sig = out[i + 1]["di"]
            m2 = re.match(r"([a-záéíóúñ][^.!?]*[.!?])\s*", sig)
            if m2 and len(m2.group(1).split()) <= 8:
                g["di"] = g["di"].rstrip(",;:") + " " + m2.group(1)
                out[i + 1]["di"] = sig[m2.end():].strip()
    out = [g for g in out if g["tipo"] == "Q" or g["di"]]
    # puentes y cruces: narración corta entre dos citas -> el primero se queda; si es otra persona, entra a la derecha
    for i, g in enumerate(out):
        if g["tipo"] == "P" and 0 < i < len(out) - 1 and out[i - 1]["tipo"] == "Q" and out[i + 1]["tipo"] == "Q" \
                and len(g["di"].split()) <= 12:
            g["puente"] = True
    return out


_FIGURA_INTENTADA = set()


def sin_imagen(tr):
    """21-nov-2026 (el usuario): una cita con globo va SIEMPRE con el personaje que la dice. Si no hay imagen de esa
    persona en Imagenes/Políticos, la lee el presentador SIN globo (como narración) y se avisa por Telegram de la imagen
    que falta. Además, la misma persona escrita de dos formas («Feijóo», «Alberto Núñez Feijóo») es UNA sola: con dos
    nombres salía dos veces en pantalla, a cada lado, con los globos encima. Devuelve los nombres sin imagen."""
    _, _, pols = catalogo()
    uso, faltan, canon = {}, [], {}
    for g in tr:
        if g["tipo"] != "Q":
            continue
        r = figura_de(g["quien"], pols, uso)
        if r is None and g["quien"] not in _FIGURA_INTENTADA:
            # 28-nov-2026 (el usuario: «cuando falte una imagen haz lo mismo y la guardas»): se hace con IA desde sus
            # fotos reales y el estilo del catálogo (figura_ia.py), se guarda en <catálogo>/IA/ y se le manda al usuario
            _FIGURA_INTENTADA.add(g["quien"])
            try:
                import figura_ia
                if figura_ia.crea(g["quien"], IMG / PERSONAJES,
                                  contexto="fútbol" if PERSONAJES == "Personajes" else "política"):
                    _, _, pols = catalogo()
                    r = figura_de(g["quien"], pols, uso)
            except Exception as e:
                print(f"figura IA de {g['quien']}: {type(e).__name__}: {e}")
        if r is None:
            g["tipo"], g["sin_imagen"] = "P", g["quien"]
            faltan.append(g["quien"])
            continue
        tk = _n(g["quien"]).split()                      # la PERSONA (no la imagen: hay dos de Feijóo y se alternan)
        g["pid"] = " ".join(tk) if tk and tk[-1] in APELLIDOS_AMBIGUOS else (tk[-1] if tk else str(r))
        if len(g["quien"]) > len(canon.get(g["pid"], "")):
            canon[g["pid"]] = g["quien"]
    for g in tr:
        if g.get("pid"):
            g["quien"] = canon[g["pid"]]
        g.pop("puente", None)
    for i, g in enumerate(tr):                           # puentes otra vez, con las citas que quedan
        # 22-dic-2026 (el usuario: cara a cara en las réplicas): si la narración presenta una RÉPLICA de otra persona
        # («…responde que», «le contesta»), hasta 25 palabras siguen siendo puente y los dos quedan cara a cara
        replica = bool(re.search(r"\b(respond|contest|replic|le dice|le suelta|le recuerda|le afea)", g.get("di", "").lower()))
        if g["tipo"] == "P" and 0 < i < len(tr) - 1 and tr[i - 1]["tipo"] == "Q" and tr[i + 1]["tipo"] == "Q" \
                and (len(g["di"].split()) <= 12 or (replica and len(g["di"].split()) <= 25
                                                    and tr[i - 1].get("quien") != tr[i + 1].get("quien"))) \
                and not tr[i - 1].get("seccion_fin") and not g.get("seccion_fin"):
            g["puente"] = True                           # nunca de una noticia a otra
    return sorted(set(faltan))


def avisa_sin_imagen(fecha, pieza, faltan):
    faltan = [q for q in faltan if not es_medio(q)]     # 30-nov-2026: un medio sale en su recorte de periódico
    if not faltan:
        return
    txt = (f"{pieza}: falta la imagen de {', '.join(faltan)} en Imagenes/Políticos. Su cita la ha leído el presentador "
           f"sin globo. Si la añades, se rehace con su personaje.")
    print("AVISO:", txt)
    try:
        import notifica
        notifica.aviso(fecha, "🖼️ " + txt)
    except (SystemExit, Exception) as e:
        print(f"(Telegram: {e})")


def _ordena_lados(tr):
    """Marca cada cita con su lado y su grupo: un grupo es una cita y sus réplicas seguidas (con puentes cortos)."""
    grupo = -1
    for i, g in enumerate(tr):
        if g["tipo"] != "Q":
            continue
        prev = next((tr[j] for j in range(i - 1, -1, -1) if not tr[j].get("puente")), None)
        sigue = prev is not None and prev["tipo"] == "Q" and prev.get("grupo") is not None
        if sigue and prev["quien"] != g["quien"] and prev.get("lado") == "izq" and \
                not any(x.get("lado") == "der" for x in tr if x.get("grupo") == prev["grupo"]):
            g["lado"], g["grupo"] = "der", prev["grupo"]
        elif sigue and prev["quien"] == g["quien"]:
            g["lado"], g["grupo"] = prev["lado"], prev["grupo"]
        elif sigue and any(x.get("grupo") == prev["grupo"] and x.get("quien") == g["quien"] for x in tr[:i] if x["tipo"] == "Q"):
            # 1-dic-2026 (formato conversación): contesta el que YA está en el cruce (Pedrerol responde a Uri Sabat): la
            # escena sigue con los dos en pantalla, cada uno en su lado
            g["lado"], g["grupo"] = next(x["lado"] for x in tr[:i] if x.get("grupo") == prev["grupo"] and x.get("quien") == g["quien"]), prev["grupo"]
        else:
            grupo += 1
            g["lado"], g["grupo"] = "izq", grupo
    # 22-nov-2026: un tramo corto entre citas de GRUPOS distintos no es un puente: lo dice el presentador en pantalla
    # (si no, el escenario se quedaba vacío con el subtítulo hasta que entraba el siguiente)
    for i, g in enumerate(tr):
        if g.get("puente") and 0 < i < len(tr) - 1 and tr[i - 1].get("grupo") != tr[i + 1].get("grupo"):
            g.pop("puente")
    return tr


# ---------------------------------------------------------------- voz por tramos
def _locuta_entero(tramos, tmp, t_ini=0.0):
    """21-nov-2026 (estándar del usuario): la voz lee de corrido cada bloque (un Short, una sección del largo; el cierre
    aparte) y los tramos se sacan de los tiempos de sus palabras. Las pausas las pone el guion (y las comillas)."""
    import voz
    bloques, cur = [], []
    for g in tramos:
        if g.get("cierre") and cur:
            bloques.append(cur)
            cur = []
        cur.append(g)
        if g.get("seccion_fin") or g.get("cierre"):
            bloques.append(cur)
            cur = []
    if cur:
        bloques.append(cur)
    sr, ch, trozos, t = 48000, 2, [], t_ini
    grabado = {}
    if voz.motor() == "gemini" and len(bloques) > 1:
        # 13-dic-2026 (cuota gratuita de Gemini, ~10 peticiones al día por clave): los bloques seguidos van en UNA
        # petición (hasta ~500 palabras) y el audio se corta por las palabras de cada bloque; la pausa entre secciones
        # se pone igual que antes. El control de voz pide exactamente el mismo texto: misma toma, de la caché.
        grupos, cur, n_ = [], [], 0
        for k, bl in enumerate(bloques):
            nw = sum(len(g["di"].split()) for g in bl)
            if cur and n_ + nw > 500:
                grupos.append(cur); cur, n_ = [], 0
            cur.append(k); n_ += nw
        if cur:
            grupos.append(cur)
        for gi, ks in enumerate(grupos):
            wav = tmp / f"grupo_{gi:03d}.wav"
            texto = " ".join(" ".join(g["di"] for g in bloques[k]) for k in ks)
            pal, _ = voz.locuta([{"di": texto}], "normal", wav, cola=0.0)
            with wave.open(str(wav)) as w:
                sr, ch = w.getframerate(), w.getnchannels()
                x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, ch)
            i = 0
            for j, k in enumerate(ks):
                nw = sum(len(g["di"].split()) for g in bloques[k])
                ps = pal[i:i + nw]
                sig = pal[i + nw] if i + nw < len(pal) else None
                a_ = max(0.0, ps[0][0] - 0.05) if j else 0.0
                b_ = min(sig[0] - 0.02, ps[-1][1] + 0.12) if sig else len(x) / sr
                grabado[k] = (x[int(a_ * sr):int(b_ * sr)], [(p0 - a_, p1 - a_, w_) for p0, p1, w_ in ps])
                i += nw
    for k, bl in enumerate(bloques):
        if k in grabado:
            x, pal = grabado[k]
        else:
            wav = tmp / f"bloque_{k:03d}.wav"
            texto = " ".join(g["di"] for g in bl)
            pal, _ = voz.locuta([{"di": texto}], "normal", wav, cola=0.0)
            with wave.open(str(wav)) as w:
                sr, ch = w.getframerate(), w.getnchannels()
                x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, ch)
        amp = np.abs(x[:, 0].astype(np.int32))
        # 13-dic-2026 (el usuario: «cuando dice temperatura y día suena muy abrupto»): la cola tras la última sílaba
        # pasa de 0,08 s a 0,25 s con un fundido corto, para que la última palabra respire y no corte en seco
        fin = int(np.nonzero(amp > 300)[0][-1]) + int(0.25 * sr) if (amp > 300).any() else len(x)
        x = x[:min(len(x), fin)].copy()
        if len(x) > int(0.15 * sr):
            nf_ = int(0.15 * sr)
            x[-nf_:] = (x[-nf_:].astype(np.float32) * np.linspace(1, 0, nf_)[:, None]).astype(np.int16)
        i = 0
        for g in bl:
            n = len(g["di"].split())
            ps = pal[i:i + n] or pal[-1:]
            i += n
            g.update({"t0": t + ps[0][0], "t1": t + ps[-1][1], "pal": [(p[2], t + p[0], t + p[1]) for p in ps]})
        dur = len(x) / sr
        sig = bloques[k + 1][0] if k + 1 < len(bloques) else None
        pausa = 0.0 if sig is None else (0.3 if sig.get("cierre") else PAUSA["seccion"])
        trozos += [x, np.zeros((int(pausa * sr), ch), dtype=np.int16)]
        t += dur + pausa
    audio = np.concatenate(trozos)
    audio, extra = _huecos_de_escena(tramos, audio, sr, t_ini)
    t += extra
    with wave.open(str(tmp / "voz.wav"), "wb") as w:
        w.setnchannels(audio.shape[1]); w.setsampwidth(2); w.setframerate(sr); w.writeframes(audio.tobytes())
    env = np.abs(audio[:, 0].astype(np.float32))
    n = int(sr / FPS)
    env = np.array([env[i * n:(i + 1) * n].mean() if i * n < len(env) else 0 for i in range(len(env) // n + 2)])
    env = np.convolve(env / (env.max() + 1e-6), np.ones(4) / 4, "same")
    return t, env


HUECO_ESCENA = 0.42 if VISUAL else 0.85   # 27-dic-2026: con corte seco basta (0,85 s sonaba a corte en las citas)
#                           s de silencio mínimo en cada cambio de escena (sale uno del todo y luego entra el otro)


def _escena_de(g):
    """Quién está en pantalla en este tramo: el presentador, o el grupo de personajes de la cita. El puente de un cruce
    no cambia de escena."""
    if g["tipo"] == "Q":
        return ("G", g.get("grupo"))
    return None if g.get("puente") else "P"


def _huecos_de_escena(tramos, audio, sr, t_ini):
    """22-nov-2026 (el usuario: «no se puede solapar nada, ni personajes entre ellos ni bocadillos… si hay que añadir una
    pausa para que dé tiempo a que salga uno y entre otro, que se añada»). En cada cambio de escena (presentador ↔
    personajes, o de un cruce a otro) alarga el silencio de la voz hasta HUECO_ESCENA, cortando en mitad del silencio que
    ya hay, y corre los tiempos de lo que viene después. La salida tarda 0,05 + TRANS s y la entrada empieza 0,3 s antes
    de hablar: con 0,85 s no coinciden nunca."""
    cortes, prev = [], None
    for k, g in enumerate(tramos):
        esc = _escena_de(g)
        if esc is None:
            continue
        if prev is not None and esc != prev[1]:
            a = tramos[prev[0]]
            falta = HUECO_ESCENA - (g["t0"] - a["t1"])
            if falta > 0.01:
                cortes.append(((a["t1"] + g["t0"]) / 2, falta, k))
        prev = (k, esc)
    if not cortes:
        return audio, 0.0
    trozos, desde, extra = [], 0, 0.0
    ch = audio.shape[1]
    for mitad, falta, k in cortes:
        i = max(desde, min(len(audio), int((mitad - t_ini) * sr)))
        trozos += [audio[desde:i], np.zeros((int(falta * sr), ch), dtype=np.int16)]
        desde = i
        for g in tramos[k:]:                           # todo lo que viene después se corre
            g["t0"] += falta; g["t1"] += falta
            g["pal"] = [(p, a + falta, b + falta) for p, a, b in g.get("pal", [])]
        extra += falta
    trozos.append(audio[desde:])
    return np.concatenate(trozos), extra


# 13-dic-2026 (el usuario: «dos victimismos al final, como si fuera Gollum con el anillo hablando solo»): voz más aguda,
# rasposa, con eco corto y más baja. No cambia la duración (los tiempos de las palabras siguen valiendo).
SUSURRO = ("asetrate=48000*1.12,aresample=48000,atempo=0.893,highpass=f=350,lowpass=f=7000,"
           "acrusher=bits=10:mix=0.25,aecho=0.8:0.55:45|90:0.35|0.2,volume=0.6")


def susurro(wav, tramos, desde):
    """Aplica SUSURRO a la voz desde la palabra «desde» (la última vez que sale) hasta el final del wav."""
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
    claves = [re.sub(r"[^\w]", "", _n(x)) for x in desde.split()]
    claves = [c for c in claves if c]
    pal = [(re.sub(r"[^\w]", "", _n(w)), a) for g in tramos for w, a, b in (g.get("pal") or [])]
    t0 = None                                          # la ÚLTIMA vez que sale la frase entera
    for k in range(len(pal) - len(claves) + 1):
        if [x for x, _ in pal[k:k + len(claves)]] == claves:
            t0 = pal[k][1]
    if t0 is None:
        print(f"AVISO susurro: no encuentro «{desde}»")
        return
    wav = Path(wav)
    ini, efe, out = wav.with_name("s_ini.wav"), wav.with_name("s_efe.wav"), wav.with_name("s_out.wav")
    corte = max(0.0, t0 - 0.12)
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(wav), "-t", f"{corte:.3f}", str(ini)], check=True)
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{corte:.3f}", "-i", str(wav), "-af", SUSURRO, "-ar", "48000",
                    "-ac", "2", "-c:a", "pcm_s16le", str(efe)], check=True)
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(ini), "-i", str(efe), "-filter_complex",
                    "[0:a][1:a]concat=n=2:v=0:a=1[o]", "-map", "[o]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
                    str(out)], check=True)
    out.replace(wav)
    ini.unlink(missing_ok=True); efe.unlink(missing_ok=True)


def locuta_tramos(tramos, tmp, t_ini=0.0):
    import voz
    if getattr(voz, "LECTURA_ENTERA", False):
        return _locuta_entero(tramos, tmp, t_ini)
    sr, trozos, t = 48000, [], t_ini
    for k, g in enumerate(tramos):
        wav = tmp / f"tramo_{k:03d}.wav"
        pal, _ = voz.locuta([{"di": g["di"]}], "normal", wav, cola=0.0)
        with wave.open(str(wav)) as w:
            sr, ch = w.getframerate(), w.getnchannels()
            x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, ch)
        # recorta el silencio del final (la pausa la ponemos nosotros, medida)
        amp = np.abs(x[:, 0].astype(np.int32))
        # 13-dic-2026 (el usuario: «cuando dice temperatura y día suena muy abrupto»): la cola tras la última sílaba
        # pasa de 0,08 s a 0,25 s con un fundido corto, para que la última palabra respire y no corte en seco
        fin = int(np.nonzero(amp > 300)[0][-1]) + int(0.25 * sr) if (amp > 300).any() else len(x)
        x = x[:min(len(x), fin)].copy()
        if len(x) > int(0.15 * sr):
            nf_ = int(0.15 * sr)
            x[-nf_:] = (x[-nf_:].astype(np.float32) * np.linspace(1, 0, nf_)[:, None]).astype(np.int16)
        dur = len(x) / sr
        g.update({"t0": t, "t1": t + dur, "pal": [(p[2], t + p[0], t + p[1]) for p in pal]})
        sig = tramos[k + 1] if k + 1 < len(tramos) else None
        if sig is None:
            pausa = 0.0
        elif g.get("seccion_fin"):
            pausa = PAUSA["seccion"]
        elif g["tipo"] == "P" and sig["tipo"] == "Q":
            pausa = PAUSA["puente>Q"] if g.get("puente") else PAUSA["P>Q"]
        elif g["tipo"] == "Q" and sig.get("puente"):
            pausa = PAUSA["Q>puente"]
        elif g["tipo"] == "Q" and sig["tipo"] == "Q":
            pausa = PAUSA["Q>Q"]
        elif g["tipo"] == "Q":
            pausa = PAUSA["Q>P"]
        else:
            pausa = 0.12
        trozos += [x, np.zeros((int(pausa * sr), ch), dtype=np.int16)]
        t += dur + pausa
    audio = np.concatenate(trozos)
    with wave.open(str(tmp / "voz.wav"), "wb") as w:
        w.setnchannels(audio.shape[1]); w.setsampwidth(2); w.setframerate(sr); w.writeframes(audio.tobytes())
    env = np.abs(audio[:, 0].astype(np.float32))
    n = int(sr / FPS)
    env = np.array([env[i * n:(i + 1) * n].mean() if i * n < len(env) else 0 for i in range(len(env) // n + 2)])
    env = np.convolve(env / (env.max() + 1e-6), np.ones(4) / 4, "same")
    return t, env


# ---------------------------------------------------------------- dibujo
def fuente(n, tam):
    return ImageFont.truetype(str(FUENTES / n), tam)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def envuelve(txt, f, ancho):
    lineas, cur = [], ""
    for w in txt.split():
        prueba = (cur + " " + w).strip()
        if f.getlength(prueba) > ancho and cur:
            lineas.append(cur); cur = w
        else:
            cur = prueba
    return lineas + [cur]


# 22-dic-2026 (el usuario: «los largos quedan vacíos… y que el tamaño de los personajes sea el mismo en todos»): en el
# largo, PLANO MEDIO (de la cabeza a la cintura) para el presentador y para TODOS los personajes, con el mismo corte;
# largo() los cambia antes de montar. En el Short siguen como estaban.
CORTE_FIG, CORTE_PRES = 0.66, 0.62
CARA_OBJ = None        # 22-dic-2026: en el largo, alto de la CARA (px) igual para todos: el tamaño no depende del encuadre
_CARAS = {}


def _alto_cara(im):
    """22-dic-2026: alto de la CABEZA (de la coronilla al cuello) por la silueta: la fila más estrecha bajo la cabeza,
    antes de los hombros. Sirve para que todos salgan del mismo tamaño aunque la foto esté encuadrada distinto. None si
    la silueta no tiene forma de cabeza clara (brazos cruzados a la altura de la cara…)."""
    clave = (getattr(im, "filename", "") or id(im), im.size)
    if clave not in _CARAS:
        a = np.asarray(im.getchannel("A")) > 40
        top = a[: max(10, int(a.shape[0] * 0.3))]
        w = np.array([(np.nonzero(r)[0][-1] - np.nonzero(r)[0][0] + 1) if r.any() else 0 for r in top], float)
        w = np.convolve(w, np.ones(9) / 9, mode="same")
        n = len(w)
        ih = int(np.argmax(w[: max(1, n // 2)]))
        j, mejor = ih, ih
        while j < n - 1 and w[j] < 1.8 * max(1.0, w[ih]):
            if w[j] < w[mejor]:
                mejor = j
            j += 1
        r_ = mejor / max(1, a.shape[0])
        _CARAS[clave] = mejor if 0.09 <= r_ <= 0.2 else None
    return _CARAS[clave]


def recorte(im, alto, corte=None):
    """Figura sin fondo, de la cabeza a medio muslo (plano americano), escalada a `alto`."""
    corte = CORTE_FIG if corte is None else corte
    ruta_im = getattr(im, "filename", "") if isinstance(im, Image.Image) else str(im)   # 22-dic-2026: el gancho pasaba
    if ruta_im and Path(ruta_im).parent.name == "Escudos":   # la imagen ya abierta y el escudo salía cortado y gigante
        # 20-dic-2026 (el usuario: «cuando hablas de un club en general la figura tiene que ser el escudo del equipo»):
        # el escudo entero (sin cortarlo por abajo), a media altura, en el sitio de la figura
        esc = Image.open(ruta_im).convert("RGBA")
        esc = esc.crop(esc.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox())
        h = int(alto * 0.55)
        esc = esc.resize((max(1, int(esc.width * h / esc.height)), h), Image.LANCZOS)
        lienzo = Image.new("RGBA", (esc.width, alto), (0, 0, 0, 0))
        lienzo.alpha_composite(esc, (0, int(alto * 0.14)))
        return lienzo
    im = im.convert("RGBA") if isinstance(im, Image.Image) else Image.open(im).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox())
    if CARA_OBJ:                                       # 22-dic-2026: misma cara para todos (largo)
        hc = _alto_cara(im)
        if hc:
            k = CARA_OBJ / hc
            im = im.crop((0, 0, im.width, min(im.height, int(alto / k))))
            return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    im = im.crop((0, 0, im.width, int(im.height * corte)))
    k = alto / im.height
    return im.resize((max(1, int(im.width * k)), alto), Image.LANCZOS)


def sombra(fig):
    a = fig.getchannel("A").filter(ImageFilter.GaussianBlur(18))
    s = Image.new("RGBA", fig.size, (0, 0, 0, 0))
    s.putalpha(a.point(lambda v: int(v * 0.45)))
    return s


def _palabra_actual(g, t):
    return sum(1 for p in g["pal"] if p[1] <= t)


_CUENTAS_X = None


def cuenta_x(nombre):
    """22-dic-2026 (mejora visual 2, tarjeta de tuit): la cuenta oficial de X de la persona, de las listas cerradas de los
    dos canales (x_oficiales.CUENTAS y futbol/fuentes.X), leídas sin importar los módulos."""
    global _CUENTAS_X
    if _CUENTAS_X is None:
        import ast
        _CUENTAS_X = {}
        for f, var in ((RAIZ / "x_oficiales.py", "CUENTAS"), (RAIZ / "futbol" / "fuentes.py", "X")):
            try:
                for nodo in ast.parse(f.read_text(encoding="utf-8")).body:
                    if isinstance(nodo, ast.Assign) and any(getattr(x, "id", "") == var for x in nodo.targets):
                        v = ast.literal_eval(nodo.value)
                        for k, h in v.items():
                            if isinstance(h, dict):
                                _CUENTAS_X.update({_n(a): b for a, b in h.items()})
                            else:
                                _CUENTAS_X[_n(k)] = h
            except (OSError, ValueError, SyntaxError):
                pass
    n = _n(nombre)
    return _CUENTAS_X.get(n) or next((h for k, h in _CUENTAS_X.items() if n and (n in k or k in n) and len(n) > 4), None)


def tarjeta(g, t, activo, lado, nombre, cargo, medio, ancho, tam, max_h=None, cola_dx=None, tuit=None):
    """cola_dx (23-nov-2026): con lado «abajo», dónde va la flecha: (px desde la izquierda) o (-px desde la derecha), para
    que apunte al personaje que habla (antes iba siempre a la izquierda y el globo de la derecha señalaba al otro)."""
    txt = pantalla(g["di"])
    pal_txt, off, paginas = txt.split(), 0, None
    if VISUAL and len(pal_txt) > 12:           # 28-nov: la cita larga, por partes (corte en comas, 7+ palabras);
        paginas, ini = [], 0                          # literal y entera, solo cambia cómo se lee
        for i, w in enumerate(pal_txt):
            if (w[-1] in ",;:" and i - ini + 1 >= 7 and len(pal_txt) - i - 1 >= 4) or i == len(pal_txt) - 1:
                paginas.append((ini, i + 1)); ini = i + 1
        k_ = _palabra_actual(g, t)
        a_, b_ = next(((a, b) for a, b in paginas if k_ - 1 < b), paginas[-1])
        off, txt = a_, " ".join(pal_txt[a_:b_])
    while True:
        fq = fuente("Inter-Black.ttf", tam)
        lineas = envuelve(txt, fq, ancho)
        if paginas:                                   # el globo no cambia de tamaño entre partes
            lineas += [""] * (max(len(envuelve(" ".join(pal_txt[a:b]), fq, ancho)) for a, b in paginas) - len(lineas))
        lh = int(tam * 1.28)
        alto = len(lineas) * lh + int(tam * 2.9) + 10
        if not max_h or alto <= max_h or tam <= 28:
            break
        tam -= 2
    pie = int(tam * 1.85)
    cab = int(tam * 1.9) if tuit else 0                # 22-dic-2026: tarjeta de tuit, cabecera arriba y sin pie rojo
    if tuit:
        alto += cab - pie + int(tam * 0.9)
    c = Image.new("RGBA", (ancho + 80, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, c.width - 1, alto - 1), 28, fill=(255, 255, 255, 240))
    medio = re.sub(r"^\s*según\s+", "", medio or "", flags=re.I)     # el guion del Short ya trae «según»: no repetirlo
    if tuit:
        r_ = int(tam * 0.62)
        d.ellipse((36, 24, 36 + 2 * r_, 24 + 2 * r_), fill=(15, 20, 25))
        fx_ = fuente("Inter-Black.ttf", int(r_ * 1.15))
        d.text((36 + r_ - fx_.getlength("X") / 2, 24 + r_ - int(r_ * 0.62)), "X", font=fx_, fill="white")
        fn = fuente("Inter-Black.ttf", int(tam * 0.62))
        xn = 36 + 2 * r_ + 22
        d.text((xn, 22), nombre, font=fn, fill=(15, 20, 25))
        xv = xn + fn.getlength(nombre) + 12                # insignia de cuenta verificada
        d.ellipse((xv, 26, xv + int(tam * 0.5), 26 + int(tam * 0.5)), fill=(29, 155, 240))
        fh = fuente("Inter-SemiBold.ttf", int(tam * 0.48))
        d.text((xn, 22 + int(tam * 0.72)), f"@{tuit}", font=fh, fill=(83, 100, 113))
        fpie = fuente("Inter-SemiBold.ttf", int(tam * 0.42))
        fecha_ = time.strftime("%d/%m/%Y")
        d.text((40, alto - int(tam * 0.95)), " · ".join(x for x in (cargo, f"según {medio}" if medio and not
                                                                     re.search(r"\b(x|twitter)\b", medio, re.I) else "", fecha_) if x),
               font=fpie, fill=(83, 100, 113))
    else:
        d.rounded_rectangle((0, alto - pie, c.width - 1, alto - 1), 28, fill=ROJO + (255,))
        d.rectangle((0, alto - pie, c.width - 1, alto - pie + 24), fill=ROJO + (255,))
        fn, fc = fuente("Inter-Black.ttf", int(tam * 0.68)), fuente("Inter-SemiBold.ttf", int(tam * 0.52))
        d.text((40, alto - pie + int(tam * 0.18)), nombre.upper(), font=fn, fill="white")
        sub = " · ".join(x for x in (cargo, f"según {medio}" if medio else "") if x)
        tc = int(tam * 0.52)
        while tc > 18 and fc.getlength(sub) > c.width - 80:   # 5-dic: el rótulo se encoge para caber entero (antes se cortaba a 80)
            tc -= 1; fc = fuente("Inter-SemiBold.ttf", tc)
        d.text((40, alto - pie + int(tam * 0.98)), sub, font=fc, fill=(255, 225, 225))
    k = _palabra_actual(g, t)
    y, iw = 24 + cab, off
    for ln in lineas:
        x = 40
        for w in ln.split():
            col = (25, 25, 35) if iw < k else (150, 150, 160)
            if iw == k - 1 and activo and t <= g["t1"] + 0.05:
                d.rounded_rectangle((x - 6, y + 2, x + fq.getlength(w) + 6, y + lh - 4), 10, fill=AMARILLO + (255,))
            d.text((x, y), w, font=fq, fill=col if activo else (110, 110, 120))
            x += fq.getlength(w + " "); iw += 1
        y += lh
    cola = Image.new("RGBA", (56, 56), (0, 0, 0, 0))
    pts = {"izq": [(0, 28), (56, 0), (56, 56)], "der": [(56, 28), (0, 0), (0, 56)],
           "abajo": [(0, 0), (56, 0), (28, 56)]}[lado]
    ImageDraw.Draw(cola).polygon(pts, fill=(255, 255, 255, 240))
    if lado == "abajo":
        full = Image.new("RGBA", (c.width, c.height + 46), (0, 0, 0, 0))
        cx = 120 if cola_dx is None else (cola_dx if cola_dx >= 0 else c.width + cola_dx)
        cx = max(30, min(c.width - 86, int(cx) - 28))
        full.alpha_composite(c, (0, 0)); full.alpha_composite(cola, (cx, c.height - 10))
    else:
        full = Image.new("RGBA", (c.width + 46, c.height), (0, 0, 0, 0))
        if lado == "izq":
            full.alpha_composite(cola, (0, 50)); full.alpha_composite(c, (46, 0))
        else:
            full.alpha_composite(c, (0, 0)); full.alpha_composite(cola, (c.width - 10, 50))
    if not activo:
        full.putalpha(full.getchannel("A").point(lambda v: int(v * 0.8)))
    return full


def pantalla(txt):
    """24-nov-2026: lo que se ESCRIBE para la voz (voz.ESCRIBE, p. ej. «Estér») nunca sale en pantalla: ahí, la forma
    correcta («Ester»)."""
    import voz
    for bien, para_voz in voz.ESCRIBE.items():
        txt = re.sub(r"(?<!\w)" + re.escape(para_voz) + r"(?!\w)", bien, txt)
    return txt


def _subtitulo_frases(g, t, ancho, tam):
    """VISUAL: se ve la frase en la que va la voz (corte en la puntuación, 7 palabras como mucho, 2 líneas),
    sobre una franja oscura redondeada; la palabra que suena, en amarillo."""
    f = fuente("Inter-Black.ttf", tam)
    pal = pantalla(g["di"]).split()
    k = _palabra_actual(g, t)
    frases, ini = [], 0                                 # frases por la puntuación fuerte; las de más de 8 palabras se
    for i, w in enumerate(pal):                         # parten en trozos parecidos, antes de un nexo si lo hay cerca
        if w[-1] in ".:;?!" or i == len(pal) - 1:
            frases.append((ini, i + 1)); ini = i + 1
    NEXOS = {"y", "e", "o", "que", "a", "de", "con", "por", "para", "en", "pero", "porque", "como", "sin", "le", "les"}
    trozos = []
    for a0, b0 in frases:
        n = b0 - a0
        partes = -(-n // 7) if n > 8 else 1
        cortes = []
        for q in range(1, partes):
            c = a0 + round(n * q / partes)
            for d_ in (0, 1, -1, 2, -2):               # el corte, antes de un nexo o después de una coma
                cc = c + d_
                if a0 < cc < b0 and (_n(pal[cc]) in NEXOS or pal[cc - 1][-1] == ","):
                    c = cc
                    break
            cortes.append(c)
        lim = [a0] + cortes + [b0]
        trozos += [(lim[j], lim[j + 1]) for j in range(len(lim) - 1)]
    a, b = next(((a, b) for a, b in trozos if k - 1 < b), trozos[-1])
    lineas = envuelve(" ".join(pal[a:b]), f, ancho - 60)
    lh = int(tam * 1.32)
    anchos = [f.getlength(ln) for ln in lineas]
    c = Image.new("RGBA", (int(max(anchos)) + 60, lh * len(lineas) + 34), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, c.width - 1, c.height - 1], radius=22, fill=(8, 12, 24, 175))
    iw, y = a, 14
    for ln, an in zip(lineas, anchos):
        x = (c.width - an) / 2
        for w in ln.split():
            if iw == k - 1:                           # 12-dic-2026 (karaoke tipo TikTok): la palabra que suena, en
                wl = f.getlength(w)                   # una pastilla amarilla con la letra oscura
                d.rounded_rectangle([x - 7, y - 2, x + wl + 7, y + lh - 10], radius=12, fill=AMARILLO)
                d.text((x, y), w, font=f, fill=(12, 14, 26))
            else:
                d.text((x, y), w, font=f, fill="white", stroke_width=max(3, tam // 14), stroke_fill=(10, 10, 20))
            x += f.getlength(w + " "); iw += 1
        y += lh
    return c


def subtitulo(g, t, ancho, tam, max_lineas=3):
    if VISUAL:
        return _subtitulo_frases(g, t, ancho, tam)
    f = fuente("Inter-Black.ttf", tam)
    lineas = envuelve(pantalla(g["di"]), f, ancho)
    k = _palabra_actual(g, t)
    # karaoke por páginas de max_lineas: se ve el trozo en el que va la voz
    pal_l = [len(ln.split()) for ln in lineas]
    ini, acum, pag = 0, 0, []
    for i, n in enumerate(pal_l):
        pag.append(i)
    paginas = [lineas[i:i + max_lineas] for i in range(0, len(lineas), max_lineas)]
    cuenta = 0
    for p in paginas:
        n = sum(len(x.split()) for x in p)
        if k <= cuenta + n or p is paginas[-1]:
            break
        cuenta += n
    lh = int(tam * 1.5)
    c = Image.new("RGBA", (ancho + 40, lh * len(p) + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    iw, y = cuenta, 6
    for ln in p:
        x = 20
        for w in ln.split():
            d.text((x, y), w, font=f, fill=AMARILLO if iw == k - 1 else "white", stroke_width=max(4, tam // 10),
                   stroke_fill=(10, 10, 20))
            x += f.getlength(w + " "); iw += 1
        y += lh
    return c


class Escena:
    """Monta el vídeo: fondos por tramo, presentador, personajes, bocadillos y subtítulos."""

    def __init__(self, tramos, total, env, W, H, fondos_tr, cargos, medios, vertical=False):
        self.tr, self.total, self.env, self.W, self.H = tramos, total, env, W, H
        self.vertical = vertical
        _, poses, pols = catalogo()
        if not poses:
            raise SystemExit("no hay presentador en Imagenes/Presentador")
        self.cargos, self.medios = cargos, medios
        uso = {}
        # 23-nov-2026 (el usuario: «haz los personajes más grandes»): en vertical, figuras más grandes con la cabeza a la
        # misma altura (debajo de los globos) y el cuerpo cortado por el borde inferior (plano medio)
        alto = int(H * (0.86 if vertical else 0.86))
        self.alto = alto
        self.figs = {}
        self.siluetas = {g["quien"] for g in tramos if g["tipo"] == "Q" and _SILUETAS.get(_n(g["quien"]))}
        self.roles = {g["quien"] for g in tramos if g["tipo"] == "Q" and _ROLES.get(_n(g["quien"]))}
        for g in tramos:
            if g["tipo"] == "Q" and g["quien"] not in self.figs:
                r = figura_de(g["quien"], pols, uso)
                self.figs[g["quien"]] = recorte(r, alto, CORTE_PRES if _n(g["quien"]) == _n(PRES_CRUCE) else CORTE_FIG) if r else None
        # VISUAL: poses extra de un personaje (<catálogo>/IA/poses/NombreApellido_poseN.png, la cabeza original
        # pegada sobre el cuerpo nuevo): cada cita suya cambia de pose con un corte limpio
        self.figs_mas = {}
        if VISUAL:
            for q, f0 in list(self.figs.items()):
                if _n(q) == _n(PRES_CRUCE):            # 5-dic-2026: en el cruce, el presentador cambia de pose
                    neutras = [i for i, n in enumerate(NOMBRES_POSES) if n in ("manos_abiertas", "brazos_cruzados",
                                                                             "manos_juntas", "señala")] or [0, 1, 2, 3]
                    self.figs_mas[q] = [recorte(poses[i], alto, CORTE_PRES) for i in neutras if i < len(poses)]
                    continue
                r = figura_de(q, pols, {}) if f0 is not None else None
                if r:
                    base = Path(r).stem.split("_")[0]
                    extra = sorted((IMG / PERSONAJES / "IA" / "poses").glob(f"{base}_pose*.png"))
                    if extra:
                        self.figs_mas[q] = [f0] + [recorte(e, alto) for e in extra]
        # el presentador cambia de pose cada vez que vuelve (variedad), en orden
        self.poses = [recorte(p, alto, CORTE_PRES) for p in poses]
        self.nombres_poses = list(NOMBRES_POSES)
        self.sombras = {}
        # fondos (uno por tramo, con fundido al cambiar)
        self.fondos = {}
        self._banda = {}
        for f in set(fondos_tr):
            im = Image.open(f).convert("RGB")
            if CINE and vertical and im.width > im.height:    # 13-dic-2026: franja central ampliada x2 con IA
                try:
                    sr, x0 = _nitido(f)
                    self._banda[f] = (x0, sr.width / 2)
                    im = sr
                except Exception as e:
                    print(f"(fondo sin ampliar {Path(f).name}: {type(e).__name__}: {e})")
            k = max(W / im.width, H / im.height) * 1.06
            self.fondos[f] = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        self.fondo_tr = fondos_tr
        self.prof = {}
        if (CINE or PARALAJE) and VISUAL:             # 13-dic-2026: profundidad (antes del reparto en procesos)
            import cv2
            import numpy as np
            for f, im in self.fondos.items():
                try:
                    d = _profundidad(f).astype("float32")
                    if f in self._banda:              # la misma franja que el fondo ampliado
                        x0_, an_ = self._banda[f]
                        d = d[:, int(x0_):int(x0_ + an_)]
                    d = cv2.resize(d, im.size, interpolation=cv2.INTER_CUBIC)
                    self.prof[f] = (np.asarray(im), cv2.GaussianBlur(d, (0, 0), 9))
                except Exception as e:
                    print(f"(sin profundidad para {Path(f).name}: {type(e).__name__}: {e})")
        vi = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        vd = ImageDraw.Draw(vi)
        for i in range(60):
            vd.rectangle((i * 6, i * 4, W - i * 6, H - i * 4), outline=(0, 0, 0, int(120 * (1 - i / 60) ** 2)), width=6)
        if vertical:
            g_ = Image.linear_gradient("L").resize((W, 700)).point(lambda v: int(max(0, v - 90) * 1.2))
            som = Image.new("RGBA", (W, 700), (6, 10, 22, 255)); som.putalpha(g_)
            vi.alpha_composite(som, (0, H - 700))
            gt = Image.linear_gradient("L").resize((W, 260)).point(lambda v: int(max(0, 170 - v)))
            st = Image.new("RGBA", (W, 260), (6, 10, 22, 255)); st.putalpha(gt)
            vi.alpha_composite(st, (0, 0))
            if os.environ.get("EH_VELO"):               # 27-nov-2026 (canal de fútbol): fondos con letreros detrás de los
                hv = int(H * 0.47)                       # subtítulos; velo oscuro (sin desenfocar) hasta las cabezas
                gv = Image.linear_gradient("L").resize((W, hv)).point(
                    lambda v: int(165 if v < 200 else 165 * (255 - v) / 55))
                sv = Image.new("RGBA", (W, hv), (6, 10, 22, 255)); sv.putalpha(gv)
                vi.alpha_composite(sv, (0, 0))
        self.vi = vi
        # 30-nov-2026 (escenas de dato, prueba): ventanas en las que el presentador se aparta (sale una cifra o un
        # documento en su sitio) y ventanas sin subtítulo (el documento ya muestra lo que se lee)
        self.ocultos, self.sin_sub = [], []
        self.colores, self.pasado, self.tono, self.luz = {}, [], "", False   # 12-dic-2026: mejoras de personajes y fondos
        self._ventanas()

    def _ventanas(self):
        """Quién está en pantalla y cuándo: (clave, lado, t_in, t_out, pose)."""
        tr, V, pose = self.tr, [], 0
        grupos = {}
        for g in tr:
            if g["tipo"] == "Q":
                grupos.setdefault(g["grupo"], []).append(g)
        self.cruce = {k: (len({x["lado"] for x in v}) == 2) for k, v in grupos.items()}
        hecho = set()
        pres_ini = None
        for i, g in enumerate(tr):
            sin_fig = g["tipo"] == "Q" and self.figs.get(g["quien"]) is None
            es_pres = (g["tipo"] == "P" and not g.get("puente")) or sin_fig
            if es_pres and pres_ini is None:
                pres_ini = 0.0 if not V and i == 0 else g["t0"] - (0.22 if i and tr[i - 1]["tipo"] == "Q" else 0.3)
            if not es_pres and pres_ini is not None:
                V.append(("P", "izq", pres_ini, tr[i - 1]["t1"] + 0.05, pose)); pose += 1; pres_ini = None
            if g["tipo"] == "Q" and not sin_fig and g["grupo"] not in hecho:
                hecho.add(g["grupo"])
                miembros = [x for x in grupos[g["grupo"]] if self.figs.get(x["quien"]) is not None]
                fin = max(x["t1"] for x in grupos[g["grupo"]]) + 0.05
                vistos = set()
                for x in miembros:
                    if (x["quien"], x["lado"]) not in vistos:
                        vistos.add((x["quien"], x["lado"]))
                        V.append((x["quien"], x["lado"], x["t0"] - 0.3, fin, 0))
        if pres_ini is not None:
            V.append(("P", "izq", pres_ini, self.total + 5, pose))
        self.V = V
        # VISUAL: relevo sin hueco. Quien sale termina de irse justo cuando empieza a entrar el siguiente (nunca
        # dos a la vez): el presentador aguanta hasta que entra el personaje, y vuelve en cuanto el personaje se ha ido
        # VISUAL 3c (28-nov): el relevo es un CORTE SECO en la pausa (como un cambio de cámara), sin fundido ni
        # desliz: el fundido dejaba 0,4 s el escenario medio vacío. self.duro guarda qué bordes de ventana son corte
        self.duro = set()
        if VISUAL:
            V.sort(key=lambda w: w[2])
            for j in range(1, len(V)):
                w2 = V[j]
                previos = [k for k in range(j) if V[k][3] <= w2[2] + 0.03 and w2[2] - (V[k][3] + TRANS) < 1.2]
                if not previos or any(V[k][3] > w2[2] for k in range(j) if k not in previos and V[k][2] < w2[2]):
                    continue
                k = max(previos, key=lambda k: V[k][3])
                w1 = V[k]
                # el corte cae justo cuando cambia el fondo (0,3 s antes del tramo siguiente): figura, fondo y globo a la vez
                if w1[0] == "P" and w2[0] != "P":
                    c = w2[2]
                elif w1[0] != "P" and w2[0] == "P":
                    tp = min((g["t0"] for g in tr if g["t0"] >= w1[3] - 0.05), default=w1[3] + 0.4)
                    c = tp - 0.3 if tp - 0.3 > w1[3] - 0.1 else w1[3] + 0.1
                else:
                    continue
                V[k] = (w1[0], w1[1], w1[2], c, w1[4])
                V[j] = (w2[0], w2[1], c, w2[3], w2[4])
                self.duro |= {(k, "out"), (j, "in")}
            self.V = V
        # VISUAL: en un tramo del presentador de más de 5 s, corte limpio de pose y plano al acabar una frase
        # (2,5 s como mínimo antes, 1,4 s después); sin zoom ni fundido, nunca dos figuras a la vez
        self.cortes_p = []
        if VISUAL:
            for g in tr:
                if g["tipo"] != "P" or g.get("cierre") or g.get("puente") or g["t1"] - g["t0"] <= 5:
                    continue
                ult = g["t0"]
                pal = g.get("pal") or []
                for j, (w, a, b) in enumerate(pal[:-1]):
                    c = max(a + 0.25, pal[j + 1][1] - 0.2)  # en la pausa del punto (Whisper alarga el final)
                    if w[-1:] in ".:?!" and c - ult >= MIN_CORTE and g["t1"] - c >= 1.4:
                        self.cortes_p.append(c); ult = c
            print("VISUAL cortes del presentador:", [round(c, 1) for c in self.cortes_p])
        self.grupos = grupos

    # 22-dic-2026 (el usuario: «que la pose acompañe a la frase»): la pose del presentador según lo que dice
    GESTOS = [
        (r"\?", ["encoge_hombros", "manos_abiertas"]),
        (r"\b(escándalo|vergüenza|descaro|indign|tela|increíble|en serio)", ["brazos_en_jarra", "mira_al_cielo"]),
        (r"\b(enhorabuena|bravo|felicit|premio|aplau|campeones)", ["aplauso_ironico"]),
        (r"\b(lotería|chiste|gracia|broma|risa)", ["se_rie"]),
        (r"\b(otra vez|de nuevo|como siempre|madre mía|cómo no)", ["mira_al_cielo", "brazos_en_jarra"]),
        (r"\b(pero|en cambio|sin embargo|ojo|cuidado|alto)\b", ["mano_alto", "mano_barbilla"]),
        (r"\b(tú|te|usted|señor|señora)\b", ["señala"]),
        (r"\b(\d+|primero|segundo|tercero|dos|tres|cuatro|cinco)\b", ["cuenta_con_los_dedos"]),
    ]
    REMATE = ["brazos_cruzados", "mano_barbilla", "brazos_en_jarra"]
    NEUTRAS = ["explica", "manos_abiertas", "manos_juntas"]

    def _pose_frase(self, t0):
        """Índice de pose para el trozo del presentador que empieza en t0 (la frase que dice ahí)."""
        if not hasattr(self, "_pf"):
            self._pf, self._pf_ult = {}, None
        if t0 in self._pf:
            return self._pf[t0]
        nombres = getattr(self, "nombres_poses", []) or []
        g = next((g for g in self.tr if g["tipo"] == "P" and g["t0"] - 0.4 <= t0 + 0.3 <= g["t1"] + 0.4), None)
        idx = None
        if g is not None and nombres:
            pal = g.get("pal") or []
            k0 = next((k for k, (w, a, b) in enumerate(pal) if a >= t0 - 0.05), 0)
            frase = []
            for w, a, b in pal[k0:]:
                frase.append(w)
                if w[-1:] in ".?!:":
                    break
            txt = " ".join(frase).lower()
            ultima = g.get("seccion_fin") and not any(w[-1:] in ".?!" for w, a, b in pal[k0 + len(frase):-1])
            cands = next((c for r, c in self.GESTOS if re.search(r, txt)), None)
            if cands is None:
                cands = self.REMATE if ultima else self.NEUTRAS
            libres = [nombres.index(c) for c in cands if c in nombres]
            libres = [i for i in libres if i != self._pf_ult] or libres
            if libres:
                idx = libres[len(self._pf) % len(libres)]
        self._pf[t0] = idx
        if idx is not None:
            self._pf_ult = idx
        return idx

    def _fig(self, clave, pose):
        if clave != "P" and clave in self.figs_mas:
            return self.figs_mas[clave][pose % len(self.figs_mas[clave])]
        return self.poses[pose % len(self.poses)] if clave == "P" else self.figs[clave]

    def _sombra(self, clave, pose, fig):
        k = (clave, pose % len(self.poses) if clave == "P" else pose)
        if k not in self.sombras:
            self.sombras[k] = sombra(fig)
        return self.sombras[k]

    FUERA = 0.32                  # parte de la figura (brazos del lado de fuera) que puede salirse por el borde en un cruce

    def _escala_video(self):
        """23-nov-2026: la escala común del vídeo. En vertical, la que hace que en el cruce más ancho cada figura quepa en
        su mitad (con hasta un 15 % por fuera del borde), sin pasar de 0,92 si hay cruces ni de 1 si no los hay."""
        if not hasattr(self, "_esc_v"):
            e = 1.0
            if self.vertical:
                for k, gr in self.grupos.items():
                    if self.cruce.get(k):
                        e = min(e, 0.92)
                        for x in gr:
                            f = self.figs.get(x["quien"])
                            if f is not None:
                                e = min(e, (self.W / 2 - 14) / (f.width * (1 - self.FUERA)))
            self._esc_v = max(0.6, e)
        return self._esc_v

    def _volteada(self, fig):
        if not hasattr(self, "_volt"):
            self._volt = {}
        k = id(fig)
        if k not in self._volt:
            self._volt[k] = ImageOps.mirror(fig)
        return self._volt[k]

    def _cabeza(self, fig):
        """Columnas (x0, x1) que ocupa la cabeza: la parte opaca del 16 % de arriba de la figura."""
        k = id(fig)
        if not hasattr(self, "_cab"):
            self._cab = {}
        if k not in self._cab:
            a = np.asarray(fig.getchannel("A"))[: max(1, int(fig.height * 0.16))] > 40
            cols = np.nonzero(a.any(axis=0))[0]
            self._cab[k] = (int(cols[0]), int(cols[-1])) if len(cols) else (0, fig.width)
        return self._cab[k]

    def _pos(self, clave, lado, g_cruce):
        W, H = self.W, self.H
        if self.vertical:
            if g_cruce:
                # cada figura en su mitad: el borde de dentro a 14 px del centro; lo que sobra sale por el borde de fuera
                f = self.figs.get(clave)
                fw = (f.width if f is not None else W * 0.45) * self._escala_video()
                cx = min(0.25 * W, W / 2 - 14 - fw / 2) if lado == "izq" else max(0.75 * W, W / 2 + 14 + fw / 2)
                return cx
            return 0.38 * W
        if clave == "P" or not g_cruce:
            return (0.19 if lado == "izq" else 0.81) * W
        return (0.14 if lado == "izq" else 0.86) * W

    def fondo_en(self, t):
        def ini(k, g):
            a = g["t0"] - 0.3
            # 20-dic-2026 (fluidez): tras una cita con un hueco corto, el fondo nuevo entra al acabar la cita, a la vez que
            # lo que tapa el hueco (antes Laporta entraba y el fondo cambiaba debajo de él 0,6 s después)
            # 27-dic-2026: con el hueco normal del relevo (≤ 0,6 s) el fondo cambia en el mismo corte que la figura
            if k and self.tr[k - 1].get("tipo") == "Q" and 0.6 < g["t0"] - self.tr[k - 1]["t1"] < HUECO_MIN:
                a = min(a, self.tr[k - 1]["t1"])
            return a
        i = max([k for k, g in enumerate(self.tr) if ini(k, g) <= t] or [0])
        return i

    def cuadro(self, t):
        W, H = self.W, self.H
        i = self.fondo_en(t)
        f = self.fondo_tr[i]
        j0 = i                                        # 28-nov: el acercamiento empieza donde empieza este fondo
        while j0 > 0 and self.fondo_tr[j0 - 1] == f:
            j0 -= 1
        self._t_fondo = 0.0 if j0 == 0 else self.tr[j0]["t0"] - 0.3
        fr = self._vista(f, t)
        # fundido de fondo al cambiar de noticia
        j = next((k for k in range(i, 0, -1) if self.fondo_tr[k] != self.fondo_tr[k - 1]), None)
        if j is not None and j == i:
            q = 1.0   # 26-nov: corte seco (el fundido dejaba fondos superpuestos y un presentador fantasma)
            if q < 1:
                prev = self._vista(self.fondo_tr[j - 1], t)
                fr = Image.blend(prev, fr, q)
        fr = fr.convert("RGBA")
        if self.tono in TONOS:                        # 12-dic-2026: el color del fondo según el tono de la historia
            fr.alpha_composite(Image.new("RGBA", fr.size, TONOS[self.tono]))
        if self.luz:                                  # 12-dic-2026: focos del estadio con destellos y motas de luz
            _luz_viva(fr, t)
        fr.alpha_composite(self.vi)
        n = min(int(t * FPS), len(self.env) - 1)
        habla = self.env[n]
        g_act = next((g for g in self.tr if g["t0"] - 0.35 <= t <= g["t1"] + 0.65), None)
        for iv, (clave, lado, t_in, t_out, pose) in enumerate(self.V):
            a_in = float(t >= t_in) if (iv, "in") in self.duro else ease((t - t_in) / TRANS)
            a_out = float(t < t_out) if (iv, "out") in self.duro else 1 - ease((t - t_out) / TRANS)
            a = min(a_in, a_out)
            if a <= 0.01:
                continue
            if clave == "P" and any(o0 <= t <= o1 for o0, o1 in self.ocultos):   # corte seco: la cifra ocupa su sitio
                continue
            plano = 1.0
            if clave == "P" and self.cortes_p:
                kc = sum(1 for c in self.cortes_p if t_in < c <= t)
                pose, plano = pose + kc * 2, (1.25 if kc % 2 else 1.0)
            if clave == "P":                              # 22-dic-2026: la pose, la de la frase que empieza
                ini = max([t_in] + [c for c in self.cortes_p if t_in < c <= t])
                p_ = self._pose_frase(round(max(0.0, ini), 2))
                if p_ is not None:
                    pose = p_
                # 22-dic-2026 (mejora 1, plano visual del guion): la pose y el plano que marcó el guionista mandan
                mp = [(a_, i_) for a_, i_ in getattr(self, "marcas_pose", ()) if t_in - 0.05 <= a_ <= t]
                if mp:
                    pose = mp[-1][1]
                ml = [(a_, f_) for a_, f_ in getattr(self, "marcas_plano", ()) if t_in - 0.05 <= a_ <= t]
                if ml:
                    plano = ml[-1][1]
                # 22-dic-2026 (mejora visual 1): mientras está un dato a su lado, el presentador lo señala
                if any(d0 <= t <= d1 for d0, d1 in getattr(self, "datos_t", ())):
                    nombres = getattr(self, "nombres_poses", [])
                    for n_ in ("señala_panel", "explica", "manos_abiertas"):
                        if n_ in nombres:
                            pose = nombres.index(n_)
                            break
            if clave != "P" and clave in self.figs_mas:   # la pose de la cita suya que va (o la última que dijo)
                pose = max(0, sum(1 for g in self.tr if g["tipo"] == "Q" and g["quien"] == clave and g["t0"] - 0.45 <= t) - 1)
            fig = self._fig(clave, pose)
            if lado == "der" and clave in getattr(self, "siluetas", ()):   # cara a cara: la de la derecha mira a la izquierda
                fig = self._volteada(fig)
            en_cruce = clave != "P" and any(self.cruce.get(g["grupo"]) for g in self.tr
                                            if g["tipo"] == "Q" and g["quien"] == clave and g["t0"] - 0.4 <= t_out)
            hablando = any(g["t0"] <= t <= g["t1"] and ((g["tipo"] == "P" and clave == "P") or g.get("quien") == clave)
                           for g in self.tr)
            # 20-nov-2026 (el usuario: «parece que están temblando, las quiero estáticas»): los personajes están QUIETOS en
            # pantalla; solo se mueven al entrar y salir (desliz + fundido). Nada de «respirar» ni de balanceo al hablar.
            # 23-nov-2026 (el usuario: «todos los personajes del mismo tamaño»): UNA escala para todo el vídeo, la misma
            # para el presentador y para cada personaje, solo o en un cruce
            s = self._escala_video() * plano
            if s != 1.0:
                k_ = (clave, pose % len(self.poses) if clave == "P" else pose, s,
                      lado if clave in getattr(self, "siluetas", ()) else "")
                if k_ not in self.sombras:
                    self.sombras[k_] = fig.resize((int(fig.width * s), int(fig.height * s)), Image.LANCZOS)
                f2 = self.sombras[k_]
            else:
                f2 = fig
            dx = (1 - a) * (-90 if lado == "izq" else 90)
            cx = int(round(self._pos(clave, lado, en_cruce) + dx))
            x, y = cx - f2.width // 2, H - f2.height + 6
            if self.vertical:                             # la cabeza nunca sube más que el 46 % de la pantalla (globos)
                y = max(y, int(H * 0.46))
                # 30-nov-2026 (el usuario: «el de la izquierda no se ve completo»): en un cruce se dejaba salir hasta un
                # 32 % de la figura por el borde y, con una pose abierta, lo que salía era media cara. La CABEZA queda
                # siempre entera y dentro (lo que se corta, en todo caso, es el brazo de fuera)
                if clave != "P" and clave in getattr(self, "roles", ()):
                    # 1-dic: un personaje de rol, con la CAMISETA dentro (el 80 % central); el brazo de fuera puede cortarse
                    x = min(max(x, int(-0.18 * f2.width)), W - int(0.82 * f2.width))
                elif clave != "P" and en_cruce:
                    hx0, hx1 = self._cabeza(f2)
                    if x + hx0 < 24:
                        x = 24 - hx0
                    elif x + hx1 > W - 24:
                        x = W - 24 - hx1
            else:
                # 30-nov-2026 (el usuario: «en el vídeo largo el tamaño del presentador en algunos planos se sale porque es
                # muy grande»): el plano cercano (×1,25) subía la cabeza por encima del borde y del rótulo. Ahora crece
                # hacia ABAJO: la cabeza se queda a la altura del plano normal y lo que sobra se corta por abajo
                y = max(y, H - self.alto + 6, int(H * 0.08))   # 5-dic: pose alta (mano en la barbilla): cabeza lejos de la cabecera
            sh = self._sombra(clave, pose, fig)
            if sh.size != f2.size:
                sh = sh.resize(f2.size)
            if a < 1:
                f2 = f2.copy(); f2.putalpha(f2.getchannel("A").point(lambda v, a=a: int(v * a)))
                sh = sh.copy(); sh.putalpha(sh.getchannel("A").point(lambda v, a=a: int(v * a)))
            if clave != "P" and _k_pasado(t, self.pasado) < 0.5:   # 12-dic-2026: filo de luz con el color de su club
                hl = _halo_club(f2, _color_de(clave, self.colores))
                if hl is not None:
                    if a < 1:
                        hl = hl.copy(); hl.putalpha(hl.getchannel("A").point(lambda v, a=a: int(v * a)))
                    fr.alpha_composite(hl, (x - HALO_PAD, y - HALO_PAD))
            fr.alpha_composite(sh, (x + 14, y + 10))
            if CINE:
                f2 = _con_luz(f2, self.tono)
            fr.alpha_composite(f2, (x, y))
        _pasado_en(fr, t, self.pasado)                # 12-dic-2026: lo que pasó antes, en blanco y negro con grano
        self._bocadillos(fr, t)
        g = next((g for g in self.tr if g["tipo"] == "P" and g["t0"] - 0.1 <= t <= g["t1"] + 0.25), None)
        if g and not g.get("cierre") and not any(o0 <= t <= o1 for o0, o1 in self.sin_sub):
            if self.vertical:
                s = subtitulo(g, t, W - 120, 62)
                # 22-nov: el puente DENTRO de un cruce va en el hueco del globo derecho (que aún no ha entrado): arriba
                # pisaba el globo izquierdo
                dentro = any(self.cruce.get(k) and min(x["t0"] for x in gr) < g["t0"] < max(x["t0"] for x in gr)
                             for k, gr in self.grupos.items())
                # 23-nov-2026: puente entre dos citas FUERA de un cruce (la misma persona sigue): el globo anterior aún
                # está donde iría el subtítulo; ese tramo corto va sin subtítulo (la voz lo dice igual)
                if g.get("puente") and not dentro and not VISUAL:   # VISUAL: el globo ya se fue; el puente, con subtítulo
                    pass
                elif dentro and any(self.cruce.get(k) and any(x["lado"] == "der" and x["t0"] < g["t0"] for x in gr)
                                    and min(x["t0"] for x in gr) < g["t0"] < max(x["t0"] for x in gr)
                                    for k, gr in self.grupos.items()):
                    pass                                  # 1-dic: los dos globos ya están (conversación): sin subtítulo encima
                elif not (dentro and t > g["t1"] - 0.3):  # se va antes: el globo derecho entra 0,25 s antes de la cita
                    fr.alpha_composite(s, ((W - s.width) // 2, int(H * 0.30) if dentro else int(H * 0.39) - s.height))
            else:
                s = subtitulo(g, t, 1050, 56)
                # 23-nov-2026: en un cruce del largo el globo derecho va ABAJO, donde el subtítulo: el puente se ve solo
                # mientras ese globo no ha entrado y se retira antes; si ya está (segunda cita del mismo), va sin subtítulo
                grupo = next((gr for k, gr in self.grupos.items() if self.cruce.get(k)
                              and min(x["t0"] for x in gr) < g["t0"] < max(x["t0"] for x in gr)), None)
                if grupo is None:
                    fr.alpha_composite(s, (int(W * 0.40), H - s.height - 80))
                elif not any(x["lado"] == "der" and x["t0"] < g["t0"] for x in grupo) and t <= g["t1"] - 0.3:
                    fr.alpha_composite(s, (int(W * 0.40), H - s.height - 80))
        return fr

    def _vista(self, f, t):
        if FONDO_VIDEO and Path(f).name in FONDO_VIDEO:      # 24-dic-2026: fondo en movimiento (prueba)
            if not hasattr(self, "_clips"):
                self._clips = {}
            if f not in self._clips:
                self._clips[f] = _Clip(FONDO_VIDEO[Path(f).name], self.W, self.H)
            return self._clips[f].en(t - getattr(self, "_t_fondo", 0.0))
        im = self.fondos[f]
        W, H = self.W, self.H
        z = 1.0                    # 23-nov-2026 (el usuario): fondo ESTÁTICO, sin zoom (el lento acercamiento saltaba cada 20 s)
        if VISUAL and f in self.prof:                 # 13-dic-2026: cámara con profundidad (paralaje)
            return self._vista_3d(f, t)
        if VISUAL:          # 28-nov: acercamiento continuo y lento (0,5 %/s, tope 5 %) que solo vuelve a
            # empezar cuando cambia el fondo (ahí hay corte); con coordenadas no enteras, para que no tiemble ni parpadee
            z = 1.0 + min(0.05, 0.005 * max(0.0, t - getattr(self, "_t_fondo", 0.0)))
            k = min(im.width / W, im.height / H) / z
            cx, cy = im.width / 2, im.height / 2
            return im.transform((W, H), Image.AFFINE, (k, 0, cx - W * k / 2, 0, k, cy - H * k / 2), Image.BICUBIC)
        fw, fh = int(W * z), int(H * z)
        k = min(im.width / fw, im.height / fh)
        fw, fh = int(fw * min(1, k)), int(fh * min(1, k))
        fx, fy = (im.width - fw) // 2, (im.height - fh) // 2
        return im.crop((fx, fy, fx + fw, fy + fh)).resize((W, H), Image.BILINEAR)

    def _vista_3d(self, f, t):
        """El mismo acercamiento lento de siempre y, además, la cámara se mece despacio (periodos de 22 y 31 s): lo
        cercano (césped, banda) se desplaza más que lo lejano (gradas, cielo). Sin saltos: todo es continuo."""
        import cv2
        import numpy as np
        img, prof = self.prof[f]
        W, H = self.W, self.H
        if getattr(self, "_rejilla", (None,))[0] != f:
            h, w = prof.shape
            k0 = min(w / W, h / H)
            gx, gy = np.meshgrid(np.arange(W, dtype=np.float32) - W / 2, np.arange(H, dtype=np.float32) - H / 2)
            pg = cv2.remap(prof, (w / 2 + k0 * gx).astype(np.float32), (h / 2 + k0 * gy).astype(np.float32),
                           cv2.INTER_LINEAR)
            self._rejilla = (f, gx, gy, (pg - 0.4).astype(np.float32), k0, w / 2, h / 2)
        _, gx, gy, pg, k0, cx, cy = self._rejilla
        tt = max(0.0, t - getattr(self, "_t_fondo", 0.0))
        z = 1.0 + min(0.05, 0.005 * tt)
        k = k0 / z
        amp = 70.0 if PARALAJE and not CINE else 40.0     # 22-dic-2026: en el largo, la cámara se nota más
        fase = (zlib.crc32(str(f).encode()) % 628) / 100.0   # cada fondo, un punto distinto (igual en todos los procesos)
        camx = amp * math.sin(2 * math.pi * tt / 22.0 + fase)
        camy = amp * 0.2 * math.sin(2 * math.pi * tt / 31.0 + 0.7 + fase)
        mx = cx + k * gx + camx * pg
        my = cy + k * gy + camy * pg
        out = cv2.remap(img, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        return Image.fromarray(out)

    def _bocadillos(self, fr, t):
        W, H = self.W, self.H
        for g in self.tr:
            if g["tipo"] != "Q":
                continue
            fin_g = max(x["t1"] for x in self.grupos[g["grupo"]]) + 0.05
            sig = next((x for x in self.grupos[g["grupo"]] if x["t0"] > g["t0"] and x["lado"] == g["lado"]), None)
            if sig is not None:                       # la misma persona dice otra cita: este bocadillo se va antes
                fin_g = min(fin_g, sig["t0"] - 0.55)
                # 26-nov-2026 (fallo real: «Asalto tres, González otra vez:» pisaba el globo anterior de González): en
                # vertical, el globo derecho está donde va el subtítulo del puente; si hay un puente antes de su siguiente
                # cita, el globo se ha ido ANTES de que empiece el puente
                pu = next((x for x in self.tr if x.get("puente") and g["t1"] <= x["t0"] < sig["t0"]), None)
                if pu is not None and self.vertical and (g["lado"] == "der" or VISUAL):
                    fin_g = min(fin_g, pu["t0"] - 0.32)
            otro = next((x for x in self.tr if x["tipo"] == "Q" and x["t0"] > g["t0"] and x["grupo"] != g["grupo"]), None)
            if otro is not None:                      # 21-nov: el globo de otra cita no entra hasta que este se ha ido
                fin_g = min(fin_g, otro["t0"] - 0.6)
            a = min(ease((t - (g["t0"] - 0.25)) / 0.35), 1 - ease((t - fin_g) / 0.3))
            if a <= 0.01:
                continue
            activo = g["t0"] - 0.3 <= t <= g["t1"] + 0.3
            cruce = self.cruce.get(g["grupo"]) and all(self.figs.get(x["quien"]) is not None for x in self.grupos[g["grupo"]])
            nombre, cargo, medio = g["quien"], self.cargos.get(g["quien"], ""), g.get("medio") or self.medios.get(g["quien"], "")
            nombre = getattr(self, "rotulos", {}).get(nombre, nombre)   # 4-dic-2026: Deco, no «Anderson Luís de Souza»
            sin_fig = self.figs.get(g["quien"]) is None
            # 22-dic-2026 (mejora visual 2): si la cita es de un mensaje en X, la tarjeta es un tuit con su cuenta oficial
            tuit = cuenta_x(g["quien"]) if re.search(r"\b(en x|en twitter|tuit|publicó en x|mensaje en x)\b",
                                                    f"{medio} {cargo} {g.get('medio', '')}".lower()) else None
            if self.vertical:
                if cruce:
                    fx_ = self._pos(g["quien"], g["lado"], True)           # centro del personaje que habla
                    cola = fx_ - 40 if g["lado"] == "izq" else -(W - 40 - fx_)
                    c = tarjeta(g, t, activo, "abajo", nombre, cargo, medio, W - 200, 46, max_h=int(H * 0.165), cola_dx=cola, tuit=tuit)
                    x, y = (40, int(H * 0.125)) if g["lado"] == "izq" else (W - 40 - c.width, int(H * 0.125) + int(H * 0.175))
                else:
                    c = tarjeta(g, t, activo, "abajo", nombre, cargo, medio, W - 180, 56, max_h=int(H * 0.27), tuit=tuit)
                    x, y = (W - c.width) // 2, int(H * 0.40) - c.height
            else:
                if cruce:
                    lados = {x["lado"]: x["quien"] for x in self.grupos[g["grupo"]]}
                    hx0 = int(W * 0.14) + self.figs[lados["izq"]].width // 2 + 10
                    hx1 = int(W * 0.86) - self.figs[lados["der"]].width // 2 - 10
                    c = tarjeta(g, t, activo, g["lado"], nombre, cargo, medio, hx1 - hx0 - 130, 46, max_h=(H - 210) // 2, tuit=tuit)
                    # 25-nov-2026: el globo izquierdo empieza bajo el rótulo de la sección (antes, a 50 px, lo pisaba)
                    x, y = (hx0, 108) if g["lado"] == "izq" else (hx1 - c.width, H - c.height - 50)
                else:
                    # 22-dic-2026 (el usuario: «los largos quedan muy vacíos»): la cita, GRANDE, en la mitad derecha
                    c = tarjeta(g, t, activo, "izq", nombre, cargo, medio, 1060 if sin_fig else 820, 64,
                                max_h=int(H * 0.70), tuit=tuit)
                    x, y = int(W * 0.47) if not sin_fig else int(W * 0.40), (H - c.height) // 2 - 40
            if a < 1:
                c = c.copy(); c.putalpha(c.getchannel("A").point(lambda v, a=a: int(v * a)))
            dx = int((1 - a) * (-40 if g["lado"] == "izq" else 40))
            fr.alpha_composite(c, (x + dx, y))


def _render(esc, total, salida, audio, encabezado=None, nproc=None):
    """Dibuja los fotogramas en paralelo (trozos) y une con el audio."""
    solo = os.environ.get("EH_SOLO_FOTOGRAMAS")      # 22-dic-2026: prueba rápida, solo esos segundos en PNG (sin vídeo)
    if solo:
        for s_ in solo.split(","):
            t_ = float(s_)
            fr = esc.cuadro(t_)
            if encabezado:
                encabezado(fr, t_)
            fr.convert("RGB").save(Path(salida).parent / f"prueba_{t_:05.1f}.jpg", quality=88)
        raise SystemExit("fotogramas de prueba hechos")
    import imageio_ffmpeg
    import multiprocessing as mp
    FF = imageio_ffmpeg.get_ffmpeg_exe()
    tmp = Path(salida).parent / (Path(salida).stem + "_tmp")
    tmp.mkdir(exist_ok=True)
    nfr = int((total + 0.3) * FPS)
    nproc = nproc or max(1, min(4, (os.cpu_count() or 2) - 1))
    bordes = [nfr * k // nproc for k in range(nproc + 1)]

    corto = Path(salida).name.startswith("short_")
    sin_perdida = SIN_PERDIDA and corto               # el largo va directo a su compresión final (sin postpro.py)
    revisa = corto and os.environ.get("EH_REVISA", "1") == "1"   # 13-dic-2026: revisor automático (revisor_imagen.py)
    if revisa:
        import revisor_imagen as RI

    def trozo(k):
        a, b = bordes[k], bordes[k + 1]
        if revisa:
            RI.instala((esc.W, esc.H))
        ff = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                               f"{esc.W}x{esc.H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                               "-crf", "0" if sin_perdida else "15", "-pix_fmt", "yuv420p", str(tmp / f"t{k}.mp4")], stdin=subprocess.PIPE)
        for n in range(a, b):
            mira = revisa and n % RI.CADA == 0
            if mira:
                RI.empieza(n / FPS)
            fr = esc.cuadro(n / FPS)
            if encabezado:
                encabezado(fr, n / FPS)
            if mira:
                RI.termina(fr)
            ff.stdin.write(fr.convert("RGB").tobytes())
            if k == 0 and (n - a) % (FPS * 15) == 0:
                print(f"  fotograma {(n - a) * nproc}/{nfr} aprox.", flush=True)
        ff.stdin.close()
        if revisa:
            (tmp / f"cajas{k}.json").write_text(json.dumps(RI.hallazgos(), ensure_ascii=False), encoding="utf-8")
        return ff.wait()

    ctx = mp.get_context("fork")

    def hijo(k):
        try:
            os._exit(trozo(k))
        except Exception:
            import traceback
            traceback.print_exc(); os._exit(1)
    ps = [ctx.Process(target=hijo, args=(k,)) for k in range(nproc)]
    for p in ps:
        p.start()
    for p in ps:
        p.join()
    if any(p.exitcode for p in ps):
        raise RuntimeError("falló un trozo del render")
    if revisa:
        todo = sum((json.loads((tmp / f"cajas{k}.json").read_text(encoding="utf-8")) for k in range(nproc)
                    if (tmp / f"cajas{k}.json").exists()), [])
        (Path(salida).parent / (Path(salida).stem + "_cajas.json")).write_text(json.dumps(todo, ensure_ascii=False),
                                                                             encoding="utf-8")
    (tmp / "lista.txt").write_text("".join(f"file 't{k}.mp4'\n" for k in range(nproc)), encoding="utf-8")
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "lista.txt"),
                    "-i", str(audio), "-c:v", "libx264", "-preset", "veryfast" if sin_perdida else "slow", "-crf", "0" if sin_perdida else "17",
                    "-pix_fmt", "yuv420p",   # 23-nov: más nitidez. 13-dic: sin pérdida si luego va a postpro.py
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    str(salida)], check=True)
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)


def _cargos():
    try:
        import render_ambiente as RA
        return {n: re.sub(r"\s*\([^)]*\)", "", (c or "").split(";")[0]).strip() for n, c in RA._conocidas()}, \
            RA._conocidas()                            # 22-nov: sin las notas internas tras «;» (salían en el globo)
    except Exception:
        return {}, []


def _cargo_de(nombre, cargos):
    if nombre in cargos:
        return cargos[nombre]
    # 27-nov-2026: por apellido solo si no hay otro nombre de pila que lo contradiga (fallo real: a «Florentino Pérez» le
    # salió el cargo de Alvise Pérez, «Eurodiputado y líder de Se Acabó La Fiesta»)
    toks = _n(nombre).split() if nombre else []
    if not toks:
        return ""
    for n, c in cargos.items():
        tn = _n(n).split()
        if tn[-1:] != toks[-1:]:
            continue
        if len(toks) == 1 or len(tn) == 1 or set(toks[:-1]) & set(tn[:-1]):
            return c
    return ""


def _fuente_x(dia):
    """22-nov-2026: si una cita sale literal de un tuit de cuenta oficial (redes.json), su globo dice «X (@cuenta)»:
    es la fuente primaria. Devuelve una función cita -> fuente o None."""
    try:
        tuits = [x for x in json.loads((dia / "redes.json").read_text(encoding="utf-8")) if "(@" in x.get("quien", "")]
    except (OSError, ValueError):
        tuits = []
    # solo el texto PROPIO del tuit: el tuit que cita va entre «[cita a @…]» y es de otro (fallo real del 22-nov: la frase de
    # Sánchez salió «según X (@Mtelladof)» porque Tellado citaba su tuit)
    textos = [(_n(x["texto"].split(" [cita a @")[0]), "X (@" + x["quien"].split("(@")[1].rstrip(")") + ")") for x in tuits]

    def de(cita):
        c = _n(cita)
        return next((f for t, f in textos if len(c) > 12 and c in t), None)
    return de


# ---------------------------------------------------------------- Short (vertical)
def _cifra_img(pares):
    """Rótulo de cifra (26-nov-2026, idea del TikTok del debate a ocho): «8 ATRILES» en una línea, número en amarillo;
    con varios pares, uno detrás de otro («4 MUJERES  4 HOMBRES»). Va en el hueco entre el subtítulo (que acaba en
    0,39 H) y la cabeza del presentador (0,46 H): 120 px de alto."""
    fn, fr_ = fuente("Inter-Black.ttf", 104), fuente("Inter-Black.ttf", 54)
    medidas = [(int(fn.getlength(c)), int(fr_.getlength(r))) for c, r in pares]
    w = 34 + sum(wn + 30 + wr + 16 for wn, wr in medidas) + 44 * (len(medidas) - 1) + 30
    c = Image.new("RGBA", (w, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, 119), 26, fill=(10, 14, 28, 228))
    x = 34
    for (cifra, rotulo), (wn, wr) in zip(pares, medidas):
        d.text((x, -12), cifra, font=fn, fill=AMARILLO + (255,))
        d.rounded_rectangle((x + wn + 12, 26, x + wn + 30 + wr + 16, 94), 14, fill=ROJO + (255,))
        d.text((x + wn + 30, 28), rotulo, font=fr_, fill=(255, 255, 255, 255))
        x += wn + 30 + wr + 16 + 44
    return c


def _cifras(lista, tr):
    """[(t0, t1, imagen)]: cada cifra sale cuando el presentador dice su palabra «cuando» y dura hasta 2,4 s, sin salir
    de su tramo (en los tramos de cita hay globo y no cabe). Formato en el JSON del Short:
    "cifras": [{"cuando": "atriles", "cifra": "8", "rotulo": "ATRILES"}] o, con varios datos seguidos en un solo rótulo,
    {"cuando": "cuatro mujeres", "pares": [["4", "mujeres"], ["4", "hombres"]]}."""
    out = []
    for c in lista:
        clave = _n(c.get("cuando", "")).split()
        for g in tr:
            if g["tipo"] != "P" or g.get("cierre") or not clave:
                continue
            pal = [(_n(w), a, b) for w, a, b in g.get("pal", [])]
            hit = next((a for k, (w, a, b) in enumerate(pal)
                        if [x for x, _, _ in pal[k:k + len(clave)]] == clave), None)
            if hit is not None:
                pares = c.get("pares") or [[c.get("cifra", ""), c.get("rotulo", "")]]
                out.append((max(g["t0"], hit - 0.15), min(g["t1"] + 0.1, hit + 2.4),
                            _cifra_img([(str(a), str(b).upper()) for a, b in pares])))
                break
    # nunca dos a la vez: la siguiente espera a que se vaya la anterior
    out.sort(key=lambda x: x[0])
    for k in range(1, len(out)):
        if out[k][0] < out[k - 1][1] + 0.1:
            out[k - 1] = (out[k - 1][0], out[k][0] - 0.1, out[k - 1][2])
    return [x for x in out if x[1] - x[0] > 0.6]


def _corazon(tam, color=(230, 30, 60)):
    """12-dic-2026: corazón relleno (curva clásica), para el golpe «AMOR» y la escena «pareja»."""
    S_ = 4
    im = Image.new("RGBA", (tam * S_, tam * S_), (0, 0, 0, 0))
    pts = []
    for i in range(200):
        a = 2 * math.pi * i / 200
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((tam * S_ / 2 + x * tam * S_ / 36, tam * S_ / 2.1 - y * tam * S_ / 36))
    d = ImageDraw.Draw(im)
    d.polygon(pts, fill=color + (255,), outline=(255, 255, 255, 255))
    return im.resize((tam, tam), Image.LANCZOS)


# ---------------------------------------------------------------- 12-dic-2026: mejoras de personajes y fondos
# El usuario: «monta las mejoras con los fondos y los personajes». (1) filo de luz detrás de cada personaje con el color
# de su club o institución; (2) lo que pasó antes (`"pasado"` en el guion), en blanco y negro con grano; (3) focos del
# estadio con destellos y motas de luz; (4) el color del fondo según el tono (`"tono": "frio" | "calido"`).
HALO_PAD = 40
# 12-dic-2026 (el usuario, tras la prueba: «el filo de luz y las escenas en blanco y negro no me gustan como quedan, el resto
# sí»): filo de luz y pasado en blanco y negro, DESCARTADOS; se quedan la luz viva y el tono. El código queda sin usarse.
HALO_ACTIVO = False
PASADO_ACTIVO = False
AZULGRANA = ((0, 77, 152), (165, 0, 68))
CLUBES = [  # (claves en el nombre, color o par de colores)
    (("laporta", "flick", "yamal", "deco", "lewandowski", "raphinha", "pedri", "gavi", "barça", "barca"), AZULGRANA),
    (("florentino", "mbapp", "vinici", "bellingham", "ancelotti", "xabi", "courtois", "madrid"), (245, 210, 120)),
    (("tebas", "laliga"), (255, 75, 60)),
    (("louzán", "louzan", "soto", "rfef", "rubiales", "medina"), (210, 20, 40)),
    (("negreira",), (160, 160, 165)),
]
TONOS = {"frio": (10, 30, 80, 40), "calido": (120, 60, 10, 32)}
_LUZ = {}


def _con_luz(fig, tono):
    """13-dic-2026 (prueba «salto de calidad»): la figura recortada recibe la luz de la escena: un punto menos de brillo
    y contraste de estudio, el tono de color de la historia al 60 % y una caída de luz suave hacia abajo (el foco del
    estadio viene de arriba). Así no parece pegada encima del fondo."""
    clave = (id(fig), fig.size, tono)
    if clave in _LUZ:
        return _LUZ[clave][1]
    import numpy as np
    a = np.asarray(fig).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3:]
    rgb = (rgb - 128) * 0.94 + 128 - 6                         # menos contraste de estudio, algo menos de luz
    if tono in TONOS:
        c = np.array(TONOS[tono][:3], np.float32)
        w = TONOS[tono][3] / 255 * 0.6
        rgb = rgb * (1 - w) + c * w + rgb * w * 0.55           # tinte sin apagar
    caida = np.linspace(1.0, 0.82, rgb.shape[0], dtype=np.float32)[:, None, None]
    rgb = np.clip(rgb * caida, 0, 255)
    out = Image.fromarray(np.concatenate([rgb, al], axis=2).astype(np.uint8), "RGBA")
    if len(_LUZ) > 64:
        _LUZ.clear()
    _LUZ[clave] = (fig, out)                                   # se guarda la figura para que su id no se reutilice
    return out
_HALOS = {}


def _color_de(nombre, propios=None):
    """El color del filo de luz de una persona: el que fije el guion ("colores": {"Nombre": [r, g, b]}) o el de su club."""
    if propios and nombre in propios:
        c = propios[nombre]
        return tuple(tuple(x) for x in c) if c and isinstance(c[0], (list, tuple)) else tuple(c)
    n = _n(nombre or "")
    for claves, col in CLUBES:
        if any(k in n for k in claves):
            return col
    return None


def _halo_club(fig, color):
    """Filo de luz de color detrás de la figura (su silueta, ensanchada y difuminada); azulgrana: azul a un lado y grana
    al otro."""
    if color is None or not HALO_ACTIVO:
        return None
    k = (id(fig), fig.size, color)
    if k not in _HALOS:
        P_ = HALO_PAD
        m = Image.new("L", (fig.width + 2 * P_, fig.height + 2 * P_), 0)
        m.paste(fig.getchannel("A"), (P_, P_))
        m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.75))
        if isinstance(color[0], tuple):              # dos colores: de izquierda a derecha
            g = Image.linear_gradient("L").rotate(90).resize(m.size)
            a_ = Image.new("RGB", m.size, color[0])
            b_ = Image.new("RGB", m.size, color[1])
            col = Image.composite(a_, b_, g).convert("RGBA")
        else:
            col = Image.new("RGBA", m.size, color + (255,))
        col.putalpha(m)
        _HALOS[k] = col
    return _HALOS[k]


_GRANO = []


def _k_pasado(t, ventanas):
    for p0, p1 in ventanas:
        if p0 - 0.25 <= t <= p1 + 0.25:
            return max(0.0, min(1.0, (t - p0 + 0.25) / 0.25, (p1 + 0.25 - t) / 0.25))
    return 0.0


def _pasado_en(fr, t, ventanas):
    """Lo de antes, en blanco y negro con grano (entra y sale con un fundido de 0,25 s)."""
    for p0, p1 in ventanas:
        if p0 - 0.25 <= t <= p1 + 0.25:
            k = min(1.0, (t - p0 + 0.25) / 0.25, (p1 + 0.25 - t) / 0.25)
            gris = fr.convert("L").convert("RGBA")
            gris = Image.blend(gris, Image.new("RGBA", fr.size, (112, 96, 72, 255)), 0.12)   # un punto sepia
            if not _GRANO:
                import numpy as np
                rng_ = np.random.default_rng(7)
                for _ in range(6):
                    ruido = rng_.integers(0, 256, (fr.height // 2, fr.width // 2), dtype=np.uint8)
                    gr = Image.fromarray(ruido, "L").resize(fr.size)
                    capa = Image.new("RGBA", fr.size, (255, 255, 255, 0))
                    capa.putalpha(gr.point(lambda v: 28 if v > 200 else 0))
                    _GRANO.append(capa)
            gris.alpha_composite(_GRANO[int(t * 12) % len(_GRANO)])
            fr.paste(Image.blend(fr, gris, max(0.0, k)))
            return


_MOTAS = None


def _luz_viva(fr, t):
    """Focos del estadio que respiran (destellos suaves arriba) y motas de luz que suben despacio."""
    global _MOTAS
    W, H = fr.size
    if _MOTAS is None:
        import random
        r_ = random.Random(47)
        _MOTAS = [(r_.uniform(0, W), r_.uniform(0, H * 0.6), r_.uniform(2, 5), r_.uniform(8, 22), r_.uniform(0, 6.28))
                  for _ in range(36)]
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for k_, cx in enumerate((W * 0.18, W * 0.5, W * 0.82)):      # tres focos que laten a destiempo
        b = 0.5 + 0.5 * math.sin(t * 1.3 + k_ * 2.1)
        rad = 150
        d.ellipse((cx - rad, H * 0.17 - rad, cx + rad, H * 0.17 + rad), fill=(255, 245, 220, int(16 + 26 * b)))
    for x0, y0, r, v, ph in _MOTAS:
        y_ = (y0 - v * t) % (H * 0.6)
        a_ = int(70 + 60 * math.sin(t * 2 + ph))
        d.ellipse((x0 - r, y_ - r, x0 + r, y_ + r), fill=(255, 240, 200, max(0, a_)))
    fr.alpha_composite(capa.filter(ImageFilter.GaussianBlur(6)))


def _golpe_img(texto, estilo=""):
    """28-nov: rótulo de una palabra del remate, en el hueco entre el subtítulo y la cabeza (como las cifras).
    12-dic-2026: "estilo": "tachado" (raya roja encima: «FOBIA») o "corazon" (corazón que late al lado: «AMOR»)."""
    if estilo == "corazon":
        base = _golpe_img(texto)
        cz = _corazon(int(base.height * 1.25))
        c = Image.new("RGBA", (base.width + cz.width + 10, max(base.height, cz.height)), (0, 0, 0, 0))
        c.alpha_composite(base, (0, (c.height - base.height) // 2))
        c.alpha_composite(cz, (base.width + 10, (c.height - cz.height) // 2))
        c.info["late"] = True
        return c
    if estilo == "tachado":                           # la raya se dibuja en cada fotograma (_golpe_en), avanzando
        c = _golpe_img(texto)
        c.info["tachado"] = True
        return c
    tam = 100
    f = fuente("Inter-Black.ttf", tam)
    while f.getlength(texto) + 80 > 960 and tam > 50:   # 29-nov-2026: «EL BLANCO NO COTIZA» se salía de la pantalla
        tam -= 4
        f = fuente("Inter-Black.ttf", tam)
    w, h = int(f.getlength(texto)) + 80, int(tam * 1.2)
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 28, fill=ROJO + (240,))
    d.text((w / 2, h * 0.48), texto, font=f, fill=AMARILLO + (255,), anchor="mm", stroke_width=4, stroke_fill=(20, 10, 10))
    return c


_GOLPE_PAD = 70
_GOLPE_BRILLO = {}


def _golpe_brillo(im):
    """El golpe con sombra debajo y un halo rojo alrededor (12-dic-2026, prueba B que gustó al usuario)."""
    k = id(im)
    if k not in _GOLPE_BRILLO:
        P_ = _GOLPE_PAD
        c = Image.new("RGBA", (im.width + 2 * P_, im.height + 2 * P_), (0, 0, 0, 0))
        a = im.getchannel("A")
        halo = Image.new("RGBA", c.size, ROJO + (0,))
        m = Image.new("L", c.size, 0)
        m.paste(a, (P_, P_))
        halo.putalpha(m.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.6)))
        sombra = Image.new("RGBA", c.size, (0, 0, 0, 0))
        m2 = Image.new("L", c.size, 0)
        m2.paste(a, (P_, P_ + 16))
        sombra.putalpha(m2.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.35)))
        c.alpha_composite(halo)
        c.alpha_composite(sombra)
        c.alpha_composite(im, (P_, P_))
        _GOLPE_BRILLO[k] = c
    return _GOLPE_BRILLO[k]


def _muelle(dt, w=22.0, z=0.38):
    """Respuesta de un muelle amortiguado de 0 a 1 (se pasa un poco y vuelve)."""
    if dt <= 0:
        return 0.0
    wd = w * math.sqrt(1 - z * z)
    return 1 - math.exp(-z * w * dt) * (math.cos(wd * dt) + z / math.sqrt(1 - z * z) * math.sin(wd * dt))


ESTALLIDO = 0.6                                        # s que dura el estallido de una gráfica al aterrizar
BRILLOS_GRAFICAS = os.environ.get("EH_BRILLOS") == "1"  # 14-dic-2026: apagados por defecto (el usuario: sin brillos)


def _estallidos(escenas):
    """13-dic-2026 (el usuario: «las gráficas tienen que ser explosivas; impacto visual en todo momento»): instante y
    sitio en que aterriza el dato fuerte de cada gráfica (la columna destacada, el lado gordo del duelo, la cifra)."""
    out = []
    for e in escenas:
        if e["tipo"] in ("columnas", "duelo"):
            cs = e.get("columnas") or e.get("lados") or []
            k_d = next((k for k, x in enumerate(cs) if x.get("destaca")), None)
            if k_d is None or not e.get("tiempos"):
                continue
            n = len(cs)
            ancho_p = e["panel"].width if e.get("panel") is not None else 940
            x0_p = (1080 - ancho_p) // 2
            cx = x0_p + 40 + (ancho_p - 80) / n * (k_d + 0.5)
            y0 = int(1920 * 0.39) + 6 if ZONAS_SEGURAS else int(1920 * 0.40)
            out.append((e["tiempos"][k_d] + 0.55, cx, y0 + 330, ROJO))
        elif e["tipo"] == "cifra" and re.search(r"\d", str(e.get("cifra", ""))):
            out.append((e["t0"] + CUENTA, 540, int(1920 * 0.43) + 10 + 330, ROJO_BOLSA if _negativa(e) else AMARILLO))
    return out


def _estallido_en(fr, cx, cy, dt, color):
    """Fogonazo: rayos que salen del dato, una onda expansiva y chispas que vuelan y caen."""
    import random
    k = dt / ESTALLIDO
    capa = Image.new("RGBA", fr.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    rnd = random.Random(int(cx * 7 + cy))
    a_ = int(255 * (1 - k) ** 1.5)
    r_in, r_out = 60 + 260 * ease(min(1, k * 1.6)), 140 + 620 * ease(min(1, k * 1.3))
    for i in range(22):                                   # rayos
        ang = i / 22 * 2 * math.pi + rnd.uniform(-0.08, 0.08)
        larg = r_out * rnd.uniform(0.7, 1.0)
        w = int(rnd.uniform(10, 26) * (1 - k) + 3)
        d.line([(cx + math.cos(ang) * r_in, cy + math.sin(ang) * r_in),
                (cx + math.cos(ang) * larg, cy + math.sin(ang) * larg)],
               fill=((255, 220, 60) if i % 2 else (255, 255, 235)) + (a_,), width=w)
    rr = 80 + 700 * ease(k)                               # onda expansiva
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=color + (int(200 * (1 - k)),), width=max(2, int(18 * (1 - k))))
    for i in range(70):                                   # chispas
        ang = rnd.uniform(0, 2 * math.pi)
        v = rnd.uniform(700, 1700)
        x = cx + math.cos(ang) * v * dt
        y = cy + math.sin(ang) * v * dt + 1400 * dt * dt
        r = max(1.0, rnd.uniform(5, 11) * (1 - k))
        c = (255, 230, 120) if i % 3 else color
        d.ellipse((x - r, y - r, x + r, y + r), fill=c + (a_,))
    glow = capa.filter(ImageFilter.GaussianBlur(16))
    fr.alpha_composite(glow)
    fr.alpha_composite(glow)
    fr.alpha_composite(capa)
    if dt < 0.12:                                         # destello blanco
        fr.alpha_composite(Image.new("RGBA", fr.size, (255, 255, 255, int(110 * (1 - dt / 0.12)))))


def _empujon(fr, dt):
    """Golpe de cámara: la imagen entera da un empujón hacia delante y vuelve (0,25 s)."""
    if dt >= 0.25:
        return
    z = 1.0 + 0.06 * (1 - dt / 0.25) ** 2
    W, H = fr.size
    w2, h2 = int(W * z), int(H * z)
    big = fr.resize((w2, h2), Image.BILINEAR)
    fr.paste(big.crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H)), (0, 0))


def _golpe_en(fr, im, g0, g1, t, y_top, cx=None):
    cx = fr.width // 2 if cx is None else cx                                        # 19-dic-2026: también en el largo (1920)
    """12-dic-2026 (el usuario, tras la prueba B: «me gusta cómo entran las palabras gancho, hace que resalten»): el golpe
    cae desde grande y girado con efecto muelle, tiembla al llegar, se queda algo torcido con su halo rojo; en el tachado
    la raya se dibuja de izquierda a derecha y el del corazón late."""
    dt = t - g0
    x = _muelle(dt)
    sc = 2.2 - 1.2 * x
    rot = -12 + 9 * x
    if im.info.get("late"):
        sc *= 1.0 + 0.06 * abs(math.sin(math.pi * 1.8 * dt))
    f_ = dt * FPS
    tx = int(math.sin(f_ * 2.2) * (8 - f_) * 1.6) if f_ < 8 else 0
    a_ = max(0.0, min(1.0, x * 1.5)) * max(0.0, min(1.0, (g1 - t) / 0.18))
    c = _golpe_brillo(im)
    if im.info.get("tachado"):
        raya = max(0.0, min(1.0, (dt - 0.2) / 0.22))
        if raya > 0:
            c = c.copy()
            d = ImageDraw.Draw(c)
            P_ = _GOLPE_PAD
            x0, y0, x1, y1 = P_ + 20, P_ + im.height * 0.72, P_ + im.width - 20, P_ + im.height * 0.28
            xe, ye = x0 + (x1 - x0) * raya, y0 + (y1 - y0) * raya
            d.line([(x0, y0), (xe, ye)], fill=(255, 255, 255, 255), width=22)
            d.line([(x0, y0), (xe, ye)], fill=ROJO + (255,), width=14)
    c2 = c.resize((max(1, int(c.width * sc)), max(1, int(c.height * sc))), Image.BICUBIC)
    c2 = c2.rotate(-rot, resample=Image.BICUBIC, expand=True)
    if a_ < 1:
        c2.putalpha(c2.getchannel("A").point(lambda v, a_=a_: int(v * a_)))
    cy = y_top + im.height // 2
    if CINE and 0 < dt < 0.2:                                  # 13-dic-2026: desenfoque de movimiento al caer
        import numpy as np
        acu, n_ = None, 4
        for j in range(n_):
            dj = max(0.0, dt - j / (FPS * n_))
            xj = _muelle(dj)
            scj, rotj = 2.2 - 1.2 * xj, -12 + 9 * xj
            cj = c.resize((max(1, int(c.width * scj)), max(1, int(c.height * scj))), Image.BICUBIC)
            cj = cj.rotate(-rotj, resample=Image.BICUBIC, expand=True)
            capa = Image.new("RGBA", fr.size, (0, 0, 0, 0))
            capa.paste(cj, (cx - cj.width // 2 + tx, cy - cj.height // 2))
            arr = np.asarray(capa).astype(np.float32)
            arr[..., :3] *= arr[..., 3:] / 255                 # premultiplicado: el promedio no oscurece los bordes
            acu = arr if acu is None else acu + arr
        acu /= n_
        al_ = acu[..., 3:] * a_
        rgb_ = np.where(acu[..., 3:] > 0, acu[..., :3] / np.maximum(acu[..., 3:], 1e-3) * 255, 0)
        fr.alpha_composite(Image.fromarray(np.concatenate([np.clip(rgb_, 0, 255), al_], 2).astype(np.uint8), "RGBA"))
        return
    fr.alpha_composite(c2, (cx - c2.width // 2 + tx, cy - c2.height // 2))


def _golpes(lista, tr):
    """[(t0, t1, imagen)]: «golpes»: [{"cuando": "reclutas", "texto": "RECLUTAS"}]; sale al decirse y se va al empezar el
    siguiente o a los 1,8 s (nunca dos a la vez)."""
    out = []
    # 15-dic-2026 (fallo real, Short «Para Tebas, relato»: «Relato. En expulsiones» no salía porque «Relato.» cierra un
    # tramo y «En expulsiones» abre el siguiente): el «cuando» se busca en las palabras de TODOS los tramos seguidas
    todas = [(re.sub(r"[^\w]", "", _n(w)), a, b, g) for g in tr if g["tipo"] == "P" and not g.get("cierre")
             for w, a, b in g.get("pal", [])]                                   # «reclutas.» = «reclutas»
    for c in lista:
        clave = _n(c.get("cuando", "")).split()
        clave = [re.sub(r"[^\w]", "", x) for x in clave]
        if not clave:
            continue
        k_ = next((k for k in range(len(todas)) if [x[0] for x in todas[k:k + len(clave)]] == clave), None)
        if k_ is not None:
            hit, g = todas[k_][1], todas[k_][3]
            out.append((hit - 0.05, min(g["t1"] + 0.6, hit + 1.8),
                        _golpe_img(c.get("texto", "").upper(), c.get("estilo", ""))))
    out.sort(key=lambda x: x[0])
    for k in range(1, len(out)):
        if out[k][0] < out[k - 1][1] + 0.05:
            out[k - 1] = (out[k - 1][0], out[k][0] - 0.05, out[k - 1][2])
    # 30-nov-2026 (fallo real: «CULPABLES» seguía en pantalla al entrar la pantalla final): se va antes del cierre
    cierre = next((g["t0"] for g in tr if g.get("cierre") and g.get("t0") is not None), None)
    if cierre is not None:
        out = [(a, min(b, cierre - 0.35), im) for a, b, im in out if a < cierre - 0.6]
    return out


# ---------------------------------------------------------------- Escenas de dato (30-nov-2026, prueba)
# El usuario: «tenemos que encontrar una forma para que el canal mantenga su estilo cuando damos una noticia sin personajes
# ni cruces de declaraciones». La cifra o el documento hacen de personaje: el presentador se aparta (corte seco) y entra la
# tarjeta; la voz sigue narrando. En el JSON del Short:
#   "escenas_dato": [{"tipo": "cifra", "desde": "de diciembre", "hasta": "por elegir", "cifra": "23", "unidad": "DIC",
#                "rotulo": "Se constituyen las Cortes", "detalle": "a las 10:00", "fuente": "Real Decreto · BOE"},
#               {"tipo": "documento", "desde": "deja escrito", "lee": "si transcurrido", "hasta": "nuevas elecciones",
#                "titulo": "Constitución Española", "articulo": "Artículo 99.5", "texto": "…literal…",
#                "fuente": "Texto literal · BOE"}]
SERIF = Path("/usr/share/fonts/truetype/dejavu")


def _serif(tam, negrita=False):
    try:
        return ImageFont.truetype(str(SERIF / ("DejaVuSerif-Bold.ttf" if negrita else "DejaVuSerif.ttf")), tam)
    except OSError:
        return fuente("Inter-Bold.ttf" if negrita else "Inter-Regular.ttf", tam)


def _palabras_p(tr):
    """Todas las palabras dichas por el presentador, en orden: [(palabra normalizada, t_ini, t_fin)]."""
    out = []
    for g in tr:
        if g["tipo"] == "P" and not g.get("cierre"):
            out += [(re.sub(r"[^\w]", "", _n(w)), a, b) for w, a, b in g.get("pal", [])]
    return out


def _busca(pal, frase, desde=0):
    clave = [re.sub(r"[^\w]", "", w) for w in _n(frase).split()]
    for k in range(desde, len(pal) - len(clave) + 1):
        if [x for x, _, _ in pal[k:k + len(clave)]] == clave:
            return k, k + len(clave) - 1
    return None


def _negativa(c):
    """23-dic-2026 (el usuario: «los números negativos, acompañados de una gráfica tipo bolsa cuando tiene una gran
    caída, todo en rojo»): una cifra negativa (o con "bolsa": true) lleva gráfica de desplome y va en rojo."""
    return bool(c.get("bolsa")) or str(c.get("cifra", "")).strip().startswith(("-", "−"))


ROJO_BOLSA = (235, 30, 50)


def _bolsa_capa(w, h, frac, semilla=""):
    """Gráfica de bolsa que se dibuja de izquierda a derecha: sube con ruido y luego se desploma (todo en rojo)."""
    import random
    import zlib
    rnd = random.Random(zlib.crc32(str(semilla).encode()))
    n = 46
    ys, v = [], 0.30
    for i in range(n):
        q = i / (n - 1)
        if q < 0.6:
            v += rnd.uniform(-0.03, 0.06)
        else:
            v -= rnd.uniform(0.06, 0.2)
        v = min(0.92, max(0.06, v)) if q < 0.58 else min(0.92, max(0.0, v))
        ys.append(v)
    ys[-1] = 0.0
    capa = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa, "RGBA")
    for k in range(1, 4):                              # rejilla tenue
        d.line((0, int(h * k / 4), w, int(h * k / 4)), fill=(255, 255, 255, 26), width=2)
    for k in range(1, 6):
        d.line((int(w * k / 6), 0, int(w * k / 6), h), fill=(255, 255, 255, 16), width=2)
    m = max(2, int(round(n * min(1.0, max(0.0, frac)))))
    pts = [(int(w * i / (n - 1)), int(h - 12 - (h - 24) * ys[i])) for i in range(m)]
    d.polygon(pts + [(pts[-1][0], h), (0, h)], fill=ROJO_BOLSA + (62,))
    d.line(pts, fill=ROJO_BOLSA + (255,), width=8, joint="curve")
    x, y = pts[-1]
    d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=ROJO_BOLSA + (255,))
    d.ellipse((x - 24, y - 24, x + 24, y + 24), outline=ROJO_BOLSA + (120,), width=4)
    return capa


BOLSA = 1.4                                            # lo que tarda en dibujarse la gráfica de desplome


def _panel_cifra(c):
    """Panel sin el número (el número se dibuja en cada fotograma, contando)."""
    neg = _negativa(c)
    W_, H_ = 940, (780 if neg else 720)                # 23-dic-2026: con bolsa, franja propia para la gráfica
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    borde = ROJO_BOLSA if neg else AMARILLO
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 40, fill=(10, 14, 28, 238), outline=borde + (255,), width=5)
    rot = (c.get("rotulo") or "").upper()
    tam = 54
    f = fuente("Inter-Black.ttf", tam)
    while f.getlength(rot) > W_ - 140 and tam > 30:
        tam -= 2
        f = fuente("Inter-Black.ttf", tam)
    w = int(f.getlength(rot)) + 60
    d.rounded_rectangle(((W_ - w) // 2, 44, (W_ + w) // 2, 44 + tam + 34), 18, fill=ROJO + (255,))
    d.text((W_ / 2, 44 + (tam + 34) / 2), rot, font=f, fill=(255, 255, 255, 255), anchor="mm")
    if c.get("detalle"):
        # 30-nov-2026 (fallo real: «Vinícius: 61 %, según Defensa Central» se cortaba por los dos lados): encoge hasta
        # caber y, si ni así, va en dos líneas
        tam_d, txt_d = (48 if neg else 64), c["detalle"]
        fd = fuente("Inter-Bold.ttf", tam_d)
        while fd.getlength(txt_d) > W_ - 80 and tam_d > (34 if neg else 46):
            tam_d -= 2
            fd = fuente("Inter-Bold.ttf", tam_d)
        lineas_d = [txt_d] if fd.getlength(txt_d) <= W_ - 80 else envuelve(txt_d, fd, W_ - 80)[:2]
        y_d = 668 if neg else 560
        for k_, l_ in enumerate(lineas_d):
            d.text((W_ / 2, y_d + (k_ - (len(lineas_d) - 1) / 2) * tam_d * 1.15), l_, font=fd,
                   fill=(255, 255, 255, 255), anchor="mm")
    if c.get("fuente"):
        # 17-dic-2026 (Short de Bruselas: «Fuente: Tribunal General de la UE (22-5-2019, asunto T-791/16)» se cortaba por
        # los dos lados): la línea de la fuente encoge hasta caber en el panel
        txt_f, tam_f = f"Fuente: {c['fuente']}", 34
        ff = fuente("Inter-SemiBold.ttf", tam_f)
        while ff.getlength(txt_f) > W_ - 80 and tam_f > 22:
            tam_f -= 1
            ff = fuente("Inter-SemiBold.ttf", tam_f)
        d.text((W_ / 2, H_ - (40 if neg else 52)), txt_f, font=ff, fill=(175, 182, 200, 255), anchor="mm")
    return im


def _panel_barras(c):
    """30-nov-2026 (el usuario: «es muy denso y visualmente poco atractivo; hay que encontrar un incentivo visual»):
    comparativa de 2-3 cifras en barras que crecen. Formato: {"tipo": "barras", "desde", "hasta", "rotulo",
    "barras": [{"etiqueta": "Lo que presenta el club", "valor": -168}, …], "unidad": "MILLONES", "fuente"}.
    Devuelve el fondo del panel; las barras se dibujan en cada fotograma (crecen)."""
    W_, H_ = 940, 170 + 202 * max(2, len(c.get("barras") or [])) + 120
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 40, fill=(10, 14, 28, 238), outline=AMARILLO + (255,), width=5)
    rot = (c.get("rotulo") or "").upper()
    tam = 50
    f = fuente("Inter-Black.ttf", tam)
    while f.getlength(rot) > W_ - 140 and tam > 30:
        tam -= 2
        f = fuente("Inter-Black.ttf", tam)
    w = int(f.getlength(rot)) + 60
    d.rounded_rectangle(((W_ - w) // 2, 40, (W_ + w) // 2, 40 + tam + 30), 18, fill=ROJO + (255,))
    d.text((W_ / 2, 40 + (tam + 30) / 2), rot, font=f, fill=(255, 255, 255, 255), anchor="mm")
    if c.get("fuente"):
        d.text((W_ / 2, H_ - 40), f"Fuente: {c['fuente']}", font=fuente("Inter-SemiBold.ttf", 30),
               fill=(175, 182, 200, 255), anchor="mm")
    return im


def _barras_en(e, frac):
    """Dibuja las barras sobre una copia del panel; frac (0-1) = cuánto han crecido."""
    pan = e["panel"].copy()
    d = ImageDraw.Draw(pan)
    bs = e.get("barras") or []
    if not bs:
        return pan
    W_ = pan.width
    x0, x1 = 60, W_ - 60
    alto_b, hueco = 92, 150
    y = 170
    tope = max(abs(float(b.get("valor", 0))) for b in bs) or 1
    fe, fv = fuente("Inter-Bold.ttf", 36), fuente("Inter-Black.ttf", 64)
    colores = [(120, 130, 150), ROJO, AMARILLO]
    for k, b in enumerate(bs):
        v = float(b.get("valor", 0))
        d.text((x0, y), str(b.get("etiqueta", "")), font=fe, fill=(255, 255, 255, 255), anchor="ls")
        largo = (x1 - x0 - 230) * abs(v) / tope * ease(min(1.0, frac * 1.15 - k * 0.12))
        col = colores[min(k, len(colores) - 1)] if len(bs) > 1 else ROJO
        d.rounded_rectangle((x0, y + 16, x0 + max(12, largo), y + 16 + alto_b), 14, fill=col + (255,))
        val = v * ease(min(1.0, frac * 1.15 - k * 0.12))
        # 2-dic-2026 (fallo real: 3,38 / 4,89 / 6,21 salían «3», «5», «6»): los decimales del dato, a la española
        dec = min(2, len(str(abs(v)).split(".")[1].rstrip("0"))) if "." in str(abs(v)) else 0
        txt = (f"{val:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")) if abs(v) >= 1 else f"{val:.2f}".replace(".", ",")
        d.text((x0 + max(12, largo) + 18, y + 16 + alto_b / 2), txt, font=fv, fill=(255, 255, 255, 255), anchor="lm")
        y += alto_b + hueco - 40
    if e.get("unidad"):
        d.text((x1, y + 6), e["unidad"].upper(), font=fuente("Inter-Black.ttf", 40), fill=AMARILLO + (255,), anchor="rs")
    return pan


def _panel_lista(c):
    """5-dic-2026 (el usuario: pullas sobre todo lo que vende Laporta): lista que se rellena al nombrar cada cosa
    ("cuando") y, al salir, se le estampa un sello («VENDIDO», «EN VENTA»). Formato: {"tipo": "lista", "desde", "hasta",
    "rotulo", "items": [{"texto": "TELE · 25 AÑOS", "cuando": "un trozo de la tele", "sello": "VENDIDO"}, …], "fuente"}.
    Devuelve el fondo del panel; los renglones y sellos se dibujan en cada fotograma."""
    n = max(2, len(c.get("items") or []))
    if c.get("estilo") == "logros":                    # 17-dic-2026: logros de videojuego, sin caja: rótulo y tarjetas
        return _panel_logros(c)
    W_, H_ = 940, 150 + FILA_LISTA * n + 70             # 12-dic-2026: renglones más altos (antes 108)
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 40, fill=(10, 14, 28, 238), outline=AMARILLO + (255,), width=5)
    rot = (c.get("rotulo") or "").upper()
    tam = 46
    f = fuente("Inter-Black.ttf", tam)
    while f.getlength(rot) > W_ - 120 and tam > 28:
        tam -= 2
        f = fuente("Inter-Black.ttf", tam)
    w = int(f.getlength(rot)) + 60
    x_r = 40 if c.get("estilo") == "logros" else (W_ - w) // 2   # 17-dic-2026: en «logros», a la izquierda (contador a la derecha)
    d.rounded_rectangle((x_r, 36, x_r + w, 36 + tam + 30), 18, fill=ROJO + (255,))
    d.text((x_r + w / 2, 36 + (tam + 30) / 2), rot, font=f, fill=(255, 255, 255, 255), anchor="mm")
    if c.get("fuente"):
        ff, tf, tam_f = fuente("Inter-SemiBold.ttf", 26), f"Fuente: {c['fuente']}", 26
        while ff.getlength(tf) > W_ - 60 and tam_f > 18:
            tam_f -= 1
            ff = fuente("Inter-SemiBold.ttf", tam_f)
        d.text((W_ / 2, H_ - 34), tf, font=ff, fill=(175, 182, 200, 255), anchor="mm")
    return im


FILA_LISTA = 140                                       # 12-dic-2026 (el usuario: «más impactante»): lista más grande


def _sello(txt, color):
    """Sello de goma («VENDIDO»): letras gruesas con marco, algo girado."""
    f = fuente("Inter-Black.ttf", 52)                 # 12-dic-2026: sello más grande (antes 40)
    w, h = int(f.getlength(txt)) + 40, 80
    im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, w + 10, h + 10), 12, outline=color + (255,), width=7)
    d.text((10 + w / 2, 10 + h / 2), txt, font=f, fill=color + (255,), anchor="mm")
    return im.rotate(8, resample=Image.BICUBIC, expand=True)


def _lista_en(e, t):
    pan = e["panel"].copy()
    d = ImageDraw.Draw(pan)
    W_ = pan.width
    fi = fuente("Inter-Black.ttf", 60)
    for k, it in enumerate(e.get("items") or []):
        tc = e["tiempos"][k]
        if t < tc:
            continue
        y = 150 + FILA_LISTA * k
        a_ = min(1.0, (t - tc) / 0.15)
        txt_i, fi_, tam_i = str(it.get("texto", "")).upper(), fi, 60
        if "_tam" not in e:                            # 17-dic-2026: todos los renglones al MISMO tamaño (el del que
            tams = []                                  # menos cabe), para que la lista se lea como una lista
            for it_ in e.get("items") or []:
                st_ = (it_.get("sello") or "").upper()
                # 20-dic-2026: el hueco es el ancho REAL del sello (antes 400 fijos: «EN EL MUNDIAL» pisaba el texto)
                hueco = 170 if st_ == "CHECK" else (_sello(st_, ROJO).width + 50 if st_ else 60)
                tx_, tm_ = str(it_.get("texto", "")).upper(), 60
                while fuente("Inter-Black.ttf", tm_).getlength(tx_) > W_ - 60 - hueco and tm_ > 30:   # nunca pisa el sello
                    tm_ -= 2
                tams.append(tm_)
            e["_tam"] = min(tams or [60])
        tam_i = e["_tam"]
        fi_ = fuente("Inter-Black.ttf", tam_i)
        d.text((60 - int(40 * (1 - ease(a_))), y + FILA_LISTA // 2), txt_i, font=fi_,   # entra deslizando
               fill=(255, 255, 255, int(255 * a_)), anchor="lm")
        st = (it.get("sello") or "").upper()
        if st == "CHECK" and t >= tc + 0.3:            # 17-dic-2026 (el usuario: «lista de logros conseguidos»): check
            import escena_objeto as EO                 # verde (icono de línea Tabler) que salta al lado del logro
            if "_check" not in e:
                fondo_c = Image.new("RGBA", (112, 112), (0, 0, 0, 0))
                ImageDraw.Draw(fondo_c).ellipse((6, 6, 106, 106), fill=(30, 170, 80, 255))
                fondo_c.alpha_composite(EO.icono("check", 112, color=(255, 255, 255), grosor=2.6))
                e["_check"] = fondo_c
            q = EO._muelle(min(1.0, (t - tc - 0.3) / 0.4))
            im2 = e["_check"].resize((max(1, int(112 * q)), max(1, int(112 * q))), Image.LANCZOS) if q < 1 else e["_check"]
            pan.alpha_composite(im2, (int(W_ - 40 - 56 - im2.width / 2), int(y + FILA_LISTA // 2 - im2.height / 2)))
            continue
        if st and t >= tc + 0.35:
            fr_ = min(1.0, (t - tc - 0.35) / 0.18)
            col = ROJO if st == "VENDIDO" else (255, 140, 0)
            se = e.setdefault("_sellos", {}).get(st) or e["_sellos"].setdefault(st, _sello(st, col))
            sc = 2.2 - 1.2 * ease(fr_)                 # cae como un golpe de sello (12-dic: desde más alto)
            im2 = se.resize((max(1, int(se.width * sc)), max(1, int(se.height * sc))), Image.LANCZOS)
            if fr_ < 1:
                im2.putalpha(im2.getchannel("A").point(lambda v, f_=fr_: int(v * f_)))
            dl_ = t - tc - 0.53                         # 12-dic-2026: al caer, el sello tiembla
            tb_ = int(9 * math.sin(dl_ * 60) * (1 - dl_ / 0.3)) if 0 <= dl_ < 0.3 else 0
            pan.alpha_composite(im2, (W_ - 40 - im2.width + int((sc - 1) * se.width / 2) + tb_,
                                      int(y + FILA_LISTA // 2 - im2.height / 2)))
    return pan


FILA_LOGRO, CAB_LOGRO, W_LOGRO = 122, 96, 1010


def _panel_logros(c):
    """Lienzo transparente de la lista «logros»: solo el rótulo (las tarjetas, el marcador y la fuente, en cada fotograma)."""
    n = max(2, len(c.get("items") or []))
    W_, H_ = W_LOGRO, CAB_LOGRO + FILA_LOGRO * n + 52
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rot = (c.get("rotulo") or "").upper()
    tam = 50
    f = fuente("Inter-Black.ttf", tam)
    while f.getlength(rot) > W_ - 330 and tam > 28:
        tam -= 2
        f = fuente("Inter-Black.ttf", tam)
    w = int(f.getlength(rot)) + 60
    d.rounded_rectangle((10, 6, 10 + w, 6 + tam + 32), 18, fill=ROJO + (255,))
    d.text((10 + w / 2, 6 + (tam + 32) / 2), rot, font=f, fill=(255, 255, 255, 255), anchor="mm")
    return im


def _logros_en(e, t):
    """17-dic-2026 (el usuario: «una lista de logros conseguidos… que la lista sea más impactante»; de 4 estilos elige el B,
    «logros de videojuego»; después: la lista salía pequeña y con un hueco vacío): lista con "estilo": "logros". Sin caja:
    el rótulo y, debajo, tarjetas a todo lo ancho que entran con rebote al nombrarse y se quedan apiladas; los conseguidos
    («sello»: «CHECK») llevan trofeo amarillo que salta, «LOGRO DESBLOQUEADO» y «+100», y suman al marcador de puntos; los
    demás, medalla gris con su estado («EN CURSO», «PENDIENTE»). La fuente va bajo la última tarjeta. Sin brillos."""
    import escena_objeto as EO
    pan = e["panel"].copy()
    d = ImageDraw.Draw(pan)
    W_ = pan.width
    items = e.get("items") or []
    if "_trofeo" not in e:
        e["_trofeo"] = EO.icono("trophy", 62, color=(10, 14, 28), grosor=2.2)
        e["_medalla"] = EO.icono("award", 62, color=(150, 156, 175), grosor=2.0)
    fe, fm = fuente("Inter-Black.ttf", 28), fuente("Inter-Black.ttf", 32)
    x_t = 150                                          # donde empieza el texto (tras el trofeo)
    if "_tam" not in e:                                # todos al mismo tamaño, el del que menos cabe
        tams = []
        for it_ in items:
            tm_ = 50
            while fuente("Inter-Black.ttf", tm_).getlength(str(it_.get("texto", "")).upper()) > W_ - x_t - 40 and tm_ > 26:
                tm_ -= 2
            tams.append(tm_)
        e["_tam"] = min(tams or [50])
    fb = fuente("Inter-Black.ttf", e["_tam"])
    vistos = [k for k in range(len(items)) if t >= e["tiempos"][k]]
    ultimo = vistos[-1] if vistos else None
    puntos = 0
    for k in vistos:
        it, tc = items[k], e["tiempos"][k]
        ok = (it.get("sello") or "").upper() == "CHECK"
        y = CAB_LOGRO + FILA_LOGRO * k
        q = EO._muelle(min(1.0, (t - tc) / 0.4))
        a_ = min(1.0, (t - tc) / 0.1)
        sale = t >= tc + 0.3                           # el logro se «desbloquea» 0,3 s después de entrar
        tarjeta = Image.new("RGBA", (W_, FILA_LOGRO), (0, 0, 0, 0))
        dt_ = ImageDraw.Draw(tarjeta)
        borde = AMARILLO if (ok and sale) else (90, 96, 120)
        dt_.rounded_rectangle((4, 6, W_ - 5, FILA_LOGRO - 6), 26, fill=(14, 18, 32, 245), outline=borde + (255,),
                              width=6 if k == ultimo else 3)
        cx, cy = 74, FILA_LOGRO // 2
        if ok and sale:                                # el trofeo salta dentro de su círculo amarillo
            qs = EO._muelle(min(1.0, (t - tc - 0.3) / 0.4))
            r = int(46 * qs)
            dt_.ellipse((cx - r, cy - r, cx + r, cy + r), fill=AMARILLO + (255,))
            ic = e["_trofeo"] if qs >= 1 else e["_trofeo"].resize((max(1, int(62 * qs)),) * 2, Image.LANCZOS)
            tarjeta.alpha_composite(ic, (int(cx - ic.width / 2), int(cy - ic.height / 2)))
            puntos += 100
        else:
            dt_.ellipse((cx - 46, cy - 46, cx + 46, cy + 46), fill=(60, 66, 90, 255))
            tarjeta.alpha_composite(e["_medalla"], (int(cx - 31), int(cy - 31)))
        estado = "LOGRO DESBLOQUEADO" if ok else (it.get("sello") or "").upper()
        if not ok or sale:
            dt_.text((x_t, 36), estado, font=fe, fill=(AMARILLO if ok else (255, 140, 0)) + (255,), anchor="lm")
        dt_.text((x_t, 82), str(it.get("texto", "")).upper(), font=fb, fill=(255, 255, 255, 255), anchor="lm")
        if ok and sale:                                # «+100» que sube un poco al aparecer
            qp = min(1.0, (t - tc - 0.3) / 0.35)
            dt_.text((W_ - 30, 36 + int(14 * (1 - ease(qp)))), "+100", font=fm, fill=(40, 200, 90, int(255 * qp)),
                     anchor="rm")
        if q < 1 or a_ < 1:                            # entra creciendo desde el centro con rebote (sin salirse)
            k_ = max(0.05, 0.6 + 0.4 * q)
            tarjeta = tarjeta.resize((max(1, int(W_ * k_)), max(1, int(FILA_LOGRO * k_))), Image.LANCZOS)
            if a_ < 1:
                tarjeta.putalpha(tarjeta.getchannel("A").point(lambda v, f_=a_: int(v * f_)))
        pan.alpha_composite(tarjeta, (int((W_ - tarjeta.width) / 2), int(y + (FILA_LOGRO - tarjeta.height) / 2)))
    if vistos:                                         # marcador de puntos junto al rótulo
        fcnt = fuente("Inter-Black.ttf", 44)
        txt_c = f"{puntos} PTS"
        w_c = int(fcnt.getlength(txt_c)) + 44
        d.rounded_rectangle((W_ - 10 - w_c, 6, W_ - 10, 88), 18, fill=AMARILLO + (255,))
        d.text((W_ - 10 - w_c / 2, 47), txt_c, font=fcnt, fill=(10, 14, 28, 255), anchor="mm")
        if e.get("fuente"):                            # la fuente, bajo la última tarjeta
            ff = fuente("Inter-SemiBold.ttf", 26)
            d.text((W_ / 2, CAB_LOGRO + FILA_LOGRO * (ultimo + 1) + 22), f"Fuente: {e['fuente']}", font=ff,
                   fill=(225, 228, 238, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, 200))
    return pan


def _panel_columnas(c, alto=900):
    """5-dic-2026 (el usuario: «una tabla gráfica dinámica con columnas subiendo conforme se van diciendo sus datos»):
    columnas verticales de menos a más, cada una sale cuando la voz nombra a su equipo ("cuando") y crece hasta su
    valor; la que lleva "destaca" va en amarillo y, al llegar, sale el "remate" («MÁS DEL DOBLE»). Formato:
    {"tipo": "columnas", "desde", "hasta", "rotulo", "columnas": [{"etiqueta": "City", "valor": -1, "cuando": "El City"},
    …, {"etiqueta": "Barça", "valor": 7, "cuando": "el Barça", "destaca": true}], "remate": "MÁS DEL DOBLE", "fuente"}.
    Devuelve el fondo del panel (título y fuente); las columnas se dibujan en cada fotograma."""
    W_, H_ = 940, alto
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 40, fill=(10, 14, 28, 238), outline=AMARILLO + (255,), width=5)
    rot = (c.get("rotulo") or "").upper()
    tam = 46
    f = fuente("Inter-Black.ttf", tam)
    while f.getlength(rot) > W_ - 120 and tam > 28:
        tam -= 2
        f = fuente("Inter-Black.ttf", tam)
    w = int(f.getlength(rot)) + 60
    d.rounded_rectangle(((W_ - w) // 2, 36, (W_ + w) // 2, 36 + tam + 30), 18, fill=ROJO + (255,))
    d.text((W_ / 2, 36 + (tam + 30) / 2), rot, font=f, fill=(255, 255, 255, 255), anchor="mm")
    if c.get("fuente"):
        ff, tf = fuente("Inter-SemiBold.ttf", 26), f"Fuente: {c['fuente']}"
        tam_f = 26
        while ff.getlength(tf) > W_ - 60 and tam_f > 18:
            tam_f -= 1
            ff = fuente("Inter-SemiBold.ttf", tam_f)
        d.text((W_ / 2, H_ - 34), tf, font=ff, fill=(175, 182, 200, 255), anchor="mm")
    return im


ESCUDOS = Path(__file__).resolve().parent / "futbol" / "imagenes" / "Escudos"


def _escudo(nombre, lado):
    """12-dic-2026: escudo real del club (futbol/imagenes/Escudos/<nombre>.png, de Wikipedia) encajado en lado×lado."""
    f = ESCUDOS / f"{nombre}.png"
    if not nombre or not f.exists():
        return None
    im = Image.open(f).convert("RGBA")
    im.thumbnail((lado, lado), Image.LANCZOS)
    return im


def _columnas_en(e, t):
    """Dibuja las columnas sobre una copia del panel en el instante t (cada una crece desde su «cuando»).
    12-dic-2026 (el usuario: «una columna muy agresiva y con el doble de tamaño que la anterior para mostrar bien la
    anomalía»): cada columna puede llevar "escudo" (futbol/imagenes/Escudos); la "destaca" sale disparada con rebote,
    en rojo con resplandor y borde amarillo, deja una raya a la altura de la mayor de las demás, fogonazo al aterrizar
    y el "remate" cae como sello grande."""
    pan = e["panel"].copy()
    d = ImageDraw.Draw(pan)
    cs = e.get("columnas") or []
    if not cs:
        return pan
    W_, H_ = pan.size
    vals = [float(x.get("valor", 0)) for x in cs]
    vmax, vmin = max(max(vals), 0.0) or 1.0, min(min(vals), 0.0)
    con_escudo = any(col.get("escudo") for col in cs)
    top, bot = 330, H_ - ((215 if ZONAS_SEGURAS else 260) if con_escudo else 150)  # abajo: escudo y nombre
    escala = (bot - top) / (vmax - vmin)
    y_cero = top + vmax * escala
    x0, x1 = 40, W_ - 40
    hueco = (x1 - x0) / len(cs)
    ancho = min(130, hueco * 0.68)
    d.line((x0, y_cero, x1, y_cero), fill=(120, 128, 150, 255), width=3)
    fe, fv = fuente("Inter-Bold.ttf", 30), fuente("Inter-Black.ttf", 52)
    k_d = next((k for k, col in enumerate(cs) if col.get("destaca")), None)
    for k, (col, v) in enumerate(zip(cs, vals)):
        tc = e["tiempos"][k]
        if t < tc:
            continue
        cx = x0 + hueco * (k + 0.5)
        dest = k == k_d
        fr_ = _back((t - tc) / 0.7) if dest else ease(min(1.0, (t - tc) / 0.5))
        an = ancho * (1.25 if dest else 1.0)
        alto = v * escala * fr_
        ya, yb = sorted((y_cero - alto, y_cero))
        if BRILLOS_GRAFICAS and dest and abs(yb - ya) >= 2:   # resplandor rojo (apagado: el usuario, sin brillos)
            glow = Image.new("RGBA", pan.size, (0, 0, 0, 0))
            ImageDraw.Draw(glow).rounded_rectangle((cx - an / 2 - 24, ya - 24, cx + an / 2 + 24, yb), 26,
                                                   fill=(255, 40, 40, 160))
            pan.alpha_composite(glow.filter(ImageFilter.GaussianBlur(22)))
            d = ImageDraw.Draw(pan)
        color = ROJO if dest else ((128, 136, 156) if k_d is not None else (AMARILLO if col.get("destaca") else (128, 136, 156)))
        if abs(yb - ya) >= 2:
            d.rounded_rectangle((cx - an / 2, ya, cx + an / 2, yb), 12, fill=color + (255,))
        if dest:
            otros = [x for j, x in enumerate(vals) if j != k]
            ref = max(otros) if otros else 0
            if ref > 0 and fr_ >= 0.6:            # raya a la altura de la mayor de las demás: se ve que es el doble
                yr = y_cero - ref * escala
                # 13-dic-2026 (el revisor de imagen: la raya cruzaba el «+3» del Inter): empieza en la primera columna
                # que llega a esa altura; las más bajas, a su izquierda, tienen su número justo donde pasaría la raya
                k_ref = next((j for j, x in enumerate(vals) if j != k and x == ref), 0) if ZONAS_SEGURAS else 0
                for xx in range(int(x0 + hueco * k_ref), int(cx + an / 2), 30):
                    d.line((xx, yr, xx + 16, yr), fill=(255, 255, 255, 230), width=5)
            if abs(yb - ya) >= 2:
                d.rounded_rectangle((cx - an / 2, ya, cx + an / 2, yb), 12, outline=AMARILLO + (255,), width=7)
        txt = ("+" if v > 0 else ("−" if v < 0 else "")) + f"{abs(v) * min(1.0, fr_):.0f}"
        if e.get("formato") == "euros":               # 13-dic-2026: cantidades de dinero («145.000 €», sin signo)
            txt = f"{int(round(abs(v) * min(1.0, fr_))):,}".replace(",", ".") + " €"
        fv_ = fuente("Inter-Black.ttf", 96) if dest else fv
        while fv_.getlength(txt) > hueco - 16 and fv_.size > 34:   # 13-dic-2026: «300.000 €» cabe en su columna
            fv_ = fuente("Inter-Black.ttf", fv_.size - 4)
        d.text((cx, (ya if v >= 0 else y_cero) - 14), txt, font=fv_,
               fill=(AMARILLO if dest else (255, 255, 255)) + (255,), anchor="ms")
        esc_ = _escudo(col.get("escudo"), 96 if dest else 84)
        if esc_ is not None:
            pan.alpha_composite(esc_, (int(cx - esc_.width / 2), int(bot + (10 if ZONAS_SEGURAS else 20) +
                                                                     (96 - esc_.height) / 2)))
            d = ImageDraw.Draw(pan)
        et = str(col.get("etiqueta", ""))
        fe_, tam_e = fe, 30
        while fe_.getlength(et) > hueco - 6 and tam_e > 18:
            tam_e -= 1
            fe_ = fuente("Inter-Bold.ttf", tam_e)
        d.text((cx, bot + ((126 if ZONAS_SEGURAS else 165) if con_escudo else 70)), et, font=fe_,
               fill=(AMARILLO if dest else (230, 232, 240)) + (255,), anchor="ms")
    if k_d is not None and t >= e["tiempos"][k_d]:
        tl = e["tiempos"][k_d] + 0.55                 # aterriza: fogonazo y sello
        if tl <= t < tl + 0.3:
            fl = Image.new("RGBA", pan.size, (255, 255, 255, int(170 * (1 - (t - tl) / 0.3))))
            fl.putalpha(Image.composite(fl.getchannel("A"), Image.new("L", pan.size, 0), pan.getchannel("A")))
            pan.alpha_composite(fl)
        if e.get("remate") and t >= tl + 0.1:
            fr_ = min(1.0, (t - tl - 0.1) / 0.18)
            if "_sello_c" not in e:
                f = fuente("Inter-Black.ttf", 96)
                txt = e["remate"].upper()
                w, h = int(f.getlength(txt)) + 60, 140
                im = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0))
                di = ImageDraw.Draw(im)
                di.rounded_rectangle((12, 12, w + 12, h + 12), 20, fill=AMARILLO + (255,), outline=(20, 20, 20, 255),
                                     width=8)
                di.text((12 + w / 2, 12 + h / 2), txt, font=f, fill=(20, 20, 20, 255), anchor="mm")
                e["_sello_c"] = im.rotate(8, resample=Image.BICUBIC, expand=True)
            se = e["_sello_c"]
            sc = 2.0 - ease(fr_)
            im2 = se.resize((max(1, int(se.width * sc)), max(1, int(se.height * sc))), Image.LANCZOS)
            if fr_ < 1:
                im2.putalpha(im2.getchannel("A").point(lambda v_, f_=fr_: int(v_ * f_)))
            xs = x0 + hueco * max(0.5, k_d - 2.0)   # a la izquierda, sin pisar el número de la columna gorda
            lim = x0 + hueco * (k_d + 0.5) - 150 - im2.width
            pan.alpha_composite(im2, (int(max(10, min(lim, xs - im2.width / 2))), int(215 - im2.height / 2)))
    return pan


def _panel_duelo(c):
    """7-dic-2026 (el usuario: «gráficas muy escandalosas, que visualmente se vea la diferencia»): duelo de DOS
    columnas gigantes; la segunda («destaca») sale disparada, rebota, el panel tiembla con un fogonazo y cae un sello
    enorme con el «remate» («×4,5»). Formato: {"tipo": "duelo", "desde", "hasta", "rotulo", "lados": [{"etiqueta":
    "AL BARÇA", "valor": 6, "cuando": "seis faltas"}, {"etiqueta": "AL MADRID", "valor": 27, "cuando": "veintisiete",
    "destaca": true}], "remate": "×4,5", "fuente"}. Devuelve el fondo del panel; las columnas van en cada fotograma."""
    c = dict(c, columnas=c.get("lados") or [])
    return _panel_columnas(c, alto=ALTO_COLUMNAS)          # más alto que el resto: que la diferencia se vea de lejos


def _back(x):
    """Crece con rebote: se pasa un poco y vuelve (para la columna que «sale disparada»)."""
    x = max(0.0, min(1.0, x))
    s = 1.9
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def _duelo_en(e, t):
    pan = e["panel"].copy()
    d = ImageDraw.Draw(pan)
    ls = e.get("lados") or []
    if len(ls) < 2:
        return pan
    W_, H_ = pan.size
    vals = [float(x.get("valor", 0)) for x in ls]
    top, bot = 390, H_ - 175                          # arriba: sitio para el sello y el número de la gorda
    escala = (bot - top) / (max(vals) or 1)
    ancho = 300
    centros = [W_ * 0.28, W_ * 0.72]
    d.line((40, bot, W_ - 40, bot), fill=(120, 128, 150, 255), width=4)
    fv, fe = fuente("Inter-Black.ttf", 120), fuente("Inter-Black.ttf", 50)
    for k, (lado, v, cx) in enumerate(zip(ls, vals, centros)):
        tc = e["tiempos"][k]
        if t < tc:
            continue
        dest = bool(lado.get("destaca"))
        fr_ = _back((t - tc) / 0.7) if dest else ease(min(1.0, (t - tc) / 0.5))
        alto = max(6, v * escala * fr_)
        ya = bot - alto
        if BRILLOS_GRAFICAS and dest:                 # resplandor rojo detrás de la columna gorda (apagado: sin brillos)
            glow = Image.new("RGBA", pan.size, (0, 0, 0, 0))
            ImageDraw.Draw(glow).rounded_rectangle((cx - ancho / 2 - 26, ya - 26, cx + ancho / 2 + 26, bot), 30,
                                                   fill=(255, 40, 40, 150))
            pan.alpha_composite(glow.filter(ImageFilter.GaussianBlur(24)))
            d = ImageDraw.Draw(pan)
        color = ROJO if dest else (95, 108, 140)
        d.rounded_rectangle((cx - ancho / 2, ya, cx + ancho / 2, bot), 18, fill=color + (255,))
        otro = [x for j, x in enumerate(vals) if j != k]
        if dest and e.get("exceso") and otro and ya < bot - otro[0] * escala:
            # 7-dic-2026 (el usuario: «que se aprecie bien la anomalía», con columnas proporcionales): la parte que
            # iguala a la otra columna, apagada; lo que sobra, en rojo vivo con su «+4,7» y una raya a la altura de la otra
            yb_ = bot - otro[0] * escala
            d.rounded_rectangle((cx - ancho / 2, yb_, cx + ancho / 2, bot), 18, fill=(85, 40, 52, 255))
            for xx in range(int(centros[0] - ancho / 2), int(cx + ancho / 2), 34):
                d.line((xx, yb_, xx + 18, yb_), fill=(255, 255, 255, 235), width=6)
            if fr_ >= 0.95 and yb_ - ya > 70:
                dif = v - otro[0]
                ex = f"+{dif:.0f}" if abs(dif - round(dif)) < 1e-6 else f"+{dif:.1f}".replace(".", ",")
                d.text((cx, (ya + yb_) / 2), ex, font=fuente("Inter-Black.ttf", min(76, int((yb_ - ya) * 0.6))),
                       fill=(255, 255, 255, 255), anchor="mm")
        if dest:
            d.rounded_rectangle((cx - ancho / 2, ya, cx + ancho / 2, bot), 18, outline=AMARILLO + (255,), width=8)
        n = v * min(1.0, fr_)
        dec = 1 if abs(v - round(v)) > 1e-6 else 0
        # 11-dic-2026: miles con punto, como en el guion («3.000», no «3000»)
        txt = f"{n:,.{dec}f}".replace(",", " ").replace(".", ",").replace(" ", ".")
        d.text((cx, ya - 16), txt, font=fv, fill=(AMARILLO if dest else (255, 255, 255)) + (255,),
               anchor="ms")
        et = str(lado.get("etiqueta", "")).upper()
        fe_, tam = fe, 50
        while fe_.getlength(et) > W_ / 2 - 30 and tam > 28:
            tam -= 2
            fe_ = fuente("Inter-Black.ttf", tam)
        d.text((cx, bot + 70), et, font=fe_, fill=(AMARILLO if dest else (230, 232, 240)) + (255,), anchor="ms")
    k_d = next((k for k, x in enumerate(ls) if x.get("destaca")), None)
    if k_d is not None:
        tl = e["tiempos"][k_d] + 0.55                 # cuando aterriza: fogonazo y sello
        if tl <= t < tl + 0.3:
            fl = Image.new("RGBA", pan.size, (255, 255, 255, int(170 * (1 - (t - tl) / 0.3))))
            fl.putalpha(Image.composite(fl.getchannel("A"), Image.new("L", pan.size, 0), pan.getchannel("A")))
            pan.alpha_composite(fl)
        if e.get("remate") and t >= tl + 0.1:
            fr_ = min(1.0, (t - tl - 0.1) / 0.18)
            if "_sello_d" not in e:
                txt = e["remate"].upper()
                tam_ = 120                               # 22-dic-2026: un remate largo encoge para caber en el panel
                while tam_ > 44 and fuente("Inter-Black.ttf", tam_).getlength(txt) + 70 > pan.width * 0.82:
                    tam_ -= 4
                f = fuente("Inter-Black.ttf", tam_)
                w, h = int(f.getlength(txt)) + 70, int(tam_ * 1.42)
                im = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0))
                di = ImageDraw.Draw(im)
                di.rounded_rectangle((12, 12, w + 12, h + 12), 22, fill=AMARILLO + (255,), outline=(20, 20, 20, 255),
                                     width=8)
                di.text((12 + w / 2, 12 + h / 2), txt, font=f, fill=(20, 20, 20, 255), anchor="mm")
                e["_sello_d"] = im.rotate(-9 if tam_ >= 100 else -5, resample=Image.BICUBIC, expand=True)
            se = e["_sello_d"]
            sc = 2.0 - ease(fr_)
            im2 = se.resize((max(1, int(se.width * sc)), max(1, int(se.height * sc))), Image.LANCZOS)
            if fr_ < 1:
                im2.putalpha(im2.getchannel("A").point(lambda v_, f_=fr_: int(v_ * f_)))
            largo_r = se.width > pan.width * 0.5        # el largo, centrado y sobre las columnas (no tapa las cifras)
            cx_r = pan.width / 2 if largo_r else centros[0]
            cy_r = pan.height * 0.6 if largo_r else 225
            pan.alpha_composite(im2, (int(cx_r - im2.width / 2), int(cy_r - im2.height / 2)))
    return pan


SFX_REALES = not os.environ.get("EH_SFX_SINTETICOS")  # 12-dic-2026: sonidos reales de canal/sfx (sfx-kit, CC0), por defecto
EMOJIS = bool(os.environ.get("EH_EMOJIS"))            # 12-dic-2026 (prueba): emojis animados de Noto (CC BY 4.0)
EMOJI_DIR = Path(__file__).resolve().parent / "cache" / "emoji"


def _emoji_cuadros(codigo):
    """Los fotogramas (RGBA) y su duración en segundos del emoji animado de Noto (fonts.gstatic.com, CC BY 4.0)."""
    from PIL import ImageSequence
    EMOJI_DIR.mkdir(parents=True, exist_ok=True)
    f = EMOJI_DIR / f"{codigo}.webp"
    if not f.exists():
        import urllib.request
        urllib.request.urlretrieve(f"https://fonts.gstatic.com/s/e/notoemoji/latest/{codigo}/512.webp", f)
    im = Image.open(f)
    cuadros, durs = [], []
    for q in ImageSequence.Iterator(im):
        cuadros.append(q.convert("RGBA").copy())
        durs.append(max(0.02, (q.info.get("duration") or 40) / 1000))
    return cuadros, durs


def _emojis(lista, tr):
    """12-dic-2026 (el usuario: «un paso más allá»): "emojis": [{"cuando": "al amor", "emoji": "1f60d", "dur": 1.6,
    "x": 0.82, "y": 0.33, "tam": 260}] -> [(t0, t1, cuadros, durs, x, y, tam)]: el emoji animado sale al decirse."""
    pal = _palabras_p(tr)
    out = []
    for c in lista:
        h = _busca(pal, c.get("cuando", ""))
        if h is None:
            print(f"AVISO emoji: no encuentro «{c.get('cuando')}»; no sale")
            continue
        cuadros, durs = _emoji_cuadros(c["emoji"])
        t0 = pal[h[0]][1] - 0.05
        out.append((t0, t0 + float(c.get("dur", 1.6)), cuadros, durs, float(c.get("x", 0.82)), float(c.get("y", 0.33)),
                    int(c.get("tam", 260))))
    return out


def _sfx_reales(ef, escenas, golpes):
    """12-dic-2026: cambia los efectos sintéticos por sonidos reales (canal/sfx): golpe de impacto, soplo, «pop», sello,
    contador con su aterrizaje, rotulador para el tachado, campanilla para el corazón y tambor para el último golpe."""
    tach = {round(g0, 3) for g0, _, im in golpes if im.info.get("tachado")}
    late = {round(g0, 3) for g0, _, im in golpes if im.info.get("late")}
    ultimo = round(max((g0 for g0, _, _ in golpes), default=-1), 3)
    cifras = [e for e in escenas if e["tipo"] == "cifra" and re.search(r"\d", str(e.get("cifra", "")))]
    out = []
    for te, tipo in ef:
        k = round(te, 3)
        if tipo == "clic":
            continue
        # el golpe cae con muelle y llega a su sitio a los 0,1 s: el impacto suena ahí; la raya del tachado, a los 0,2 s
        if tipo == "golpe" and k in tach:
            out += [(te + 0.1, "sfx:impact-heavy-hard:0.45"), (te + 0.2, "sfx:writing-marker-draw:0.5")]
        elif tipo == "golpe" and k in late:
            out += [(te + 0.1, "sfx:impact-heavy-hard:0.45"), (te + 0.2, "sfx:tone-ding-high:0.35")]
        elif tipo == "golpe" and k == ultimo:
            out.append((te + 0.1, "sfx:cinematic-drum-big:0.55"))
        elif tipo == "golpe":
            out.append((te + 0.1, "sfx:impact-heavy-hard:0.55"))
        elif tipo == "entrada":
            out.append((te - 0.1, "sfx:whoosh-fast-soft:0.4"))
        elif tipo == "pop":
            out.append((te, "sfx:pop-medium-in:0.45"))
        elif tipo == "sello":
            out.append((te, "sfx:impact-medium-hard:0.6"))
        elif tipo == "emoji":
            out.append((te - 0.3, "sfx:pop-large-in:0.4"))
        else:
            out.append((te, tipo))
    for e in cifras:                                  # el contador: tic-tic real y el número que aterriza
        out += [(e["t0"], "sfx:data-countup-medium:0.45"), (e["t0"] + CUENTA, "sfx:data-number-land:0.6")]
    return out


CUENTA = 0.9                                          # 12-dic-2026: lo que tarda en contar una cifra (antes 0,55 s)


def _numero_cifra(c, frac):
    """El número (cuenta desde 0 si es entero) y su unidad, centrados."""
    txt = str(c.get("cifra", ""))
    # 12-dic-2026 (el usuario: contadores animados): cuenta también con prefijo, sufijo y punto de miles
    # («+100.000 €», «PÁGINA 47»), con el mismo formato que el número final
    m_ = re.match(r"^(\D*?)(\d{1,3}(?:\.\d{3})+|\d+)(\D*)$", txt)
    if m_ and frac < 1:
        fin_ = int(m_.group(2).replace(".", ""))
        v_ = round(fin_ * ease(frac))
        v_txt = f"{v_:,}".replace(",", ".") if "." in m_.group(2) else str(v_)
        txt = m_.group(1) + v_txt + m_.group(3)
    fn, fu = fuente("Inter-Black.ttf", 330), fuente("Inter-Black.ttf", 130)
    unidad = c.get("unidad", "")
    wn, wu = fn.getlength(str(c.get("cifra", ""))), (fu.getlength(unidad) + 30 if unidad else 0)
    im = Image.new("RGBA", (int(wn + wu) + 20, 360), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if _negativa(c):                                   # 23-dic-2026: en rojo y con borde oscuro sobre la gráfica
        d.text((wn, 300), txt, font=fn, fill=ROJO_BOLSA + (255,), anchor="rs", stroke_width=10,
               stroke_fill=(10, 14, 28, 255))
    else:
        d.text((wn, 300), txt, font=fn, fill=AMARILLO + (255,), anchor="rs")
    if unidad:
        d.text((wn + 30, 300), unidad, font=fu, fill=(255, 255, 255, 255), anchor="ls")
    return im


def _hoja_documento(c):
    """Hoja de papel con el texto literal; devuelve (imagen base, [(x0, y0, x1, y1) de cada palabra])."""
    W_ = 920
    ft, fa, fb, ff = _serif(40, True), _serif(36, True), _serif(44), fuente("Inter-SemiBold.ttf", 28)
    palabras = (c.get("texto") or "").split()
    x0, ancho, alto_l = 60, W_ - 120, 64
    cajas, x, y = [], x0, 210
    esp = fb.getlength(" ")
    for w in palabras:
        lw = fb.getlength(w)
        if x + lw > x0 + ancho and x > x0:
            x, y = x0, y + alto_l
        cajas.append((x, y, x + lw, y + 50))
        x += lw + esp
    H_ = y + alto_l + 110
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), 14, fill=(248, 244, 232, 255))
    d.rectangle((0, 0, W_, 16), fill=ROJO + (255,))
    d.text((W_ / 2, 78), (c.get("titulo") or "").upper(), font=ft, fill=(30, 30, 40, 255), anchor="mm")
    d.text((W_ / 2, 134), c.get("articulo", ""), font=fa, fill=ROJO + (255,), anchor="mm")
    d.line((x0, 178, W_ - x0, 178), fill=(150, 140, 120, 255), width=2)
    if c.get("fuente"):
        d.text((W_ / 2, H_ - 50), c["fuente"], font=ff, fill=(120, 112, 95, 255), anchor="mm")
    return im, cajas, palabras, fb


_MEDIOS = None


def es_medio(quien):
    """30-nov-2026: ¿quien dice la cita es un medio (AS, Sport, Marca, El País…)? Los de los dos canales."""
    global _MEDIOS
    if _MEDIOS is None:
        noms = {"Marca", "AS", "Diario AS", "Sport", "Mundo Deportivo", "Relevo", "Defensa Central", "El Desmarque",
                "Estadio Deportivo", "Culemanía", "Libertad Digital", "esRadio", "Cadena SER", "la SER", "SER", "COPE",
                "Onda Cero", "RTVE", "TVE", "El País", "El Mundo", "ABC", "elDiario.es", "La Vanguardia", "Europa Press",
                "20minutos", "El Confidencial", "La Razón", "Público", "EFE", "El Español", "OKDiario", "El Periódico",
                "Fútbolgate", "The Athletic", "L'Équipe", "Gazzetta dello Sport", "Mediaset", "Telemadrid",
                "El Nacional", "El Triangle", "DAZN", "Movistar Plus+", "Sports Illustrated", "El Folio", "Jugones", "Radio MARCA",
                "La Galerna", "Crónica Global"}   # 2-dic-2026
        try:
            import importlib.util
            sp = importlib.util.spec_from_file_location("fuentes_futbol", RAIZ / "futbol" / "fuentes.py")
            ff = importlib.util.module_from_spec(sp); sp.loader.exec_module(ff)
            noms |= {re.split(r" · | \(", k)[0].strip() for k in list(ff.MEDIOS) + list(ff.X.get("Medios", {}))}
        except Exception:
            pass
        _MEDIOS = {_n(x) for x in noms if x}
    return _n(quien or "") in _MEDIOS


def _hoja_periodico(medio, texto):
    """30-nov-2026 (el usuario: «un trozo de papel imitando un periódico con su texto y su cita»; y luego: «que las citas
    sean atractivas visualmente»): recorte de periódico con cabecera en banda oscura (el NOMBRE del medio en letra, nunca
    su logo), etiqueta «LO PUBLICA», comilla grande de adorno y la cita en grande, subrayada con rotulador mientras suena.
    Mismas cajas que el documento para el subrayado."""
    W_ = 960
    palabras = texto.split()
    n = len(palabras)
    tam = 70 if n <= 6 else 62 if n <= 12 else 54 if n <= 20 else 48
    fb = _serif(tam, True)
    x0, ancho = 150, W_ - 200
    alto_l = int(tam * 1.42)
    cajas, x, y = [], x0, 250
    esp = fb.getlength(" ")
    for w in palabras:
        lw = fb.getlength(w)
        if x + lw > x0 + ancho and x > x0:
            x, y = x0, y + alto_l
        cajas.append((x, y, x + lw, y + int(tam * 1.12)))
        x += lw + esp
    H_ = y + alto_l + 60
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    papel = np.full((H_, W_, 3), (244, 240, 228), dtype=np.int16)
    rng = np.random.default_rng(7)
    papel += rng.integers(-7, 8, size=(H_, W_, 1), dtype=np.int16)          # grano de papel
    papel += (np.linspace(0, -14, H_)[:, None, None]).astype(np.int16)       # algo más oscuro abajo
    im.paste(Image.fromarray(np.clip(papel, 0, 255).astype(np.uint8), "RGB"), (0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_, 150), fill=(22, 22, 28, 255))                    # cabecera
    fc, tc = _serif(96, True), 96
    while fc.getlength(medio) > W_ - 300 and tc > 52:
        tc -= 4
        fc = _serif(tc, True)
    d.text((W_ / 2, 78), medio, font=fc, fill=(255, 255, 255, 255), anchor="mm")
    d.rectangle((0, 150, W_, 162), fill=ROJO + (255,))
    fe = fuente("Inter-Black.ttf", 30)
    eti = "LO PUBLICA"
    we = int(fe.getlength(eti)) + 36
    d.rounded_rectangle((26, 176, 26 + we, 222), 8, fill=AMARILLO + (255,))
    d.text((26 + we / 2, 199), eti, font=fe, fill=(20, 20, 24, 255), anchor="mm")
    d.text((26, 222), "“", font=_serif(190, True), fill=ROJO + (235,), anchor="la")   # comilla de adorno, a la izquierda
    for k in range(0, W_, 8):                          # borde de recorte, dentado abajo
        d.polygon([(k, H_), (k + 4, H_ - 7), (k + 8, H_)], fill=(0, 0, 0, 0))
    return im, cajas, palabras, fb


def periodicos(tr):
    """30-nov-2026: escenas «periodico» para las citas de un MEDIO (sin figura: la lee el presentador). El recorte ocupa
    el sitio del presentador y la cita se subraya palabra a palabra mientras suena, como el documento."""
    out = []
    for g in tr:
        if g["tipo"] != "P" or not g.get("sin_imagen") or not es_medio(g["sin_imagen"]) or not g.get("pal"):
            continue
        texto = (g.get("cita") or re.sub(r"^«|»$", "", g["di"].strip())).strip()
        texto = f"«{texto.strip('«»')}»"
        e = {"tipo": "periodico", "medio": g["sin_imagen"], "t0": max(0.0, g["t0"] - 0.35), "t1": g["t1"] + 0.35}
        e["hoja"], e["cajas"], e["palabras"], e["fb"] = _hoja_periodico(g["sin_imagen"], texto)
        dichas, tiempos, j = [(re.sub(r"[^\w]", "", _n(w)), a) for w, a, _ in g["pal"]], [], 0
        for w in e["palabras"]:
            wn = re.sub(r"[^\w]", "", _n(w))
            hit = next((x for x in range(j, min(j + 4, len(dichas))) if wn and dichas[x][0] == wn), None)
            if hit is not None:
                tiempos.append(dichas[hit][1]); j = hit + 1
            else:
                tiempos.append((tiempos[-1] if tiempos else g["t0"]) + 0.2)
        e["tiempos"] = tiempos
        out.append(e)
    return out


def _junta_escenas(escenas):
    escenas.sort(key=lambda e: e["t0"])
    for k in range(1, len(escenas)):                  # nunca dos a la vez
        # 7-dic-2026 (el usuario: «imágenes que no van con fluidez»): el hueco de 0,05 s entre dos escenas, o uno corto
        # de menos de 0,6 s, dejaba ver al presentador un fotograma o dos (parpadeo); la escena dura hasta la siguiente
        if escenas[k]["t0"] - escenas[k - 1]["t1"] < 0.6:
            escenas[k - 1]["t1"] = escenas[k]["t0"]
    return escenas


HUECO_MIN = 1.0   # 20-dic-2026: menos de esto de presentador entre dos cosas es un parpadeo


def _sin_huecos_cortos(escenas, tr):
    """20-dic-2026 (el usuario: «hay imágenes que no son fluidas»; se veía al presentador 0,6 s entre una escena y una cita
    y 0,3 s entre una cita y la entrada de alguien al nombrarle). Si entre dos cosas que tapan al presentador (una escena
    o una cita con su personaje) queda menos de HUECO_MIN de presentador, no sale: la escena anterior se alarga hasta la
    siguiente, o la escena siguiente empieza al acabar la cita. Los dos canales, Short y largo."""
    tapan = [(e["t0"], e["t1"], e) for e in escenas] + [(g["t0"], g["t1"], None) for g in tr if g.get("tipo") == "Q"]
    tapan.sort(key=lambda x: x[0])
    for (a0, a1, ea), (b0, b1, eb) in zip(tapan, tapan[1:]):
        hueco = b0 - a1
        if 0 < hueco < HUECO_MIN:
            if ea is not None:
                ea["t1"] = b0
            elif eb is not None:
                eb["t0"] = a1
    return escenas


def _escenas(lista, tr):
    """Prepara las escenas de dato: [{tipo, t0, t1, ...}] con sus imágenes y, en el documento, los tiempos de cada
    palabra leída (para el subrayado)."""
    pal = _palabras_p(tr)
    out = []
    for c in lista:
        a = _busca(pal, c.get("desde", ""))
        if a is None:
            print(f"AVISO escena {c.get('tipo')}: no encuentro «{c.get('desde')}» en la voz; no sale")
            continue
        b = _busca(pal, c.get("hasta", ""), a[0]) if c.get("hasta") else None
        t0 = pal[a[0]][1] - 0.35
        t1 = (pal[b[1]][2] if b else pal[a[1]][2] + 2.5) + 0.35
        if c.get("fin_extra") is not None and c.get("tipo") in ("ficha", "mapa", "logro", "cuenta", "camino", "verifica", "reloj", "jarra", "gato", "papel"):    # 17-dic-2026: cuánto se queda
            t1 = (pal[b[1]][2] if b else pal[a[1]][2]) + float(c["fin_extra"])          # tras «hasta» (0,35 por defecto)
        e = dict(c, t0=max(0.0, t0), t1=t1)
        if c.get("tipo") in ("ficha", "mapa", "logro", "cuenta", "camino", "verifica", "reloj", "jarra", "gato", "papel"):           # 17-dic-2026: escena_objeto.py
            import escena_objeto as EO
            e.update(EO.prepara(c, pal, _busca, TONO_FIG))
        elif c.get("tipo") == "cifra":
            e["panel"] = _panel_cifra(c)
        elif c.get("tipo") == "barras":
            e["panel"] = _panel_barras(c)
        elif c.get("tipo") in ("columnas", "lista", "duelo"):
            if c["tipo"] == "columnas" and any(x.get("escudo") for x in c.get("columnas") or []):
                e["panel"] = _panel_columnas(c, alto=ALTO_COLUMNAS)    # 12-dic-2026: sitio para los escudos
            else:
                e["panel"] = {"columnas": _panel_columnas, "lista": _panel_lista, "duelo": _panel_duelo}[c["tipo"]](c)
            tiempos, j = [], a[0]
            for col in (c.get("columnas") or c.get("items") or c.get("lados") or []):
                h = _busca(pal, col.get("cuando", ""), j) if col.get("cuando") else None
                if h is None:
                    print(f"AVISO columnas: no encuentro «{col.get('cuando')}»; la columna sale tras la anterior")
                    tiempos.append((tiempos[-1] + 0.8) if tiempos else pal[a[0]][1])
                else:
                    tiempos.append(pal[h[0]][1])
                    j = h[1] + 1
            e["tiempos"] = tiempos
            if tiempos:                                # 27-dic-2026: el cuadro nunca se ve vacío: entra con su 1.er dato
                e["t0"] = max(e["t0"], min(tiempos[0] - 0.6, e["t1"] - 1.5))
        elif c.get("tipo") == "titular":
            # 22-dic-2026 (mejora visual 3): el TITULAR del medio en su recorte de periódico, subrayado mientras se habla
            e["tipo"], e["medio"] = "periodico", c["medio"]
            e["hoja"], e["cajas"], e["palabras"], e["fb"] = _hoja_periodico(c["medio"], c["texto"])
            n_ = max(1, len(e["palabras"]))
            e["tiempos"] = [e["t0"] + 0.5 + k * max(0.12, (e["t1"] - e["t0"] - 1.2) / n_) for k in range(n_)]
        elif c.get("tipo") == "documento":
            e["hoja"], e["cajas"], e["palabras"], e["fb"] = _hoja_documento(c)
            l0 = _busca(pal, c["lee"], a[0]) if c.get("lee") else a
            k0 = l0[0] if l0 else a[0]
            k1 = b[1] if b else k0 + len(e["palabras"]) - 1
            # cada palabra de la hoja con la que suena (Whisper puede escribir «exdirector» por «ex Director»): se busca
            # unas pocas palabras más allá; si no aparece, va un poco después de la anterior
            dichas, tiempos, j = pal[k0:k1 + 1], [], 0
            for w in e["palabras"]:
                wn = re.sub(r"[^\w]", "", _n(w))
                hit = next((x for x in range(j, min(j + 4, len(dichas))) if wn and dichas[x][0] == wn), None)
                if hit is not None:
                    tiempos.append(dichas[hit][1])
                    j = hit + 1
                elif not wn:                              # «(…)»: no se lee, no se subraya
                    tiempos.append(float("inf"))
                else:
                    tiempos.append((tiempos[-1] if tiempos and tiempos[-1] != float("inf") else dichas[0][1]) + 0.2)
            e["tiempos"] = tiempos
        out.append(e)
    out.sort(key=lambda e: e["t0"])
    for k in range(1, len(out)):                      # nunca dos a la vez
        if out[k]["t0"] < out[k - 1]["t1"]:
            out[k - 1]["t1"] = out[k]["t0"] - 0.05
    return out


def escenas_validas(lista, fecha, avisa=True):
    """Veracidad de las escenas de dato (NORMAS §2 y §6): la cifra tiene que estar en el material del día (artículos,
    redes.md, noticias.json, dossieres) y el documento, LITERAL. Lo que no se comprueba no sale (y se avisa). Como mucho
    3 escenas por pieza."""
    import prechequeo as P
    dia = RAIZ / "dia" / fecha
    base = P._fuentes(fecha) + " " + P._n(" ".join(f.read_text(encoding="utf-8", errors="ignore")
                                                    for f in (dia / "dossier").glob("*.md")))
    buenas, fuera, objetos = [], [], []
    for c in lista or []:
        if isinstance(c, dict) and isinstance(c.get("sello"), str):   # 22-dic-2026: «sello» escrito como texto suelto
            c["sello"] = {"texto": c["sello"]}
        # 17-dic-2026 (prueba «animaciones con la noticia»): ficha con icono o mapa, en escena_objeto.py; no cuentan en
        # el tope de 3 escenas de dato, pero la cifra del radio del mapa tiene que estar en las fuentes
        if isinstance(c, dict) and c.get("tipo") in ("ficha", "mapa", "logro", "cuenta", "camino", "verifica", "reloj", "jarra", "gato", "papel") and c.get("desde"):
            import escena_objeto as EO
            textos = " ".join(str(c.get(k, "")) for k in ("radio", "rotulo", "texto", "cifra", "detalle", "minutos")) + " " + \
                " ".join(f"{x.get('ano', '')} {x.get('texto', '')} {x.get('detalle', '')}" for x in c.get("paradas") or []) + " " + \
                " ".join(str((c.get("objetivo") or {}).get(k, "")) for k in ("cifra", "texto")) + " " + \
                " ".join(f"{x.get('cifra', '')} {x.get('texto', '')}" for x in c.get("pasos") or []) + " " + \
                str((c.get("sello") if isinstance(c.get("sello"), dict) else {"texto": c.get("sello") or ""}).get("texto", ""))
            malos = [x for x in re.findall(r"\d+(?:[.,]\d+)?", textos) if f" {P._n(x)} " not in f" {base} "]
            faltan = [c.get("icono")] if c["tipo"] == "ficha" and not (EO.ICONOS / f"{c.get('icono')}.svg").exists() else []
            if malos or faltan:
                fuera.append(f"{c['tipo']} «{c.get('desde')}»: {'cifra sin fuente ' + ', '.join(malos) if malos else ''}"
                             f"{'sin icono ' + ', '.join(map(str, faltan)) if faltan else ''}")
            else:
                objetos.append(c)
            continue
        if isinstance(c, dict) and c.get("tipo") == "titular" and c.get("desde"):   # 22-dic-2026 (mejora visual 3)
            if not c.get("medio") or len(P._n(c.get("texto", "")).split()) < 3 or P._n(c.get("texto", "")) not in base:
                fuera.append(f"titular «{str(c.get('texto', ''))[:60]}»: no está literal en las fuentes o falta el medio")
                continue
            buenas.append(c)
            continue
        if not isinstance(c, dict) or c.get("tipo") not in ("cifra", "documento", "barras", "columnas", "lista", "duelo") or not c.get("desde"):
            fuera.append(f"{c}: formato")
            continue
        if c["tipo"] == "lista":                      # las cifras de cada renglón, en las fuentes
            nums = [x for it in c.get("items") or [] for x in re.findall(r"\d+(?:[.,]\d+)?", str(it.get("texto", "")))]
            malos = [x for x in nums if f" {P._n(x)} " not in f" {base} "]
            if len(c.get("items") or []) < 2 or malos:
                fuera.append(f"lista «{c.get('rotulo')}»: cifras que no están en las fuentes ({', '.join(malos)})")
                continue
            buenas.append(c)
            continue
        if c["tipo"] in ("barras", "columnas", "duelo"):   # cada valor, en las fuentes (sin signo ni separadores)
            # (el 0 se quedaba en «» al quitarle los ceros de la derecha: solo se quitan tras la coma decimal)
            vals = [(f"{abs(b.get('valor', 0)):g}").replace(".", ",")
                    for b in (c.get("barras") or c.get("columnas") or c.get("lados") or [])]
            # 13-dic-2026: cantidades grandes escritas con punto de miles en las fuentes («300.000 €»)
            miles = lambda x: f"{int(float(x.replace(',', '.'))):,}".replace(",", ".") if re.fullmatch(r"\d{4,}", x) else x
            malos = [x for x in vals if f" {P._n(x)} " not in f" {base} " and f" {P._n(x.replace(',', '.'))} " not in f" {base} "
                     and f" {P._n(miles(x))} " not in f" {base} "]
            if len(vals) < 2 or malos:
                fuera.append(f"barras «{c.get('rotulo')}»: valores que no están en las fuentes ({', '.join(malos)})")
                continue
            buenas.append(c)
            continue
        if c["tipo"] == "cifra":
            nums = [P._n(c.get("cifra", ""))] + re.findall(r"\d+(?:[.,]\d+)?", c.get("detalle", ""))
            malos = [x for x in nums if x and f" {P._n(x)} " not in f" {base} "]
            if not P._n(c.get("cifra", "")) or malos:
                fuera.append(f"cifra «{c.get('cifra')} {c.get('unidad', '')}»: no está en las fuentes ({', '.join(malos)})")
                continue
        else:
            txt = re.sub(r"\(?(…|\.\.\.)\)?", " ", c.get("texto", ""))
            # 5-dic-2026 (el usuario: «hay más texto del que lee, quita el texto que no lee»): el documento puede ser solo
            # lo que lee la voz (2+ palabras), si está literal en las fuentes
            if len(P._n(txt).split()) < 2 or P._n(txt) not in base:
                fuera.append(f"documento «{txt[:60]}…»: no está literal en las fuentes")
                continue
        buenas.append(c)
    if len(buenas) > 3:
        fuera += [f"escena de más: {c.get('tipo')} «{c.get('desde')}»" for c in buenas[3:]]
        buenas = buenas[:3]
    if fuera and avisa:
        print("AVISO escenas de dato quitadas:", "; ".join(fuera))
    return buenas + objetos[:6]                       # 18-dic-2026: el verificador va en 5 tarjetas seguidas


# 30-nov-2026 (el usuario: «los Shorts también los subo a TikTok: el primer fotograma tiene que tener impacto; y cuando
# habla de los jugadores, aunque no hablen ellos, que salga su imagen, como cuando habla de Aubameyang o Lamine»).
NOMBRES_COMUNES = {"jose", "juan", "carlos", "antonio", "pedro", "luis", "javier", "francisco", "manuel", "jesus", "david",
                   "daniel", "alejandro", "miguel", "angel", "pablo", "maria", "ana", "isabel", "alberto", "jorge", "sergio",
                   "fernando", "rafael", "joan", "josep", "jordi", "marc", "kylian", "fran", "toni", "alfredo", "cesar",
                   "jota", "ivan", "victor", "raul", "oscar", "adrian", "diego", "andres", "ignacio", "santiago"}
APELLIDOS_COMUNES = APELLIDOS_AMBIGUOS | {"hernandez", "sanchez", "gomez", "diaz", "ruiz", "alvarez", "jimenez", "moreno",
                                          "romero", "torres", "navarro", "dominguez", "vazquez", "ramos", "gil", "serrano",
                                          "blanco", "suarez", "molina", "castro", "ortiz", "rubio", "marin", "sanz", "iglesias"}
# 14-dic-2026 (el usuario: «hay unas imágenes de personajes que salen y se van muy rápido»): la mención dura al menos
# 2,5 s y hasta 4,5 s (antes 1,5-3,2: Moncayola y Bellingham salían menos de 2 s)
MENCION_MIN, MENCION_MAX, MENCION_REPITE = 2.5, 4.5, 6.0


PALABRAS_COMUNES = {"partido", "gobierno", "junta", "fiscalia", "consejo", "tribunal", "club", "liga", "federacion",
                    "ministerio", "comite", "audiencia", "policia", "guardia", "ayuntamiento", "congreso", "senado",
                    "union", "grupo", "equipo", "seleccion", "real", "fuentes", "sede", "presidente", "portavoz"}


def _indice_menciones():
    """[(claves, ruta, nombre)]: cómo se nombra en la voz a cada persona con figura. Nombre y apellido siempre; el apellido
    solo si no es común; el nombre de pila solo si es raro («Lamine», «Fermín», «Yeremay»)."""
    _, _, pols = catalogo()
    out, vistos = [], set()
    for rutas in pols.values():
        for r in rutas:
            toks = _NOMBRE.get(r) or _nombre_archivo(Path(r))
            if not toks or r in vistos or "_grupo" in Path(str(r)).stem or "Instituciones" in Path(str(r)).parts:
                continue
            vistos.add(r)
            nombre = re.sub(r"(?<=[a-záéíóúñü])(?=[A-ZÁÉÍÓÚÑ])", " ", re.sub(r"-\d+$", "", Path(r).stem.split("_")[0]))
            claves = [tuple(toks)] if len(toks) >= 2 else []
            if toks[-1] not in APELLIDOS_COMUNES and len(toks[-1]) >= 4:
                claves.append((toks[-1],))
            # 19-dic-2026: «Partido Popular», «Fiscalía General»… no son nombres de pila: con «partido» como clave, cada
            # vez que la voz decía «partido» salía la figura del PP (y con la biblioteca común, también en Grada 47)
            if len(toks) >= 2 and toks[0] not in NOMBRES_COMUNES and len(toks[0]) >= 4 and toks[0] not in PALABRAS_COMUNES:
                claves.append((toks[0],))
            if len(toks) >= 3:
                claves.append(tuple(toks[-2:]))
            out.append((claves, r, nombre))
    return out


def _rotulo_nombre(nombre):
    f = fuente("Inter-Black.ttf", 54)
    txt = nombre.upper()
    w = int(f.getlength(txt)) + 64
    im = Image.new("RGBA", (w, 96), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 95), 20, fill=ROJO + (245,))
    d.text((w / 2, 48), txt, font=f, fill=(255, 255, 255, 255), anchor="mm")
    return im


def _fin_oculto(tr, i):
    """Fin del hueco sin presentador de un tramo «sin_presentador»: hasta que empieza el tramo siguiente (16-dic-2026,
    Short de Gerard López: entre dos jugadas a pantalla completa el presentador asomaba medio segundo en la pausa)."""
    sig = next((g["t0"] for g in tr[i + 1:] if g.get("t0") is not None), None)
    return max(tr[i]["t1"], sig - 0.02) if sig is not None else tr[i]["t1"]


def menciones(tr, escenas, alto, escala):
    """Escenas «mencion»: al nombrar a alguien con figura, sale él en el sitio del presentador (con su nombre abajo) hasta
    que acaba la frase. Solo en la narración del presentador; nunca encima de otra escena ni de la cita de esa persona;
    la misma persona, como mucho cada 6 s."""
    indice = _indice_menciones()
    ocupado = [(e["t0"], e["t1"]) for e in escenas]
    ultima, out = {}, []
    for k, g in enumerate(tr):
        # 16-dic-2026 (Short de Gerard López): en un tramo «sin_presentador» el fondo es la escena (la jugada recreada):
        # la figura del nombrado la tapaba
        if g["tipo"] != "P" or g.get("cierre") or g.get("sin_imagen") or g.get("sin_presentador") or not g.get("pal"):
            continue
        pal = g["pal"]
        nw = [re.sub(r"[^\w]", "", _n(w)) for w, _, _ in pal]
        i = 0
        while i < len(pal):
            hit = None                                 # la coincidencia más larga («Soto Grado» no es «Fran Soto»)
            if pal[i][0][:1].isupper():                # un nombre propio va en mayúscula («grado» no es Soto Grado)
                for claves, ruta, nombre in indice:
                    for c in claves:
                        if tuple(nw[i:i + len(c)]) == c and (hit is None or len(c) > hit[2]):
                            # 27-dic-2026 (fallo real: «Mònica Sales» sacó a Mónica García): una sola palabra no vale si
                            # va pegada a otro nombre propio que no es de esa persona
                            if len(c) == 1:
                                suyos = {_n(x) for x in nombre.split()}
                                sig_ = pal[i + 1][0] if i + 1 < len(pal) and not re.search(r"[.,:;!?»]$", pal[i][0]) else ""
                                ant_ = pal[i - 1][0] if i > 1 and not re.search(r"[.,:;!?»]$", pal[i - 1][0]) \
                                    and not re.search(r"[.:!?]$", pal[i - 2][0]) else ""
                                if any(x[:1].isupper() and re.sub(r"[^\w]", "", _n(x)) not in suyos for x in (sig_, ant_)):
                                    continue
                            hit = (ruta, nombre, len(c))
            if not hit:
                i += 1
                continue
            ruta, nombre, largo = hit
            t0 = pal[i][1] - 0.1
            fin = next((b for (w, a, b) in pal[i:] if re.search(r"[.!?:;]$", w)), pal[-1][2])
            t1 = max(min(fin + 0.15, t0 + MENCION_MAX), min(t0 + MENCION_MIN, g["t1"] + 0.1))
            vecina = any(x.get("quien") == nombre or _n(x.get("quien", "")).endswith(nw[i + largo - 1])
                         for x in tr[max(0, k - 1):k + 2] if x["tipo"] == "Q")
            # junto a un recorte o una cifra (el nombre justo antes o después de la cita): ocupa el hueco que quede,
            # con corte seco; si queda menos de 0,9 s, no sale
            for a, b in sorted(ocupado):
                if a - 0.05 <= t0 <= b + 0.05:
                    t0 = b + 0.05
                if t0 < a < t1:
                    t1 = a - 0.05
            libre = t1 - t0 >= 0.9 and all(t1 <= a or t0 >= b for a, b in ocupado)
            if libre and not vecina and t0 - ultima.get(nombre, -99) >= MENCION_REPITE:
                ruta = _fija_de(nombre) or ruta           # 15-dic-2026: la imagen fijada por el guion («figuras»)
                fig = recorte(Image.open(ruta), alto)
                if escala != 1.0:
                    fig = fig.resize((int(fig.width * escala), int(fig.height * escala)), Image.LANCZOS)
                out.append({"tipo": "mencion", "t0": max(0.0, t0), "t1": t1, "fig": fig, "nombre": nombre,
                            "rotulo": _rotulo_nombre(nombre)})
                ocupado.append((t0, t1))
                ultima[nombre] = t0
            i += largo
    return out


def parejas(lista, tr, alto, escala):
    """12-dic-2026 (el usuario: «más impactante»; Laporta y Tebas «comen juntos»): escena «pareja», dos personas juntas
    en el sitio del presentador, cada una entra por su lado, con un corazón que late entre las dos y su rótulo abajo.
    En el JSON del Short: "parejas": [{"desde": "Tres meses después", "hasta": "y esa misma semana",
    "quienes": ["Joan Laporta", "Javier Tebas"], "rotulo": "LAPORTA Y TEBAS", "corazon": true}]."""
    pal = _palabras_p(tr)
    _, _, pols = catalogo()
    out = []
    for c in lista or []:
        a = _busca(pal, c.get("desde", ""))
        if a is None:
            print(f"AVISO pareja: no encuentro «{c.get('desde')}» en la voz; no sale")
            continue
        b = _busca(pal, c.get("hasta", ""), a[0]) if c.get("hasta") else None
        figs = []
        for q in (c.get("quienes") or [])[:4]:          # 12-dic-2026: también un grupo de 3-4 («Laporta, Rosell y Bartomeu»)
            r = figura_de(q, pols, {})
            if r:
                f = recorte(Image.open(r), int(alto * (0.74 if len(c.get("quienes") or []) <= 2 else 0.66)))
                if escala != 1.0:
                    f = f.resize((int(f.width * escala), int(f.height * escala)), Image.LANCZOS)
                figs.append(f)
        if len(figs) < 2:
            print(f"AVISO pareja: falta la figura de {c.get('quienes')}; no sale")
            continue
        out.append({"tipo": "pareja", "quienes": (c.get("quienes") or [])[:4], "t0": max(0.0, pal[a[0]][1] - 0.1),
                    "t1": (pal[b[1]][2] if b else pal[a[1]][2] + 2.5) + 0.1, "figs": figs,
                    "corazon": _corazon(170) if c.get("corazon", True) else None,
                    "rotulo": _rotulo_nombre(c.get("rotulo") or " Y ".join(c["quienes"][:2])),
                    "tiempos": [pal[h[0]][1] - 0.05 if (h := _busca(pal, q.split()[-1], a[0])) else None
                                for q in (c.get("quienes") or [])[:4]]})
    return out


def _dibuja_pareja(fr, e, t, W, H):
    dt = t - e["t0"]
    n_ = len(e["figs"])
    xs = {2: (0.24, 0.76), 3: (0.2, 0.5, 0.8), 4: (0.14, 0.38, 0.62, 0.86)}[n_]
    for i, fig in enumerate(e["figs"]):
        # 12-dic-2026: en un grupo, cada uno entra cuando se le nombra (desde su lado)
        ti = (e.get("tiempos") or [None] * n_)[i] if n_ > 2 else None
        ti = e["t0"] if ti is None else max(e["t0"], ti)
        if t < ti:
            continue
        k = ease(min(1.0, (t - ti) / 0.28))
        lado = -1 if xs[i] < 0.5 else 1
        cx = int(W * xs[i] + lado * (1 - k) * W * 0.5)
        y = max(H - fig.height + 6, int(H * 0.48))
        sombra = fig.getchannel("A").filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.45))
        capa = Image.new("RGBA", fig.size, (0, 0, 0, 0))
        capa.putalpha(sombra)
        hl = _halo_club(fig, _color_de((e.get("quienes") or ["", ""])[i], e.get("colores") or {}))
        if hl is not None:
            fr.alpha_composite(hl, (cx - fig.width // 2 - HALO_PAD, y - HALO_PAD))
        fr.alpha_composite(capa, (cx - fig.width // 2 + 14, y + 10))
        fr.alpha_composite(fig, (cx - fig.width // 2, y))
    cz = e.get("corazon")
    if cz is not None and dt > 0.3:
        sc = min(1.0, (dt - 0.3) / 0.15) * (1.0 + 0.12 * abs(math.sin(math.pi * 1.8 * (dt - 0.3))))
        c2 = cz.resize((max(1, int(cz.width * sc)), max(1, int(cz.height * sc))), Image.LANCZOS)
        fr.alpha_composite(c2, ((W - c2.width) // 2, int(H * 0.47) - c2.height // 2))
    r = e["rotulo"]
    fr.alpha_composite(r, ((W - r.width) // 2, int(H * (0.765 if ZONAS_SEGURAS else 0.84))))


def gancho(tr, escenas, alto, escala, protagonista, texto, dur=1.4):
    """Primer fotograma con impacto (TikTok usa el primero de portada): el protagonista en grande con el titular en letras
    de golpe, los primeros 1,4 s. Lo que empezaba antes se corre hasta después."""
    if tr and tr[0]["tipo"] == "Q":                   # ya empieza con alguien diciendo su cita (con su figura y su globo):
        return escenas                                # ese es el gancho; otro encima serían dos figuras y el globo tapado
    ruta = None
    if protagonista:
        _, _, pols = catalogo()
        ruta = figura_de(protagonista, pols, {})
    if not ruta:
        for e in escenas:
            if e["tipo"] == "mencion":
                ruta, protagonista = None, e["nombre"]
                fig = e["fig"]
                break
        else:
            return escenas
    else:
        fig = recorte(Image.open(ruta), alto)
        if escala != 1.0:
            fig = fig.resize((int(fig.width * escala), int(fig.height * escala)), Image.LANCZOS)
    g = {"tipo": "gancho", "t0": 0.0, "t1": dur, "fig": fig, "titular": _golpe_img(texto.upper()),
         "rotulo": None if ruta and Path(str(ruta)).parent.name == "Escudos" else _rotulo_nombre(protagonista)}
    # 22-dic-2026: el escudo ya dice qué club es; el rótulo con el nombre le tapaba las letras («FCB»)
    out = []
    for e in escenas:
        if e["t1"] <= dur + 0.3:
            continue
        if e["t0"] < dur:
            e = dict(e, t0=dur)
        out.append(e)
    return [g] + out


def _dibuja_figura_escena(fr, e, t, W, H):
    dt = t - e["t0"]
    fig = e["fig"]
    sc = 1.0 + (0.08 if e["tipo"] == "gancho" else 0.04) * (1 - ease(min(1.0, dt / 0.2)))
    if sc != 1.0:
        fig = fig.resize((int(fig.width * sc), int(fig.height * sc)), Image.LANCZOS)
    # 22-dic-2026: en el largo la mención va a la izquierda (como el presentador): el subtítulo, abajo a la derecha, no la pisa
    cx = int(W * 0.5) if (H > W or e["tipo"] == "gancho") else int(W * 0.2)
    y = max(H - fig.height + 6, int(H * 0.46)) if H > W else H - fig.height + 6   # 22-dic-2026: mismo tamaño en el largo
    sombra = fig.getchannel("A").filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.45))
    capa = Image.new("RGBA", fig.size, (0, 0, 0, 0))
    capa.putalpha(sombra)
    kp = _k_pasado(t, e.get("pasado") or [])
    if kp > 0:                                        # 12-dic-2026: en el pasado, la figura también en blanco y negro
        fig = Image.blend(fig, fig.convert("LA").convert("RGBA"), kp)
    hl = _halo_club(fig, _color_de(e.get("nombre", ""), e.get("colores") or {})) if e["tipo"] == "mencion" and kp < 0.5 else None
    if hl is not None:                                # 12-dic-2026: filo de luz con el color de su club
        fr.alpha_composite(hl, (cx - fig.width // 2 - HALO_PAD, y - HALO_PAD))
    fr.alpha_composite(capa, (cx - fig.width // 2 + 14, y + 10))
    if CINE:
        fig = _con_luz(fig, TONO_FIG)
    fr.alpha_composite(fig, (cx - fig.width // 2, y))
    r = e["rotulo"]
    if r is not None:
        # 22-dic-2026 (mejora visual 4): el rótulo entra deslizándose con una barra del color de su partido o club
        q_ = ease(min(1.0, max(0.0, (dt - 0.12) / 0.3)))
        yr = int(H * (0.765 if ZONAS_SEGURAS else 0.84))
        xr = cx - r.width // 2
        if q_ > 0:
            col = _color_de(e.get("nombre", ""), e.get("colores") or {}) or AMARILLO
            col = col[0] if isinstance(col, tuple) and col and isinstance(col[0], tuple) else col
            col = col if isinstance(col, tuple) and len(col) >= 3 else AMARILLO
            d_ = ImageDraw.Draw(fr)
            wb = int((r.width + 16) * q_)
            d_.rounded_rectangle((xr - 8, yr + r.height - 4, xr - 8 + max(8, wb), yr + r.height + 6), 4, fill=tuple(col[:3]) + (255,))
            rr = r if q_ >= 1 else r.crop((0, 0, max(1, int(r.width * q_)), r.height))
            fr.alpha_composite(rr, (xr, yr))
    if e["tipo"] == "gancho":
        tit = e["titular"]
        fr.alpha_composite(tit, ((W - tit.width) // 2, int(H * 0.36)))


def _dibuja_escena(fr, e, t, W, H):
    if e["tipo"] == "pareja":
        return _dibuja_pareja(fr, e, t, W, H)
    if e["tipo"] in ("mencion", "gancho"):
        return _dibuja_figura_escena(fr, e, t, W, H)
    vertical = H > W
    y0 = int(H * 0.43) + 10 if vertical else 120
    dt = t - e["t0"]
    sc = 1.0 + 0.06 * (1 - ease(min(1.0, dt / 0.18)))   # entra con un leve rebote (corte seco, sin fundido)
    if e["tipo"] == "barras":
        pan = _barras_en(e, min(1.0, dt / 0.9))
    elif e["tipo"] == "columnas":
        pan = _columnas_en(e, t)
        sc = 1.0
        if vertical and pan.height > 950:
            y0 = int(H * 0.40)
        elif vertical and ZONAS_SEGURAS and pan.height > 850:
            y0 = int(H * 0.39) + 6                    # justo debajo del subtítulo
        k_d = next((k for k, x in enumerate(e.get("columnas") or []) if x.get("destaca")), None)
        if k_d is not None:                           # 12-dic-2026: el panel tiembla al aterrizar la columna del Barça
            dl = t - e["tiempos"][k_d] - 0.55
            if 0 <= dl < 0.45:
                y0 += int(22 * math.sin(dl * 55) * (1 - dl / 0.45))
    elif e["tipo"] == "duelo":
        pan = _duelo_en(e, t)
        sc = 1.0
        if vertical:
            y0 = int(H * 0.40)                    # debajo del subtítulo, como el resto
        k_d = next((k for k, x in enumerate(e.get("lados") or []) if x.get("destaca")), None)
        if k_d is not None:                           # el panel tiembla al aterrizar la columna gorda
            dl = t - e["tiempos"][k_d] - 0.55
            if 0 <= dl < 0.45:
                y0 += int(22 * math.sin(dl * 55) * (1 - dl / 0.45))
    elif e["tipo"] == "lista":
        pan = _logros_en(e, t) if e.get("estilo") == "logros" else _lista_en(e, t)
        sc = 1.0
        # 15-dic-2026 (Short de Laporta, 6 logros: la lista bajaba hasta la franja de YouTube): una lista larga sube
        # justo debajo del subtítulo y, si aun así no cabe, se escala para acabar por encima de esa franja
        if vertical and ZONAS_SEGURAS and y0 + pan.height > H - 340 - 10:
            y0 = int(H * 0.39) + 6
            sc = min(1.0, (H - 340 - 10 - y0) / pan.height)
        if e.get("estilo") == "logros":                # 17-dic-2026: la tarjeta tiembla al caer cada check
            for k_, it_ in enumerate(e.get("items") or []):
                dl_ = t - e["tiempos"][k_] - 0.55
                if (it_.get("sello") or "").upper() == "CHECK" and 0 <= dl_ < 0.3:
                    y0 += int(12 * math.sin(dl_ * 55) * (1 - dl_ / 0.3))
    elif e["tipo"] in ("ficha", "mapa", "logro", "cuenta", "camino", "verifica", "reloj", "jarra", "gato", "papel"):             # 17-dic-2026: ficha con icono o mapa (escena_objeto.py), en la
        import escena_objeto as EO                    # misma tarjeta que la cifra y con la misma entrada
        pan = EO.panel(e, t)
        if e["tipo"] in ("camino", "jarra", "gato", "papel") and vertical:   # 18-dic-2026 (camino v2, jarra): más alto, justo bajo el subtítulo
            y0 = int(H * 0.39) + 6
    elif e["tipo"] == "cifra":
        pan = e["panel"].copy()
        num = _numero_cifra(e, min(1.0, dt / CUENTA))
        if "_k" not in e:                             # 30-nov-2026 (fallo real: «116 ESCAÑOS» se salía del panel): la
            fin = _numero_cifra(e, 1.0)               # escala se fija con el número final y vale para toda la cuenta
            e["_k"] = min(1.0, (pan.width - 80) / fin.width, *((250 / fin.height,) if _negativa(e) else ()))
        k_ = e["_k"]
        dl_ = dt - CUENTA                             # 12-dic-2026: al llegar, el número rebota (crece y vuelve)
        if 0 <= dl_ < 0.3:
            k_ *= 1.0 + 0.09 * math.sin(math.pi * dl_ / 0.3) * (1 - dl_ / 0.3)
        if k_ != 1.0:
            num = num.resize((max(1, int(num.width * k_)), max(1, int(num.height * k_))), Image.LANCZOS)
        if _negativa(e):                              # 23-dic-2026: número arriba y, debajo, la bolsa que se desploma
            pan.alpha_composite(_bolsa_capa(pan.width - 80, 230, dt / BOLSA, e.get("rotulo", "")), (40, 400))
            pan.alpha_composite(num, ((pan.width - num.width) // 2 + 10, 140 + (260 - num.height) // 2))
        else:
            pan.alpha_composite(num, ((pan.width - num.width) // 2 + 10, 150 + (360 - num.height) // 2))
    else:
        pan = e["hoja"].copy()
        d = ImageDraw.Draw(pan, "RGBA")
        marcador = (255, 236, 40, 245) if e["tipo"] == "periodico" else (255, 214, 0, 170)
        for k, (x0, y0_, x1, y1) in enumerate(e["cajas"]):
            if k < len(e["tiempos"]) and e["tiempos"][k] <= t:
                if e["tipo"] == "periodico":          # rotulador: franja baja y algo torcida, como a mano
                    alto_ = y1 - y0_
                    d.polygon([(x0 - 8, y0_ + alto_ * 0.42), (x1 + 8, y0_ + alto_ * 0.36),
                               (x1 + 8, y1 + 6), (x0 - 8, y1 + 10)], fill=marcador)
                else:
                    d.rounded_rectangle((x0 - 6, y0_ + 2, x1 + 6, y1 + 6), 6, fill=marcador)
        for k, (w, (x0, y0_, x1, y1)) in enumerate(zip(e["palabras"], e["cajas"])):
            d.text((x0, y0_), w, font=e["fb"], fill=(25, 25, 35, 255))
        pan = pan.rotate(1.2, resample=Image.BICUBIC, expand=True)
    if not vertical:                                  # largo: la tarjeta, centrada y sin pisar el subtítulo de abajo
        sc *= min(1.0, (700 if e["tipo"] == "cifra" else 820) / pan.height)
    if sc != 1.0:
        pan = pan.resize((int(pan.width * sc), int(pan.height * sc)), Image.LANCZOS)
    sombra = Image.new("RGBA", pan.size, (0, 0, 0, 0))
    sombra.putalpha(pan.getchannel("A").point(lambda v: int(v * 0.45)))
    x = (W - pan.width) // 2
    fr.alpha_composite(sombra, (x + 12, y0 + 14))
    fr.alpha_composite(pan, (x, y0))


def _encaja_golpes(golpes, escenas):
    """Los golpes nunca encima de una escena (recorte, cifra, objeto); común al Short y al largo (19-dic-2026)."""
    def _encaja(g):
        a, b, im = g
        for e in escenas:
            if e["tipo"] == "mencion":           # 12-dic-2026: el golpe cae encima del personaje nombrado
                continue                         # (los dos a la vez: Adeyemi no desaparecía por «PISCINAZO»)
            if a >= e["t1"] or b <= e["t0"] - 0.05:
                continue
            if a >= e["t1"] - 1.0:               # 13-dic-2026 (fallo real: «CORREO VACÍO» empezaba justo cuando
                a = e["t1"] + 0.02                # se iba la escena y desaparecía): espera a que acabe y se queda
                b = max(b, a + 1.0)               # al menos 1 s en pantalla
                continue
            if a < e["t0"] - 0.7:
                b = e["t0"] - 0.05
            else:
                return None
        return (a, b, im)
    return [x for x in map(_encaja, golpes) if x]


def _efectos(esc, tr, escenas, golpes, emojis=(), sfx_reales=True):
    """19-dic-2026 (el usuario: «las normas son para todos los vídeos de todos los canales»): los efectos de sonido
    del Short del gato (estándar de oro), comunes al Short y al largo."""
    # 28-nov (el usuario: «puedes añadir efectos de sonido»): barrido suave al entrar cada figura, burbuja al
    # salir cada globo, golpe grave con cada palabra del remate
    ef = [(w[2] + (0.05 if (i, "in") in esc.duro else 0.1), "entrada") for i, w in enumerate(esc.V) if w[2] > 0.3]
    ef += [(max(0.0, g["t0"] - 0.25), "pop") for g in tr if g["tipo"] == "Q"]
    ef += [(g0, "golpe") for g0, _, _ in golpes]
    ef += [(e["t0"] + (CUENTA if e["tipo"] == "cifra" else 0.0), "golpe" if e["tipo"] == "cifra" else "entrada")
           for e in escenas]
    # 12-dic-2026 (contador animado): tic-tic mientras la cifra cuenta, hasta el golpe
    ef += [(e["t0"] + 0.08 * j, "clic") for e in escenas if e["tipo"] == "cifra"
           and re.search(r"\d", str(e.get("cifra", ""))) for j in range(int(CUENTA / 0.08))]
    # 5-dic-2026: en la gráfica de columnas, golpe de bombo cuando llega la columna destacada
    ef += [(e["tiempos"][k] + 0.45, "golpe") for e in escenas if e["tipo"] in ("columnas", "duelo")
           for k, col in enumerate(e.get("columnas") or e.get("lados") or []) if col.get("destaca")]
    # 12-dic-2026: pareja («pop» al salir el corazón), sellos de las listas y emojis
    ef += [(e["t0"] + 0.3, "pop") for e in escenas if e["tipo"] == "pareja" and e.get("corazon") is not None]
    ef += [(e["tiempos"][k] + 0.53, "sello") for e in escenas if e["tipo"] == "lista"
           for k, it in enumerate(e.get("items") or []) if it.get("sello") and it["sello"].upper() != "CHECK"]
    ef += [(e["tiempos"][k] + 0.42, "sfx:tone-ding-high:0.35") for e in escenas if e["tipo"] == "lista"   # 17-dic-2026
           for k, it in enumerate(e.get("items") or []) if (it.get("sello") or "").upper() == "CHECK"]
    ef += [(m[0] + 0.35, "emoji") for m in emojis]
    if SFX_REALES or sfx_reales:   # 12-dic-2026: sonidos reales por defecto (el usuario)
        ef = _sfx_reales(ef, escenas, golpes)
    else:
        ef = [x for x in ef if x[1] not in ("sello", "emoji")]
    for e in escenas:                              # 17-dic-2026: icono que se traza, alfiler del mapa, sello
        if e["tipo"] in ("ficha", "mapa", "logro", "cuenta", "camino", "verifica", "reloj", "jarra", "gato", "papel"):
            import escena_objeto as EO
            ef += EO.efectos(e)
    return sorted(ef)


def _fondos_tramos(tr, lista):
    """5-dic-2026: «fondos_tramos» = [{"desde", "fondo", "sin_presentador"}] (Short y, desde el 19-dic-2026, largo)."""
    for ft in lista or []:
        for i, g in enumerate(tr):
            k_ = g["di"].find(ft["desde"]) if g["tipo"] == "P" else -1
            if k_ < 0:
                continue
            nuevo = {"tipo": "P", "di": g["di"][k_:].strip(), "fondo": ft["fondo"],
                     "sin_presentador": bool(ft.get("sin_presentador"))}
            if k_ == 0:
                g.update(nuevo)
            else:
                g["di"] = g["di"][:k_].strip()
                tr.insert(i + 1, nuevo)
            break
        else:
            print(f"AVISO: fondos_tramos: no encuentro «{ft['desde'][:50]}» en la narración")


def short(fecha, n):
    import musica
    import short as SH
    dia = RAIZ / "dia" / fecha
    S = json.loads((dia / "shorts" / f"short_{n}.json").read_text(encoding="utf-8"))
    fija_figuras(S, dia)
    if S.get("voz_temperatura"):                       # 6-dic-2026 (el usuario elige «Fluidez 3»: temperatura 1,0, voz
        import voz
        voz.AZURE_TEMP = str(S["voz_temperatura"])     # más regular): el guion puede fijar la temperatura de Tristán
    if S.get("voz_sin_comas"):                         # 7-dic-2026 (el usuario: «quita las comas, después de cada coma hace
        import voz                                     # una pausa y queda raro»): la voz no las lee; el subtítulo, sí
        voz.SIN_COMAS = True
    fx = _fuente_x(dia)
    tmp = dia / "shorts" / f"tmp_pres_{n}"
    tmp.mkdir(parents=True, exist_ok=True)
    import coletillas as COL                           # 24-nov-2026: coletillas sin «¡!» (la voz no cambia de tono)
    texto = COL.sin_exclamaciones(S["voz"])
    preg = (S.get("pregunta") or "").strip()
    k_fin = texto.find(preg) if preg and preg in texto else texto.find("Te leo en comentarios")
    cuerpo, cierre = (texto[:k_fin].strip(), texto[k_fin:].strip()) if k_fin > 0 else (texto, "")
    # 4-dic-2026 (el usuario: «queda mejor sin la pregunta final, así el final del vídeo puede enlazar con el principio»):
    # el Short termina en el remate, que enlaza con la portada (bucle). La pregunta va en la descripción, no en la voz.
    cierre = ""
    cargos, conocidas = _cargos()
    quien = S.get("quien", "")
    medios = {quien: S.get("fuente", "")}
    citas_medio = {(_n(f.get("cita"))): f.get("fuente", "") for f in S.get("frases") or []}
    medio_cita = {_n(c): f for c, f in (S.get("fuentes_citas") or {}).items()}   # 22-nov: la fuente de cada cita (cruces)
    rep = S.get("replica") or {}
    def quien_de(c):
        nc = _n(c)
        if nc in quien_cita:                                  # 30-nov-2026: «quien_citas» manda siempre (ver arriba)
            return quien_cita[nc]
        if rep and _n(rep.get("cita")) == nc:
            return rep.get("quien")
        if nc in citas_medio or _n(S.get("cita")) == nc:      # sus frases (Shorts de «mejores frases») y su cita
            return quien
        if nc in quien_cita:                                  # 23-nov-2026: «quien_citas» {cita: persona} del guion
            return quien_cita[nc]
        # 28-nov-2026 (el usuario: «en los Shorts de hoy solo sale el presentador»): el guion parte la cita comprobada
        # en trozos («Van de patriotas» … «y el único que la ha hecho…») y ningún trozo era la cita entera. Un trozo de
        # 2+ palabras que está LITERAL dentro de una cita de la que ya se sabe el dueño es de ese dueño (no se adivina).
        if len(nc.split()) >= 2:
            duenos = {q for c, q in conocidas_citas if f" {nc} " in f" {c} "}
            if len(duenos) == 1:
                return duenos.pop()
        return None
    quien_cita = {_n(c): q for c, q in (S.get("quien_citas") or {}).items()}
    # 30-nov-2026 (fallo real: el titular de El Triangle «Laporta esconde más de 100 millones…» salió en un globo de
    # LAPORTA, porque «cita» se daba por dicha por «quien», el protagonista): manda SIEMPRE «quien_citas», y va primero
    conocidas_citas = list(quien_cita.items()) + \
        [(_n(S.get("cita")), quien_cita.get(_n(S.get("cita")), quien))] + [(c, quien) for c in citas_medio] + \
        ([(_n(rep.get("cita")), rep.get("quien"))] if rep.get("cita") else []) + \
        [(_n(g.get("cita")), g.get("quien")) for g in (S.get("segmentos") or []) if isinstance(g, dict) and g.get("cita")]
    conocidas_citas = [(c, q) for c, q in conocidas_citas if c and q]
    tr = tramos_de(cuerpo, quien, conocidas, quien_de=quien_de)
    for g in tr:
        if g["tipo"] == "Q":
            g["medio"] = medio_cita.get(_n(g["cita"])) or fx(g["cita"]) or \
                citas_medio.get(_n(g["cita"]), medios.get(g["quien"], ""))
            # 28-nov-2026 (fallo real: a Cayetana le salió «número tres», del archivo del 23-nov, cuando el Short del día y
            # las noticias decían «número dos»): manda el cargo que trae el Short (sale de la noticia de hoy); el archivo,
            # solo si el Short no lo trae.
            # 29-nov-2026: «cargos» = {persona: cargo} para los Shorts con varios personajes (Soto Grado y Figueroa)
            propio = (S.get("cargos") or {}).get(g["quien"]) or \
                (S.get("cargo") if g["quien"] == quien else (rep.get("cargo") if g["quien"] == rep.get("quien") else ""))
            if propio:
                cargos[g["quien"]] = propio
            cargos.setdefault(g["quien"], _cargo_de(g["quien"], cargos) or "")
    for g in tr:                                       # 5-dic-2026: lo que dice el presentador en el cruce, sin comillas
        if g["tipo"] == "Q" and _n(g["quien"]) == _n(PRES_CRUCE):
            g["di"] = g["di"].replace("«", "").replace("»", "")
    # 5-dic-2026 (el usuario: «mientras compara el Camp Nou con el Bernabéu, mitad fondo Bernabéu y mitad luces»):
    # «fondos_tramos» = [{"desde": frase, "fondo": ruta en Fondos/, "sin_presentador": bool}]: la narración se parte donde
    # empieza esa frase y ese trozo va sobre su fondo (el presentador se aparta si se pide, para que se vea entero)
    _fondos_tramos(tr, S.get("fondos_tramos"))
    if cierre:
        tr.append({"tipo": "P", "di": cierre, "cierre": True})
    siluetas_para(tr, S)                               # 1-dic-2026: partes sin cara -> personajes de rol con camiseta
    faltan = sin_imagen(tr)
    # 28-nov-2026: aviso si una cita del guion se queda sin dueño (la lee el presentador y no sale el político)
    dichas = {_n(g.get("cita")) for g in tr if g.get("cita")}   # 30-nov: también las que lee el presentador (sin figura)
    sueltas = [c for c in re.findall(r"«([^»]+)»", cuerpo) if len(c.split()) >= MIN_PAL_CITA and _n(c) not in dichas]
    if sueltas:
        txt = (f"Short {n}: no sé quién dice {len(sueltas)} cita(s) y las lee el presentador sin el político: "
               + "; ".join(f"«{c[:60]}»" for c in sueltas) + ". Falta «quien_citas» en el guion.")
        print("AVISO:", txt)
        try:
            import notifica
            notifica.aviso(fecha, "🗣️ " + txt)
        except (SystemExit, Exception) as e:
            print(f"(Telegram: {e})")
    _ordena_lados(tr)
    total, env = locuta_tramos(tr, tmp)
    if S.get("susurro_final"):                         # 13-dic-2026: «victimismo… victimismo…», como quien habla solo
        susurro(tmp / "voz.wav", tr, S["susurro_final"])
    total += 1.2
    cifras = _cifras(S.get("cifras") or [], tr)
    fondos, _, _ = catalogo()
    # 27-nov-2026: el fondo elegido se guarda junto al Short (lo usa portada_short.py para la portada)
    # 1-dic-2026 (el usuario: «los fondos del presentador de fútbol siempre quedan mejor con sitios relacionados con el
    # fútbol y lo que se está contando; si los protagonistas son futbolistas, lo que mejor queda es a pie de campo»)
    # 4-dic-2026 (el usuario: «en el canal de G47 el presentador siempre tiene que estar a pie de campo»): en Grada 47,
    # SIEMPRE a pie de campo, aunque el guion pida otro fondo; las citas siguen en el fondo de su persona (fondos_quien)
    campo = IMG / "Fondos" / CAMPO
    if PERSONAJES == "Personajes" and campo.exists():
        fondo = campo
        (dia / "shorts" / f"fondo_short_{n}.json").write_text(json.dumps([CAMPO], ensure_ascii=False), encoding="utf-8")
    elif S.get("fondo_presentador") and (IMG / "Fondos" / S["fondo_presentador"]).exists():
        fondo = IMG / "Fondos" / S["fondo_presentador"]
    elif PERSONAJES == "Personajes" and campo.exists() and son_futbolistas(S):
        fondo = campo
        (dia / "shorts" / f"fondo_short_{n}.json").write_text(json.dumps([CAMPO], ensure_ascii=False), encoding="utf-8")
    else:
        fondo = elige_fondos([f"{S.get('titulo', '')}. {S.get('contexto', '')}"], fondos,
                             dia / "shorts" / f"fondo_short_{n}.json")[0]
    # 28-nov-2026 (canal neutral: Laporta salía en la sala de prensa del Madrid): «fondos_quien» = {persona: fondo}; cada
    # cita sale en el fondo de su persona y el presentador en el fondo general (con fundido al cambiar)
    fq = {k: IMG / "Fondos" / v for k, v in (S.get("fondos_quien") or {}).items() if (IMG / "Fondos" / v).exists()}
    # 29-nov-2026: la cita de quien no tiene figura (la lee el presentador) también va en el fondo de su persona
    fondos_tr = [fq.get(g.get("quien"), fondo) if g["tipo"] == "Q" else fq.get(g.get("sin_imagen"), fondo) for g in tr]
    for k_, g in enumerate(tr):                        # el puente entre dos citas de la misma persona (sigue en pantalla)
        if k_ and g.get("puente"):                     # se queda en su fondo: no vuelve al general debajo de ella
            fondos_tr[k_] = fondos_tr[k_ - 1]
        if g.get("fondo") and (IMG / "Fondos" / g["fondo"]).exists():   # 5-dic-2026: «fondos_tramos»
            fondos_tr[k_] = IMG / "Fondos" / g["fondo"]
        # 18-dic-2026 (Laporta: el chiste del gato en la cena y su «no recuerdo» en el juzgado): «fondos_citas» =
        # {principio de la cita: fondo}; la misma persona puede salir en un sitio distinto en cada cita
        for c_, f_ in (S.get("fondos_citas") or {}).items():
            if g["tipo"] == "Q" and _n(g.get("cita") or g.get("di", "")).startswith(_n(c_)[:40]) \
                    and (IMG / "Fondos" / f_).exists():
                fondos_tr[k_] = IMG / "Fondos" / f_
    esc = Escena(tr, total, env, 1080, 1920, fondos_tr, cargos, medios, vertical=True)
    # 4-dic-2026 (Deco salió como «ANDERSON LUÍS DE SOUZA»): quien es conocido por un apodo que no está en su nombre
    # completo («nombres_cortos»: Deco) sale con el apodo en el rótulo de la cita; los apellidos (Simeone) no cambian nada
    esc.rotulos = {q: c for q, c in (S.get("nombres_cortos") or {}).items() if c and _n(c) not in _n(q)}
    globals()["TONO_FIG"] = S.get("tono", "")         # 17-dic-2026: los objetos ilustrados, con la luz de la historia
    escenas = _escenas(escenas_validas(S.get("escenas_dato"), fecha), tr)     # 30-nov-2026: la cifra o el documento en el sitio del presentador
    escenas = _junta_escenas(escenas + periodicos(tr))      # 30-nov-2026: la cita de un medio, en su recorte de periódico
    escenas = _junta_escenas(escenas + parejas(S.get("parejas"), tr, esc.alto, esc._escala_video()))   # 12-dic-2026
    # 30-nov-2026 (TikTok): quien se nombra sale en pantalla, y el primer segundo y medio, el protagonista con el titular
    escenas = _junta_escenas(escenas + menciones(tr, escenas, esc.alto, esc._escala_video()))
    escenas = _sin_huecos_cortos(escenas, tr)                  # 20-dic-2026: sin parpadeos
    escenas = gancho(tr, escenas, esc.alto, esc._escala_video(), S.get("protagonista") or quien,
                     S.get("kicker") or S.get("titulo", ""))
    # 12-dic-2026: el golpe y la «mencion» conviven (el golpe sale encima del personaje); antes la mención se recortaba
    # y desaparecía si le quedaban menos de 0,9 s (Adeyemi, con «PISCINAZO»)
    print("ESCENAS:", " | ".join(f"{e['tipo']} {e['t0']:.2f}-{e['t1']:.2f}" for e in escenas))
    # 12-dic-2026: mejoras de personajes y fondos (filo de luz del club, pasado en blanco y negro, luz viva, tono)
    esc.colores, esc.tono, esc.luz = S.get("colores") or {}, S.get("tono", ""), S.get("luz_viva", True)
    globals()["TONO_FIG"] = esc.tono                   # 13-dic-2026: la misma luz para las figuras de las escenas
    pal_ = _palabras_p(tr)
    for c in (S.get("pasado") or []) if PASADO_ACTIVO else []:
        a_ = _busca(pal_, c.get("desde", ""))
        b_ = _busca(pal_, c.get("hasta", ""), a_[0]) if a_ and c.get("hasta") else None
        if a_ and b_:
            esc.pasado.append((pal_[a_[0]][1] - 0.1, pal_[b_[1]][2]))
        else:
            print(f"AVISO pasado: no encuentro «{c.get('desde')}» / «{c.get('hasta')}»; no sale")
    for e in escenas:
        e["colores"], e["pasado"] = esc.colores, esc.pasado
    esc.ocultos = [(e["t0"], e["t1"]) for e in escenas] + \
        [(g["t0"] - 0.32, _fin_oculto(tr, i)) for i, g in enumerate(tr) if g.get("sin_presentador")]   # 5-dic-2026: «fondos_tramos»
    esc.sin_sub = [(e["t0"], e["t1"]) for e in escenas if e["tipo"] in ("documento", "periodico", "gancho")]
    capas_fuera = bool(os.environ.get("EH_CAPAS_FUERA"))   # 12-dic-2026 (prueba Remotion): subtítulos y golpes, aparte
    if capas_fuera:
        palabras = [{"w": pantalla(w), "t0": a, "t1": b} for g in tr if g["tipo"] == "P" and not g.get("cierre")
                    for w, a, b in g.get("pal", []) if not any(o0 <= a <= o1 for o0, o1 in esc.sin_sub)]
        esc.sin_sub = [(0.0, 1e9)]
    dibujados = sorted({q for q, f in esc.figs.items() if f is not None} |
                       {e.get("nombre") or "" for e in escenas if e["tipo"] == "mencion"} - {"", PRES_CRUCE})
    if dibujados:                                      # personas reales ilustradas: subir.py lo declara (contenido sintético)
        S["sintetico"], S["personajes"] = True, dibujados
        (dia / "shorts" / f"short_{n}.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
    # 16-dic-2026 (Short de Louzán: la carpeta 2026-12-31-futbol ponía «31 DIC» en un vídeo del 16): «fecha_rotulo» en el
    # guion manda sobre la fecha de la carpeta
    cab = SH._cabecera(S.get("fecha_rotulo") or fecha, S.get("categoria", ""))
    kick = SH._kicker((S.get("kicker") or quien).upper())
    if VISUAL:                                  # la etiqueta y la fecha bajan a la fila del kicker, a la derecha:
        eti = cab.crop((1080 - 420, 40, 1080, 145))    # arriba a la derecha las tapan los iconos de YouTube
        limpia = cab.copy()
        ImageDraw.Draw(limpia).rectangle([1080 - 420, 30, 1080, 150], fill=(0, 0, 0, 0))
        cab = Image.new("RGBA", (1080, 150 + 112), (0, 0, 0, 0))
        cab.alpha_composite(limpia, (0, 0))
        cab.alpha_composite(eti, (1080 - 420, 150))
        # 29-nov-2026 (fallo real: «MOURINHO VS SOTO GRADO» tapaba «POLÉMICA»): si el kicker no cabe hasta la etiqueta,
        # se encoge (nada se solapa)
        bb = eti.getchannel("A").getbbox()
        hueco = (1080 - 420 + (bb[0] if bb else 0)) - 50 - 24
        if kick.width > hueco:
            kick = kick.resize((hueco, max(1, round(kick.height * hueco / kick.width))), Image.LANCZOS)
    t_fin = next((g["t0"] for g in tr if g.get("cierre")), total)
    cortes = [g["t0"] - 0.3 for g in tr[1:] if g["tipo"] == "Q" or tr[tr.index(g) - 1]["tipo"] == "Q"]
    golpes, efectos = [], ()
    emojis = _emojis(S.get("emojis") or [], tr) if (EMOJIS or S.get("con_emojis")) else []
    if VISUAL:
        golpes = _golpes(S.get("golpes") or [], tr)
        # 30-nov-2026: palabras clave repartidas por el vídeo, nunca encima de una escena (recorte, cifra, figura)
        # 5-dic-2026 (fallo real: «ESCANDALOSO» y «SIGUE FUNCIONANDO» desaparecían por rozar la gráfica): si el golpe
        # empieza antes de la escena, se recorta hasta ella; si empieza justo al irse la escena, vale; solo se quita
        # si cae encima
        golpes = _encaja_golpes(golpes, escenas)
        efectos = _efectos(esc, tr, escenas, golpes, emojis, S.get("sfx_reales", True))
    estallidos = _estallidos(escenas) if VISUAL and os.environ.get("EH_ESTALLIDO", "1") == "1" else []
    if estallidos:
        efectos = sorted(list(efectos) + [(tl, "sfx:cinematic-drum-big:0.5") for tl, *_ in estallidos])
    sin_fondo = []
    if os.environ.get("EH_SONIDO2", "1") == "1" and VISUAL:   # 13-dic-2026 (prueba de mejoras): «tic» al subir cada columna
        efectos = sorted(list(efectos) + [(e["tiempos"][k] + 0.05, "sfx:pop-medium-in:0.32") for e in escenas
                                          if e["tipo"] == "columnas" for k, col in enumerate(e.get("columnas") or [])
                                          if not col.get("destaca")])
        if golpes:                                        # y la música se retira justo antes del remate final
            ult = max(g0 for g0, _, _ in golpes)
            sin_fondo = [(ult - 0.45, min(total, ult + 1.6))]
    # 13-dic-2026: pistas por separado (voz, música, efectos) para la postproducción (postpro.py, tras la portada)
    pistas = dia / "shorts" / f"pistas_{n}"
    import shutil as _sh
    _sh.rmtree(pistas, ignore_errors=True)
    if SIN_PERDIDA:
        os.environ["EH_PISTAS"] = str(pistas)
    # 22-nov-2026 (el usuario): los personajes y el presentador entran y salen SIN efectos de sonido
    musica.mezcla(tmp / "voz.wav", tmp / "audio.wav", 0.0, 1.2, [], efectos=efectos, con_sintonia=False,
                  sin_fondo=sin_fondo)
    os.environ.pop("EH_PISTAS", None)
    try:                                                # 13-dic-2026: lo que se montó, para el revisor de imagen
        (dia / "shorts" / f"short_{n}_plan.json").write_text(json.dumps({
            "total": round(total, 2),
            "escenas": [{"tipo": e["tipo"], "t0": round(e["t0"], 2), "t1": round(e["t1"], 2),
                         "nombre": e.get("nombre", "")} for e in escenas],
            "golpes": [{"texto": next((c.get("texto", "").upper() for c in S.get("golpes") or []
                                       if _golpe_img(c.get("texto", "").upper(), c.get("estilo", "")).size == im.size), ""),
                        "t0": round(g0, 2), "t1": round(g1, 2)} for g0, g1, im in golpes]},
            ensure_ascii=False, indent=1), encoding="utf-8")
    except Exception as e_:
        print(f"(plan sin guardar: {type(e_).__name__}: {e_})")
    f_fuente = fuente("Inter-SemiBold.ttf", 26)
    if capas_fuera:                                   # 12-dic-2026: lo que dibuja Remotion encima (capas.json)
        gp = []
        for c in S.get("golpes") or []:
            hit = next(((g0, g1) for g0, g1, im in golpes if im.size == _golpe_img(c.get("texto", "").upper(),
                                                                                   c.get("estilo", "")).size), None)
            if hit:
                gp.append({"t0": hit[0], "t1": hit[1], "texto": c.get("texto", "").upper(), "estilo": c.get("estilo", "")})
        (dia / "shorts" / f"short_{n}_capas.json").write_text(json.dumps(
            {"fps": FPS, "dur": total, "palabras": palabras, "golpes": gp, "fin": t_fin}, ensure_ascii=False),
            encoding="utf-8")
        golpes = []

    def encabezado(fr, t):
        for e in escenas:                               # 30-nov: escena de dato (cifra o documento)
            if e["t0"] <= t <= e["t1"]:
                _dibuja_escena(fr, e, t, 1080, 1920)
        for g0, g1, im in golpes:                       # 28-nov: la palabra del remate, grande, entra con un pequeño rebote
            if g0 <= t <= g1:                           # 12-dic-2026: cae con muelle, tiembla y brilla (_golpe_en)
                _golpe_en(fr, im, g0, g1, t, int(1920 * 0.39) + 8)
        for m0, m1, cuadros, durs, x_, y_, tam_ in emojis:   # 12-dic-2026: emoji animado (Noto, CC BY 4.0)
            if m0 <= t <= m1:
                dt_ = t - m0
                ciclo = sum(durs)
                tt, k_ = (dt_ % ciclo if ciclo else 0), 0
                while k_ < len(durs) - 1 and tt >= durs[k_]:
                    tt -= durs[k_]
                    k_ += 1
                sc = min(1.0, dt_ / 0.18) * (1.0 + 0.25 * max(0.0, 1 - dt_ / 0.3)) * min(1.0, (m1 - t) / 0.15)
                ts = max(1, int(tam_ * sc))
                q2 = cuadros[k_].resize((ts, ts), Image.LANCZOS)
                fr.alpha_composite(q2, (int(x_ * 1080 - ts / 2), int(y_ * 1920 - ts / 2)))
        # 14-dic-2026 (el usuario: «anota para próximos vídeos que no quiero brillos en las gráficas»): sin el fogonazo de
        # rayos, chispas, resplandor y destello blanco; la gráfica sigue «aterrizando» con el empujón de cámara y el tambor
        for tl, cx_, cy_, col_ in estallidos if BRILLOS_GRAFICAS else []:
            if 0 <= t - tl < ESTALLIDO:
                _estallido_en(fr, cx_, cy_, t - tl, col_)
        for tl, *_ in estallidos:
            if 0 <= t - tl < 0.25:
                _empujon(fr, t - tl)
        if t >= t_fin:
            capa = Image.new("RGBA", fr.size, (8, 12, 24, int((150 if VISUAL else 200) * ease((t - t_fin) / 0.3))))
            fr.alpha_composite(capa)
            SH._cierre(fr, t - t_fin, preg or "¿Qué opinas?")
        fr.alpha_composite(cab, (0, 0))
        if t < t_fin:
            fr.alpha_composite(kick, (50, 160))
        for c0, c1, im in cifras:                       # 26-nov-2026: la cifra del dato, grande, mientras se dice
            if c0 <= t <= c1:
                a_ = min(1.0, (t - c0) / 0.2, (c1 - t) / 0.2)
                sc = 0.85 + 0.15 * ease(min(1.0, (t - c0) / 0.25))
                im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))))
                if a_ < 1:
                    im2.putalpha(im2.getchannel("A").point(lambda v, a_=a_: int(v * a_)))
                fr.alpha_composite(im2, ((1080 - im2.width) // 2, int(1920 * 0.39) + 10 + (im.height - im2.height) // 2))
        d = ImageDraw.Draw(fr)
        d.rectangle([0, 1920 - 12, int(1080 * min(1.0, t / total)), 1920], fill=AMARILLO)

    out = dia / "shorts" / f"short_{n}.mp4"
    _render(esc, total, out, tmp / "audio.wav", encabezado)
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)
    avisa_sin_imagen(fecha, f"Short {n}", faltan)
    try:                                                # 23-nov-2026: tramos para el informe de retención (retencion.py)
        cl = []
        for k_, g in enumerate(tr):
            c_ = ("cierre" if g.get("cierre") else "gancho" if k_ == 0 and g["tipo"] == "Q" else "cita" if g["tipo"] == "Q"
                  else "puente" if g.get("puente") else "presentador")
            cl.append({"clase": c_, "t0": round(g["t0"], 2), "t1": round(g["t1"], 2), "quien": g.get("quien", ""),
                       "di": g["di"][:120]})
        (dia / "shorts" / f"short_{n}_tramos.json").write_text(json.dumps({"total": round(total, 2), "tramos": cl},
                                                                          ensure_ascii=False, indent=1), encoding="utf-8")
    except Exception as e:
        print(f"(tramos sin guardar: {type(e).__name__})")
    print(f"SHORT {n} (presentador): {total:.1f} s -> {out} · " +
          " | ".join(f"{g['tipo']}{'·' + g['quien'].split()[-1] if g['tipo'] == 'Q' else ''} {g['t0']:.1f}" for g in tr))


# ---------------------------------------------------------------- Largo (horizontal)
def _reancla(obj, texto):
    """22-dic-2026 (fallo real: tras el control de voz, Opus reescribe frases y las escenas, golpes y fondos del bloque
    apuntaban a palabras que ya no estaban; el largo salió sin ninguna): cada «desde/hasta/cuando/lee» que no esté en la
    voz se lleva al trozo de la voz que más se le parece (al menos 60 % de sus palabras, en el mismo orden aproximado)."""
    pal = texto.split()
    pn = [re.sub(r"[^\w]", "", _n(w)) for w in pal]
    plano = " " + " ".join(pn) + " "

    def arregla(c):
        if not isinstance(c, str) or not c.strip():
            return c
        cn = [re.sub(r"[^\w]", "", w) for w in _n(c).split()]
        cn = [w for w in cn if w]
        if not cn or f" {' '.join(cn)} " in plano or len(cn) < 2:
            return c
        mejor, k_m = 0.0, None
        for k in range(len(pn)):
            v = pn[k:k + len(cn)]
            s = sum(1 for a, b in zip(cn, v) if a == b) + 0.5 * len(set(cn) & set(v)) / 2
            s /= len(cn)
            if s > mejor:
                mejor, k_m = s, k
        if k_m is None or mejor < 0.6:
            return c
        return " ".join(pal[k_m:k_m + len(cn)])

    def recorre(o):
        if isinstance(o, dict):
            for k_, v_ in o.items():
                if k_ in ("desde", "hasta", "cuando", "lee", "zoom_cuando", "texto_cuando", "fuera_cuando") and isinstance(v_, str):
                    o[k_] = arregla(v_)
                else:
                    recorre(v_)
        elif isinstance(o, list):
            for x in o:
                recorre(x)
    recorre(obj)
    return obj


def _tit(x):
    return _n(re.sub(r"^\s*\d+\s*/\s*", "", x or ""))


def _datos(lista, tr, fecha=None):
    """22-dic-2026 (el usuario: «los largos quedan muy vacíos… todo muy vacío»): panel de DATOS a la derecha del
    presentador. «datos»: [{"cuando": "inhabilitación", "rotulo": "INDULTO AL EX FISCAL", "grande": "2 AÑOS → 1 MES",
    "pie": "Fuente: BOE"}]. Sale al decirse «cuando» y se queda hasta el siguiente dato (lo recorta luego largo())."""
    todas = [(re.sub(r"[^\w]", "", _n(w)), a) for g in tr if g["tipo"] == "P" and not g.get("cierre")
             for w, a, b in g.get("pal", [])]
    out = []
    base = ""
    if fecha:                                          # NORMAS §2: la cifra del panel, en el material del día
        import prechequeo as PQ
        dia_ = RAIZ / "dia" / fecha
        base = PQ._fuentes(fecha) + " " + PQ._n(" ".join(f.read_text(encoding="utf-8", errors="ignore")
                                                          for f in (dia_ / "dossier").glob("*.md")))
    for d in lista or []:
        if not isinstance(d, dict) or not d.get("grande"):
            continue
        if base:
            import prechequeo as PQ
            malos = [x for x in re.findall(r"\d+(?:[.,]\d+)?", f"{d.get('grande', '')} {d.get('pie', '')}")
                     if f" {PQ._n(x)} " not in f" {base} "]
            if malos:
                print(f"AVISO: dato «{d.get('grande')}»: cifras sin fuente ({', '.join(malos)}); no sale")
                continue
        clave = [re.sub(r"[^\w]", "", x) for x in _n(d.get("cuando", "")).split()]
        k_ = next((k for k in range(len(todas)) if clave and [x[0] for x in todas[k:k + len(clave)]] == clave), None)
        if k_ is None:
            print(f"AVISO: dato «{d.get('grande')}»: no encuentro «{d.get('cuando')}» en la voz; no sale")
            continue
        out.append([todas[k_][1] - 0.1, None, _panel_dato(d), d])
    out.sort(key=lambda x: x[0])
    return out


def _panel_dato(d):
    """El panel del dato: rótulo amarillo, el dato en grande (blanco; lo que va tras «→», en rojo) y el pie."""
    Wp, Hp = 880, 520
    im = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((0, 0, Wp - 1, Hp - 1), 34, fill=(10, 14, 28, 232), outline=AMARILLO + (255,), width=5)
    rot = str(d.get("rotulo", "")).upper()
    tam = 40
    while tam > 26 and fuente("Inter-Black.ttf", tam).getlength(rot) > Wp - 80:
        tam -= 2
    fr_ = fuente("Inter-Black.ttf", tam)
    dr.text(((Wp - fr_.getlength(rot)) / 2, 40), rot, font=fr_, fill=AMARILLO)
    grande = str(d.get("grande", "")).upper()
    partes = [x.strip() for x in grande.split("→")] if "→" in grande else [grande]
    tam = 120
    while tam > 40:
        fg = fuente("Inter-Black.ttf", tam)
        ancho = sum(fg.getlength(x) for x in partes) + (len(partes) - 1) * fg.getlength(" → ")
        if ancho <= Wp - 80:
            break
        tam -= 4
    lineas = [partes] if ancho <= Wp - 80 else [[x] for x in partes]   # si no cabe, una línea por parte
    y = 150 if len(lineas) == 1 else 120
    for li in lineas:
        x = (Wp - (sum(fg.getlength(z) for z in li) + (len(li) - 1) * fg.getlength(" → "))) / 2
        for i_, z in enumerate(li):
            col = (255, 255, 255) if (len(partes) == 1 or z == partes[0]) else ROJO
            dr.text((x, y), z, font=fg, fill=col)
            x += fg.getlength(z)
            if i_ < len(li) - 1:
                dr.text((x, y), " → ", font=fg, fill=AMARILLO)
                x += fg.getlength(" → ")
        y += int(tam * 1.15)
    pie = str(d.get("pie", ""))
    if pie:
        fp = fuente("Inter-Black.ttf", 28)
        dr.line((50, Hp - 100, Wp - 50, Hp - 100), fill=(60, 66, 90), width=3)
        dr.text(((Wp - fp.getlength(pie)) / 2, Hp - 75), pie, font=fp, fill=(160, 166, 185))
    return im


ARRANQUE = 1.3        # 22-dic-2026: segundos de miniatura al empezar el largo
MIN_CORTE = 2.5       # s mínimos entre dos cambios de pose/plano del presentador (el largo usa 5: «muy atropellado»)

_MADRID = r"\b(real madrid|madrid|madridismo|florentino|bernab[eé]u|mbapp[eé]|vin[ií]cius|xabi|bellingham|endrick|valverde)\b"
_BARCA = r"\b(bar[cç]a|barcelona|laporta|flick|lamine|negreira|camp nou|pedri|gavi|raphinha|lewandowski)\b"


def marcador_semana(fecha):
    """22-dic-2026 (mejora visual 6, Grada 47): polémicas de los últimos 7 días (piezas de los largos y Shorts) de cada
    club, contadas por sus títulos: (madrid, barça)."""
    from datetime import date, timedelta
    try:
        hoy = date.fromisoformat(fecha[:10])
    except ValueError:
        return None
    m = b = 0
    for k in range(7):
        d = RAIZ / "dia" / f"{(hoy - timedelta(days=k)).isoformat()}-futbol"
        tits = []
        try:
            tits += [s.get("titulo", "") for s in json.loads((d / "episodio.json").read_text(encoding="utf-8")).get("secciones", [])
                     if not any((p_.get("ve") or {}).get("tipo") == "sumario" for p_ in s.get("pasos", []))]
        except (OSError, ValueError):
            pass
        for j in sorted((d / "shorts").glob("short_*.json")) if (d / "shorts").exists() else []:
            if re.fullmatch(r"short_\d+", j.stem):
                try:
                    tits.append(json.loads(j.read_text(encoding="utf-8")).get("titulo", ""))
                except (OSError, ValueError):
                    pass
        for x in tits:
            x = x.lower()
            m += bool(re.search(_MADRID, x))
            b += bool(re.search(_BARCA, x))
    return (m, b) if m + b else None


def _cortinilla(fr, n, total, titulo, a, dt=0.0):
    """22-dic-2026: 1 s entre piezas, «02 / 03» y el titular de la pieza a pantalla completa."""
    W_, H_ = fr.size
    capa = Image.new("RGBA", (W_, H_), (10, 14, 28, 250))
    d = ImageDraw.Draw(capa)
    fn, ft = fuente("Inter-Black.ttf", 150), fuente("Inter-Black.ttf", 84)
    num = f"{n:02d} / {total:02d}"
    d.text(((W_ - fn.getlength(num)) / 2, 270), num, font=fn, fill=AMARILLO)
    d.rectangle((W_ // 2 - 200, 480, W_ // 2 + 200, 490), fill=ROJO)
    palabras, lineas, cur = titulo.upper().split(), [], ""
    for w_ in palabras:
        if ft.getlength((cur + " " + w_).strip()) > W_ - 300 and cur:
            lineas.append(cur)
            cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lineas.append(cur)
    for k, li in enumerate(lineas[:2]):
        d.text(((W_ - ft.getlength(li)) / 2, 540 + k * 105), li, font=ft, fill="white")
    if a < 1:
        capa.putalpha(capa.getchannel("A").point(lambda v, a=a: int(v * a)))
    fr.alpha_composite(capa)


def _ensayo_largo(dia, esc, encabezado, escenas, datos, golpes, tr, t_sec, piezas):
    """22-dic-2026 (el usuario: «alguien debería supervisar las escenas durante el montaje para que si no se monta bien
    se detecte rápido y no tener que repetir el vídeo completo»): ANTES del render completo, un fotograma de cada
    escena, dato, cita, golpe y cortinilla (y uno cada 10 s del presentador), con el detector de choques de
    revisor_imagen (algo que tapa un texto) y la hoja de contactos mirada por un modelo de visión gratuito. Escribe
    ensayo_largo.json y ensayo_largo.jpg; si hay fallos, sale con código 3 sin renderizar (la jornada los corrige y
    repite el ensayo); con EH_ENSAYO_SEGUIR=1 avisa y sigue."""
    import revisor_imagen as RI
    marcas = [(0.6, "arranque")]
    marcas += [(e["t0"] + min(1.6, (e["t1"] - e["t0"]) / 2), f"escena {e['tipo']}") for e in escenas if e["tipo"] != "mencion"]
    marcas += [(e["t1"] - 0.4, f"escena {e['tipo']} (final)") for e in escenas if e["tipo"] not in ("mencion",)]
    marcas += [(d_[0] + min(1.5, (d_[1] - d_[0]) / 2), "dato") for d_ in datos]
    marcas += [((g["t0"] + g["t1"]) / 2, f"cita de {g['quien']}") for g in tr if g["tipo"] == "Q"]
    marcas += [(g0 + 0.5, "golpe") for g0, _, _ in golpes]
    marcas += [(t_sec[k] + 0.5, "cortinilla") for k in piezas if k in t_sec and k != min(t_sec)]
    marcas += [(x, "presentador") for x in range(5, int(esc.total) - 2, 10)
               if not any(e["t0"] - 0.2 <= x <= e["t0"] + 1.2 for e in escenas)]   # no a mitad de una entrada
    marcas = sorted({round(a, 1): b for a, b in marcas if 0 <= a < esc.total}.items())
    RI.instala((esc.W, esc.H))
    imgs, choques = [], []
    for t_, que in marcas:
        RI.empieza(t_)
        fr = esc.cuadro(t_)
        encabezado(fr, t_)
        RI.termina(fr)
        imgs.append((t_, que, fr.convert("RGB")))
    # la raya que TACHA a propósito (la cuenta «2 AÑOS → 1 MES») no es un choque
    choques = [h for h in RI.hallazgos() if h.get("tipo") == "choque" and "raya" not in str(h.get("quien", ""))]
    # hoja de contactos
    cw, ch, cols = 480, 270, 4
    filas = (len(imgs) + cols - 1) // cols
    hoja = Image.new("RGB", (cols * cw, filas * (ch + 28)), (20, 20, 30))
    dh = ImageDraw.Draw(hoja)
    for i, (t_, que, im) in enumerate(imgs):
        x, y = (i % cols) * cw, (i // cols) * (ch + 28)
        hoja.paste(im.resize((cw, ch)), (x, y))
        dh.text((x + 6, y + ch + 4), f"{t_:.1f} s · {que}"[:60], font=fuente("Inter-SemiBold.ttf", 18), fill=(255, 255, 255))
    hoja.save(dia / "ensayo_largo.jpg", quality=85)
    vistos = set()
    problemas = []
    for h in choques:                                  # uno por pareja (lo que tapa, lo tapado)
        if (h.get("quien"), h.get("a")) not in vistos:
            vistos.add((h.get("quien"), h.get("a")))
            problemas.append(f"{h.get('t', 0):.1f} s: «{h.get('quien')}» tapa {h.get('a')}")
    problemas = problemas[:12]
    try:
        import gem
        r = gem.pide([gem.imagen(hoja, 1600),
                      "Hoja de fotogramas clave de un vídeo de noticias en formato presentador (cada uno con su segundo). "
                      "Señala SOLO problemas visibles que un espectador notaría: textos cortados o que se salen de su caja, "
                      "algo tapando un texto, un panel vacío o ilegible, una persona cortada, dos elementos montados uno "
                      "encima de otro. No opines del estilo. JSON: {\"apto\": true/false, \"problemas\": [{\"segundo\": "
                      "n, \"problema\": \"...\"}]}"], como_json=True) or {}
        if isinstance(r, dict) and not r.get("apto", True):
            problemas += [f"{x.get('segundo')} s: {x.get('problema')}" for x in (r.get("problemas") or [])][:8]
    except Exception as ex:
        print(f"(ensayo: visión sin hacer, {type(ex).__name__})")
    (dia / "ensayo_largo.json").write_text(json.dumps({"problemas": problemas, "marcas": len(marcas)}, ensure_ascii=False,
                                                       indent=1), encoding="utf-8")
    print(f"ENSAYO: {len(marcas)} fotogramas clave; {len(problemas)} problemas" + (": " + " | ".join(problemas) if problemas else ""))
    if problemas and os.environ.get("EH_ENSAYO_SEGUIR") != "1":
        raise SystemExit(3)
    if os.environ.get("EH_SOLO_ENSAYO") == "1":        # prueba: solo el ensayo
        raise SystemExit(0)


def largo(fecha):
    import musica
    global CORTE_FIG, CORTE_PRES, CARA_OBJ, PARALAJE
    CORTE_FIG, CORTE_PRES = 0.53, 0.50      # 22-dic-2026: plano medio, el mismo para todos
    PARALAJE = True                         # 22-dic-2026 (mejora 3): fondos con profundidad y cámara que se mueve
    global MIN_CORTE
    MIN_CORTE = 5.0                         # 22-dic-2026 (el usuario: «muy atropellado»): el presentador «respira»
    try:                                    # y la cara de cada personaje, del mismo alto que la del presentador
        _, poses_, _ = catalogo()
        p0 = (poses_[0] if isinstance(poses_[0], Image.Image) else Image.open(poses_[0])).convert("RGBA")
        p0 = p0.crop(p0.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox())
        hc0 = _alto_cara(p0)
        CARA_OBJ = hc0 * int(1080 * 0.86) / (p0.height * CORTE_PRES) if hc0 else None
    except Exception as e:
        print(f"(sin medida de cara: {type(e).__name__})")
    dia = RAIZ / "dia" / fecha
    G = json.loads((dia / "episodio.json").read_text(encoding="utf-8"))
    # 19-dic-2026 (el usuario: «los vídeos largos son muy aburridos… todos los vídeos tienen que seguir ese estándar»,
    # el Short del gato): el largo usa lo mismo que el Short de oro — voz a su temperatura, fondos por tramo y por cita,
    # escenas a medida, golpes, menciones y efectos de sonido —, cada pieza con sus propios campos en su sección
    import voz
    if G.get("voz_temperatura"):
        voz.AZURE_TEMP = str(G["voz_temperatura"])
    if G.get("voz_sin_comas"):
        voz.SIN_COMAS = True
    fx = _fuente_x(dia)
    secs = [s for s in G["secciones"] if not any((p.get("ve") or {}).get("tipo") == "sumario" for p in s.get("pasos", []))]
    # 19-dic-2026: lo del estándar de oro que el redactor puso en su bloque y el editor de cierre no copió a la sección
    # (El Hoyformativo: bloques/ → episodio.json) se toma del bloque con el mismo título
    for f_b in sorted((dia / "bloques").glob("*.json")) if (dia / "bloques").exists() else []:
        try:
            b_ = json.loads(f_b.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            continue
        for b in (b_ if isinstance(b_, list) else [b_]):
            # 22-dic-2026 (fallo real: el bloque «01 / Ayuso…» no casaba con la sección «Ayuso…» y el largo salió sin
            # escenas ni golpes): el título se compara sin el «01 / » del principio
            s_ = next((x for x in secs if isinstance(b, dict) and _tit(x.get("titulo", "")) == _tit(b.get("titulo", ""))), None)
            for clave in ("golpes", "fondos_tramos", "fondos_citas", "fondos_quien", "nombres_cortos", "datos", "escenas_dato", "poses", "planos"):
                if s_ is not None and not s_.get(clave) and b.get(clave):
                    s_[clave] = b[clave]
    # 22-dic-2026 (el usuario: «muy atropellado… no se sabe de qué se está hablando»): por pieza, como mucho 1 escena,
    # 2 datos que expliquen (nunca una fecha suelta) y 1 golpe; lo demás no sale
    FECHA_SUELTA = r"^\s*\d{1,2}\s*(DE\s+)?(ENE|FEB|MAR|ABR|MAY|JUN|JUL|AGO|SEP|OCT|NOV|DIC)[A-Z]*\.?\s*(·.*)?$"
    for s_ in secs:
        if s_.get("datos"):
            s_["datos"] = [d_ for d_ in s_["datos"] if isinstance(d_, dict)
                           and not re.match(FECHA_SUELTA, str(d_.get("grande", "")).upper())][:2]
        if s_.get("golpes"):
            s_["golpes"] = s_["golpes"][:1]
        if s_.get("escenas_dato"):
            s_["escenas_dato"] = s_["escenas_dato"][:1]
    for s_ in secs:                                    # 22-dic-2026: las marcas, a la voz que de verdad se lee
        voz_s = " ".join(p.get("di", "") for p in s_["pasos"])
        _reancla([s_.get(k) for k in ("golpes", "fondos_tramos", "datos", "escenas_dato", "poses", "planos")], voz_s)
    tmp = dia / "tmp_presentador"
    tmp.mkdir(exist_ok=True)
    cargos, conocidas = _cargos()
    tr, sec_de = [], []
    for i, s in enumerate(secs):
        items = [it for p in s["pasos"] for it in ((p.get("ve") or {}).get("items") or []) if isinstance(it, dict)]
        ve_citas = [(p.get("ve") or {}) for p in s["pasos"] if isinstance((p.get("ve") or {}).get("cita"), str)]
        ve_citas += [p["ve"]["persona"] for p in s["pasos"] if isinstance((p.get("ve") or {}).get("persona"), dict)
                     and isinstance(p["ve"]["persona"].get("cita"), str)]   # ficha {"tipo": "persona", "persona": {...}}
        fichas = [it for it in items + ve_citas if it.get("cita")]

        def quien_de(c, fichas=fichas):
            nc = _n(c)
            for it in fichas:
                ni = _n(it["cita"])
                if nc and ni and (nc in ni or ni in nc):
                    q = it.get("nombre") or it.get("persona")
                    q = q.get("nombre") if isinstance(q, dict) else q
                    return q if isinstance(q, str) and q else None
            return None
        import coletillas as COL
        texto = COL.sin_exclamaciones(" ".join(p.get("di", "") for p in s["pasos"]).strip())
        defecto = next((p["ve"].get("persona") for p in s["pasos"] if (p.get("ve") or {}).get("persona")), "")
        if isinstance(defecto, dict):
            defecto = defecto.get("nombre") or defecto.get("persona") or ""
        defecto = defecto if isinstance(defecto, str) else ""
        # 20-nov-2026 (fallo real: «Es un dolor…» de Sánchez salió con el rótulo de Feijóo, el protagonista de la pieza):
        # en el largo NUNCA se atribuye una cita por defecto; si no consta quién la dice, no sale nadie.
        trs = tramos_de(texto, "", conocidas, quien_de=quien_de)
        _fondos_tramos(trs, s.get("fondos_tramos"))     # 19-dic-2026: el presentador en el sitio de la pulla
        for g in trs:
            if g["tipo"] == "Q":
                it = next((x for x in fichas if _n(x["cita"]) and (_n(g["cita"]) in _n(x["cita"]) or _n(x["cita"]) in _n(g["cita"]))), {})
                g["medio"] = fx(g["cita"]) or \
                    re.sub(r"^según\s+", "", it.get("medio") or (s.get("fuentes") or [""])[0] or "", flags=re.I)
                if it.get("cargo"):
                    cargos.setdefault(g["quien"], re.sub(r"\s*\([^)]*\)", "", it["cargo"]).strip())
                cargos.setdefault(g["quien"], _cargo_de(g["quien"], cargos))
        if trs:
            trs[-1]["seccion_fin"] = True
        tr += trs
        sec_de += [i] * len(trs)
    canon = {}
    for s_ in secs:
        for p in s_["pasos"]:
            for it in ((p.get("ve") or {}).get("items") or []) + [p.get("ve") or {}]:
                nm = it.get("nombre") if isinstance(it, dict) else None
                if isinstance(nm, str) and nm:
                    canon.setdefault(_n(nm), nm)
    for g in tr:
        if g["tipo"] == "Q":
            g["quien"] = canon.get(_n(g["quien"]), g["quien"])
            cargos.setdefault(g["quien"], _cargo_de(g["quien"], cargos))
    faltan = sin_imagen(tr)
    _ordena_lados(tr)
    total, env = locuta_tramos(tr, tmp)
    total += 1.0
    fondos, _, _ = catalogo()
    textos = [s.get("titulo", "") + ". " + " ".join(p.get("di", "") for p in s["pasos"]) for s in secs]
    f_sec = elige_fondos(textos, fondos, dia / "fondos_elegidos.json")
    # 2-dic-2026 (largo de Grada 47): como en los Shorts, el presentador puede ir en un fondo pedido por la sección
    # («fondo_presentador») y cada persona con cita en el de SU papel («fondos_quien»: sala del VAR, sala de prensa…)
    for k, s_ in enumerate(secs):
        if PERSONAJES == "Personajes" and (IMG / "Fondos" / CAMPO).exists():   # 4-dic-2026: G47, siempre a pie de campo
            f_sec[k] = IMG / "Fondos" / CAMPO
        elif s_.get("fondo_presentador") and (IMG / "Fondos" / s_["fondo_presentador"]).exists():
            f_sec[k] = IMG / "Fondos" / s_["fondo_presentador"]
    f_tr = []
    for g, k in zip(tr, sec_de):
        fq = {_n(q): f for q, f in (secs[k].get("fondos_quien") or {}).items()}.get(_n(g.get("quien", ""))) \
            if g["tipo"] == "Q" else None
        f_tr.append(IMG / "Fondos" / fq if fq and (IMG / "Fondos" / fq).exists() else f_sec[k])
    for k_, g in enumerate(tr):                        # el puente de un cruce («Y Mourinho le contesta:»): los dos siguen
        if k_ and g.get("puente"):                     # en pantalla, así que el fondo no vuelve al del presentador
            f_tr[k_] = f_tr[k_ - 1]
        if g.get("fondo") and (IMG / "Fondos" / g["fondo"]).exists():   # 19-dic-2026: «fondos_tramos» de la sección
            f_tr[k_] = IMG / "Fondos" / g["fondo"]
        for c_, f_ in (secs[sec_de[k_]].get("fondos_citas") or {}).items():   # 19-dic-2026: «fondos_citas»
            if g["tipo"] == "Q" and _n(g.get("cita") or g.get("di", "")).startswith(_n(c_)[:40]) \
                    and (IMG / "Fondos" / f_).exists():
                f_tr[k_] = IMG / "Fondos" / f_
    esc = Escena(tr, total, env, 1920, 1080, f_tr, cargos, {}, vertical=False)
    esc.rotulos = {q: c for s_ in secs for q, c in (s_.get("nombres_cortos") or {}).items() if c and _n(c) not in _n(q)}
    # 30-nov-2026: escenas de dato de cada pieza (la cifra o el documento en el sitio del presentador). Vienen en la
    # sección de episodio.json o, si el editor de cierre no las copió, en el bloque del redactor con el mismo título.
    bloques = {}
    for f in sorted((dia / "bloques").glob("*.json")):
        try:
            b_ = json.loads(f.read_text(encoding="utf-8"))
            for b in (b_ if isinstance(b_, list) else [b_]):      # los breves son una lista de bloques
                if isinstance(b, dict):
                    bloques[_tit(b.get("titulo", ""))] = b.get("escenas_dato") or []
        except (ValueError, OSError):
            pass
    escenas = []
    for k, s_ in enumerate(secs):
        lista = s_.get("escenas_dato") or bloques.get(_tit(s_.get("titulo", ""))) or []
        if lista:
            escenas += _escenas(escenas_validas(lista, fecha), [g for g, kk in zip(tr, sec_de) if kk == k])
    escenas = _junta_escenas(escenas + periodicos(tr))      # 30-nov-2026: la cita de un medio, en su recorte de periódico
    # 19-dic-2026 (prueba del largo de oro: el «papel» tapaba el globo de Endrick): en el largo las escenas van sobre la
    # narración del presentador; si llega una cita, la escena se va antes y, si empieza dentro de una cita, no sale
    citas_t = [(g["t0"], g["t1"]) for g in tr if g["tipo"] == "Q"]
    limpias = []
    for e in escenas:
        if e["tipo"] == "periodico" or any(a <= e["t0"] < b for a, b in citas_t):
            limpias.append(e) if e["tipo"] == "periodico" else print(f"AVISO: escena «{e['tipo']}» cae en una cita; no sale")
            continue
        sig = min([a for a, b in citas_t if a > e["t0"]] or [e["t1"]])
        if sig < e["t1"]:
            if sig - e["t0"] < 2.0:
                print(f"AVISO: escena «{e['tipo']}» se queda en {sig - e['t0']:.1f} s antes de una cita; no sale")
                continue
            e["t1"] = sig - 0.1
        limpias.append(e)
    escenas = limpias
    escenas = _junta_escenas(escenas + menciones(tr, escenas, esc.alto, esc._escala_video()))   # 19-dic-2026
    escenas = _sin_huecos_cortos(escenas, tr)                  # 20-dic-2026: sin parpadeos
    print("ESCENAS:", " | ".join(f"{e['tipo']} {e['t0']:.2f}-{e['t1']:.2f}" for e in escenas))
    esc.ocultos = [(e["t0"], e["t1"]) for e in escenas] + \
        [(g["t0"] - 0.32, _fin_oculto(tr, i)) for i, g in enumerate(tr) if g.get("sin_presentador")]
    golpes = _encaja_golpes(_golpes([c for s_ in secs for c in (s_.get("golpes") or [])], tr), escenas)
    # 22-dic-2026: panel de datos a la derecha; se va al llegar otro dato, una cita, una escena o el fin de la pieza
    datos = _datos([d_ for s_ in secs for d_ in (s_.get("datos") or [])], tr, fecha)
    fin_sec = sorted(g["t1"] for g in tr if g.get("seccion_fin"))
    for k_, dd in enumerate(datos):
        t0_ = dd[0]
        topes = [t0_ + 8.0] + [x[0] - 0.05 for x in datos[k_ + 1:k_ + 2]]
        topes += [g["t0"] - 0.65 for g in tr if g["tipo"] == "Q" and g["t0"] > t0_][:1]   # se ha ido antes de que entre la cita
        topes += [e["t0"] - 0.1 for e in escenas if e["t0"] > t0_][:1]
        topes += [f_ for f_ in fin_sec if f_ > t0_][:1]
        dd[1] = min(topes)
    datos = [d_ for d_ in datos if d_[1] - d_[0] >= 3.5
             and not any(e["t0"] <= d_[0] <= e["t1"] for e in escenas)]
    esc.datos_t = [(d_[0], d_[1]) for d_ in datos]
    # 22-dic-2026 (mejora 1): el PLANO VISUAL del guion: «poses» [{"desde", "pose"}] y «planos» [{"desde", "plano":
    # "cerca"|"medio"}] de cada sección; cambian en la palabra marcada (corte limpio, como un cambio de cámara)
    pal_p = _palabras_p(tr)
    esc.marcas_pose, esc.marcas_plano = [], []
    for s_ in secs:
        for m_ in s_.get("poses") or []:
            h_ = _busca(pal_p, m_.get("desde", "")) if isinstance(m_, dict) else None
            n_ = str((m_ or {}).get("pose", "")).lower().replace(" ", "_") if isinstance(m_, dict) else ""
            if h_ is not None and n_ in esc.nombres_poses:
                esc.marcas_pose.append((pal_p[h_[0]][1] - 0.15, esc.nombres_poses.index(n_)))
            elif isinstance(m_, dict):
                print(f"AVISO pose «{m_.get('pose')}» en «{m_.get('desde')}»: no la encuentro")
        for m_ in s_.get("planos") or []:
            h_ = _busca(pal_p, m_.get("desde", "")) if isinstance(m_, dict) else None
            if h_ is not None:
                esc.marcas_plano.append((pal_p[h_[0]][1] - 0.15, 1.25 if str(m_.get("plano")).lower() == "cerca" else 1.0))
    esc.marcas_pose.sort(); esc.marcas_plano.sort()
    for nom_ in ("marcas_pose", "marcas_plano"):          # 22-dic-2026: nunca dos cambios en menos de 4,5 s
        lst, ult = [], -99.0
        for m_ in getattr(esc, nom_):
            if m_[0] - ult >= 4.5:
                lst.append(m_); ult = m_[0]
        setattr(esc, nom_, lst)
    intro = bool(secs) and re.search(r"m[aá]s importante|sumario|titulares", secs[0].get("titulo", ""), re.I)
    piezas = [k_ for k_ in range(1 if intro else 0, len(secs))
              if not re.search(r"despedida|^cierre$", _tit(secs[k_].get("titulo", "")))]   # la despedida no es pieza
    # 22-dic-2026 (el usuario: arranque que enganche y que cumpla lo que promete la miniatura): el primer segundo y
    # pico, la MINIATURA a pantalla completa (se hace antes del montaje) y un acercamiento al quitarla
    portada = None
    if (dia / "miniatura.png").exists():
        try:
            portada = Image.open(dia / "miniatura.png").convert("RGBA").resize((1920, 1080), Image.LANCZOS)
        except OSError:
            portada = None
    # 2-dic-2026: en el largo el panel de barras tapaba los subtítulos (nada se solapa, NUNCA): mientras está, sin ellos
    esc.sin_sub = [(e["t0"], e["t1"]) for e in escenas if e["tipo"] in ("documento", "periodico", "barras", "duelo", "columnas")]
    # 22-dic-2026 (el ensayo lo vio): sin subtítulo debajo del arranque y de las cortinillas
    (dia / "personajes_presentador.json").write_text(json.dumps(sorted(q for q, f in esc.figs.items() if f is not None),
                                                                ensure_ascii=False), encoding="utf-8")
    t_sec = {}
    for g, k in zip(tr, sec_de):
        t_sec.setdefault(k, g["t0"])
    if portada is not None:                            # 22-dic-2026: sin subtítulo bajo el arranque y las cortinillas
        esc.sin_sub.append((0.0, ARRANQUE))
    esc.sin_sub += [(t_sec[k_] - 0.1, t_sec[k_] + 1.05) for k_ in piezas if k_ in t_sec and k_ != min(t_sec)]
    cortes = [t_sec[k] for k in sorted(t_sec)[1:]] + [g["t0"] - 0.3 for g in tr if g["tipo"] == "Q"]
    ef_l = _efectos(esc, tr, escenas, golpes, (), G.get("sfx_reales", True))
    # 22-dic-2026: golpe suave al entrar un dato, barrido en cada cortinilla y en el arranque
    ef_l += [(d_[0] + 0.05, "sfx:data-number-land:0.45") for d_ in datos]
    ef_l += [(t_sec[k_] - 0.02, "sfx:whoosh-medium-soft:0.5") for k_ in piezas if k_ in t_sec and k_ != min(t_sec)]
    if portada is not None:
        ef_l += [(0.0, "sfx:impact-medium-hard:0.5"), (ARRANQUE - 0.15, "sfx:whoosh-fast-soft:0.45")]
    musica.mezcla(tmp / "voz.wav", tmp / "audio.wav", 0.0, 1.0, [],   # 19-dic-2026: los efectos del Short de oro
                  efectos=ef_l, con_sintonia=True)
    fl, ft = fuente("Inter-Black.ttf", 34), fuente("Inter-Black.ttf", 30)
    marca = "GRADA 47" if PERSONAJES == "Personajes" else "EL HOYFORMATIVO"   # 2-dic-2026: largo de Grada 47
    lw = int(fl.getlength(marca))
    marc = marcador_semana(fecha) if PERSONAJES == "Personajes" else None   # 22-dic-2026: marcador de Grada 47

    def encabezado(fr, t):
        if portada is not None and t < ARRANQUE:      # 22-dic-2026: el arranque, la miniatura
            a_ = min(1.0, (ARRANQUE - t) / 0.2)
            k_ = 1.0 + 0.04 * (t / ARRANQUE)
            im_ = portada.resize((int(1920 * k_), int(1080 * k_)), Image.BILINEAR)
            im_ = im_.crop(((im_.width - 1920) // 2, (im_.height - 1080) // 2,
                            (im_.width - 1920) // 2 + 1920, (im_.height - 1080) // 2 + 1080))
            if a_ < 1:
                im_.putalpha(int(255 * a_))
            fr.alpha_composite(im_)
            if a_ >= 1:
                return
        for e in escenas:                               # 30-nov: escena de dato (cifra o documento)
            if e["t0"] <= t <= e["t1"]:
                _dibuja_escena(fr, e, t, 1920, 1080)
        for d0, d1, im, _d in datos:                    # 22-dic-2026: el dato de la frase, a la derecha
            if d0 <= t <= d1:
                a_ = min(1.0, (t - d0) / 0.25, max(0.0, (d1 - t) / 0.2))
                im_ = im if a_ >= 1 else im.copy()
                if a_ < 1:
                    im_.putalpha(im.getchannel("A").point(lambda v, a=a_: int(v * a)))
                fr.alpha_composite(im_, (980 + int((1 - a_) * 60), 250))
        for g0, g1, im in golpes:                       # 19-dic-2026: los golpes del Short de oro, también en el largo
            if g0 <= t <= g1:
                _golpe_en(fr, im, g0, g1, t, 112, cx=1250)  # 22-dic-2026: arriba, bajo la marca y sin salirse
        for k_ in piezas:                               # 22-dic-2026: cortinilla de 1 s al empezar cada pieza
            if k_ in t_sec and k_ != min(t_sec) and t_sec[k_] - 0.05 <= t <= t_sec[k_] + 1.0:
                a_ = min(1.0, (t - t_sec[k_] + 0.05) / 0.12, (t_sec[k_] + 1.0 - t) / 0.15)
                _cortinilla(fr, piezas.index(k_) + 1, len(piezas), secs[k_].get("titulo", ""), max(0.0, a_), t - t_sec[k_])
        d = ImageDraw.Draw(fr)
        d.rounded_rectangle((1920 - lw - 76, 36, 1920 - 40, 96), 14, fill=ROJO + (235,))
        d.text((1920 - lw - 58, 44), marca, font=fl, fill="white")
        if marc and not any(g0 <= t <= g1 for g0, g1, _ in golpes) \
                and not any(c0 <= t <= c1 + 0.1 for c0, c1 in [(t_sec[k_] - 0.05, t_sec[k_] + 1.0) for k_ in piezas if k_ in t_sec and k_ != min(t_sec)]):
            # 22-dic-2026: marcador de polémicas de la semana (Grada 47); se aparta mientras hay un golpe o una cortinilla
            fm1, fm2 = fuente("Inter-Black.ttf", 20), fuente("Inter-Black.ttf", 30)
            txt_ = f"MADRID {marc[0]}  ·  BARÇA {marc[1]}"
            wm = int(max(fm2.getlength(txt_), fm1.getlength("POLÉMICAS DE LA SEMANA"))) + 40
            d.rounded_rectangle((1920 - 40 - wm, 104, 1920 - 40, 184), 12, fill=(10, 14, 28, 225))
            d.text((1920 - 40 - wm + 20, 112), "POLÉMICAS DE LA SEMANA", font=fm1, fill=AMARILLO)
            d.text((1920 - 40 - wm + 20, 140), txt_, font=fm2, fill="white")
        k = max([s for s, t0 in t_sec.items() if t0 - 0.3 <= t] or [0])
        # 22-dic-2026 (el usuario: «no se sabe de qué se está hablando»): el TEMA de la pieza, grande y fijo abajo a la
        # izquierda durante toda la pieza, como el rótulo de un telediario («tema» de la sección o su título)
        tema = (secs[k].get("tema") or re.sub(r"^\s*\d+\s*/\s*", "", secs[k].get("titulo") or "")).upper()
        en_corti = any(t_sec[k_] - 0.05 <= t <= t_sec[k_] + 1.0 for k_ in piezas if k_ in t_sec and k_ != min(t_sec))
        if tema and k in piezas and not en_corti and not any(e["t0"] <= t <= e["t1"] and e["tipo"] in ("documento", "periodico")
                                                             for e in escenas):
            tam_t = 46
            while tam_t > 28 and fuente("Inter-Black.ttf", tam_t).getlength(tema) > 640:   # no llega al subtítulo
                tam_t -= 2
            fT, fA = fuente("Inter-Black.ttf", tam_t), fuente("Inter-Black.ttf", 22)
            wT = int(fT.getlength(tema)) + 56
            y_t = 1080 - 150
            d.rounded_rectangle((40, y_t - 34, 40 + 150, y_t + 2), 8, fill=AMARILLO + (255,))
            d.text((54, y_t - 31), f"PIEZA {piezas.index(k) + 1:02d}", font=fA, fill=(10, 14, 28))
            d.rounded_rectangle((40, y_t, 40 + wT, y_t + tam_t + 34), 10, fill=ROJO + (245,))
            d.text((68, y_t + 15), tema, font=fT, fill="white")
        if piezas:                                      # 22-dic-2026: barra de progreso de las piezas
            fb = fuente("Inter-Black.ttf", 22)
            x0, y0, wseg, gap = 40, 52, 150, 10
            fin_ = total - 0.5
            for j_, k_ in enumerate(piezas):
                a0 = t_sec.get(k_, 0.0)
                a1 = t_sec.get(piezas[j_ + 1], fin_) if j_ + 1 < len(piezas) else fin_
                q = 0.0 if t < a0 else 1.0 if t >= a1 else (t - a0) / max(0.1, a1 - a0)
                xs = x0 + j_ * (wseg + gap)
                d.rounded_rectangle((xs, y0, xs + wseg, y0 + 12), 6, fill=(255, 255, 255, 90))
                if q > 0:
                    d.rounded_rectangle((xs, y0, xs + max(12, int(wseg * q)), y0 + 12), 6, fill=AMARILLO + (255,))
                d.text((xs, y0 + 18), f"{j_ + 1:02d}", font=fb, fill=(255, 255, 255) if t >= a0 else (170, 176, 195))

    # tiempos de cada sección (capítulos de la descripción)
    (dia / "capitulos.json").write_text(json.dumps([{"t": round(t_sec[k], 1), "titulo": secs[k].get("titulo", "")}
                                                     for k in sorted(t_sec)], ensure_ascii=False), encoding="utf-8")
    out = dia / "episodio.mp4"
    if os.environ.get("EH_ENSAYO", "1") == "1" and not os.environ.get("EH_SOLO_FOTOGRAMAS"):
        _ensayo_largo(dia, esc, encabezado, escenas, datos, golpes, tr, t_sec, piezas)   # 22-dic-2026: supervisión previa
    t_ini = time.time()
    _render(esc, total, out, tmp / "audio.wav", encabezado)
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)
    avisa_sin_imagen(fecha, "Vídeo largo", faltan)
    print(f"LARGO (presentador): {total:.1f} s -> {out} en {(time.time() - t_ini) / 60:.1f} min")


if __name__ == "__main__":
    if sys.argv[1] == "catalogo":
        fo, po, pl = catalogo()
        print(f"fondos: {[f.stem for f in fo]}\nposes del presentador: {len(po)}\npolíticos: "
              f"{ {k: [p.name for p in v] for k, v in pl.items()} }")
    elif sys.argv[2] == "largo":
        largo(sys.argv[1])
    else:
        short(sys.argv[1], int(sys.argv[2]))
