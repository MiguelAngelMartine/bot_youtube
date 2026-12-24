"""CONVERSIÓN DE VOZ CANTADA (24-dic-2026, NORMAS §4): la guía de Tristán (canta.py: pronunciación de España y melodía
nota a nota) con el timbre de un cantante SINTÉTICO de ACE-Step, con Seed-VC en el espacio OFICIAL de su autor en
Hugging Face (GPU gratis, segundos), con la cuenta del canal. Nunca el timbre de una persona real.
Uso: python convierte_voz.py fuente.wav timbre.wav salida.wav [pasos=10]"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).parent
ESPACIO = "Plachta/Seed-VC"            # el del autor de Seed-VC


def _token():
    for l in (RAIZ / ".env").read_text(encoding="utf-8").splitlines():
        if l.startswith("HF_TOKEN="):
            return l.split("=", 1)[1].strip().strip("\"'")
    raise SystemExit("Falta HF_TOKEN en .env")


def convierte(fuente, timbre, salida, pasos=10):
    from gradio_client import Client, handle_file
    c = Client(ESPACIO, token=_token(), verbose=False)
    r = c.predict(handle_file(str(fuente)), handle_file(str(timbre)), float(pasos), 1.0, 0.7, True, False, 0.0,
                  api_name="/predict_1")
    p = r[-1] if isinstance(r, (list, tuple)) else r
    if isinstance(p, dict):
        p = p.get("path") or p.get("value")
    shutil.copy(p, salida)
    return salida


if __name__ == "__main__":
    a = sys.argv[1:]
    print(convierte(a[0], a[1], a[2], int(a[3]) if len(a) > 3 else 10))
