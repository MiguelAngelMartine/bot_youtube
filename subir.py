"""SUBIDA A YOUTUBE como PRIVADO (decision del usuario del 1-nov-2026: la oficina sube, el usuario revisa y publica).

Uso:
  python subir.py autorizar            una sola vez: espera en el puerto 8765 la autorizacion del navegador
                                       (desde el PC: ssh -L 8765:localhost:8765 miguel@192.168.1.129 y abrir el enlace)
  python subir.py AAAA-MM-DD shorts   sube los Shorts del día (dia/<fecha>/shorts/short_N.mp4), privados, con portada
  python subir.py AAAA-MM-DD [--publico-no]   sube dia/<fecha>/episodio.mp4 con los datos de publicacion.md,
                                       la miniatura y los subtitulos; escribe dia/<fecha>/youtube.json con el enlace

Lo que pone: titulo, descripcion (con capitulos, fuentes, creditos y hashtags), etiquetas, categoria Noticias y
politica, idioma espanol, «no es para ninos», PRIVADO. Lo que NO se puede por la API: pantalla final y tarjetas.
Nunca publica: el estado es siempre privado. De cada dia queda solo la ultima version: al subir otra, se borra la
anterior si sigue privada (si ya es publica, no se toca y no se sube nada). Las claves (client_secret.json, token_youtube.json) no van a git."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).parent
SECRETO = RAIZ / "client_secret.json"
TOKEN = RAIZ / "token_youtube.json"
# 29-nov-2026 (el usuario: «he creado un canal nuevo de YouTube para los vídeos de fútbol»): lo de dia/*-futbol va a
# ESE canal, con su propia autorización (`subir.py autorizar futbol` -> token_youtube_futbol.json) y sus franjas.
CANAL = "futbol" if any(a == "futbol" or a.endswith("-futbol") for a in sys.argv[1:]) else ""
NOMBRE_CANAL = "Grada 47" if CANAL else "El Hoyformativo"
if CANAL:                                               # canales independientes: su propio proyecto de Google
    TOKEN = RAIZ / "token_youtube_futbol.json"
    SECRETO = RAIZ / "client_secret_futbol.json"
PERMISOS = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl",
            "https://www.googleapis.com/auth/yt-analytics.readonly"]   # 10-nov-2026: estadísticas, solo lectura
PUERTO = 8765



def _largo_tags(tags):
    """26-nov-2026 (fallo real: «invalid video keywords» con 480 caracteres según ", ".join): YouTube cuenta las comillas
    que pone a las etiquetas con espacios, así que cada una de esas suma 2 más."""
    return sum(len(t) + (2 if " " in t else 0) for t in tags) + max(0, len(tags) - 1)


def _limpia_tags(tags, maximo=470):
    vistos, out = set(), []
    for t in tags:
        t = re.sub(r"[<>,\"]", "", str(t)).strip()
        if t and t.lower() not in vistos:
            vistos.add(t.lower())
            out.append(t)
    while out and _largo_tags(out) > maximo:
        out.pop(-2 if len(out) > 1 else -1)
    return out

def credenciales():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    if not TOKEN.exists():
        raise SystemExit("Falta la autorizacion: ejecuta `python subir.py autorizar` una vez.")
    c = Credentials.from_authorized_user_file(str(TOKEN), PERMISOS)
    if not c.valid:
        c.refresh(Request())
        TOKEN.write_text(c.to_json(), encoding="utf-8")
        TOKEN.chmod(0o600)
    if CANAL:                                           # 29-nov-2026: nunca subir fútbol a otro canal que no sea el suyo
        from googleapiclient.discovery import build
        r = build("youtube", "v3", credentials=c).channels().list(part="snippet", mine=True).execute().get("items", [])
        nombre = r[0]["snippet"]["title"] if r else ""
        if nombre.strip().lower() != NOMBRE_CANAL.lower():
            raise SystemExit(f"La autorización de fútbol es del canal «{nombre}», no de «{NOMBRE_CANAL}»: no se sube nada. "
                             "Vuelve a autorizar con `subir.py autorizar futbol` y elige Grada 47.")
    return c


def autorizar():
    from google_auth_oauthlib.flow import InstalledAppFlow
    if not SECRETO.exists():
        raise SystemExit(f"Falta {SECRETO.name}: créalo en Google Cloud con la cuenta del canal (ver NORMAS, canal de fútbol).")
    flujo = InstalledAppFlow.from_client_secrets_file(str(SECRETO), PERMISOS)
    c = flujo.run_local_server(host="localhost", port=PUERTO, open_browser=False, bind_addr="127.0.0.1",
                               authorization_prompt_message="ENLACE: {url}",
                               success_message="Autorizado. Ya puedes cerrar esta pestana.",
                               prompt="select_account consent")   # 29-nov: que siempre deje elegir el canal de marca
    TOKEN.write_text(c.to_json(), encoding="utf-8")
    TOKEN.chmod(0o600)
    print(f"Autorizacion guardada en {TOKEN.name}")
    if CANAL:
        credenciales()
        print(f"Canal comprobado: {NOMBRE_CANAL}")


def bloque(md, seccion):
    """El primer bloque ``` que sigue al encabezado '## <seccion>'."""
    tramo = re.search(r"^##\s*" + re.escape(seccion) + r"[^\n]*\n(.*?)(?=^##\s|\Z)", md, re.S | re.M)
    if not tramo:
        return ""
    m = re.search(r"^```[^\n]*\n(.*?)^```", tramo.group(1), re.S | re.M)
    return (m.group(1) if m else tramo.group(1)).strip()      # sin bloque ```: el texto de la seccion (2-nov)


