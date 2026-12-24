"""CANCIONES CANTADAS CON ACE-STEP (24-dic-2026, villancico del Barça para Grada 47: el usuario quiere una voz que cante
bien, española y no latina, con la melodía popular de «Los peces en el río»). ACE-Step es de código abierto (MIT/Apache):
la canción generada es nuestra. Corre gratis en los espacios ZeroGPU de Hugging Face con la cuenta del canal (HF_TOKEN
en .env; nunca se imprime y SOLO se manda a los espacios de la lista OFICIALES, nunca a copias de desconocidos).
  1. Si el espacio oficial de ACE-Step 1.5 funciona, modo «cover»: canta la letra siguiendo la guía (canta.py, la
     melodía nota a nota).
  2. Si no, el espacio de ACE-Step de victor (Hugging Face): letra + estilo.
Uso: python canta_ace.py letra.txt carpeta_salida [tomas=3] [guia.mp3]
Deja toma_1.wav, toma_2.wav... en la carpeta; luego se comprueban con Whisper y se mandan por Telegram."""
from __future__ import annotations

import base64
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).parent
OFICIALES = ("ACE-Music/Ace-Step-v1.5", "victor/ace-step-jam")
ESTILO = ("traditional Spanish Christmas villancico for children, Los peces en el rio, lively and bouncy, 2/4 time, "
          "fast tempo, E minor, animated cartoon Christmas song, male lead singer from Spain, Castilian Spanish accent "
          "from Madrid, peninsular Spanish pronunciation, not Latin American accent, small children's choir on the "
          "chorus, zambomba, pandereta, flute, glockenspiel, acoustic guitar, sleigh bells, festive, no rumba, no pop")


def _token():
    for l in (RAIZ / ".env").read_text(encoding="utf-8").splitlines():
        if l.startswith("HF_TOKEN="):
            return l.split("=", 1)[1].strip().strip("\"'")
    raise SystemExit("Falta HF_TOKEN en .env")


def _cliente(espacio):
    from gradio_client import Client
    assert espacio in OFICIALES, "la clave solo va a los espacios oficiales"
    return Client(espacio, token=_token(), verbose=False)


def cover(letra, guia, salida):
    """ACE-Step 1.5 oficial, modo cover sobre la guía. True si ha salido."""
    from gradio_client import handle_file
    c = _cliente("ACE-Music/Ace-Step-v1.5")
    r = c.predict(api_name="/generation_wrapper", selected_model="acestep-v15-xl-turbo", generation_mode="cover",
                  simple_query_input="", simple_vocal_language="es", param_4=ESTILO, param_5=letra, param_6=0,
                  param_7="", param_8="", param_9="es", param_10=8, param_11=7.0, param_12=True, param_13="-1",
                  param_14=None, param_15=-1, param_16=1, param_17=handle_file(str(guia)), param_18="", param_19=0.0,
                  param_20=-1, param_22=0.7, param_23="cover", param_30="mp3", param_32=True, param_43=False,
                  param_44=False, param_47="vocals", param_48=[])
    for x in r[:8]:
        p = x.get("value") if isinstance(x, dict) else x
        if p and isinstance(p, str) and Path(p).exists():
            shutil.copy(p, salida)
            return True
    print("  cover:", str(r[10])[:160])
    return False


def texto(letra, salida, segundos=62):
    c = _cliente("victor/ace-step-jam")
    r = c.predict(ESTILO, letra, float(segundos), 8, 7.0, -1, "", 0.8, api_name="/generate")
    if isinstance(r, str) and r.startswith("data:audio"):
        Path(salida).write_bytes(base64.b64decode(r.split(",", 1)[1]))
        return True
    return False


if __name__ == "__main__":
    a = sys.argv[1:]
    letra = Path(a[0]).read_text(encoding="utf-8")
    out = Path(a[1])
    out.mkdir(parents=True, exist_ok=True)
    tomas = int(a[2]) if len(a) > 2 else 3
    guia = Path(a[3]) if len(a) > 3 else None
    usar_cover = guia is not None
    for k in range(1, tomas + 1):
        dest = out / f"toma_{k}.wav"
        try:
            ok = False
            if usar_cover:
                ok = cover(letra, guia, dest.with_suffix(".mp3"))
                usar_cover = ok
            if not ok:
                ok = texto(letra, dest)
            print(f"toma {k}: {'hecha' if ok else 'sin audio'}")
        except Exception as e:
            print(f"toma {k}: {type(e).__name__}: {str(e)[:200]}")
            if "quota" in str(e).lower():
                break
