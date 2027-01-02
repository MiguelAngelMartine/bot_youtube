"""CANDADO Y CONTADOR DE GASTO EN GOOGLE CLOUD (2-ene-2027): las imágenes de Vertex costaron unos 35 € + IVA en diciembre creyendo que eran gratis.
Nada que cobre Google se genera sin permiso expreso del usuario para ese caso: EH_GOOGLE_PAGO=1 delante de la orden.
Cada voz apunta lo que ha gastado de verdad (los tokens que devuelve Google por su tarifa, con IVA y sin descuentos) en archivo/gasto_google.tsv.
Al llegar al máximo del vídeo (EH_GASTO_MAX, 0,30 € si no se dice otro) se para.
  python pago_google.py            -> lo gastado en cada vídeo"""
import os,sys,threading,time
from collections import defaultdict
from pathlib import Path
F=Path(__file__).resolve().parent/"archivo/gasto_google.tsv";_L=threading.Lock()
# $ por millón de tokens (entrada de texto, salida de audio): cloud.google.com/text-to-speech/pricing, 2-ene-2027
TARIFA={"gemini-2.5-pro-tts":(1,20),"gemini-2.5-flash-tts":(.5,10)}
EUR=.90*1.21   # cambio prudente e IVA
video=lambda:os.environ.get("EH_VIDEO","sin nombre")
def filas():return [l.split("\t") for l in F.read_text(encoding="utf-8").splitlines()[1:]] if F.exists() else []
def gastado(v=None):return sum(float(f[5]) for f in filas() if f[1]==(v or video()))
def exige(que):
    if os.environ.get("EH_GOOGLE_PAGO")!="1":raise RuntimeError(f"Google cobra por esto ({que}): hace falta el permiso del usuario (EH_GOOGLE_PAGO=1)")
    m=float(os.environ.get("EH_GASTO_MAX",".30"));g=gastado()
    if g>=m:raise RuntimeError(f"Máximo de gasto alcanzado en «{video()}»: {g:.3f} € de {m:.2f} €")
def apunta(modelo,uso):
    """uso: usageMetadata de la respuesta de Google. Se apunta aunque la toma no valga, porque también se cobra."""
    e,s=int((uso or {}).get("promptTokenCount") or 0),int((uso or {}).get("candidatesTokenCount") or 0)
    if not e+s:return
    a,b=TARIFA.get(modelo,(1,20));c=(e*a+s*b)/1e6*EUR
    with _L:
        nuevo=not F.exists()
        with F.open("a",encoding="utf-8") as f:
            if nuevo:f.write("fecha\tvideo\tmodelo\ttokens_entrada\ttokens_salida\teuros_con_iva\n")
            f.write(f"{time.strftime('%F %T')}\t{video()}\t{modelo}\t{e}\t{s}\t{c:.6f}\n")
if __name__=="__main__":
    T=defaultdict(lambda:[0,0.])
    for f in filas():T[f[1]][0]+=1;T[f[1]][1]+=float(f[5])
    for v,(n,c) in sorted(T.items()):print(f"{v}: {c:.3f} € con IVA, {n} tomas")
    print(f"Total: {sum(c for _,c in T.values()):.3f} €" if T else "Todavía no hay gasto apuntado")
