"""JORNADA DE GRADA 47, el canal de fútbol (29-nov-2026, el usuario: «monta el sistema para generar vídeos del canal de
fútbol con esta premisa y calidad que hemos ido desarrollando hasta ahora»).

Todo en dia/<fecha>-futbol/ y, al final, a Grada 47 (subir.py lo sube a ese canal y nunca a otro). Fases:
  1. recogida   — los medios de futbol/fuentes.py (últimas 30 h) -> noticias.json, cada una con su club y sus palabras
                  de polémica; las cuentas oficiales de X del Madrid, del Barça, LaLiga y la RFEF -> redes.md
  2. candidatos — Gemini agrupa por tema (Claude si no responde); la puntuación es medible: club (Madrid y Barça
                  primero, NORMAS), nº de medios, si lo cubren a la vez la prensa de Madrid y la de Barcelona, palabras
                  de polémica y si hay frases entre comillas -> candidatos.json
  3. articulos  — texto completo de los temas con más puntos (la base para comprobar las citas)
  4. guion      — Opus con .claude/agents/redactor-futbol.md escribe shorts/short_N.json, de uno en uno
  5. controles  — citas literales en el material (si no, Opus las corrige; si sigue, ese Short no sale), cada cita con
                  quién la dice, repeticiones y palabras vetadas, figura de cada persona (si falta, figura_ia),
                  control de voz con Whisper (prevuelo_voz) y arreglo con Opus
  6. montaje    — presentador.py con las imágenes de futbol/imagenes, sin marca, y revisión visual (Gemini mira la hoja
                  de fotogramas) + sonoridad
  7. subida     — subir.py <fecha>-futbol shorts: privados y PROGRAMADOS en sus franjas de Grada 47; aviso y vídeo por
                  Telegram
Uso: python jornada_futbol.py [AAAA-MM-DD] [num_shorts]   (por defecto hoy y 1: 2-dic-2026, 1 Short y 1 largo al día). Lanzador del cron: jornada_futbol.sh"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

RAIZ = Path(__file__).parent
PY = str(RAIZ / ".venv" / "bin" / "python")
FF = str(RAIZ / ".venv/lib/python3.10/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v7.0.2")
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(RAIZ / "futbol"))
import fuentes as F                                     # noqa: E402  (futbol/fuentes.py)

CATALOGO = RAIZ / "futbol" / "imagenes"
ENV_MONTAJE = {**os.environ, "EH_IMAGENES": "futbol/imagenes", "EH_SIN_MARCA": "1", "EH_VELO": "1", "EH_SIN_FIGURA_IA": "1"}
# 13-dic-2026: la voz vuelve a ser Tristán en los dos canales (Orus de Gemini, descartado: no lee igual dos veces)
CLAUDE_MIN = 30 * 60

PRENSA_MADRID = {"Marca", "AS", "AS · Primera", "Defensa Central"}
PRENSA_BARNA = {"Sport", "Mundo Deportivo", "Culemanía"}
CLUBES = {
    "madrid": ["real madrid", "madridista", "bernabeu", "florentino", "mbappe", "vinicius", "bellingham", "courtois",
               "valverde", "rodrygo", "carvajal", "camavinga", "tchouameni", "arda guler", "huijsen", "militao", "rudiger",
               "alexander-arnold", "mourinho", "merengue", "blancos"],
    "barca": ["barca", "barcelona", "fc barcelona", "cule", "azulgrana", "blaugrana", "laporta", "flick", "lamine",
              "raphinha", "pedri", "lewandowski", "gavi", "de jong", "araujo", "cubarsi", "koundé", "kounde", "olmo",
              "ferran torres", "joan garcia", "spotify camp nou", "camp nou"],
}
POLEMICA = ["var", "penalti", "arbitr", "polemic", "expuls", "roja", "denuncia", "critica", "estalla", "responde",
            "carga contra", "comunicado", "sancion", "recurso", "negreira", "cta", "tebas", "laliga", "audio", "robo",
            "escandalo", "bronca", "dardo", "zasca", "rajada", "acusa", "explota", "mano", "fuera de juego", "protesta"]
# 29-nov-2026 (el usuario: «cuando no hay polémica arbitral o de partidos, otro tipo de noticias atractivas: algo negativo
# de Tebas, del Barça y del Madrid, sus obras, sus deudas, sus denuncias, sus polémicas, algo controvertido»)
INSTITUCIONAL = ["tebas", "laliga", "deuda", "palanca", "obras", "spotify camp nou", "montjuic", "conciertos", "ruido",
                 "vecinos", "denuncia", "demanda", "querella", "juicio", "juzgado", "tribunal", "jueza", "juez", "fiscal",
                 "negreira", "superliga", "a22", "florentino", "laporta", "auditor", "perdidas", "deficit", "fair play",
                 "limite salarial", "inscrip", "elecciones", "asamblea", "compromisarios", "socios", "multa", "hacienda",
                 "cuentas", "presupuesto", "patrocin", "nike", "limak", "goldman", "uefa", "rfef", "rubiales", "louzan",
                 "censura", "dimision", "comunicado oficial", "cta", "medina cantalejo", "investigad", "imputad"]
DENTRO = (r"\b(audio|audios|camara|camaras|imagenes ineditas|ineditas|conversacion|microfono|se le escucha|se escucha|"
          r"captad|cazad|pillad|vestuario|desde dentro|grabacion|grabo|grabado)")
HORAS_PARTIDO = HORAS_INSTITUCIONAL = 30           # 29-nov (el usuario): «tienen que ser noticias recientes o del mismo día»
# cuentas de X que se leen cada día (de la lista cerrada y comprobada de futbol/fuentes.py)
X_DIA = {**F.X["Instituciones"], "Real Madrid": "realmadrid", "FC Barcelona": "FCBarcelona_es",
         "Fútbolgate": F.X["Medios"]["Fútbolgate"],     # 30-nov-2026 (el usuario): medio y cuenta de fuente
         **F.X["Presidentes y entrenadores"],
         **{n: h for n, h in F.X["Futbolistas"].items() if n in {
             "Kylian Mbappé", "Vinícius Júnior", "Jude Bellingham", "Thibaut Courtois", "Fede Valverde", "Rodrygo",
             "Dani Carvajal", "Pedri", "Robert Lewandowski", "Frenkie de Jong", "Marc-André ter Stegen"}}}


def _n(t):
    t = unicodedata.normalize("NFKD", (t or "").lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def _mapa(xml):
    """Mapa de noticias de Google (sitemap con <news:title>) -> entradas como las de feedparser."""
    import email.utils
    out = []
    for u in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</loc>", u, re.S)
        tit = re.search(r"<news:title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</news:title>", u, re.S)
        fec = re.search(r"<news:publication_date>(.*?)</news:publication_date>", u)
        if not (loc and tit):
            continue
        t = None
        if fec:
            try:
                t = datetime.fromisoformat(fec.group(1).strip().replace("Z", "+00:00")).astimezone(timezone.utc).timetuple()
            except ValueError:
                t = None
        out.append({"title": html_unescape(tit.group(1).strip()), "link": loc.group(1).strip(), "published_parsed": t})
    return out


def html_unescape(s):
    import html
    return html.unescape(s)


OPUS = "claude-opus-5-6"          # 27-dic-2026: Opus 5.6 al mando en los dos canales (jornada.OPUS)


class JornadaFutbol:
    def __init__(self, fecha, num=1):
        self.fecha = fecha
        self.f = f"{fecha}-futbol"
        self.dia = RAIZ / "dia" / self.f
        self.num = num
        (self.dia / "shorts").mkdir(parents=True, exist_ok=True)
        (self.dia / "articulos").mkdir(exist_ok=True)

    # ------------------------------------------------------------ utilidades
    def parte(self, txt):
        with open(self.dia / "parte_del_dia.md", "a", encoding="utf-8") as fh:
            fh.write(f"{time.strftime('%H:%M')} {txt}\n")
        print(f"[{time.strftime('%H:%M')}] {txt}", flush=True)

    def aviso(self, txt):
        try:
            import notifica
            notifica.aviso(self.f, txt)
        except (SystemExit, Exception) as e:
            print(f"(Telegram: {e})")

    def py(self, *args, log=None, env=None, timeout=3600):
        out = open(self.dia / log, "a") if log else subprocess.DEVNULL
        try:
            return subprocess.run([PY, "-u", *map(str, args)], cwd=RAIZ, stdout=out, stderr=subprocess.STDOUT,
                                  env=env, timeout=timeout).returncode
        except subprocess.TimeoutExpired:
            return 124

    def opus(self, encargo, motivo):
        self.parte(f"redactor-futbol (Opus): {motivo}")
        prompt = (f"Eres el guionista de Grada 47: lee y sigue .claude/agents/guionista.md (oficio, manda en estilo) y "
                  f".claude/agents/redactor-futbol.md (formato del canal). "
                  f"Fecha {self.fecha}; carpeta dia/{self.f}/. {encargo} Responde en una línea.")
        try:
            r = subprocess.run(["claude", "-p", prompt, "--model", OPUS, "--permission-mode", "auto"], cwd=RAIZ,
                               capture_output=True, text=True, timeout=CLAUDE_MIN)
            if r.stdout.strip():
                self.parte(f"  {r.stdout.strip().splitlines()[-1][:220]}")
            import jornada as _J                       # 22-dic-2026: sin cuota de Claude, no hay guion (NORMAS §4)
            if _J.SIN_CUOTA.search((r.stdout or "") + (r.stderr or "")):
                self.sin_claude = True
                self.parte("CLAUDE SIN CUOTA: el guion no se puede escribir con Opus")
        except subprocess.TimeoutExpired:
            self.parte("  Opus no terminó a tiempo")

    def mesa(self, texto, que):
        """19-dic-2026 (canales sincronizados): la MISMA mesa de límites y cumplimiento que El Hoyformativo (los agentes
        defensor-neutralidad y asesor-cumplimiento, con sus instrucciones), con Gemini o los modelos gratuitos. Devuelve la
        lista de cambios que piden (vacía si APTO o si no responde: no bloquea)."""
        import gem
        pedidos = []
        for agente in ("defensor-neutralidad", "asesor-cumplimiento"):
            try:
                reglas = (RAIZ / ".claude" / "agents" / f"{agente}.md").read_text(encoding="utf-8").split("---", 2)[-1]
                r = gem.pide(f"{reglas}\n\nCanal: Grada 47 (fútbol; NO neutral: pullas fuertes permitidas, NORMAS §3). "
                             f"Revisa este guion de {que}. Responde SOLO JSON {{\"veredicto\": \"APTO\"|\"CORREGIR\", "
                             f"\"problemas\": [{{\"frase\": \"frase exacta\", \"cambio\": \"qué cambiar\"}}]}}.\n\n"
                             f"GUION:\n{texto}", como_json=True) or {}
            except Exception:
                continue
            if isinstance(r, dict) and r.get("veredicto") == "CORREGIR":
                pedidos += [f"{agente}: «{x.get('frase', '')[:120]}» → {x.get('cambio', '')[:160]}"
                            for x in r.get("problemas") or [] if isinstance(x, dict)]
        if pedidos:
            self.parte(f"mesa ({que}): {'; '.join(pedidos)[:250]}")
        return pedidos

    def claude(self, puesto, encargo, salida, modelo="opus", motivo=""):
        """19-dic-2026 (canales sincronizados): para usar los MISMOS pasos que El Hoyformativo (jornada.Jornada), que
        llaman a self.claude: en Grada 47 lo hace siempre el guionista del canal (redactor-futbol, Opus)."""
        self.opus(f"{encargo} Escribe {salida}.", motivo or puesto)
        return (RAIZ / salida).exists() if not str(salida).startswith("/") else Path(salida).exists()

    def json(self, f):
        try:
            return json.loads(Path(f).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    # ------------------------------------------------------------ 1. recogida
    def recogida(self):
        if (self.dia / "noticias.json").exists():
            return True
        import feedparser
        ahora = datetime.now(timezone.utc)
        desde = ahora - timedelta(hours=HORAS_INSTITUCIONAL)
        noticias, vistos, estado = [], set(), {}
        for medio, fuente in F.MEDIOS.items():
            try:
                r = requests.get(F.url_de(fuente.removeprefix("sitemap:")), headers=F.UA, timeout=20)
                n = 0
                entradas = feedparser.parse(r.content).entries if not fuente.startswith("sitemap:") else _mapa(r.text)
                for e in entradas:
                    t = e.get("published_parsed") or e.get("updated_parsed")
                    fecha = datetime(*t[:6], tzinfo=timezone.utc) if t else None
                    if fecha and fecha < desde:
                        continue
                    tit = re.sub(r"<[^>]+>", "", e.get("title") or "").strip()
                    if fuente.startswith("gnews"):
                        tit = re.sub(r"\s+-\s+[^-]+$", "", tit)
                    if not tit or e.get("link") in vistos:
                        continue
                    vistos.add(e.get("link"))
                    res = re.sub(r"<[^>]+>", " ", e.get("summary") or "")[:500].strip() if not fuente.startswith("gnews") else ""
                    tn = _n(f"{tit} {res}")
                    inst = sum(1 for p in INSTITUCIONAL if re.search(rf"\b{re.escape(_n(p))}", tn))
                    if fecha and fecha < ahora - timedelta(hours=HORAS_PARTIDO) and not inst:
                        continue                       # todo, de las últimas 30 h (29-nov: noticias del mismo día)
                    club = [c for c, ks in CLUBES.items() if any(re.search(rf"\b{re.escape(_n(k))}\b", tn) for k in ks)]
                    if "madrid" in club and "atletico" in tn and "real madrid" not in tn:
                        club.remove("madrid")
                    noticias.append({"medio": medio, "titular": tit, "resumen": res, "enlace": e.get("link"),
                                     "hora": fecha.isoformat() if fecha else None, "club": club,
                                     "polemica": sum(1 for p in POLEMICA if re.search(rf"\b{p}", tn)),
                                     "institucional": inst,
                                     "comillas": bool(re.search(r"[«\"“'‘]", tit))})
                    n += 1
                estado[medio] = n
            except Exception as ex:                    # un medio caído no para a los demás
                estado[medio] = f"fallo {type(ex).__name__}"
        (self.dia / "noticias.json").write_text(json.dumps(noticias, ensure_ascii=False, indent=1), encoding="utf-8")
        mb = sum(1 for x in noticias if x["club"])
        self.parte(f"recogida: {len(noticias)} noticias de {sum(1 for v in estado.values() if isinstance(v, int) and v)} "
                   f"medios ({mb} del Madrid o del Barça)")
        self.redes()
        return bool(noticias)

    def redes(self):
        try:
            import x_oficiales as XO
            tuits, fallos = XO.encargo(X_DIA, horas=36, por_cuenta=6)
        except Exception as ex:
            tuits, fallos = [], [type(ex).__name__]
        md = ["# Redes del día (cuentas oficiales comprobadas, futbol/fuentes.py)", ""]
        for t in tuits:
            md += [f"- **{t['quien']}** ({t['fecha'][:16]}): «{t['texto']}» {t['enlace']}"]
        (self.dia / "redes.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        self.parte(f"redes: {len(tuits)} publicaciones de cuentas oficiales" + (f" ({len(fallos)} sin leer)" if fallos else ""))

    # ------------------------------------------------------------ 2. candidatos
    def candidatos(self):
        if (self.dia / "candidatos.json").exists():
            return True
        N = self.json(self.dia / "noticias.json") or []
        lim = datetime.now(timezone.utc) - timedelta(hours=HORAS_PARTIDO)     # solo lo reciente (también si se reutiliza)
        N = [x for x in N if not x.get("hora") or datetime.fromisoformat(x["hora"]) >= lim]
        # primero Madrid y Barça; del resto, solo lo muy cubierto o muy polémico (un tema de otro club puede colarse si es grande)
        idx = [i for i, x in enumerate(N) if x["club"] or x["polemica"] >= 2 or x.get("institucional", 0) >= 2][:450]
        lista = "\n".join(f"{i}. [{N[i]['medio']}] {N[i]['titular']}" for i in idx)
        pide = ("Agrupa estos titulares de fútbol de hoy por NOTICIA (mismo hecho concreto, no por club). Devuelve JSON: "
                "{\"temas\": [{\"tema\": \"frase corta del hecho\", \"noticias\": [números]}]} solo con temas de 2 o más "
                "titulares, sin repetir números. Titulares:\n" + lista)
        grupos = None
        try:
            import gem
            r = gem.pide([pide], como_json=True)
            grupos = (r or {}).get("temas") if isinstance(r, dict) else None
        except Exception:
            grupos = None
        if not grupos:
            sal = self.dia / "grupos.json"
            (self.dia / "titulares.txt").write_text(lista, encoding="utf-8")
            subprocess.run(["claude", "-p", f"Lee dia/{self.f}/titulares.txt. {pide.split('Titulares:')[0]} Escribe el JSON "
                            f"en dia/{self.f}/grupos.json. Responde en una línea.", "--model", "sonnet",
                            "--permission-mode", "auto"], cwd=RAIZ, capture_output=True, timeout=CLAUDE_MIN)
            grupos = (self.json(sal) or {}).get("temas") or []
        vistos_t = set()
        for i in idx:                                   # 29-nov: lo institucional del Madrid/Barça vale aunque lo dé un solo medio,
            if N[i]["club"] and N[i].get("institucional", 0) >= 2 and N[i]["titular"][:40] not in vistos_t:   # siempre aparte
                vistos_t.add(N[i]["titular"][:40])
                grupos.append({"tema": N[i]["titular"], "noticias": [i], "solo": True})
        cands = []
        for g in grupos:
            ns = [N[i] for i in g.get("noticias", []) if isinstance(i, int) and 0 <= i < len(N)]
            if len(ns) < 2 and not g.get("solo"):
                continue
            medios = sorted({x["medio"] for x in ns})
            clubes = sorted({c for x in ns for c in x["club"]})
            ambos = bool(set(medios) & PRENSA_MADRID) and bool(set(medios) & PRENSA_BARNA)
            pol = max(x["polemica"] for x in ns)
            inst = max(x.get("institucional", 0) for x in ns)
            if inst >= 2 and not clubes and any(k in _n(" ".join(x["titular"] for x in ns)) for k in ("tebas", "laliga", "rfef", "uefa", "superliga", "cta")):
                clubes = ["institucional"]             # Tebas, LaLiga, la RFEF o la Superliga cuentan como los dos grandes
            # 29-nov-2026 (prueba: el 1-5 en Riazor salía primero solo por volumen): la polémica y las frases entre comillas
            # pesan más que el número de medios; un resultado sin polémica no gana a un choque con citas
            citas = sum(1 for x in ns if x["comillas"])
            puntos = (min(len(medios), 12) + (5 if ambos else 0) + min(pol, 5) * 4 + min(citas, 4) * 2)
            puntos += min(inst, 4) * 3                  # lo controvertido de los clubes y de Tebas también es polémica
            # 30-nov-2026 (NORMAS «el modelo del Short del VAR»): lo contado desde dentro (audios, cámaras, conversaciones
            # captadas, imágenes inéditas) es lo que más engancha: puntúa como dos polémicas más
            if any(re.search(DENTRO, _n(x["titular"])) for x in ns):
                puntos += 10
            if pol == 0 and inst == 0:
                puntos *= 0.5
            puntos *= 2.0 if clubes else 0.6           # NORMAS (29-nov): Madrid y Barça primero; otro club, solo si es grande
            cands.append({"tema": g.get("tema", ""), "puntos": round(puntos, 1), "clubes": clubes, "medios": medios,
                          "prensa_de_los_dos": ambos, "polemica": pol, "institucional": inst,
                          "tipo": "institucional" if inst > pol else "partido",
                          "noticias": [{k: x[k] for k in ("medio", "titular", "enlace", "resumen")} for x in ns]})
        cands.sort(key=lambda c: -c["puntos"])
        inst = [c for c in cands[12:] if c.get("tipo") == "institucional" and set(c["clubes"]) & {"madrid", "barca"}]
        cands = cands[:12] + inst[:6]                  # 29-nov: lo institucional de los dos grandes nunca se queda fuera
        (self.dia / "candidatos.json").write_text(json.dumps(cands, ensure_ascii=False, indent=1), encoding="utf-8")
        self.parte("candidatos: " + "; ".join(f"{c['tema'][:50]} ({c['puntos']})" for c in cands[:5]))
        return bool(cands)

    # ------------------------------------------------------------ 3. artículos
    def articulos(self):
        import articulos as A
        cands = self.json(self.dia / "candidatos.json") or []
        # los 5 primeros que no son «misma_historia» (29-nov: si no, el guionista no tenía texto de la otra polémica);
        # lo ya bajado no se repite
        vivos = [c for c in cands if not c.get("misma_historia")][:5]
        vivos += [c for c in cands if c.get("tipo") == "institucional" and c not in vivos][:6]
        horas = {x["enlace"]: x.get("hora") for x in self.json(self.dia / "noticias.json") or []}
        todas = [{**n, "hora": horas.get(n["enlace"])} for c in vivos for n in c["noticias"] if not n.get("texto")][:60]
        if not todas:
            return True
        # 29-nov-2026: después del número más alto (con huecos, contar ficheros sobrescribía artículos ya bajados)
        base = max((int(f.stem) for f in (self.dia / "articulos").glob("*.txt") if f.stem.isdigit()), default=-1) + 1
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(8) as ex:
            res = list(ex.map(A.baja, todas))
        ok = 0
        for k, (n, (txt, _)) in enumerate(zip(todas, res)):
            if txt:
                k += base
                (self.dia / "articulos" / f"{k:03d}.txt").write_text(
                    f"MEDIO: {n['medio']}\nTITULAR: {n['titular']}\nENLACE: {n['enlace']}\nFECHA: {n.get('hora') or ''}\n\n{txt}\n",
                    encoding="utf-8")
                for c in cands:
                    for x in c["noticias"]:
                        if x["enlace"] == n["enlace"]:
                            x["texto"] = f"articulos/{k:03d}.txt"
                ok += 1
        (self.dia / "candidatos.json").write_text(json.dumps(cands, ensure_ascii=False, indent=1), encoding="utf-8")
        self.parte(f"artículos: {ok}/{len(todas)} con texto completo")
        self.videos(A.TUITS)
        return ok > 0

    def videos(self, tuits, maximo=2, intentos=4):
        """30-nov-2026 (el usuario: «muchos de estos diálogos salen de vídeos y hay que transcribirlos»): los tuits con
        vídeo que incrustan los artículos de los candidatos, si son de una cuenta de la lista cerrada (futbol/fuentes.py),
        se bajan y se transcriben con Whisper (videos.py) a articulos/: lo que se oye vale como cita literal."""
        reg_f = self.dia / "videos.json"
        hechos = self.json(reg_f) or {}
        cuentas = {h.lower(): n for g in F.X.values() for n, h in g.items()}
        pend = [(c, i, m) for c, i, m in sorted(tuits) if c.lower() in cuentas and f"{c}/{i}" not in hechos][:intentos]
        if not pend:
            return
        import videos as V
        n = 0
        for c, i, m in pend:
            if n >= maximo:
                break
            url = f"https://x.com/{c}/status/{i}"
            try:
                r = V.transcribe(url, self.dia, medio=f"{cuentas[c.lower()]} (@{c})")
            except Exception as ex:
                r = None
                self.parte(f"vídeo {url}: sin transcribir ({type(ex).__name__})")
            hechos[f"{c}/{i}"] = str(r) if r else ""
            if r:
                n += 1
                self.parte(f"vídeo de @{c} (incrustado en {m}) transcrito: {Path(r).name}")
        reg_f.write_text(json.dumps(hechos, ensure_ascii=False, indent=1), encoding="utf-8")

    def misma_historia(self, hechos):
        """29-nov-2026 (el usuario: «veo todas las noticias muy parecidas en el mismo vídeo continuamente»): el Madrid-Alavés
        salía como tres temas (resultado, Mourinho, VAR) y copaba los Shorts. Los candidatos que comparten protagonistas
        o palabras clave con un Short ya hecho o publicado se marcan «misma_historia» y bajan al fondo."""
        textos = []
        for k in hechos:                               # 29-nov: solo título, kicker, tema y protagonistas (no todo el texto)
            S = self.json(self.dia / "shorts" / f"short_{k}.json") or {}
            textos.append(" ".join([S.get("titulo", ""), S.get("kicker", ""), " ".join(S.get("personajes") or [])]))
        textos += self.publicados()
        vacias = {"real", "madrid", "barca", "barcelona", "partido", "liga", "laliga", "futbol", "contra", "sobre", "tras",
                  "despues", "entre", "jornada", "equipo", "shorts", "desde", "porque", "cuando"}
        def claves(s):
            return {w for w in re.findall(r"\w{5,}", _n(s))} - vacias
        hechas = [claves(x) for x in textos]
        cands = self.json(self.dia / "candidatos.json") or []
        for c in cands:
            k = claves(c["tema"])                      # solo el tema: los grupos del modelo gratuito mezclan titulares
            c["misma_historia"] = any(len(k & h) >= 2 for h in hechas)
        cands.sort(key=lambda c: (c.get("misma_historia", False), -c["puntos"]))
        (self.dia / "candidatos.json").write_text(json.dumps(cands, ensure_ascii=False, indent=1), encoding="utf-8")

    def publicados(self, dias=7):
        """29-nov-2026 (prueba: el 2º Short repetía los audios del VAR ya publicados): títulos de los Shorts de Grada 47
        subidos los últimos días, para no repetir historia."""
        out = []
        for d in sorted((RAIZ / "dia").glob("*-futbol")):
            try:
                if (datetime.now() - datetime.strptime(d.name[:10], "%Y-%m-%d")).days > dias:
                    continue
            except ValueError:
                continue
            out += [x.get("titulo", "") for x in (self.json(d / "shorts" / "youtube.json") or [])]
        return [x for x in out if x]

    def material(self):
        fondos = sorted(p.name for p in (CATALOGO / "Fondos").glob("*.png"))
        pers = sorted(p.stem for p in (CATALOGO / "Personajes").rglob("*.png") if "_originales" not in p.parts
                      and "poses" not in p.parts)
        md = [f"# Material de Grada 47 · {self.fecha}", "",
              "- Candidatos con puntuación (más puntos = más polémica medible): `candidatos.json` (cada noticia con su "
              "`texto` en articulos/ si se pudo bajar).", "- Redes: `redes.md`. Titulares del día: `noticias.json`.",
              # 17-dic-2026 (mejora 6): lo que retiene y lo que echa a la gente, de la retención real de los Shorts
              *(["- Lee `archivo/aprendizajes_retencion_futbol.md`: lecciones de la retención real de nuestros Shorts "
                 "(qué gancho, tramos y cierre retienen). Aplícalas al escribir."]
                if (RAIZ / "archivo" / "aprendizajes_retencion_futbol.md").exists() else []),
              "", "## Fondos disponibles (futbol/imagenes/Fondos/)", *[f"- {f}" for f in fondos],
              "", "## Personajes con figura (futbol/imagenes/Personajes/)", ", ".join(pers)]
        (self.dia / "material.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # ------------------------------------------------------------ 4-5. guion y controles
    def guiones(self):
        self.material()
        hechos = []
        for n in range(1, self.num + 1):
            sal = self.dia / "shorts" / f"short_{n}.json"
            if sal.exists():
                hechos.append(n)
                continue
            ya = [(self.json(self.dia / "shorts" / f"short_{k}.json") or {}).get("titulo", "") for k in hechos]
            ya += self.publicados()
            self.misma_historia(hechos)
            if hechos:
                self.articulos()
            self.opus(f"Lee dia/{self.f}/material.md, candidatos.json, redes.md y los artículos. Elige la polémica nº {n} "
                      f"del día" + (f" (otra HISTORIA, no otro ángulo del mismo partido o del mismo caso: los candidatos con "
                                    f"«misma_historia» ya están contados en: {'; '.join(ya)}; salvo un hecho NUEVO de peso)"
                                    if ya else "") +
                      (" Si el Short ya hecho es del Madrid y hay una polémica del Barça con citas literales (o al revés), "
                       "elige esa: uno de cada club." if hechos else "") +
                      " Si no queda polémica de partido con citas, busca una INSTITUCIONAL (candidatos con «tipo»: "
                      "«institucional»: Tebas y LaLiga, deudas, obras, denuncias, juicios, elecciones, multas…)." +
                      f" y escribe dia/{self.f}/shorts/short_{n}.json y fondo_short_{n}.json. Las citas, letra a letra "
                      "como en los artículos o en redes.md. Si no hay otra polémica con citas literales comprobadas, no "
                      "escribas nada.", f"guion del Short {n}")
            if sal.exists() and self.control(n):
                hechos.append(n)
                import ganchos_short as GS                 # 17-dic-2026: los tres ganchos, por Telegram
                S = self.json(sal) or {}
                GS.avisa(self.f, S, S.get("titulo", f"short_{n}"))
            elif sal.exists():
                sal.rename(sal.with_name(f"descartado_{n}.json"))
        return hechos

    def control(self, n):
        import prechequeo as PQ
        import shorts_guion as SG
        sal = self.dia / "shorts" / f"short_{n}.json"
        for intento in range(3):
            S = self.json(sal)
            if isinstance(S, dict):
                self.fondos_nuevos(n, S)
            if not isinstance(S, dict) or not S.get("voz") or not S.get("quien_citas"):
                fallos = ["el fichero no es válido o le faltan «voz» o «quien_citas»"]
            else:
                voz = S["voz"]
                base = PQ._fuentes(self.f)
                fallos = [f"cita que no está literal en el material: «{c}»" for c in re.findall(r"«([^»]+)»", voz)
                          if PQ._n(c) not in base]
                # 30-nov-2026 (formato conversación): una cita de antes vale como CONTEXTO de la noticia del día si el
                # guion la marca en «citas_de_contexto» y la voz dice cuándo se dijo («en septiembre», «ya en verano»…)
                contexto = {PQ._n(c) for c in S.get("citas_de_contexto") or []}
                fechada = re.search(r"\b(en (enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|"
                                    r"diciembre|verano|invierno|primavera|oto[ñn]o|su libro|su d[ií]a|20\d\d)|ya (dijo|respondi[oó]|"
                                    r"contest[oó]|lo dej[oó])|hace (meses|semanas|un año|unos d[ií]as|d[ií]as)|la semana pasada|el mes pasado|"
                                    r"el (lunes|martes|mi[eé]rcoles|jueves|viernes|s[aá]bado|domingo) pasado)", voz, re.I)
                fallos += [f"cita de una noticia antigua (más de 30 h; solo noticias del mismo día): «{c}»"
                           for c in re.findall(r"«([^»]+)»", voz) if self.antigua(c)
                           and not (PQ._n(c) in contexto and fechada)]
                fallos += [f"cita sin quien_citas: «{c}»" for c in re.findall(r"«([^»]+)»", voz)
                           if c not in S["quien_citas"]]
                fallos += [f"repetición o palabra vetada: {r}" for r in SG.repeticiones(voz) + SG.vetadas(voz)]
                fallos += [f"cita mal presentada: {r}" for r in SG.citas_sin_presentar(voz)]   # 26-dic-2026
                nv = SG.norma_voz(voz)                     # 27-dic-2026: dos comas seguidas, nunca; conectores
                fallos += nv if intento < 2 else []        # (en la última vuelta no tira el Short: avisa por el parte)
                if nv and intento == 2:
                    self.parte(f"short_{n}: AVISO, NORMA DE VOZ SIN CUMPLIR: {'; '.join(nv)[:250]}")
                fallos += [f"fondo que no existe: {f}" for f in (S.get("fondos_quien") or {}).values()
                           if not (CATALOGO / "Fondos" / f).exists()]
                fallos += ["menciona El Hoyformativo"] if "hoyformativo" in _n(json.dumps(S, ensure_ascii=False)) else []
                import ganchos_short as GS                 # 17-dic-2026: tres ganchos, el elegido abre la voz
                fallos += GS.revisa(S)
                if intento == 0:                           # 19-dic-2026 (canales sincronizados): coletillas como en EH
                    try:
                        import coletillas as COL
                        fallos += [f"coletilla: {c}" for c in COL.problemas(voz, excluir_fecha=self.f)]
                    except Exception:
                        pass
                    try:                                   # 19-dic-2026: estándar de oro también en el Short (los dos canales)
                        import estandar_oro
                        fallos += [f"estándar de oro: {x}" for x in estandar_oro.faltas(S, voz, CATALOGO / "Fondos")]
                    except Exception:
                        pass
                    if not fallos:                         # la mesa, con el guion ya limpio (como en EH, tras el prechequeo)
                        fallos += [f"mesa de control: {x}" for x in self.mesa(voz, f"el Short {n}")]
            if not fallos:
                try:                                       # registro común: mañana ningún canal la repite
                    import coletillas as COL
                    COL.registra(self.f, S.get("voz", ""))
                    COL.escribe_evitar(RAIZ / "archivo" / "coletillas_evitar.txt")
                except Exception:
                    pass
                for g in S.get("golpes") or []:          # «cuando» = la palabra tal cual, sin puntuación
                    g["cuando"] = re.sub(r"[^\w\sáéíóúñü]", "", g.get("cuando", ""), flags=re.I).strip()
                S["golpes"] = [g for g in S.get("golpes") or [] if g["cuando"] and _n(g["cuando"]) in _n(S["voz"])]
                sal.write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
                break
            self.parte(f"short_{n}: {'; '.join(fallos)[:300]}")
            if intento < 2:
                self.opus(f"Corrige dia/{self.f}/shorts/short_{n}.json: {'; '.join(fallos)}. Las citas tienen que estar "
                          "LETRA A LETRA en articulos/ o redes.md (si no se puede, quita esa cita y reescribe el puente).",
                          f"corrección del Short {n}")
        else:
            self.parte(f"short_{n}: DESCARTADO (no pasa los controles)")
            return False
        self.figuras(n)
        self.voz(n)
        return True

    def fondos_nuevos(self, n, S):
        """29-nov-2026 (el usuario: «los fondos que sean distintos y relacionados con la noticia; si no los tienes,
        generarlos igual que haces con los personajes»): «fondos_nuevos» = {"Nombre descriptivo.png": "descripción"}; se
        generan con gpt-image-2 y se guardan en futbol/imagenes/Fondos/ para reutilizarlos."""
        nuevos = {k: v for k, v in (S.get("fondos_nuevos") or {}).items() if not (CATALOGO / "Fondos" / k).exists()}
        if not nuevos:
            return
        import imagen_fondo
        for nombre, desc in list(nuevos.items())[:3]:
            d = CATALOGO / "Fondos" / (nombre if nombre.endswith(".png") else nombre + ".png")
            try:
                if imagen_fondo.fondo_catalogo(desc, d):   # OpenAI -> Gemini -> FLUX, guardado en el catálogo
                    self.parte(f"short_{n}: fondo nuevo «{d.name}» generado y guardado en el catálogo")
                else:
                    self.parte(f"short_{n}: no se pudo generar el fondo «{d.name}»")
            except Exception as ex:
                self.parte(f"short_{n}: fondo «{d.name}» sin hacer ({type(ex).__name__})")

    def antigua(self, cita):
        """29-nov-2026: True si la cita solo está en artículos con FECHA de hace más de 30 h (y en ninguno reciente)."""
        import prechequeo as PQ
        lim = datetime.now(timezone.utc) - timedelta(hours=HORAS_PARTIDO)
        nc, fechas = PQ._n(cita), []
        for f in (self.dia / "articulos").glob("*.txt"):
            t = f.read_text(encoding="utf-8", errors="ignore")
            if nc in PQ._n(t):
                m = re.search(r"^FECHA: (\S+)", t, re.M)
                try:
                    fechas.append(datetime.fromisoformat(m.group(1)) if m else None)
                except ValueError:
                    fechas.append(None)
        return bool(fechas) and all(f is not None and f < lim for f in fechas)

    @staticmethod
    def ropa(cargo):
        """30-nov-2026 (el usuario: «los futbolistas vestidos de futbolista con su equipación real; sin escudo, pero con sus
        colores reales»): la ropa de la figura según su cargo («Delantero del Deportivo», «Portero del Alavés», «Árbitro»)."""
        import figura_ia
        c = cargo or ""
        if re.search(r"\b(árbitro|arbitro|colegiado|VAR)\b", c, re.I):
            return ("a plain referee kit (black shirt, shorts and socks, referee whistle) without logos or federation crests; "
                    "football boots")
        m = re.search(r"\b(?:del|de la|de los|de)\s+(.+)$", c)
        if m and re.search(r"\b(delantero|defensa|central|lateral|centrocampista|mediocentro|medio|extremo|portero|"
                           r"guardameta|futbolista|jugador|capitán|capitan|mediapunta|pivote|interior)\b", c, re.I):
            return figura_ia.ropa_futbol(m.group(1).strip(" ."), bool(re.search(r"portero|guardameta", c, re.I)))
        return None

    def figuras(self, n, S=None, pieza=None):
        S = S if S is not None else (self.json(self.dia / "shorts" / f"short_{n}.json") or {})
        pieza = pieza or f"short_{n}"
        # 30-nov-2026: también los que solo se nombran («menciones»: salen en pantalla cuando el presentador habla de ellos)
        nombres = sorted({*S.get("quien_citas", {}).values(), *(S.get("menciones") or [])})
        # 19-dic-2026 (el usuario: «la biblioteca tiene que ser común para ambos canales»; Puigdemont se creó con IA y ya
        # estaba en Imagenes/Políticos): antes de gastar OpenAI se mira también la biblioteca de El Hoyformativo
        hay = {_n(p.stem) for d in (CATALOGO / "Personajes", RAIZ / "Imagenes" / "Políticos") for p in d.rglob("*.png")
               if "_originales" not in p.parts}
        for q in nombres:
            if len(q.split()) < 2:                     # un club o LaLiga: sin figura (lo lee el presentador)
                continue
            import presentador as PR
            if PR.es_medio(q):                         # 2-dic-2026: un medio sale en su recorte de periódico, sin figura
                continue
            if PR.escudo_de(q):                        # 20-dic-2026: un club sale con su escudo, nunca con una figura
                continue
            claves = {_n(x) for x in q.split() if len(x) > 3} | {_n((S.get("nombres_cortos") or {}).get(q, ""))}
            if any(k and any(k.replace(" ", "") in h for h in hay) for k in claves):
                continue
            try:
                import figura_ia
                os.environ.pop("EH_SIN_FIGURA_IA", None)
                cargo = (S.get("cargos") or {}).get(q, "")
                r = figura_ia.crea(q, CATALOGO / "Personajes", self.f, contexto=cargo or "fútbol", ropa=self.ropa(cargo))
                self.parte(f"{pieza}: figura de {q}: {'hecha con IA' if r else 'no se pudo (su cita la lee el presentador)'}")
            except Exception as ex:
                self.parte(f"{pieza}: figura de {q} sin hacer ({type(ex).__name__})")

    def voz(self, n):
        import prechequeo as PQ
        import prevuelo_voz as PV
        sal = self.dia / "shorts" / f"short_{n}.json"

        def reales(v):                                 # lo que se puede arreglar escribiendo (fuera de las citas)
            return [p for p in v.get("problemas", []) if p.get("tipo") not in ("nombre propio",)
                    and not (p.get("tipo") == "cambio de ritmo" and "comentarios" in (p.get("texto") or ""))
                    and not (p.get("tipo") == "pronunciación" and (p.get("texto") or "")[:1].isupper())]
        for vuelta in range(2):
            S = self.json(sal)
            v = PV.revisa_aparte(S["voz"])
            fuera = reales(v)
            if not fuera:
                self.parte(f"short_{n}: control de voz: suena fluido")
                return
            lista = "; ".join(f"[{p.get('tipo')}] «{(p.get('texto') or '')[:80]}»: {p.get('detalle', '')}" for p in fuera)
            if vuelta == 1:
                self.parte(f"short_{n}: AVISO, tras corregir aún suena raro: {lista[:250]}")
                return
            antes = S["voz"]
            self.opus(f"Control de VOZ de dia/{self.f}/shorts/short_{n}.json (Whisper): no suena fluido en: {lista}. Arregla "
                      "cada punto en «voz» según la partitura de NORMAS §4 (otra palabra, punto y nexo, integrar la frase de "
                      "enlace corta en la anterior, partir la frase). Las citas «» no se tocan. Si cambias una palabra que "
                      "sale en «golpes», actualízalo. 1-dic-2026 (el usuario: la pregunta no la lee bien; la cita del "
                      "juez queda aislada): NUNCA conviertas una frase en pregunta (Tristán entona mal las preguntas en "
                      "mitad del guion; la única pregunta es la del cierre) y NUNCA quites ni recortes la frase que "
                      "presenta y explica una cita: cada cita necesita su contexto y su conexión con la historia.", f"control de voz del Short {n}")
            S2 = self.json(sal) or {}
            if sorted(PQ._n(c) for c in re.findall(r"«([^»]+)»", S2.get("voz", ""))) != \
                    sorted(PQ._n(c) for c in re.findall(r"«([^»]+)»", antes)):
                S2["voz"] = antes
                sal.write_text(json.dumps(S2, ensure_ascii=False, indent=1), encoding="utf-8")
                self.parte(f"short_{n}: Opus tocó una cita al arreglar la voz: se queda el texto anterior")
                return

    # ------------------------------------------------------------ 6. montaje y revisión
    def montaje(self, hechos):
        listos = []
        for n in hechos:
            mp4 = self.dia / "shorts" / f"short_{n}.mp4"
            # 14-dic-2026 (el usuario: «el control de calidad debería detectarlo, ya que tarda tanto en montar»): control
            # previo en segundos (escenas que se caerán, personajes sin hueco, frases que la voz leerá atropelladas)
            self.py("previo.py", self.f, n, "--telegram", log="shorts.log", env=ENV_MONTAJE, timeout=600)
            # 27-dic-2026: el estándar nuevo (Opus 5.6 dirige, HyperFrames monta); si no puede, el montaje de antes
            nuevo = self.py("montaje_hf/hf.py", "monta", self.f, n, log="shorts.log", env=ENV_MONTAJE, timeout=9000) == 0 and mp4.exists()
            self.parte(f"short_{n}: " + ("montaje nuevo dirigido por Opus 5.6" if nuevo else
                                         "AVISO, el montaje nuevo no ha salido (shorts.log); se hace con el de antes"))
            if not nuevo and (self.py("presentador.py", self.f, n, log="shorts.log", env=ENV_MONTAJE, timeout=2400) != 0
                              or not mp4.exists()):
                self.parte(f"short_{n}: FALLO al montar (mira shorts.log)")
                continue
            # 3-dic-2026 (el usuario, para TikTok): el primer segundo, la portada de calidad, tipo miniatura
            if not nuevo and self.py("portada_short.py", self.f, n, log="shorts.log", env=ENV_MONTAJE, timeout=600) != 0:
                self.parte(f"short_{n}: AVISO, sin portada al principio (mira shorts.log)")
            ok, nota = self.revisa(n, mp4)
            self.parte(f"short_{n}: montado; revisión: {nota}")
            if ok:
                listos.append(n)
        return listos

    def revisa(self, n, mp4, que="un Short vertical de fútbol"):
        from PIL import Image
        h_, m_, s_ = re.search(r"Duration: (\d+):(\d+):([\d.]+)", subprocess.run(
            [FF, "-i", str(mp4)], capture_output=True, text=True).stderr).groups()
        dur = int(h_) * 3600 + int(m_) * 60 + float(s_)  # 30-nov-2026: antes solo los segundos (1:02 salía «2 s»)
        tmp = self.dia / "shorts" / f"hoja_{n}"
        tmp.mkdir(parents=True, exist_ok=True)
        ims = []
        for k in range(12):
            t = 0.5 + k * (dur - 1) / 11
            f = tmp / f"{k:02d}.png"
            subprocess.run([FF, "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", "-vf",
                            "scale=300:-1", str(f)])
            if f.exists():
                ims.append(Image.open(f).convert("RGB"))
        hoja = self.dia / "shorts" / f"hoja_{n}.jpg"
        if ims:
            w, h = ims[0].size
            H = Image.new("RGB", (w * 6, h * 2))
            for k, im in enumerate(ims):
                H.paste(im, ((k % 6) * w, (k // 6) * h))
            H.save(hoja, quality=85)
        # 30-nov-2026: el ÚLTIMO valor (el resumen); el primero es el del arranque (-70) y daba por mudo un Short que sonaba
        lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(
            [FF, "-hide_banner", "-i", str(mp4), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)
        lufs = float(lufs[-1]) if lufs else None
        nota = f"{dur:.0f} s, {lufs} LUFS"
        if lufs is None or not -17 <= lufs <= -12:
            return False, nota + " (sonido fuera de rango)"
        try:                                           # revisión visual con Gemini (gratis); si no responde, no bloquea
            import gem
            r = gem.pide([gem.imagen(Image.open(hoja)),
                          f"Hoja de 12 fotogramas de {que} (presentador ficticio y figuras ilustradas "
                          "con globos de cita). ¿Hay algo roto: textos que se salen o se cortan, globos o figuras que se "
                          "pisan, una figura cortada por el borde, una imagen en blanco o negro, la marca «El Hoyformativo»? "
                          "Responde JSON {\"veredicto\": \"APTO\"|\"CORREGIR\", \"motivo\": \"...\"}."], como_json=True)
            if isinstance(r, dict) and r.get("veredicto") == "CORREGIR":
                return False, nota + f"; revisión visual: {r.get('motivo', '')[:160]}"
            nota += "; revisión visual APTO" if isinstance(r, dict) else "; revisión visual sin hacer"
        except Exception as ex:
            nota += f"; revisión visual sin hacer ({type(ex).__name__})"
        return True, nota

    # ------------------------------------------------------------ 7. subida
    def subida(self, listos):
        # 22-dic-2026 (el usuario: «tienes que enviarlos siempre por Telegram primero»): por Telegram y a esperar su OK
        try:
            import notifica
            notifica.pide_ok(self.f, "shorts")
            self.parte("Shorts enviados por Telegram; se suben cuando el usuario dé el OK")
        except Exception as ex:
            self.parte(f"NO SE PUDIERON MANDAR LOS SHORTS POR TELEGRAM ({type(ex).__name__})")
        return
        # 1-dic-2026: si ya hay Shorts subidos a mano ese día (youtube.json), se suben solo los que faltan, de uno en uno
        ya = {x.get("short") for x in (self.json(self.dia / "shorts" / "youtube.json") or [])}
        if ya:
            faltan = [n for n in listos if f"short_{n}" not in ya]
            if not faltan:
                return
            fallo = any(self.py("subir.py", self.f, "shorts", n, log="publicacion.log", timeout=3600) != 0 for n in faltan)
        else:
            fallo = self.py("subir.py", self.f, "shorts", log="publicacion.log", timeout=3600) != 0
        if fallo:
            self.parte("NO SE PUDIERON SUBIR LOS SHORTS A GRADA 47 (mira publicacion.log)")
            self.aviso("⚽ Grada 47: los Shorts de hoy están montados pero no se han podido subir (mira publicacion.log).")
            return
        self.parte("Shorts subidos a Grada 47, privados y programados")
        try:
            import notifica
            tok, chat = notifica.credenciales()
            reg = {x["short"]: x for x in self.json(self.dia / "shorts" / "youtube.json") or []}
            for n in listos:
                x = reg.get(f"short_{n}", {})
                notifica.manda_video(f"https://api.telegram.org/bot{tok}", chat, self.dia / "shorts" / f"short_{n}.mp4",
                                     f"⚽ Grada 47 · {x.get('titulo', '')}\nSale {x.get('publica') or 'cuando lo publiques'}: "
                                     f"{x.get('url', '')}. Si no te gusta, dímelo antes de esa hora.")
        except (SystemExit, Exception) as e:
            print(f"(Telegram: {e})")

    # ------------------------------------------------------------ el vídeo largo (2-dic-2026)
    # El usuario: «a partir de ahora cambio de estrategia, hacemos 1 Short y un vídeo largo por día y por canal»; elige el
    # resumen de las 3 polémicas del día de Madrid y Barça, cada una en formato conversación, 1:30 (19-dic-2026).
    def citas_largo(self, E):
        """[(cita, quien)] de cada «di» del largo, con quien la dice según los items de su paso."""
        out = []
        for s in E.get("secciones") or []:
            for p in s.get("pasos") or []:
                ve = p.get("ve") or {}
                fichas = [it for it in (ve.get("items") or []) if isinstance(it, dict)]
                if isinstance(ve.get("persona"), dict):
                    fichas.append(ve["persona"])
                for c in re.findall(r"«([^»]+)»", p.get("di", "")):
                    q = next((it.get("nombre") for it in fichas if it.get("cita") and
                              (_n(c) in _n(it["cita"]) or _n(it["cita"]) in _n(c))), None)
                    out.append((c, q))
        return out

    def guion_largo(self):
        sal = self.dia / "episodio.json"
        for intento in range(3):
            if not sal.exists():
                hecho = self.json(self.dia / "shorts" / "short_1.json") or {}
                self.opus(f"Lee dia/{self.f}/material.md, candidatos.json, redes.md y los artículos, y la sección «El vídeo "
                          f"largo» de tu fichero. Escribe dia/{self.f}/episodio.json: el resumen de las 3 polémicas del "
                          f"día de Madrid y Barça, cada una en formato conversación, 1:30 aproximadamente"
                          + (f" (el Short de hoy cuenta «{hecho.get('titulo', '')}»: puede ser una de ellas)" if hecho else "")
                          + ". ESTÁNDAR DE ORO (NORMAS §6, el Short del gato de Laporta): cada pieza, un Short de oro, con su "
                          "escena a medida en «escenas_dato» (oficina/CONTRATOS.md, «Escenas a medida»), UN «golpe», 1-2 «datos» que expliquen (el dato grande a la derecha del presentador: {cuando, rotulo, grande, pie}), un «tema» de 2-4 palabras (rótulo fijo), UNA cita y UNA réplica por pieza y 205-220 palabras (22-dic-2026: «muy atropellado»), el PLANO VISUAL «poses» y «planos» (guía del guionista, «En el vídeo largo»), "
                          "«fondos_quien», y «fondos_citas»/«fondos_tramos» donde toque"
                          + ". HILO CONDUCTOR Y SENCILLEZ (NORMAS §5, 19-dic-2026): un solo relato, no piezas pegadas; abre "
                          "con 1-2 frases de opinión irónica que anuncien lo que une las polémicas de hoy (no con una cita); "
                          "cada pieza: quién y qué pasó en una frase llana, la cita ya presentada, la réplica y un remate que "
                          "deje el pie a la siguiente; enlaces por personaje, consecuencia o contraste, nunca fórmulas como «Y "
                          "de los despachos al césped»; una cifra por pieza, nada de números de artículo; mejor 3 piezas bien "
                          "contadas que 4 apretadas"
                          + ". FE DE ERRATAS (norma común con El Hoyformativo): si dia/" + self.f + "/correcciones.md trae "
                          "correcciones (no «SIN CORRECCIONES»), añade antes de la despedida una sección «Corrección» que "
                          "empiece «Antes de terminar, una corrección.» y diga la propuesta tal cual, sin pulla"
                          + ". Las citas, letra a letra como en los artículos o en redes.md. Si no hay al menos 2 polémicas "
                          "con citas literales comprobadas, no escribas nada.", "guion del vídeo largo")
            E = self.json(sal)
            if not isinstance(E, dict) or not E.get("secciones"):
                if sal.exists():
                    sal.rename(sal.with_name("descartado_episodio.json"))
                return False
            import prechequeo as PQ
            import shorts_guion as SG
            base = PQ._fuentes(self.f)
            contexto = {PQ._n(c) for c in E.get("citas_de_contexto") or []}
            texto = " ".join(p.get("di", "") for s in E["secciones"] for p in s.get("pasos") or [])
            fallos = []
            for c, q in self.citas_largo(E):
                if PQ._n(c) not in base:
                    fallos.append(f"cita que no está literal en el material: «{c}»")
                elif self.antigua(c) and PQ._n(c) not in contexto:
                    fallos.append(f"cita de una noticia antigua sin marcar en citas_de_contexto ni fechar: «{c}»")
                if not q:
                    fallos.append(f"cita sin item en «ve» de su paso (nombre y cita): «{c}»")
            fallos += [f"repetición o palabra vetada: {r}" for r in SG.repeticiones(texto) + SG.vetadas(texto)]
            fallos += [f"cita mal presentada: {r}" for r in SG.citas_sin_presentar(texto)]   # 26-dic-2026
            nv = [r for s in E["secciones"] for r in SG.norma_voz(   # 27-dic-2026: dos comas seguidas, nunca; conectores
                " ".join(p.get("di", "") for p in s.get("pasos") or []))]
            fallos += nv if intento < 2 else []            # (en la última vuelta no tira el largo: avisa por el parte)
            if nv and intento == 2:
                self.parte(f"largo: AVISO, NORMA DE VOZ SIN CUMPLIR: {'; '.join(nv)[:250]}")
            for s in E["secciones"]:
                fallos += [f"fondo que no existe: {f}" for f in [*(s.get("fondos_quien") or {}).values(),
                                                                  *([s["fondo_presentador"]] if s.get("fondo_presentador") else [])]
                           if not (CATALOGO / "Fondos" / f).exists()]
            fallos += ["menciona El Hoyformativo"] if "hoyformativo" in _n(json.dumps(E, ensure_ascii=False)) else []
            import estandar_oro                       # 19-dic-2026: estándar de oro en cada pieza (NORMAS §6)
            oro = []
            for s in E["secciones"]:
                if not s.get("titulo", "").startswith(("0", "1")):       # las piezas «01 / …»; sin sumario ni despedida
                    continue
                oro += [f"{s['titulo']}: {x}" for x in estandar_oro.faltas(
                    s, " ".join(p.get("di", "") for p in s.get("pasos") or []), CATALOGO / "Fondos")]
            if oro and intento == 0:                  # se pide corregir; si en la 2.ª vuelta falta, se monta igual
                fallos += oro
            palabras = len(texto.split())
            # 19-dic-2026 (auditoría; normas comunes a los dos canales): el largo dura 1:30 aproximadamente, 205-220 palabras (22-dic-2026)
            # con la despedida, igual que en El Hoyformativo (salía con 353-380 y muy cargado de datos)
            suaves = []                               # se piden en la 1.ª vuelta; en la 2.ª no descartan el largo
            if palabras > 230:
                suaves.append(f"el largo tiene {palabras} palabras y debe tener 205-220 con la despedida (1:30 "
                              "aproximadamente): quita datos secundarios, cifras de más y, si hace falta, la polémica menos fuerte "
                              "(3 bien contadas); nunca las citas ni los conectores")
            elif palabras < 170:
                suaves.append(f"el largo tiene solo {palabras} palabras (205-220 con la despedida)")
            try:                                       # 19-dic-2026 (canales sincronizados): coletillas como en EH
                import coletillas as COL
                suaves += [f"coletilla: {c}" for c in COL.problemas(texto, excluir_fecha=self.f)]
            except Exception:
                pass
            if intento == 0 and not fallos:            # la mesa de límites y cumplimiento, como en EH
                suaves += [f"mesa de control: {x}" for x in self.mesa(texto, "el vídeo largo")]
            if intento == 0:
                fallos += suaves
            elif suaves:
                self.parte(f"largo: AVISO, {suaves[0][:120]}")
            if not fallos:
                try:
                    import coletillas as COL
                    COL.registra(self.f, texto)
                    COL.escribe_evitar(RAIZ / "archivo" / "coletillas_evitar.txt")
                except Exception:
                    pass
                self.parte(f"largo: guion listo ({palabras} palabras, {len(E['secciones']) - 2} polémicas)")
                return True
            self.parte(f"largo: {'; '.join(fallos)[:300]}")
            if intento < 2:
                self.opus(f"Corrige dia/{self.f}/episodio.json: {'; '.join(fallos)}. Las citas tienen que estar LETRA A "
                          "LETRA en articulos/ o redes.md (si no se puede, quita esa cita y reescribe el puente).",
                          "corrección del vídeo largo")
        sal.rename(sal.with_name("descartado_episodio.json"))
        self.parte("largo: DESCARTADO (no pasa los controles)")
        return False

    def montaje_largo(self):
        E = self.json(self.dia / "episodio.json") or {}
        fichas = [it for s in E.get("secciones") or [] for p in s.get("pasos") or []
                  for it in ((p.get("ve") or {}).get("items") or []) if isinstance(it, dict) and it.get("nombre")]
        self.figuras(0, S={"quien_citas": {it.get("cita", ""): it["nombre"] for it in fichas},
                           "cargos": {it["nombre"]: it.get("cargo", "") for it in fichas}}, pieza="largo")
        # 22-dic-2026: la miniatura antes del montaje: el largo arranca con ella
        if not (self.dia / "miniatura.png").exists():
            self.py("miniatura_auto.py", self.f, log="miniatura.log", env=ENV_MONTAJE, timeout=1800)
        mp4 = self.dia / "episodio.mp4"
        try:                                            # 19-dic-2026 (canales sincronizados): el MISMO control de voz
            import jornada as _J                        # del largo que El Hoyformativo (misma función, no una copia)
            if not mp4.exists():
                _J.Jornada.control_voz_largo(self)
        except Exception as ex:
            self.parte(f"control de voz del largo sin hacer ({type(ex).__name__})")
        if _J.Jornada.presentador_largo(self, ENV_MONTAJE) != 0 or not mp4.exists():   # 22-dic-2026: con ensayo
            self.parte("largo: FALLO al montar (mira render.log)")
            return False
        ok, nota = self.revisa("largo", mp4, que="un vídeo horizontal de fútbol")
        self.parte(f"largo: montado; revisión: {nota}")
        if not ok:
            mp4.rename(mp4.with_name("revisar_episodio.mp4"))
        return ok

    def publicacion_largo(self):
        """publicacion.md (lo lee subir.py): título, descripción con capítulos y fuentes, hashtags y etiquetas."""
        E = self.json(self.dia / "episodio.json") or {}
        caps = self.json(self.dia / "capitulos.json") or []
        lineas = [E.get("descripcion", "").strip(), ""]
        if caps:
            caps[0]["t"] = 0
            lineas += [f"{int(c['t']) // 60}:{int(c['t']) % 60:02d} {c['titulo']}" for c in caps] + [""]
        for s in E.get("secciones") or []:
            if s.get("contexto"):
                lineas += [f"{s.get('titulo', '')}: {s['contexto'].strip()}", ""]
        fuentes = list(dict.fromkeys(f for s in E.get("secciones") or [] for f in s.get("fuentes") or []))
        lineas += ["¿Qué opinas? Te leo en comentarios.", "",
                   "Frases literales y comprobadas en su fuente. Contenido revisado por el equipo editorial de Grada 47 "
                   "antes de publicarse.", ""]
        if fuentes:
            lineas += ["Fuentes: " + ", ".join(fuentes), ""]
        lineas += ["El fondo, el presentador (un personaje ficticio) y las ilustraciones de los protagonistas están "
                   "generados con IA; las frases que se les atribuyen son citas literales publicadas por los medios."]
        hs = list(dict.fromkeys([*(E.get("hashtags") or []), "#Fútbol", "#LaLiga", "#Grada47"]))[:15]
        etiquetas = list(dict.fromkeys([*(E.get("etiquetas") or []), "fútbol", "LaLiga", "Grada 47"]))
        md = [f"# Publicación · {E.get('fecha', self.fecha)}", "", "## Título", "```", E.get("titulo_video", "")[:100], "```",
              "", "## Descripción", "```", "\n".join(lineas).strip(), "```", "", "## Hashtags", "```", " ".join(hs), "```",
              "", "## Etiquetas", "```", ", ".join(etiquetas), "```", ""]
        (self.dia / "publicacion.md").write_text("\n".join(md), encoding="utf-8")

    def subida_largo(self):
        if (self.dia / "youtube.json").exists():
            return True
        self.publicacion_largo()
        if not (self.dia / "miniatura.png").exists():
            self.py("miniatura_auto.py", self.f, log="miniatura.log", env=ENV_MONTAJE, timeout=1800)
        # 22-dic-2026 (el usuario: «tienes que enviarlos siempre por Telegram primero»): se sube solo con su OK
        if (self.dia / "revision.json").exists():
            return True
        try:
            import notifica
            notifica.pide_ok(self.f, "largo")
        except Exception as ex:
            self.parte(f"NO SE PUDO MANDAR EL LARGO POR TELEGRAM ({type(ex).__name__})")
            return False
        self.parte("largo enviado por Telegram; se sube a Grada 47 cuando el usuario dé el OK")
        return True

    # ------------------------------------------------------------
    def corre(self):
        self.parte(f"jornada de Grada 47 en marcha (el largo" + (f" y {self.num} Short(s))" if self.num else "; Shorts a demanda)"))
        self.py("sincronia.py", "--aviso", log="jornada_py.log", timeout=120)   # 19-dic-2026: canales sincronizados
        for fase in (self.recogida, self.candidatos, self.articulos):
            if not fase():
                self.parte(f"FALLO en {fase.__name__}")
                self.aviso(f"⚽ Grada 47: la jornada de hoy se paró en «{fase.__name__}».")
                return 1
        try:                                             # 19-dic-2026 (canales sincronizados): fe de erratas como EH
            self.py("erratas.py", self.f, log="jornada_py.log", timeout=900)
        except Exception as ex:
            self.parte(f"fe de erratas sin hacer ({type(ex).__name__})")
        hechos = self.guiones()
        hay_largo = self.guion_largo() if not getattr(self, "sin_claude", False) else False
        if getattr(self, "sin_claude", False):         # 22-dic-2026: mejor ningún vídeo que uno sin Opus
            self.aviso("⚽ Grada 47: Claude no tiene cuota (límite semanal agotado). Hoy no sale vídeo para no publicar "
                       "uno escrito sin el guionista. Vuelve a lanzar la jornada cuando se renueve el límite.")
            return 1                   # 2-dic-2026: 1 Short y 1 largo al día
        if not hechos and not hay_largo:
            self.aviso("⚽ Grada 47: hoy no hay ninguna polémica con citas literales comprobadas; no sale Short ni largo.")
            return 0
        if hay_largo and self.montaje_largo():
            self.subida_largo()                          # primero el largo (14:00); el Short, después (20:00)
        elif hay_largo:
            self.aviso("⚽ Grada 47: el vídeo largo de hoy no pasó la revisión y no se sube (revisar_episodio.mp4).")
        listos = self.montaje(hechos)
        for n in set(hechos) - set(listos):          # lo que no pasa la revisión no se sube
            mp4 = self.dia / "shorts" / f"short_{n}.mp4"
            if mp4.exists():
                mp4.rename(mp4.with_name(f"revisar_{n}.mp4"))
        if listos:
            self.subida(listos)
        malos = sorted(set(hechos) - set(listos))
        if malos:
            self.aviso(f"⚽ Grada 47: {len(malos)} Short(s) no pasaron la revisión y no se suben: "
                       + ", ".join(f"revisar_{n}.mp4" for n in malos) + ". Míralo en el parte del día.")
        self.parte("jornada de Grada 47 terminada")
        return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    fecha = a[0] if a and re.fullmatch(r"\d{4}-\d{2}-\d{2}", a[0]) else time.strftime("%Y-%m-%d")
    num = int(a[1]) if len(a) > 1 else (int(a[0]) if a and a[0].isdigit() else 0)   # 22-dic-2026: Shorts a demanda
    sys.exit(JornadaFutbol(fecha, num).corre())
