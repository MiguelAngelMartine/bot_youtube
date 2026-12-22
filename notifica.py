"""Aviso al DIRECTOR por Telegram cuando hay un video listo para revisar: el parte del dia resumido, la miniatura y la
copia ligera del episodio; o un video suelto (un corto) con --video.
Usa el canal KRAKEN del proyecto anterior (TELEGRAM_KRAKEN_TOKEN y TELEGRAM_KRAKEN_CHAT_ID), elegido por el usuario el
1-nov-2026. Lo busca en el .env de este proyecto o en el del proyecto Kraken (en el PC, ../kraken-futures-bot; en el
servidor, ../kraken_bot/allweather_bot). Nunca imprime las claves.
Uso: python notifica.py AAAA-MM-DD [--error "texto"] [--video ruta.mp4 ["texto"]] [--audio ruta.mp3 "texto"] [--aviso "texto"]"""
from __future__ import annotations
import json

import sys
from pathlib import Path

import requests

RAIZ = Path(__file__).parent
ENVS = (RAIZ / ".env", RAIZ.parent / "kraken-futures-bot" / ".env", RAIZ.parent / "kraken_bot" / "allweather_bot" / ".env",
        RAIZ.parent / "kraken_bot" / ".env")
MAX_TG = 49 * 1024 * 1024                  # los bots de Telegram no pueden mandar ficheros de mas de 50 MB


def credenciales():
    for env in ENVS:
        if env.exists():
            kv = dict(l.split("=", 1) for l in env.read_text(encoding="utf-8").splitlines() if "=" in l and not l.startswith("#"))
            tok = kv.get("TELEGRAM_KRAKEN_TOKEN", "").strip().strip('"')
            chat = kv.get("TELEGRAM_KRAKEN_CHAT_ID", "").strip().strip('"')
            if tok and chat:
                return tok, chat
    raise SystemExit("sin credenciales de Telegram")


def envia(api, metodo, **kw):
    """Llama a la API y comprueba que Telegram lo acepta; si no, dice por que sin mostrar la URL (lleva la clave)."""
    r = requests.post(f"{api}/{metodo}", **kw)
    if not r.ok:
        raise SystemExit(f"Telegram rechazo {metodo}: {r.status_code} {r.json().get('description', '') if r.content else ''}")


def aviso_subida(info):
    """Aviso corto en cuanto hay un video subido a YouTube esperando a que el director lo publique (norma del 1-nov)."""
    tok, chat = credenciales()
    api = f"https://api.telegram.org/bot{tok}"
    if info.get("publica"):                            # 23-nov-2026: publicación programada
        txt = (f"▶️ {info.get('canal', 'El Hoyformativo')}: vídeo subido a YouTube y PROGRAMADO: se publica solo el {info['publica']} (hora de "
               f"Madrid). Puedes cambiar la hora o anularlo en Studio.\n{info['titulo']}\n{info['studio']}")
    else:
        txt = (f"▶️ {info.get('canal', 'El Hoyformativo')}: vídeo subido a YouTube como PRIVADO, listo para que lo revises y lo publiques.\n"
               f"{info['titulo']}\n{info['studio']}")
    if info.get("sustituye_a"):
        txt += "\n(Sustituye a la versión anterior de ese día, que se ha borrado.)"
    if info.get("avisos"):
        txt += "\nAvisos: " + "; ".join(info["avisos"])
    envia(api, "sendMessage", data={"chat_id": chat, "text": txt[:4000]}, timeout=30)


def _copia_tg(v):
    """22-dic-2026 (el Short del palmarés pesaba 93 MB y no llegó): copia comprimida que entra en Telegram (< 50 MB)."""
    import subprocess

    import imageio_ffmpeg
    out = v.with_name(v.stem + "_tg.mp4")
    if out.exists() and out.stat().st_mtime >= v.stat().st_mtime and out.stat().st_size < MAX_TG:
        return out
    for crf in (26, 30, 34):
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-i", str(v), "-vf",
                        "scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)'", "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", str(crf), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)], check=True)
        if out.stat().st_size < MAX_TG:
            return out
    return None


