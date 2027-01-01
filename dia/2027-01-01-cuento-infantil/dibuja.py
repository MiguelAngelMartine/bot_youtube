"""Ilustraciones del cuento (Gemini en Vertex, crédito gratuito): dibuja.py <lote>. Personajes propios; cada escena repite sus retratos."""
import json,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
A=Path(__file__).resolve().parent;sys.path.insert(0,str(A.parents[1]/"montaje_hf"));import decorado as d
d.DIR=A/"img"
import requests,time,types;_post=requests.post
def post(u,**k):
    """Con el límite por minuto (429): espera corta y, a la tercera, el otro modelo gratuito."""
    for i in range(9):
        v=u.replace("gemini-3-pro-image","gemini-2.5-flash-image") if i%3==2 else u;j=k
        if v!=u:j=json.loads(json.dumps(k));j["json"]["generationConfig"]["imageConfig"].pop("imageSize",None)
        r=_post(v,**j)
        if r.ok:
            if "inlineData" not in r.text:print("sin dibujo:",r.text[:250],flush=True)
            else:print("  con",v.split("/models/")[1].split(":")[0],flush=True)
            return r
        if i==0:print(r.status_code,(r.json().get("error") or {}).get("message","")[:160],flush=True)
        time.sleep(7)
    return r
requests.post=post
EST=("IMPORTANT: the result is NOT a photograph: it is a frame of an ORIGINAL 3D animated story for children aged 3 to 6. Vertical 9:16. Soft rounded clay-and-felt look, chunky simple shapes, big friendly expressive eyes, warm saturated colours, cosy golden light, clean uncluttered background, gentle and never scary. "
     "Entirely original character design: must not resemble any character of Disney, Pixar, DreamWorks or any existing book, film or series. Keep the main faces in the middle half of the height; leave the lower fifth calm. Absolutely no text, letters, numbers or logos. Scene: ")
