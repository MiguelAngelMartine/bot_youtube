# NORMAS DE LOS CANALES INFANTILES «LOS CUENTOS DE FAROLINA», español e inglés (independientes de El Hoyformativo y Grada 47)

**Última actualización: 1-ene-2027.** Decisión del usuario: «Estos vídeos los estoy pensando para un canal nuevo infantil con sus propias normas independiente de los otros dos canales». Aquí manda SOLO este fichero: nada de `NORMAS.md` (pullas, presentador, público de 60 años, fuentes de noticias, estilo visual) se aplica, y nada de aquí se aplica a los otros dos. Lo confirmó el mismo día: «Estos sí son independientes de todos los demás, tienen sus propias normas». Una norma nueva de los otros canales nunca se copia aquí, ni al revés. Los dos canales de Farolina sí comparten esta guía. Aún no están creados en YouTube.

## Decidido por el usuario
- **Cuentos populares sin derechos de autor, con personajes propios** («Haz un cuento popular tipo Caperucita roja sin derechos de autor con estilo infantil y personajes propios»). Solo la versión antigua de dominio público (Perrault, Grimm…); nada de Disney ni de series conocidas: ni nombres, ni frases, ni canciones, ni diseños.
- **Niños de 2 a 5 años** (1-ene-2027).
- **Sin pregunta final** (el usuario: «es un canal enfocado a niños de 2 a 5 años, no van a escribir comentarios»). Tampoco se piden comentarios ni suscripciones.
- **Canciones, de momento no** (1-ene-2027): probadas cantada y recitada, y la segunda vez con la misma voz de Farolina; el usuario: «Ninguna queda bien». Si se vuelve a intentar, la voz tiene que sonar igual que en el cuento.
- **En Farolina, sin la moraleja de contárselo a un mayor** (1-ene-2027, la quitó el usuario): el cuento acaba con la merienda y «¡FIN!».
- **Estilo: dibujo plano animado con código** («Me ha gustado el plano animado»). La ilustración 3D con IA, descartada.
- **Formato: horizontal, 1920×1080** (1-ene-2027, el usuario: «Son videos largos deberian ser horizontal»). Sustituye al vertical: YouTube trata como Short todo vídeo vertical de hasta 3 minutos. Cada plano se compone para el ancho de la pantalla; nunca se recorta ni se ponen bandas a uno vertical. Cómo se compone, en «Imagen en horizontal».
- **Duración: entre 4 y 5 minutos** (2-ene-2027, el usuario: «Habíamos quedado en llevar los videos a 4 - 5 minutos, quita el limite de 3 minutos para los próximos videos»). Vale desde el episodio 6, Cenicienta; los cinco primeros se quedan como están. Se alarga con historia y juego, nunca con relleno: cada 20-25 segundos pasa algo nuevo que se ve.
- **El que se porta mal lo arregla antes de tener premio** (aprobado con la versión larga de Farolina): el lobo pide perdón, llama a la puerta y pide las cosas por favor.

## Cómo se ha hecho el primero (modelo, «el resultado está muy bien»)
- Español de España. Frases muy cortas, palabras de casa, todo en orden.
- La primera frase plantea el problema. Una frase se repite tres veces para que el niño la diga. Cierra con un final alegre y «¡FIN!».
- El malo asusta un poquito y hace gracia; sin violencia ni armas. Nada que un niño no deba imitar: siempre hay un mayor a la vista o cerca. Nada tapa nunca la nariz o la boca de un personaje (almohadas, mantas, bolsas), ni como broma; nadie salta de una cama ni se encierra en un mueble.
- Personajes: **Farolina** (rizos, capa naranja, botas verdes, farolillo), **Migas, el lobo** (azul, gorro lila, bufanda verde) y **la abuela** (moño blanco, gafas, vestido lila). Siempre iguales.
- Voces de Gemini (reparto en `estudio/reparto.py`): narradora Kore (acento de España), Farolina Leda (+2,5 semitonos), lobo Algenib (-1).
- Boca que sigue la voz, movimiento en todos los planos, subtítulos grandes y música propia suave.

