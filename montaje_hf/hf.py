"""MONTAJE NUEVO DE LOS SHORTS (27-dic-2026, el usuario: «que Opus 5.6 tome el mando en los vídeos de los dos canales»; estándar
visual, NORMAS §6). Opus 5.6 hace de DIRECTOR: escribe los planos de cada Short (montaje_hf/GUIA_DIRECTOR.md), los ve y los
corrige; este programa prepara las imágenes, comprueba las normas, genera el vídeo con HyperFrames y pone el sonido.

  python montaje_hf/hf.py monta    <fecha> <n>   todo: dirige, comprueba, genera shorts/short_N.mp4 (sale con 1 si no puede)
  python montaje_hf/hf.py prepara  <fecha> <n>   carpeta de trabajo shorts/hf_N con los tiempos de la voz y el catálogo
  python montaje_hf/hf.py prueba   <fecha> <n> [t1,t2,...]   fotogramas de los planos + lista de fallos
  python montaje_hf/hf.py genera   <fecha> <n>   solo el vídeo (planos ya hechos)"""
from __future__ import annotations
import json,math,os,re,shutil,subprocess,sys,time
from pathlib import Path
AQUI=Path(__file__).resolve().parent;RAIZ=AQUI.parent;sys.path.insert(0,str(RAIZ))
A=Path("/home/miguel/animacion");FF=str(A/"bin/ffmpeg");DIRECTOR="claude-opus-5-6"
MIN_PL,MAX_PL,MAX_TIT=7,11,4
def _env():
    e=dict(os.environ);L=f"{A}/libs/usr/lib/x86_64-linux-gnu:{A}/libs/lib/x86_64-linux-gnu"
    e.update(PATH=f"{A}/node/bin:{A}/bin:"+e.get("PATH",""),LD_LIBRARY_PATH=L,HYPERFRAMES_NO_TELEMETRY="1",DO_NOT_TRACK="1",HF_CHROME=str(next((Path.home()/".cache/hyperframes/chrome/chrome-headless-shell").glob("*/*/chrome-headless-shell"))));return e
