"""LOCUCION de Urni. Devuelve el wav y el tiempo de cada palabra (para subtitulos, escenas y pausas).
Voz principal (elegida por el usuario el 2-nov-2026): Tristan HD de Azure Speech (plan gratuito F0, clave en .env),
a velocidad normal. Azure HD no da el tiempo de cada palabra: se saca escuchando el audio con Whisper "large-v3" y se casa
con el guion exacto; el recorte de pausas se protege para que no coma sonido.
TODO LO QUE SE SUBE A YOUTUBE TIENE QUE SER MONETIZABLE (norma del usuario, 2-nov-2026): la voz anterior (edge-tts
Alvaro) no tiene licencia comercial, asi que NO es reserva automatica. Si Azure no responde, se reintenta ~10 min y,
si sigue fallando, se para con error (la jornada avisa por Telegram y no sube nada). Solo para pruebas a mano:
VOZ_PRUEBA_EDGE=1 usa Alvaro.
Modos de edge-tts conservados: cada frase puede recibir un registro (gancho, pregunta, dato, matiz, sobrio o normal);
el usuario eligio el modo "plano" (sin entonacion por contexto)."""
from __future__ import annotations

import asyncio
import difflib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import edge_tts
import numpy as np
import requests

import genera_video as V1
import pausas

RAIZ = Path(__file__).parent
AZURE_VOZ = "es-ES-Tristan:DragonHDLatestNeural"    # muestra D, elegida el 2-nov-2026
AZURE_VEL = "+16%"                                 # 13-dic-2026 (el usuario elige la prueba V3: «a partir de ahora
#                                                    este ritmo y este tono en todos los vídeos»); antes +8 % (22-nov)                                  # 22-nov-2026 (el usuario): «un punto más de velocidad»; el cierre, sin tocar
AZURE_TEMP = "1.0"                                 # 19-dic-2026: estándar de oro (Short del gato, el usuario elige la prueba C a 1,0)
AZURE_TEMP_ANTES = "1.2"                                 # 21-nov-2026: el usuario elige la muestra «A3» (1,2: más regular, menos
#                                                    variación entre lecturas) con el ritmo corregido por trozos y filtro «radio».
#                                                    Antes, 1,6 (14-nov, energética) y 1,0 («A», apagada).
RADIO = ("highpass=f=70,equalizer=f=150:t=q:w=1.0:g=4,equalizer=f=350:t=q:w=1.5:g=1.5,"
         "equalizer=f=5500:t=q:w=2.0:g=-5,lowpass=f=12500,"
         "acompressor=threshold=-16dB:ratio=3:attack=4:release=130,alimiter=limit=0.92")   # 12-nov: filtro «radio»
AZURE_MAX = 2500                                   # caracteres por peticion (el plan F0 admite hasta 3.000)
# 17-dic-2026 (el usuario: «a los que solo pase el Whisper small no merece la pena el mejor Whisper»): el ALINEADO de tiempos
# (subtítulos, golpes, escenas) usa «small»; el control de calidad (voz_calidad.py) sigue con large-v3. Medido contra los
# tiempos exactos de edge-tts (60 palabras): small, sesgo -0,004 s y desviación 0,085 s en 38 s; large-v3, -0,076 s y 0,103 s
# en 270 s. Small es igual de preciso para esto y 7 veces más rápido.
WHISPER = "small"
SESGO = {"tiny": 0.085, "base": 0.0, "small": 0.0, "large-v3": -0.05}   # desfase medio contra edge-tts (small y large-v3, 17-dic)
VOZ = "es-ES-AlvaroNeural"                         # solo pruebas a mano (sin licencia comercial)
BASE = (14, 6)                                    # +14 % de velocidad, +6 Hz (la muestra 1 elegida)
REGISTRO = {                                       # (velocidad %, tono Hz)
    "normal": (14, 6),
    "gancho": (19, 10),                           # frase corta de arranque: mas energia
    "pregunta": (14, 11),                         # sube para que suene a pregunta
    "dato": (8, 4),                               # cifras: un pelo mas despacio para que se entiendan
    "matiz": (8, 2),                              # advertencias y contrapesos: pausado
    "sobrio": (6, 1),                             # tragedias: lento y grave
}
# 21-nov-2026 (el usuario: «no quiero que la voz cambie de ritmo con las frases hechas ni coletillas»): cada trozo se mide al
# generarlo y, si va más de un 10 % más rápido o más lento que el ritmo de Tristán, se vuelve a pedir con la velocidad
# corregida (<prosody rate>). Las exclamaciones van en su propio trozo (11-nov, para la entonación) y solas Tristán las
# acelera: «¡Venga, que nos vamos!» salía a 9-10 sílabas por segundo con el resto a 6,7.
RITMO = 6.0                                          # sílabas por segundo de Tristán (temp. 1,6) con los tiempos de alinea(), medido el 21-nov
RITMO_TOL = 0.10
# 21-nov-2026 (el usuario): el CIERRE de los Shorts (la pregunta y «Te leo en comentarios. Y dale a suscribirte…») se locuta
# como en los días anteriores: temperatura 1,6 y sin corregir el ritmo. Ese era su tono y su estilo.
CIERRE = "Te leo en comentarios"
# 21-nov-2026 (decisión del usuario, ESTÁNDAR desde entonces): «LECTURA ENTERA». La voz lee el guion de corrido, de una
# vez por pieza (un Short, una sección del largo), y LAS PAUSAS LAS GESTIONA EL GUION con su puntuación (más la pausa de
# las comillas). Sin correcciones de velocidad, sin trozos por frase ni por exclamación, sin estirar el audio. Solo la
# pregunta final y el «Te leo en comentarios…» van aparte, con su estilo de siempre (temperatura 1,6).
LECTURA_ENTERA = True
AZURE_TEMP_CIERRE = "1.6"
PAUSA, COMA = 0.40, 0.24                          # opcion B: pausa entre frases y ante comas largas, sin cola de sala
NUMEROS = re.compile(r"\b(cero|uno|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|veint\w*|"
                     r"treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa|cien\w*|doscient\w*|trescient\w*|"
                     r"mil|millon\w*|por ciento)\b", re.I)
MATIZ = re.compile(r"^(es la (lectura|valoración)|habrá que ver|eso sí|por su parte|en cambio|aunque|sin embargo|según)", re.I)


def frases(texto):
    return [f for f in re.split(r"(?<=[.?!])\s+", texto.strip()) if f]


