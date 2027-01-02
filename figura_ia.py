"""FIGURA DE UN PERSONAJE QUE FALTA, CON IA (28-nov-2026). El usuario: «para recrear al personaje puedes usar cualquier
foto, no hace falta que sea libre. Y puedes usar ChatGPT»; y tras la prueba con Alfredo Duro: «perfecto. Cuando falte una
imagen haz lo mismo y la guardas».

Cuando una cita es de alguien sin figura en el catálogo (Imagenes/Políticos o futbol/imagenes/Personajes):
  1) busca fotos reales de la persona (Bing Imágenes; cualquier foto vale, solo sirve para el parecido) y se queda con las
     que traen el apellido en el título y UNA cara clara y grande (OpenCV);
  2) pide a OpenAI (gpt-image-2, /images/edits) una figura de cuerpo entero con esas fotos + 2 figuras del catálogo como
     modelo de estilo (encuadre, luz, fondo negro);
  3) le quita el fondo (rembg, isnet-general-use) y la guarda en <catálogo>/IA/NombreApellido.png (el original con fondo en
     <catálogo>/IA/_originales/), y la manda por Telegram para que el usuario la vea (si no le gusta, se borra y ya).
Solo con nombre y apellido (con un apellido suelto se podría dibujar a otra persona). Lo que falla se apunta en
archivo/figuras_ia.json y no se reintenta el mismo día. EH_SIN_FIGURA_IA=1 lo desactiva.
Gemini 2.5 Flash Image no sirve sin facturación (cuota 0) y FLUX.2 klein de Cloudflare bloquea a personas reales.
Uso: python figura_ia.py "Nombre Apellido" [catálogo]              (catálogo: Imagenes/Políticos por defecto)
     python figura_ia.py "Nombre" destino_dir foto1 [foto2] --estilo fig1.png fig2.png   (a mano, con fotos dadas)"""
from __future__ import annotations

import base64
import html
import io
import json
import os
import re
import sys
import time
import unicodedata
from pathlib import Path

import requests
from PIL import Image

RAIZ = Path(__file__).parent
REGISTRO = RAIZ / "archivo" / "figuras_ia.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36",
      "Accept-Language": "es-ES,es;q=0.9"}
# modelos de estilo por catálogo (un hombre y una mujer si se puede); si no existen, las dos figuras más grandes
ESTILO = {"Políticos": ["Nuevas/a/PedroSanchez.png", "Nuevas/a/recortadas/IsabelDiazAyuso.png"],
          "Personajes": ["JosepPedrerol.png", "JoseAlvarez.png"]}
PROMPT = ("The first {nf} image(s) are photos of the same real person, {nombre}. The last {ne} images are STYLE references: "
          "full-body figures of other public figures on a plain black background. Create a full-body image of the person from "
          "the photos, standing, head to shoes, with exactly the same look, realism, framing, soft studio lighting and plain "
          "pure black background as the style references. Keep the face faithful to the photos (features, hair, beard, "
          "glasses, age). Outfit: {ropa}. Natural relaxed pose, one hand slightly raised as if speaking, confident expression. "
          "Do not copy the faces of the style references. No text, no logos.")
ROPA = "the kind of clothes this person usually wears in public, as in the photos, without logos"


def ropa_futbol(equipo, portero=False):
    """30-nov-2026 (el usuario: «los futbolistas, vestidos de futbolista con su equipación real; aunque no lleve escudo, sí
    sus colores reales»): la equipación de su club, con sus colores y su diseño reales, sin escudo, marca ni patrocinador."""
    prenda = ("the goalkeeper kit of {e} (goalkeeper shirt, shorts, socks and goalkeeper gloves)" if portero else
              "the current home football kit of {e} (shirt, shorts and socks)")
    return (prenda.format(e=equipo) + " with exactly the real colours and design of that kit, but WITHOUT club crest, "
            "sponsor, brand logos or numbers; football boots")


