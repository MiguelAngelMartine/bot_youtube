"""CANALES SINCRONIZADOS (19-dic-2026, el usuario: «muy importante: los dos canales tienen que estar siempre sincronizados;
si hago un cambio en uno se tiene que hacer en todos»; NORMAS, cabecera). Comprueba, sin criterio, que El Hoyformativo y
Grada 47 usan los MISMOS controles y que sus guionistas llevan las MISMAS normas clave. Lo que sea de un solo canal por
decisión del usuario va en EXCEPCIONES con su motivo.

Uso: python sincronia.py            -> lista de diferencias (sale con 1 si hay alguna)
     python sincronia.py --aviso    -> además, aviso por Telegram si hay diferencias (lo llama la jornada)
Se ejecuta también antes de cada commit (.git/hooks/pre-commit) para que un cambio en un canal no se quede solo."""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).parent

# controles (módulos) que tienen que usar las DOS jornadas
CONTROLES = ["prechequeo", "shorts_guion", "prevuelo_voz", "ganchos_short", "estandar_oro", "coletillas", "gem",
             "presentador", "erratas", "montaje_hf"]
# marcas de normas que tienen que estar en los DOS guionistas
NORMAS_GUION = ["HILO CONDUCTOR", "ARRANQUE", "ESTÁNDAR DE ORO", "partitura", "telegrama", "citas_de_contexto",
                "Conversación cara a cara", "golpes", "escenas_dato", "fondos_tramos", "fondos_citas", "menciones",
                "coletillas_evitar", "palabras_vetadas", "sin punto final", "sentencia", "Noticias sin personajes", "zasca",
                "DOS COMAS SEGUIDAS", "PIENSA EN 8-10 PLANOS", "fuente_visible"]
# lo que es de un solo canal porque lo decidió el usuario (no es un fallo)
EXCEPCIONES = {
    "verifica_hechos": "solo El Hoyformativo: desmentidos de EFE Verifica sobre políticos",
    "datos_oficiales": "solo El Hoyformativo: INE y BOE",
    "x_oficiales": "cada canal con su lista de cuentas (sí lo usan los dos)",
}


def _usa(fichero, modulo):
    t = (RAIZ / fichero).read_text(encoding="utf-8")
    return bool(re.search(rf"\bimport {modulo}\b|\b{modulo}\.py\b|\"{modulo}\.py\"", t))


def diferencias():
    out = []
    for m in CONTROLES:
        eh, g = _usa("jornada.py", m), _usa("jornada_futbol.py", m)
        if eh != g:
            out.append(f"control «{m}»: lo usa {'El Hoyformativo' if eh else 'Grada 47'} y no "
                       f"{'Grada 47' if eh else 'El Hoyformativo'}")
    a_eh = (RAIZ / ".claude/agents/redactor.md").read_text(encoding="utf-8").lower()
    a_g = (RAIZ / ".claude/agents/redactor-futbol.md").read_text(encoding="utf-8").lower()
    for k in NORMAS_GUION:
        eh, g = k.lower() in a_eh, k.lower() in a_g
        if eh != g:
            out.append(f"norma «{k}»: está en {'redactor' if eh else 'redactor-futbol'} y no en "
                       f"{'redactor-futbol' if eh else 'redactor'}")
    for f in ("redactor.md", "redactor-futbol.md"):     # 19-dic-2026: el oficio, en la guía única del guionista
        if "guionista.md" not in (RAIZ / ".claude/agents" / f).read_text(encoding="utf-8"):
            out.append(f"{f} no remite a la guía única guionista.md")
    # bibliotecas: los fondos son UNA carpeta (futbol/Fondos -> Imagenes/Fondos)
    f1, f2 = (RAIZ / "Imagenes" / "Fondos").resolve(), (RAIZ / "futbol" / "imagenes" / "Fondos").resolve()
    if f1 != f2:
        out.append(f"fondos: {f2} no es la biblioteca común {f1}")
    return out


def main():
    d = diferencias()
    if not d:
        print("canales sincronizados: sin diferencias")
        return 0
    print("CANALES DESINCRONIZADOS:\n" + "\n".join(f"- {x}" for x in d))
    if "--aviso" in sys.argv:
        try:
            import time

            import notifica
            notifica.aviso(time.strftime("%Y-%m-%d"), "⚠️ Los dos canales no están sincronizados:\n"
                           + "\n".join(f"- {x}" for x in d[:10]))
        except Exception as e:
            print(f"aviso sin mandar ({type(e).__name__})")
    return 1


if __name__ == "__main__":
    sys.exit(main())
