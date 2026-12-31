import sys,time,shutil
from gradio_client import Client,handle_file
esp,img,out,dur,prompt,fin=sys.argv[1:7]; t=time.time()
neg="static, still picture, slow motion, deformed limbs, three legs, extra fingers, distorted face, text, subtitles, blurry, low quality"
try:
    c=Client(esp,verbose=False)
    k=dict(input_image=handle_file(img),prompt=prompt,steps=6,negative_prompt=neg,duration_seconds=float(dur),seed=7,randomize_seed=False,api_name="/generate_video")
    if "r3gm" in esp: k["last_image"]=handle_file(fin)
    else:
        k.pop("input_image"); k.update(start_image_pil=handle_file(img),end_image_pil=handle_file(fin))
    r=c.submit(**k).result(timeout=65)
    v=r[0]; v=v["video"] if isinstance(v,dict) else v
    shutil.copy(v,out); print("OK",out,round(time.time()-t))
except Exception as e: print("FALLO",esp,type(e).__name__,str(e)[:300],round(time.time()-t))