def _n(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def _png(im_o_ruta, w=1024):
    im = Image.open(im_o_ruta) if not isinstance(im_o_ruta, Image.Image) else im_o_ruta
    im.thumbnail((w, w))
    if im.mode == "RGBA":
        f = Image.new("RGB", im.size, (0, 0, 0))
        f.paste(im, mask=im.getchannel("A"))
        im = f
    b = io.BytesIO()
    im.convert("RGB").save(b, "PNG")
    return b.getvalue()


def _cara(im):
    """Tamaño relativo de la cara si hay UNA sola cara clara; None si no hay o hay varias."""
    import cv2
    import numpy as np
    from miniatura import YUNET, YUNET_URL               # YuNet (OpenCV 5 ya no trae los Haar)
    if not YUNET.exists():
        YUNET.parent.mkdir(parents=True, exist_ok=True)
        YUNET.write_bytes(requests.get(YUNET_URL, timeout=60).content)
    im = im.convert("RGB")
    im.thumbnail((1024, 1024))
    bgr = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    det = cv2.FaceDetectorYN.create(str(YUNET), "", (bgr.shape[1], bgr.shape[0]), 0.8)
    _, caras = det.detect(bgr)
    if caras is None:
        return None
    grandes = [c for c in caras if c[2] / bgr.shape[1] >= 0.04]   # las caras diminutas del fondo no cuentan
    if len(grandes) != 1:
        return None
    return grandes[0][2] / bgr.shape[1]


def _fotos_noticias(nombre, fecha, maximo=6):
    """19-dic-2026 (auditoría: Bing ya no da fotos útiles desde el servidor): la imagen principal (og:image) de las
    noticias del día que nombran a la persona; en una noticia sobre alguien suele ser su cara. Los dos canales."""
    if not fecha:
        return []
    ape = _n(nombre.split()[-1])
    urls = []
    for f in sorted((RAIZ / "dia").glob(f"{fecha}*/articulos/*.txt")):
        try:
            txt = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        m = re.search(r"^ENLACE:\s*(\S+)", txt, re.M)
        tit = re.search(r"^TITULAR:\s*(.+)$", txt, re.M)
        # SOLO si sale en el TITULAR: en una noticia sobre otro, la foto principal sería la cara del otro
        if m and tit and ape in _n(tit.group(1)).split():
            urls.append(m.group(1))
    fotos = []
    for u in list(dict.fromkeys(urls))[:maximo * 2]:
        try:
            h = requests.get(u, headers=UA, timeout=20).text
            m = re.search(r'<meta[^>]+(?:property|name)=["\']og:image["\'][^>]+content=["\']([^"\']+)', h) or \
                re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']og:image', h)
            if m:
                fotos.append(html.unescape(m.group(1)))
        except requests.RequestException:
            continue
        if len(fotos) >= maximo:
            break
    return fotos


def _foto_wiki(nombre):
    """La foto de SU artículo de Wikipedia (es, en): la referencia más fiable de quién es."""
    for lang in ("es", "en"):
        try:
            j = requests.get(f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{nombre.replace(' ', '_')}",
                             headers={"User-Agent": "GradaBot/1.0 (canal de noticias)"}, timeout=20).json()
            u = (j.get("originalimage") or {}).get("source")
            if u and _n(nombre.split()[0]) in _n(j.get("title", "")) and _n(nombre.split()[-1]) in _n(j.get("title", "")):
                im = Image.open(io.BytesIO(requests.get(u, headers={"User-Agent": "GradaBot/1.0"}, timeout=30).content)).convert("RGB")
                if _huella(im) is not None:
                    return u, im
        except Exception:
            continue
    return None


def busca_fotos(nombre, n=2, contexto="", fecha=None):
    """27-dic-2026 (fallo real: «Rebeca Torró» trajo fotos del futbolista Lucas Torró): la foto de su Wikipedia manda; las demás solo
    valen si son la MISMA cara. Sin Wikipedia, las que haya tienen que parecerse entre sí."""
    ref, otras = _foto_wiki(nombre), _busca_fotos(nombre, n + 2, contexto, fecha)
    if ref:
        return ([ref] + [(u, im) for u, im in otras if u.split("?")[0] != ref[0].split("?")[0] and parecido(im, [ref[1]]) >= 0.4])[:n]
    if len(otras) < 2:
        return otras
    grupos = [[(u, im)] + [(u2, i2) for u2, i2 in otras if u2 != u and parecido(i2, [im]) >= 0.4] for u, im in otras]
    mejor = max(grupos, key=len)
    if len(mejor) < 2:
        raise RuntimeError("las fotos encontradas son de personas distintas: no se sabe cuál es")
    return mejor[:n]


