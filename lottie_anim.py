"""ANIMACIONES LOTTIE (22-dic-2026, el usuario aprueba la mejora 2: «animaciones con acabado de televisión»). Las de
canal/lottie/ (gratuitas de LottieFiles, licencia y origen en canal/lottie/) se dibujan fotograma a fotograma con
rlottie, sin salir del montaje en PIL. icono_para(texto) elige la animación por las palabras del dato."""
from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).parent
DIR = RAIZ / "canal" / "lottie"
# palabras -> animación (la primera que case)
REGLAS = [
    (r"indult|juez|jueza|juzgad|tribunal|sentencia|condena|supremo|fiscal|querella|imputad|investigad", "martillo"),
    (r"polic[ií]a|agres|pu[ñn]etaz|detenid|guardia civil|mossos|suceso", "sirena"),
    (r"€|euros?|millones|sueldo|cobr|dinero|multa|presupuesto|fraude|hacienda", "dinero"),
    (r"vot|escañ|mesa|elecci|encuesta|diputad|senador", "votos"),
    (r"sube|subida|r[eé]cord|dispar|crece|m[aá]s que nunca", "sube"),
    (r"baja|bajada|cae|ca[ií]da|desplom|menos", "baja"),
    (r"bo[eé]|decreto|ley\b|documento|contrato|informe|carta|escrit", "documento"),
    (r"dimis|crisis|alerta|aviso|peligro|ultim[aá]tum", "alerta"),
    (r"minuto|hora|d[ií]as?|plazo|fecha|a las \d", "reloj"),
    (r"t[ií]tulo|copa|liga|champions|trofeo|gana|campe[oó]n", "trofeo"),
    (r"gol|partido|bal[oó]n|[aá]rbitro|var\b", "balon"),
    (r"declar|dice|responde|anuncia|portavoz|rueda de prensa", "megafono"),
]


@lru_cache(maxsize=32)
def _anim(nombre):
    from rlottie_python import LottieAnimation
    f = DIR / f"{nombre}.json"
    if not f.exists():
        return None
    a = LottieAnimation.from_file(str(f))
    return a, a.lottie_animation_get_totalframe(), a.lottie_animation_get_framerate() or 30


def icono_para(texto):
    t = (texto or "").lower()
    return next((n for r, n in REGLAS if re.search(r, t) and (DIR / f"{n}.json").exists()), None)


@lru_cache(maxsize=512)
def _frame(nombre, k, lado):
    a = _anim(nombre)
    if a is None:
        return None
    return a[0].render_pillow_frame(frame_num=k, width=lado, height=lado)


def fotograma(nombre, dt, lado, bucle=False):
    """La animación `nombre` a los `dt` s de empezar, como imagen RGBA de lado×lado (se queda en el último fotograma
    si no va en bucle)."""
    a = _anim(nombre)
    if a is None:
        return None
    _, n, fps = a
    k = int(max(0.0, dt) * fps)
    k = k % n if bucle else min(n - 1, k)
    return _frame(nombre, k, lado)
