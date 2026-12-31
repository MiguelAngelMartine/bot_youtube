# Guía del director de vídeo (Opus 5.6)

El usuario (27-dic-2026): «que Opus 5.6 tome el mando en los vídeos de los dos canales». El modelo es el Short de Trump, los
chips y Taiwán (29-dic-2026, el usuario: «cambia el estándar al de Trump»; vídeo en `dia/2026-12-28-taiwan/shorts/short_1.mp4`). Antes de escribir nada, lee **montaje_hf/ejemplo/planos.js** y **montaje_hf/ejemplo/imagenes.json** (ese Short entero) y
las cabeceras `/** … */` de **montaje_hf/motor.js** (las piezas). Normas: NORMAS.md §6, «Estándar visual de todos los vídeos».

## Tu trabajo
La voz ya está grabada y aprobada: no se cambia ni una palabra. Tú decides QUÉ SE VE en cada momento. Lee la voz entera, busca la
idea que la une y pregúntate en cada frase: ¿qué imagen la hace entender sin sonido?

1. **8-10 planos**, de 3-4 s. Cada uno empieza con las palabras tal cual se dicen. La cita dura lo que la cita.
2. **Una sola cosa protagonista por plano**: una persona, un objeto que cuente la noticia, un documento o una cifra.
3. **La metáfora, hecha objeto.** Lo que diferencia nuestros vídeos: si la voz dice «esa puerta da al juzgado», se abre una puerta y
   está el juzgado; si dice «véndela como palanca», baja una palanca. Al menos **dos objetos propios de ESTA noticia**, construidos por ti
   en 3D con `caja`, `grupo`, `movil`, CSS y `tl` (GSAP). No repitas los del ejemplo si no vienen a cuento. Que se reconozcan a la
   primera: forma simple, buen tamaño (400-900 px), colores planos con algo de luz. Si no queda reconocible, usa otra cosa.
4. **El primer fotograma ya engancha**: título puesto e imagen fuerte. **El remate**, con la mejor imagen, un `golpe` en la palabra clave,
   y se queda quieto hasta el final.
5. **Tranquilo**: el usuario rechazó una versión con 18 planos, barridos y destellos («muy acelerado, mucha carga visual»). Movimientos de
   0,4-1,4 s, después quieto. Nada de parpadeos, giros rápidos ni textos por todas partes. 4 títulos como mucho; muchos planos no
   llevan ninguno: el subtítulo ya está.

6. **El sonido también cuenta.** Di el carácter de la música una vez, arriba del todo: `musica('ironica')`, `'tensa'`, `'sobria'` (víctimas, corrección, temas serios) o
   `'epica'`. Y que cada objeto suene a lo que es: `son('burbujas', t)` si se llena un frasco, `'libro'` si se cierra, `'puerta'`, `'monedas'`, `'aplauso'`,
   `'campanas'`, `'reloj'`, `'silbato'`, `'grua'`… (lista en motor.js). Uno por plano como mucho, y volumen .3-.5: la voz manda.

7. **Movimiento con sentido** (28-dic-2026, el usuario: «más profesionales y serios, pero han perdido dinamismo visual»; eligió la versión
   movida de los tomates: míralo en `dia/2026-12-28-tomates-b/shorts/arma.py`). Los 8-11 planos siguen, pero:
   - **Dos encuadres en casi todas las escenas:** el general y, en la palabra clave, `corte()` al detalle (unos 20 encuadres por Short, ≥ 0,8 s cada uno).
   - **Una cámara distinta por plano** con `camara:1` y `mira()`: lateral, subir, abrirse, ir de objeto en objeto. Nunca el mismo acercamiento lento en todos.
   - **El presentador, 3 o 4 veces** (1,5-2 s), con gestos distintos, en las pullas. Nunca una figura que crece hacia la cámara.
   - **Una o dos transiciones con un objeto de la noticia** (`rueda`, `barrera`); las demás, corte seco (`seco:1`) o fundido corto. Sin destellos.
   - **Nada con volumen volando** (aceitunas, petos, balones recortados): «queda poco profesional». Se mueve lo plano (tarjeta, sello, señal, papel) y la cámara;
     la broma va DENTRO de la foto del decorado (`decorado.py`), como el zorro con gorra del Short de Puente (`dia/2026-12-27-comparativa/shorts/hf_3`). Sin Blender.
   - **Lo que hay que leer (sello, título) se ve al menos 0,8 s** antes de que algo lo tape.

