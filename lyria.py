"""CANCIONES CON LYRIA 3 (24-dic-2026, villancico del Barça: ACE-Step canta con acento latino y la conversión de voz sonaba
horrible). Lyria 3 es el modelo de música de Google: canta en español con la letra exacta que se le da. Va con las claves
gratuitas de Gemini del canal (gem._claves; nunca se imprimen). Los audios llevan la marca de agua SynthID de Google.
Uso: python lyria.py modelos                                  -> lista los modelos de música disponibles con nuestras claves
     python lyria.py <modelo> prompt.txt salida.(mp3|wav)     -> genera
     python lyria.py arregla prompt.txt base.wav salida.mp3    -> Lyria 4 (de pago) canta sobre nuestra base"""
from __future__ import annotations

import base64
import sys
from pathlib import Path

import requests

import gem

URL = "https://generativelanguage.googleapis.com/v1beta"


def modelos():
    out = set()
    for k in gem._claves():
        r = requests.get(f"{URL}/models", params={"key": k, "pageSize": 1000}, timeout=30)
        for m in r.json().get("models", []):
            if "lyria" in m["name"] or "music" in m["name"]:
                out.add((m["name"], ",".join(m.get("supportedGenerationMethods", []))))
    return sorted(out)


def genera(modelo, prompt, salida):
    error = ""
    for k in gem._claves():
        r = requests.post(f"{URL}/models/{modelo}:generateContent", params={"key": k}, timeout=600,
                          json={"contents": [{"parts": [{"text": prompt}]}]})
        if not r.ok:
            error = f"{r.status_code} {r.text[:300]}"
            continue
        letra = []
        for c in r.json().get("candidates", []):
            for p in c.get("content", {}).get("parts", []):
                if "inlineData" in p:
                    Path(salida).write_bytes(base64.b64decode(p["inlineData"]["data"]))
                    print("audio:", p["inlineData"].get("mimeType"), salida)
                elif "text" in p:
                    letra.append(p["text"])
        if letra:
            print("texto:", " ".join(letra)[:500])
        return True
    print("error:", error)
    return False


def _clave_pago():
    for l in (gem.RAIZ / ".env").read_text(encoding="utf-8").splitlines():
        if l.startswith("GEMINI_PAGO_API_KEY="):
            return l.split("=", 1)[1].strip().strip("\"'")
    raise SystemExit("Falta GEMINI_PAGO_API_KEY en .env")


def arregla(prompt, audio, salida):
    """Lyria 4 (de pago, 0,10 $ la toma; 24-dic-2026, excepción aprobada por el usuario para el villancico): canta encima
    de una base INSTRUMENTAL nuestra, fijada a su línea de tiempo (modo «direct arrangement»)."""
    audio = Path(audio)
    cuerpo = {"model": "lyria-4", "input": [
        {"type": "text", "text": prompt},
        {"type": "audio", "mime_type": "audio/wav" if audio.suffix == ".wav" else "audio/mpeg",
         "data": base64.b64encode(audio.read_bytes()).decode()}]}
    r = requests.post(f"{URL}/interactions", json=cuerpo, timeout=900,
                      headers={"x-goog-api-key": _clave_pago(), "Api-Revision": "2026-05-20"})
    if not r.ok:
        print("error:", r.status_code, r.text[:400])
        return False
    d = r.json()
    textos, ok = [], False
    for st in d.get("steps", []):
        for c in st.get("content", []) or []:
            if c.get("type") == "audio" and c.get("data"):
                Path(salida).write_bytes(base64.b64decode(c["data"]))
                ok = True
            elif c.get("type") == "text":
                textos.append(c.get("text", ""))
    if textos:
        Path(salida).with_suffix(".txt").write_text("\n".join(textos), encoding="utf-8")
    print("audio:" if ok else "sin audio:", salida, "|", (d.get("errors") or "")) 
    return ok


def vertex(prompt, salida, modelo="lyria-3-pro-preview"):
    """Lyria en Vertex AI (24-dic-2026): proyecto «elhoyformativo», pagado con el crédito gratuito de Google Cloud.
    Clave VERTEX_API_KEY (ligada a la cuenta de servicio con el rol Usuario de Vertex AI). Solo texto (sin base)."""
    import pago_google
    pago_google.exige("canción")
    kv = dict(l.split("=", 1) for l in (gem.RAIZ / ".env").read_text(encoding="utf-8").splitlines()
              if "=" in l and not l.startswith("#"))
    k, proy = kv["VERTEX_API_KEY"].strip(), kv["VERTEX_PROYECTO"].strip()
    u = (f"https://aiplatform.googleapis.com/v1/projects/{proy}/locations/global/publishers/google/models/"
         f"{modelo}:generateContent")
    r = requests.post(u, params={"key": k}, timeout=900,
                      json={"contents": [{"role": "user", "parts": [{"text": prompt}]}],
                            "generationConfig": {"responseModalities": ["AUDIO", "TEXT"]}})
    if not r.ok:
        print("error:", r.status_code, r.text[:300])
        return False
    ok, textos = False, []
    for c in r.json().get("candidates", []):
        for pt in c.get("content", {}).get("parts", []):
            if "inlineData" in pt:
                Path(salida).write_bytes(base64.b64decode(pt["inlineData"]["data"]))
                ok = True
            elif "text" in pt:
                textos.append(pt["text"])
    if textos:
        Path(salida).with_suffix(".txt").write_text("\n".join(textos), encoding="utf-8")
    print("audio:" if ok else "sin audio:", salida)
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "vertex":                      # lyria.py vertex prompt.txt salida.mp3
        vertex(Path(a[1]).read_text(encoding="utf-8"), a[2])
    elif a[0] == "arregla":                     # lyria.py arregla prompt.txt base.wav salida.mp3
        arregla(Path(a[1]).read_text(encoding="utf-8"), a[2], a[3])
    elif a[0] == "modelos":
        for m in modelos():
            print(*m)
    else:
        genera(a[0], Path(a[1]).read_text(encoding="utf-8"), a[2])
