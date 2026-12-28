"""COORDINADOR DE LA JORNADA EN PYTHON (decisión del usuario del 10-nov-2026: vídeo y Shorts dentro del 8 % del consumo
semanal del plan de Claude y, si se puede, de una ventana de 5 h). Sustituye al agente coordinador (/edicion-diaria con
Sonnet, que gastaba millones de tokens por mantener toda la jornada en su contexto): hace las mismas fases, en el mismo
orden y con los mismos ficheros (oficina/CONTRATOS.md), con programas y con Gemini haciendo de cada puesto
(agente_gemini.py, con las instrucciones de su agente). Claude solo entra si Gemini y freellmpool fallan en un puesto.
Cada fase deja una línea en parte_del_dia.md (jornada.sh la manda por Telegram) y, si su fichero ya existe, se salta:
una jornada cortada se retoma donde iba.

Uso: python jornada.py AAAA-MM-DD     (salida 0 = vídeo y Shorts subidos; 1 = fallo crítico, avisado)"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import agente_gemini as AG

RAIZ = Path(__file__).parent
# 22-dic-2026: los mensajes de Claude Code cuando se agota la cuota del plan
SIN_CUOTA = re.compile(r"hit your (weekly|daily|usage)? ?limit|out of usage credits|usage limit reached|rate limit", re.I)
# 16-dic-2026 (el usuario: «que se parezca más a G47, que tiene más calidad»): letreros de los fondos difuminados, como en G47
os.environ.setdefault("EH_VELO", "1")
PY = str(RAIZ / ".venv" / "bin" / "python")
CLAUDE_MIN = 30 * 60                                   # tope de un puesto hecho por Claude (respaldo)


OPUS = "claude-opus-5-6"          # 27-dic-2026 (el usuario: «que Opus 5.6 tome el mando en los vídeos de los dos canales»)


class Jornada:
    def __init__(self, fecha):
        self.f = fecha
        self.dia = RAIZ / "dia" / fecha
        for d in ("dossier", "bloques", "revision", "calidad"):
            (self.dia / d).mkdir(parents=True, exist_ok=True)
        self.parte_f = self.dia / "parte_del_dia.md"

    # ---------------------------------------------------------------- utilidades
    def parte(self, txt):
        with open(self.parte_f, "a", encoding="utf-8") as fh:
            fh.write(f"{time.strftime('%H:%M')} {txt}\n")
        print(f"[{time.strftime('%H:%M')}] {txt}", flush=True)

    def py(self, *args, log=None, timeout=3600, env=None):
        out = open(self.dia / log, "a") if log else subprocess.DEVNULL
        try:
            return subprocess.run([PY, "-u", *map(str, args)], cwd=RAIZ, stdout=out, stderr=subprocess.STDOUT,
                                  timeout=timeout, env=env).returncode
        except subprocess.TimeoutExpired:
            return 124

    def claude(self, puesto, encargo, salida, modelo="sonnet", motivo="Gemini no responde"):
        """Respaldo: el agente de Claude de siempre, solo para este puesto."""
        modelo = OPUS if modelo == "opus" else modelo
        self.parte(f"{puesto}: {motivo}, lo hace Claude")
        guia = " y .claude/agents/guionista.md (oficio del guionista, manda en estilo)" if puesto == "redactor" else ""
        prompt = (f"Eres el agente «{puesto}» de El Hoyformativo: lee y sigue .claude/agents/{puesto}.md{guia}. Fecha {self.f}. "
                  f"{encargo} Escribe {salida}. Responde en una línea.")
        try:
            r = subprocess.run(["claude", "-p", prompt, "--model", modelo, "--permission-mode", "auto"], cwd=RAIZ,
                               capture_output=True, text=True, timeout=CLAUDE_MIN)
            if SIN_CUOTA.search((r.stdout or "") + (r.stderr or "")):
                self.sin_claude = True
                self.parte("CLAUDE SIN CUOTA: el guion no se puede escribir con Opus")
        except subprocess.TimeoutExpired:
            pass
        return Path(RAIZ / salida).exists() if not str(salida).startswith("/") else Path(salida).exists()

    def puesto(self, puesto, encargo, ficheros, salida, formato="json", valida=None):
        """Gemini hace el puesto (2 intentos); si no, Claude. Devuelve True si queda un fichero válido."""
        for _ in range(2):
            r = AG.ejecuta(puesto, self.f, encargo, ficheros, salida, formato)
            if r is not None and (valida is None or valida(r)):
                return True
        return self.claude(puesto, encargo, Path(salida).relative_to(RAIZ))

    def json(self, nombre):
        f = self.dia / nombre
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    # ---------------------------------------------------------------- fases
    def recogida(self):
        if (self.dia / "dossier" / "frases.md").exists():
            return True
        if self.py("recopila.py", log="recogida.log") != 0 or not (self.dia / "noticias.json").exists():
            return False
        self.py("temas_gemini.py", self.f, log="recogida.log")
        if not (self.dia / "temas.json").exists():
            if not self.claude("recopilador", "Agrupa noticias.json por tema.", self.dia.relative_to(RAIZ) / "temas.json"):
                return False
        for s in ("articulos.py", "erratas.py", "contexto.py", "redes.py", "ganchos.py"):
            self.py(s, self.f, log="recogida.log", timeout=1200)
        enc_ok = (self.dia / "encargo.json").exists() and (self.py("encargo.py", self.f, log="recogida.log") == 0
                                                           or bool((self.json("encargo.json") or {}).get("short_tema")))
        temas = self.json("temas.json") or []
        ids = [t["id"] for t in temas[:6]]
        mono = self.monografico()
        if mono:                                         # 20-nov-2026 (el usuario): día monográfico, solo ESE tema
            claves = [c.lower() for c in mono.get("claves", [])]
            suyos = [t["id"] for t in temas if any(c in json.dumps(t, ensure_ascii=False).lower() for c in claves)]
            if suyos:
                ids, enc_ok = suyos[:6], False
                self.parte(f"día monográfico ({mono.get('tema', '')}): {len(ids)} temas del día sobre él")
            else:
                self.parte(f"AVISO: día monográfico pero ningún tema de hoy casa con {claves}: sigue la jornada normal")
        if enc_ok:
            e = self.json("encargo.json") or {}
            claves = e.get("claves") or e.get("persona", "").split()[-1:] or ["@@"]   # 21-nov: o las claves del cruce
            extra = next((t["id"] for t in temas if any(w.lower() in json.dumps(t, ensure_ascii=False).lower()
                                                        for w in claves)), None)
            if extra and extra not in ids:
                ids.append(extra)
        for i in ids + ["frases"]:
            if self.py("investiga.py", self.f, i, log="recogida.log", timeout=900) != 0:
                self.puesto("investigador", f"Tema {i}: escribe su dossier.", [self.dia / "temas.json", self.dia / "redes.md"],
                            self.dia / "dossier" / f"{i}.md", "md")
        try:                                            # 17-dic-2026: cifras oficiales del día (INE, BOE), gratis
            import datos_oficiales
            datos_oficiales.main(self.f)
        except Exception as ex_:
            self.parte(f"datos oficiales sin sacar ({type(ex_).__name__})")
        self.parte(f"recogida y dossieres listos ({len(list((self.dia / 'dossier').glob('*.md')))} temas)")
        return True

    def monografico(self):
        """20-nov-2026 (el usuario: «los vídeos y shorts de hoy tienen que ser exclusivos del cara a cara»): si
        encargo.json trae "monografico", el largo y los Shorts del día tratan SOLO ese tema (ver NORMAS.md §5)."""
        e = self.json("encargo.json") if (self.dia / "encargo.json").exists() else None
        m = (e or {}).get("monografico")
        return m if isinstance(m, dict) and m.get("tema") else None

    def encargo_escaleta(self):
        m = self.monografico()
        if not m:
            # 21-nov-2026: Short pedido por el director con frase comprobada (encargo.py): su noticia entra también en el
            # largo, para que el Short tenga el contexto del guion aprobado.
            e = (self.json("encargo.json") if (self.dia / "encargo.json").exists() else None) or {}
            if e.get("verificada") and e.get("tema") and e.get("cruce"):      # 21-nov: Short de cruce por encargo
                quienes = ", ".join(dict.fromkeys(x["persona"] for x in e["cruce"] if x.get("verificada")))
                return (f" ENCARGO DEL DIRECTOR (dia/{self.f}/encargo.json): hoy hay un Short de cruce de declaraciones "
                        f"sobre «{e['tema']}» ({quienes}; frases comprobadas en encargo.json). Incluye un bloque sobre esa "
                        "noticia en el largo (con su dossier), con la frase, las réplicas y la contrarréplica.")
            if e.get("verificada") and e.get("tema") and e.get("persona"):
                return (f" ENCARGO DEL DIRECTOR (dia/{self.f}/encargo.json): hoy hay un Short dedicado a «{e['tema']}» con "
                        f"la frase comprobada de {e['persona']} «{e['frase']}». Incluye un bloque sobre esa noticia en el "
                        "largo (con su dossier), con las reacciones de las otras partes si las hay.")
            return ""
        return (f" ENCARGO DEL DIRECTOR (dia/{self.f}/encargo.json → monografico, manda sobre la línea editorial habitual): "
                f"HOY EL VÍDEO ES MONOGRÁFICO: TODOS los bloques tratan SOLO de «{m['tema']}»; ningún otro tema del día "
                f"entra. {m.get('instrucciones', '')} Mismo formato del largo (3 bloques, 1:30 aproximadamente) y breves vacío. El campo "
                "\"id\" de cada bloque tiene que ser el nombre de un dossier que exista en dossier/ (varios bloques pueden "
                "compartir dossier). Pulla fuerte a cada protagonista que sale, sin cuota de equilibrio (NORMAS §3, 16-dic-2026).")

    def comunes(self):
        # 19-nov-2026: NORMAS.md (la guía única: tono, paleta de coletillas, reglas del guion) y EJEMPLOS_GANCHOS.md SIEMPRE
        # van con el guionista.
        # 17-dic-2026 (mejora 4): datos_oficiales.md, cifras del INE y BOE del día con su fuente, para las escenas de dato
        return [self.dia / "contexto.md", self.dia / "correcciones.md", self.dia / "ganchos_director.md",
                self.dia / "datos_oficiales.md", RAIZ / "archivo" / "aprendizajes_retencion.md",   # 17-dic: mejora 6
                self.dia / "encargo.json", RAIZ / "archivo" / "palabras_vetadas.json",   # lista negra de palabras para la voz
                RAIZ / "NORMAS.md", RAIZ / "oficina" / "EJEMPLOS_GANCHOS.md",
                RAIZ / "archivo" / "coletillas_evitar.txt"]   # coletillas usadas estos días: NO repetir (variedad)

    def escaleta(self):
        if self.json("escaleta.json"):
            return True
        fs = [self.dia / "temas.json", self.dia / "redes.md"] + sorted((self.dia / "dossier").glob("*.md")) + self.comunes()
        # 10-nov (calidad): elegir las noticias es la decisión que más pesa; la hace Claude Opus (una sola llamada)
        ok = self.claude("jefe-de-edicion", "Haz el consejo de redacción." + self.encargo_escaleta(), (self.dia / "escaleta.json").relative_to(RAIZ),
                         modelo="opus", motivo="consejo de redacción (decisión editorial clave)") and bool(self.json("escaleta.json"))
        if not ok:
            ok = self.puesto("jefe-de-edicion", "Haz el consejo de redacción y escribe escaleta.json." + self.encargo_escaleta(), fs,
                             self.dia / "escaleta.json", valida=lambda r: isinstance(r, dict) and r.get("bloques"))
        if ok:
            e = self.json("escaleta.json")
            self.parte(f"escaleta: {len(e['bloques'])} bloques y {len(e.get('breves', []))} breves")
        return ok

    def _dossier(self, idt):
        f = self.dia / "dossier" / f"{idt}.md"
        return [f] if f.exists() else []

    def redaccion(self):
        e = self.json("escaleta.json")
        piezas = [(f"{b['n']:02d}", f"bloque {b['n']:02d} (id {b['id']}, «{b['titulo']}»)", self._dossier(b["id"]))
                  for b in e["bloques"]]
        if e.get("breves"):
            nb = f"{len(e['bloques']) + 1:02d}"
            piezas.append((nb, f"los breves (van todos en bloques/{nb}.json)",
                           sum((self._dossier(b.get("id", "")) for b in e["breves"]), []) + [self.dia / "temas.json"]))
        # 22-dic-2026 (el usuario aprueba gastar menos Claude y un relato más unido): el guionista escribe el largo
        # ENTERO en UNA llamada (un fichero por pieza), como en Grada 47; los controles van después pieza a pieza y las
        # correcciones, todas en una sola llamada. Si alguna pieza no sale, se escribe sola como antes.
        faltan = [pz for pz in piezas if not (self.dia / "bloques" / f"{pz[0]}.json").exists()]
        if len(faltan) > 1:
            lista = "; ".join(f"{q} → bloques/{nn}.json" for nn, q, _ in faltan)
            self.claude("redactor", f"Escribe el vídeo largo ENTERO de una vez, como UN SOLO RELATO (NORMAS §5, hilo "
                        f"conductor; guía del guionista, «En el vídeo largo»): {lista}. Lee escaleta.json y el dossier de "
                        "cada tema. Un fichero por pieza con el formato de tu bloque (pasos, escenas_dato, golpes, datos, "
                        "fondos, y el PLANO VISUAL: poses y planos frase a frase…); la primera pieza abre con 1-2 frases de opinión que anuncien lo que une las noticias de "
                        "hoy y cada pieza deja el pie a la siguiente. Entre todas, 205-220 palabras con la despedida (22-dic-2026: con 250 salía atropellado). Cada pieza, UNA cita y UNA réplica como mucho, y en cada sección un «tema» de 2-4 palabras (el rótulo fijo de la pieza: «INDULTO AL FISCAL»).",
                        (self.dia / "bloques").relative_to(RAIZ), modelo="opus", motivo="el largo entero, de una vez")
            if all((self.dia / "bloques" / f"{nn}.json").exists() for nn, _, _ in faltan):
                (self.dia / "bloques" / "un_relato").touch()
        for nn, q, dos in piezas:                        # la que no haya salido, sola (como antes)
            if not (self.dia / "bloques" / f"{nn}.json").exists():
                self._redacta(nn, q, dos)
        e = self.json("escaleta.json") or {}
        for intento in range(2):                         # controles pieza a pieza; correcciones, en UNA llamada
            problemas = []
            for nn, q, _ in piezas:
                sal = self.dia / "bloques" / f"{nn}.json"
                r = subprocess.run([PY, "prechequeo.py", self.f, nn], cwd=RAIZ, capture_output=True, text=True)
                pre = "" if (r.stdout.strip().splitlines() or [""])[-1].startswith("OK") else r.stdout[-1500:]
                seg = next((b.get("segundos") for b in e.get("bloques", []) if f"{b['n']:02d}" == nn), None)
                cal = self.calidad_bloque(sal, seg) if sal.exists() else ["no existe"]
                if pre or cal:
                    problemas.append(f"## bloques/{nn}.json\n" + (pre + "\n" + "\n".join("- " + c for c in cal)).strip())
            if not problemas:
                break
            self.claude("redactor", "Corrige SOLO estos problemas en sus bloques (las citas «» letra a letra, sin aplanar "
                        "el tono, y ajusta las marcas «cuando/desde/hasta» si cambias sus palabras):\n\n"
                        + "\n\n".join(problemas)[:6000], (self.dia / "bloques").relative_to(RAIZ), modelo="opus",
                        motivo="correcciones de calidad del largo (una llamada)")
        self.parte(f"redacción: {len(piezas)} piezas escritas y prechequeadas")
        return True

    def _corpus(self):
        if not hasattr(self, "_corp"):
            import unicodedata, re as _re
            txt = " ".join(f.read_text(encoding="utf-8", errors="ignore") for f in
                           [*(self.dia / "dossier").glob("*.md"), *(self.dia / "articulos").glob("*.txt"), self.dia / "redes.md",
                            self.dia / "ganchos_director.md", self.dia / "noticias.json", self.dia / "ganchos.md",
                            self.dia / "encargo.json"] if f.exists())
            self._corp = self._n(txt)
        return self._corp

    @staticmethod
    def _n(t):
        import unicodedata, re as _re
        t = unicodedata.normalize("NFKC", t or "").lower()
        t = _re.sub(r"[«»“”\"'‘’]", " ", t)
        return _re.sub(r"\s+", " ", _re.sub(r"[^\w\s]", " ", t)).strip()

    def calidad_bloque(self, sal, segundos=None):
        """Lo que se puede medir sin criterio: citas literales, gancho al principio, variedad de escenas y duración."""
        import re as _re
        try:
            b = json.loads(sal.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return ["el fichero no es JSON válido"]
        if isinstance(b, list) and len(b) == 1 and isinstance(b[0], dict):   # envuelto en lista: se desenvuelve
            b = b[0]
            sal.write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
        if not isinstance(b, dict):
            return ["el bloque no es un objeto JSON {titulo, tono, fuentes, pasos}"]
        fallos = []
        pasos = b.get("pasos") or []
        txt = json.dumps(pasos, ensure_ascii=False)
        corp = self._corpus()
        NUM = set("cero uno una dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince veinte "
                  "treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento doscientos trescientos mil millón "
                  "millones y".split())
        for c in set(_re.findall(r"«([^«»]{12,400})»", txt)):
            w = [x for x in self._n(c).split() if x not in NUM and not x.isdigit()]   # números: con letras en la voz
            if len(w) < 4 or self._n(c) in corp:
                continue
            ini, fin = " ".join(w[:4]), " ".join(w[-4:])
            if ini not in corp and fin not in corp:     # ni el principio ni el final están literales: inventada
                fallos.append(f"cita no literal en las fuentes: «{c[:90]}»")
        if pasos and "«" not in pasos[0].get("di", "")[:200] and "breve" not in txt[:300]:
            fallos.append("el primer «di» no abre con la frase gancho literal entre «»")
        tipos = [(p.get("ve") or {}).get("tipo") for p in pasos if p.get("ve")]
        minimo = 2 if (segundos or 99) <= 35 else 3        # 17-nov: piezas de 20-30 s (formato «todo breves»), 2 bastan
        if len(set(tipos)) < minimo and "breve" not in tipos:
            fallos.append(f"solo {len(set(tipos))} tipos de escena (mínimo {minimo})")
        try:                                               # 17-nov: coletillas ya usadas estos días o repetidas en la pieza
            import coletillas as COL
            fallos += [f"coletilla: {x}; cámbiala por OTRA de la paleta que no esté en coletillas_evitar.txt"
                       for x in COL.problemas(*(p.get("di", "") for p in pasos), excluir_fecha=self.f)]
        except Exception:
            pass
        try:                                               # 19-nov (usuario: «estás repitiendo partes»): nada dos veces
            import shorts_guion as SG
            reps = SG.repeticiones(" ".join(p.get("di", "") for p in pasos), n=5, cierre=False)
            if reps:
                fallos.append(f"repite partes ({'; '.join(reps[:8])}): cada dato, cita, idea y muletilla UNA sola vez")
        except Exception:
            pass
        if not b.get("breve") and "breve" not in json.dumps(pasos, ensure_ascii=False)[:2000]:
            try:                                           # 19-dic-2026: estándar de oro en cada pieza del largo (NORMAS §6)
                import estandar_oro
                fallos += estandar_oro.faltas(b, " ".join(p.get("di", "") for p in pasos), RAIZ / "Imagenes" / "Fondos")
            except Exception as ex_:
                print(f"(estándar de oro sin comprobar: {type(ex_).__name__})")
        if segundos:
            pal = sum(len(p.get("di", "").split()) for p in pasos)
            if pal < segundos * 2.75 * 0.75:
                fallos.append(f"se queda corto: {pal} palabras para {segundos} s (~{int(segundos * 2.75)}): añade contexto del dossier")
        return fallos

    def _redacta(self, nn, que, dos):
        if True:
            sal = self.dia / "bloques" / f"{nn}.json"
            # 15-nov-2026 (ESENCIA DEL CANAL, petición del usuario): el GUION lo escribe SIEMPRE Opus —es quien tiene el
            # tono ácido/Vikingo, las coletillas y el sarcasmo, y adapta el texto para que la voz lo lea bien—, NUNCA Gemini.
            if not sal.exists():
                self.claude("redactor", f"Escribe {que} en {sal.name} (lee escaleta.json y el dossier del tema).",
                            sal.relative_to(RAIZ), modelo="opus", motivo="el guion siempre lo escribe Opus")
            e = self.json("escaleta.json") or {}
            seg = next((b.get("segundos") for b in e.get("bloques", []) if f"{b['n']:02d}" == nn), None)
            for intento in range(2):                   # lo mecánico y la calidad medible, antes de la mesa
                r = subprocess.run([PY, "prechequeo.py", self.f, nn], cwd=RAIZ, capture_output=True, text=True)
                pre = "" if (r.stdout.strip().splitlines() or [""])[-1].startswith("OK") else r.stdout[-2500:]
                cal = self.calidad_bloque(sal, seg) if sal.exists() else ["no existe"]
                if not pre and not cal:
                    break
                problemas = (pre + "\n" + "\n".join("- " + c for c in cal)).strip()
                self.claude("redactor", f"Corrige {que} en {sal.name}: {problemas}",
                            sal.relative_to(RAIZ), modelo="opus", motivo=f"corrección de calidad del guion (bloque {nn}, Opus)")

    def _citas_literales(self, nombres):
        """Citas «» de los bloques que están LETRA A LETRA en las noticias del día (comprobación del programa)."""
        try:
            import prechequeo as PQ
            base = PQ._fuentes(self.f)
            out = []
            for n in nombres:
                b = self.json(self.dia / "bloques" / f"{n}.json") or {}
                txt = " ".join(p.get("di", "") for p in b.get("pasos", []))
                out += [c for c in re.findall(r"«([^»]{8,})»", txt) if PQ._n(c) in base]
            return list(dict.fromkeys(out))
        except Exception:
            return []

    def mesa(self):
        if (self.dia / "revision" / "mesa_hecha").exists():
            return True
        bloques = sorted((self.dia / "bloques").glob("*.json"))
        e = self.json("escaleta.json")
        dossieres = sorted((self.dia / "dossier").glob("*.md"))
        revs = {"verificador": "verificacion.md", "defensor-neutralidad": "neutralidad.md", "asesor-cumplimiento": "cumplimiento.md"}
        pendientes = [b.stem for b in bloques]
        # 17-dic-2026 (mejora 5 aprobada por el usuario): desmentidos ya publicados por los verificadores (EFE Verifica y,
        # con clave, Google Fact Check) sobre las personas del día, para que la mesa no dé por bueno algo desmentido
        try:
            import verifica_hechos
            verifica_hechos.main(self.f)
        except Exception as ex_:
            self.parte(f"verificaciones publicadas sin buscar ({type(ex_).__name__})")
        verif = [self.dia / "revision" / "verificaciones.md"] if (self.dia / "revision" / "verificaciones.md").exists() else []
        for vuelta in (1, 2):
            from concurrent.futures import ThreadPoolExecutor

            literales = self._citas_literales(pendientes)

            def revisa(item, vuelta=vuelta, pendientes=pendientes):
                puesto, nom = item
                self.puesto(puesto, f"Revisa los bloques {', '.join(pendientes)} (vuelta {vuelta}). Una sección por bloque "
                            f"«## Bloque NN» con APTO o CORREGIR, y cada problema con la frase exacta y el cambio."
                            + (f" Estas citas ya las ha comprobado el programa LETRA A LETRA en las noticias (un trozo "
                               f"exacto de una frase más larga también es literal): NO las marques por literalidad: "
                               f"{' | '.join(literales)[:3000]}" if literales else ""),
                            [self.dia / "bloques" / f"{n}.json" for n in pendientes] + dossieres + verif +
                            [self.dia / "escaleta.json", *self.comunes()],
                            self.dia / "revision" / nom, "md")
            with ThreadPoolExecutor(3) as ex:            # los tres revisores a la vez
                list(ex.map(revisa, revs.items()))
            corregir = []
            for n in pendientes:
                for nom in revs.values():
                    t = (self.dia / "revision" / nom).read_text(encoding="utf-8") if (self.dia / "revision" / nom).exists() else ""
                    sec = t.split(f"Bloque {n}")[1].split("## ")[0] if f"Bloque {n}" in t else ""
                    if "CORREGIR" in sec:
                        corregir.append(n)
                        break
            self.parte(f"mesa vuelta {vuelta}: CORREGIR en {', '.join(corregir) or 'ninguno'}")
            # 19-dic-2026 (auditoría): las correcciones las aplica el guionista (Opus, NORMAS: el guion lo escribe SIEMPRE
            # Opus), los bloques a la vez. Antes las aplicaba Gemini, no las cerraba y el bloque volvía a CORREGIR.
            def aplica(n, revisores=tuple(revs.values())):
                sal = self.dia / "bloques" / f"{n}.json"
                self.claude("redactor", f"Bloque {n}: aplica SOLO las correcciones que piden las revisiones de su sección "
                            f"«Bloque {n}» en dia/{self.f}/revision/ ({', '.join(revisores)}), con su dossier en "
                            f"dia/{self.f}/dossier/; sin aplanar el tono (NORMAS §3) y con las citas «» letra a letra como en "
                            "las noticias (si una cita no se puede dejar literal, quítala y reescribe el puente).",
                            sal.relative_to(RAIZ), modelo="opus", motivo=f"correcciones de la mesa, bloque {n}")
            if corregir and vuelta == 1:                 # 22-dic-2026: todas las correcciones en UNA llamada
                self.claude("redactor", f"Bloques {', '.join(corregir)}: aplica SOLO las correcciones que piden las "
                            f"revisiones de la sección «Bloque NN» de cada uno en dia/{self.f}/revision/ "
                            f"({', '.join(revs.values())}), con sus dossieres en dia/{self.f}/dossier/; sin aplanar el tono "
                            "(NORMAS §3), las citas «» letra a letra como en las noticias (si una no se puede dejar literal, "
                            "quítala y reescribe el puente) y ajusta las marcas «cuando/desde/hasta» si cambias sus palabras.",
                            (self.dia / "bloques").relative_to(RAIZ), modelo="opus", motivo="correcciones de la mesa (una llamada)")
            if not corregir:
                break
            if vuelta == 2:                             # 10-nov (calidad): lo que no se ha cerrado, Claude; 19-dic: a la vez
                def cierra(n):
                    self.claude("verificador", f"Bloque {n}: revísalo contra su dossier y las noticias y, si hay errores, "
                                f"corrígelos tú directamente en bloques/{n}.json (también los de revision/).",
                                (self.dia / "bloques" / f"{n}.json").relative_to(RAIZ),
                                motivo=f"bloque {n} sigue en CORREGIR tras dos vueltas")
                self.claude("verificador", f"Bloques {', '.join(corregir)}: revísalos contra sus dossieres y las "
                            f"noticias y, si hay errores, corrígelos tú directamente en bloques/NN.json (también los de "
                            f"revision/).", (self.dia / "bloques").relative_to(RAIZ),
                            motivo="bloques en CORREGIR tras dos vueltas (una llamada)")
            pendientes = corregir
        (self.dia / "revision" / "mesa_hecha").touch()
        return True

    DESPEDIDA = ("Esto ha sido todo por hoy. Si te ha servido, suscríbete y activa la campanita para no perderte el "
                 "resumen de mañana. Gracias por vernos. Mañana, más.")

    def normaliza(self, E):
        """El formato exacto de CONTRATOS.md, que el montaje necesita (Gemini a veces cambia la forma del sumario o
        se deja tono y fuentes): sumario como sección con un paso «sumario», tono y fuentes en cada sección y la
        despedida como último paso."""
        e = self.json("escaleta.json") or {}
        tonos = {b.get("titulo"): b.get("tono", "normal") for b in e.get("bloques", [])}
        fuentes = {}
        for f in (self.dia / "bloques").glob("*.json"):
            try:
                b = json.loads(f.read_text(encoding="utf-8"))
                if isinstance(b, list):                    # 17-nov: Claude a veces envuelve el bloque en una lista
                    b = b[0] if b and isinstance(b[0], dict) else {}
                fuentes[b.get("titulo")] = b.get("fuentes", [])
            except ValueError:
                pass
        secs = []
        for k, s in enumerate(E.get("secciones", [])):
            if not s.get("pasos") and (s.get("items") or s.get("texto")):          # sumario con otra forma
                s = {"titulo": "Lo más importante del día", "pasos": [{"di": s.get("texto") or s.get("di", ""),
                     "ve": {"tipo": "sumario", "items": s.get("items", [])}}]}
            if not s.get("pasos"):
                continue
            s = {"titulo": s.get("titulo") or "Lo más importante del día", "tono": s.get("tono") or tonos.get(s.get("titulo"), "normal"),
                 "fuentes": s.get("fuentes") or fuentes.get(s.get("titulo"), []), "pasos": s["pasos"]}
            s["pasos"] = [p for p in s["pasos"] if isinstance(p, dict) and p.get("di")]
            secs.append(s)
        if secs and (secs[0]["pasos"][0].get("ve") or {}).get("tipo") == "sumario":
            for it in secs[0]["pasos"][0]["ve"].get("items", []):
                it.setdefault("texto", it.get("titular", ""))
                it.setdefault("titular", it.get("texto", ""))
        ult = secs[-1]["pasos"] if secs else []
        if not any((p.get("ve") or {}).get("tipo") == "despedida" for p in ult):
            ult.append({"di": self.DESPEDIDA, "ve": {"tipo": "despedida"}})
        # 22-dic-2026 (largo de 1:30, 3 piezas, NORMAS §5): sin sección de «Breves» (Gemini la seguía añadiendo)
        secs = [s for s in secs if self._n(s.get("titulo", "")).strip() not in ("breves", "en breve", "otras noticias")]
        # 22-dic-2026 (fallo real: el largo del 22 salió sin escenas ni golpes porque se quedaron en bloques/ y la voz se
        # reescribió después): lo del guionista va DENTRO de su sección, así el hilo y el control de voz lo ajustan
        tit = lambda x: self._n(re.sub(r"^\s*\d+\s*/\s*", "", x or "")).strip()   # noqa: E731
        for f_b in sorted((self.dia / "bloques").glob("*.json")) if (self.dia / "bloques").exists() else []:
            try:
                b_ = json.loads(f_b.read_text(encoding="utf-8"))
            except (ValueError, OSError):
                continue
            for b in (b_ if isinstance(b_, list) else [b_]):
                s_ = next((x for x in secs if isinstance(b, dict) and tit(x.get("titulo")) == tit(b.get("titulo"))), None)
                for k in ("escenas_dato", "golpes", "datos", "fondos_tramos", "fondos_citas", "fondos_quien", "nombres_cortos", "poses", "planos"):
                    if s_ is not None and not s_.get(k) and b.get(k):
                        s_[k] = b[k]
        E["secciones"] = secs
        E.setdefault("fecha", e.get("fecha", self.f))
        E.setdefault("titulo_video", e.get("titulo_video", ""))
        return E

    @staticmethod
    def _citas(E):
        return {c.strip() for s in E.get("secciones", []) for p in s.get("pasos", [])
                for c in re.findall(r"«([^»]+)»", p.get("di", ""))}

    def hilo(self, E):
        """19-dic-2026 (el usuario: «los largos no tienen un hilo conductor entre noticias y citas, es como todo muy mecánico…
        tiene que ser más sencillo»; NORMAS §5): las piezas se escriben en paralelo, así que el guionista relee el largo ENTERO
        y reescribe SOLO la narración para que sea un relato con hilo. Si toca una cita «» o rompe el JSON, se deshace."""
        ruta = self.dia / "episodio.json"
        antes = ruta.read_text(encoding="utf-8")
        citas = self._citas(E)
        try:
            self.claude("redactor", "Paso «hilo» del vídeo largo (NORMAS §5, «HILO CONDUCTOR Y SENCILLEZ EN EL LARGO»): relee "
                        f"{ruta.relative_to(RAIZ)} ENTERO como un solo relato y reescribe SOLO el texto «di» de los pasos de las "
                        "piezas para que tenga hilo y se entienda a la primera: abre la primera pieza con 1-2 frases de opinión "
                        "irónica del presentador que anuncien lo que une las noticias de hoy (no con una cita); en cada pieza, "
                        "quién es (nombre y cargo) y qué pasó en una frase sencilla ANTES de su cita, luego la cita, la réplica y "
                        "un remate que deje el pie a la siguiente; enlaza por el personaje, la consecuencia o el contraste, nunca "
                        "con «En el PP:» o similares ni fórmulas de plantilla, y no empieces todas las frases por «Y»; una cifra "
                        "como mucho por pieza, sin siglas sin explicar ni nombres de pila sueltos. NO cambies ni una letra de las "
                        "citas entre «», ni los hechos, ni los demás campos (ve, escenas_dato, golpes, fondos…), ni el sumario ni "
                        "la despedida; si un «cuando» de golpes o un «desde» de escenas/fondos deja de estar en la voz, ajústalo a "
                        "las palabras nuevas. La misma duración (±15 palabras), tono Vikingo y la última frase sin punto final.",
                        ruta.relative_to(RAIZ), modelo="opus", motivo="hilo conductor del largo")
            N = self.normaliza(self.json("episodio.json"))
            perdidas = citas - self._citas(N)
            nuevas = self._citas(N) - citas
            if not isinstance(N, dict) or len(N.get("secciones", [])) != len(E.get("secciones", [])) or perdidas or nuevas:
                self.parte(f"hilo: deshecho (citas cambiadas: {', '.join(list(perdidas | nuevas)[:3])[:200]})")
                ruta.write_text(antes, encoding="utf-8")
                return E
            ruta.write_text(json.dumps(N, ensure_ascii=False, indent=1), encoding="utf-8")
            self.parte("hilo: el largo reescrito como un solo relato")
            return N
        except Exception as ex:
            ruta.write_text(antes, encoding="utf-8")
            self.parte(f"aviso: paso «hilo» no aplicado ({type(ex).__name__})")
            return E

    def cierre(self):
        if self.json("episodio.json"):
            return True
        ok = self.puesto("editor-de-cierre", "Monta episodio.json.", [self.dia / "escaleta.json",
                         *sorted((self.dia / "bloques").glob("*.json")), *self.comunes()], self.dia / "episodio.json",
                         valida=lambda r: isinstance(r, dict) and len(r.get("secciones", [])) >= 3)
        if ok:
            E = self.normaliza(self.json("episodio.json"))
            pal = sum(len(p["di"].split()) for s in E["secciones"] if not any((p.get("ve") or {}).get("tipo") == "sumario" for p in s.get("pasos", [])) for p in s["pasos"])
            # 22-dic-2026 (largo de 1:30, sin atropellarse): 205-220 palabras con la despedida (2,7 palabras/s con pausas y relevos)
            if not 190 <= pal <= 230:
                largo_ = pal > 230
                self.parte(f"episodio de {pal} palabras (~{pal / 2.6 / 60:.1f} min): se {'recorta' if largo_ else 'amplía'} a 1:30")
                self.puesto("editor-de-cierre", f"El episodio tiene {pal} palabras (~{pal / 2.6 / 60:.1f} min) y debe durar 1:30 "
                            "aproximadamente (205-220 palabras con la despedida, 22-dic-2026): "
                            + ("recorta contexto y datos secundarios de las piezas, sin tocar las citas ni las réplicas; si sigue "
                               "largo, quita la pieza menos impactante (nunca la primera)." if largo_ else
                               "amplía un poco las piezas con datos de sus dossieres, sin inventar nada y sin tocar las citas.")
                            + " Devuelve el episodio.json completo.",
                            [self.dia / "episodio.json", *sorted((self.dia / "dossier").glob("*.md")), *self.comunes()],
                            self.dia / "episodio.json", valida=lambda r: isinstance(r, dict) and len(r.get("secciones", [])) >= 3)
                E = self.normaliza(self.json("episodio.json"))
            (self.dia / "episodio.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
            if not (self.dia / "bloques" / "un_relato").exists():   # 22-dic-2026: escrito de una vez, ya tiene hilo
                E = self.hilo(E)
            # 17-nov-2026 (usuario: «se mascaba el pescao» salió dos veces en el largo): las piezas se escriben en paralelo,
            # así que el episodio ENTERO se revisa aquí: cada coletilla, una sola vez y no usada en los últimos días.
            try:
                import coletillas as COL
                for _ in range(2):
                    av = COL.problemas(*(p.get("di", "") for s in E["secciones"] for p in s["pasos"]), excluir_fecha=self.f)
                    if not av:
                        break
                    self.parte(f"coletillas repetidas en el episodio: {'; '.join(av)}")
                    self.claude("redactor", "En episodio.json cambia SOLO estas coletillas por otras distintas de la paleta de "
                                "NORMAS.md (§4) que no estén en archivo/coletillas_evitar.txt ni en el resto del "
                                f"episodio (cada coletilla, una sola vez en todo el vídeo); no toques nada más: {'; '.join(av)}",
                                (self.dia / "episodio.json").relative_to(RAIZ), modelo="opus",
                                motivo="coletillas repetidas en el episodio")
                    E = self.normaliza(self.json("episodio.json"))
                    (self.dia / "episodio.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
            except Exception as ex:
                self.parte(f"aviso: control de coletillas no aplicado ({type(ex).__name__})")
            # 19-nov-2026 (usuario: «estás repitiendo partes», «aplícalo en todo»): el episodio ENTERO, sin repetir lo mismo
            # entre piezas (misma cita o mismo trozo de 5+ palabras); el sumario no se narra y no cuenta.
            try:
                import shorts_guion as SG
                for _ in range(2):
                    narr = " ".join(p.get("di", "") for s in E["secciones"]
                                    if not any((p.get("ve") or {}).get("tipo") == "sumario" for p in s.get("pasos", []))
                                    for p in s["pasos"])
                    reps = SG.repeticiones(narr, n=5, muletillas=False, cierre=False)
                    if not reps:
                        break
                    self.parte(f"repeticiones en el episodio: {'; '.join(reps[:6])}")
                    self.claude("redactor", "En episodio.json hay partes que se dicen DOS veces (entre piezas o dentro de "
                                f"una): {'; '.join(reps)}. Reescribe SOLO lo necesario para que cada dato, cita e idea salga "
                                "una sola vez en todo el vídeo, con el mismo tono Vikingo, las citas literales «» intactas y "
                                "la misma duración aproximada; no toques nada más.",
                                (self.dia / "episodio.json").relative_to(RAIZ), modelo="opus",
                                motivo="repeticiones en el episodio")
                    E = self.normaliza(self.json("episodio.json"))
                    (self.dia / "episodio.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), encoding="utf-8")
            except Exception as ex:
                self.parte(f"aviso: control de repeticiones no aplicado ({type(ex).__name__})")
            pal = sum(len(p["di"].split()) for s in E["secciones"] if not any((p.get("ve") or {}).get("tipo") == "sumario" for p in s.get("pasos", [])) for p in s["pasos"])
            self.parte(f"cierre: episodio.json listo ({len(E['secciones'])} secciones, ~{pal / 2.75 / 60:.1f} min)")
            try:                                           # registra las coletillas del largo y refresca el «a evitar» para los Shorts
                import coletillas as COL
                COL.registra(self.f, *(p.get("di", "") for s in E["secciones"] for p in s["pasos"]))
                COL.escribe_evitar(RAIZ / "archivo" / "coletillas_evitar.txt")
            except Exception:
                pass
        return ok

    def grafica(self):
        if (self.dia / "vinetas" / "hoja.png").exists() or (self.dia / "grafica_hecha").exists():
            return True
        # 20-nov-2026 (el usuario): formato «presentador» SIEMPRE (NORMAS.md §6). Ya no se buscan fotos ni se generan viñetas
        # con FLUX: el montaje usa solo Imagenes/ (fondos, presentador y políticos). La fase solo avisa de quién no tiene imagen.
        if True:
            import presentador as PR
            G = self.json("episodio.json")
            _, _, pols = PR.catalogo()
            quienes = {it.get("nombre") or it.get("persona") for s in G["secciones"] for p in s["pasos"]
                       for it in ((p.get("ve") or {}).get("items") or []) if isinstance(it, dict) and it.get("cita")}
            sin = sorted(q for q in quienes if q and not PR.figura_de(q, pols, {}))
            (self.dia / "grafica_hecha").touch()
            self.parte("gráfica: formato presentador" + (f"; sin imagen en Imagenes/Políticos: {', '.join(sin)}" if sin else ""))
            return True
        import corto as C
        import fotos
        G = self.json("episodio.json")
        nombres = {n for s in G["secciones"] for p in s["pasos"] if p.get("ve") for n in C.personas_de(p["ve"])}
        nombres |= {it["persona"] for p in G["secciones"][0]["pasos"] if (p.get("ve") or {}).get("tipo") == "sumario"
                    for it in p["ve"]["items"] if it.get("persona")}
        cred = self.json("creditos.json") or {}
        tienen = {c.get("persona") for c in cred.values()}
        for n in sorted(nombres - tienen):
            try:
                fotos.mejores(self.f, n, "hablando con energía", 3)
            except Exception as ex:
                print(f"  fotos de {n}: {type(ex).__name__}")
        self.py("ia_vinetas.py", "preparar", self.f, log="grafica.log", timeout=2400)
        self.py("revisa_vinetas.py", self.f, log="grafica.log", timeout=2400)
        (self.dia / "grafica_hecha").touch()
        self.parte(f"gráfica: retratos de {len(nombres)} personas y viñetas revisadas")
        return True

    def montaje(self):
        if (self.dia / "episodio.mp4").exists():
            return True
        # 15-nov-2026 (petición del usuario): estilo vigente = escenas de ambiente + Polaroid (render_ambiente),
        # ya no el tablero antiguo (largo.py).
        # 21-nov-2026 (el usuario): control de calidad de VOZ Y GUION también en el largo (voz_calidad, local y gratis).
        # Lo que no suena natural vuelve a Opus (palabra, pausa o partir la frase); las citas no se tocan.
        self.control_voz_largo()
        if self.py("prevuelo_voz.py", self.f, "largo", log="calidad.log", timeout=3600) != 0 and \
                (self.dia / "calidad" / "prevuelo_voz.md").exists():
            self.parte("control de voz del largo: tras corregir aún hay cosas a revisar (calidad/prevuelo_voz.md)")
        # 20-nov-2026 (el usuario): formato «presentador» SIEMPRE (presentador.py; NORMAS.md §6).
        if Jornada.presentador_largo(self) != 0:
            return False
        # presentador.py no deja escenas.json: las hojas de contacto para el control visual (Gemini) las saca hojas.py
        # muestreando el mp4.
        self.py("hojas.py", self.f, log="calidad.log")
        self.parte("montaje hecho y fotogramas de control sacados")
        return self.control_visual()

    def presentador_largo(self, env=None):
        """22-dic-2026 (el usuario: «alguien debería supervisar las escenas durante el montaje»): presentador.py hace un
        ENSAYO (fotogramas clave revisados) antes del render; si sale con 3, el montador corrige episodio.json con ese
        informe y se repite; a la segunda, se monta igual y se avisa. Común a los dos canales."""
        import os as _os
        base = dict(env or _os.environ)
        for intento in range(3):
            e_ = dict(base, EH_ENSAYO_SEGUIR="1") if intento == 2 else base
            rc = self.py("presentador.py", self.f, "largo", log="render.log", timeout=7200, env=e_)
            if rc != 3:
                return rc
            inf = self.dia / "ensayo_largo.json"
            self.parte(f"ensayo del montaje: hay fallos ({inf.name}); los corrige el montador antes del render")
            if intento < 2:
                self.claude("montador", f"El ENSAYO del montaje del largo ha visto fallos en {inf.relative_to(RAIZ)} (hoja "
                            f"de fotogramas en dia/{self.f}/ensayo_largo.jpg). Corrígelos en dia/{self.f}/episodio.json "
                            "tocando SOLO lo visual (escenas_dato, datos, golpes, fondos_*, poses, planos: moverlos, "
                            "acortarlos o quitarlos), nunca el texto «di» ni las citas.",
                            (self.dia / "episodio.json").relative_to(RAIZ), motivo="ensayo del montaje con fallos")
        return rc

    def recorta_largo(self, maximo=230):
        """22-dic-2026 (el usuario: «1:30 de verdad»; el largo del 22 duró 1:41): si la narración pasa de `maximo`
        palabras (sin el sumario), Opus la recorta a 205-220 sin tocar citas ni hechos; si rompe una cita, se deshace."""
        ep = self.dia / "episodio.json"
        try:
            G = json.loads(ep.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return
        secs = [s_ for s_ in G.get("secciones", []) if not any((p.get("ve") or {}).get("tipo") == "sumario"
                                                               for p in s_.get("pasos", []))]
        n = sum(len(p.get("di", "").split()) for s_ in secs for p in s_.get("pasos", []))
        if n <= maximo:
            return
        antes, citas = ep.read_text(encoding="utf-8"), Jornada._citas(G)
        self.claude("redactor", f"El vídeo largo ({ep.relative_to(RAIZ)}) tiene {n} palabras y tiene que durar 1:30: "
                    "recórtalo a 205-220 palabras (con la despedida) quitando lo que menos aporta (una frase de relleno, "
                    "un dato repetido, un enlace largo), nunca la pulla ni el remate de cada pieza. Las citas «» letra a "
                    "letra, los hechos igual, y si quitas o cambias las palabras de un «cuando», «desde» o «hasta» de "
                    "golpes, datos, escenas_dato o fondos_tramos, ajusta esa marca. No cambies nada más.",
                    ep.relative_to(RAIZ), modelo="opus", motivo="recortar el largo a 1:30")
        try:
            G2 = json.loads(ep.read_text(encoding="utf-8"))
            n2 = sum(len(p.get("di", "").split()) for s_ in G2.get("secciones", []) for p in s_.get("pasos", [])
                     if (p.get("ve") or {}).get("tipo") != "sumario")
            if citas - Jornada._citas(G2):
                raise ValueError("citas cambiadas")
            self.parte(f"largo recortado a 1:30: {n} → {n2} palabras")
        except (OSError, ValueError) as ex:
            ep.write_text(antes, encoding="utf-8")
            self.parte(f"recorte del largo deshecho ({ex}); se queda con {n} palabras")

    def control_voz_largo(self):
        Jornada.recorta_largo(self)                        # 22-dic-2026: primero, 1:30 (también desde Grada 47)
        import re as _re
        ep = self.dia / "episodio.json"
        try:
            import prechequeo as PQ
            import prevuelo_voz as PV
            G = json.loads(ep.read_text(encoding="utf-8"))
            lista = []
            import voz as _voz
            secs = G.get("secciones", [])
            if _voz.motor() == "gemini":                    # 13-dic-2026: todo el largo en una petición (cuota), con el
                import coletillas as _COL                   # MISMO texto que montará presentador.largo (sin el sumario
                secs_m = [s_ for s_ in secs if not any((p.get("ve") or {}).get("tipo") == "sumario"   # y sin «¡!»):
                                                      for p in s_.get("pasos", []))]                   # misma toma
                secs = [{"titulo": "largo", "pasos": [{"di": " ".join(_COL.sin_exclamaciones(
                    " ".join(p.get("di", "") for p in s_.get("pasos", [])).strip()) for s_ in secs_m)}]}]
            for s_ in secs:
                txt = " ".join(p.get("di", "") for p in s_.get("pasos", []))
                if txt.strip():
                    v = PV.revisa_aparte(txt)
                    lista += [f"[sección «{s_.get('titulo', '')[:30]}»] [{p.get('tipo', 'oído')}] «{p['texto'][:90]}»: "
                              f"{p.get('detalle', '')} → {p.get('alternativa', '')}" for p in v["problemas"]]
            if not lista:
                self.parte("control de voz del largo: suena natural")
                return
            self.parte(f"control de voz del largo: {len(lista)} cosas que no suenan naturales, vuelven a Opus")
            antes = ep.read_text(encoding="utf-8")
            citas = lambda t: sorted(PQ._n(c) for c in _re.findall(r"«([^»]+)»", " ".join(
                p.get("di", "") for s_ in json.loads(t).get("secciones", []) for p in s_.get("pasos", []))))
            self.claude("redactor", f"Control de calidad de VOZ Y GUION del vídeo largo (dia/{self.f}/episodio.json): la "
                        f"locución no suena natural en: {'; '.join(lista)}. Arregla CADA punto en el texto \"di\" de su "
                        "paso: cambia la palabra que la voz no dice bien por otra natural, o pon la pausa (coma, dos puntos "
                        "o punto y seguido) donde se indica, o parte la frase en dos. Las citas «» se quedan letra a letra. "
                        "Si cambias palabras que son el «cuando», «desde» o «hasta» de golpes, datos, escenas_dato o "
                        "fondos_tramos de esa sección, pon en esa marca las palabras nuevas (22-dic-2026: si no, la escena "
                        "no sale). No cambies nada más del fichero.", ep.relative_to(RAIZ), modelo="opus",
                        motivo="control de calidad de voz del largo")
            try:
                ok = citas(ep.read_text(encoding="utf-8")) == citas(antes)
            except ValueError:
                ok = False
            if not ok:
                ep.write_text(antes, encoding="utf-8")
                self.parte("control de voz del largo: Opus tocó una cita o rompió el fichero; se queda el guion anterior")
        except Exception as ex:
            ep_ok = ep.exists()
            self.parte(f"control de voz del largo sin hacer ({type(ex).__name__}{'' if ep_ok else ', sin episodio.json'})")

    def control_visual(self):
        """10-nov (calidad): Gemini mira las hojas de contacto como el agente de control de calidad; si ve problemas,
        entran el control de calidad y el montador de Claude, como antes (máximo una vuelta)."""
        import gem
        from PIL import Image
        hojas = sorted((self.dia / "calidad").glob("hoja_*.png"))
        if not hojas:
            return True
        partes = [{"text": "Eres el control de calidad visual de un informativo de YouTube. Mira estas hojas de contacto (un "
                   "fotograma por escena) y busca SOLO problemas graves: texto cortado o que se sale, piezas que se tapan, "
                   "escenas vacías o negras, un personaje o el presentador con la cabeza cortada por el borde de arriba o pisando el "
                   "rótulo superior (o cortado por un lateral más allá del brazo), letras inventadas en las ilustraciones, una foto que claramente no corresponde al "
                   "nombre que la acompaña (p. ej., una multitud o un objeto en un retrato), subtítulos ilegibles. Responde JSON: "
                   "{\"veredicto\": \"APTO\"|\"CORREGIR\", \"problemas\": [\"hoja N: ...\"]}. Los recuadros GRISES con «FIN» "
                   "son relleno de la hoja, no escenas: no cuentan."}]
        for h in hojas:
            partes += [{"text": h.name}, gem.imagen(Image.open(h), 1600)]
        r = gem.pide(partes, como_json=True) or {}
        prob = r.get("problemas") or []
        (self.dia / "calidad" / "informe_gemini.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        if r.get("veredicto") != "CORREGIR":
            self.parte("control visual (Gemini): APTO")
            return True
        self.parte(f"control visual (Gemini): CORREGIR ({len(prob)} problemas): entran control de calidad y montador de Claude")
        self.claude("control-calidad", "Revisa el vídeo. Gemini ha visto: " + "; ".join(prob)[:1500],
                    (self.dia / "calidad" / "informe.md").relative_to(RAIZ), motivo="el control visual detecta problemas")
        inf = (self.dia / "calidad" / "informe.md")
        if inf.exists() and "CORREGIR" in inf.read_text(encoding="utf-8"):
            (self.dia / "episodio.mp4").unlink(missing_ok=True)
            # 22-nov-2026: SIEMPRE presentador.py (aquí quedaba render_ambiente.py, descartado desde el 20-nov)
            self.claude("montador", "Arregla lo de calidad/informe.md y vuelve a montar con presentador.py (formato "
                        "presentador, NORMAS.md §6; nunca render_ambiente.py).",
                        (self.dia / "episodio.mp4").relative_to(RAIZ), motivo="hay que corregir el montaje")
            if not (self.dia / "episodio.mp4").exists() and self.py("presentador.py", self.f, "largo", log="render.log", timeout=7200) != 0:
                return False
        return True

    def miniatura(self):
        if (self.dia / "miniatura.png").exists():
            return True
        # 23-nov-2026 (el usuario elige la «A»): miniatura moderna «duelo» (o «protagonista» si no hay rival con imagen);
        # la antigua, solo si la nueva no puede (sin persona con imagen)
        # 27-nov-2026 (el usuario: «la calidad de las miniaturas tiene que subir mucho»): 4 diseños y juez (miniatura_pro);
        # la «moderna» de antes, solo si la nueva no puede
        rc = self.py("miniatura_pro.py", self.f, log="miniatura.log", timeout=900)
        if rc != 0 or not (self.dia / "miniatura.png").exists():
            rc = self.py("miniatura_moderna.py", "auto", self.f, log="miniatura.log", timeout=600)
        if rc != 0 or not (self.dia / "miniatura.png").exists():
            rc = self.py("miniatura_auto.py", self.f, log="miniatura.log", timeout=1800)
        if rc != 0 or not (self.dia / "miniatura.png").exists():   # 10-nov (calidad): por debajo de 7, el diseñador
            (self.dia / "miniatura.png").unlink(missing_ok=True)
            self.claude("disenador-grafico", "Haz la miniatura del episodio (las versiones automáticas no llegaron a 7).",
                        self.dia.relative_to(RAIZ) / "miniatura.png", motivo="la miniatura automática no llega al 7")
        self.parte("miniatura lista")
        return True

    def publicacion(self):
        # 15-nov-2026: render_ambiente no escribe episodio_descripcion.txt (lo hacía el motor antiguo) y plataforma.py lo
        # necesita: lo genera descripcion.py desde episodio.json + creditos.json (capítulos, fuentes, aviso de IA, créditos).
        self.py("descripcion.py", self.f, log="publicacion.log")
        if not (self.dia / "publicacion.md").exists() and self.py("plataforma.py", self.f, log="publicacion.log") != 0:
            self.claude("editor-plataforma", "Prepara publicacion.md.", self.dia.relative_to(RAIZ) / "publicacion.md")
        # 22-dic-2026 (el usuario: «tienes que enviarlos siempre por Telegram primero»): NADA se sube solo. El largo y los
        # Shorts van por Telegram (notifica.pide_ok, marca revision.json) y se suben con subir.py cuando el usuario da el OK.
        if not (self.dia / "youtube.json").exists() and not (self.dia / "revision.json").exists():
            self.py("control_calidad.py", self.f, "--ligero")
            import notifica
            try:
                notifica.pide_ok(self.f, "largo")
                if any((self.dia / "shorts").glob("short_*.mp4")):
                    notifica.pide_ok(self.f, "shorts")
            except Exception as ex:
                self.parte(f"NO SE PUDO MANDAR EL VÍDEO POR TELEGRAM ({type(ex).__name__})")
                return False
            self.parte("largo y Shorts enviados por Telegram; se suben cuando el usuario dé el OK")
        return True

    def sube_shorts(self):
        """27-nov-2026 (el usuario: «primero se sube el vídeo largo y después los Shorts, con el enlace al largo»): con el
        largo ya en YouTube, los Shorts renderizados que falten se suben programados después de él, con su enlace."""
        carpeta = self.dia / "shorts"
        if not (self.dia / "youtube.json").exists() or (carpeta / "youtube.json").exists():
            return
        if not any(carpeta.glob("short_*.mp4")):
            return
        if self.py("subir.py", self.f, "shorts", log="shorts.log", timeout=3600) != 0:
            self.parte("NO SE PUDIERON SUBIR LOS SHORTS A YOUTUBE")
            self.py("notifica.py", self.f, "--error", "no se pudieron subir los Shorts a YouTube (mira shorts.log)")
        else:
            self.parte("Shorts subidos a YouTube, programados después del largo y con su enlace (aviso por Telegram)")

    def shorts(self):
        # 16-nov-2026 (petición del usuario): los Shorts se hacen y suben ANTES que el vídeo largo. Solo dependen del
        # cierre (episodio.json), no del largo. La cuota de FLUX es fresca a las 10:30; si se agota, la biblioteca cubre.
        carpeta = self.dia / "shorts"
        import json as _json
        import time
        enc = self.dia / "encargo.json"
        # 23-dic-2026 (fallo real: la jornada se reanudó tras caerse el montaje, repitió esta fase y shorts_guion.py BORRÓ
        # el Short ya montado; a Telegram llegaron 0 Shorts): si ya hay un Short montado de un intento anterior, no se rehace.
        if any(carpeta.glob("short_*.mp4")):
            return True
        if (carpeta / "youtube.json").exists() or (carpeta / "revision.json").exists():
            # 22-nov-2026: si lo único hecho es el Short del encargo (shorts_hechos), la jornada hace los demás
            try:
                hechos_ = {f"short_{k}" for k in (_json.loads(enc.read_text(encoding="utf-8")).get("shorts_hechos") or [])}
                subidos = {x.get("short") for x in _json.loads((carpeta / "youtube.json").read_text(encoding="utf-8"))} \
                    if (carpeta / "youtube.json").exists() else set()
            except (ValueError, TypeError, OSError, AttributeError):
                hechos_, subidos = set(), {None}
            if not hechos_ or (carpeta / "revision.json").exists() or not subidos <= hechos_:
                return True
        try:
            num = int(_json.loads(enc.read_text(encoding="utf-8")).get("num_shorts", 1)) if enc.exists() else 1   # 2-dic-2026: 1 Short y 1 largo al día
        except (ValueError, TypeError, OSError):
            num = 1
        # 1) SELECCIÓN de frases + borrador: shorts_guion.py (Gemini; la selección sí puede ser de Gemini).
        for intento in range(2):
            r = subprocess.run([PY, "-u", "shorts_guion.py", self.f, str(num)], cwd=RAIZ)
            if r.returncode != 2:
                break
            if intento == 0:
                time.sleep(180)
        jsons = sorted(carpeta.glob("short_*.json"), key=lambda x: int(x.stem.split("_")[1])) if carpeta.exists() else []
        try:                                               # 22-nov: los Shorts del encargo ya montados no se retocan
            hechos = {int(k) for k in (_json.loads(enc.read_text(encoding="utf-8")).get("shorts_hechos") or [])} if enc.exists() else set()
        except (ValueError, TypeError, OSError):
            hechos = set()
        jsons = [j for j in jsons if int(j.stem.split("_")[1]) not in hechos]
        if not jsons:
            self.parte("hoy sin Shorts (sin frases válidas o Gemini no responde)")
            return True
        # 2) ESENCIA DEL CANAL: el GUION de cada Short lo escribe SIEMPRE Opus (tono ácido/Vikingo, coletillas, adaptado a
        # la voz), SOLO su propio tema (prohibido el bleed). Opus reescribe «voz» y «ambiente» de cada short_N.json.
        borrador = {j: _json.loads(j.read_text(encoding="utf-8")).get("voz", "") for j in jsons}   # comprobado literal
        import ganchos_short as GS                         # 17-dic-2026: tres ganchos por Short
        for j in jsons:
            mf = (_json.loads(j.read_text(encoding="utf-8")) or {}).get("mejores_frases")
            extra = (" Es un Short de LAS MEJORES FRASES de una sola persona (campo \"frases\"): salen TODAS sus frases "
                     "literales «», en ese orden, cada una con su contexto breve, sin declarar ganador ni valorar quién "
                     "estuvo mejor (NORMAS.md §3).") if mf else ""
            self.claude("redactor", extra.strip() + f" Reescribe SOLO los campos \"ganchos\", \"gancho_elegido\", \"voz\", \"ambiente\", \"quien_citas\", \"golpes\", \"escenas_dato\", \"fondos_tramos\", \"fondo_presentador\", \"portada\", \"portada_estilo\", \"portada_quien\", \"portada_rotulo\", \"portada_fuente\", \"protagonista\", \"nota\" y \"fuentes\" de {j.name} (un Short vertical de "
                        "25-40 s). ESTILO Y OFICIO (19-dic-2026, un solo guionista para los dos canales): sigue .claude/agents/guionista.md (concepto con pulla, arranque con OPINIÓN del presentador y no con una cita, cada cita presentada y explicada, ironía incisiva, remate sin punto final y la autocrítica antes de entregar). Usa SOLO el tema de ESTE Short (prohibido colar material de otros Shorts o bloques); cada cita literal con quién la dice JUSTO antes (formato presentador); nada se dice dos veces; 45 s como mucho (unas 105 palabras). " + GS.REGLA + " En «ambiente», SOLO sitios relacionados con la política (Senado, Congreso, "
                        "Moncloa, palacios de congresos, sedes de partidos, parlamentos, ayuntamientos, ministerios, salas de "
                        "prensa) o paisajes urbanos sobrios; nunca playas, puertos, terrazas ni calles turísticas. No toques "
                        "las citas «» ni los demás campos. En \"quien_citas\" (28-nov-2026: sin él, el político no sale en "
                        "pantalla y la cita la lee el presentador) pon {\"cita tal cual va entre «» en voz\": \"Nombre "
                        "Apellido de quien la dijo\"} para CADA cita «» de voz, comprobando en el material quién la "
                        "dijo; si no consta quién, esa cita fuera. En \"golpes\" (16-dic-2026, estilo Grada 47: salen en grande "
                        "en pantalla con un golpe de bombo) pon 2-4 golpes REPARTIDOS por todo el Short (las pullas y las palabras clave; norma común con Grada 47, estándar visual del 27-dic-2026; "
                        "nunca dentro de una cita «» ni de una escena de dato), en el orden en que se dicen, así: [{\"cuando\": \"reclutas\", \"texto\": \"RECLUTAS\"}, {\"cuando\": \"primos\", "
                        "\"texto\": \"PRIMOS\"}] («cuando» = la palabra tal cual se dice en voz, sin puntuación; «texto» = "
                        "1-3 palabras en mayúsculas, irónicas, sin insultos ni delitos sin sentencia). En \"escenas_dato\" (30-nov-2026, NORMAS.md §4 «Noticias sin personajes» y §6 "
                        "«Escenas de dato»: la cifra o el documento ocupan el sitio del presentador): si el Short (o un tramo "
                        "suyo) no tiene citas, o (16-dic-2026, estilo Grada 47) si el material trae una cifra llamativa (años de condena, euros, votos, escaños), pon 1-3 escenas con la cifra más llamativa del material (tal cual está en las "
                        "fuentes) o la frase LITERAL de un documento oficial (ley, BOE, sentencia, comunicado) que la voz lee "
                        "letra a letra; entre dos escenas, siempre una frase irónica del presentador. Formato: "
                        "[{\"tipo\": \"cifra\", \"desde\": \"se constituyen\", \"hasta\": \"de la mañana\", \"cifra\": "
                        "\"23\", \"unidad\": \"DIC\", \"rotulo\": \"Se constituyen las Cortes\", \"detalle\": \"a las "
                        "10:00\", \"fuente\": \"BOE\"}, {\"tipo\": \"documento\", \"desde\": \"lo deja escrito\", \"lee\": "
                        "\"si transcurrido\", \"hasta\": \"nuevas elecciones\", \"titulo\": \"Constitución Española\", "
                        "\"articulo\": \"Artículo 99.5\", \"texto\": \"texto literal (…)\", \"fuente\": \"Texto literal · "
                        "BOE\"}] («desde», «hasta» y «lee» = palabras tal cual se dicen en voz, sin puntuación). Si el Short "
                        "va de citas y no hay cifra, []. ESTILO VISUAL GRADA 47 (16-dic-2026, el usuario: «quiero que se parezca más a G47»): en \"fondos_tramos\" parte la narración en 4-6 tramos y dale a cada uno el fondo del SITIO del que se habla en ese momento (sede del partido de quien habla, tribunal, Congreso, Moncloa...): [{\"desde\": \"palabras tal cual se dicen en voz al empezar el tramo\", \"fondo\": \"nombre EXACTO de un fichero de Imagenes/Fondos\"}] (solo ficheros que existan: " + ", ".join(sorted(p.name for p in (RAIZ / 'Imagenes' / 'Fondos').glob('*.png'))) + "); \"fondo_presentador\" = el fondo del primer tramo. \"portada\": la frase de más gancho, literal si va entre comillas, en MAYÚSCULAS, 3-7 palabras; \"portada_estilo\": \"cartel\"; \"portada_quien\": [\"Nombre Apellido\"] del protagonista (y de quien replica si es un cruce), con figura en Imagenes/Políticos; \"portada_rotulo\": el kicker en mayúsculas; \"portada_fuente\": \"Bangers-Regular.ttf\"; \"protagonista\": Nombre Apellido; \"fuentes\": las URLs del material; \"nota\": si el guion junta hechos que pueden leerse como insinuación contra alguien con nombre, una nota aclaratoria (estado real del caso, lo que no consta), si no, \"\" (NORMAS §3).",
                        j.relative_to(RAIZ), modelo="opus", motivo="el guion de los Shorts siempre lo escribe Opus")
        import shorts_guion as SG                          # 19-nov (usuario: «estás repitiendo partes»): control medible
        for j in jsons:                                    # 19-dic-2026 (canales sincronizados): estándar de oro en el Short
            try:
                import estandar_oro
                S_ = _json.loads(j.read_text(encoding="utf-8"))
                fo = estandar_oro.faltas(S_, S_.get("voz", ""), RAIZ / "Imagenes" / "Fondos")
                if fo:
                    self.parte(f"{j.name}: estándar de oro ({'; '.join(fo)[:200]}), vuelve a Opus")
                    self.claude("redactor", f"El Short {j.name} no llega al ESTÁNDAR DE ORO (NORMAS §6, el Short del gato de "
                                f"Laporta): {'; '.join(fo)}. Arregla SOLO esos campos (escenas_dato, golpes, fondos_*); "
                                "no toques «voz» ni las citas.", j.relative_to(RAIZ), modelo="opus",
                                motivo="estándar de oro del Short")
            except Exception as ex_:
                self.parte(f"aviso: estándar de oro del Short sin comprobar ({type(ex_).__name__})")
        for j in jsons:                                    # 17-dic-2026: tres ganchos, el elegido abre la voz
            fg = GS.revisa(_json.loads(j.read_text(encoding="utf-8")))
            if fg:
                self.parte(f"{j.name}: ganchos ({'; '.join(fg)[:200]}), vuelve a Opus")
                self.claude("redactor", f"Los ganchos de {j.name} no cumplen: {'; '.join(fg)}. " + GS.REGLA +
                            " Arregla SOLO \"ganchos\", \"gancho_elegido\" y el principio de \"voz\"; las citas «», "
                            "letra a letra como estaban. No toques los demás campos.", j.relative_to(RAIZ), modelo="opus",
                            motivo="tres ganchos del Short")
                fg = GS.revisa(_json.loads(j.read_text(encoding="utf-8")))
                if fg:
                    self.parte(f"{j.name}: AVISO, los ganchos siguen sin cumplir: {'; '.join(fg)[:200]}")
        for j in jsons + jsons:                            # dos vueltas: la segunda, solo si algo sigue mal
            voz_ = _json.loads(j.read_text(encoding="utf-8")).get("voz", "")
            reps = SG.repeticiones(voz_) + SG.vetadas(voz_)        # 19-nov: y nunca «zasca»
            reps += SG.citas_sin_presentar(voz_)                  # 26-dic-2026: citas con dos puntos
            reps += SG.norma_voz(voz_)                            # 27-dic-2026: dos comas seguidas, nunca; conectores
            if reps:
                self.parte(f"{j.name}: repeticiones o palabras prohibidas en el guion ({'; '.join(reps[:6])}), vuelve a Opus")
                self.claude("redactor", f"El campo \"voz\" de {j.name} REPITE partes, usa palabras prohibidas, mete citas a media frase, dos comas seguidas o frases sin conector: {'; '.join(reps)}. "
                            "Reescríbelo sin palabras prohibidas, con cada cita presentada con dos puntos y cerrando su frase, y para que cada dato, cita, idea y muletilla salga UNA sola vez, con el mismo tono Vikingo, las "
                            "mismas citas literales «» y el mismo cierre. No toques los demás campos.",
                            j.relative_to(RAIZ), modelo="opus", motivo="quitar repeticiones del guion del Short")
        for j in jsons:                                    # 20-nov-2026: Opus no puede cambiar ni «completar» una cita
            inv = SG.citas_inventadas(self.f, _json.loads(j.read_text(encoding="utf-8")).get("voz", ""))
            if inv:
                self.parte(f"{j.name}: citas que no están literales en las fuentes ({'; '.join(c[:40] for c in inv)}), vuelve a Opus")
                self.claude("redactor", f"El campo \"voz\" de {j.name} trae citas «» que NO están literales en las fuentes: "
                            f"{'; '.join(inv)}. Pon las citas EXACTAMENTE como están en el borrador comprobado, letra a letra "
                            f"(sin completarlas ni retocarlas): {borrador[j]} No toques los demás campos.",
                            j.relative_to(RAIZ), modelo="opus", motivo="cita no literal en el guion del Short")
                S_ = _json.loads(j.read_text(encoding="utf-8"))
                if SG.citas_inventadas(self.f, S_.get("voz", "")):
                    S_["voz"] = borrador[j]               # sin arreglo: el borrador, que ya estaba comprobado
                    j.write_text(_json.dumps(S_, ensure_ascii=False, indent=1), encoding="utf-8")
                    self.parte(f"{j.name}: Opus sigue sin respetar las citas: va el borrador comprobado")
        try:                                               # 20-nov-2026: CONTROL DE LECTURA (prevuelo_voz) de cada Short
            import prevuelo_voz as PV
            for j in jsons:
                S_ = _json.loads(j.read_text(encoding="utf-8"))
                antes = S_.get("voz", "")
                v = PV.revisa_aparte(antes)
                fuera = v.get("problemas", [])
                if fuera:
                    # 21-nov-2026: control de VOZ Y GUION (voz_calidad): palabra mal dicha, tramo sin respirar, plano o
                    # atropellado. Se arregla escribiendo: otra palabra, una pausa (coma, dos puntos, punto) o partir la frase.
                    lista = "; ".join(f"[{p.get('tipo', 'oído')}] «{p['texto'][:90]}»: {p.get('detalle', '')} → {p.get('alternativa', '')}"
                                      for p in fuera)
                    self.parte(f"{j.name}: control de voz: {lista[:240]}, vuelve a Opus")
                    self.claude("redactor", f"Control de calidad de VOZ Y GUION del campo \"voz\" de {j.name}: la locución no "
                                f"suena natural en: {lista}. Arregla CADA punto como se indica: cambia la palabra que la voz "
                                "no dice bien por otra natural, o pon la pausa (coma, dos puntos o punto y seguido) donde se "
                                "indica, o parte la frase en dos. Fuera de las citas «» (las citas, letra a letra como están). "
                                "No toques los demás campos.", j.relative_to(RAIZ), modelo="opus",
                                motivo="control de calidad de voz del Short")
                    S2 = _json.loads(j.read_text(encoding="utf-8"))
                    if SG.citas_inventadas(self.f, S2.get("voz", "")):
                        S2["voz"] = antes                 # Opus tocó una cita: vuelve el texto anterior (ya comprobado)
                        j.write_text(_json.dumps(S2, ensure_ascii=False, indent=1), encoding="utf-8")
                        self.parte(f"{j.name}: Opus cambió una cita al arreglar la voz; se queda el texto anterior")
                    elif S2.get("voz", "") != antes:
                        v2 = PV.revisa_aparte(S2["voz"])           # segunda escucha
                        if v2.get("problemas"):
                            self.parte(f"{j.name}: AVISO, tras corregir aún suena raro: "
                                       + "; ".join(f"«{p['texto'][:40]}» ({p.get('tipo')})" for p in v2["problemas"])[:200])
                        v = v2
                if v.get("en_citas"):
                    self.parte(f"{j.name}: AVISO, dentro de una cita literal suena raro: "
                               + "; ".join(f"«{p['texto']}»" for p in v["en_citas"])[:200] + " (revisa el Short antes de publicar)")
        except Exception as ex:
            self.parte(f"control de lectura de los Shorts sin hacer ({type(ex).__name__})")
        try:                                               # registra las coletillas de los Shorts (variedad para mañana)
            import coletillas as COL
            COL.registra(self.f, *(_json.loads(j.read_text(encoding="utf-8")).get("voz", "") for j in jsons))
        except Exception:
            pass
        for j in jsons:                                    # 17-dic-2026: los tres ganchos, por Telegram
            S_ = _json.loads(j.read_text(encoding="utf-8"))
            GS.avisa(self.f, S_, S_.get("titulo", j.stem))
        # 3) RENDER de cada Short con el motor de ambiente.
        hechos, clasicos = [], []
        for j in jsons:
            k = j.stem.split("_")[1]
            # 15-dic-2026 (como en Grada 47): control previo en segundos antes del render, con aviso por Telegram
            self.py("previo.py", self.f, k, "--telegram", log="shorts.log", timeout=600)
            # 27-dic-2026: el estándar nuevo (Opus 5.6 dirige, HyperFrames monta); si no puede, el montaje de antes
            if self.py("montaje_hf/hf.py", "monta", self.f, k, log="shorts.log", timeout=9000) == 0 and (carpeta / f"short_{k}.mp4").exists():
                self.parte(f"short_{k}: montaje nuevo dirigido por Opus 5.6")
                hechos.append(k)
                continue
            self.parte(f"short_{k}: AVISO, el montaje nuevo no ha salido (shorts.log); se hace con el de antes")
            if self.py("presentador.py", self.f, k, log="shorts.log", timeout=1800) == 0 and (carpeta / f"short_{k}.mp4").exists():
                clasicos.append(k)
                hechos.append(k)
        if hechos:
            import shorts_dia
            shorts_dia.hoja(carpeta)
            # 27-nov-2026 (el usuario): la portada va en el fotograma 1 y de miniatura; se suben SOLOS y programados
            # en sus franjas (aviso por Telegram con enlaces y horas). Sustituye al OK previo del 21-nov-2026.
            # 27-nov-2026 (el usuario): se suben DESPUÉS del largo (en publicacion), con su enlace y en franjas posteriores
            # 29-nov-2026 (el usuario: «a los shorts no le pongas miniatura, no funciona»): sin portada ni miniatura
            # 3-dic-2026 (el usuario, para TikTok): el PRIMER SEGUNDO del vídeo es una portada de calidad, tipo miniatura
            for k in clasicos:                        # el montaje nuevo ya abre con su título
                self.py("portada_short.py", self.f, k, log="shorts.log", timeout=600)
            self.parte(f"{len(hechos)} Shorts listos; se suben después del vídeo largo")
        else:
            self.parte("hoy sin Shorts (fallo al renderizar)")
        return True

    def corre(self):
        self.parte("coordinador en Python (Gemini; Claude solo de respaldo) en marcha")
        self.py("sincronia.py", "--aviso", log="recogida.log", timeout=120)   # 19-dic-2026: canales sincronizados
        # 27-nov-2026 (el usuario): las imágenes nuevas sin fondo transparente se recortan solas (si no, el montaje las
        # descartaba sin avisar)
        self.py("recorta_imagenes.py", log="recogida.log", timeout=1800)
        try:                                               # coletillas usadas estos días -> el redactor NO las repite
            import coletillas as COL
            COL.escribe_evitar(RAIZ / "archivo" / "coletillas_evitar.txt")
        except Exception:
            pass
        # 22-dic-2026: la miniatura ANTES del montaje: el largo arranca con ella (lo que promete, en el primer segundo)
        for fase in (self.recogida, self.escaleta, self.redaccion, self.mesa, self.cierre, self.shorts, self.grafica,
                     self.miniatura, self.montaje, self.publicacion):
            ok = fase()
            # 22-dic-2026 (fallo real del 21-dic: el límite semanal de Claude se agotó, el redactor no escribió nada y el
            # largo lo improvisó Gemini con «Breves» y una corrección falsa): el guion es SIEMPRE de Opus (NORMAS §4);
            # sin cuota de Claude, la jornada se para y avisa. Mejor ningún vídeo que uno malo.
            if getattr(self, "sin_claude", False):
                self.parte(f"PARADA: Claude sin cuota (fase «{fase.__name__}»); hoy no sale vídeo")
                subprocess.run([PY, "notifica.py", self.f, "--error", "Claude no tiene cuota (límite semanal agotado): "
                                "el guion no lo puede escribir Opus y hoy no sale vídeo de El Hoyformativo para no publicar "
                                "uno malo. Vuelve a lanzar la jornada cuando se renueve el límite."], cwd=RAIZ)
                return 1
            if not ok:
                self.parte(f"FALLO en {fase.__name__}")
                subprocess.run([PY, "notifica.py", self.f, "--error", f"la jornada falló en la fase «{fase.__name__}»"], cwd=RAIZ)
                return 1
        self.parte("jornada terminada")
        return 0


if __name__ == "__main__":
    sys.exit(Jornada(sys.argv[1]).corre())
