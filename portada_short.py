"""PORTADA DE LOS SHORTS (27-nov-2026, el usuario: «en los shorts podemos poner en el fotograma 1 la miniatura y después
elegir ese fotograma como miniatura»). Para cada Short del formato presentador:
  1) dibuja la portada vertical (1080×1920): el fondo del Short, la persona (o las dos del cruce) con su imagen de
     Imagenes/Políticos SIN TOCAR la cara (solo escala), la frase gancho grande con la palabra destacada en amarillo y el
     rótulo de quién; nada se pisa (el texto va por encima de las cabezas);
  2) la guarda en shorts/short_N_portada.png (subir.py la pone como miniatura con thumbnails.set);
  3) la mete en el PRIMER FOTOGRAMA del vídeo (sustituye al fotograma 0, el audio no se mueve), para que el fotograma
     que YouTube coja para el feed sea también la portada.
Uso: python portada_short.py AAAA-MM-DD [N ...]   (sin N: todos los Shorts del día)"""
from __future__ import annotations

import os
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import presentador as P

RAIZ = Path(__file__).parent
W, H = 1080, 1920
BLANCO = (255, 255, 255)


def _fondo(S, carpeta, n):
    fondos, _, _ = P.catalogo()
    cache = carpeta / f"fondo_short_{n}.json"
    prota = S.get("protagonista") or S.get("quien", "")    # 3-dic-2026: el sitio del protagonista (su fondo de cita)
    if (S.get("fondos_quien") or {}).get(prota) and (P.IMG / "Fondos" / S["fondos_quien"][prota]).exists():
        ruta = P.IMG / "Fondos" / S["fondos_quien"][prota]
    elif S.get("fondo") and (P.IMG / "Fondos" / S["fondo"]).exists():
        ruta = P.IMG / "Fondos" / S["fondo"]
    else:
        ruta = P.elige_fondos([f"{S.get('titulo', '')}. {S.get('contexto', '')}"], fondos, cache)[0]
    im = Image.open(ruta).convert("RGB")
    k = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")


def _personas(S):
    """Quién sale: el protagonista y, si lo hay, quien le replica (o la segunda persona con cita)."""
    if S.get("portada_quien"):                           # 3-dic-2026: el guion puede fijar quién sale en la portada
        return [q for q in S["portada_quien"] if q][:4]   # 11-dic-2026: hasta tres; 12-dic-2026: cuatro («Los herederos»)
    # 3-dic-2026 (el usuario, con la portada de Simeone: «los primeros fotogramas de este estilo, con el personaje y la
    # frase gancho de turno»): por defecto, SOLO el protagonista, en plano medio con la cara grande
    return [q for q in [S.get("protagonista") or S.get("quien", "")] if q]
    out = [S.get("quien", "")]
    rep = (S.get("replica") or {}).get("quien")
    if rep:
        out.append(rep)
    else:
        for q in (S.get("quien_citas") or {}).values():
            if q and q not in out and q not in ("PSOE", "PP", "Vox", "Sumar", "Podemos", "Gobierno"):
                out.append(q)
                break
    return [q for q in out if q][:2]


def _frase(S):
    t = (S.get("portada") or S.get("gancho") or S.get("cita") or "").strip().strip("«»\"").rstrip(".")
    if not S.get("portada") and len(t.split()) > 9:      # 3-dic-2026: el trozo de la cita con la palabra destacada
        trozos = [x.strip(" .…,;:") for x in re.split(r"(?<=[.…;:!?])\s+|,\s+", t) if x.strip(" .…,;:")]
        dn = P._n(S.get("destaca") or "")
        buenos = [x for x in trozos if len(x.split()) <= 9 and dn and dn in P._n(x)]
        if buenos:
            t = buenos[0]
    palabras = t.split()
    if len(palabras) > 9:                                 # la portada se lee de un vistazo: como mucho 9 palabras
        t = " ".join(palabras[-9:]) if S.get("portada") else " ".join(palabras[:9]) + "…"
    return t[:1].upper() + t[1:]


