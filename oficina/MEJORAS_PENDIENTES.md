# Mejoras pendientes (lista de trabajo, no son normas)

Objetivo del usuario (13-dic-2026): «muchísima más calidad y que los vídeos se monten bien a la primera, sin fallos ni de
imagen ni de sonido». Lista viva: se añade lo que salga al analizar; cuando una mejora se aprueba y se hace, su regla pasa
a `NORMAS.md` y se tacha aquí.

Orden propuesto: 1 → 2 → 3 → 4. Cada paso se prueba sobre Shorts ya montados (nunca sobre lo publicado) y se manda el antes
y después por Telegram.

## 1. Antes de montar (prevención)
- [ ] Diccionario de pronunciación fijo: cada corrección de oído («Gaspár», «el mejor lleva más dos») queda guardada y
      `voz.py` la aplica sola.
- [ ] Normalizar cifras y signos («+2», «8-0», «1-1», %) con reglas fijas, sin depender del guionista.
- [ ] Voz primero: generar voz → control de calidad → audio al usuario por Telegram → solo entonces render.
- [ ] Inventario de imágenes antes del render: fondos, personajes y escudos existen, tienen resolución y recorte limpio.

## 2. Revisor automático de imagen (después de montar)
- [ ] Choques entre elementos fotograma a fotograma (caso: sello «EL DOBLE» sobre el +8).
- [ ] Zonas seguras de Shorts (botones de YouTube abajo y a la derecha; nada cortado).
- [ ] Escenas perdidas: lo pedido en el guion contra lo que sale en el vídeo (caso: mención de Adeyemi bajo un golpe).
- [ ] Hoja de contactos por Telegram: una imagen con un fotograma por escena y su minuto.
- [ ] Autocorrección: si algo falla, recolocar o alargar y volver a comprobar antes de avisar.

## 3. Revisor automático de sonido
- [ ] Volumen estándar de YouTube (−14 LUFS), sin saturación ni picos.
- [ ] Detector de huecos: silencios raros, frases cortadas, música que tapa la voz.
- [ ] Sincronía de subtítulos y golpes con la palabra dicha.
- [ ] Avisos de Whisper en lenguaje llano («*área* se entiende mal en el segundo 22»).

## 4. Calidad de acabado
- [ ] Diseño de sonido: whoosh e impacto en golpes y sellos, «tic» al subir columnas, golpe grave en la destacada, música
      que baja con la voz y corte antes del remate.
- [ ] Plantillas de datos: clasificación con fila resaltada, línea de tiempo, duelo/marcador, captura de la fuente
      subrayada. Al menos una escena «para pausar» por Short.
- [ ] Más calidad de exportación (bitrate/CRF).
- [ ] Mismo tratamiento de color para todos los fondos del canal.
- [ ] Sistema tipográfico fijo (tamaños, márgenes, sombras) en todas las plantillas.
- [ ] Movimiento sutil: cámara lenta sobre el fondo, entrada suave de personajes (sin ritmo de cortes «TikTok»).
- [ ] Poses de personajes frecuentes (Laporta, Tebas, Florentino, Louzán, Negreira); créditos de imagen solo en Grada 47.

## 4b. Postproducción como fase propia (`postpro.py`, propuesta 13-dic)
- [ ] El render entrega por separado imagen, voz, música y efectos (pistas), y la postproducción las mezcla.
- [ ] Cadena de voz «de radio» para la voz de Azure: ecualización, compresión suave, de-esser y limitador.
- [ ] Mezcla: la música baja sola con la voz; capa de efectos de sonido; volumen final a −14 LUFS.
- [ ] Imagen: el mismo tratamiento de color (LUT) para todo el canal, nitidez ligera y exportación de alta calidad.
- [ ] Se puede repetir sobre un vídeo ya montado en 1-2 minutos, sin volver a renderizar (10 min).
- [ ] Al terminar pasan los revisores de imagen y sonido; solo entonces se entrega.

## 5. Medir y aprender
- [ ] Retención por segundo de cada Short con `analitica.py`, con resumen semanal por Telegram de dónde se va la gente.
- [ ] Cada fallo nuevo se guarda como caso de prueba que el revisor comprueba en todos los vídeos siguientes.

## 6. Robustez de la jornada
- [ ] Avisar días antes de que caduque la autorización de YouTube.
- [ ] Si Gemini se satura, pasar a la alternativa antes de agotar el tiempo (caso: largo del 12-dic perdido).
- [ ] Acelerar el render (aplazado por el usuario el 12-dic): vista previa rápida, Whisper en paralelo, portada en la
      misma pasada.

## 7. Agentes
- [ ] Verificador de Grada 47: comprueba cifras y citas del Short contra el dossier antes de enseñar el guion.
- [ ] Revisor visual de Grada 47: mira la hoja de contactos y el informe de los revisores automáticos.
- [ ] Analista de retención semanal que convierte los datos en cambios concretos para guiones y portadas.

## Prueba sobre el Short 8-0 (13-dic-2026, copia en `dia/2099-12-21-futbol`, sin tocar lo publicado)
Hecho y probado (todo tras variables de entorno, apagado por defecto hasta que el usuario lo apruebe):
`revisor_imagen.py` (EH_REVISA: choques, rayas que cruzan texto, zonas de YouTube, escenas perdidas, hoja de contactos),
`revisor_sonido.py` (LUFS, pico, silencios, voz sobre música), `postpro.py` (pistas EH_PISTAS, voz «de radio», música
con hueco, volumen en dos pasadas, color y nitidez, una sola compresión; EH_SIN_PERDIDA en los intermedios),
EH_ZONAS_SEGURAS (nombres y gráfica de columnas por encima de la franja de YouTube; raya del doble sin cruzar números),
EH_SONIDO2 («tic» por columna, música fuera antes del remate).
Resultado: lo que más se nota es la imagen (el revisor encontró nombres y escudos tapados por YouTube y la raya cruzando
el «+3»); el sonido del original ya estaba en −14,8 LUFS, así que ahí la mejora es de matiz y la decide el oído del usuario.
Ya existían antes de la prueba: diccionario de pronunciación (voz.py), efectos reales (canal/sfx), música que se aparta de
la voz, −14 LUFS, acercamiento lento del fondo, informe de retención semanal (retencion_*.md).
No probado aquí: plantillas nuevas, poses (créditos de imagen), tipografía, verificador y agentes, robustez de la jornada.