def _busca_fotos(nombre, n=2, contexto="", fecha=None):
    """Fotos reales de la persona (PIL), las de cara más grande primero."""
    ape = _n(nombre.split()[-1])
    vistos, buenas = set(), []
    for url in _fotos_noticias(nombre, fecha):           # 19-dic-2026: primero, las fotos de las noticias del día
        if url in vistos:
            continue
        vistos.add(url)
        try:
            im = Image.open(io.BytesIO(requests.get(url, headers=UA, timeout=20).content)).convert("RGB")
        except Exception:
            continue
        c = _cara(im) if min(im.size) >= 300 else None
        if c and c >= 0.04:                             # una sola cara clara (si salen varias, no vale: ¿cuál es?)
            buenas.append((c, url, im))
        if len(buenas) >= n:
            break
    # 29-nov-2026: Bing devuelve poco con una sola consulta (Soto Grado, Figueroa, José Ángel Sánchez): varias consultas
    partes = nombre.split()
    qs = [nombre, f"{nombre} {contexto}".strip(), f"{' '.join(partes[1:])} {contexto}".strip(), f"{nombre} foto"]
    for q in dict.fromkeys(q for q in qs if q):
        try:
            # 30-nov-2026: sin «form»/«first», Bing a veces devuelve una página con 1-2 imágenes (Konaté, Sivera)
            r = requests.get("https://www.bing.com/images/search", params={"q": q, "form": "HDRSC2", "first": "1"},
                             headers=UA, timeout=25)
        except requests.RequestException:
            continue
        t = html.unescape(r.text)
        for url, tit in zip(re.findall(r'"murl":"(.*?)"', t), re.findall(r'"t":"(.*?)"', t)):
            if url in vistos or ape not in _n(tit) or _n(partes[0]) not in _n(tit):   # nombre Y apellido
                continue
            vistos.add(url)
            try:
                d = requests.get(url, headers=UA, timeout=20)
                im = Image.open(io.BytesIO(d.content)).convert("RGB")
            except Exception:
                continue
            if min(im.size) < 300:
                continue
            c = _cara(im)
            if c and c >= 0.06:
                buenas.append((c, url, im))
            if len(buenas) >= n + 3 or len(vistos) >= 25:
                break
        if len(buenas) >= n:
            break
    if len(buenas) < n:                                  # 29-nov-2026: Bing a veces devuelve basura; foto libre de Wikipedia
        urls = []
        for lang in ("es", "en"):
            try:
                j = requests.get(f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{nombre.replace(' ', '_')}",
                                 headers={"User-Agent": "GradaBot/1.0 (canal de noticias)"}, timeout=20).json()
                urls.append((j.get("originalimage") or {}).get("source"))
            except Exception:
                continue
        # 19-dic-2026 (auditoría): desde el servidor Bing devuelve resultados basura y DuckDuckGo lo bloquea; Wikimedia
        # Commons (fotos libres, búsqueda por nombre) rescata a periodistas y políticos que antes fallaban
        try:
            j = requests.get("https://commons.wikimedia.org/w/api.php", params={
                "action": "query", "format": "json", "generator": "search", "gsrsearch": f'"{nombre}"',
                "gsrnamespace": 6, "gsrlimit": 10, "prop": "imageinfo", "iiprop": "url", "iiurlwidth": 1600},
                headers={"User-Agent": "GradaBot/1.0 (canal de noticias)"}, timeout=20).json()
            for pg in sorted((j.get("query") or {}).get("pages", {}).values(), key=lambda x: x.get("index", 99)):
                if ape in _n(pg.get("title", "")) and pg.get("imageinfo"):
                    urls.append(pg["imageinfo"][0].get("thumburl") or pg["imageinfo"][0].get("url"))
        except Exception:
            pass
        for url in urls:
            try:
                if not url or url.split("?")[0] in vistos:
                    continue
                vistos.add(url.split("?")[0])
                im = Image.open(io.BytesIO(requests.get(url, headers={"User-Agent": "GradaBot/1.0"}, timeout=30).content)).convert("RGB")
                c = _cara(im)
                if c:
                    buenas.append((max(c, 0.06), url, im))
            except Exception:
                continue
    buenas.sort(key=lambda x: -x[0])
    return [(u, im) for _, u, im in buenas[:n]]


