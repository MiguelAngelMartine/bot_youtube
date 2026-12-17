"""LISTAS DE REPRODUCCIÓN (23-nov-2026, el usuario aprueba la mejora 6: listas por duelo y personaje alargan la sesión, que
es lo que más premia YouTube, y posicionan en búsquedas). Al subir cada vídeo, subir.py lo añade a:
  - «Los cruces del día» (todos los Shorts) o «El resumen diario» (los largos);
  - la lista de cada político PRINCIPAL que sale («Pedro Sánchez: frases y cruces»).
Las listas son públicas; un vídeo privado o programado no se ve en ellas hasta que se publica. Ids en archivo/listas.json.
Cuota: crear una lista o añadir un vídeo cuesta 50 unidades (subir uno, 1.600).
17-dic-2026: Grada 47 tiene sus propias listas («Las polémicas del día», «El resumen de Grada 47» y una por personaje
principal), con su registro aparte en archivo/listas_futbol.json; antes subir.py se las saltaba («listas: RuntimeError»).
Uso: python listas.py ver [futbol]"""
from __future__ import annotations

import json
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).parent
REG = RAIZ / "archivo" / "listas.json"
REG_FUTBOL = RAIZ / "archivo" / "listas_futbol.json"
GENERALES_FUTBOL = {
    "shorts": ("Las polémicas del día · Grada 47",
               "Las polémicas del Real Madrid y del Barça cada día, con ironía y con las frases literales de quien las dice. "
               "#RealMadrid #Barça #Fútbol"),
    "largos": ("El resumen de Grada 47",
               "Las 3-4 polémicas del día del Madrid y del Barça en un resumen de 2 minutos. #RealMadrid #Barça #Fútbol"),
}
PRINCIPALES_FUTBOL = ["Florentino Pérez", "Joan Laporta", "Rafael Louzán", "Javier Tebas", "Luis Rubiales",
                      "José María Enríquez Negreira", "Vinícius Júnior", "Kylian Mbappé", "Lamine Yamal", "Hansi Flick",
                      "Xabi Alonso", "José Mourinho", "Deco", "Jude Bellingham", "Robert Lewandowski"]
GENERALES = {
    "shorts": ("Los cruces del día · El Hoyformativo",
               "Los cruces de declaraciones de la política española, cada día: frases literales y comprobadas, con quién "
               "las dice y a quién. #PolíticaEspañola"),
    "largos": ("El resumen diario · El Hoyformativo",
               "La política española en 2 minutos: lo más impactante del día y el cruce más duro. #PolíticaEspañola"),
}
# políticos con lista propia (los que más salen y más se buscan); el nombre, como lo busca la gente
PRINCIPALES = ["Pedro Sánchez", "Alberto Núñez Feijóo", "Santiago Abascal", "Isabel Díaz Ayuso", "Gabriel Rufián",
               "Yolanda Díaz", "Carles Puigdemont", "Miguel Tellado", "Ada Colau", "Irene Montero", "Ione Belarra",
               "Óscar Puente", "Félix Bolaños", "Cayetana Álvarez de Toledo", "Diana Morant", "Ester Muñoz",
               "Mariano Rajoy", "Pablo Iglesias", "Mónica García", "Juanma Moreno"]


def _n(t):
    t = unicodedata.normalize("NFKD", (t or "").lower())
    return "".join(c for c in t if not unicodedata.combining(c)).strip()


def _principal(nombre, canal=""):
    """El nombre de la lista de esa persona (por su apellido), o None si no es de las principales."""
    toks = _n(nombre).split()
    for p in (PRINCIPALES_FUTBOL if canal else PRINCIPALES):
        pt = _n(p).split()
        if toks and (toks == pt or toks[-1] == pt[-1] and (len(toks) == 1 or toks[0] == pt[0])):
            return p
    return None


def _reg(canal=""):
    r = REG_FUTBOL if canal else REG
    return json.loads(r.read_text(encoding="utf-8")) if r.exists() else {}


def _lista(yt, clave, titulo, desc, canal=""):
    reg = _reg(canal)
    if clave in reg:
        return reg[clave]
    r = yt.playlists().insert(part="snippet,status", body={
        "snippet": {"title": titulo[:150], "description": desc[:5000], "defaultLanguage": "es"},
        "status": {"privacyStatus": "public"}}).execute()
    reg[clave] = r["id"]
    (REG_FUTBOL if canal else REG).write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  lista nueva: {titulo}")
    return r["id"]


def anade(yt, video_id, tipo, personas=(), canal=""):
    """Añade el vídeo a su lista general y a la de cada persona principal que sale. Devuelve los títulos de las listas."""
    hechas = []
    titulo, desc = (GENERALES_FUTBOL if canal else GENERALES)["shorts" if tipo == "short" else "largos"]
    destinos = [(tipo, titulo, desc)]
    for p in dict.fromkeys(filter(None, (_principal(x, canal) for x in personas if isinstance(x, str)))):
        if canal:
            destinos.append((f"persona:{p}", f"{p}: polémicas y frases · Grada 47",
                             f"Las polémicas y las frases de {p}, literales y con su fuente, con la ironía de Grada 47. "
                             f"#Fútbol"))
        else:
            destinos.append((f"persona:{p}", f"{p}: frases y cruces · El Hoyformativo",
                             f"Las frases y los cruces de {p} en la campaña y la actualidad política, literales y con su "
                             f"fuente. #PolíticaEspañola"))
    for clave, t, d in destinos:
        try:
            pl = _lista(yt, clave, t, d, canal)
            yt.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": pl, "resourceId": {"kind": "youtube#video", "videoId": video_id}}}).execute()
            hechas.append(t)
        except Exception as e:                           # una lista que falla no para la subida
            print(f"  (lista «{t}» sin añadir: {type(e).__name__})")
    return hechas


if __name__ == "__main__":
    if sys.argv[1:2] == ["ver"]:
        print(json.dumps(_reg("futbol" if "futbol" in sys.argv[2:] else ""), ensure_ascii=False, indent=1))
