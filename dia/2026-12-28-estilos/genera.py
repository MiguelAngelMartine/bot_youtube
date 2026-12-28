"""Prueba de estilos de fondo (28-dic-2026): las mismas dos escenas en ocho estilos. Salen en Imagenes/Decorados/estilo_<escena>_<n>.png"""
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/"montaje_hf"));import decorado as D
D.FORMA=""
NO=" Vertical 9:16 full-bleed image, no border. Everything in crisp focus. Absolutely no people, no faces, no hands, no readable text, no letters, no numbers, no logos, no flags, no coats of arms."
S={"tomates":"an old wooden crate overflowing with ripe red tomatoes, wrapped with a thick chain and closed with one big brass padlock, in the lower half of the frame, large empty space above it",
   "mesa":"a big elegant wooden office desk seen frontally with one blank unsigned document and a luxurious fountain pen lying next to it, a tall window with dark blue curtains behind, a generic stately office that is not any real place, large empty space above the desk"}
E=[("Foto de cine","Photorealistic cinematic editorial photograph, natural materials, one single warm coherent light source, rich believable colours. Scene: "),
 ("Neón nocturno","Photorealistic night photograph lit only by strong neon light, saturated magenta from the left and cyan from the right, deep blacks, light reflections on wet glossy surfaces, high contrast thriller mood. Scene: "),
 ("Estudio pop","Bold pop advertising studio photograph: real objects on a seamless set of flat saturated colour blocks (vivid yellow, coral red and turquoise), hard sunlight with crisp graphic shadows, playful minimal composition, all furniture and architecture simplified into coloured geometric shapes. Scene: "),
 ("Maqueta","Photograph of an exquisitely detailed handmade miniature diorama, scale model made of painted wood, card and resin, visible handmade texture, tiny practical lamps, sharp from front to back. Scene: "),
 ("Papel recortado","Layered cut-paper art photographed in a studio: every object made of thick coloured paper sheets with real cast shadows between the layers, clean elegant shapes, rich limited palette, depth. Scene: "),
 ("Plastilina","Stop-motion animation film set made of modelling clay and handmade props, visible fingerprints and soft clay texture, warm cinematic lighting, premium film quality. Scene: "),
 ("Óleo barroco","Baroque oil painting, 17th century Spanish still life manner, dramatic chiaroscuro, dark background, visible brush strokes and fine craquelure, golden light. Scene: "),
 ("Años 70","Photograph from a 1970s magazine on slide film, warm faded orange and teal colours, direct flash, visible fine grain, retro furniture and props, nostalgic mood. Scene: ")]
if __name__=="__main__":
    J=[(f"estilo_{k}_{i+1}",p+d+"."+NO) for i,(_,p) in enumerate(E) for k,d in S.items()]
    with ThreadPoolExecutor(2) as x:list(x.map(lambda j:D.genera(*j,None,10),J))
