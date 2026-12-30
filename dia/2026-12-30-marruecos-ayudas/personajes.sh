# Dos personajes inventados: el autónomo (dueño de un bar) y el político. Primero su retrato; luego, cada escena con la misma cara
d(){ while [ $(jobs -rp | wc -l) -ge 3 ]; do sleep .5; done; .venv/bin/python montaje_hf/decorado.py "$1" "$2" --personaje $3 2>&1 | grep -v -i -E "key|AQ\." & }
d x_autonomo "medium portrait of a humble owner of a small neighbourhood bar in Spain, 55 years old, round friendly tired face, thick grey moustache, balding grey hair, light blue shirt with rolled up sleeves and a dark green apron, standing in his small bar"
d x_politico "medium portrait of a smug fictional politician, 50 years old, long narrow face, very big smile with white teeth, slicked back dark hair with a wide white streak, clean shaven, shiny dark blue suit, purple tie, standing in an elegant palace office"
wait
C="Composition: the character is seen from the waist up, large, his face exactly at the middle of the picture height; the whole upper 40 percent of the picture is only calm simple background. "
d x_pol_regalo "$C He throws armfuls of gold coins into the air out of a huge golden gift box with a red bow, laughing, elegant palace office with dark curtains, warm spotlight" x_politico
d x_pol_consulta "$C He proudly holds a giant blank cheque with both hands, smiling, in a brand new shining white medical consulting room with an examination bed with a big red ribbon bow, golden light" x_politico
d x_pol_atril "$C He applauds enthusiastically behind a golden lectern full of microphones, golden confetti falling, dazzling spotlights, dark stage background" x_politico
d x_pol_tanger "$C He raises giant golden scissors next to a wide red ribbon with a bow, smiling, outdoors, behind him the white old city of Tangier on its hill over the blue sea at golden hour, large sky" x_politico
d x_pol_nube "$C He holds up a tall drinking glass with a small fluffy white cloud floating inside and sips it through a red and white striped straw, delighted, golden desert mountains and blue sky behind, funny but photorealistic" x_politico
d x_pol_bolsillo "$C Terrified, eyes wide open, he clutches the breast pocket of his suit jacket with both hands to protect it, several shiny gold coins peeking out of the pocket, no banknotes, chamber with rows of red leather armchairs behind him, dramatic warm light" x_politico
d x_aut_fiebre "$C He is ill with fever, red nose, sweating, a thermometer in his mouth, thick wool scarf and a blanket over his shoulders, serving a coffee behind the counter of his small bar, used paper tissues on the counter, cold grey early morning light" x_autonomo
d x_aut_facturas "$C He is buried up to his chest under a mountain of blank paper invoices, hands on his head, desperate, tiny office at the back of his bar, one desk lamp" x_autonomo
d x_aut_ventanilla "$C He sits waiting on a wooden chair, bored and resigned, covered in cobwebs and dust, hugging a folder, in front of a gloomy public office counter window with its metal blind closed, cold greenish light, funny but photorealistic" x_autonomo
d x_aut_persiana "$C He stands devastated at night with his hands on his head in front of the closed metal roller shutter of his small bar, crossed by thick chains and one huge padlock, cold street light" x_autonomo
d x_aut_agua "$C His small bar is completely flooded and the dark water reaches exactly his neck, only his head and one hand holding a wet blank envelope are above the water, chin up, worried, a coffee cup and a wooden chair floating, dramatic light, funny but photorealistic" x_autonomo
d x_aut_sarten "$C He sits inside a gigantic black iron frying pan over a strong gas fire, surrounded by frying coins and blank bills, sweating, resigned face, smoke, dramatic orange light, dark background, funny but photorealistic" x_autonomo
d x_aut_bolsillos "$C He pulls both empty trouser pockets inside out and looks at the camera with a sad resigned face, his small empty bar at night behind him, one warm lamp" x_autonomo
wait