def manda_video(api, chat, v, texto):
    if v.stat().st_size >= MAX_TG:
        try:
            v = _copia_tg(v) or v
        except Exception:
            pass
    if v.stat().st_size < MAX_TG:
        with open(v, "rb") as fh:
            envia(api, "sendVideo", data={"chat_id": chat, "caption": texto, "supports_streaming": "true"},
                  files={"video": fh}, timeout=600)
    else:
        envia(api, "sendMessage", timeout=30, data={"chat_id": chat, "text":
              f"{texto}: ocupa {v.stat().st_size / 2**20:.0f} MB, demasiado para Telegram. Está en {v}"})


def manda_largo(dia, info):
    """3-dic-2026, el usuario: «pásame también los largos por Telegram siempre». Tras subir el largo (los dos canales)
    manda el vídeo; si pasa de 50 MB, una copia comprimida (720p, crf 28) que solo sirve para verlo en el móvil."""
    import subprocess
    tok, chat = credenciales()
    v = dia / "episodio.mp4"
    if v.stat().st_size >= MAX_TG:
        c = dia / "episodio_tg.mp4"
        if not c.exists() or c.stat().st_mtime < v.stat().st_mtime:
            ff = RAIZ / ".venv/lib/python3.10/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2"
            subprocess.run([str(ff) if ff.exists() else "ffmpeg", "-y", "-loglevel", "error", "-i", str(v),
                            "-vf", "scale=1280:-2", "-c:v", "libx264", "-crf", "28", "-preset", "veryfast",
                            "-c:a", "aac", "-b:a", "96k", str(c)], check=True, timeout=1800)
        v = c
    icono = "⚽" if info.get("canal") == "Grada 47" else "🗳️"
    manda_video(f"https://api.telegram.org/bot{tok}", chat, v,
                f"{icono} {info.get('canal', 'El Hoyformativo')} · vídeo largo · {info.get('titulo', '')}\n"
                f"Sale {info.get('publica') or 'cuando lo publiques'}: {info.get('url', '')}. Si no te gusta, dímelo antes de esa hora.")


def main(dia_txt, error=None, video=None, texto_video=None):
    tok, chat = credenciales()
    api = f"https://api.telegram.org/bot{tok}"
    dia = RAIZ / "dia" / dia_txt
    if error:
        envia(api, "sendMessage", data={"chat_id": chat, "text": f"⚠️ El Hoyformativo {dia_txt}: {error}"}, timeout=30)
        print("aviso de error enviado")
        return
    if video:
        v = Path(video) if Path(video).is_absolute() else RAIZ / video
        manda_video(api, chat, v, f"🗳️ El Hoyformativo · {dia_txt}\nListo para revisar: {texto_video or v.name}")
        print("aviso de video enviado")
        return
    parte = (dia / "parte_del_dia.md").read_text(encoding="utf-8") if (dia / "parte_del_dia.md").exists() else "(sin parte)"
    titulo = ""
    pub = dia / "publicacion.md"
    if pub.exists():
        for l in pub.read_text(encoding="utf-8").splitlines():
            if l.strip() and not l.startswith("#"):
                titulo = l.strip("*# ").strip()
                break
    yt = json.loads((dia / "youtube.json").read_text(encoding="utf-8")) if (dia / "youtube.json").exists() else None
    enlace = (f"\n\n▶️ Subido a YouTube como PRIVADO. Revísalo y publícalo tú:\n{yt['studio']}"
              + (f"\nAvisos: {'; '.join(yt['avisos'])}" if yt.get("avisos") else "")) if yt else ""
    texto = f"🗳️ El Hoyformativo · {dia_txt}\nListo para revisar.\n{titulo}{enlace}\n\n{parte[-2800:]}"
    envia(api, "sendMessage", data={"chat_id": chat, "text": texto[:4000]}, timeout=30)
    if (dia / "miniatura.png").exists():
        with open(dia / "miniatura.png", "rb") as fh:
            envia(api, "sendPhoto", data={"chat_id": chat, "caption": "Miniatura"}, files={"photo": fh}, timeout=60)
    v = dia / "episodio_720p.mp4"
    if v.exists():
        manda_video(api, chat, v, "Episodio (copia 720p)")
    for c in sorted(dia.glob("corto_s*.mp4")):
        manda_video(api, chat, c, f"Corto vertical ({c.stem})")
    print("aviso enviado")


