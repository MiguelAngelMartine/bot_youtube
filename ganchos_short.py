"""TRES GANCHOS POR SHORT (17-dic-2026, el usuario aprueba la mejora 2 de «subir de nivel»). La retención real dice que
el gancho y el cierre son donde más gente se va (4,3 y 4,5 puntos/s frente a 0,9 en las citas); los peores ganchos son
los crípticos (una cita sin saber de qué va) y los que empiezan explicando. Por eso el guionista escribe TRES aperturas
distintas, elige la mejor y la pone al principio de «voz»; las tres quedan en el JSON (`ganchos`, `gancho_elegido`) y
se mandan por Telegram para que el usuario pueda pedir otra antes de la hora de subida. A mano (Claude con el usuario),
se le enseñan las tres y elige él.

Lo usan jornada.py (El Hoyformativo), jornada_futbol.py (Grada 47) y el agente redactor-futbol.
Uso: python ganchos_short.py <carpeta del día> [N]   (comprueba y enseña los ganchos de short_N.json)"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).parent
MAX_PALABRAS = 18          # ~3 s con Tristán a +16 % (unas 2,6-3 palabras/s más la pausa): lo que se oye antes de decidir

REGLA = (
    "TRES GANCHOS (17-dic-2026, NORMAS §4 «Tres ganchos por Short»; retención real: en el gancho se va 4,3 puntos/s y en "
    "las citas 0,9). Antes de escribir la voz, escribe en \"ganchos\" TRES aperturas DISTINTAS para los primeros 3 s: "
    "[{\"texto\": \"la primera frase tal cual se dirá (como mucho 18 palabras hasta el primer punto)\", \"tipo\": "
    "\"opinion|choque|cifra\", \"por_que\": \"por qué retiene, en 6-12 palabras\"}]. Cada una dice el CHOQUE y deja "
    "claro de qué va sin explicarlo todo. LA MEJOR APERTURA (19-dic-2026, el usuario, Short de Cancelo: «una opinión que "
    "genera expectación y no suena a cita literal»): «opinion» = un comentario irónico del presentador que anuncia el "
    "choque y crea expectación («Ocho campeones del mundo no merecieron un homenaje en el Camp Nou. Puigdemont, sí»); "
    "las tres aperturas son frases tuyas, "
    "directas y contundentes, NUNCA una cita literal (30-dic-2026; la cita llega después, como prueba); "
    "«choque» = el contraste en una frase "
    "(promesa contra realidad, lo que dijo antes contra lo de hoy); «cifra» = el dato que escandaliza con su "
    "protagonista. PROHIBIDO: abrir con una cita, empezar explicando el contexto, empezar por un "
    "medio, preguntas. En \"gancho_elegido\" pon el índice (0, 1 o 2) del que más retiene y ABRE la \"voz\" con ese texto "
    "LETRA A LETRA; el resto del guion sigue sin repetir lo que ya dijo el gancho."
)


def _n(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", t)).strip()


def _primera_frase(t: str) -> str:
    m = re.match(r"(.+?[.!?…])(\s|$)", t.strip(), re.S)
    return (m.group(1) if m else t).strip()


def revisa(S: dict) -> list[str]:
    """Fallos medibles de los ganchos de un Short (lista vacía = bien)."""
    g = S.get("ganchos")
    if not isinstance(g, list) or len(g) != 3 or not all(isinstance(x, dict) and x.get("texto") for x in g):
        return ["faltan los TRES ganchos en «ganchos» ([{texto, tipo, por_que}] x3)"]
    fallos = []
    k = S.get("gancho_elegido")
    if not isinstance(k, int) or not 0 <= k < 3:
        fallos.append("«gancho_elegido» tiene que ser 0, 1 o 2")
        k = 0
    textos = [_n(x["texto"]) for x in g]
    if len(set(textos)) < 3:
        fallos.append("los tres ganchos no son distintos")
    # 19-dic-2026 (auditoría): solo el ELEGIDO abre el vídeo; si fallaba uno descartado se repetía el paso entero (Opus)
    x = g[k]
    pal = len(_n(_primera_frase(x["texto"])).split())
    if pal > MAX_PALABRAS:
        fallos.append(f"el gancho elegido ({k}) tiene {pal} palabras hasta el primer punto (como mucho {MAX_PALABRAS}: "
                      f"~3 s): «{x['texto'][:120]}»; acórtalo o pon un punto antes")
    if x["texto"].lstrip().startswith("«"):               # 30-dic-2026: abre el presentador, no una cita
        fallos.append(f"el gancho elegido ({k}) abre con una cita literal: tiene que ser una frase del presentador")
    if "?" in x["texto"] or "¿" in x["texto"]:
        fallos.append(f"el gancho elegido ({k}) es una pregunta")
    voz = _n(S.get("voz", ""))
    if textos[k] and not voz.startswith(textos[k]):
        fallos.append(f"la «voz» no abre LETRA A LETRA con el gancho elegido ({k}): «{g[k]['texto'][:80]}»")
    return fallos


def texto_telegram(S: dict, titulo: str = "") -> str:
    g = S.get("ganchos") or []
    k = S.get("gancho_elegido", 0)
    lineas = [f"Ganchos del Short{(' «' + titulo + '»') if titulo else ''}:"]
    for i, x in enumerate(g):
        marca = f"ELEGIDO (opción {i + 1})" if i == k else f"opción {i + 1}"
        lineas.append(f"{marca} [{x.get('tipo', '')}] {x.get('texto', '')}\n   ({x.get('por_que', '')})")
    lineas.append("Si prefieres otro, dímelo antes de la hora de subida.")
    return "\n".join(lineas)


def avisa(dia_txt: str, S: dict, titulo: str = "") -> None:
    if not S.get("ganchos"):
        return
    try:
        import notifica
        notifica.aviso(dia_txt, texto_telegram(S, titulo))
    except Exception as e:                                  # el aviso nunca para la jornada
        print(f"aviso de ganchos sin mandar ({type(e).__name__})")


if __name__ == "__main__":
    dia = Path(sys.argv[1])
    dia = dia if dia.is_absolute() else RAIZ / "dia" / dia
    n = sys.argv[2] if len(sys.argv) > 2 else "1"
    S = json.loads((dia / "shorts" / f"short_{n}.json").read_text(encoding="utf-8"))
    print(texto_telegram(S, S.get("titulo", "")))
    print("FALLOS:", revisa(S) or "ninguno")
