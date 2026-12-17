"""DATOS OFICIALES DEL DÍA (17-dic-2026, el usuario aprueba la mejora 4): cifras de fuentes oficiales y gratuitas para las
escenas de dato y para comprobar lo que dicen los políticos, con su fuente citable.
  - INE (API JSON pública): IPC, paro de la EPA y PIB, el último dato publicado de cada uno;
  - BOE (API de datos abiertos): disposiciones generales (sección I) y nombramientos y ceses (sección II.A) del día.
Escribe dia/<fecha>/datos_oficiales.md, que la jornada da al guionista y a la mesa con los ficheros comunes.
Un dato con más de 9 meses se descarta (p. ej. una serie del INE que dejó de publicarse al cambiar de base).
Pendiente: votaciones del Congreso (su web de datos abiertos se carga con JavaScript; no hay API directa).
Uso: python datos_oficiales.py <fecha>"""
from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

import requests

RAIZ = Path(__file__).parent
INE = "https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{}?nult=2"
# (serie, qué es, unidad). IPC290750 es la serie base 2025 (la IPC251856, base 2021, se dejó de publicar en dic-2025)
SERIES = [("IPC290750", "IPC, variación anual (inflación)", "%"),
          ("EPA452434", "Tasa de paro (EPA)", "%"),
          ("CNTR6597", "PIB trimestral, ajustado, a precios corrientes", "millones de euros")]
TRIM = {19: "1.er trimestre", 20: "2.º trimestre", 21: "3.er trimestre", 22: "4.º trimestre"}
MESES = ["", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre",
         "diciembre"]


def _periodo(x):
    p, a = x.get("FK_Periodo"), x.get("Anyo")
    if p in TRIM:
        return f"{TRIM[p]} de {a}", dt.date(a, (p - 19) * 3 + 3, 28)
    if isinstance(p, int) and 1 <= p <= 12:
        return f"{MESES[p]} de {a}", dt.date(a, p, 28)
    return str(a), dt.date(a, 12, 28)


def ine(hoy):
    out = []
    for cod, que, uni in SERIES:
        try:
            d = requests.get(INE.format(cod), timeout=30).json()   # con un User-Agent propio el INE responde 403
            datos = [x for x in d.get("Data", []) if x.get("Valor") is not None]
            x = datos[-1]
            per, fin = _periodo(x)
            if (hoy - fin).days > 270:
                out.append(f"- {que}: sin dato reciente (el último es de {per}; la serie puede haber cambiado)")
                continue
            v = f"{x['Valor']:,.0f}".replace(",", ".") if uni != "%" else \
                f"{x['Valor']:.1f}".replace(".", ",")
            ant = ""
            if len(datos) > 1:
                pa, _ = _periodo(datos[-2])
                va = f"{datos[-2]['Valor']:.1f}".replace(".", ",") if uni == "%" else \
                    f"{datos[-2]['Valor']:,.0f}".replace(",", ".")
                ant = f" (antes, {pa}: {va} {uni})"
            out.append(f"- {que}: **{v} {uni}** en {per}{ant}. Fuente: INE, serie {cod}")
        except Exception as e:
            out.append(f"- {que}: sin dato ({type(e).__name__})")
    return out


def boe(fecha):
    try:
        r = requests.get(f"https://www.boe.es/datosabiertos/api/boe/sumario/{fecha.replace('-', '')}",
                         headers={"Accept": "application/json"}, timeout=30)
        if not r.ok:
            return [f"- Sin BOE para {fecha} (HTTP {r.status_code}: festivo o domingo)"]
        lista = lambda x: x if isinstance(x, list) else [x] if x else []
        out = []
        for diario in lista(r.json()["data"]["sumario"].get("diario")):
            for sec in lista(diario.get("seccion")):
                if sec.get("codigo") not in ("1", "2A"):
                    continue
                titulo_sec = "Disposiciones generales" if sec.get("codigo") == "1" else "Nombramientos y ceses de altos cargos"
                items = []
                for dep in lista(sec.get("departamento")):
                    for ep in lista(dep.get("epigrafe")) or [dep]:
                        for it in lista(ep.get("item")):
                            # en nombramientos, solo los altos cargos (Reales Decretos), no plazas de funcionarios
                            if sec.get("codigo") == "2A" and not it.get("titulo", "").startswith("Real Decreto"):
                                continue
                            items.append(f"  - {dep.get('nombre', '')[:40]}: {it.get('titulo', '')[:220]} "
                                         f"({it.get('identificador', '')})")
                if not items:
                    continue
                out.append(f"- **{titulo_sec}** ({len(items)}):")
                out += items[:25] + ([f"  - … y {len(items) - 25} más"] if len(items) > 25 else [])
        return out or [f"- El BOE de {fecha} no trae disposiciones generales ni nombramientos"]
    except Exception as e:
        return [f"- BOE sin leer ({type(e).__name__})"]


def main(fecha):
    dia = RAIZ / "dia" / fecha
    f = fecha[:10]
    hoy = dt.date.fromisoformat(f)
    md = [f"# Datos oficiales ({f})", "",
          "Cifras oficiales para las escenas de dato y para contrastar lo que dicen los políticos. Si se usan, la fuente "
          "es la que se indica (INE, BOE), con su fecha. Solo valen si tocan la noticia: no se meten por meterlas.", "",
          "## INE: últimos datos publicados", *ine(hoy), "", f"## BOE del {f}", *boe(f), ""]
    dia.mkdir(parents=True, exist_ok=True)
    (dia / "datos_oficiales.md").write_text("\n".join(md), encoding="utf-8")
    print(f"datos oficiales -> {dia / 'datos_oficiales.md'}")


if __name__ == "__main__":
    main(sys.argv[1])