def registro(frase, k, tono_seccion, forzado=None):
    if forzado:
        return forzado
    if tono_seccion == "sobrio":
        return "sobrio"
    if frase.endswith("?"):
        return "pregunta"
    if k == 0 and len(frase.split()) <= 8:
        return "gancho"
    if MATIZ.search(frase):
        return "matiz"
    if len(NUMEROS.findall(frase)) >= 2:
        return "dato"
    return "normal"


async def _sintetiza(texto, reg, mp3):
    v, p = REGISTRO[reg]
    pal = []
    with open(mp3, "wb") as fh:
        async for c in edge_tts.Communicate(texto, VOZ, rate=f"+{v}%", pitch=f"+{p}Hz", boundary="WordBoundary").stream():
            if c["type"] == "audio":
                fh.write(c["data"])
            elif c["type"] == "WordBoundary":
                pal.append((c["offset"] / 1e7, (c["offset"] + c["duration"]) / 1e7, c["text"]))
    return pal


def _credenciales_azure():
    env = RAIZ / ".env"
    if not env.exists():
        return None, None
    kv = dict(l.split("=", 1) for l in env.read_text(encoding="utf-8").splitlines() if "=" in l and not l.startswith("#"))
    return kv.get("AZURE_SPEECH_KEY", "").strip().strip("\"'"), kv.get("AZURE_SPEECH_REGION", "").strip().strip("\"'")


_MOTOR = None
_GEMINI_USADA = False                              # este proceso ya ha puesto trozos con la voz de Gemini


def motor():
    """'azure' (siempre en produccion) o 'edge' (solo con VOZ_PRUEBA_EDGE=1). Se decide una vez por proceso.
    13-dic-2026 (prueba «salto de calidad»): 'gemini' con EH_VOZ_GEMINI=1 (voz Orus de Gemini TTS, gratis, dirigida)."""
    global _MOTOR
    if _MOTOR:
        return _MOTOR
    import os
    # 13-dic-2026 (el usuario, tras ver que Gemini no lee igual dos veces y se queda sin cuota: «volvemos a Tristán»):
    # Tristán es la voz oficial de los dos canales. Orus (Gemini) solo con EH_VOZ_GEMINI=1, para pruebas
    if os.environ.get("EH_VOZ_GEMINI", "0") == "1":
        _MOTOR = "gemini"
        return _MOTOR
    if os.environ.get("VOZ_PRUEBA_EDGE") == "1":
        print("  AVISO voz: VOZ_PRUEBA_EDGE=1, voz de pruebas (Alvaro, NO monetizable: no subir)", file=sys.stderr, flush=True)
        _MOTOR = "edge"
        return _MOTOR
    clave, region = _credenciales_azure()
    if not (clave and region):
        raise RuntimeError("Falta la clave de Azure en .env (AZURE_SPEECH_KEY / AZURE_SPEECH_REGION): sin voz con "
                           "licencia comercial no se hace el video. Se guarda con: .venv/bin/python clave_azure.py")
    motivo = ""
    for espera in (0, 30, 60, 120, 180, 240):       # ~10 min en total
        time.sleep(espera)
        try:
            r = requests.post(f"https://{region}.api.cognitive.microsoft.com/sts/v1.0/issueToken", timeout=20,
                              headers={"Ocp-Apim-Subscription-Key": clave, "Content-Length": "0"})
            if r.ok:
                _MOTOR = "azure"
                return _MOTOR
            motivo = f"Azure rechaza la clave ({r.status_code})"
            if r.status_code in (401, 403):
                break                               # clave mala: reintentar no sirve
        except requests.RequestException as e:
            motivo = f"Azure no responde ({type(e).__name__})"
        print(f"  AVISO voz: {motivo}; reintento", file=sys.stderr, flush=True)
    raise RuntimeError(f"{motivo}. No se usa voz de reserva porque no seria monetizable: no se sube nada hoy.")


# 10-nov-2026 (el usuario: «cuando lee siglas suena muy raro»): las siglas que Tristán no lee bien se dicen con su nombre
# (<sub alias>: el guion y los subtítulos siguen con la sigla). Solo las que no se leen como palabra o letra a letra natural.
SIGLAS = {"CCOO": "Comisiones Obreras", "CC.OO.": "Comisiones Obreras", "TVE": "Televisión Española",
          "RTVE": "Radiotelevisión Española", "EEUU": "Estados Unidos", "EE.UU.": "Estados Unidos", "UE": "Unión Europea",
          "CGPJ": "Consejo General del Poder Judicial", "IMV": "Ingreso Mínimo Vital", "TC": "Tribunal Constitucional",
          "TS": "Tribunal Supremo", "AN": "Audiencia Nacional", "UCO": "la UCO", "DANA": "dana", "OTAN": "OTAN",
          "PSC": "PSC", "PSPV": "PSPV", "BNG": "Bloque Nacionalista Galego", "CUP": "la CUP", "CEOE": "la CEOE",
          "SMI": "salario mínimo", "IPC": "IPC", "PIB": "PIB", "IRPF": "IRPF", "IVA": "IVA", "EH Bildu": "Bildu"}
SIGLAS = {k: v for k, v in SIGLAS.items() if k != v and not v.startswith("la ")}   # solo las que cambian la lectura


