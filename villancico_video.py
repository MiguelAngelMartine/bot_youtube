"""VÍDEO DEL VILLANCICO (24-dic-2026, Grada 47; el usuario: «el vídeo tiene que ser alegre, dinámico y con ambiente
navideño»). Vertical 1080x1920 a 30 fps sobre el recitado de Tristán (recita.py; los tiempos de cada verso, en
<audio>.tiempos.json): fondos navideños de la biblioteca, nieve, guirnalda de luces que parpadea a compás, la letra en
pantalla tipo karaoke (la palabra que suena, en dorado), los personajes botando al ritmo y billetes cayendo en los
estribillos. Uso: python villancico_video.py audio.wav guion.json salida.mp4
guion.json = {"titulo": str, "secciones": [{"desde": verso, "fondo": ruta, "figuras": [rutas], "billetes": bool,
                                            "lluvia": bool}]}"""
from __future__ import annotations

import json
import math
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
F = RAIZ / "fuentes"
ORO, ROJO, VERDE = (255, 205, 60), (220, 30, 45), (30, 160, 70)


def fuente(n, t):
    return ImageFont.truetype(str(F / n), t)


def cubre(im, w, h):
    k = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * k + 1), int(im.height * k + 1)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def _parte(texto, f, ancho):
    pal, lineas, l = texto.split(), [], ""
    for p in pal:
        if f.getlength((l + " " + p).strip()) > ancho and l:
            lineas.append(l)
            l = p
        else:
            l = (l + " " + p).strip()
    return lineas + ([l] if l else [])


def letra(d, texto, avance, y, pulso):
    """El verso en dos líneas como mucho; las palabras ya dichas, en dorado; la que suena, un poco más grande."""
    tam = 92
    f = fuente("Inter-Black.ttf", tam)
    lineas = _parte(texto, f, W - 120)
    while len(lineas) > 2 and tam > 60:
        tam -= 6
        f = fuente("Inter-Black.ttf", tam)
        lineas = _parte(texto, f, W - 120)
    letras = sum(len(w) for w in texto.split())
    dichas = avance * letras
    cuenta = 0
    for i, l in enumerate(lineas):
        x = (W - f.getlength(l)) / 2
        yy = y + i * int(tam * 1.18) - int(pulso * 6)
        for w in l.split():
            ya = cuenta + len(w) <= dichas
            ahora = cuenta <= dichas < cuenta + len(w)
            col = ORO if (ya or ahora) else (255, 255, 255)
            d.text((x, yy), w, font=f, fill=col, stroke_width=9, stroke_fill=(20, 10, 30))
            x += f.getlength(w + " ")
            cuenta += len(w)


def guirnalda(d, t, bpm):
    cols = [(255, 60, 60), (255, 210, 60), (60, 220, 90), (80, 160, 255), (255, 120, 220)]
    n = 16
    on = int(t * bpm / 60) % 2
    for i in range(n):
        x = 30 + i * (W - 60) / (n - 1)
        y = 40 + 34 * math.sin(math.pi * i / (n - 1))
        d.line([(x - 34, y - 6), (x + 34, y - 6)], fill=(40, 90, 40), width=5)
        c = cols[i % len(cols)]
        brillo = 1.0 if (i + on) % 2 else 0.45
        c = tuple(int(v * brillo) for v in c)
        d.ellipse([x - 13, y, x + 13, y + 30], fill=c)
        if brillo == 1.0:
            d.ellipse([x - 22, y - 9, x + 22, y + 39], outline=c + (90,), width=3)


class Nieve:
    def __init__(self, n=170, semilla=7):
        r = random.Random(semilla)
        self.c = [(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 7), r.uniform(40, 140), r.uniform(0, 6.28))
                  for _ in range(n)]

    def pinta(self, d, t):
        for x0, y0, rad, vel, fase in self.c:
            y = (y0 + vel * t) % (H + 20) - 10
            x = (x0 + 25 * math.sin(t * 0.8 + fase)) % W
            d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=(255, 255, 255, 210))


def billetes(capa, t, t_ini):
    r = random.Random(3)
    f = fuente("Inter-Black.ttf", 46)
    for k in range(22):
        x0, v, giro, ret = r.uniform(40, W - 40), r.uniform(380, 620), r.uniform(-90, 90), r.uniform(0, 3.0)
        tt = t - t_ini - ret
        if tt < 0:
            continue
        y = -120 + v * tt
        if y > H + 100:
            continue
        b = Image.new("RGBA", (190, 96), (0, 0, 0, 0))
        bd = ImageDraw.Draw(b)
        bd.rounded_rectangle([0, 0, 189, 95], 10, fill=(70, 160, 90, 240), outline=(30, 90, 40), width=5)
        bd.ellipse([65, 18, 125, 78], outline=(230, 255, 230), width=4)
        bd.text((95, 48), "€", font=f, fill=(240, 255, 240), anchor="mm")
        b = b.rotate(giro * tt + giro, expand=True)
        capa.alpha_composite(b, (int(x0 - b.width / 2), int(y)))


