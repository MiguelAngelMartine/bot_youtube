# NORMAS DEL CANAL INFANTIL (independientes de El Hoyformativo y Grada 47)

**Última actualización: 1-ene-2027.** Decisión del usuario: «Estos vídeos los estoy pensando para un canal nuevo infantil con sus propias normas independiente de los otros dos canales». Aquí manda SOLO este fichero: nada de `NORMAS.md` (pullas, presentador, público de 60 años, fuentes de noticias, estilo visual) se aplica, y nada de aquí se aplica a los otros dos. El canal aún no existe ni tiene nombre.

## Decidido por el usuario
- **Cuentos populares sin derechos de autor, con personajes propios** («Haz un cuento popular tipo Caperucita roja sin derechos de autor con estilo infantil y personajes propios»). Solo la versión antigua de dominio público (Perrault, Grimm…); nada de Disney ni de series conocidas: ni nombres, ni frases, ni canciones, ni diseños.
- **Niños de 2 a 5 años** (1-ene-2027).
- **Sin pregunta final** (el usuario: «es un canal enfocado a niños de 2 a 5 años, no van a escribir comentarios»). Tampoco se piden comentarios ni suscripciones.
- **En las canciones, la misma voz del personaje que en el cuento** (1-ene-2027, el usuario: «Las voces de las canciones no quedan bien, son muy distintas a las del vídeo»). Se parte de su voz ya procesada (`infantil/canta.py`), sin cambiarle el timbre, y se manda siempre pegada a frases del cuento para compararla.
- **Estilo: dibujo plano animado con código** («Me ha gustado el plano animado»). La ilustración 3D con IA, descartada.
- **Duración: unos 2 minutos y 45 segundos, en vertical, siempre por debajo de 3 minutos** (el usuario: «quizás un poco corto»; aprobado el 1-ene-2027). Se alarga con historia, canción y juego, nunca con relleno. Nunca de 1 a 2 minutos, lo que peor funcionaba en los canales en español comparados.
- **El que se porta mal lo arregla antes de tener premio** (aprobado con la versión larga de Farolina): el lobo pide perdón, llama a la puerta y pide las cosas por favor.

## Cómo se ha hecho el primero (modelo, «el resultado está muy bien»)
- Español de España. Frases muy cortas, palabras de casa, todo en orden.
- La primera frase plantea el problema. Una frase se repite tres veces para que el niño la diga. Una sola lección, en palabras de niño. Cierra con la lección y «¡FIN!».
- El malo asusta un poquito y hace gracia; sin violencia ni armas. Nada que un niño no deba imitar: siempre hay un mayor a la vista o cerca, y la protagonista se lo cuenta.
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
- Modelo: `dia/2027-01-01-cuento-infantil/` (`codigo/escenas.js` = planos; `completa.py` junta todo en `codigo/dibujo.js`; `sonido.py` = música y efectos; `codigo/graba.sh` = vídeo final).