# 21-nov-2026 (el usuario elige «B3»): DICCIONARIO DE PRONUNCIACIÓN. Las palabras que Tristán acentúa o dice mal se le dictan
# con el alfabeto fonético SAPI de Azure (sílaba tónica con «1» tras la vocal). Cada palabra que el usuario oiga mal, aquí.
PRONUNCIA = {
    "mitines": "m i t i 1 n e s",
}   # 22-nov-2026: «mitin» fuera: con SAPI sonaba «mitón»; sin entrada la dice bien
# Palabras que basta con escribirle a la voz de otra forma (con tilde, por ejemplo) para que las diga bien. El texto en
# pantalla no cambia. 21-nov-2026: «enterarais» salía «enteraráis» y con SAPI tampoco; con tilde, el usuario la aprueba.
# 3-dic-2026 (el usuario: «Chiringuito no lo dice bien» con «Chirin-guito»; elige la prueba D): transcripción fonética
# IPA, SIEMPRE así. Sustituye a «Chirin-guito» del 28-nov.
FONETICA = {
    "Chiringuito": "tʃiɾiŋˈɡito",
    "PSG": "pe ˈese ˈxe",      # 4-dic-2026: tal cual y como «pe ese ge» sonaba raro; el usuario elige la prueba C
}
# 5-dic-2026 (el usuario: «City sigue leyéndolo mal»; elige la prueba H): nombres que se leen en su idioma, con
# <lang>. En el guion se escribe el nombre entero («Manchester City»); «Mánchester City» también vale.
IDIOMA = {
    "Manchester City": ("en-GB", "Manchester City"),
}
ESCRIBE = {
    "enterarais": "enterárais",
    "Ester": "Estér",          # 22-nov-2026: Ester Muñoz; el usuario elige la prueba B
    "Bellingham": "Bélingam",   # 29-nov-2026: sonaba raro; el usuario elige la prueba B
    "Raphinha": "Rafiña",       # 29-nov-2026: Whisper oía «Rafina»; como se dice en la radio y la tele españolas
    "AS": "As",                 # 30-nov-2026: el diario AS se leía raro; el usuario elige la prueba A
    "Bellerín": "Beyerín",      # 1-dic-2026: Whisper oía «Bererín»; el usuario elige la prueba A, también en la pregunta final
    "CEOE": "Ceoe",             # 2-dic-2026: como sigla no se entendía; el usuario elige la prueba B
    "Vamos primeros, Flick": "Vamos primeros. Flick",   # 2-dic-2026: leía «Vamos, primeros,»; el usuario elige la prueba C
    "Juventus": "Yuventus",     # 5-dic-2026: «la Juve» salía mal o bien según la toma; el usuario elige la prueba N
    "VIP": "vip",               # 5-dic-2026: lo deletreaba; como palabra, el usuario elige la prueba A
    "Tchouaméni": "Chuaméni",   # 6-dic-2026: lo leía mal; con «Chuaméni» (prueba A) el usuario aprueba la toma «Fluidez 3»
    "Racing": "Rácin",          # 8-dic-2026: lo leía en inglés; el usuario elige la prueba A
    "Gaspart": "Gaspár",        # 12-dic-2026: «suena raro»; el usuario elige la prueba B
    "fair play": "fer pléi",   # 15-dic-2026: lo leía raro (Short de Laporta); propuesta del guionista, pendiente del oído del usuario
    "Gerard": "Yerard",         # 16-dic-2026: «Gerard» (López) sonaba mal; el usuario elige la prueba B
    "Page": "Paje",             # 3-dic-2026: García-Page sonaba «Peig» (inglés); el usuario elige la prueba D («García-Paje»)
}
# 3-dic-2026 (el usuario: «la voz tiene que leer todo en español de España»): Tristán HD es multilingüe y lee en inglés lo
# que le parece inglés; forzar <lang es-ES> no basta (prueba B descartada). Cada palabra se arregla en ESCRIBE a la
# española, y antes de grabar se avisa por Telegram de las que pueden sonar a inglés (una vez por palabra).
EXTRANJERA = r"\b\w*(?:age\b|sh|th|w|ck|ght|ph|[bcdfgklmnprstvz]y\b)\w*\b"
EXTRANJERAS_OK = RAIZ / "archivo" / "extranjeras_ok.json"


def extranjeras(texto):
    """Palabras que la voz podría leer en inglés y no están ya escritas a la española en ESCRIBE/PRONUNCIA."""
    import re
    vistas = {k.lower() for d in (ESCRIBE, PRONUNCIA, FONETICA, IDIOMA) for k in d}
    try:
        vistas |= {w.lower() for w in json.loads(EXTRANJERAS_OK.read_text(encoding="utf-8"))}
    except Exception:
        pass
    pal = {m.group(0) for m in re.finditer(EXTRANJERA, texto, flags=re.I) if not m.group(0).isupper()}
    return sorted(w for w in pal if w.lower() not in vistas and not any(w.lower() in k for k in vistas))


def _avisa_extranjeras(texto):
    try:
        nuevas = extranjeras(texto)
        if not nuevas:
            return
        ok = json.loads(EXTRANJERAS_OK.read_text(encoding="utf-8")) if EXTRANJERAS_OK.exists() else []
        EXTRANJERAS_OK.write_text(json.dumps(sorted(set(ok) | set(nuevas)), ensure_ascii=False, indent=1), encoding="utf-8")
        import notifica
        notifica.aviso(time.strftime("%Y-%m-%d"), "🔤 La voz va a leer palabras que pueden sonar a inglés: "
                       + ", ".join(f"«{w}»" for w in nuevas) + ". Si alguna la oyes mal, dime cómo se dice y la fijo.")
    except (SystemExit, Exception) as e:
        print(f"(aviso de palabras extranjeras: {type(e).__name__})")
# 2-dic-2026 (el usuario: «los números con decimales no los lee bien»; elige la prueba C): «3,38» se le dice a la voz
# «tres con treinta y ocho» (en pantalla sigue «3,38»). Con cero delante, cifra a cifra: «2,05» → «dos con cero cinco».
DECIMAL = r"(?<![\d.,])(\d{1,3}(?:\.\d{3})*|\d+),(\d{1,2})(?![\d,])(?=\s+([A-Za-zÁÉÍÓÚÑáéíóúñü]+))?"


def decimal_en_letra(m):
    from num2words import num2words
    ent = int(m.group(1).replace(".", ""))
    dec = m.group(2)
    dec_txt = " ".join(num2words(int(c), lang="es") for c in dec) if dec.startswith("0") else num2words(int(dec), lang="es")
    # 2-dic-2026 (el usuario elige la prueba C: «seis con veintiuna faltas»; con «veintiuno faltas» la voz dudaba): el
    # «uno» final concuerda con la palabra que sigue: femenina → «una»; otra palabra → «ún» («ocho con veintiún millones»)
    sig = (m.group(3) or "").lower() if m.lastindex and m.lastindex >= 3 else ""
    if dec_txt.endswith("uno") and sig:
        dec_txt = dec_txt[:-3] + ("una" if sig.endswith(("a", "as")) else ("ún" if dec_txt.endswith("veintiuno") else "un"))
    return f"{num2words(ent, lang='es')} con {dec_txt}"
# Versión del procesado de la voz: entra en la clave de la caché. Se sube SOLO cuando cambia cómo se genera la voz (no al
# añadir palabras al diccionario: esas entran en la clave de los trozos que las llevan).
VERSION_VOZ = "2026-12-13b"   # 13-dic-2026: Tristán «expresivo» (prueba C del usuario): pausas antes de los remates,
#                              cifras más lentas y temperatura 1,5


