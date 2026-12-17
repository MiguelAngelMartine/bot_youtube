"""VERIFICACIONES PUBLICADAS (17-dic-2026, el usuario aprueba la mejora 5): antes de la mesa de control se buscan los
desmentidos y verificaciones que ya han publicado los verificadores sobre las personas del día, para que el verificador
no dé por bueno un dato o una cita que un verificador profesional ya ha desmentido.

Fuentes (gratis):
  - EFE Verifica (su buscador público de WordPress), siempre;
  - Google Fact Check Tools (reúne Maldita, Newtral, EFE Verifica, AFP Factual… con su veredicto), solo si hay una clave
    de API de Google Cloud en .env como FACTCHECK_API_KEY (las claves de Gemini no valen para esta API: piden OAuth).
Escribe dia/<fecha>/revision/verificaciones.md. Nunca para la jornada: si una fuente falla, sigue con las demás.
Uso: python verifica_hechos.py <fecha>   |   python verifica_hechos.py buscar "Nombre Apellido"
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
import time
from pathlib import Path

import requests

RAIZ = Path(__file__).parent
UA = {"User-Agent": "NewsVideoBot/1.0 (verificaciones; python-requests)"}
DIAS = 120                                       # verificaciones de los últimos 4 meses


def _limpia(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html.unescape(t or ""))).strip()


def _clave():
    env = RAIZ / ".env"
    if not env.exists():
        return ""
    kv = dict(l.split("=", 1) for l in env.read_text(encoding="utf-8").splitlines() if "=" in l and not l.startswith("#"))
    return kv.get("FACTCHECK_API_KEY", "").strip().strip("\"'")


def efe(q, dias=DIAS):
    desde = (dt.datetime.now() - dt.timedelta(days=dias)).strftime("%Y-%m-%dT00:00:00")
    for intento in range(3):
        try:
            r = requests.get("https://verifica.efe.com/wp-json/wp/v2/posts", headers=UA, timeout=25,
                             params={"search": q, "per_page": 5, "after": desde, "_fields": "link,title,date,excerpt"})
            if r.ok:
                return [{"fuente": "EFE Verifica", "titulo": _limpia(p["title"]["rendered"]), "fecha": p["date"][:10],
                         "url": p["link"], "veredicto": "", "resumen": _limpia(p.get("excerpt", {}).get("rendered", ""))[:300]}
                        for p in r.json()]
        except Exception:
            pass
        time.sleep(3 * (intento + 1))
    return []


def google(q, dias=DIAS):
    k = _clave()
    if not k:
        return []
    try:
        r = requests.get("https://factchecktools.googleapis.com/v1alpha1/claims:search", timeout=25,
                         params={"query": q, "languageCode": "es", "maxAgeDays": dias, "pageSize": 10, "key": k})
        if not r.ok:
            print(f"  (Google Fact Check: HTTP {r.status_code})")
            return []
        out = []
        for c in r.json().get("claims", []):
            for rv in c.get("claimReview", [])[:1]:
                out.append({"fuente": rv.get("publisher", {}).get("name", "verificador"), "titulo": rv.get("title") or
                            c.get("text", ""), "fecha": (rv.get("reviewDate") or "")[:10], "url": rv.get("url", ""),
                            "veredicto": rv.get("textualRating", ""), "resumen": f"Afirmación: {c.get('text', '')[:250]} "
                            f"(de {c.get('claimant', 'desconocido')})"})
        return out
    except Exception as e:
        print(f"  (Google Fact Check: {type(e).__name__})")
        return []


def buscar(q):
    vistos, out = set(), []
    for x in google(q) + efe(q):
        if x["url"] and x["url"] not in vistos:
            vistos.add(x["url"])
            out.append(x)
    return out


def personas(dia):
    """Las personas con nombre del día: las de los bloques del largo y las de los Shorts."""
    nombres = []
    for b in sorted((dia / "bloques").glob("*.json")):
        try:
            t = json.loads(b.read_text(encoding="utf-8"))
        except Exception:
            continue
        nombres += re.findall(r'"persona":\s*"([^"]+)"', json.dumps(t, ensure_ascii=False))
    for s in sorted((dia / "shorts").glob("short_*.json")):
        try:
            S = json.loads(s.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(S, dict):
            continue
        qc = S.get("quien_citas") or {}
        for x in (list(qc.values()) if isinstance(qc, dict) else qc) + list(S.get("personajes") or []) + \
                list(S.get("portada_quien") or []):
            nombres.append(x if isinstance(x, str) else (x.get("quien") or x.get("nombre") or "") if isinstance(x, dict) else "")
    return [n for n in dict.fromkeys(n.strip() for n in nombres if isinstance(n, str) and len(n.split()) >= 2)]


def main(fecha):
    dia = RAIZ / "dia" / fecha
    gente = personas(dia)
    md = [f"# Verificaciones publicadas sobre las personas del día ({fecha})", "",
          "Desmentidos y verificaciones de los últimos 4 meses (EFE Verifica"
          + (" y Google Fact Check: Maldita, Newtral, AFP…" if _clave() else "; Google Fact Check sin clave") + "). "
          "Si el guion da por bueno algo que aquí sale como FALSO, ENGAÑOSO o SIN PRUEBAS, es CORREGIR (NORMAS §2). "
          "Que alguien tenga verificaciones no dice nada por sí solo: solo cuenta si toca lo que afirma el guion.", ""]
    total = 0
    for n in gente:
        res = buscar(n)
        time.sleep(1)
        if not res:
            continue
        total += len(res)
        md.append(f"## {n}")
        md += [f"- {x['fecha']} · {x['fuente']}{' · **' + x['veredicto'] + '**' if x['veredicto'] else ''}: "
               f"{x['titulo']} — {x['resumen']} ({x['url']})" for x in res]
        md.append("")
    if not total:
        md.append("Sin verificaciones publicadas sobre estas personas: " + (", ".join(gente) or "ninguna con nombre") + ".")
    (dia / "revision").mkdir(exist_ok=True)
    (dia / "revision" / "verificaciones.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"verificaciones: {total} sobre {len(gente)} personas -> revision/verificaciones.md")
    return total


if __name__ == "__main__":
    if sys.argv[1:2] == ["buscar"]:
        for x in buscar(" ".join(sys.argv[2:])):
            print(f"{x['fecha']} {x['fuente']} [{x['veredicto']}] {x['titulo']} {x['url']}")
    else:
        main(sys.argv[1])