def _texto(d, lineas, f, y, destaca, trazo=7):
    dn = P._n(destaca or "")
    for ln in lineas:
        x = (W - f.getlength(ln)) / 2
        for w in ln.split(" "):
            amarillo = dn and P._n(w).strip(" .,;:¿?¡!«»") in dn.split()
            col = P.AMARILLO if amarillo else BLANCO
            d.text((x, y), w, font=f, fill=col + (255,), stroke_width=trazo, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(w + " ")
        y += int(f.size * 1.12)
    return y


def portada(fecha, n, fuente=None, salida=None):
    dia = RAIZ / "dia" / fecha
    carpeta = dia / "shorts"
    S = json.loads((carpeta / f"short_{n}.json").read_text(encoding="utf-8"))
    if S.get("portada_fija") and (carpeta / S["portada_fija"]).exists():   # 18-dic-2026: portada elegida por el
        out = Path(salida) if salida else carpeta / f"short_{n}_portada.png"   # usuario entre varias, ya hecha (1080×1920)
        Image.open(carpeta / S["portada_fija"]).convert("RGB").resize((W, H), Image.LANCZOS).save(out)
        return out
    lienzo = _fondo(S, carpeta, n)
    # oscurece arriba (texto) y abajo (rótulo) para que se lea sobre cualquier fondo
    g = Image.linear_gradient("L").resize((W, H))
    capa = Image.new("RGBA", (W, H), (6, 10, 22, 255))
    # 13-dic-2026 (portada de los árbitros en el CTA): "portada_claro" en el guion, la imagen manda (velo suave)
    claro = bool(S.get("portada_claro"))
    capa.putalpha(g.point((lambda v: int(30 + 0.2 * v)) if claro else (lambda v: int(110 + 0.35 * v))))
    lienzo.alpha_composite(capa)
    arriba = Image.new("RGBA", (W, 760), (6, 10, 22, 255))
    arriba.putalpha(Image.linear_gradient("L").rotate(180).resize((W, 760)).point(
        (lambda v: int(v * 0.3)) if claro else (lambda v: int(v * 0.75))))
    lienzo.alpha_composite(arriba, (0, 0))
    # personas (la cara, intacta: solo se escala)
    _, _, pols = P.catalogo()
    P.fija_figuras(S, P.RAIZ / "dia" / fecha)
    gente = [(q, P.figura_de(q, pols, {})) for q in _personas(S)]
    gente = [(q, r) for q, r in gente if r]
    top_cabeza = H
    if gente:
        alto = int(H * (0.67 if len(gente) == 1 else 0.72 if len(gente) == 3 else 0.66 if len(gente) == 4 else 0.60))
        figs = [P.recorte(r, alto) for _, r in gente]
        if len(figs) == 4:                            # 12-dic-2026: cuatro; los dos del centro, delante
            esc = min(1.0, (W / 2.5) / max(f.width for f in figs))
            figs = [f.resize((int(f.width * esc * (1.05 if i in (1, 2) else 0.92)),
                              int(f.height * esc * (1.05 if i in (1, 2) else 0.92))), Image.LANCZOS)
                    for i, f in enumerate(figs)]
            xs = [0.13, 0.38, 0.62, 0.87]
            pos = [(int(W * xs[i]) - figs[i].width // 2, H - figs[i].height + (30 if i in (1, 2) else 0)) for i in range(4)]
            orden = [0, 3, 1, 2]
            figs, pos = [figs[i] for i in orden], [pos[i] for i in orden]
        elif len(figs) == 3:                            # 11-dic-2026: trío; el del medio, delante y algo más grande
            esc = min(1.0, (W / 1.9) / max(f.width for f in figs))
            figs = [f.resize((int(f.width * esc * (1.08 if i == 1 else 0.92)), int(f.height * esc * (1.08 if i == 1 else 0.92))),
                             Image.LANCZOS) for i, f in enumerate(figs)]
            pos = [(W // 5 - figs[0].width // 2 - 40, H - figs[0].height),
                   ((W - figs[1].width) // 2, H - figs[1].height + 30),
                   (4 * W // 5 - figs[2].width // 2 + 40, H - figs[2].height)]
            orden = [0, 2, 1]                         # se pinta el del medio el último, delante
            figs, pos = [figs[i] for i in orden], [pos[i] for i in orden]
        elif len(figs) == 2:
            esc = min(1.0, (W / 2 + 130) / max(f.width for f in figs))   # los brazos de fuera pueden salir
            figs = [f.resize((int(f.width * esc), int(f.height * esc)), Image.LANCZOS) for f in figs]
            pos = [(W // 4 - figs[0].width // 2 - 20, H - figs[0].height),
                   (3 * W // 4 - figs[1].width // 2 + 20, H - figs[1].height)]
        else:                                         # 3-dic-2026 (portada «de miniatura»): plano medio, cara grande
            # 13-dic-2026: con una foto de medio cuerpo (Laporta con chubasquero) el plano medio era solo cara y borroso:
            # el guion puede fijar la escala («portada_escala») y qué parte de la figura se ve («portada_ve», 0-1)
            k_ = float(S.get("portada_escala") or 1.45)
            figs = [figs[0].resize((int(figs[0].width * k_), int(figs[0].height * k_)), Image.LANCZOS)]
            pos = [((W - figs[0].width) // 2, H - int(figs[0].height * float(S.get("portada_ve") or 0.62)))]
        for f, (x, y) in zip(figs, pos):
            capa_f = Image.new("RGBA", (W, H), (0, 0, 0, 0))   # capa entera: admite figuras que salen por el borde
            capa_f.paste(P.sombra(f), (x + 14, y + 10))
            lienzo.alpha_composite(capa_f)
            capa_f = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            capa_f.paste(f, (x, y))
            lienzo.alpha_composite(capa_f)
            top_cabeza = min(top_cabeza, y)
    d = ImageDraw.Draw(lienzo)
    # cabecera de la marca
    d.rectangle([0, 0, W, 12], fill=P.ROJO + (255,))
    d.rectangle([0, 12, W, 18], fill=P.AMARILLO + (255,))
    fm = P.fuente("Inter-Black.ttf", 40)
    # 29-nov-2026: el fútbol va en su propio canal, Grada 47: nunca la marca de El Hoyformativo
    m1, m2, c2 = (("GRADA ", "47", (150, 240, 30)) if str(fecha).endswith("-futbol") or
                  any(str(a).endswith("-futbol") for a in sys.argv[1:])
                  else ("EL HOY ", "FORMATIVO", P.AMARILLO))
    d.text((W // 2 - fm.getlength(m1 + m2) / 2, 70), m1, font=fm, fill=BLANCO + (255,), anchor="lm")
    d.text((W // 2 - fm.getlength(m1 + m2) / 2 + fm.getlength(m1), 70), m2, font=fm,
           fill=c2 + (255,), anchor="lm")
    # la frase, grande, en el hueco sobre las cabezas (si no cabe, se reduce la letra; nunca pisa una cara)
    # 5-dic-2026 (portada «3.000 millones», que no dijo Laporta): comillas SOLO si la frase es literal, es decir, está
    # dentro de una cita del guion (NORMAS: comillas solo si es literal)
    citas = [P._n(c) for c in re.findall(r"«([^»]+)»", S.get("voz", ""))] + [P._n(c) for c in (S.get("quien_citas") or {})]
    frase = _frase(S)
    if any(P._n(frase) in c for c in citas):
        frase = "«" + frase + "»"
    limite = (top_cabeza if gente else int(H * 0.62)) - 40
    y0 = int(S.get("portada_y") or 150)               # 13-dic-2026: la frase más abajo (p. ej. bajo un rótulo del fondo)
    if S.get("portada_y"):
        limite = max(limite, y0 + 420)
    # 5-dic-2026 (el usuario, portada «Se vende»: «un se vende más grande y una fuente más impactante»):
    # "portada_estilo": "cartel" -> frase corta en mayúsculas, letra Anton (condensada y gruesa) y mucho más grande
    cartel = S.get("portada_estilo") == "cartel"
    if cartel:
        frase = frase.upper()
    tamanos = (340, 310, 280, 250, 220, 190, 160, 130) if cartel else (128, 116, 104, 94, 84, 76, 68)
    for tam in tamanos:
        # 12-dic-2026: "portada_fuente" en el guion (o fuente=… para comparar) cambia la letra de la frase
        # 12-dic-2026 (el usuario, comparativa de 9 letras: «la 9, para todas las portadas a partir de ahora»): Bangers
        f = P.fuente(fuente or S.get("portada_fuente") or "Bangers-Regular.ttf", tam)
        lineas = P.envuelve(frase, f, W - (70 if cartel else 110))
        alto_txt = len(lineas) * int(tam * 1.12)
        if len(lineas) <= (2 if cartel else 4) and y0 + alto_txt + 110 <= limite \
                and max(f.getlength(l) for l in lineas) <= W - (70 if cartel else 110):   # 12-dic-2026: «HEREDEROS» se cortaba
            break
    y = _texto(d, lineas, f, y0, S.get("destaca") or "", trazo=12 if cartel else 7)
    if cartel and "Anton" in f.path:                  # Anton baja más de su caja: el rótulo, algo más abajo
        y += int(f.size * 0.22)
    # rótulo de quién lo dice, bajo la frase
    # 11-dic-2026: sin cita (quien vacío) el rótulo salía rojo y vacío: va el nombre de quien sale en la portada
    nom = S.get("quien") or next(iter(S.get("portada_quien") or []), "") or S.get("protagonista") or ""
    quien = ((S.get("nombres_cortos") or {}).get(nom) or nom).upper()
    if not S.get("quien") and len(S.get("portada_quien") or []) >= 3:   # 11-dic-2026: el trío, los tres apellidos
        quien = " · ".join(((S.get("nombres_cortos") or {}).get(q) or q).split()[-1].upper() for q in S["portada_quien"][:4])
    if S.get("portada_rotulo"):                       # 12-dic-2026: rótulo libre («PENALTIS») en vez del nombre
        quien = S["portada_rotulo"].upper()
    if S.get("replica"):
        quien = f"{quien.split()[-1]} VS {S['replica']['quien'].upper().split()[-1]}"
    fr = P.fuente("Inter-Black.ttf", 46)
    while fr.getlength(quien) + 60 > W - 40 and fr.size > 26:   # 12-dic-2026: cuatro apellidos, que quepan
        fr = P.fuente("Inter-Black.ttf", fr.size - 2)
    wq = int(fr.getlength(quien)) + 60
    y += 18
    d.rectangle([(W - wq) // 2, y, (W + wq) // 2, y + 74], fill=P.ROJO + (255,))
    d.text((W // 2, y + 37), quien, font=fr, fill=BLANCO + (255,), anchor="mm")
    if y + 74 > limite + 40:
        print(f"  AVISO short_{n}: el rótulo queda cerca de las cabezas ({y + 74} > {limite})")
    out = Path(salida) if salida else carpeta / f"short_{n}_portada.png"
    lienzo.convert("RGB").save(out)
    return out


def al_primer_fotograma(mp4, png):
    """Sustituye el fotograma 0 del vídeo por la portada (el audio se copia tal cual; la duración no cambia)."""
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
    mp4 = Path(mp4)
    tmp = mp4.with_name(mp4.stem + "_conportada.mp4")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(mp4), "-i", str(png), "-filter_complex",
                    "[1:v]scale=1080:1920,format=yuv420p[p];[0:v][p]overlay=0:0:enable='eq(n,0)'[v]",
                    "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "slow", "-crf", "0" if (Path(mp4).parent / ("pistas_" + Path(mp4).stem.split("_")[1])).exists() else "17",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(mp4)
    marca = mp4.with_name(mp4.stem + "_portada.ok")
    marca.write_text(png.name, encoding="utf-8")


def al_principio(mp4, png, seg=1.4):
    """3-dic-2026 (el usuario, para TikTok: «los primeros fotogramas, más tipo portada o miniatura, pero hecha con calidad»):
    la portada ocupa el primer segundo largo del vídeo (4-dic-2026: 1,4 s, lo mismo que el «gancho» de presentador.py que
    tapa; con 1,2 s asomaban 0,2 s del gancho, un destello raro), con un leve acercamiento; el audio sigue tal cual (la voz ya
    arranca con el gancho) y la duración no cambia."""
    import imageio_ffmpeg
    import tempfile
    FF = imageio_ffmpeg.get_ffmpeg_exe()
    mp4 = Path(mp4)
    tmp = mp4.with_name(mp4.stem + "_conportada.mp4")
    n_ = int(round(seg * 30)) + 2                      # 4-dic-2026: +2 fotogramas, que el del segundo 1,40 también
    seg += 2 / 30                                       # es del gancho (asomaba un fotograma con el nombre completo)
    # 4-dic-2026 (el usuario: «el inicio tiene las imágenes poco fluidas»): zoompan de ffmpeg recorta en píxeles enteros y
    # el acercamiento iba a saltos. Ahora cada fotograma se recorta con coordenadas decimales (PIL, box) y con una curva
    # suave (frena al final), así el movimiento es continuo.
    src = Image.open(png).convert("RGB")
    ancho, alto = src.size
    with tempfile.TemporaryDirectory() as d:
        for i in range(n_):
            u = i / max(n_ - 1, 1)
            z = 1.0 + 0.06 * (1 - (1 - u) ** 2)              # de 1,00 a 1,06, frenando al final
            w, h = ancho / z, alto / z
            x0, y0 = (ancho - w) / 2, (alto - h) / 2
            src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).save(f"{d}/{i:03d}.png")
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(mp4), "-framerate", "30", "-i", f"{d}/%03d.png",
                        "-filter_complex",
                        "[1:v]format=yuv420p,setpts=PTS-STARTPTS[p];"
                        f"[0:v][p]overlay=0:0:eof_action=pass:enable='lt(t,{seg})'[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "slow", "-crf", "0" if (Path(mp4).parent / ("pistas_" + Path(mp4).stem.split("_")[1])).exists() else "17",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(mp4)
    mp4.with_name(mp4.stem + "_portada.ok").write_text(png.name, encoding="utf-8")


def hecha(mp4):
    """True si el vídeo ya lleva la portada en el fotograma 0 (y no se ha vuelto a renderizar desde entonces)."""
    m = Path(mp4).with_name(Path(mp4).stem + "_portada.ok")
    return m.exists() and m.stat().st_mtime >= Path(mp4).stat().st_mtime - 5


def main(fecha, ns=None):
    carpeta = RAIZ / "dia" / fecha / "shorts"
    if not ns:
        ns = sorted({re.sub(r"\D", "", f.stem) for f in carpeta.glob("short_*.mp4") if re.fullmatch(r"short_\d+", f.stem)},
                    key=int)
    for n in ns:
        mp4 = carpeta / f"short_{n}.mp4"
        if not mp4.exists():
            continue
        png = portada(fecha, n)
        if not hecha(mp4):
            al_principio(mp4, png)
        print(f"short_{n}: portada -> {png.name} (en el primer segundo del vídeo)")
        acabado(fecha, n, carpeta, mp4)


def acabado(fecha, n, carpeta, mp4):
    """13-dic-2026 (aprobado por el usuario tras la prueba del 8-0): postproducción (postpro.py) y revisores automáticos
    de imagen y sonido; el resumen y la hoja de contactos van por Telegram. Sin pistas (render antiguo), no hace nada."""
    pistas = carpeta / f"pistas_{n}"
    if not pistas.exists():
        return
    import postpro
    import revisor_imagen as RI
    import revisor_sonido as RS
    post = carpeta / f"short_{n}_post.mp4"
    postpro.postpro(fecha, n, post)
    post.replace(mp4)                                  # el sin pérdida (pesado) se sustituye por el acabado
    mp4.with_name(mp4.stem + "_portada.ok").touch()   # la portada ya va dentro: otra pasada no la vuelve a meter
    import shutil
    shutil.rmtree(pistas_copia := carpeta / f"pistas_{n}_usadas", ignore_errors=True)
    pistas.rename(pistas_copia)                        # ya hecho: otra pasada de la portada no lo repite
    texto = f"Short {n} de {fecha}: revisión automática\n"
    try:
        rev = RI.informe(fecha, n)
        texto += "IMAGEN\n" + RI.en_llano(rev) + "\n"
    except Exception as e:
        texto += f"IMAGEN: el revisor falló ({type(e).__name__}: {e})\n"
    try:
        texto += "SONIDO\n" + RS.en_llano(RS.revisa(mp4, pistas_copia))
    except Exception as e:
        texto += f"SONIDO: el revisor falló ({type(e).__name__}: {e})"
    print(texto)
    try:
        import notifica
        hoja = carpeta / f"short_{n}_contactos.jpg"
        if hoja.exists():
            notifica.manda_foto(fecha, hoja, texto[:1000])
    except Exception as e:
        print(f"(aviso de revisión sin mandar: {type(e).__name__})")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    main(a[0], a[1:] or None)
