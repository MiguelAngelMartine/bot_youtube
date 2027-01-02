"""FONDO FOTOGRÁFICO PARA LA MINIATURA TEMÁTICA (11-nov-2026, el usuario: «para ganar calidad en las miniaturas, que
las haga Gemini»). Genera la imagen de fondo de la miniatura temática, como la de la referencia del director (una mano
votando, una silueta con pancarta...): fotográfica, SIN personas reales reconocibles y SIN texto (el titular lo pone
miniatura.py, literal y sin faltas).
1) Gemini (gemini-2.5-flash-image) si la cuenta tiene facturación activada (la cuota gratuita de imágenes es 0);
2) si no, FLUX.1 schnell en Cloudflare (gratis), en estilo fotográfico.
Uso: from imagen_fondo import genera; genera(descripcion_en_ingles, destino)"""
from __future__ import annotations

import base64
from pathlib import Path

import requests

RAIZ = Path(__file__).parent
REGLAS = ("photorealistic editorial news photograph, dramatic cinematic lighting, shallow depth of field, high detail, "
          "16:9; no identifiable real people (only hands, silhouettes, people from behind or out of focus), "
          "no text, no letters, no logos, no flags with text. Scene: ")


def vetado(nombre="", descripcion=""):
    """26-dic-2026 (el usuario: «el fondo de Europa con todas las banderas es muy feo; quítalo de la biblioteca y que no se
    vuelva a usar»): True si el fondo está en archivo/fondos_vetados.json (por nombre, sin el «-N» de las variantes, o
    por un patrón de su nombre o descripción). Ni se lista en el catálogo ni se genera."""
    import json
    import re
    try:
        v = json.loads((RAIZ / "archivo" / "fondos_vetados.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    base = re.sub(r"(-\d+)?\.(png|jpe?g|webp)$", "", Path(str(nombre)).name, flags=re.I).strip().lower()
    if base and base in {n.lower() for n in v.get("nombres", [])}:
        return True
    texto = f"{Path(str(nombre)).name} {descripcion}".lower()
    return any(re.search(pt, texto) for pt in v.get("patrones", []))


def es_g47():
    """12-dic-2026 (el usuario: «tienes créditos para las imágenes; importante: utilízalos solo con el canal G47»): OpenAI
    solo se usa en Grada 47 (la jornada de fútbol, una fecha «-futbol» o el catálogo futbol/imagenes)."""
    import os
    import sys
    return "futbol" in os.environ.get("EH_IMAGENES", "") or any("futbol" in str(a) for a in sys.argv)


def clave_openai():
    """La clave de OpenAI del .env (nunca se imprime). Vacía fuera de Grada 47 (es_g47)."""
    if not es_g47():
        return ""
    return dict(l.split("=", 1) for l in (RAIZ / ".env").read_text().splitlines()
                if "=" in l and not l.strip().startswith("#")).get("OPENAI_API_KEY", "").strip().strip('"')


def _openai(prompt, destino, size="1536x1024"):
    # 19-dic-2026 (el usuario: «los fondos con medios gratuitos para todos los canales; OpenAI solo se usa en G47 para
    # crear los personajes que no tengan imagen en la biblioteca»): fondos y miniaturas NUNCA gastan OpenAI (sigue en
    # Gemini/FLUX). Las figuras las genera figura_ia.genera, que no pasa por aquí.
    return False
    import base64
    key = clave_openai()                               # 12-dic-2026: solo Grada 47
    if not key:
        return False
    r = requests.post("https://api.openai.com/v1/images/generations", headers={"Authorization": f"Bearer {key}"}, timeout=180,
                      json={"model": "gpt-image-2", "prompt": prompt, "size": size, "quality": "medium", "n": 1})
    if not r.ok:                                        # p. ej. safety_violations=[political]: lo coge FLUX
        print(f"  (OpenAI no genera: {r.json().get('error', {}).get('message', r.status_code)[:90]})")
        return False
    Path(destino).write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
    return True


def miniatura_openai(gancho, contexto, destino, hueco=False):
    """13-nov-2026 (decisión del usuario): la miniatura la hace OpenAI como PRIMERA opción, con el texto gancho ya
    incrustado. Prompt exacto del usuario. `destino` queda en 1280x720. Devuelve True si OpenAI la generó, False si no
    (entonces la hace miniatura.py con el titular sobre una imagen)."""
    import base64
    import io

    from PIL import Image, ImageOps
    return False                                       # 18/19-dic-2026: miniaturas sin OpenAI (ver _openai)
    key = clave_openai()                               # 12-dic-2026: solo Grada 47
    if not key:
        return False
    gancho = gancho.strip().strip("«»\"“”'").strip()     # 17-nov: el titular ya trae «»; sin esto salían ««…»»
    prompt = (f"genera una miniatura para un vídeo de YouTube con el texto: «{gancho}» con un fondo acorde con el "
              f"contexto de la noticia y sin caras de personas")
    if hueco:                                              # 17-nov-2026: luego se integra la foto de quien lo dice
        prompt += (". IMPORTANTE: coloca el texto en los DOS TERCIOS IZQUIERDOS de la imagen y deja el TERCIO DERECHO "
                   "libre (solo fondo, sin texto ni objetos importantes): ahí irá después la foto de la persona que dice la frase")
    if contexto:
        prompt += f". Contexto de la noticia (solo para el fondo, no lo escribas): {contexto.strip()[:600]}"
    try:
        r = requests.post("https://api.openai.com/v1/images/generations", headers={"Authorization": f"Bearer {key}"},
                          timeout=200, json={"model": "gpt-image-2", "prompt": prompt, "size": "1536x1024",
                                             "quality": "medium", "n": 1})
    except requests.RequestException as e:
        print(f"  (OpenAI miniatura falla: {type(e).__name__})")
        return False
    if not r.ok:                                           # p. ej. contenido político: lo hace miniatura.py
        print(f"  (OpenAI no hace la miniatura: {r.json().get('error', {}).get('message', r.status_code)[:90]})")
        return False
    im = Image.open(io.BytesIO(base64.b64decode(r.json()["data"][0]["b64_json"]))).convert("RGB")
    ImageOps.fit(im, (1280, 720), Image.LANCZOS).save(destino, quality=92)
    return True


def _gemini(prompt, destino):
    import os
    if os.environ.get("EH_GOOGLE_PAGO") != "imagen":             # 2-ene-2027: Google cobra las imágenes (pago_google.py)
        raise RuntimeError("Gemini cobra las imágenes: falta permiso")
    import gem
    for k in gem._claves():
        r = requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent",
                          headers={"x-goog-api-key": k}, timeout=120,
                          json={"contents": [{"parts": [{"text": "Generate an image. " + prompt}]}],
                                "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "16:9"}}})
        if not r.ok:
            continue
        for c in r.json().get("candidates", []):
            for p in c.get("content", {}).get("parts", []):
                if "inlineData" in p:
                    Path(destino).write_bytes(base64.b64decode(p["inlineData"]["data"]))
                    return True
    return False


def _flux(prompt, destino):
    import ia_vinetas as IA
    acc, tok = IA._claves()
    r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{IA.ESCENAS}",
                      headers={"Authorization": f"Bearer {tok}"}, json={"prompt": prompt, "steps": 8}, timeout=180)
    img = ((r.json() if r.ok else {}).get("result") or {}).get("image")
    if img:
        Path(destino).write_bytes(base64.b64decode(img))
        return True
    return False


def solo_ia(descripcion, destino):
    """13-nov-2026: para la miniatura del vídeo largo, solo OpenAI (y Gemini de reserva), SIN FLUX: si no sale un fondo
    generado, el que llama usa una imagen real del tema. Devuelve "openai", "gemini" o None."""
    prompt = REGLAS + descripcion
    for motor, fn in (("openai", _openai), ("gemini", _gemini)):
        try:
            if fn(prompt, destino):
                return motor
        except Exception:
            pass
    return None


def genera(descripcion, destino):
    """Devuelve "gemini", "flux" o None."""
    prompt = REGLAS + descripcion
    for motor, fn in (("openai", _openai), ("gemini", _gemini)):   # 12-nov: OpenAI primero (lo no político), luego Gemini
        try:
            if fn(prompt, destino):
                return motor
        except Exception:
            pass
    try:
        if _flux(prompt, destino):
            return "flux"
    except Exception:
        pass
    return None


ESTILO_CATALOGO = ("Photorealistic wide establishing shot for a TV news background, 16:9, everything in sharp focus (no "
                   "blur, no bokeh), natural daylight or soft evening light, clean composition with empty space in the "
                   "centre. No people, no text, no letters, no logos, no club crests, no brand names. Scene: ")


def _es_el_sitio(destino, nombre):
    """Gemini mira el fondo generado: ¿es el lugar que dice su nombre? (30-nov-2026, prueba: «Senado de España» salió con
    la fachada del Congreso y sus leones). True si sí o si Gemini no responde; False si es otro lugar."""
    try:
        import gem
        from PIL import Image
        r = gem.pide([gem.imagen(Image.open(destino)),
                      f"Esta imagen generada va a ser el fondo «{Path(destino).stem}» ({nombre}) de un informativo. ¿Se "
                      "reconoce como ESE lugar, o se parece claramente a OTRO lugar famoso (p. ej., el Congreso de los "
                      "Diputados con sus leones cuando debía ser el Senado)? Un edificio genérico verosímil vale. "
                      'Responde JSON {"vale": true|false, "motivo": "..."}'], como_json=True)
        if isinstance(r, dict) and r.get("vale") is False:
            print(f"  (fondo descartado: {str(r.get('motivo', ''))[:120]})")
            return False
    except Exception:
        pass
    return True


def fondo_catalogo(descripcion, destino):
    """30-nov-2026 (el usuario: «cuando necesites un personaje o fondo puedes utilizar OpenAI para generarlo; todo lo que
    se genere se guarda en nuestra biblioteca para reutilizar; igual para ambos canales»). Fondo NUEVO para el catálogo
    (Imagenes/Fondos o futbol/imagenes/Fondos): OpenAI -> Gemini -> FLUX, nítido (NORMAS: sin fondos borrosos) y recortado
    a 1672x941 como los demás. Devuelve el motor o None."""
    from PIL import Image
    destino = Path(destino)
    if vetado(destino.name, descripcion):
        print(f"  (fondo vetado por el usuario, no se genera: {destino.name})")
        return None
    destino.parent.mkdir(parents=True, exist_ok=True)
    prompt = ESTILO_CATALOGO + descripcion
    motor = None
    for nombre, fn in (("openai", _openai), ("gemini", _gemini), ("flux", _flux)):
        try:
            if fn(prompt, destino):
                motor = nombre
                break
        except Exception:
            pass
    if not motor:
        return None
    im = Image.open(destino).convert("RGB")
    im = im.resize((1672, max(941, int(im.height * 1672 / im.width))))
    top = (im.height - 941) // 2
    im.crop((0, top, 1672, top + 941)).save(destino)
    if not _es_el_sitio(destino, descripcion[:300]):
        destino.unlink(missing_ok=True)
        return None
    return motor