d.FORMA_P=EST
F="Farolina (six-year-old girl, curly chestnut hair, freckles, ORANGE hooded cape, green wellington boots, small round glowing lantern on her belt)"
L="Migas the wolf (plump, round, blue-grey fur, very long POINTED UPRIGHT wolf ears sticking out of a floppy lilac nightcap, long tapered snout with a black nose, amber eyes, huge fluffy tail, green striped scarf)"
G="Grandma (short, white bun, round glasses, lilac dress, yellow garden boots)"
RET="Character reference portrait: full body, standing, front view, whole figure visible, plain cream background. "
Q={"1":{
"farolina":("",RET+"A cheerful curious six-year-old girl with curly chestnut hair and freckles, wearing an ORANGE hooded cape (hood down), a cream jumper, a brown skirt with a leather belt from which hangs a small round glowing paper lantern, thick tights and green wellington boots."),
"lobo":("",RET+"A funny plump storybook wolf, clearly a wolf and not a dog, standing on two legs: blue-grey shaggy fur, cream muzzle and belly, two long pointed triangular ears standing straight up, long tapered snout with a black nose, amber eyes, guilty cheeky smile, huge bushy tail with a dark tip at his side, green striped knitted scarf, floppy lilac nightcap between the ears. Friendly and harmless."),
"abuela":("",RET+"A short, kind grandmother with natural soft skin, gentle wrinkles and a subtle blush, normal small nose, warm brown eyes smiling behind thin round glasses, white hair in a neat bun, a lilac dress with a small cream apron and yellow garden boots. Natural human proportions for a family animated film, loving calm smile, same look as the other children of the story: smooth stylised skin, not felt.")}}
R="a cosy country bedroom with a wooden bed, a patchwork quilt in yellow and blue, a round window with daylight, pale green walls"
C=" Show only the characters named."
Q["2"]={"e1":("lobo,abuela","Inside "+R+". "+L+" lies in Grandma's bed seen from the foot of the bed, hiding, the quilt pulled up to just under his black nose, both paws gripping the quilt edge, pointed ears up, guilty wide eyes looking at us, big in frame. Through the large round window behind the bed, small in the distance outside in a sunny vegetable garden, "+G+" happily waters her plants with her back to the house."+C),
"e2":("farolina","A short sunny garden path between two neighbouring cottages. "+F+" walks happily towards us carrying a wicker basket full of round cookies, big in frame. Behind her, at the open door of the first cottage, her mother (chestnut hair, blue dress) waves goodbye, watching her."+C)}
Q["3"]={"f1":("farolina,e1","The last attached image shows the ROOM only: use the same bedroom style, colours and walls, but do NOT draw the wolf. Medium shot, waist up: "+F+" stands just inside the bedroom door holding a wicker basket of round cookies, looking up with big surprised eyes slightly past the camera to the left, mouth closed, one eyebrow raised."+C),
"l1":("lobo,e1","The last attached image shows the same room and bed. Medium close-up of "+L+" sitting up in Grandma's bed against the pillow, quilt up to his chest, looking slightly to the right of the camera with a sweet fake innocent smile, mouth closed, very long pointed ears standing straight up with empty wall all around them."+C),
"f2":("farolina,e1","The last attached image shows the ROOM only: same bedroom style, do NOT draw the wolf. Close-up, chest up: "+F+" leans forward, suspicious, one finger on her chin, eyes narrowed with curiosity looking slightly to the left of the camera, mouth closed, holding her glowing lantern up in the other hand, warm light on her face."+C),
"l2":("lobo,e1","The last attached image shows the same room and bed. Close-up of "+L+" in Grandma's bed stretching his long snout and big shiny black nose forward over the quilt, sniffing with delight towards a wicker basket of round cookies at the lower right corner, eyes looking greedily at the cookies, mouth closed in a hungry smile."+C),
"f3":("farolina,lobo,e1","The last attached image shows the same room and bed. Wide shot from the side: the HUGE fluffy blue-grey wolf tail sticks out from under the quilt at the left foot of the bed, big in the lower left foreground; "+F+" stands at the right of the bed, medium size, holding her lantern towards the tail, amazed, eyebrows up, mouth closed. The wolf himself is hidden under the quilt: only the tail is seen."),
"l3":("lobo,e1","The last attached image shows the same room and bed. Medium shot of "+L+" in Grandma's bed, caught, looking away to the upper left pretending innocence, nervous closed-mouth smile, one drop of sweat, paws pulling the quilt; his huge fluffy tail sticks out of the side of the quilt at the right."+C),
"e6":("farolina,abuela","Sunny vegetable garden with tomatoes, pumpkins and a cottage behind. "+F+" points urgently back at the cottage while "+G+" crouches down at her height, a hand on her shoulder, listening very attentively. Both big in frame, mouths closed."+C),
"e7":("abuela,farolina,lobo,e1","The last attached image shows the same room and bed. "+G+" stands in front at the left, calm and firm with hands on her hips, "+F+" stands safely behind her. At the right, "+L+" sits on the edge of the bed WITHOUT the nightcap on his head: he holds the lilac nightcap in both paws, pointed ears drooping down, ashamed look."),
"l4":("lobo,e1","The last attached image shows the same room and bed. Close-up of "+L+" WITHOUT the nightcap on his head, holding the lilac nightcap against his chest with both paws, pointed ears folded back, sorry puppy eyes looking up, mouth closed."+C),
"e8":("farolina,abuela,lobo","Golden afternoon in the vegetable garden: a small round table with cookies and glasses of milk. "+G+" sits in the MIDDLE, "+F+" on her left, "+L+" without nightcap on her right holding a cookie, all three laughing happily, big in frame."),
"f9":("farolina","Golden sunset garden background. Medium close-up, chest up: "+F+" looks straight at the viewer with a warm friendly smile, mouth closed, raising her glowing round lantern beside her face, head slightly tilted."+C)}
# variantes de cada plano: boca abierta (_b) y ojos cerrados (_o): se retoca la misma imagen
AB="the mouth of {} is now open mid-word, a friendly rounded talking mouth. Everything else stays pixel-identical: same pose, head position, eyes, background, style."
OJ="the eyelids of {} are now gently closed, as in a blink. Everything else stays pixel-identical: same pose, head position, mouth, background, style."
Q["4"]={f"{k}_b":("",AB.format("the girl" if k[0]=="f" else "the wolf"),{"base":k}) for k in("f1","f2","f3","l1","l2","l3","l4","f9")}
Q["5"]={f"{k}_o":("",OJ.format(w),{"base":k}) for k,w in dict(e1="the wolf",f1="the girl",f2="the girl",l1="the wolf",l2="the wolf",l3="the wolf",l4="the wolf",e6="the grandmother and the girl",e7="the grandmother",e8="the girl and the grandmother",f9="the girl",e2="the girl").items()}
if __name__=="__main__":
    with ThreadPoolExecutor(2) as ex:list(ex.map(lambda k:d.genera(k[0],k[1][1],**(k[1][2] if len(k[1])>2 else {"personaje":k[1][0]})),sum([list(Q[x].items()) for x in sys.argv[1:]],[])))