def _pronuncia_ssml(texto):
    import re
    for pal in sorted(PRONUNCIA, key=len, reverse=True):
        texto = re.sub(r"(?<![\wÁÉÍÓÚÑáéíóúñ<'=])(" + re.escape(pal) + r")(?![\wÁÉÍÓÚÑáéíóúñ])",
                       lambda m: f"<phoneme alphabet='sapi' ph='{PRONUNCIA[pal]}'>{m.group(1)}</phoneme>", texto,
                       flags=re.I)
    for pal in sorted(FONETICA, key=len, reverse=True):
        texto = re.sub(r"(?<![\wÁÉÍÓÚÑáéíóúñ<'=])(" + re.escape(pal) + r")(?![\wÁÉÍÓÚÑáéíóúñ])",
                       lambda m: f"<phoneme alphabet='ipa' ph='{FONETICA[pal]}'>{m.group(1)}</phoneme>", texto,
                       flags=re.I)
    for pal in sorted(IDIOMA, key=len, reverse=True):
        patron = re.escape(pal).replace("a", "[aá]").replace("e", "[eé]").replace("i", "[ií]").replace("o", "[oó]")
        texto = re.sub(r"(?<![\wÁÉÍÓÚÑáéíóúñ<'=>])(" + patron + r")(?![\wÁÉÍÓÚÑáéíóúñ])",
                       lambda m: f"<lang xml:lang='{IDIOMA[pal][0]}'>{IDIOMA[pal][1]}</lang>", texto)
    for pal in sorted(ESCRIBE, key=len, reverse=True):
        texto = re.sub(r"(?<![\wÁÉÍÓÚÑáéíóúñ<'=])(" + re.escape(pal) + r")(?![\wÁÉÍÓÚÑáéíóúñ])",
                       lambda m: f"<sub alias='{ESCRIBE[pal]}'>{m.group(1)}</sub>", texto, flags=re.I)
    return texto


def dicc_de(texto):
    """Entradas del diccionario de pronunciación que afectan a este texto (para la clave de la caché)."""
    import re
    t = texto.lower()
    extra = [["decimales", "con"]] if re.search(DECIMAL, texto) else []      # 2-dic-2026: cambia el audio -> caché nueva
    import unicodedata
    t_sin = "".join(ch for ch in unicodedata.normalize("NFD", t) if unicodedata.category(ch) != "Mn")
    return sorted([k, str(v)] for d in (PRONUNCIA, FONETICA, ESCRIBE) for k, v in d.items() if k.lower() in t) + \
        sorted([k, str(v)] for k, v in IDIOMA.items() if k.lower() in t_sin) + extra


def _siglas_ssml(texto_escapado):
    import re
    out = re.sub(DECIMAL, lambda m: f"<sub alias='{decimal_en_letra(m)}'>{m.group(0)}</sub>", texto_escapado)
    out = _pronuncia_ssml(out)
    for sigla in sorted(SIGLAS, key=len, reverse=True):
        out = re.sub(r"(?<![\wÁÉÍÓÚÑáéíóúñ])" + re.escape(sigla) + r"(?![\wÁÉÍÓÚÑáéíóúñ])",
                     f"<sub alias='{SIGLAS[sigla]}'>{sigla}</sub>", out)
    # 29N, 11N... → «29 de noviembre»
    out = re.sub(r"\b(\d{1,2})N\b", lambda m: f"<sub alias='{m.group(1)} de noviembre'>{m.group(0)}</sub>", out)
    return out


PAUSA_FIN_CITA, PAUSA_INI_CITA = 250, 120   # 27-dic-2026: antes 500 y 300 («que entren fluidas, sin cortes»)
#                                         # ms. 21-nov-2026 (aprobado por el usuario): las citas que van dentro
#                                                      de la narración se leían pegadas a la frase siguiente («…que os
#                                                      enterarais». Esto tiene una pinta regulera: 0,08 s) y la coletilla
#                                                      parecía parte de la cita. La pausa la hace la propia voz (<break>).


def pausas_citas(ssml):
    """Pausa al cerrar las comillas (y una más corta antes de abrirlas tras «:»)."""
    s = re.sub(r"(»[.;…]?)\s+(?=\S)", rf"\1<break time='{PAUSA_FIN_CITA}ms'/> ", ssml)
    s = re.sub(r"(»,)\s+(?=\S)", rf"\1<break time='{PAUSA_INI_CITA}ms'/> ", s)
    return re.sub(r":\s+«", rf":<break time='{PAUSA_INI_CITA}ms'/> «", s)


# 28-nov-2026 (el usuario: «la cita de José Álvarez no la lee fluida, suena raro»): Tristán para casi medio segundo al abrir
# unas comillas en MITAD de una frase («el dinero fue «a la empresa…»») y la frase se rompe. Las comillas que se abren tras
# una palabra (no tras «:» ni al empezar la frase) no se le pasan a la voz: la cita se ve en el globo, no hace falta oírla.
_EN_FRASE = re.compile(r"(?<=[\wÁÉÍÓÚÑáéíóúñ]) «([^«»]+)»")


def comillas_en_frase(texto):
    return _EN_FRASE.sub(r" \1", texto)


# 1-dic-2026 (el usuario: «cuando añades comas la voz lo lee como una pausa y queda como cortado»): se probó a no pasarle
# las comas a la voz, pero en la prueba A/B del guion de Pedrerol el usuario eligió la A, CON pausa en las comas. Queda
# desactivado (SIN_COMAS = False); las comas se ponen con cuidado en el guion (NORMAS §4).
SIN_COMAS = False
_COMA = re.compile(r"(?<![\d»]),|(?<=\d),(?!\d)")


def sin_comas(texto):
    return _COMA.sub("", texto) if SIN_COMAS else texto


def clave_de(pasos, tono_seccion, modo, cola):
    """Clave de la caché de voz: texto, config, VERSION_VOZ y los ajustes que afectan a ESTE texto (diccionario, pausas
    de las citas). Así un ajuste nuevo solo vuelve a grabar los trozos a los que afecta."""
    import hashlib
    import json
    texto = " ".join(p["di"] for p in pasos)
    cfg = [AZURE_VOZ, AZURE_TEMP, AZURE_VEL, RADIO, AZURE_TEMP_CIERRE, RITMO, RITMO_TOL] if motor() == "azure" else \
        ([GEMINI_MODELO, GEMINI_VOZ, GEMINI_DIR, RITMO, GEMINI_TEMP, GEMINI_SEMILLA, GEMINI_TROZO] if motor() == "gemini" else [])
    extra = [["pausas citas", PAUSA_FIN_CITA, PAUSA_INI_CITA]] if pausas_citas(texto) != texto else []
    if LECTURA_ENTERA:
        extra.append("lectura entera")
    if comillas_en_frase(texto) != texto:
        extra.append("comillas en frase")
    if sin_comas(texto) != texto:
        extra.append("sin comas")
    norm = (lambda t: " ".join(t.split())) if motor() == "gemini" else (lambda t: t)   # 13-dic-2026: mismo texto, misma toma
    return hashlib.sha1(json.dumps([[norm(p["di"]), p.get("entona")] for p in pasos] + [tono_seccion, modo, cola, VERSION_VOZ,
                        motor(), dicc_de(texto)] + cfg + extra, ensure_ascii=False).encode()).hexdigest()[:20]


