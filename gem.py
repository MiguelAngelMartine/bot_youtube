"""Acceso común a Gemini (plan gratuito) para los trabajos externalizados de la redacción (decisión del usuario del
4-nov-2026: «externaliza todo lo que se pueda para ahorrar el máximo de tokens sin perder calidad»).
Prueba los modelos gratuitos por orden con reintentos; si ninguno responde devuelve None y quien llama usa a Claude.
La clave está en .env (GEMINI_API_KEY) y nunca se imprime."""
from __future__ import annotations

import base64
import io
import json
import sys
import time
from pathlib import Path

import requests

RAIZ = Path(__file__).parent
# 19-nov-2026: cada modelo tiene su PROPIA cuota gratuita diaria (pequeña) y los «preview» se saturan (503) en hora punta.
# Con solo 4 modelos se agotaban a media jornada y todo acababa en Claude: ahora se reparte entre todos los «flash»
# disponibles (los 2.5 ya no se admiten para cuentas nuevas: 404; los «pro» no tienen cuota gratuita: 429).
MODELOS = ["gemini-3-flash-preview", "gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash",
           "gemini-flash-latest", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-flash-lite-latest"]
LIMITE_S = 180                                         # espera maxima por trabajo antes de pasarlo a Claude
PRESUPUESTO = {"low": 1024, "medium": 4096, "high": 8192}   # tokens de pensamiento de los modelos que no son «gemini-3»


def _clave():
    kv = dict(l.split("=", 1) for l in (RAIZ / ".env").read_text(encoding="utf-8").splitlines()
              if "=" in l and not l.startswith("#"))
    return kv["GEMINI_API_KEY"].strip().strip("\"'")


def _claves():
    """Todas las claves de Gemini (7-nov-2026: la segunda es otro proyecto, con su propia cuota gratuita)."""
    kv = dict(l.split("=", 1) for l in (RAIZ / ".env").read_text(encoding="utf-8").splitlines()
              if "=" in l and not l.startswith("#"))
    return [kv[n].strip().strip("\"'") for n in ("GEMINI_API_KEY", "GEMINI_IMAGEN_API_KEY") if kv.get(n, "").strip()]


def imagen(im, ancho=None):
    """Parte de imagen para Gemini a partir de una imagen PIL (opcionalmente reducida)."""
    from PIL import Image
    if ancho and im.width > ancho:
        im = im.resize((ancho, int(ancho * im.height / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.convert("RGB").save(b, "JPEG", quality=88)
    return {"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(b.getvalue()).decode()}}


def pide(partes, como_json=False, temperatura=0.2, pensar="low", limite_s=None, modelos=None):
    """partes: texto o lista de partes (textos y imágenes). Devuelve texto, dict/list si como_json, o None."""
    if isinstance(partes, str):
        partes = [{"text": partes}]
    partes = [{"text": p} if isinstance(p, str) else p for p in partes]
    conf = {"temperature": temperatura}
    if como_json:
        conf["responseMimeType"] = "application/json"
    claves = _claves()
    limite = time.time() + (limite_s or LIMITE_S)
    agotados = set()                                    # cuota diaria gastada: ese modelo con esa clave, fuera hasta mañana
    lista = [(m, c) for m in (modelos or MODELOS) for c in claves]
    for n, (modelo, k) in enumerate(lista * 3):         # vueltas por modelos y claves mientras quede tiempo
        if n and n % len(lista) == 0:
            time.sleep(15)                              # todos saturados: respiro breve antes de la vuelta siguiente
        if (modelo, k) in agotados:
            continue
        # 19-nov-2026: sin tope, los modelos que no son «gemini-3» piensan sin límite (17.000-60.000 tokens) y tardan 400 s:
        # se pasaba el tiempo y el trabajo acababa en Claude. Ahora, presupuesto de pensamiento acorde a «pensar».
        cfg = (dict(conf, thinkingConfig={"thinkingLevel": pensar}) if modelo.startswith("gemini-3")
               else dict(conf, thinkingConfig={"thinkingBudget": PRESUPUESTO.get(pensar, 2048)}))
        for intento in range(3):
            if time.time() > limite:                    # saturado: antes que Claude, los modelos gratuitos (10-nov)
                return _pool(partes, como_json, temperatura)
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent",
                                  headers={"x-goog-api-key": k}, timeout=max(20, limite - time.time()),
                                  json={"contents": [{"parts": partes}], "generationConfig": cfg})
            except requests.RequestException:
                time.sleep(10)
                continue
            if r.ok:
                txt = "".join(p.get("text", "") for p in r.json().get("candidates", [{}])[0].get("content", {}).get("parts", []))
                if txt.strip():
                    print(f"  (Gemini: {modelo})", file=sys.stderr)
                    if not como_json:
                        return txt.strip()
                    try:
                        return json.loads(txt)
                    except ValueError:
                        break                           # JSON roto: prueba otro modelo
            if r.status_code == 429 and "quota" in r.text.lower():
                agotados.add((modelo, k))               # sin cuota hoy: al siguiente modelo o clave, sin esperar
                break
            if r.status_code in (429, 500, 503):        # 19-nov: saturado («high demand», muy frecuente en los «preview»
                break                                   # del plan gratuito): al siguiente modelo YA, sin esperar; se vuelve luego
            if r.status_code == 400 and "thinking" in r.text.lower() and "thinkingConfig" in cfg:
                cfg = conf                              # este modelo no admite el ajuste: sin el
                continue
            break
    return _pool(partes, como_json, temperatura)


POOL = Path.home() / ".local" / "bin" / "freellmpool"


VISION_LIBRE = ["google/gemma-4-31b-it:free", "nvidia/nemotron-3.5-super-vl:free", "google/gemma-4-26b-a4b-it:free",
                "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"]


# (servicio, dirección, nombre de la clave, modelos): 19-dic-2026, NVIDIA con su propio cupo gratuito
VISION_SERVICIOS = [("openrouter", "https://openrouter.ai/api/v1/chat/completions", "OPENROUTER_API_KEY", VISION_LIBRE),
                    ("nvidia", "https://integrate.api.nvidia.com/v1/chat/completions", "NVIDIA_API_KEY",
                     ["nvidia/nemotron-3.5-super-vl-120b-a12b", "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning"]),
                    # Mistral: entra solo cuando la cuenta tenga activado el plan gratuito «Experiment» (si no, da 402)
                    ("mistral", "https://api.mistral.ai/v1/chat/completions", "MISTRAL_API_KEY",
                     ["mistral-medium-latest", "ministral-14b-latest"])]


def _clave_openrouter(nombre="OPENROUTER_API_KEY"):
    """Las claves que el usuario dio de alta en freellmpool (19-dic-2026); se leen sin mostrarlas."""
    import os
    import re
    if os.environ.get(nombre):
        return os.environ[nombre]
    try:
        m = re.search(rf'^{nombre}\s*=\s*"([^"]+)"', (Path.home() / ".config" / "freellmpool" / "config.toml")
                      .read_text(encoding="utf-8"), re.M)
        return m.group(1) if m else None
    except OSError:
        return None


def _vision_libre(partes, como_json):
    """19-dic-2026 (auditoría: sin Gemini, la revisión de fotogramas se quedaba sin hacer): las mismas partes (texto e
    imágenes) a los modelos de visión gratuitos de OpenRouter, uno tras otro. None si ninguno responde."""
    import re
    cont = []
    for p in partes:
        if "text" in p:
            cont.append({"type": "text", "text": p["text"] + ("\n\nResponde SOLO con JSON válido." if como_json else "")})
        elif "inline_data" in p:
            d = p["inline_data"]
            cont.append({"type": "image_url", "image_url": {"url": f"data:{d['mime_type']};base64,{d['data']}"}})
    rutas = [(s, url, k, m) for s, url, nombre, mods in VISION_SERVICIOS if (k := _clave_openrouter(nombre)) for m in mods]
    if not rutas:
        return None
    # Mistral quiere la imagen como texto («image_url»: "data:…"), los demás como objeto {"url": …}
    cont_m = [dict(c, image_url=c["image_url"]["url"]) if c["type"] == "image_url" else c for c in cont]
    for vuelta in range(2):
        for serv, url, k, modelo in rutas:
            try:
                r = requests.post(url, headers={"Authorization": f"Bearer {k}"}, timeout=180,
                                  json={"model": modelo, "max_tokens": 2000, "messages": [
                                      {"role": "user", "content": cont_m if serv == "mistral" else cont}]})
                txt = ((r.json().get("choices") or [{}])[0].get("message") or {}).get("content") or ""
            except (requests.RequestException, ValueError):
                continue
            if not txt.strip():
                continue
            print(f"  (visión gratuita: {modelo})", file=sys.stderr)
            if not como_json:
                return txt.strip()
            m = re.search(r"[\[{].*[\]}]", txt, re.S)
            try:
                return json.loads(m.group(0)) if m else None
            except ValueError:
                continue
        time.sleep(20)
    return None


def _pool(partes, como_json, temperatura):
    """10-nov-2026 (petición del usuario: ahorrar créditos de Claude): si Gemini no responde, el trabajo de texto pasa
    a freellmpool (proveedores gratuitos con relevo automático, routing «quality»; instalado con `uv tool install`
    porque pide Python ≥ 3.11). Solo texto: con imágenes no (sus modelos gratuitos no las ven bien). Si tampoco
    responde, None y lo hace el agente de Claude, como antes. El material es público (noticias), sin secretos."""
    import subprocess
    if any("text" not in p for p in partes):         # 19-dic-2026: con imágenes, modelos de visión gratuitos de OpenRouter
        r = _vision_libre(partes, como_json)
        if r is not None:
            return r
    if not POOL.exists() or any("text" not in p for p in partes):
        print("  (Gemini saturado: se pasa el trabajo a Claude)", file=sys.stderr)
        return None
    texto = "\n\n".join(p["text"] for p in partes)
    if como_json:
        texto += "\n\nResponde SOLO con JSON válido, sin texto antes ni después."
    try:
        r = subprocess.run([str(POOL), "ask", "--routing", "quality", "--max-tokens", "8000", "--timeout", "120",
                            "--temperature", str(temperatura)] + (["--json"] if como_json else []),
                           input=texto, capture_output=True, text=True, timeout=400)
        out = r.stdout.strip()
        if r.returncode == 0 and out:
            print("  (freellmpool: modelo gratuito)", file=sys.stderr)
            if not como_json:
                return out
            import re
            m = re.search(r"[\[{].*[\]}]", out, re.S)
            return json.loads(m.group(0)) if m else None
    except (subprocess.SubprocessError, ValueError, OSError):
        pass
    print("  (Gemini y freellmpool sin respuesta: se pasa el trabajo a Claude)", file=sys.stderr)
    return None