def borra_anterior(yt, dia, solo_mirar=False):
    """Regla del usuario (1-nov-2026): de cada dia se queda solo la ultima version. Si ya se subio una antes y sigue
    PRIVADA, se borra. Si el usuario ya la hizo publica u oculta, no se toca nunca. solo_mirar: comprueba sin borrar
    (21-nov-2026: se borra DESPUÉS de subir la nueva, por si YouTube corta la subida por el límite diario)."""
    f = dia / "youtube.json"
    if not f.exists():
        return None
    vid = json.loads(f.read_text(encoding="utf-8")).get("id")
    if not vid:
        return None
    r = yt.videos().list(part="status", id=vid).execute().get("items", [])
    if not r:
        return None                                       # ya no existe (borrado a mano)
    estado = r[0]["status"]["privacyStatus"]
    if estado != "private":
        raise SystemExit(f"La version anterior ({vid}) esta {estado}: no se borra ni se sube otra. Decide tu.")
    if solo_mirar:
        return vid
    yt.videos().delete(id=vid).execute()
    print(f"version anterior {vid} (privada) borrada")
    return vid


def personas_dibujadas(dia):
    """Personas reales dibujadas por IA que salen en el video (viñetas aceptadas con retrato, vinetas/origen.json)."""
    pp = dia / "personajes_presentador.json"           # 21-nov-2026: formato presentador (políticos ilustrados)
    if pp.exists():
        try:
            if json.loads(pp.read_text(encoding="utf-8")):
                return json.loads(pp.read_text(encoding="utf-8"))
        except ValueError:
            pass
    o = dia / "vinetas" / "origen.json"
    if not o.exists():
        return []
    return sorted({d["persona"] for k, d in json.loads(o.read_text(encoding="utf-8")).items()
                   if d.get("persona") and (dia / "vinetas" / f"{k}.jpg").exists()})


# 27-nov-2026 (el usuario: «primero se sube el vídeo largo y después los Shorts»; «programa a las 20 y a las 22 para todos
# los días»): el largo a las 14:00 y los Shorts a las 20:00 y a las 22:00, siempre al menos 1 h después del largo para que
# su enlace ya funcione. Un tercer Short pasa a la primera franja libre (el día siguiente). Hora de Madrid.
FRANJAS = {"short": ["20:00", "22:00"], "largo": ["14:00"]}   # 2-dic-2026: 1 Short al día (20:00); 22:00 queda de reserva
TRAS_LARGO_MIN = 60
PROGRAMAR = "--sin-programar" not in sys.argv
# 1-dic-2026 (el usuario: «sube programado para mañana a las 12h»): hora pedida a mano, «--hora=AAAA-MM-DDTHH:MM» (Madrid)
HORA = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--hora=")), None)
ARGS = [a for a in sys.argv if not a.startswith("--")]   # 22-dic-2026: «--sin-programar» se tomaba por el número de Short


