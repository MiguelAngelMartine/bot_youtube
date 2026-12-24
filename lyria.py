"""CANCIONES CON LYRIA 3 (24-dic-2026, villancico del Barça: ACE-Step canta con acento latino y la conversión de voz sonaba
horrible). Lyria 3 es el modelo de música de Google: canta en español con la letra exacta que se le da. Va con las claves
gratuitas de Gemini del canal (gem._claves; nunca se imprimen). Los audios llevan la marca de agua SynthID de Google.
Uso: python lyria.py modelos                                  -> lista los modelos de música disponibles con nuestras claves
     python lyria.py <modelo> prompt.txt salida.(mp3|wav)     -> genera"""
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


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "modelos":
        for m in modelos():
            print(*m)
    else:
        genera(a[0], Path(a[1]).read_text(encoding="utf-8"), a[2])