_NUM = (r"(?:cero|uno|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|dieciséis|"
        r"diecisiete|dieciocho|diecinueve|veinte|veinti\w+|treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa|"
        r"cien|ciento|doscientos|trescientos|cuatrocientos|quinientos|seiscientos|setecientos|ochocientos|novecientos|mil|"
        r"y|o|coma|con)")
_CIFRA = re.compile(r"\b(?:" + _NUM + r"\s+)*" + _NUM + r"\s+(?:mil\s+)?(?:euros|millones|horas|mil|goles|penaltis|"
                    r"partidos|puntos|años|días|minutos|votos|escaños|por ciento)\b", re.I)


def expresiva(ssml):
    """13-dic-2026 (el usuario elige la prueba V3 del Short de Tebas, estándar de los dos canales): ritmo rápido (+16 %),
    temperatura 1,5 y las cifras con su unidad un 12 % más lentas para que pesen. SIN pausas añadidas: las pausas
    automáticas antes de cada frase corta cortaban el ritmo y dejaban entonaciones raras («le falta ritmo tiktok»)."""
    # 19-dic-2026: no tocar lo que va dentro de alias='...' (un <prosody> dentro de un atributo da 400 en Azure)
    partes = re.split(r"(alias='[^']*')", ssml)
    return "".join(x if x.startswith("alias='") else
                   _CIFRA.sub(lambda m: f"<prosody rate='-12%'>{m.group(0)}</prosody>", x) for x in partes)


def _azure_mp3(texto, mp3, vel=None, temp=None):
    from xml.sax.saxutils import escape
    clave, region = _credenciales_azure()
    _avisa_extranjeras(texto)                            # 3-dic-2026: lo que puede sonar a inglés, aviso por Telegram
    ssml = (f"<speak version='1.0' xml:lang='es-ES' xmlns='http://www.w3.org/2001/10/synthesis'>"
            f"<voice name='{AZURE_VOZ}' parameters='temperature={temp or AZURE_TEMP}'><prosody rate='{vel or AZURE_VEL}'>{expresiva(pausas_citas(_siglas_ssml(escape(sin_comas(comillas_en_frase(texto))))))}</prosody></voice></speak>")
    for intento in range(4):
        try:
            r = requests.post(f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml.encode("utf-8"),
                              timeout=180, headers={"Ocp-Apim-Subscription-Key": clave, "User-Agent": "hoyformativo",
                                                    "Content-Type": "application/ssml+xml",
                                                    "X-Microsoft-OutputFormat": "audio-48khz-192kbitrate-mono-mp3"})
            if r.ok and len(r.content) > 1000:
                Path(mp3).write_bytes(r.content)
                try:                                     # 2-dic-2026: lo que se gasta de voz (uso_voz.py)
                    import uso_voz
                    uso_voz.registra(AZURE_VOZ, len(texto))
                except Exception:
                    pass
                return
            error = f"{r.status_code} {r.text[:120]}"
        except requests.RequestException as e:
            error = type(e).__name__
        time.sleep((2, 5, 15, 0)[intento])
    raise RuntimeError(f"Azure no ha generado la voz tras 4 intentos: {error}")


_MODELO = None


def _modelo():
    global _MODELO
    if _MODELO is None:
        from faster_whisper import WhisperModel
        _MODELO = WhisperModel(WHISPER, device="cpu", compute_type="int8", cpu_threads=4)
    return _MODELO


def _norm(w):
    return re.sub(r"\W", "", w.lower())


def alinea(wav, texto):
    """Tiempo de cada palabra del guion (con su puntuacion, como la escribe el redactor) escuchando el audio."""
    s0, toks = SESGO.get(WHISPER, 0.0), texto.split()

    def oye(beam):
        segs, _ = _modelo().transcribe(str(wav), language="es", word_timestamps=True, beam_size=beam, vad_filter=False,
                                       condition_on_previous_text=False)
        o = [(max(0.0, w.start - s0), max(0.0, w.end - s0), _norm(w.word)) for s in segs for w in s.words if _norm(w.word)]
        ops = difflib.SequenceMatcher(None, [_norm(t) for t in toks], [x[2] for x in o], autojunk=False).get_opcodes()
        return o, max([i2 - i1 - (j2 - j1) for op, i1, i2, j1, j2 in ops if op in ("delete", "replace")] or [0])
    oidas, falta = oye(1)
    if falta >= 4:                                  # 28-dic-2026: se saltó una frase entera («Y el 1 de enero la ley entra en vigor sola»)
        otra, falta2 = oye(5)
        if falta2 < falta:
            oidas = otra
    tt = [None] * len(toks)
    sm = difflib.SequenceMatcher(None, [_norm(t) for t in toks], [o[2] for o in oidas], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                tt[i1 + k] = oidas[j1 + k][:2]
        elif op == "replace":                       # Whisper oyo otra cosa ("vice secretaria"): se reparte su tramo
            _reparte(tt, toks, i1, i2, oidas[j1][0], oidas[j2 - 1][1])
    # palabras que Whisper no oyo: se reparten en el hueco entre sus vecinas
    k = 0
    while k < len(toks):
        if tt[k] is not None:
            k += 1
            continue
        f = k
        while f < len(toks) and tt[f] is None:
            f += 1
        ini = tt[k - 1][1] if k else 0.0
        fin = tt[f][0] if f < len(toks) else (oidas[-1][1] if oidas else ini + 0.3 * (f - k))
        _reparte(tt, toks, k, f, ini, max(fin, ini + 0.05 * (f - k)))
        k = f
    return [(a, b, w) for (a, b), w in zip(tt, toks)]


def _reparte(tt, toks, i1, i2, ini, fin):
    pesos = [max(1, len(_norm(t))) for t in toks[i1:i2]]
    paso, t = (fin - ini) / sum(pesos), ini
    for k, p in zip(range(i1, i2), pesos):
        tt[k] = (t, t + paso * p)
        t += paso * p


def silabas(w):
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower()))) if re.search(r"\w", w) else 0


def ritmo_de(pal, hueco_max=0.15):
    """Sílabas por segundo de habla (sin contar las pausas de más de hueco_max s). None si es muy corto para medir."""
    pal = [p for p in pal if silabas(p[2])]
    if len(pal) < 3:
        return None
    habla = sum(b - a for a, b, _ in pal) + sum(min(pal[i + 1][0] - pal[i][1], hueco_max) for i in range(len(pal) - 1)
                                              if pal[i + 1][0] - pal[i][1] > 0)
    sil = sum(silabas(p[2]) for p in pal)
    return sil / habla if habla > 0.3 else None


