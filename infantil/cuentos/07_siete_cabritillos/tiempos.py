"""Reloj del cuento 7. RI-RF: farolillo del principio; CARA-FIN: el del final. Salen de la voz."""
import json
from pathlib import Path
_V=json.loads((Path(__file__).parent/"voz.json").read_text())
RI=round(_V[1]["t1"]+.45,2);RF=round(_V[2]["t0"]-.2,2);CARA=round(_V[-1]["t1"]+2.75,2);FIN=round(CARA+4.85,2)