def _estilo(cat):
    rutas = [cat / r for r in ESTILO.get(cat.name, []) if (cat / r).exists()]
    if len(rutas) < 2:
        todas = [p for p in cat.rglob("*.png") if "IA" not in p.relative_to(cat).parts]
        todas = [p for p in todas if Image.open(p).mode == "RGBA"]
        rutas = sorted(todas, key=lambda p: -Image.open(p).size[1])[:2]
    return rutas


def genera(nombre, fotos, estilo, n=1, ropa=ROPA):
    """Llama a gpt-image-2 con las fotos (rutas o PIL) y los modelos de estilo. Devuelve imágenes PIL."""
    import imagen_fondo
    key = imagen_fondo.clave_openai()
    prompt = PROMPT.format(nf=len(fotos), ne=len(estilo), nombre=nombre, ropa=ropa)
    if not key:                                        # 26-dic-2026: El Hoyformativo no usa OpenAI -> Gemini en Vertex
        # 27-dic-2026: SIN figuras de muestra (Gemini copió la cara de la muestra, Sánchez, en vez de la de Albiol)
        prompt = (f"The image(s) are photos of the same real person, {nombre}. Create a full-body image of THIS person, "
                  "standing, head to shoes, on a plain pure black background, photorealistic, soft studio lighting. Keep "
                  "the face faithful to the photos (features, hair, beard, glasses, age). "
                  f"Outfit: {ropa}. Natural relaxed pose, one hand slightly raised as if speaking, confident expression. "
                  "No text, no logos.")
        return [_vertex(prompt, list(fotos)) for _ in range(n)]
    r = requests.post("https://api.openai.com/v1/images/edits", headers={"Authorization": f"Bearer {key}"}, timeout=500,
                      data={"model": "gpt-image-2", "prompt": prompt, "size": "1024x1536", "quality": "high", "n": str(n)},
                      files=[("image[]", (f"r{i}.png", _png(p), "image/png")) for i, p in enumerate([*fotos, *estilo])])
    if not r.ok:
        raise RuntimeError(f"OpenAI no la genera: HTTP {r.status_code} "
                           f"{(r.json().get('error') or {}).get('message', '')[:160] if r.content else ''}")
    return [Image.open(io.BytesIO(base64.b64decode(d["b64_json"]))) for d in r.json()["data"]]


