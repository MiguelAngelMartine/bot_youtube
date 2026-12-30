# Dos personajes inventados: el dueño de la casa y el que llama. Retratos primero; luego cada escena con la misma cara. 3 en paralelo
d(){ while [ $(jobs -rp | wc -l) -ge 3 ]; do sleep .5; done; .venv/bin/python montaje_hf/decorado.py "$1" "$2" --personaje $3 2>&1 | grep -v -i -E "key|AQ\." & }
d k_dueno "medium portrait of a kind homeowner, 65 years old, white hair, round glasses, short white beard, burgundy knitted cardigan over a white shirt, standing in the hallway of his modest traditional house"
d k_visita "medium portrait of a proud well dressed ordinary fictional Moroccan man, 45 years old, short black hair, neat short moustache, dignified, beige trench coat over a grey sweater, small black cabin suitcase beside him, standing in a sunny street of white houses in southern Spain"
wait
C="Composition: large character from the waist up, his face at 55 percent of the picture height, lots of empty calm background above his head; the whole upper 42 percent is only simple background. "
H="modest traditional white house"
d k_patada "$C The homeowner stands shocked with his hands on his cheeks in the hallway of his $H, behind him the front doorway is wide open to the bright street and the green wooden front door has been kicked down and lies broken on the floor with splinters" k_dueno
d k_puerta "A green wooden front door kicked down, lying broken on the tiled hallway floor of a $H with one big dusty boot print in the middle of it, splinters and broken hinges, bright doorway behind, dramatic side light, nobody in frame, camera at low height" k_dueno
d k_ofendido "$C The man stands on the doorstep outside, arms crossed, deeply offended, looking away with his chin up, his suitcase beside him, green front door behind him" k_visita
d k_papeles "$C The man refuses with an open raised palm and an indignant face a clipboard with a blank paper that a hand in a burgundy sleeve offers him from the edge of the picture, street of white houses" k_visita
d k_frontera "$C The man complains indignantly with both hands open, holding a small plain dark green booklet, in front of a generic border checkpoint with a lowered red and white barrier, a glass booth and a tall metal fence, sunny day, sea far away" k_visita
d k_cadena "$C The homeowner looks out with a polite smile through a half open solid green front door held by a security chain, holding a pen and a clipboard with a blank checklist" k_dueno
d k_humillado "$C The man acts theatrically humiliated, back of one hand on his forehead, the other hand on his chest, eyes closed, sitting at a small cafe table with a cup of coffee, funny melodramatic pose, warm light" k_visita
d k_cafe "$C The homeowner, smiling warmly, offers a tray with a steaming cup of coffee and a coffee pot, standing at his open green front door" k_dueno
d k_timbre "$C The man politely presses the round brass doorbell on the white wall beside a green front door with one finger, and holds up a plain folder of blank papers in the other hand" k_visita
d k_cerrojos "$C The homeowner, satisfied, with a screwdriver in his hand, stands next to his brand new solid green front door, closed, with three huge shiny steel bolts one above another, seen from the inside of the hallway" k_dueno
d k_cerrojos_2 "Close-up of the inside of a solid green front door with three huge shiny steel sliding bolts, one above another, all closed, a hand in a burgundy knitted sleeve closing the last one, dramatic side light" k_dueno
d k_perdon "Both characters together from the waist up, their faces at 55 percent of the picture height and calm empty wall above them: on the left the homeowner with white beard apologises, hands together begging forgiveness, sad face; on the right the man in trench coat with arms crossed, very offended, looking away with his chin up; doorstep of a $H" k_dueno,k_visita
d k_ensucasa "$C The man, sulking and grumpy, drinks a cup of coffee alone on the sofa of his own living room, still in his trench coat, his closed suitcase beside him" k_visita
d k_final "$C The homeowner looks straight at the camera with raised eyebrows, asking a question, one hand on the big steel bolt of his closed green front door and the other hand holding a steaming cup of coffee" k_dueno
wait
d k_patada2 "$C The homeowner stands shocked, mouth open and hands on his white hair, right behind his own green wooden front door, which has been kicked off its hinges, split and splintered, and now leans broken across the foreground in front of his belly with a big dusty boot print on it; empty bright doorway behind him, splinters in the air" k_dueno
wait