def hora_pedida(tipo):
    """La hora de «--hora=» en UTC y en texto, y la anota en la programación para que nadie más use esa franja."""
    from datetime import datetime, timezone
    from zoneinfo import ZoneInfo
    t = datetime.strptime(HORA, "%Y-%m-%dT%H:%M").replace(tzinfo=ZoneInfo("Europe/Madrid"))
    reg = RAIZ / "archivo" / ("programacion_futbol.json" if CANAL else "programacion.json")
    usados = json.loads(reg.read_text(encoding="utf-8")) if reg.exists() else {}
    usados[f"{tipo} {t:%Y-%m-%d %H:%M}"] = True
    reg.write_text(json.dumps(usados, ensure_ascii=False, indent=1), encoding="utf-8")
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), f"{dias[t.weekday()]} {t:%d} a las {t:%H:%M}"


def hueco(tipo, despues=None):
    """23-nov-2026 (el usuario aprueba publicar escalonado y en las horas de más audiencia): la primera franja libre
    (dentro de 7 días, al menos 40 min después de ahora) para `tipo` («short» o «largo»), sin repetir franja. Devuelve
    (iso_utc, texto_madrid) o (None, "") si no se programa. Registro: archivo/programacion.json."""
    if not PROGRAMAR:
        return None, ""
    from datetime import datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    mad = ZoneInfo("Europe/Madrid")
    reg = RAIZ / "archivo" / ("programacion_futbol.json" if CANAL else "programacion.json")
    usados = json.loads(reg.read_text(encoding="utf-8")) if reg.exists() else {}
    ahora = datetime.now(mad) + timedelta(minutes=40)
    if despues:                                         # 27-nov-2026: los Shorts, después del largo del día
        try:
            t_l = datetime.strptime(despues, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(mad)
            ahora = max(ahora, t_l + timedelta(minutes=TRAS_LARGO_MIN - 1))
        except ValueError:
            pass
    for d in range(8):
        dia = (ahora + timedelta(days=d)).date()
        for hm in FRANJAS[tipo]:
            h, m = map(int, hm.split(":"))
            t = datetime(dia.year, dia.month, dia.day, h, m, tzinfo=mad)
            clave = f"{tipo} {t:%Y-%m-%d %H:%M}"
            if t > ahora and clave not in usados:
                usados[clave] = True
                reg.write_text(json.dumps(usados, ensure_ascii=False, indent=1), encoding="utf-8")
                dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
                return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), f"{dias[t.weekday()]} {t:%d} a las {t:%H:%M}"
        if tipo == "largo" and d == 0:                # 24-nov-2026: el largo es del día: si su franja ya pasó, hoy mismo
            t = (ahora + timedelta(minutes=(15 - ahora.minute % 15) % 15)).replace(second=0, microsecond=0)   # al cuarto
            if t.hour < 23 and f"{tipo} {t:%Y-%m-%d %H:%M}" not in usados:
                usados[f"{tipo} {t:%Y-%m-%d %H:%M}"] = True
                reg.write_text(json.dumps(usados, ensure_ascii=False, indent=1), encoding="utf-8")
                dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
                return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), f"{dias[t.weekday()]} {t:%d} a las {t:%H:%M}"
    return None, ""