class Short:
    def __init__(s,fecha,n):
        s.fecha,s.n,s.fut=fecha,str(n),fecha.endswith("-futbol");os.environ["EH_IMAGENES"]="futbol/imagenes" if s.fut else "Imagenes"
        s.sh=RAIZ/"dia"/fecha/"shorts";s.json=s.sh/f"short_{n}.json";s.S=json.loads(s.json.read_text(encoding="utf-8"));s.w=s.sh/f"hf_{n}"
    def voz(s):
        """La misma toma que voz_prueba.py (la que aprueba el usuario): sale de la caché."""
        if s.S.get("voz_unida"):   # 30-dic-2026: voz aprobada hecha uniendo tomas (voz_prueba.wav + sus tiempos): se usa tal cual
            import wave
            t=(s.sh/s.S["voz_unida"]).read_text(encoding="utf-8");shutil.copy(s.sh/"voz_prueba.wav",s.w/"voz.wav")
            with wave.open(str(s.w/"voz.wav")) as w:return json.loads(t[t.index("=")+1:t.index(",CFG=")]),w.getnframes()/w.getframerate()
        import voz,coletillas as COL
        voz.AZURE_TEMP=str(s.S.get("voz_temperatura") or voz.AZURE_TEMP);voz.SIN_COMAS=bool(s.S.get("voz_sin_comas"))
        pal,d=voz.locuta([{"di":COL.sin_exclamaciones(s.S["voz"])}],"normal",s.w/"voz.wav",cola=0.0)
        P=[[p[2],round(float(p[0]),2),round(float(p[1]),2)] for p in pal]
        return [[w,a,b,P[i+1][1] if i+1<len(P) else round(b+.4,2)] for i,(w,a,b) in enumerate(P)],float(d)
    def prepara(s):
        import presentador as P
        s.w.mkdir(exist_ok=True);(s.w/"img").mkdir(exist_ok=True);pal,d=s.voz();fin=round(d+1.6,2)
        cfg={"fin":fin,"kicker":(s.S.get("kicker") or "").upper()[:26],"canal":"G47" if s.fut else "EH","fuente":s.S.get("fuente_visible")}
        (s.w/"datos.js").write_text("const PAL="+json.dumps(pal,ensure_ascii=False)+",CFG="+json.dumps(cfg,ensure_ascii=False)+";",encoding="utf-8")
        fondos,_,pols=P.catalogo();nombres=sorted({" ".join(re.findall(r"[A-ZÁÉÍÓÚÑ][a-záéíóúñüç]+",re.sub(r"[-_]?\d+$","",f.stem.split("_")[0])) or [f.stem]) for v in pols.values() for f in v if "Siluetas" not in f.parts and "Roles" not in f.parts})
        poses=sorted({re.sub(r"^Presentador\d+_?","",f.stem).lower() for f in (RAIZ/os.environ["EH_IMAGENES"]/"Presentador").glob("Presentador*.png")}|{re.sub(r"^Presentador\d+_?","",f.stem).lower() for f in (RAIZ/"Imagenes/Presentador").glob("Presentador*.png")})
        (s.w/"material.md").write_text(f"# Short {s.n} · {s.fecha} · dura {fin} s\n\n## Voz con el segundo de cada palabra\n"+" ".join(f"{w}@{a}" for w,a,_,_ in pal)
          +"\n\n## Figuras que hay (para «figuras» de imagenes.json)\npresentador:<pose>, con pose = "+", ".join(poses)+"\n"+", ".join(nombres)+"\n\n## Fondos que hay (nombre EXACTO de fichero)\n"+"\n".join(f.name for f in fondos),encoding="utf-8")
        shutil.copy(RAIZ/("futbol/imagenes/Canal/Grada47_logo_perfil.png" if s.fut else "canal/logo_EH.png"),s.w/"img/logo.png");return fin
    # ---------- imágenes
    def imagenes(s):
        """Prepara lo que pide imagenes.json: fondos recortados en vertical y figuras con la cabeza del MISMO tamaño."""
        import cv2,numpy as np,presentador as P,imagen_fondo
        sys.path.insert(0,str(AQUI));import integra as IN;BG={}
        from PIL import Image,ImageFilter,ImageEnhance
        f=s.w/"imagenes.json";D=json.loads(f.read_text(encoding="utf-8"));fallos,I=[],{};_,_,pols=P.catalogo()
        for al,nom in (D.get("fondos") or {}).items():
            cx=.5
            if isinstance(nom,list):nom,cx=nom[0],float(nom[1])
            src=RAIZ/"Imagenes/Fondos"/nom
            if not src.exists() or imagen_fondo.vetado(nom):fallos.append(f"el fondo «{nom}» no existe o está vetado");continue
            i=Image.open(src).convert("RGB");c=i.resize((max(1,i.width//8),i.height//8)).convert("L");h=i.height;w=min(i.width,int(h*1600/2600));x=int(min(max(0,i.width*cx-w/2),i.width-w))
            i=i.crop((x,0,x+w,h)).resize((1600,2600),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,80,2));i=ImageEnhance.Brightness(i).enhance(.88);BG[al]=np.asarray(i).astype(np.float32)/255;Image.fromarray((IN.acabado(BG[al])*255).astype(np.uint8)).save(s.w/f"img/b_{al}.jpg",quality=92);I[al]={"src":f"img/b_{al}.jpg"}
        LUZ=D.get("luz") or {}
        for al,nom in (D.get("decorados") or {}).items():   # foto vertical hecha para ese plano (decorado.py): llena la pantalla
            src=RAIZ/"Imagenes/Decorados"/f"{nom}.png"
            if not src.exists():fallos.append(f"no existe el decorado «{nom}»");continue
            i=Image.open(src).convert("RGB").resize((1536,2731),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2));a=IN.acabado(np.asarray(i).astype(np.float32)/255);Image.fromarray((a*255).astype(np.uint8)).save(s.w/f"img/d_{al}.jpg",quality=92)
            I[al]={"src":f"img/d_{al}.jpg","dec":1};b=cv2.resize(a,(1311,2331),interpolation=cv2.INTER_AREA);BG[al]=cv2.copyMakeBorder(b,134,135,144,145,cv2.BORDER_REFLECT)
        yn=RAIZ/"cache/modelos/face_detection_yunet_2023mar.onnx"
        for al,nom in (D.get("figuras") or {}).items():
            cerca=nom.endswith("|cerca");entero=nom.endswith("|entero");nom=nom.split("|")[0];nom,_,foto=nom.partition("@");C=2 if cerca else 1   # «Nombre@foto»: otra foto suya de Imagenes/Libres; «|cerca»: primer plano; «|entero»: cuerpo entero
            if nom.startswith("presentador:"):
                pose=nom.split(":",1)[1].strip().lower();pose="manos_abiertas" if pose=="encoge_hombros" else pose;c=[q for b in (os.environ["EH_IMAGENES"],"Imagenes") for q in sorted((RAIZ/b/"Presentador").glob("Presentador*.png")) if re.sub(r"^Presentador\d+_?","",q.stem).lower()==pose]
                src,per=(c[0] if c else None),"presentador"
            elif nom.startswith("personaje:"):   # personaje inventado recortado (personaje.py), de Imagenes/Personajes
                q=RAIZ/"Imagenes/Personajes"/f"{nom.split(':',1)[1]}.png";src,per=(q if q.exists() else None),nom
            elif foto:
                src,per=RAIZ/"Imagenes/Libres"/f"{foto}.png",nom
                if not src.exists() or nom not in json.loads((src.parent/"creditos.json").read_text(encoding="utf-8")).get(foto,{}).get("persona",""):fallos.append(f"la foto «{foto}» no es de {nom} o no existe");continue
            else:src,per=P.figura_de(nom,pols,{}),nom
            if not src:fallos.append(f"no hay figura de «{nom}» en la biblioteca: no lo saques (la voz lo cuenta sobre un objeto o un documento)");continue
            i=(Image.open(src) if isinstance(src,(str,Path)) else src).convert("RGBA");m=lambda q:q.getchannel("A").point(lambda v:255 if v>128 else 0).getbbox()
            i=i.crop(m(i));g=Image.new("RGB",i.size,(128,128,128));g.paste(i,mask=i.getchannel("A"));a=np.asarray(g)[...,::-1].copy();k=min(1,1400/max(a.shape[:2]));a=cv2.resize(a,None,fx=k,fy=k)
            det=cv2.FaceDetectorYN.create(str(yn),"",(a.shape[1],a.shape[0]),.6);_,F=det.detect(a);cara=max(F,key=lambda q:q[2]*q[3]) if F is not None and len(F) else None
            if cara is None:   # escudo o institución: 620 px de ancho
                z=620/i.width;i=i.resize((620,max(1,int(i.height*z))),Image.LANCZOS);cx=i.width/2
            else:
                z=300*C/(cara[3]/k);w,h=int(i.width*z),int(i.height*z);cx=(cara[0]+cara[2]/2)/k*z;i=i.resize((w,h),Image.LANCZOS).crop((0,0,w,min(h,9999 if entero else 1560*C))).filter(ImageFilter.UnsharpMask(2,60 if C==1 else 15,2));b=m(i);i=i.crop((b[0],0,b[2],i.height));cx-=b[0]
            c=Image.new("RGBA",(i.width+300,i.height+150));c.paste(i,(150,150));arr=np.asarray(c).astype(np.float32)/255;cara_y=170*C if cara is not None else i.height/2
            I[al]={"w":c.width,"h":c.height,"cx":round(float(cx)+150,1),"py":130,"k":1,"cara":None if cara is None else [round(float(q),4) for q in [(cx+150-110*C)/c.width,(cara[1]/k*z+150)/c.height,(cx+150+110*C)/c.width,(cara[1]/k*z+150+300*C)/c.height]],"cerca":cerca,"persona":per,"en":{}}
            js=(s.w/"planos.js").read_text(encoding="utf-8") if (s.w/"planos.js").exists() else ""
            neutro=np.full((2600,1600,3),.16,np.float32)
            for fo,b in [("",neutro)]+list(BG.items()):   # una versión de la figura por fondo: su luz, su borde y su sombra
                if fo and not re.search(r"plano\([^{]*\{[^}]*fondo:\s*['\"]"+re.escape(fo)+r"['\"][\s\S]{0,2500}?persona\(\s*\w+\s*,\s*['\"]"+re.escape(al)+r"['\"]",js):continue
                n=f"img/f_{al}{'__'+fo if fo else ''}.png";Image.fromarray((np.clip(IN.integra(arr,b,cx+150,cara_y+150,cara is not None,C,LUZ.get(fo)),0,1)*255).astype(np.uint8)).save(s.w/n);I[al]["en"][fo]=n
            I[al]["src"]=I[al]["en"][""]
        for al,nom in (D.get("objetos") or {}).items():   # objetos fotográficos de Imagenes/Objetos, con la luz del fondo
            src=RAIZ/"Imagenes/Objetos"/f"{nom}.png"
            if not src.exists():fallos.append(f"no existe el objeto «{nom}»");continue
            i=Image.open(src).convert("RGBA");z=min(1100/max(i.size),2);i=i.resize((int(i.width*z),int(i.height*z)),Image.LANCZOS);c=Image.new("RGBA",(i.width+240,i.height+240));c.paste(i,(120,120))
            arr=np.asarray(c).astype(np.float32)/255;I[al]={"w":c.width,"h":c.height,"ow":i.width,"oh":i.height,"en":{}};js=(s.w/"planos.js").read_text(encoding="utf-8") if (s.w/"planos.js").exists() else ""
            for fo,b in [("",np.full((2600,1600,3),.16,np.float32))]+list(BG.items()):
                if fo and not re.search(r"plano\([^{]*\{[^}]*fondo:\s*['\"]"+re.escape(fo)+r"['\"][\s\S]{0,4000}?objeto\([^)]*?['\"]"+re.escape(al)+r"['\"]",js):continue
                n=f"img/o_{al}{'__'+fo if fo else ''}.png";Image.fromarray((np.clip(IN.integra(arr,b,c.width/2,c.height/2,False,1.0,LUZ.get(fo)),0,1)*255).astype(np.uint8)).save(s.w/n);I[al]["en"][fo]=n
            I[al]["src"]=I[al]["en"][""]
        s.IMG=I;return fallos
    def pagina(s):
        js=(s.w/"planos.js").read_text(encoding="utf-8");q=lambda n:(AQUI/n).read_text(encoding="utf-8")
        for n in("Bangers-Regular","Inter-Black","Inter-Bold","Inter-SemiBold","CourierPrime-Bold"):
            (s.w/"assets").mkdir(exist_ok=True);shutil.copy(RAIZ/"fuentes"/f"{n}.ttf",s.w/"assets")
        shutil.copy(A/"hf/superapp2/assets/gsap.min.js",s.w/"assets");cfg=json.loads(re.search(r"CFG=(\{.*?\});",(s.w/"datos.js").read_text(encoding="utf-8")).group(1))
        kik=f'<div id="kik">{cfg["kicker"]}</div>' if cfg["kicker"] else ""
        (s.w/"index.html").write_text(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920"><title>Short {s.n}</title><style>{q("motor.css")}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{cfg["fin"]}" data-fps="30" data-width="1080" data-height="1920"><div id="pelis"></div><div id="sub"></div><img id="logo" src="img/logo.png" alt="">{kik}<div id="bar"></div></div>
<script src="assets/gsap.min.js"></script><script src="datos.js"></script><script>const IMG={json.dumps(s.IMG,ensure_ascii=False)};
{q("motor.js")}</script><script>
try{{
{js}
}}catch(x){{INFO.errores.push('planos.js: '+(x.message||x));}}
_acaba();</script></body></html>''',encoding="utf-8");return cfg["fin"]
    # ---------- comprobación
    def prueba(s,ts="auto"):
        fallos=[]
        for n in("planos.js","imagenes.json"):
            if not (s.w/n).exists():return [f"falta {n}"],None
        js=(s.w/"planos.js").read_text(encoding="utf-8")
        if re.search(r"\b(fetch|XMLHttpRequest|WebSocket|import|require|eval|Function|setTimeout|setInterval|requestAnimationFrame|Date|Math\.random)\s*[(.]|https?://",js):fallos.append("planos.js: nada de red, temporizadores, Date ni Math.random (todo va en la línea de tiempo «tl»)")
        try:fallos+=s.imagenes()
        except (ValueError,KeyError,AttributeError) as e:return [f"imagenes.json no es válido: {e}"],None
        s.pagina();o=s.w/"prueba"
        if o.exists():shutil.rmtree(o)
        nm=AQUI/"node_modules"
        if not nm.exists():nm.symlink_to(A/"hf/node_modules")
        r=subprocess.run(["node",str(AQUI/"mira.mjs"),str(s.w),str(o),ts],env=_env(),capture_output=True,text=True,timeout=900)
        if not (o/"info.json").exists():return fallos+[f"no se puede abrir: {r.stderr[-300:]}"],None
        d=json.loads((o/"info.json").read_text(encoding="utf-8"));I=d["info"] or {};fallos+=d["errores"]+d["fallos"]
        if not d["errores"]:
            pl=I["planos"]
            mn=MIN_PL if pl[-1]["t1"]>24 else 5   # Shorts de menos de 24 s («Se leen mejor juntas»): 5 planos bastan
            if not mn<=len(pl)<=MAX_PL:fallos.append(f"{len(pl)} planos: tienen que ser 8-10 (de {mn} a {MAX_PL})")
            fallos+=[f"plano {p['n']}: dura {p['t1']-p['t0']:.1f} s; mínimo 1,6 s (júntalo con otro)" for p in pl if p["t1"]-p["t0"]<1.6]
            fallos+=[f"plano {p['n']}: dura {p['t1']-p['t0']:.1f} s; máximo 7 s (salvo una cita)" for p in pl if p["t1"]-p["t0"]>7 and not any(p["t0"]-.5<=json_t<=p["t1"] for json_t in [c[0] for c in I["calma"]])]
            if I["titulos"]>MAX_TIT:fallos.append(f"{I['titulos']} títulos grandes: 4 como mucho")
            if not (s.S.get("fuente_visible") or {}).get("texto"):fallos.append("falta «fuente_visible» en el JSON del Short (NORMAS §6): {\"texto\": \"BOE\", \"cuando\": \"palabras de la voz\"}")
            if I["golpes"]>1:fallos.append("más de un golpe de cámara: solo en el remate")
            if len(I["sonidos"])>45:fallos.append(f"{len(I['sonidos'])} efectos de sonido: demasiados")
            import prechequeo as PQ;N=PQ._n;qc={N(k):v for k,v in (s.S.get("quien_citas") or {}).items()}
            for c in I["citas"]:
                v=next((v for k,v in qc.items() if N(c["texto"]) in k or k in N(c["texto"])),None)
                if v and N(v)!=N(c["nombre"]):fallos.append(f"la cita «{c['texto'][:40]}» es de {v}, no de {c['nombre']}")
                if "«" not in s.S["voz"] or N(c["texto"]) not in " ".join(N(x) for x in re.findall(r"«([^»]+)»",s.S["voz"])):fallos.append(f"«{c['texto'][:40]}» no es una cita literal del guion: no lleva globo")
            for q in I.get("muestras",[]):   # nadie dice la cita con otra cara al lado
                ci=[x for x in q["R"] if x["r"]=="cita"];fi=[x["txt"] for x in q["R"] if x["r"]=="figura"]
                for x in ci:
                    c=next((c for c in I["citas"] if c["nombre"].upper() in x["txt"].upper() or N(c["texto"])[:12] in N(x["txt"])),None)
                    if c and fi and N(c["nombre"]) not in [N(z) for z in fi]:fallos.append(f"{q['plano']}: la cita de {c['nombre']} sale con la figura de {', '.join(fi)}")
            try:
                from PIL import Image
                im=[Image.open(q["f"]).resize((270,480)) for q in I["muestras"]];C=6 if ts=="auto" else min(6,len(im));H=Image.new("RGB",(270*C,480*math.ceil(len(im)/C)))
                for k,x in enumerate(im):H.paste(x,((k%C)*270,(k//C)*480))
                H.save(s.w/"hoja.jpg",quality=86)
            except Exception as e:fallos.append(f"sin hoja: {e}")
        return list(dict.fromkeys(fallos)),I
    def dirige(s,vueltas=2):
        """Opus 5.6 escribe planos.js e imagenes.json, mira la hoja y corrige; el programa tiene la última palabra."""
        rel=s.w.relative_to(RAIZ);extra=os.environ.get("HF_NOTA","")   # encargo puntual para el director
        for v in range(vueltas):
            pr=(f"Eres el DIRECTOR de vídeo del canal {'Grada 47 (fútbol)' if s.fut else 'El Hoyformativo (política)'}. Lee entera montaje_hf/GUIA_DIRECTOR.md y síguela. Dirige el Short dia/{s.fecha}/shorts/short_{s.n}.json: "
                f"su material (tiempos de la voz, figuras y fondos que hay) está en {rel}/material.md. Escribe {rel}/imagenes.json y {rel}/planos.js. Después ejecuta «.venv/bin/python montaje_hf/hf.py prueba {s.fecha} {s.n}», MIRA {rel}/hoja.jpg con Read "
                f"y corrige hasta que no haya fallos y todos los planos se vean bien (4 pruebas como mucho). No toques ningún otro fichero. {extra}Responde en una línea.")
            try:r=subprocess.run(["claude","-p",pr,"--model",DIRECTOR,"--permission-mode","auto","--allowedTools","Read","Write","Edit","Glob",f"Bash(.venv/bin/python montaje_hf/hf.py prueba {s.fecha} {s.n}*)"],cwd=RAIZ,capture_output=True,text=True,timeout=2700);print("director:",(r.stdout or r.stderr).strip()[-300:])
            except subprocess.TimeoutExpired:print("director: no terminó a tiempo")
            f,_=s.prueba();print(f"vuelta {v+1}:",f or "sin fallos")
            if not f:return []
            extra="La versión que hay tiene estos fallos, corrígelos: "+"; ".join(f)[:2500]+". "
        return f
    def genera(s):
        from importlib import import_module
        f,I=s.prueba()
        if f:raise SystemExit("NO SE GENERA: "+"; ".join(f))
        fin=s.pagina();sys.path.insert(0,str(AQUI));import_module("sonido").mezcla(s.w/"voz.wav",I,fin,s.w/"mix.wav",s.S.get("semilla") or s.fecha+s.n);mudo=s.w/"mudo.mp4";t=time.time()
        r=subprocess.run(["npx","hyperframes","render",str(s.w),"-o",str(mudo),"-f","30","-q","high","-w","3","--quiet"],cwd=A/"hf",env=_env(),capture_output=True,text=True,timeout=3600)
        if not mudo.exists() or mudo.stat().st_mtime<t:raise SystemExit("HyperFrames no lo genera: "+(r.stdout+r.stderr)[-500:])
        sal=s.sh/f"short_{s.n}.mp4";tmp=s.w/"final.mp4"
        subprocess.run([FF,"-y","-loglevel","error","-i",str(mudo),"-i",str(s.w/"mix.wav"),"-map","0:v","-map","1:a","-c:v","libx264","-preset","slow","-crf","18","-maxrate","14M","-bufsize","28M","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart",str(tmp)],check=True)
        q=subprocess.run([FF,"-i",str(tmp),"-vf","blackdetect=d=0.04:pix_th=0.05","-an","-f","null","-"],capture_output=True,text=True).stderr
        dur=re.search(r"Duration: 00:(\d+):([\d.]+)",q);d=int(dur[1])*60+float(dur[2])
        if "black_start" in q or abs(d-fin)>.2:raise SystemExit(f"el vídeo sale mal (negro o {d} s en vez de {fin})")
        if sal.exists():sal.replace(s.w/f"anterior_{int(sal.stat().st_mtime)}.mp4")
        tmp.replace(sal);mudo.unlink();subprocess.run([FF,"-y","-loglevel","error","-i",str(sal),"-frames:v","1",str(s.sh/f"short_{s.n}_portada.png")],check=True)
        (s.sh/f"short_{s.n}_portada.ok").write_text("hf",encoding="utf-8");subprocess.run([FF,"-y","-loglevel","error","-i",str(sal),"-vf",f"fps=1,scale=230:-1,tile=8x{math.ceil(d/8)}","-frames:v","1",str(s.sh/f"short_{s.n}_contactos.jpg")])
        print(f"SHORT {s.n} (montaje nuevo): {d:.1f} s, {len(I['planos'])} planos -> {sal} en {(time.time()-t)/60:.1f} min")
if __name__=="__main__":
    o,f,n=sys.argv[1:4];S=Short(f,n)
    if o in("monta","prepara") or not (S.w/"datos.js").exists():S.prepara()
    if o=="monta":
        q=S.dirige()
        if q:raise SystemExit("el director no lo ha dejado bien: "+"; ".join(q)[:600])
        S.genera()
    elif o=="genera":
        if not (S.w/"escenas.ok").exists():raise SystemExit("NO SE GENERA: falta el OK del usuario a la hoja de escenas (NORMAS §6): montaje_hf/hoja_escenas.py "+f+" "+n+" manda; y con su OK, … ok")
        S.genera()
    elif o=="sonido":   # solo el sonido, sobre el vídeo ya hecho: deja hf_N/con_sonido.mp4 (no toca el Short)
        q,I=S.prueba();sys.path.insert(0,str(AQUI));import sonido
        if q:raise SystemExit("; ".join(q))
        fin=S.pagina();sonido.mezcla(S.w/"voz.wav",I,fin,S.w/"mix.wav",f+n)
        subprocess.run([FF,"-y","-loglevel","error","-i",str(S.sh/f"short_{n}.mp4"),"-i",str(S.w/"mix.wav"),"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart",str(S.w/"con_sonido.mp4")],check=True);print("hecho",S.w/"con_sonido.mp4",I.get("musica"),len(I["sonidos"]),"efectos")
    elif o=="prueba":
        q,I=S.prueba(sys.argv[4] if len(sys.argv)>4 else "auto")
        if I and I.get("planos"):print("PLANOS:"," | ".join(f"{p['n']} «{p['desde']}» {p['t0']}-{p['t1']}" for p in I["planos"]))
        print("FALLOS:\n- "+"\n- ".join(q) if q else "SIN FALLOS DE PROGRAMA");print("Mira la hoja:",(S.w/"hoja.jpg").relative_to(RAIZ))
