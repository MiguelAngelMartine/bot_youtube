"""USO DE LA VOZ DE AZURE (2-dic-2026, el usuario: «¿puedes vigilar el gasto y si gasta del uso gratuito o del pago por
uso?», tras caducar el crédito gratuito de Azure y pasar la cuenta a pago por uso).
Cada vez que Azure lee algo se apunta en archivo/uso_voz.tsv: fecha, voz y caracteres (Azure cobra por caracteres; las
etiquetas SSML no cuentan, así que se apunta el texto leído). Reglas de Azure (página de precios, dic-2026):
  - voces neuronales normales: 0,5 millones de caracteres GRATIS al mes; lo que pase, a pago por uso;
  - voces HD (Tristán «DragonHD»): fuera de la capa gratuita, TODO a pago por uso.
Avisa por Telegram al pasar el 50 %, 80 % y 100 % del gratuito y la primera vez de cada mes que se usa voz HD de pago.
El dinero real solo lo ve Azure: el presupuesto con aviso se pone en su portal (Administración de costos → Presupuestos).
Uso: python uso_voz.py   (resumen del mes)"""
import json
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).parent
REG = RAIZ / "archivo" / "uso_voz.tsv"
AVISOS = RAIZ / "archivo" / "uso_voz_avisos.json"
GRATIS_MES = 500_000
UMBRALES = (0.5, 0.8, 1.0)


def es_hd(voz):
    return "HD" in voz


def registra(voz, caracteres):
    try:
        nuevo = not REG.exists()
        with REG.open("a", encoding="utf-8") as f:
            if nuevo:
                f.write("fecha\tvoz\tcaracteres\n")
            f.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')}\t{voz}\t{int(caracteres)}\n")
        _vigila(voz)
    except Exception as e:                              # el contador nunca para un montaje
        print(f"(uso_voz: {type(e).__name__}: {e})", file=sys.stderr)


def resumen(mes=None):
    """{'mes', 'hd', 'normal', 'gratis_restante', 'pago'} en caracteres del mes (AAAA-MM)."""
    mes = mes or time.strftime("%Y-%m")
    hd = normal = 0
    if REG.exists():
        for l in REG.read_text(encoding="utf-8").splitlines()[1:]:
            p = l.split("\t")
            if len(p) == 3 and p[0].startswith(mes):
                if es_hd(p[1]):
                    hd += int(p[2])
                else:
                    normal += int(p[2])
    return {"mes": mes, "hd": hd, "normal": normal, "gratis_restante": max(0, GRATIS_MES - normal),
            "pago": hd + max(0, normal - GRATIS_MES)}


def _vigila(voz):
    r = resumen()
    av = json.loads(AVISOS.read_text(encoding="utf-8")) if AVISOS.exists() else {}
    hechos = set(av.get(r["mes"], []))
    msgs = []
    if es_hd(voz) and "hd" not in hechos:
        hechos.add("hd")
        msgs.append(f"🔊 Voz de Azure: este mes ({r['mes']}) se está usando Tristán HD, que va SIEMPRE a pago por uso "
                    f"(no entra en los 500.000 caracteres gratis). Te iré diciendo cuánto se lee.")
    for u in UMBRALES:
        clave = f"gratis_{int(u * 100)}"
        if r["normal"] >= GRATIS_MES * u and clave not in hechos:
            hechos.add(clave)
            msgs.append(f"🔊 Voz de Azure: llevamos {r['normal']:,} caracteres de voz normal este mes, el {int(u * 100)} % "
                        f"de los 500.000 gratis." + (" A partir de aquí se paga." if u >= 1 else "").replace(",", "."))
    if msgs:
        av[r["mes"]] = sorted(hechos)
        AVISOS.write_text(json.dumps(av, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            import notifica
            for m in msgs:
                notifica.aviso(time.strftime("%Y-%m-%d"), m)
        except (SystemExit, Exception) as e:
            print(f"(uso_voz, Telegram: {e})", file=sys.stderr)


def texto_resumen(mes=None):
    r = resumen(mes)
    f = lambda n: f"{n:,}".replace(",", ".")
    return (f"🔊 Voz de Azure en {r['mes']}: {f(r['hd'])} caracteres con Tristán HD (todo de pago) y {f(r['normal'])} con "
            f"voz normal ({f(r['gratis_restante'])} gratis por gastar). A pago por uso: {f(r['pago'])} caracteres.")


if __name__ == "__main__":
    print(texto_resumen(sys.argv[1] if len(sys.argv) > 1 else None))