## Obligatorio para publicar (normas de YouTube)
- Marcar cada vídeo como **«creado para niños»**: sin comentarios, avisos ni anuncios personalizados.
- Sin marcas, juguetes ni llamadas a comprar. Cada cuento, con historia propia: nada de repetir el mismo con otro nombre.

## Proyecto (prompt maestro del usuario, 1-ene-2027)
- **Objetivo:** «el cuento que el niño pide otra vez». El usuario quiere un universo reconocible que enganche y «algo profesional y bien hecho y definido desde el principio, con un estándar de calidad muy alto». Se consigue con cariño por los personajes, repetición y juego; nunca con trucos para que el niño no pueda dejarlo (cortes frenéticos, sustos, finales cortados a medias).
- **Protagonista: Farolina, con Migas como amigo travieso.** Nico, Luna, Bruno y Mila entran de uno en uno, con su ficha escrita en `UNIVERSO.md`; Nico ya ha entrado. Como mucho, cuatro personajes hablando por cuento. Fichas y mundo: [`UNIVERSO.md`](UNIVERSO.md). Una ficha aprobada no se cambia sin su permiso. Identidad aprobada el 1-ene-2027.
- **Nombre del canal: «Los cuentos de Farolina»** (aprobado el 1-ene-2027).
- **Ritual fijo:** la primera frase plantea el problema → se enciende el farolillo con su melodía y el título (5 s como mucho) → la aventura → el farolillo se apaga con «¡FIN!».
- **Frase de la serie:** «¡Uy, uy, uy, aquí pasa algo!», tres veces por cuento.
- **De tres a cuatro pausas de 2-3 segundos para participar en los cuentos de 4-5 minutos (una o dos en los cortos)** (señalar, contestar), dentro de la historia; nunca al final.
- **Lo que se repite es el ritual, no la historia:** cada cuento tiene su escenario, su problema, su broma visual y su solución. 64 cuentos con la misma plantilla pueden quedarse sin anuncios («contenido repetitivo»).
- **Ritmo tranquilo:** planos de 2 a 6 segundos, un solo movimiento importante a la vez y una idea por plano.
- **Dos canales: español e inglés.** La española es la versión maestra. **No se empieza con el inglés hasta tener cinco cuentos en español terminados** (1-ene-2027); después, cada uno con su vídeo español terminado: mismas escenas y duración parecida, inglés natural (no literal), rótulos adaptados y voces nuevas.
- **Lista maestra:** [`CATALOGO.md`](CATALOGO.md). Número fijo por cuento y orden de producción aprobado (5 Farolina y el lobo, 31 Los tres cerditos, 32 Ricitos de Oro, 7 Los siete cabritillos y el resto por número); no se cambian sin permiso; no se repiten. El estado se actualiza en cada fase.
- **Derechos:** antes de cada cuento se comprueba que el original esté en dominio público en España y donde se publique. Si hay duda, «pendiente de comprobación». Nada de traducciones, versiones, diálogos ni diseños modernos.
- **El guion lleva:** título, número, presentación, personajes, narrador y diálogos, humor y emoción, desenlace, aprendizaje y duración. El aprendizaje se ve en la historia, sin que un personaje suelte la moraleja al final (en Farolina la quitó él).
- **Las voces de cada personaje son siempre las mismas.**
- **Publicación, por canal:** título, descripción, palabras clave, hashtags, miniatura, lista de reproducción en orden y mención al cuento anterior y al siguiente en la descripción. Solo enlaces reales. Los vídeos «creados para niños» no admiten tarjetas ni pantalla final: el paso al siguiente cuento se hace con la lista de reproducción.