def lluvia(d, t):
    r = random.Random(11)
    for _ in range(140):
        x0, y0, v = r.uniform(0, W), r.uniform(0, H), r.uniform(1400, 2000)
        y = (y0 + v * t) % H
        d.line([(x0, y), (x0 - 8, y + 34)], fill=(190, 210, 255, 150), width=3)


def main(audio, guion, salida):
    import imageio_ffmpeg
    import soundfile as sf
    g = json.loads(Path(guion).read_text(encoding="utf-8"))
    tiempos = json.loads(Path(audio).with_suffix(".tiempos.json").read_text(encoding="utf-8"))
    bpm, versos = tiempos["bpm"], tiempos["versos"]
    x, sr = sf.read(str(audio))
    total = max(len(x) / sr, versos[-1]["t0"] + versos[-1]["dur"] + 2.8)   # que el «¡Feliz Navidad!» se lea
    secs = g["secciones"]
    for i, s in enumerate(secs):
        s["t0"] = versos[s["desde"]]["t0"] - (0.25 if i else 0)
        s["fondo_im"] = cubre(Image.open(RAIZ / s["fondo"]).convert("RGB"), int(W * 1.08), int(H * 1.08))
        figs = []
        for fp in s.get("figuras", []):
            im = Image.open(RAIZ / fp).convert("RGBA")
            k = 1060 / im.height
            figs.append(im.resize((int(im.width * k), 1060), Image.LANCZOS))
        s["figs"] = figs
    nieve = Nieve()
    ft = fuente("Bangers-Regular.ttf", 112)
    logo = Image.open(RAIZ / "futbol/imagenes/Canal/Grada47_logo_perfil.png").convert("RGBA").resize((120, 120))
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
           f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(audio), "-c:v", "libx264", "-preset", "medium", "-crf", "19",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "apad", "-t", f"{total:.2f}", str(salida)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(total * FPS)
    for fr in range(n):
        t = fr / FPS
        si = max(i for i, s in enumerate(secs) if s["t0"] <= t or i == 0)
        s = secs[si]
        fin_s = secs[si + 1]["t0"] if si + 1 < len(secs) else total
        q = (t - s["t0"]) / max(1, fin_s - s["t0"])
        z = 1.0 + 0.07 * q                                   # acercamiento lento en cada sección
        bg = s["fondo_im"]
        cw, ch = int(W * 1.08 / z), int(H * 1.08 / z)
        bx, by = (bg.width - cw) // 2, (bg.height - ch) // 2
        img = bg.crop((bx, by, bx + cw, by + ch)).resize((W, H), Image.BILINEAR).convert("RGBA")
        pulso = abs(math.sin(math.pi * t * bpm / 60))         # bota a cada tiempo
        if t - s["t0"] < 0.18 and si:                         # destello al cambiar de sección
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(160 * (1 - (t - s["t0"]) / 0.18)))))
        capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        if s.get("lluvia"):
            lluvia(d, t)
        figs = s["figs"]
        for k, fg in enumerate(figs):
            cx = W / 2 if len(figs) == 1 else (W * (0.28 if k == 0 else 0.72))
            ent = min(1.0, (t - s["t0"]) / 0.35) if si else 1.0
            ent = 1 - (1 - ent) ** 3
            yb = H - fg.height + 110 + int((1 - ent) * 500) - int(pulso * 34 * (1 if k % 2 == 0 else -1) + 17)
            ang = 3.5 * math.sin(math.pi * t * bpm / 60 + k * 1.7)
            f2 = fg.rotate(ang, resample=Image.BICUBIC, expand=True)
            capa.alpha_composite(f2, (int(cx - f2.width / 2), int(yb)))
        if s.get("billetes"):
            billetes(capa, t, s["t0"])
        nieve.pinta(d, t)
        guirnalda(d, t, bpm)
        # título
        tit = g["titulo"]
        d.text((W / 2, 205), tit, font=ft, fill=ORO, stroke_width=10, stroke_fill=ROJO, anchor="mm")
        capa.alpha_composite(logo, (W - 150, H - 160))
        # la letra: el verso que suena (hasta que entra el siguiente)
        vi = max([i for i, v in enumerate(versos) if v["t0"] - 0.12 <= t] or [-1])
        final = t > versos[-1]["t0"] + versos[-1]["dur"] + 0.6
        if vi >= 0 and not final:
            v = versos[vi]
            av = min(1.0, max(0.0, (t - v["t0"]) / max(0.3, v["dur"])))
            letra(d, v["verso"], av, 760, pulso)
        if final:                                            # final: felicitación, en el sitio de la letra
            fz = fuente("Bangers-Regular.ttf", 150)
            d.text((W / 2, 820), "¡FELIZ NAVIDAD!", font=fz, fill=(255, 255, 255), stroke_width=12,
                   stroke_fill=VERDE, anchor="mm")
        img.alpha_composite(capa)
        p.stdin.write(img.convert("RGB").tobytes())
        if fr % 300 == 0:
            print(f"  {t:.0f}/{total:.0f} s", flush=True)
    p.stdin.close()
    p.wait()
    return salida


if __name__ == "__main__":
    print(main(*sys.argv[1:4]))