def a_silencios(x, sr, pal, umbral_db=-38):
    """Protege el recorte de pausas (pausas.naturaliza) cuando los tiempos vienen de Whisper: no toca ningun tiempo
    salvo en los huecos que se van a recortar, y ahi solo si el tramo que se quitaria tiene sonido. En ese caso encaja
    el corte en el silencio real mas largo del hueco, o anula el hueco si no hay silencio."""
    mono = np.abs(x).mean(axis=1) if x.ndim > 1 else np.abs(x)
    ven = int(0.01 * sr)
    n = len(mono) // ven
    rms = np.sqrt((mono[:n * ven].reshape(n, ven) ** 2).mean(axis=1) + 1e-9)
    silencio = 20 * np.log10(rms / 32768) < umbral_db
    out = list(pal)
    for k in range(len(out) - 1):
        a, b, w = out[k]
        a2, b2, w2 = out[k + 1]
        objetivo = PAUSA if w.rstrip()[-1:] in ".?!:" or a2 - b > 0.5 else COMA     # la misma regla que naturaliza
        if a2 - b <= objetivo + 0.05:
            continue                                # aqui no se recorta nada
        c0, c1 = int((b + 0.12) * 100), int((a2 - 0.05) * 100)          # lo que naturaliza podria quitar
        if c1 <= c0 or silencio[c0:c1].all():
            continue                                # todo silencio: los tiempos se quedan como estan
        lo, hi = int(b * 100), int(a2 * 100)
        mejor, ini_r = (0, 0), None
        for i, s in enumerate(list(silencio[lo:hi]) + [False]):
            if s and ini_r is None:
                ini_r = i
            elif not s and ini_r is not None:
                if i - ini_r > mejor[1] - mejor[0]:
                    mejor = (ini_r, i)
                ini_r = None
        if mejor[1] - mejor[0] < 10:                # menos de 0,1 s de silencio: sin hueco, no se corta
            m = (b + a2) / 2
            out[k], out[k + 1] = (a, max(a, m), w), (min(b2, m), b2, w2)
            continue
        s0, s1 = (lo + mejor[0]) / 100, (lo + mejor[1]) / 100
        out[k], out[k + 1] = (a, max(a, s0 - 0.12), w), (min(b2, s1 + 0.05), b2, w2)
    return out


CACHE = Path(__file__).parent / "cache" / "voz"


def locuta(pasos, tono_seccion, wav_salida, modo="plano", cola=0.7):
    """Igual que _locuta, pero guarda el resultado: si el texto y los ajustes no cambian (por ejemplo, al volver a
    renderizar tras una correccion de otro bloque), no se vuelve a sintetizar."""
    import hashlib
    import json
    import shutil
    # 21-nov-2026: la clave ya no lleva el código entero (cualquier cambio regrababa TODO, también las tomas aprobadas):
    # lleva la config, VERSION_VOZ y las palabras del diccionario que salen en el texto.
    clave = clave_de(pasos, tono_seccion, modo, cola)
    wav_c, meta_c = CACHE / f"{clave}.wav", CACHE / f"{clave}.json"
    if wav_c.exists() and meta_c.exists() and motor() == "gemini":
        global _GEMINI_USADA
        _GEMINI_USADA = True
    if motor() == "gemini" and not (wav_c.exists() and meta_c.exists()):
        for espera in (0, 60, 180, 300):           # 13-dic-2026: cuota o saturación de Gemini: se espera y se reintenta
            time.sleep(espera)
            try:
                r = _guarda(clave, *_locuta(pasos, tono_seccion, wav_salida, modo, cola), wav_salida)
                _GEMINI_USADA = True
                return r
            except Exception as e:
                error = f"{type(e).__name__}: {e}"
                print(f"  AVISO voz: Gemini no ha podido ({error[:160]})", file=sys.stderr)
        if _GEMINI_USADA:                          # el vídeo ya lleva trozos con Orus: nunca dos voces en el mismo vídeo
            raise RuntimeError(f"Gemini no responde a mitad del vídeo (no se mezclan voces): {error[:160]}")
        global _MOTOR
        print("  AVISO voz: se usa Tristán para todo este vídeo", file=sys.stderr)
        try:
            import notifica
            notifica.aviso(time.strftime("%Y-%m-%d"), "Voz: Gemini no responde; este vídeo sale con la voz de reserva (Tristán).")
        except Exception:
            pass
        _MOTOR = None
        import os
        os.environ["EH_VOZ_GEMINI"] = "0"
        return locuta(pasos, tono_seccion, wav_salida, modo, cola)
    if wav_c.exists() and meta_c.exists():
        shutil.copyfile(wav_c, wav_salida)
        m = json.loads(meta_c.read_text(encoding="utf-8"))
        return [tuple(x) for x in m["palabras"]], m["dur"]
    # 15-dic-2026 (Short de Laporta): Tristán HD con temperatura 1,5 se saltó una frase entera («pagaría un millón…
    # su trabajo»): Whisper las coloca todas en 0,2 s. Si hay palabras «comidas», la toma se repite (hasta 3 veces).
    for intento in range(3):
        pal, dur = _locuta(pasos, tono_seccion, wav_salida, modo, cola)
        comidas = palabras_comidas(pal)
        if not comidas:
            break
        print(f"  AVISO voz: se ha comido «{comidas[:80]}»; se repite la toma ({intento + 1}/3)", file=sys.stderr)
    return _guarda(clave, pal, dur, wav_salida)


def palabras_comidas(pal, minimo=4, dur_min=0.035):
    """Texto de la racha más larga de `minimo` o más palabras seguidas que duran menos de `dur_min` s cada una (la voz
    se las ha saltado y Whisper las ha amontonado). Vacío si no hay."""
    racha, peor = [], []
    for a, b, w in pal:
        if b - a < dur_min and re.search(r"\w", str(w)):
            racha.append(str(w))
            if len(racha) > len(peor):
                peor = list(racha)
        else:
            racha = []
    return " ".join(peor) if len(peor) >= minimo else ""


def _guarda(clave, palabras, dur, wav_salida):
    import json
    import shutil
    CACHE.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(wav_salida, CACHE / f"{clave}.wav")
    (CACHE / f"{clave}.json").write_text(json.dumps({"palabras": [(float(a), float(b), w) for a, b, w in palabras],
                                                     "dur": float(dur)}, ensure_ascii=False), encoding="utf-8")
    return palabras, dur