## Proceso: Claude lleva la lista entera, un episodio detrás de otro
**Decisión del usuario (1-ene-2027, al dar el OK al episodio 2): «A partir de ahora hacéis los vídeos uno detrás de otro sin mi supervisión ni aprobación. Si los agentes y tú dais el ok a la calidad que hemos fijado se graba el vídeo y se guarda en su carpeta y lo envías terminado por Telegram… no pares a preguntarme nada».** Sustituye a sus OK intermedios de guion, voz, fichas y vídeo.
1. **Guion** en español: lo escribe el guionista, lo revisan `infantil-guion` e `infantil-psicologia`; se corrige lo que digan. 2. **Voz:** se graba, se transcribe y la revisa `infantil-sonido`; se corrige. 3. **Vídeo:** dibujo y sonido, los revisan los agentes de la tabla de abajo; si no pasa, se corrige lo que dicen y se graba. 4. Claude repasa el vídeo grabado, lo guarda en `infantil/listos/español/`, lo manda terminado por Telegram y empieza el siguiente. 5. Versión inglesa a partir del quinto cuento, → `infantil/listos/inglés/`.
- **Publicar en YouTube sigue siendo solo con su orden.**
- Las dudas las resuelve Claude con estas normas y las cuenta en el mensaje del vídeo; no se para la lista. Si él corrige algo, se aplica a ese vídeo y a los siguientes.

**Vídeos guardados en orden** (1-ene-2027, el usuario: «Vamos a ir guardando los vídeos de farolina en orden para que cuando estén todos subirlos de golpe uno a uno… dos carpetas una para español y otra para inglés»): cada vídeo terminado se guarda, en su máxima calidad, en `infantil/listos/español/` o `infantil/listos/inglés/` con `infantil/listos/guarda.py <vídeo> "<Título>" [español|inglés]`, que le pone el número de orden (`01 - Título.mp4`) y, si se corrige, sustituye el anterior. No se sube ninguno suelto: cuando estén todos y él lo ordene, se suben uno a uno en ese orden. Estas carpetas no se borran en las limpiezas y no van a git (pesan demasiado).
- La calidad va antes que la rapidez. Solo herramientas gratis.

| Orden del usuario | Qué se hace |
|---|---|
| MODIFICAR GUION / MODIFICAR VOZ | Cambiarlo y volver a presentarlo |
| ESTADO DEL PROYECTO | Lista de episodios y avance de los dos canales |
| REVISAR CONTINUIDAD | Comparar personajes, escenarios, voces e historia con lo anterior |
| PREPARAR PUBLICACIÓN | Textos, miniaturas y listas de los dos canales |

## Gasto (2-ene-2027, el usuario: «¿Se puede poner un agente que revise el coste real de cada vídeo de Farolina?»)
- **Permiso del usuario (2-ene-2027):** «Seguimos con las voces de ahora, pero pon a un agente a revisar el coste al finalizar cada vídeo; no quiero volver a tener sorpresas. Esto es muy importante». Vale solo para las **voces de Farolina**: `EH_GOOGLE_PAGO=voz` delante de `reparto.py`. Imágenes y canciones de pago, cerradas.
- **Límites en el programa** (`pago_google.py`): 0,30 € por cuento y 3 € al mes. Al llegar, se para y se avisa al usuario; no se sube el límite sin su permiso.
- **Contador:** apunta cada toma, también las que no valen, en `archivo/gasto_google.tsv`, a precio completo con IVA y sin descuentos.
- **Agente `infantil-coste`, obligatorio al terminar cada vídeo** y antes de enviarlo: revisa todo lo que ha podido costar dinero y da CUADRA o AVISAR. Sin su CUADRA, el vídeo no se da por cerrado, y si dice AVISAR se cuenta al usuario ese mismo día.
- **El coste se dice al enviar cada episodio por Telegram** y se anota en `CATALOGO.md`. Lo cobrado de verdad solo sale en el panel de Google: se compara con una captura del usuario cuando la mande.