def _vertex(prompt, imagenes, modelo="gemini-2.5-flash-image"):
    """26-dic-2026 (el usuario: Maíllo hablaba en el Short y no salía su personaje; El Hoyformativo no puede usar OpenAI):
    la misma figura con Gemini Image en Vertex AI, pagado con el crédito gratuito de Google Cloud (VERTEX_API_KEY,
    proyecto VERTEX_PROYECTO; la clave nunca se imprime).
    2-ene-2027: NO es gratis, Google lo cobra; solo con permiso (pago_google.py)."""
    import pago_google
    pago_google.exige("figura")
    kv = dict(l.split("=", 1) for l in (RAIZ / ".env").read_text(encoding="utf-8").splitlines()
              if "=" in l and not l.startswith("#"))
    k, proy = kv["VERTEX_API_KEY"].strip(), kv["VERTEX_PROYECTO"].strip()
    partes = [{"inlineData": {"mimeType": "image/png", "data": base64.b64encode(_png(im)).decode()}} for im in imagenes]
    u = (f"https://aiplatform.googleapis.com/v1/projects/{proy}/locations/global/publishers/google/models/"
         f"{modelo}:generateContent")
    r = requests.post(u, params={"key": k}, timeout=500, json={
        "contents": [{"role": "user", "parts": [*partes, {"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE", "TEXT"], "imageConfig": {"aspectRatio": "2:3"}}})
    if not r.ok:
        raise RuntimeError(f"Gemini (Vertex) no la genera: HTTP {r.status_code} {r.text[:160]}")
    for c in r.json().get("candidates", []):
        for pt in c.get("content", {}).get("parts", []):
            if "inlineData" in pt:
                return Image.open(io.BytesIO(base64.b64decode(pt["inlineData"]["data"])))
    raise RuntimeError(f"Gemini (Vertex) sin imagen: {str(r.json().get('candidates', [{}])[0].get('finishReason', ''))[:80]}")


CARAS = RAIZ / "cache" / "modelos"                       # YuNet y SFace (OpenCV Zoo, MIT / Apache 2.0), en local
CARA_OK = 0.55       # coseno de SFace; medido el 27-dic-2026: las 18 buenas, 0,69-0,94; la falsa de Albiol, 0,30


def _huella(im):
    """La huella de la cara más grande de la imagen (o None)."""
    import cv2
    import numpy as np
    im = im if isinstance(im, Image.Image) else Image.open(im)
    if im.mode == "RGBA":
        f = Image.new("RGB", im.size, (90, 90, 90)); f.paste(im, mask=im.getchannel("A")); im = f
    im = im.convert("RGB")
    k = 1400 / max(im.size)
    if k < 1:
        im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    a = np.asarray(im)[..., ::-1].copy()
    det = cv2.FaceDetectorYN.create(str(CARAS / "face_detection_yunet_2023mar.onnx"), "", (a.shape[1], a.shape[0]), 0.7)
    _, caras = det.detect(a)
    if caras is None or not len(caras):
        return None
    rec = cv2.FaceRecognizerSF.create(str(CARAS / "face_recognition_sface_2021dec.onnx"), "")
    return rec.feature(rec.alignCrop(a, max(caras, key=lambda c: c[2] * c[3]))).flatten()


def parecido(im, otras):
    """Parecido (coseno, -1 a 1) de la cara de «im» con la que más se parezca de «otras»; -1 si no hay cara."""
    import numpy as np
    h = _huella(im)
    hs = [x for x in (_huella(o) for o in otras) if x is not None]
    if h is None or not hs:
        return -1.0
    return max(float(h @ x / (np.linalg.norm(h) * np.linalg.norm(x))) for x in hs)


def comprueba_cara(im, fotos, estilo=()):
    """27-dic-2026 (fallo real: la figura de Xavier García Albiol salió con la cara de Pedro Sánchez, que iba de muestra
    de estilo, y su cita se montó con ella): la figura tiene que ser la persona de SUS fotos. Si no, error."""
    p, e = parecido(im, fotos), parecido(im, estilo) if estilo else -1.0
    if p < CARA_OK or e >= p:
        raise RuntimeError(f"la cara no es la suya (parecido {p:.2f} con sus fotos, {e:.2f} con la muestra de estilo)")
    return p


def _registro():
    try:
        return json.loads(REGISTRO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def crea(nombre, cat=None, fecha=None, contexto="", ropa=None):
    """Crea, recorta, guarda y avisa. Devuelve la ruta de la figura o None (y por qué, en el registro)."""
    if os.environ.get("EH_SIN_FIGURA_IA") == "1":
        return None
    cat = Path(cat or RAIZ / "Imagenes" / "Políticos")
    nombre = " ".join(nombre.split())
    if len(nombre.split()) < 2:
        return None                                     # apellido suelto: podría ser otra persona
    # 19-dic-2026 (auditoría): «Fiscalía Provincial de Barcelona», «Consejo Superior de Deportes» o «PP y Vox» no son
    # personas: se intentaba hacerles una cara. Instituciones, partidos y medios van con su rol o con el presentador.
    if re.search(r"^(fiscal[ií]a|consejo|federaci[oó]n|club|ministerio|gobierno|tribunal|juzgado|audiencia|partido|"
                 r"comit[eé]|liga|asociaci[oó]n|sindicato|fuentes?|persona|dirigente|portavoz|el |la |los |las |fc |cf |cd |ud |sd |rcd |real madrid|atl[eé]tico|athletic|partido )|\by\b|\bde (barcelona|madrid|"
                 r"espa[nñ]a|deportes)\b", nombre.lower()):
        return None
    reg = _registro()
    hoy = time.strftime("%Y-%m-%d")
    previo = reg.get(nombre, {})
    if previo.get("estado") != "hecha" and previo.get("fecha") == hoy:
        return None                                     # ya falló hoy
    base = re.sub(r"[^\wÁÉÍÓÚÑáéíóúñü]", "", nombre.title().replace(" ", ""))
    destino = cat / "IA" / f"{base}.png"
    if destino.exists():
        return destino
    entrada = {"fecha": hoy, "catalogo": str(cat.relative_to(RAIZ)) if cat.is_relative_to(RAIZ) else str(cat)}
    try:
        fotos = busca_fotos(nombre, 2, contexto, fecha=fecha or hoy)
        entrada["fotos"] = [u for u, _ in fotos]
        if not fotos:
            raise RuntimeError("no encuentro fotos con su cara clara")
        caras_f, est = [f for _, f in fotos], _estilo(cat)
        for vuelta in range(3):                         # tres intentos (a veces responde en blanco); si la cara no es la suya, no hay figura
            try:
                im = genera(nombre, caras_f, est, ropa=ropa or ROPA)[0]
                entrada["parecido"] = round(comprueba_cara(im, caras_f, est), 2)
                break
            except RuntimeError as ex:
                print(f"figura IA de {nombre}: {ex}")
                if vuelta == 2:
                    raise
        (cat / "IA" / "_originales").mkdir(parents=True, exist_ok=True)
        im.save(cat / "IA" / "_originales" / f"{base}.png")
        from rembg import new_session, remove
        remove(im.convert("RGB"), session=new_session("isnet-general-use")).save(destino)
        entrada.update(estado="hecha", figura=str(destino.relative_to(RAIZ)) if destino.is_relative_to(RAIZ) else str(destino))
        print(f"figura IA: {nombre} -> {destino}")
    except Exception as e:
        entrada.update(estado="fallida", motivo=str(e)[:200])
        print(f"figura IA de {nombre}: {e}")
        destino = None
    reg[nombre] = entrada
    REGISTRO.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        import notifica
        if destino:
            notifica.manda_foto(fecha or hoy, cat / "IA" / "_originales" / f"{base}.png",
                                f"🖼️ Faltaba la imagen de {nombre}: la he hecho con IA a partir de sus fotos y la he "
                                f"guardado en {destino.relative_to(RAIZ) if destino.is_relative_to(RAIZ) else destino}. "
                                f"Si no se parece, dímelo y la quito.")
        else:
            notifica.aviso(fecha or hoy, f"🖼️ Falta la imagen de {nombre} y no he podido hacerla con IA "
                                         f"({entrada.get('motivo', '')[:120]}). Su cita la lee el presentador.")
    except (SystemExit, Exception) as e:
        print(f"(Telegram: {e})")
    return destino


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--estilo" in a:                                 # a mano: nombre destino fotos... --estilo f1 f2
        i = a.index("--estilo")
        nombre, dest, fotos, est = a[0], Path(a[1]), a[2:i], a[i + 1:i + 3]
        dest.mkdir(parents=True, exist_ok=True)
        for k, im in enumerate(genera(nombre, fotos, est, n=2), 1):
            f = dest / f"{nombre.replace(' ', '')}_ia_{k}.png"
            im.save(f)
            print(f"hecha: {f}")
    else:
        print(crea(a[0], a[1] if len(a) > 1 else None))