def _heredada(iso):
    """30-nov-2026: la hora del Short que se sustituye, si aún no ha llegado (con margen para procesar el vídeo)."""
    from datetime import datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    if not iso:
        return None, ""
    try:
        t = datetime.strptime(iso[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError:
        return None, ""
    if t < datetime.now(timezone.utc) + timedelta(minutes=40):
        return None, ""
    m = t.astimezone(ZoneInfo("Europe/Madrid"))
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    return t.strftime("%Y-%m-%dT%H:%M:%SZ"), f"{dias[m.weekday()]} {m:%d} a las {m:%H:%M}"


def subir(dia_txt):
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    dia = RAIZ / "dia" / dia_txt
    md = (dia / "publicacion.md").read_text(encoding="utf-8")
    # 22-dic-2026 (fallo real: «… agreden a Mazón (66 car.)»): fuera el recuento de caracteres que deja el redactor
    titulo = re.sub(r"\s*\(\s*\d+\s*(car|caracteres|chars?)\.?\s*\)\s*$", "", bloque(md, "Título"), flags=re.I)[:100]
    try:                                                 # 19-dic-2026: título apto para anuncios, los dos canales
        import apto_anuncios as AA
        if not AA.limpio(titulo):
            titulo = AA.elige(titulo, "Las polémicas del día de Madrid y Barça" if CANAL else
                              "Los cruces de la política española de hoy")
            print(f"  título con un taco o insulto: se cambia por «{titulo}» (anuncios)")
    except Exception as e:
        print(f"(control de anuncios del título sin hacer: {type(e).__name__})")
    descripcion = bloque(md, "Descripción")
    hashtags = bloque(md, "Hashtags")
    if hashtags:
        descripcion = f"{descripcion}\n\n{hashtags}"
    etiquetas = [e.strip() for e in bloque(md, "Etiquetas").split(",") if e.strip()]
    etiquetas = _limpia_tags(etiquetas)                  # límite de YouTube: 500 caracteres, contados a su manera
    if not titulo or not descripcion:
        raise SystemExit("publicacion.md no tiene titulo o descripcion en el formato esperado")
    yt = build("youtube", "v3", credentials=credenciales())
    anterior = borra_anterior(yt, dia, solo_mirar=True)
    cuerpo = {"snippet": {"title": titulo, "description": descripcion[:5000], "tags": etiquetas,
                          "categoryId": "17" if CANAL else "25",     # 2-dic-2026: largo de Grada 47, Deportes
                          "defaultLanguage": "es", "defaultAudioLanguage": "es"},
              "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "embeddable": True}}
    cuando, cuando_txt = hora_pedida("largo") if HORA else hueco("largo")   # 2-dic-2026: también el largo, a una hora pedida
    if cuando:                                          # privado con publicación automática (se puede cambiar en Studio)
        cuerpo["status"]["publishAt"] = cuando
    # 28-nov-2026: la marca va en la propia subida. Antes se ponía después con videos.update(status) sin publishAt, y
    # YouTube borraba la programación: el largo se quedaba privado y no salía (26 y 28-nov).
    sintetico = bool(personas_dibujadas(dia))           # persona real dibujada por IA: se declara (no afecta a ingresos)
    if sintetico:
        cuerpo["status"]["containsSyntheticMedia"] = True
    video = MediaFileUpload(str(dia / "episodio.mp4"), mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True)
    peticion = yt.videos().insert(part="snippet,status", body=cuerpo, media_body=video)
    respuesta = None
    while respuesta is None:
        estado, respuesta = peticion.next_chunk()
        if estado:
            print(f"  subido {int(estado.progress() * 100)} %", flush=True)
    vid = respuesta["id"]
    print(f"video {vid} subido como PRIVADO")
    if anterior:
        yt.videos().delete(id=anterior).execute()
        print(f"version anterior {anterior} (privada) borrada")
    avisos = []
    mini = dia / "miniatura.png"
    if mini.exists():
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(mini), mimetype="image/png")).execute()
        except Exception as e:                              # sin verificar el canal con el telefono no se permite
            avisos.append(f"miniatura no puesta ({type(e).__name__}): verifica el canal en youtube.com/verify")
    if sintetico:
        print("declarado como contenido alterado o sintético (personas reales dibujadas por IA)")
    r = yt.videos().list(part="status", id=vid).execute().get("items", [])
    if cuando and not (r and r[0]["status"].get("publishAt")):
        avisos.append("YouTube no guardó la hora de publicación: prográmalo en Studio o no saldrá")
    srt = dia / "episodio.srt"
    # Decision del usuario (3-nov-2026): los subtitulos ya van incrustados en la imagen, asi que no se sube pista de
    # subtitulos a YouTube (si no, se podrian activar encima de los nuestros). SUBIR_SRT=1 solo para probar.
    import os
    if srt.exists() and os.environ.get("SUBIR_SRT") == "1":
        try:
            yt.captions().insert(part="snippet", body={"snippet": {"videoId": vid, "language": "es", "name": "Español",
                                                                    "isDraft": False}},
                                 media_body=MediaFileUpload(str(srt), mimetype="application/octet-stream")).execute()
        except Exception as e:
            avisos.append(f"subtitulos no puestos ({type(e).__name__})")
    try:                                                # 23-nov-2026: listas de reproducción (17-dic: también Grada 47)
        import listas
        G_ = json.loads((dia / "episodio.json").read_text(encoding="utf-8"))
        pers = [it.get("persona") for s_ in G_.get("secciones", []) for p_ in s_.get("pasos", [])
                for it in (p_.get("ve") or {}).get("items", []) if isinstance(it, dict) and isinstance(it.get("persona"), str)]
        listas.anade(yt, vid, "largo", pers, CANAL)
    except Exception as e:
        avisos.append(f"listas sin actualizar ({type(e).__name__})")
    info = {"id": vid, "url": f"https://youtu.be/{vid}", "studio": f"https://studio.youtube.com/video/{vid}/edit",
            "estado": f"programado: {cuando_txt}" if cuando else "privado", "titulo": titulo, "avisos": avisos,
            "sustituye_a": anterior, "publica": cuando_txt, "publica_iso": cuando,
            "canal": "Grada 47" if CANAL else "El Hoyformativo"}
    (dia / "youtube.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    try:                                                # 8-nov: lo publicado no se repite en 7 días
        import variedad
        variedad.registra_dia(dia.name)
    except Exception as e:
        print(f"(variedad: {type(e).__name__})")
    print(json.dumps(info, ensure_ascii=False, indent=1))
    try:                                                   # norma: con cada video subido, aviso por Telegram
        import notifica
        notifica.aviso_subida(info)
        notifica.manda_largo(dia, info)               # 3-dic-2026: el largo también por Telegram, siempre
        print("aviso y vídeo por Telegram enviados")
    except (SystemExit, Exception) as e:
        print(f"AVISO: no se pudo avisar por Telegram ({e})")


def _espera_video_entero(ruta, espera_max=3000):
    """6-dic-2026 (el usuario: «en los vídeos largos de ayer y hoy da error»): el 5 y el 6 de diciembre se subió
    episodio.mp4 MIENTRAS el montador lo volvía a renderizar (presentador.py seguía en segundo plano), y YouTube recibió
    un vídeo a medias. Antes de subir: se espera a que no haya ningún render de ese día en marcha y a que el fichero lleve
    un rato sin cambiar, y se comprueba que el mp4 se abre entero (con su duración). Si no, no se sube."""
    import subprocess
    import time
    ruta = Path(ruta)
    dia = ruta.parent.parent if ruta.parent.name == "shorts" else ruta.parent
    patron = rf"(presentador|portada_short|render_ambiente)\.py {re.escape(dia.name)}( |$)"
    fin = time.time() + espera_max
    while True:
        ocupado = subprocess.run(["pgrep", "-f", patron], capture_output=True).returncode == 0
        quieto = ruta.exists() and time.time() - ruta.stat().st_mtime > 90
        if not ocupado and quieto:
            break
        if time.time() > fin:
            raise SystemExit(f"{ruta.name}: sigue renderizándose o cambiando tras {espera_max // 60} min; no se sube")
        print(f"{ruta.name}: render en marcha o fichero reciente; espero 60 s antes de subir", flush=True)
        time.sleep(60)
    from imageio_ffmpeg import get_ffmpeg_exe
    r = subprocess.run([get_ffmpeg_exe(), "-v", "error", "-i", str(ruta), "-map", "0:v:0", "-c", "copy", "-f", "null",
                        "-"], capture_output=True, text=True)
    if r.returncode != 0 or "moov atom not found" in r.stderr or "Invalid data" in r.stderr:
        raise SystemExit(f"{ruta.name} está incompleto o roto ({r.stderr.strip()[:200]}); no se sube")


def _sube(yt, ruta, cuerpo):
    from googleapiclient.http import MediaFileUpload
    _espera_video_entero(ruta)
    pet =yt.videos().insert(part="snippet,status", body=cuerpo,
                             media_body=MediaFileUpload(str(ruta), mimetype="video/mp4", chunksize=8 * 1024 * 1024,
                                                        resumable=True))
    resp = None
    while resp is None:
        _, resp = pet.next_chunk()
    return resp["id"]


MAX_SHORTS = 3        # cuota de la API: ~6 subidas al día; el vídeo largo y sus repeticiones van primero


def subir_shorts(dia_txt, solo=None):
    """Shorts del día (decisión del usuario del 5-nov-2026), PRIVADOS como el vídeo largo: el usuario los revisa y
    publica. De cada día queda solo la última tanda: los anteriores que sigan privados se borran.
    solo=N (21-nov-2026): rehace solo el Short N; se borra su versión anterior (si sigue privada) y los demás no se tocan."""
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    dia = RAIZ / "dia" / dia_txt
    carpeta = dia / "shorts"
    maximo = MAX_SHORTS
    try:                                                 # 8-nov: el director puede pedir más (encargo.json → num_shorts)
        maximo = int(json.loads((dia / "encargo.json").read_text(encoding="utf-8")).get("num_shorts", MAX_SHORTS))
    except (OSError, ValueError, TypeError):
        pass
    shorts = sorted((f for f in carpeta.glob("short_*.json") if re.fullmatch(r"short_\d+", f.stem)),   # 27-nov-2026: sin
                    key=lambda f: int(re.sub(r"\D", "", f.stem)))   # los _tramos/_fondo.json, que se comían el tope
    if not solo:                                         # 22-nov-2026: si se pide uno concreto, el tope no lo deja fuera
        shorts = shorts[:maximo]
    shorts = [f for f in shorts if f.with_suffix(".mp4").exists()]
    previos = json.loads(reg.read_text(encoding="utf-8")) if (reg := carpeta / "youtube.json").exists() else []
    for i, v in enumerate(previos):                      # los registros viejos no guardaban su Short: va por orden
        v.setdefault("short", shorts[i].stem if i < len(shorts) else "")
    if solo:
        shorts = [f for f in shorts if f.stem == f"short_{solo}"]
    if not shorts:
        raise SystemExit("no hay Shorts renderizados")
    yt = build("youtube", "v3", credentials=credenciales())
    quedan, a_borrar, heredadas = [], [], {}
    for v in previos:
        if solo and v["short"] != f"short_{solo}":
            quedan.append(v)
            continue
        r = yt.videos().list(part="status", id=v["id"]).execute().get("items", [])
        if r and r[0]["status"]["privacyStatus"] != "private":
            if solo:
                raise SystemExit(f"El {v['short']} ({v['id']}) está {r[0]['status']['privacyStatus']}: no se toca. Decide tú.")
            continue
        if r:                                            # 21-nov-2026: se borra DESPUÉS de subir el nuevo (si YouTube
            a_borrar.append(v["id"])                     # corta la subida por el límite diario, el anterior sigue ahí)
            if r[0]["status"].get("publishAt"):          # 30-nov-2026: el que lo sustituye hereda su hora (antes buscaba
                heredadas[v["short"]] = r[0]["status"]["publishAt"]   # otra franja y se iba al día siguiente)
    largo = json.loads((dia / "youtube.json").read_text(encoding="utf-8")) if (dia / "youtube.json").exists() else {}
    hechos = list(quedan)
    for f in shorts:
        S = json.loads(f.read_text(encoding="utf-8"))
        titulo = S["titulo"].strip()
        try:                                             # 23-nov-2026: la frase del título, con el nombre de quien la dijo
            import titulos as TT
            # 30-nov-2026 (fallo real: «…»: Laporta, El Triangle… con el titular de El Triangle): manda «quien_citas»
            qc = S.get("quien_citas") or {}
            cs = [(S.get("cita", ""), qc.get(S.get("cita", ""), S.get("quien", "")))] + [((S.get("replica") or {}).get("cita", ""),
                                                               (S.get("replica") or {}).get("quien", ""))]
            cs += list((S.get("quien_citas") or {}).items()) + [(f.get("cita", ""), S.get("quien", ""))
                                                                for f in S.get("frases") or []]
            suf = " #Shorts" if titulo.endswith("#Shorts") else ""
            nuevo, aviso_t = TT.revisa(titulo.removesuffix(" #Shorts"), [c for c in cs if c[0] and c[1]], suf,
                                      S.get("nombres_cortos"))
            if aviso_t:
                print("  " + aviso_t)
                titulo = nuevo
        except Exception as e:
            print(f"(control de título sin hacer: {type(e).__name__})")
        try:                                             # 19-dic-2026 (canales sincronizados): título apto para anuncios
            import apto_anuncios as AA                   # en los dos canales (antes solo el largo de El Hoyformativo)
            if not AA.limpio(titulo):
                prota = S.get("protagonista") or S.get("quien") or ""
                titulo = AA.elige(S.get("portada", "").capitalize(), f"{prota}: la polémica del día".strip(": "))
                print(f"  título con un taco o insulto: se cambia por «{titulo}» (anuncios)")
        except Exception as e:
            print(f"(control de anuncios del título sin hacer: {type(e).__name__})")
        if "#shorts" not in titulo.lower():
            titulo = f"{titulo} #Shorts"
        cita = f"«{S['cita'].strip().rstrip('.')}», {(S.get('quien_citas') or {}).get(S['cita'], S['quien'])}"   # 30-nov: quien la dice
        if S.get("replica"):
            cita += f"\n«{S['replica']['cita'].strip().rstrip('.')}», responde {S['replica']['quien']}"
        partes = ([f"▶ Más información en el vídeo de hoy: {largo['url']}", ""] if largo.get("url") else []) + \
                 ([cita, ""] if (S.get("cita") or "").strip() else []) + \
                 [S["contexto"].strip(), ""] + \
                 ([S["nota"].strip(), ""] if (S.get("nota") or "").strip() else []) + \
                 ([] if CANAL or (dia / "LARGO_DESCARTADO.txt").exists() else ["Más información en el vídeo de hoy" + (f": {largo['url']}" if largo.get("url") else ".")]) + [
                  (re.sub(r"\s*Te leo en comentarios\.?\s*$", "", S['pregunta'].strip()) + " Te leo en comentarios."
                   if (S.get("pregunta") or "").strip()   # 4-dic-2026: la
                   else "¿Qué opinas? Te leo en comentarios."),                         # pregunta ya no se lee: va aquí
                  "",
                  f"Frases literales y comprobadas en su fuente. Contenido revisado por el equipo editorial de {NOMBRE_CANAL} antes de publicarse.",
                  "", f"Fuente: {S.get('fuente', '')}" + (f" {S['enlace']}" if S.get("enlace") else "")]
        cr = S.get("creditos") or []
        if cr:
            partes += ["", "Imágenes: " + "; ".join(cr)]
        if any("sin foto libre" in c for c in cr):
            partes += ["Ilustración generada con IA en lugar de una foto (no había foto libre de la persona); "
                       "no representa a nadie en concreto."]
        if any("viñetas del tema" in c for c in cr):
            partes += ["Las viñetas son ilustraciones generadas con IA a partir de los hechos contados; las personas "
                       "dibujadas salen de fotos con licencia libre."]
        if S.get("texto_ia"):                           # 27-dic-2026: montaje con fotos reales y decorados hechos con IA
            partes += [S["texto_ia"]]
        elif S.get("personajes") or S.get("portada_quien"):   # 21-nov-2026: formato presentador (6-dic: también si solo sale en la portada)
            partes += [f"El fondo, el presentador (un personaje ficticio) y las ilustraciones de los {'protagonistas' if CANAL else 'políticos'} están "
                       "generados con IA; las frases que se les atribuyen son citas literales publicadas por los medios."]
        try:                                            # 22-nov-2026: búsquedas REALES de YouTube que describen el Short
            import palabras_clave as PK
            busc, hs_busc = PK.para_video(" ".join(str(S.get(k) or "") for k in ("voz", "titulo", "contexto", "kicker")),
                                          S.get("personajes") or [], temas=[h for h in (S.get("hashtags") or [])
                                                                            if "hoyformativo" not in h.lower()])
        except Exception as e:
            print(f"(palabras clave sin datos: {type(e).__name__})")
            busc, hs_busc = [], []
        hs, vistos = [], set()                          # 7-nov: más hashtags (máx. 15: con más, YouTube los ignora)
        propios = list(S.get("hashtags") or [])
        marca = ["#Grada47"] if CANAL else ["#ElHoyformativo"]
        for h in ["#Shorts"] + propios[:2] + hs_busc + propios[2:] + (["#Fútbol", "#LaLiga"] if CANAL else ["#PolíticaEspañola", "#NoticiasDeHoy"]) + marca:
            h = "#" + re.sub(r"[\s#]+", "", str(h))
            if len(h) > 1 and h.lower() not in vistos:
                vistos.add(h.lower())
                hs.append(h)
        hs = [h for h in hs if not CANAL or "hoyformativo" not in h.lower()]
        hs = hs[:15] if CANAL or "#elhoyformativo" in {h.lower() for h in hs[:15]} else hs[:14] + ["#ElHoyformativo"]
        partes += ["", " ".join(hs)]
        tags = list(dict.fromkeys(busc + [t.strip() for t in (S.get("etiquetas") or []) if str(t).strip()] +
                                  [S["quien"], (S.get("replica") or {}).get("quien", ""), S.get("partido", ""),
                                   *(["fútbol", "LaLiga", "Shorts", "Grada 47"] if CANAL else ["política española", "noticias de hoy", "Shorts", "El Hoyformativo"])]))
        tags = _limpia_tags([t for t in tags if t])
        cuerpo = {"snippet": {"title": titulo[:100], "description": "\n".join(partes)[:5000], "categoryId": "17" if CANAL else "25",
                              "tags": tags,
                              "defaultLanguage": "es", "defaultAudioLanguage": "es"},
                  "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "embeddable": True}}
        if S.get("sintetico"):                          # persona real dibujada por IA: se declara (no afecta a ingresos)
            cuerpo["status"]["containsSyntheticMedia"] = True
        cuando, cuando_txt = hora_pedida("short") if HORA else _heredada(heredadas.get(f.stem))
        if not cuando:
            cuando, cuando_txt = hueco("short", despues=largo.get("publica_iso"))
        if cuando:
            cuerpo["status"]["publishAt"] = cuando
        vid = _sube(yt, f.with_suffix(".mp4"), cuerpo)
        print(f"short {f.stem} -> {vid} (PRIVADO)")
        aviso = ""
        portada = carpeta / f"{f.stem}_portada.png"
        # 28-dic-2026 (el usuario: «haz una miniatura para subir también igual que hacías antes»): si hay short_N_miniatura.jpg, se pone
        mini = carpeta / f"{f.stem}_miniatura.jpg"
        if mini.exists():
            try:
                yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(mini), mimetype="image/jpeg")).execute()
                print("miniatura puesta")
            except Exception as e:
                aviso = f"miniatura no puesta ({type(e).__name__})"
        try:                                            # 23-nov-2026: listas de reproducción (la general y por persona)
            import listas                               # 17-dic: Grada 47 con sus propias listas (archivo/listas_futbol.json)
            listas.anade(yt, vid, "short", list(S.get("personajes") or []) + [S.get("quien", ""),
                                                                           (S.get("replica") or {}).get("quien", "")]
                         + list(S.get("portada_quien") or []), CANAL)
        except Exception as e:
            print(f"(listas: {type(e).__name__})")
        hechos.append({"short": f.stem, "id": vid, "url": f"https://youtube.com/shorts/{vid}", "titulo": titulo,
                       "studio": f"https://studio.youtube.com/video/{vid}/edit", "aviso": aviso, "portada": str(portada),
                       "publica": cuando_txt})
        hechos.sort(key=lambda v: int(re.sub(r"\D", "", v.get("short", "")) or 0))
        reg.write_text(json.dumps(hechos, ensure_ascii=False, indent=1), encoding="utf-8")
    for vid_viejo in a_borrar:
        yt.videos().delete(id=vid_viejo).execute()
        print(f"short anterior {vid_viejo} (privado) borrado")
    print(json.dumps(hechos, ensure_ascii=False, indent=1))
    try:                                                # 8-nov: lo publicado no se repite en 7 días
        import variedad
        variedad.registra_dia(dia_txt)
    except Exception as e:
        print(f"(variedad: {type(e).__name__})")
    try:
        import notifica
        notifica.aviso_shorts(dia_txt, [h for h in hechos if h not in quedan])   # solo los recién subidos
        print("aviso por Telegram enviado")
    except (SystemExit, Exception) as e:
        print(f"AVISO: no se pudo avisar por Telegram ({e})")


if __name__ == "__main__":
    if sys.argv[1:2] == ["autorizar"]:
        autorizar()
    elif ARGS[2:3] == ["shorts"]:
        subir_shorts(ARGS[1], ARGS[3] if len(ARGS) > 3 else None)
    else:
        subir(sys.argv[1])