# 13-dic-2026 (el usuario, tras oír tres voces de Gemini frente a Tristán: «Orus es la mejor»): voz de Gemini TTS, en la
# capa gratuita (las dos claves de gem.py), con dirección de actor en el propio encargo.
GEMINI_MODELO = "gemini-3.8-flash-tts"
# 13-dic-2026 (el usuario: «quiero seguridad de que la voz va a ser siempre la misma»): modo estable. Con temperatura baja
# y semilla fija, el mismo texto sale casi igual (medido: misma duración, ±0,01 s; sin ellas, hasta 10 s de diferencia).
# Y el texto se pide en trozos de como mucho GEMINI_TROZO palabras (el tamaño de la muestra aprobada, el 8-0 entero).
GEMINI_TEMP, GEMINI_SEMILLA, GEMINI_TROZO = 0.2, 47, 130
GEMINI_VOZ = "Orus"
# 13-dic-2026 (el usuario: «Quiero esta voz siempre. Orus (firme). Dirigida con: acento de Madrid, sorna e incredulidad,
# pausas antes de los remates. Quita el acento murciano»). Es EXACTAMENTE el encargo de esa muestra: no se toca sin prueba
# de oído. Sustituye al «murciano suave» (la lectura entera no sonaba como la muestra).
GEMINI_DIR = ("Lee como un presentador deportivo de televisión de Madrid, España, con acento castellano peninsular "
              "(nada de acento latinoamericano: ceceo/distinción de la z y la c, «vosotros»). Tono de sorna e incredulidad, "
              "irónico y afilado, como quien no se cree lo que está contando; ritmo ágil de Short, con pausas dramáticas "
              "antes de los remates y énfasis en las cifras. Texto:\n\n")


def _gemini_wav(texto, wav):
    """Pide la voz a Gemini TTS y la escribe en wav (tal como llega: WAV o PCM de 24 kHz)."""
    import base64
    import gem
    import wave as _w
    error = ""
    for intento in range(3):
        for k in gem._claves():
            body = {"contents": [{"parts": [{"text": GEMINI_DIR + texto}]}],
                    "generationConfig": {"responseModalities": ["AUDIO"], "temperature": GEMINI_TEMP, "seed": GEMINI_SEMILLA,
                                         "speechConfig": {
                        "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": GEMINI_VOZ}}}}}
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODELO}:generateContent",
                                  params={"key": k}, json=body, timeout=300)
                if not r.ok:
                    error = f"{r.status_code} {r.text[:120]}"
                    continue
                d = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
                raw = base64.b64decode(d["data"])
                if raw[:4] == b"RIFF":
                    Path(wav).write_bytes(raw)
                else:
                    with _w.open(str(wav), "wb") as w:
                        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(raw)
                return
            except (requests.RequestException, KeyError, IndexError, ValueError) as e:
                error = type(e).__name__
        time.sleep((5, 20, 0)[intento])
    raise RuntimeError(f"Gemini no ha generado la voz: {error}")


def _texto_gemini(texto):
    """Lo que se le escribe distinto a la voz (ESCRIBE: «Gaspár», «Rácin»), solo si no cambia el número de palabras
    (los tiempos de cada palabra se sacan del texto original)."""
    for pal, alias in ESCRIBE.items():
        if len(str(alias).split()) == len(pal.split()):
            texto = re.sub(r"(?<![\wÁÉÍÓÚÑáéíóúñ])" + re.escape(pal) + r"(?![\wÁÉÍÓÚÑáéíóúñ])", str(alias), texto)
    return texto


def _locuta_gemini(pasos, wav_salida, cola):
    texto = " ".join(p["di"] for p in pasos)
    wav_salida = Path(wav_salida)
    crudo, w48 = Path(f"{wav_salida}.gem.wav"), Path(f"{wav_salida}.48.wav")
    # trozos de como mucho GEMINI_TROZO palabras, partidos por frases; se unen con una pausa corta de locutor
    frs, trozos, cur = re.split(r"(?<=[.?!…])\s+", _texto_gemini(texto)), [], []
    for f_ in frs:
        if cur and len(" ".join(cur + [f_]).split()) > GEMINI_TROZO:
            trozos.append(" ".join(cur)); cur = []
        cur.append(f_)
    if cur:
        trozos.append(" ".join(cur))
    partes = []
    for i_, t_ in enumerate(trozos):
        w_ = Path(f"{wav_salida}.gem{i_}.wav")
        _gemini_wav(t_, w_)
        partes.append(w_)
    filtro = "".join(f"[{i_}:a]aresample=48000,aformat=channel_layouts=stereo[a{i_}];" for i_ in range(len(partes)))
    pausa_ = "".join(f"[a{i_}]" + (f"apad=pad_dur=0.25[b{i_}];" if i_ + 1 < len(partes) else f"anull[b{i_}];")
                     for i_ in range(len(partes)))
    subprocess.run([V1.FF, "-y", "-loglevel", "error", *sum((["-i", str(w_)] for w_ in partes), []), "-filter_complex",
                    filtro + pausa_ + "".join(f"[b{i_}]" for i_ in range(len(partes))) +
                    f"concat=n={len(partes)}:v=0:a=1[o]", "-map", "[o]", str(w48)], check=True)
    for w_ in partes:
        w_.unlink(missing_ok=True)
    sr = 48000
    pal = a_silencios(pausas.lee(w48)[0], sr, alinea(w48, texto))
    v = ritmo_de(pal)
    if False and v and v < RITMO * 0.93:               # 13-dic-2026 (el usuario): Orus tal cual, sin acelerar
        f = min(1.3, RITMO / v)
        subprocess.run([V1.FF, "-y", "-loglevel", "error", "-i", str(crudo), "-af", f"atempo={f:.3f}", "-ar", "48000",
                        "-ac", "2", str(w48)], check=True)
        pal = a_silencios(pausas.lee(w48)[0], sr, alinea(w48, texto))
        print(f"  voz Gemini: {v:.1f} síl/s → ×{f:.2f}", file=sys.stderr)
    x, _ = pausas.lee(w48)
    ini = max(0.0, pal[0][0] - 0.05) if pal else 0.0
    fin = min(len(x) / sr, pal[-1][1] + 0.18) if pal else len(x) / sr
    x = x[int(ini * sr):int(fin * sr)]
    palabras = [(a - ini, b - ini, w) for a, b, w in pal]
    pausas.escribe(wav_salida, np.concatenate([x, np.zeros((int(cola * sr), 2), dtype=np.float32)]), sr)
    w48.unlink(missing_ok=True)
    return palabras, len(x) / sr + cola