def aviso_shorts(dia_txt, hechos):
    """Shorts subidos como privados (5-nov-2026): enlaces de Studio y, de cada uno, el vídeo y su portada."""
    from pathlib import Path
    tok, chat = credenciales()
    api = f"https://api.telegram.org/bot{tok}"
    prog = any(h.get("publica") for h in hechos)
    txt = [f"📱 El Hoyformativo · {dia_txt}: {len(hechos)} Shorts subidos a YouTube "
           + ("y PROGRAMADOS, con su portada de miniatura (se publican solos a la hora indicada):" if prog else "como PRIVADOS, para revisar y publicar:")]
    txt += [f"{k}. {h['titulo']}\n{h['studio']}" + (f"\n🕒 Se publica solo el {h['publica']} (cámbialo en Studio si quieres)"
                                                      if h.get("publica") else "") + (f"\n({h['aviso']})" if h.get("aviso") else "")
            for k, h in enumerate(hechos, 1)]
    import json as _j                                  # 10-nov: el largo del día, para el «Vídeo relacionado»
    yl = Path(__file__).parent / "dia" / dia_txt[:10] / "youtube.json"
    if yl.exists():
        largo = _j.loads(yl.read_text(encoding="utf-8"))
        txt.append(f"🔗 El comentario del canal con el enlace al largo («{largo.get('titulo', '')}») se pone solo cuando "
                   f"el Short esté público. No tienes que hacer nada; si quieres parar alguno, dímelo antes de su hora.")
    envia(api, "sendMessage", data={"chat_id": chat, "text": "\n\n".join(txt)[:4000]}, timeout=30)
    for k, h in enumerate(hechos, 1):
        portada = Path(h["portada"])
        if portada.exists():
            with open(portada, "rb") as fh:
                envia(api, "sendPhoto", data={"chat_id": chat, "caption": f"Short {k} · portada"}, files={"photo": fh},
                      timeout=60)
        v = portada.with_name(portada.name.replace("_portada.png", ".mp4"))
        if v.exists():
            manda_video(api, chat, v, f"Short {k}: {h['titulo']}")


