"""RETENCIÓN DE LOS VÍDEOS LARGOS (22-dic-2026, el usuario aprueba «decidir con datos»: saber en qué segundo se va la
gente de cada largo). Para cada largo publicado de los últimos días (dia/<fecha>[-futbol]/youtube.json), la curva de
YouTube Analytics y, con sus capítulos (capitulos.json), cuánta gente queda:
  - a los 3 s (el arranque, la miniatura) y a los 10 s;
  - al empezar y al acabar cada pieza (y cuánto pierde cada una por segundo);
  - al final;
y el tramo de 5 s donde más gente se va, con lo que decía la voz ahí. Escribe archivo/retencion_largos[_futbol].md y
devuelve el texto (lo usa informe_semanal.py). Uso: python retencion_largo.py [días=21] [futbol]"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).parent


def _dur(iso):
    m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    return (int(m.group(1) or 0) * 60 + int(m.group(2) or 0)) if m else 0


def _en(curva, t, dur):
    if not curva or not dur:
        return None
    r = t / dur
    return min(curva, key=lambda p: abs(p[0] - r))[1]


def _texto_en(dia, t):
    """Lo que dice la voz hacia el segundo t (aproximado por palabras, con los capítulos)."""
    try:
        G = json.loads((dia / "episodio.json").read_text(encoding="utf-8"))
        cap = json.loads((dia / "capitulos.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    k = max([i for i, c in enumerate(cap) if c["t"] <= t] or [0])
    s = next((x for x in G.get("secciones", []) if x.get("titulo") == cap[k]["titulo"]), None)
    if not s:
        return ""
    pal = " ".join(p.get("di", "") for p in s.get("pasos", [])).split()
    fin = cap[k + 1]["t"] if k + 1 < len(cap) else cap[k]["t"] + 30
    q = (t - cap[k]["t"]) / max(1.0, fin - cap[k]["t"])
    i = int(q * len(pal))
    return " ".join(pal[max(0, i - 6):i + 8])


def main(dias=21, futbol=False):
    import sys as _s
    if futbol and "futbol" not in _s.argv:
        _s.argv.append("futbol")
    import subir
    from googleapiclient.discovery import build
    cred = subir.credenciales()
    yt = build("youtube", "v3", credentials=cred)
    ya = build("youtubeAnalytics", "v2", credentials=cred)
    hoy = date.today()
    ini = hoy - timedelta(days=dias + 3)
    md = [f"# Retención de los vídeos largos de {'Grada 47' if futbol else 'El Hoyformativo'} (últimos {dias} días)", ""]
    for k in range(dias, 0, -1):
        f = (hoy - timedelta(days=k)).isoformat()
        dia = RAIZ / "dia" / (f + ("-futbol" if futbol else ""))
        try:
            vid = json.loads((dia / "youtube.json").read_text(encoding="utf-8"))["id"]
        except (OSError, ValueError, KeyError):
            continue
        it = (yt.videos().list(part="status,contentDetails,statistics,snippet", id=vid).execute().get("items") or [None])[0]
        if not it or it["status"]["privacyStatus"] != "public":
            continue
        dur, vistas = _dur(it["contentDetails"]["duration"]), int(it["statistics"].get("viewCount", 0))
        try:
            r = ya.reports().query(ids="channel==MINE", startDate=str(ini), endDate=str(hoy), metrics="audienceWatchRatio",
                                   dimensions="elapsedVideoTimeRatio", filters=f"video=={vid}").execute()
            curva = sorted((float(x), float(y)) for x, y in (r.get("rows") or []))
        except Exception as e:
            curva = []
            md.append(f"(sin curva de {vid}: {type(e).__name__})")
        md += [f"## {f} · {it['snippet']['title'][:70]}", f"{vistas} vistas · {dur} s", ""]
        if not curva:
            md += ["Sin datos de retención todavía (pocas vistas o datos aún no publicados por YouTube).", ""]
            continue
        p = lambda t: f"{(_en(curva, t, dur) or 0) * 100:.0f} %"   # noqa: E731
        md.append(f"- A los 3 s: {p(3)} · a los 10 s: {p(10)} · a la mitad: {p(dur / 2)} · al final: {p(dur - 2)}")
        try:
            cap = json.loads((dia / "capitulos.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            cap = []
        for i, c in enumerate(cap):
            t1 = cap[i + 1]["t"] if i + 1 < len(cap) else dur
            a, b = _en(curva, c["t"] + 0.5, dur) or 0, _en(curva, t1 - 0.5, dur) or 0
            md.append(f"- {c['titulo'][:50]}: entra {a * 100:.0f} % → sale {b * 100:.0f} % "
                      f"({(a - b) * 100 / max(1.0, t1 - c['t']):.1f} puntos por segundo)")
        peor, t_p = 0.0, None
        for t in range(0, max(1, dur - 5)):
            caida = (_en(curva, t, dur) or 0) - (_en(curva, t + 5, dur) or 0)
            if t > 3 and caida > peor:
                peor, t_p = caida, t
        if t_p is not None:
            md.append(f"- Donde más gente se va: del segundo {t_p} al {t_p + 5} (−{peor * 100:.0f} puntos). La voz decía: "
                      f"«{_texto_en(dia, t_p + 2)}»")
        md.append("")
    txt = "\n".join(md)
    (RAIZ / "archivo" / f"retencion_largos{'_futbol' if futbol else ''}.md").write_text(txt + "\n", encoding="utf-8")
    return txt


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "futbol"]
    print(main(int(a[0]) if a else 21, "futbol" in sys.argv))
