"""FONDOS EN MOVIMIENTO (24-dic-2026, prueba pedida por el usuario: «haz un vídeo corto de prueba con Pixabay o Pexels para
comparar y ver si realmente mejora»). Busca un clip gratis (licencia de Pexels / de Pixabay: uso comercial sin atribución
obligatoria) con la API oficial, lo descarga en cache/fondos_video/ y lo deja listo para presentador.py: vertical
1080x1920, 30 fps, sin sonido y en bucle de ida y vuelta (sin salto al repetirse).
Claves gratis en el .env: PEXELS_KEY y/o PIXABAY_KEY (este programa las lee; nunca se imprimen).
Uso: python fondos_video.py "busqueda en inglés" [pexels|pixabay] [n=3]   -> lista candidatos y prepara el primero"""
from __future__ import annotations

import json
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).parent
CACHE = RAIZ / "cache" / "fondos_video"


def _clave(nombre):
    try:
        for l in (RAIZ / ".env").read_text(encoding="utf-8").splitlines():
            if l.startswith(nombre + "="):
                return l.split("=", 1)[1].strip()
    except OSError:
        pass
    return ""


def _json(url, cab=None):
    req = urllib.request.Request(url, headers={"User-Agent": "fondos-video/1.0", **(cab or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def busca(q, fuente=None, n=3):
    """[{id, fuente, url_pagina, mp4, w, h, dur, autor}] de los mejores clips (HD, 8-40 s)."""
    out = []
    if fuente in (None, "pexels") and _clave("PEXELS_KEY"):
        d = _json("https://api.pexels.com/videos/search?" + urllib.parse.urlencode({"query": q, "per_page": 15}),
                  {"Authorization": _clave("PEXELS_KEY")})
        for v in d.get("videos", []):
            fs = sorted([f for f in v["video_files"] if f.get("height") and f["file_type"] == "video/mp4"
                         and min(f["width"], f["height"]) >= 1080], key=lambda f: f["width"] * f["height"])
            if fs and 8 <= v["duration"] <= 40:
                out.append({"id": f"pexels-{v['id']}", "fuente": "Pexels", "url_pagina": v["url"], "mp4": fs[0]["link"],
                            "w": fs[0]["width"], "h": fs[0]["height"], "dur": v["duration"], "autor": v["user"]["name"]})
    if fuente in (None, "pixabay") and _clave("PIXABAY_KEY"):
        d = _json("https://pixabay.com/api/videos/?" + urllib.parse.urlencode(
            {"key": _clave("PIXABAY_KEY"), "q": q, "per_page": 15, "safesearch": "true"}))
        for v in d.get("hits", []):
            f = v["videos"].get("large") or {}
            if f.get("url") and min(f["width"], f["height"]) >= 1080 and 8 <= v["duration"] <= 40:
                out.append({"id": f"pixabay-{v['id']}", "fuente": "Pixabay", "url_pagina": v["pageURL"], "mp4": f["url"],
                            "w": f["width"], "h": f["height"], "dur": v["duration"], "autor": v["user"]})
    if not out and not (_clave("PEXELS_KEY") or _clave("PIXABAY_KEY")):
        raise SystemExit("Falta PEXELS_KEY o PIXABAY_KEY en el .env (claves gratis de pexels.com/api y pixabay.com/api/docs).")
    out.sort(key=lambda c: (c["h"] < c["w"] * 0.9, -c["dur"]))   # primero los verticales
    return out[:n]


def prepara(c, segundos=12):
    """Descarga y deja el clip en vertical 1080x1920, 30 fps, ida y vuelta (2 x segundos). Devuelve la ruta."""
    CACHE.mkdir(parents=True, exist_ok=True)
    final = CACHE / f"{c['id']}.mp4"
    if final.exists():
        return final
    bruto = CACHE / f"{c['id']}_bruto.mp4"
    if not bruto.exists():
        req = urllib.request.Request(c["mp4"], headers={"User-Agent": "fondos-video/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            bruto.write_bytes(r.read())
    filtro = (f"[0:v]trim=0:{segundos},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:force_original_aspect_ratio=increase,"
              "crop=1080:1920,format=yuv420p,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0[v]")
    import imageio_ffmpeg
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", str(bruto), "-filter_complex", filtro, "-map", "[v]",
                    "-an", "-c:v", "libx264", "-crf", "18", "-preset", "fast", str(final)], check=True)
    (CACHE / f"{c['id']}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
    return final


if __name__ == "__main__":
    a = sys.argv[1:]
    fuente = next((x for x in a if x in ("pexels", "pixabay")), None)
    resto = [x for x in a if x not in ("pexels", "pixabay")]
    cs = busca(resto[0], fuente, int(resto[1]) if len(resto) > 1 else 3)
    for c in cs:
        print(f"{c['id']}  {c['w']}x{c['h']}  {c['dur']} s  {c['autor']}  {c['url_pagina']}")
    if cs:
        print("preparado:", prepara(cs[0]))