def pide_ok(dia_txt, cual="largo"):
    """21-nov-2026 (el usuario: «para evitar bloqueos, los vídeos se suben a YouTube cuando yo los revise en Telegram y
    les dé el OK»): manda el vídeo para revisar y deja la marca de «pendiente de OK». NO sube nada."""
    import json as _j
    import time as _t
    tok, chat = credenciales()
    api = f"https://api.telegram.org/bot{tok}"
    dia = RAIZ / "dia" / dia_txt
    canal = "⚽ Grada 47" if dia_txt.endswith("-futbol") else "🗳️ El Hoyformativo"   # 22-dic-2026: los dos canales
    if cual == "largo":
        envia(api, "sendMessage", timeout=30, data={"chat_id": chat, "text":
              f"{canal} · {dia_txt}: vídeo largo listo para revisar. NO está en YouTube: se sube (privado) "
              f"cuando me des el OK."})
        if (dia / "miniatura.png").exists():
            with open(dia / "miniatura.png", "rb") as fh:
                envia(api, "sendPhoto", data={"chat_id": chat, "caption": "Miniatura"}, files={"photo": fh}, timeout=60)
        v = dia / "episodio_720p.mp4"
        manda_video(api, chat, v if v.exists() else dia / "episodio.mp4", "Vídeo largo (para tu OK)")
        marca = dia / "revision.json"
    else:
        carpeta = dia / "shorts"
        mp4s = sorted(carpeta.glob("short_*.mp4"), key=lambda f: int("".join(c for c in f.stem if c.isdigit()) or 0))
        envia(api, "sendMessage", timeout=30, data={"chat_id": chat, "text":
              f"📱 {canal} · {dia_txt}: {len(mp4s)} Shorts listos para revisar. NO están en YouTube: se suben "
              f"(privados) cuando me des el OK, de todos o de los que digas."})
        for v in mp4s:
            try:
                titulo = _j.loads(v.with_suffix(".json").read_text(encoding="utf-8")).get("titulo", "")
            except (OSError, ValueError):
                titulo = ""
            manda_video(api, chat, v, f"{v.stem.replace('_', ' ').capitalize()}: {titulo}")
        marca = carpeta / "revision.json"
    marca.write_text(_j.dumps({"enviado": _t.strftime("%Y-%m-%d %H:%M"), "estado": "pendiente de OK"}), encoding="utf-8")
    print(f"enviado para revisar ({cual}); pendiente del OK del usuario")


def aviso(dia_txt, texto):
    """Mensaje corto informativo (por ejemplo, que empieza la jornada)."""
    tok, chat = credenciales()
    envia(f"https://api.telegram.org/bot{tok}", "sendMessage", data={"chat_id": chat, "text": f"🎬 El Hoyformativo · {dia_txt}: {texto}"},
          timeout=30)
    print("aviso enviado")


def manda_foto(dia_txt, ruta, texto):
    """28-nov-2026: una imagen para que el director la vea (p. ej., la figura nueva que se hizo con IA)."""
    tok, chat = credenciales()
    with open(ruta, "rb") as fh:
        envia(f"https://api.telegram.org/bot{tok}", "sendPhoto", files={"photo": fh}, timeout=120,
              data={"chat_id": chat, "caption": f"🎬 El Hoyformativo · {dia_txt}: {texto}"[:1000]})
    print("foto enviada")


def manda_audio(dia_txt, ruta, texto):
    """21-nov-2026: pruebas de sonido (control de calidad de voz) para que el director las escuche y dé el visto bueno."""
    tok, chat = credenciales()
    with open(ruta, "rb") as fh:
        envia(f"https://api.telegram.org/bot{tok}", "sendAudio", files={"audio": fh}, timeout=120,
              data={"chat_id": chat, "caption": f"🎧 El Hoyformativo · {dia_txt}: {texto}"[:1000],
                    "title": Path(ruta).stem})
    print("audio enviado")


if __name__ == "__main__":
    a = sys.argv
    if "--audio" in a:                                   # notifica.py FECHA --audio ruta.mp3 "texto"
        manda_audio(a[1], a[a.index("--audio") + 1], a[a.index("--audio") + 2] if len(a) > a.index("--audio") + 2 else "")
        sys.exit()
    if "--pide-ok" in a:                                 # notifica.py FECHA --pide-ok largo|shorts
        pide_ok(a[1], a[a.index("--pide-ok") + 1] if len(a) > a.index("--pide-ok") + 1 else "largo")
        sys.exit()
    if "--aviso" in a:
        aviso(a[1], a[a.index("--aviso") + 1])
        sys.exit()
    err = a[a.index("--error") + 1] if "--error" in a else None
    vid = a[a.index("--video") + 1] if "--video" in a else None
    txt = a[a.index("--video") + 2] if vid and len(a) > a.index("--video") + 2 and not a[a.index("--video") + 2].startswith("--") else None
    main(a[1], err, vid, txt)
