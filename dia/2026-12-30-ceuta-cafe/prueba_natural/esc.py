"""Escenas de Ceuta en el MISMO sitio y con las mismas caras: esc.py <alias> "<refs con coma o ->" "<qué es cada ref>" "<escena>" """
import sys;sys.path.insert(0,'/home/miguel/bot_youtube/montaje_hf');import decorado as d
d.FORMA_P=("Vertical 9:16 ordinary amateur SMARTPHONE PHOTO taken by a passer-by, flat everyday daylight, mild sensor noise, natural uneven skin with pores and wrinkles, creased ordinary clothes. Nothing cinematic: no dramatic lighting, everything in focus with no blurred background, no glossy retouching, nobody looks at the camera. Keep the main faces in the middle third of the height; nothing important in the top 12% or bottom 25%. "
 "People are completely FICTIONAL and do not resemble any real politician, celebrity or public figure. No text, letters, numbers or logos anywhere; signs and papers are blank. The only flag allowed is a plain Spanish flag (red-yellow-red, no coat of arms) if described. No weapons, no blood. ")
a,refs,que,esc=sys.argv[1:5];refs='' if refs=='-' else refs
d.genera(a,(f"Reference photos in order: {que}. " if refs else "")+"Scene: "+esc,personaje=refs)
