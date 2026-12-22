"""INFORME SEMANAL (10-nov-2026, petición del usuario): cada lunes, las estadísticas de los últimos 7 días
(analitica.py) y 5 conclusiones prácticas de Gemini (qué funcionó, qué no y qué cambiar), por Telegram.
Uso: python informe_semanal.py [días=7]"""
from __future__ import annotations

import subprocess
import sys

import analitica
import gem
import notifica

PROMPT = """Eres analista de un canal de YouTube de política española (Shorts diarios con cruces de declaraciones y un vídeo largo de 1:30; y su canal hermano de fútbol, Grada 47).
Con estas estadísticas, escribe en español, en lenguaje llano y sin tecnicismos, como mucho 12 líneas:
1) los 3 vídeos que mejor funcionaron y POR QUÉ (gancho, duración, % visto, me gusta, comentarios);
2) los 2 que peor y por qué;
3) 3 cambios concretos para la próxima semana (duración, tipo de gancho, preguntas, títulos, horas), apoyados en la
   tabla de RETENCIÓN: a los 3 s (gancho), a la mitad, al final, y la pérdida por tramo (presentador, cita, puente, cierre);
4) de los VÍDEOS LARGOS: en qué segundo y en qué pieza se va la gente y qué decía la voz ahí, y 1 cambio para el largo.
Ten en cuenta que los datos de los 2-3 últimos días aún no están completos (YouTube Analytics tarda).

ESTADÍSTICAS:
{datos}"""


def main(dias=7):
    out = analitica.main(dias)
    datos = out.read_text(encoding="utf-8")
    try:                                               # 23-nov-2026: retención por tramo (dónde se va la gente)
        import retencion
        datos += "\n\n" + retencion.main(14, 80)
    except Exception as e:
        print(f"(retención sin hacer: {type(e).__name__})")
    try:                                               # 17-dic-2026: también las lecciones de Grada 47 (su propio token)
        import subprocess
        subprocess.run([sys.executable, "-W", "ignore", "retencion.py", "14", "80", "futbol"], cwd=analitica.RAIZ, timeout=1800,
                       capture_output=True)
    except Exception as e:
        print(f"(retención de Grada 47 sin hacer: {type(e).__name__})")
    try:                                               # 22-dic-2026: dónde se va la gente en los LARGOS (los dos canales)
        import retencion_largo
        largos = retencion_largo.main(dias + 7)
        r_f = subprocess.run([sys.executable, "-W", "ignore", "retencion_largo.py", str(dias + 7), "futbol"],
                             cwd=analitica.RAIZ, timeout=1800, capture_output=True, text=True)
        largos += "\n\n" + (r_f.stdout or "")
        datos += "\n\n" + largos
    except Exception as e:
        largos = ""
        print(f"(retención de los largos sin hacer: {type(e).__name__})")
    conclusiones = gem.pide(PROMPT.format(datos=datos[:20000]), temperatura=0.3) or "(Gemini no ha respondido: solo las cifras)"
    tabla = [l for l in datos.splitlines() if l.startswith("| 20")]
    mejores = sorted(tabla, key=lambda l: -int((l.split("|")[4].strip() or "0")))[:5]
    txt = (f"📊 Informe semanal ({dias} días)\n\n{conclusiones}\n\nMás vistos:\n" +
           "\n".join("· " + " · ".join(c.strip() for c in l.split("|")[1:6]) for l in mejores))
    try:                                                # 2-dic-2026: el gasto de voz de Azure (uso_voz.py)
        import uso_voz
        txt += "\n\n" + uso_voz.texto_resumen()
    except Exception as e:
        print(f"(uso de voz sin hacer: {type(e).__name__})")
    tok, chat = notifica.credenciales()
    notifica.envia(f"https://api.telegram.org/bot{tok}", "sendMessage", data={"chat_id": chat, "text": txt[:4000]}, timeout=60)
    print(txt)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
