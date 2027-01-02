"""CANDADO DE GASTO EN GOOGLE CLOUD (2-ene-2027): las imágenes de Vertex costaron unos 35 € + IVA en diciembre creyendo que eran gratis.
Nada que cobre Google se genera sin permiso expreso del usuario para ese caso: EH_GOOGLE_PAGO=1 delante de la orden."""
import os
def exige(que):
    if os.environ.get("EH_GOOGLE_PAGO")!="1":raise RuntimeError(f"Google cobra por esto ({que}): hace falta el permiso del usuario (EH_GOOGLE_PAGO=1)")
