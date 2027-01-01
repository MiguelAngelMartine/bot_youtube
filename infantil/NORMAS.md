# NORMAS DEL CANAL INFANTIL (independientes de El Hoyformativo y Grada 47)

**Última actualización: 1-ene-2027.** Decisión del usuario: «Estos vídeos los estoy pensando para un canal nuevo infantil con sus propias normas independiente de los otros dos canales». Aquí manda SOLO este fichero: nada de `NORMAS.md` (pullas, presentador, público de 60 años, fuentes de noticias, estilo visual) se aplica, y nada de aquí se aplica a los otros dos. El canal aún no existe ni tiene nombre.

## Decidido por el usuario
- **Cuentos populares sin derechos de autor, con personajes propios** («Haz un cuento popular tipo Caperucita roja sin derechos de autor con estilo infantil y personajes propios»). Solo la versión antigua de dominio público (Perrault, Grimm…); nada de Disney ni de series conocidas: ni nombres, ni frases, ni canciones, ni diseños.
- **Niños de 2 a 5 años** (1-ene-2027).
- **Sin pregunta final** (el usuario: «es un canal enfocado a niños de 2 a 5 años, no van a escribir comentarios»). Tampoco se piden comentarios ni suscripciones.
- **Canciones, de momento no** (1-ene-2027): probadas cantada y recitada, y la segunda vez con la misma voz de Farolina; el usuario: «Ninguna queda bien». Si se vuelve a intentar, la voz tiene que sonar igual que en el cuento.
- **En Farolina, sin la moraleja de contárselo a un mayor** (1-ene-2027, la quitó el usuario): el cuento acaba con la merienda y «¡FIN!».
- **Estilo: dibujo plano animado con código** («Me ha gustado el plano animado»). La ilustración 3D con IA, descartada.
- **Duración: entre 2 y 3 minutos, en vertical** (el usuario: «quizás un poco corto»; aprobado el 1-ene-2027). Se alarga con historia y juego, nunca con relleno. Nunca de 1 a 2 minutos, lo que peor funcionaba en los canales en español comparados.
- **El que se porta mal lo arregla antes de tener premio** (aprobado con la versión larga de Farolina): el lobo pide perdón, llama a la puerta y pide las cosas por favor.

## Cómo se ha hecho el primero (modelo, «el resultado está muy bien»)
- Español de España. Frases muy cortas, palabras de casa, todo en orden.
- La primera frase plantea el problema. Una frase se repite tres veces para que el niño la diga. Cierra con un final alegre y «¡FIN!».
- El malo asusta un poquito y hace gracia; sin violencia ni armas. Nada que un niño no deba imitar: siempre hay un mayor a la vista o cerca.
- Personajes: **Farolina** (rizos, capa naranja, botas verdes, farolillo), **Migas, el lobo** (azul, gorro lila, bufanda verde) y **la abuela** (moño blanco, gafas, vestido lila). Siempre iguales.
- Voces de Gemini (`voz_escena.py`): narradora Sulafat, Farolina Leda (+2,5 semitonos), lobo Algenib (-1).
- Boca que sigue la voz, movimiento en todos los planos, subtítulos grandes y música propia suave.

## Obligatorio para publicar (normas de YouTube)
- Marcar cada vídeo como **«creado para niños»**: sin comentarios, avisos ni anuncios personalizados.
- Sin marcas, juguetes ni llamadas a comprar. Cada cuento, con historia propia: nada de repetir el mismo con otro nombre.

## Proceso
- Guion → OK del usuario → vídeo → revisión segundo a segundo → Telegram → se sube solo con su orden.
- Solo herramientas gratis.

## Mapa técnico
- `montaje_hf/graba_lienzo.mjs` graba un lienzo animado (`window.dibuja(t)`).
- **Versión larga (2:34):** `dia/2027-01-01-cuento-infantil/largo/`: `voz.py` (voces y segundo de cada palabra), `piezas.js` (mamá, Migas de cuerpo entero, cocina, fachada, arbusto), `escenas.js` (planos), `arma.py` (lo junta todo), `hoja.py` (fotogramas para revisar), `planos.py` (sonido) y `graba.sh`. Para cambiar un trozo se regraba solo ese (`graba_lienzo.mjs`, parámetro de inicio).
- Modelo: `dia/2027-01-01-cuento-infantil/` (`codigo/escenas.js` = planos; `completa.py` junta todo en `codigo/dibujo.js`; `sonido.py` = música y efectos; `codigo/graba.sh` = vídeo final).