## Expresión y pedagogía (1-ene-2027, el usuario: «Si a todas las mejoras… La idea es tener el producto definido desde el primer vídeo»)
Valen para todos los cuentos, también el episodio 1.
- **Seis emociones muy marcadas** (alegría, tristeza, enfado, miedo, sorpresa y duda) con párpados, cejas, boca, orejas, manos y postura: `estudio/emociones.js`. Nadie pasa un plano entero con la misma cara si en la historia ocurre algo.
- **Primer plano de la cara** en cada momento emocionante, quieta al menos 1,5 s para que dé tiempo a leerla.
- **La emoción se nombra mientras se ve**, dos o tres veces por cuento.
- **Las pausas las hace un personaje que mira al niño, pregunta, espera 2 s y reacciona.**
- **Una palabra nueva por cuento**, dicha tres o cuatro veces y siempre con su imagen.
- **Causa y efecto separados:** primero una cosa y después la otra, nunca a la vez.
- **Un solo secreto visual por cuento**, que nadie nombra (el caracol).
- **Textura suave** en ropa, pelo y madera. Ni más velocidad, ni más cosas moviéndose, ni moralejas.

**Un solo vídeo a la vez** (1-ene-2027, el usuario: «deberíamos hacer solo un vídeo a la vez para hacerlo más rápido»): no se empieza nada del siguiente cuento, ni guion ni voces, hasta que el actual esté guardado y enviado.

## Imagen en horizontal (1-ene-2027, al pasar a lo ancho el episodio 1)
- **Los decorados llenan los lados** con cosas de verdad (muebles, árboles, valla), nunca con pared vacía ni bordes cortados.
- **Quien habla o importa se ve grande:** plano general con los personajes de cuerpo entero para situarse y plano medio o primer plano para la cara.
- **Lo que el niño tiene que buscar se ve a la vez que quien pregunta** (la abuela en la ventana, entre la cama y Farolina).
- **Subtítulo en una sola línea, abajo;** dos líneas solo si no cabe. Nada importante debajo: ni pies que actúan, ni el caracol, ni objetos.
- **Rótulos grandes** («¡UY!», «TOC»): en una zona vacía, nunca sobre una cara ni cortados por el borde.
- **Árbol de los Cuentos:** título y «¡FIN!» a la izquierda; los amigos y el farolillo, a la derecha.

## Equipo de revisión (1-ene-2027, el usuario: «podemos poner agentes que comprueben la calidad… para tener un resultado final de mucha más calidad desde el principio»)
Cinco agentes en `.claude/agents/`, solo para este canal. Revisan y dan APTO o CORREGIR; no cambian nada.

| Agente | Guion, antes de enseñarlo | Hojas de fotogramas, antes de grabar | Vídeo grabado, antes de mandarlo |
|---|---|---|---|
| `infantil-guion` | Sí | | |
| `infantil-psicologia` | Sí | Sí | |
| `infantil-composicion` | | Sí | |
| `infantil-fotogramas` | | Sí | Sí |
| `infantil-sonido` | | Sí (la mezcla) | |

- Trabajan a la vez y por separado. **Nada se graba ni se manda con un defecto GRAVE abierto**; los MEDIOS se corrigen.
- Si dos no están de acuerdo, mandan estas normas; si no lo resuelven, decide Claude.
- Lo que se repita en más de un cuento se convierte en norma aquí, para que no vuelva a pasar.

**Lista de lo que encontraron en el episodio 1** (1-ene-2027). Se comprueba al dibujar cada cuento, antes de llamar a los agentes:
- **Pausa para contestar:** tras la frase que se repite, 1,5 s con el personaje mirando al niño, y un gesto distinto cada vez.
- **La cara va por delante de la frase** y cambia paso a paso (curiosa, desconfiada, seria, preocupada). Nunca sonríe diciendo que algo va mal.
- **Lo que se busca no se ve hasta que se pregunta por ello**, si el niño ya sabe que está a salvo.
- **Lo que se dice es lo que se ve:** si dicen «huerto», hay tomates y no flores. El objeto importante (la galleta de estrella) tiene siempre la misma forma.
- **Nadie ni nada se esfuma:** quien está en la escena sigue en el plano siguiente; los objetos se quedan donde se dejaron; lo que se da pasa de mano a mano.
- **Nadie tapa una cara al cruzar:** se pasa por detrás. Nadie pisa al caracol.
- **El premio del final dura:** la alegría se ve al menos 1 s antes de cambiar de plano, y la merienda o celebración, 3 s con todos dentro.
- **Ningún efecto tapa la palabra que el niño aprende,** y toda acción clara suena (morder, regar, temblar).
- **Entre 4 y 5 minutos,** con las pausas incluidas.

