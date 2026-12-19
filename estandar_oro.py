"""ESTÁNDAR DE ORO EN CADA PIEZA (19-dic-2026, el usuario: «los vídeos largos son muy aburridos… las normas son para todos
los vídeos de todos los canales»; NORMAS.md §6). Comprueba, sin criterio, que una pieza del largo (sección de
episodio.json o bloque del redactor) trae lo que hace dinámico al Short del gato de Laporta: al menos una escena a
medida, 2-3 golpes que se dicen en la voz y fondos que existen. Devuelve la lista de faltas para pedir la corrección."""
import re
import unicodedata
from pathlib import Path


def _n(s):
    s = unicodedata.normalize("NFD", str(s or "").lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return " ".join(re.sub(r"[^\w]", " ", s).split())


def faltas(pieza, texto, fondos_dir):
    """pieza: dict con escenas_dato, golpes, fondos_quien, fondos_citas, fondos_tramos. texto: lo que dice la voz."""
    fondos_dir = Path(fondos_dir)
    t = f" {_n(texto)} "
    out = []
    esc = [e for e in pieza.get("escenas_dato") or [] if isinstance(e, dict) and e.get("tipo")]
    if not esc:
        out.append("sin escena a medida: pon al menos UNA en «escenas_dato» que cuente la historia (catálogo en "
                   "oficina/CONTRATOS.md, «Escenas a medida»)")
    for e in esc:
        for clave in ("desde", "hasta"):
            if e.get(clave) and f" {_n(e[clave])} " not in t:
                out.append(f"escena «{e['tipo']}»: «{e[clave]}» no está tal cual en la voz")
    golpes = [g for g in pieza.get("golpes") or [] if isinstance(g, dict) and g.get("cuando")]
    if len(golpes) < 2:
        out.append(f"{len(golpes)} golpes: pon 2-3 en «golpes» con las palabras de las pullas")
    for g in golpes:
        if f" {_n(g['cuando'])} " not in t:
            out.append(f"golpe «{g.get('texto', '')}»: «{g['cuando']}» no está tal cual en la voz")
    fondos = list((pieza.get("fondos_quien") or {}).values()) + list((pieza.get("fondos_citas") or {}).values()) + \
        [f.get("fondo") for f in pieza.get("fondos_tramos") or [] if isinstance(f, dict)]
    out += [f"fondo que no existe: {f}" for f in fondos if f and not (fondos_dir / f).exists()]
    for f in pieza.get("fondos_tramos") or []:
        if isinstance(f, dict) and f.get("desde") and f" {_n(f['desde'])} " not in t:
            out.append(f"fondos_tramos: «{f['desde']}» no está tal cual en la voz")
    return out