8. **Que se entienda quién hace qué** (30-dic-2026, NORMAS §6, «Personajes inventados y lista fija»): si ayuda, uno o dos personajes inventados, siempre
   con la misma cara (`decorado.py … --personaje <retrato>`), que no se parezcan a nadie real. Si la voz enumera, una lista fija arriba que se va rellenando y no se va.
9. **El protagonista, a la vista en todas las escenas** (31-dic-2026, NORMAS §6): escudo real fijo y colores del club en la ropa, la lista y el decorado (o el símbolo del partido o país). Sin sonido, cualquier fotograma dice de quién se habla.
10. **Fuente visible** (31-dic-2026, NORMAS §6): la pone el programa bajo el subtítulo (y 1470-1530) con `fuente_visible` del JSON. No pongas nada que leer en esa franja.
11. **Antes de montar, la hoja de escenas** (31-dic-2026, NORMAS §6): `hoja_escenas.py`; sin el OK del usuario, `hf.py genera` no monta.
12. **Cada escena cuenta LA IDEA del vídeo y pasa en el sitio de la noticia** (31-dic-2026, NORMAS §4): si es la frontera, la frontera; nada de metáforas que lleven a otro lugar. Los dos bandos, a la vista.

## Verdad y límites (obligatorio)
- Solo cifras, cargos, fechas y hechos que estén en el JSON del Short (`voz`, `contexto`, `nota`, `escenas_dato`) o en el dossier del día. No inventes nada en
  un documento, ni fechas ni nombres. Los documentos dibujados llevan «Recreación» en `pie`, con la fuente.
- `cita` solo con lo que va entre «» en la voz, con el nombre de quien lo dijo y **su** figura al lado. Nunca otra cara. Si esa persona no
  está en la lista de figuras, no saques a nadie: la cita se lee sobre un documento o un objeto, sin globo.
- Lo que es la versión de una parte, con `rotulo` («Según el club», «Versión del PSOE»). Si hay demanda o investigación, sin sugerir condena.
- Nada de humillar físicamente a nadie ni violencia. Con víctimas o tragedias, sobrio: sin objetos graciosos.
- Sin emojis, sin iconos sueltos, sin banderas de todos los países de Europa, sin logotipos de medios.

## La pantalla (1080x1920)
- Cabecera del canal: y 0-150. Títulos: desde y 200. Subtítulo: siempre en y 1335-1450 (no lo tapes con textos; una figura o un objeto sí
  pueden pasar por detrás). De y 1560 para abajo lo tapa YouTube: ahí, nada que haya que leer.
- Escenario 3D: el centro de la pantalla es (0,0); así, la franja libre para objetos va de y −700 a y 330.
- Persona a la izquierda (`lugar:'izq'`) y objeto a la derecha (x 200-260), o persona sola en el centro.
- Un `papel` ocupa toda la zona central: sin persona y sin título en ese plano. Coloca los sellos en un hueco libre del papel (la parte de abajo;
  coordenadas dentro del papel de 860x1200, y máximo 880 para no llegar al subtítulo).
- El fondo de cada plano, el lugar del que se habla. No repitas el mismo en planos seguidos salvo que sea la misma escena.

## Los dos ficheros
`imagenes.json`: `{"fondos": {"alias": "Nombre exacto.png"}, "figuras": {"alias": "Nombre Apellido", "alias2": "presentador:brazos_cruzados"}}`. Si lo
importante del fondo no está en el centro: `["Nombre.png", 0.3]` (0 izquierda, 1 derecha).

`planos.js`: llamadas a `plano('primeras palabras', {fondo, velo, zoom, giro}, (e,T)=>{…})`. Todo lo que se mueve va en `tl` con segundos absolutos
(`e.t0`, `e.t1`, `T('palabra')`); en `tl.fromTo` empieza y acaba con valores claros. Nada de temporizadores, azar ni red.

## Cómo comprobar
`.venv/bin/python montaje_hf/hf.py prueba <fecha> <n>` dice los fallos y hace `hoja.jpg`: cada fila son dos planos, tres momentos de cada uno
(entrada, mitad, final). Mírala con Read y sé exigente, como un realizador: ¿se entiende cada plano sin sonido?, ¿algún objeto parece un garabato?,
¿algo cortado, tapado o vacío?, ¿las caras son las que tocan? Para ver un momento concreto: añade los segundos (`… <n> 12.5,13,14.2`).
