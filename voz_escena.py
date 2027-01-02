"""VOCES DE UNA ESCENA INTERPRETADA (1-ene-2027, NORMAS §6 «La noticia interpretada»): el presentador con Tristán y cada personaje con su voz de Gemini (gratis).
  python voz_escena.py <carpeta del día> <n> [variante]   lee shorts/escena_N.json -> shorts/escena_N_<variante>.wav/.mp3/.json (tiempos de cada palabra)
escena_N.json: {"personajes": {"VIAJERO": {"voz": "Algenib", "dir": {"suave": "…", "marcado": "…"}, "semilla": 47}}, "pausa": .2,
 "lineas": [{"quien", "di" (lo que se lee en pantalla), "suena": {"marcado": "como se le escribe a la voz"}, "tono": "…", "pausa": .2, "semilla": 3}]}"""
import hashlib,json,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np,soundfile as sf
import voz
R=Path(__file__).parent;FF="/home/miguel/animacion/bin/ffmpeg";SR=48000;CA=R/"cache/voz_escena";MODELOS=("gemini-2.5-pro-tts","gemini-2.5-flash-tts")
def _nivel(wav):
    """Sin silencios a los lados y al mismo volumen que las demás."""
    import pyloudnorm as pl
    x,sr=sf.read(wav);x=x.mean(1) if x.ndim>1 else x
    if sr!=SR:import librosa;x=librosa.resample(x,orig_sr=sr,target_sr=SR)
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,"same"));k=np.where(e>10**(-42/20))[0];x=x[max(0,k[0]-1500):k[-1]+3500];y=np.concatenate([x]*(1+int(SR*.5/len(x)))) if len(x)<SR*.5 else x
    return x*10**((-19-pl.Meter(SR,block_size=.2).integrated_loudness(y))/20)
def _de(p,var):
    """Los datos del personaje en esa variante: cualquiera (voz, dir, vel, semilla…) puede ser uno fijo o {variante: valor}."""
    return p and {k:v if not isinstance(v,dict) else v.get(var) or next(iter(v.values())) for k,v in p.items()}
def linea(l,P,var):
    CA.mkdir(parents=True,exist_ok=True);p=_de(P.get(l["quien"]),var)
    if not p:
        k=CA/(hashlib.md5(("tristan"+l["di"]).encode()).hexdigest()+".wav")
        if not k.exists():voz.locuta([{"di":l["di"]}],"normal",k,cola=0.0)
        return k
    d=p["dir"];t=(l.get("suena") or {}).get(var,l["di"]);s=l.get("semilla",p.get("semilla",47))
    q=f"Lee como {d}, en tono {l.get('tono','natural')}. Texto:\n\n";k=CA/(hashlib.md5(f"{p['voz']}|{q}|{t}|{s}|{p.get('temp',.6)}{'|'+p['idioma'] if p.get('idioma') else ''}".encode()).hexdigest()+".wav")
    for v in range(4):   # a veces lee en alto las instrucciones: una toma demasiado larga o vacía no vale
        if not k.exists():_gem(q+t,p["voz"],s+v,p.get("temp",.6),k,p.get("idioma"))
        d=sf.info(k).duration
        if .3<d<l.get("max",len(t.split())*.62+2.2):break   # "max" en la frase: cuentas con pausas
        print("  toma descartada",round(d,1),"s:",l["di"][:30],flush=True);k.unlink()
    else:raise RuntimeError("ninguna toma vale: "+l["di"])
    return k
def _gem(texto,nombre,semilla,temp,wav,idioma=None):
    """Gemini TTS en Vertex, DE PAGO (céntimos por vídeo, ver pago_google.py; la API gratis solo da 10 tomas al día)."""
    import base64,time,requests
    import pago_google;pago_google.exige("voz, céntimos por cuento","voz")
    kv=dict(q.split("=",1) for q in (R/".env").read_text(encoding="utf-8").splitlines() if "=" in q and not q.startswith("#"));e=""
    for i in range(6):
        for m in MODELOS:
            r=requests.post(f"https://aiplatform.googleapis.com/v1/projects/{kv['VERTEX_PROYECTO'].strip()}/locations/global/publishers/google/models/{m}:generateContent",params={"key":kv["VERTEX_API_KEY"].strip()},timeout=90,json={"contents":[{"role":"user","parts":[{"text":texto}]}],"generationConfig":{"responseModalities":["AUDIO"],"temperature":temp,"seed":semilla,"speechConfig":{**({"languageCode":idioma} if idioma else {}),"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":nombre}}}}})
            if r.status_code==200:   # lo que cuesta de verdad
                try:u=r.json().get("usageMetadata")
                except ValueError:u=None
                pago_google.apunta(m,u)
            try:b=base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            except (KeyError,IndexError,ValueError,TypeError):e=f"{m} {r.status_code}";continue
            if b[:4]==b"RIFF":Path(wav).write_bytes(b)
            else:sf.write(wav,np.frombuffer(b,"<i2"),24000)
            return
        time.sleep(8)
    raise RuntimeError(f"Gemini no da la voz ({e})")
def main(carpeta,n,var="normal"):
    S=R/"dia"/carpeta/"shorts";J=json.loads((S/f"escena_{n}.json").read_text(encoding="utf-8"));L=J["lineas"];P=J["personajes"]
    T=[linea(l,P,var) for l in L if l["quien"] not in P]   # Tristán, de uno en uno
    with ThreadPoolExecutor(3) as ex:W=list(ex.map(lambda l:linea(l,P,var),L))
    X=[];t=0;M=[]
    for l,w in zip(L,W):
        p=_de(P.get(l["quien"],{}),var);x=_nivel(w)
        if p.get("limpio") and p.get("semitonos"):   # sube el tono sin rubberband, que dejaba un sonido metálico (Nico, 1-ene-2027); dura un poco menos
            import librosa;x=librosa.resample(x,orig_sr=int(SR*2**(p["semitonos"]/12)),target_sr=SR);p={**p,"semitonos":0}
        if p.get("semitonos") or p.get("vel"):   # voz más grave o más ágil, para distinguir a los personajes
            sf.write(CA/"_a.wav",x,SR);subprocess.run([FF,"-y","-loglevel","error","-i",str(CA/"_a.wav"),"-af",f"rubberband=pitch={2**(p.get('semitonos',0)/12):.4f}:tempo={p.get('vel',1)}:pitchq=quality:formant=shifted",str(CA/"_b.wav")],check=True);x=sf.read(CA/"_b.wav")[0]
        M.append({"quien":l["quien"],"di":l["di"],"t0":round(t,3),"t1":round(t+len(x)/SR,3)});z=np.zeros(int(l.get("pausa",J.get("pausa",.2))*SR));X+=[x,z];t+=(len(x)+len(z))/SR
    x=np.concatenate(X[:-1]);o=S/f"escena_{n}_{var}";sf.write(f"{o}.wav",np.stack([x,x],1)*min(1,.89/abs(x).max()),SR);Path(f"{o}.json").write_text(json.dumps(M,ensure_ascii=False,indent=1),encoding="utf-8")
    subprocess.run([FF,"-y","-loglevel","error","-i",f"{o}.wav","-b:a","160k",f"{o}.mp3"],check=True);print(f"{o}.mp3",round(len(x)/SR,1),"s");[print(f"  {m['t0']:5.1f}-{m['t1']:5.1f} {m['quien']}: {m['di']}") for m in M]
if __name__=="__main__":main(*sys.argv[1:4])