def _locuta(pasos, tono_seccion, wav_salida, modo="plano", cola=0.7):
    """pasos: lista de {"di": ..., "entona"?: ...}. Escribe wav_salida (48 kHz estereo) y devuelve (palabras, duracion).
    modo: "plano" (ELEGIDO POR EL USUARIO: voz de la muestra 1 en todo, sin entonacion; solo pausas B), "seccion" (sobrios graves),
    "contexto" (cada frase con su registro) o "plano" (todo normal). cola: silencio al final de la seccion."""
    if motor() == "gemini":
        return _locuta_gemini(pasos, wav_salida, cola)
    wav_salida = Path(wav_salida)
    tmp = wav_salida.with_suffix("")
    trozos = []                                    # (texto, registro)
    k = 0
    for p in pasos:
        for f in frases(p["di"]):
            if modo == "contexto":
                r = registro(f, k, tono_seccion, p.get("entona"))
            elif modo == "seccion":
                r = "sobrio" if tono_seccion == "sobrio" else "normal"
            else:
                r = "normal"
            if trozos and trozos[-1][1] == r:
                trozos[-1] = (trozos[-1][0] + " " + f, r)
            else:
                trozos.append((f, r))
            k += 1
    azure = motor() == "azure"
    if azure:                                      # la voz HD no usa registros; trozos largos se parten por frases
        partidos = []
        exclama = re.compile(r"[?!][»\"”']*\.?$")       # 11-nov: preguntas y exclamaciones, en su propio trozo
        for txt, r in trozos:
            cur = ""
            fs = frases(txt)
            for i_f, f in enumerate(fs):
                aparte = bool(exclama.search(f.strip()))
                if LECTURA_ENTERA:                   # solo va aparte la pregunta del cierre
                    aparte = aparte and i_f + 1 < len(fs) and fs[i_f + 1].strip().startswith(CIERRE)
                if cur and f.strip().startswith(CIERRE):     # el cierre de los Shorts, siempre en su propio trozo
                    partidos.append((cur, r))
                    cur = ""
                if cur and (aparte or len(cur) + len(f) + 1 > AZURE_MAX):
                    partidos.append((cur, r))
                    cur = ""
                if aparte:                         # medido el 11-nov: dentro de un texto largo Tristán no sube el tono
                    partidos.append((f, r))        # al final de la pregunta; sola, sí (de 111 a 174 Hz)
                    continue
                cur = f"{cur} {f}".strip()
            if cur:
                partidos.append((cur, r))
        trozos = partidos
    k_cierre = next((j for j, (txt, _) in enumerate(trozos) if txt.strip().startswith(CIERRE)), None) if azure else None
    if k_cierre and trozos[k_cierre - 1][0].rstrip("»\"' ").endswith("?"):
        k_cierre -= 1                                 # la pregunta del final también es parte del cierre
    audio, palabras, t, sr = [], [], 0.0, 48000
    for j, (txt, r) in enumerate(trozos):
        mp3, wav = Path(f"{tmp}_{j}.mp3"), Path(f"{tmp}_{j}.wav")
        cierre = k_cierre is not None and j >= k_cierre
        if azure:
            _azure_mp3(txt, mp3, temp=AZURE_TEMP_CIERRE if cierre else None, vel="+0%" if cierre else None)
        else:
            pal = asyncio.run(_sintetiza(txt, r, mp3))
        subprocess.run([V1.FF, "-y", "-loglevel", "error", "-i", str(mp3), "-ar", str(sr), "-ac", "2", str(wav)], check=True)
        if azure:
            pal = a_silencios(pausas.lee(wav)[0], sr, alinea(wav, txt))
            v = ritmo_de(pal)
            if v and abs(v / RITMO - 1) > RITMO_TOL and not cierre and not LECTURA_ENTERA:   # va rápido o lento: otra vez
                pct = int(round(max(-30, min(30, (RITMO / v - 1) * 100))))
                _azure_mp3(txt, mp3, vel=f"{pct:+d}%")
                subprocess.run([V1.FF, "-y", "-loglevel", "error", "-i", str(mp3), "-ar", str(sr), "-ac", "2", str(wav)], check=True)
                pal2 = a_silencios(pausas.lee(wav)[0], sr, alinea(wav, txt))
                v2 = ritmo_de(pal2)
                print(f"  ritmo: «{txt[:40]}» iba a {v:.1f} síl/s, pedido a {pct:+d}% → {v2 or 0:.1f}", file=sys.stderr)
                if v2 and abs(v2 / RITMO - 1) > abs(v / RITMO - 1):    # salió peor: el primero
                    _azure_mp3(txt, mp3)
                    subprocess.run([V1.FF, "-y", "-loglevel", "error", "-i", str(mp3), "-ar", str(sr), "-ac", "2", str(wav)], check=True)
                    pal2 = a_silencios(pausas.lee(wav)[0], sr, alinea(wav, txt))
                pal = pal2
        if not azure:                              # 11-nov-2026 (voz 3b): con Azure, las pausas que marca Tristán, sin añadir
            pal, _ = pausas.naturaliza(wav, pal, PAUSA, COMA, sala=False)
        x, _ = pausas.lee(wav)
        # recorta el silencio del principio y del final del trozo y deja la pausa de locutor entre trozos
        ini = max(0.0, pal[0][0] - 0.05) if pal else 0.0
        fin = min(len(x) / sr, pal[-1][1] + 0.18) if pal else len(x) / sr
        x = x[int(ini * sr):int(fin * sr)]
        palabras += [(a - ini + t, b - ini + t, w) for a, b, w in pal]
        hueco = (0.22 if azure else PAUSA) if j + 1 < len(trozos) else cola   # 11-nov: entre trozos, 0,22 s
        if azure and LECTURA_ENTERA and j + 1 < len(trozos) and not (k_cierre is not None and j + 1 >= k_cierre):
            hueco = PAUSA                          # texto muy largo partido (más de AZURE_MAX): la pausa de un punto
        audio += [x, np.zeros((int(hueco * sr), 2), dtype=np.float32)]
        t += len(x) / sr + hueco
        mp3.unlink(missing_ok=True)
        wav.unlink(missing_ok=True)
    pausas.escribe(wav_salida, np.concatenate(audio), sr)
    if motor() == "azure":                             # 12-nov: filtro «radio» (quita el metálico, aplasta picos de volumen);
        tmpf = Path(f"{wav_salida}.radio.wav")          # el EQ/compresor/limitador no cambian la duración: los tiempos siguen valiendo
        r = subprocess.run([V1.FF, "-y", "-loglevel", "error", "-i", str(wav_salida), "-af", RADIO, str(tmpf)])
        if r.returncode == 0 and tmpf.exists():
            tmpf.replace(wav_salida)
    return palabras, t