## Estándar de calidad (nada se le manda sin cumplirlo todo)
1. **Guion:** se entiende sin saber nada antes, frases de 10 palabras o menos siempre que se pueda, un problema y una solución, tres repeticiones, al menos una broma que se vea sin sonido y nada peligroso que imitar.
2. **Voz:** cada personaje con su voz fija. Un programa la transcribe y no puede fallar ninguna palabra importante. Sin sonido metálico: las voces se graban solo con `estudio/reparto.py` (reparto fijo), que cambia el tono y el ritmo sin rubberband. Acento de España en todas (z y c bien pronunciadas): las voces llevan `"idioma": "es-ES"`. La revisa `infantil-sonido` antes de animar.
3. **Personajes:** solo desde `estudio/`. Mismos colores, ropa y tamaño; dos brazos y dos piernas; nadie aparece ni desaparece sin entrar o salir.
4. **Imagen:** se mira el cuento entero, un fotograma por segundo como mínimo, y además cada cambio de plano. Nada cortado, flotando, tapando caras ni debajo de los subtítulos.
5. **Sin sonido** se sigue la historia; **sin imagen**, también.
6. **Sonido:** -14 LUFS, la voz siempre por delante de la música, efectos suaves y ningún susto.
7. **Técnica:** 1920×1080, 30 imágenes por segundo, sin fotogramas negros ni congelados.
8. **Continuidad:** se compara con los cuentos anteriores (casas, ropa, voces, quién conoce a quién).
Si algo falla, se corrige y se repite la revisión de esa parte.

## Mapa técnico
- **`estudio/`: biblioteca única** para todos los cuentos, en 1920×1080: `base.js` (Farolina, Migas, abuela, mamá, el caracol, decorados y cámara), `nico.js`, `cerditos.js` (los tres cerditos, sus casas, molinillos, viento y pajarito; se pide en `pagina.monta(..., ["cerditos.js"])`), `osos.js` (la familia de osos, Ricitos, su casa por dentro y por fuera, tazones, sillas y camas), `bosque.js` (Hansel, Gretel, la tía, el bosque, la casa de galleta y sus objetos), `cabras.js` (mamá cabra, los siete cabritillos, su casa y el huerto; suele ir con `osos.js`, que tiene el prado), `emociones.js` (`emo:'tristeza'` en cualquier personaje), `ritual.js` y `ritual.py` (imagen y sonido del farolillo, iguales en todos los cuentos), `reparto.py` (voces), `pagina.py` (monta la página) y `hoja.py` (fotogramas para revisar).
- **Modelo para todos los cuentos: `cuentos/05_farolina_lobo/`.** `guion.md`, `voces.json` (voces), `arma.py` (junta escenas, tiempos y subtítulos), `planos.js` (planos propios), `planos.py` y `suena.py` (música, efectos y mezcla) y `graba.sh` (vídeo final). Sus escenas salen de `dia/2027-01-01-cuento-infantil/largo/escenas.js` y su música de `dia/2027-01-01-cuento-infantil/sonido.py`: no se borran.
- `tiempos.py` (en la carpeta del cuento) añade pausas o recorta silencios sobre la voz aprobada (`voz_base.wav`) sin volver a grabarla. `estudio/previa.py` saca las hojas para los revisores antes de grabar.
- `montaje_hf/graba_lienzo.mjs` graba un lienzo animado (`window.dibuja(t)`).
- `listos/`: vídeos terminados, en orden. `presentacion/`: pruebas aprobadas del ritual, las voces y las emociones.
