# Instrucciones para Claude en bot_youtube (*El Hoyformativo*)

## Guía única (19-nov-2026, decisión del usuario: «solo tiene que haber una guía para todo, unificada y siempre actualizada»)
- **Todas las normas del canal están en [`NORMAS.md`](NORMAS.md)**: veracidad, neutralidad, guion y voz, formatos, imagen,
  monetización, derechos y proceso. Léela antes de trabajar en guiones, imágenes o vídeos. La siguen igual Claude, los agentes
  de `.claude/agents/` (cada uno lo dice en su cabecera), Gemini/freellmpool (`agente_gemini.COMUNES`, `jornada.comunes`) y
  los scripts. Si algo la contradice, manda `NORMAS.md`.
- **Todo cambio es para TODOS los canales salvo que el usuario diga lo contrario** (19-dic-2026): se aplica a la vez en El
  Hoyformativo y Grada 47 (`jornada.py` y `jornada_futbol.py`, `redactor` y `redactor-futbol`). Tras cada cambio, `sincronia.py`
  (también corre en el pre-commit y al empezar cada jornada) tiene que decir «sin diferencias».
- **Cada decisión nueva del usuario se escribe en `NORMAS.md` en el mismo cambio** (y su fecha de «Última actualización»),
  sustituyendo lo que quede viejo, y se revisa que ningún agente ni prompt diga lo contrario. Si conviene dejar constancia del
  porqué, una línea con la fecha en `oficina/HISTORIAL_DECISIONES.md` (historia, no normas). Nunca se vuelven a crear guías
  paralelas (`LIBRO_DE_ESTILO.md` y `GUION_ESTILO.md` se fundieron en `NORMAS.md`).
- **Canal infantil, aparte** (1-ene-2027, el usuario: «un canal nuevo infantil con sus propias normas independiente de los otros dos canales»): manda solo [`infantil/NORMAS.md`](infantil/NORMAS.md). Ni `NORMAS.md` ni la regla de «todos los canales» le afectan, y sus decisiones se escriben allí.
- **Largos, monográficos y montaje con `presentador.py`:** sus normas están en `oficina/NORMAS_ANEXO_LARGO_Y_PRESENTADOR.md`, parte de la guía única (31-dic-2026); leerlo entero antes de hacer uno.
- Anexos técnicos: `oficina/CONTRATOS.md` (ficheros entre fases y catálogo de escenas), `oficina/EJEMPLOS_GANCHOS.md`,
  `archivo/palabras_vetadas.json`, `archivo/coletillas_evitar.txt`.

## Cómo trabajar con el usuario
- **Responder siempre en español.**
- **Sincronizar git siempre:** tras cualquier cambio de código o de la guía, commit + push a `origin/main`
  (github.com/MiguelAngelMartine/bot_youtube). Esta copia de trabajo ES el servidor (hostname `server`), así que no hace falta
  `git pull` aparte. Los commits terminan con `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **Nunca mostrar secretos:** ni leer `.env`, `client_secret.json` ni `token_youtube.json`. Las claves de Telegram están en el
  `.env` de `../kraken-futures-bot`; solo `notifica.py` las lee.
- **Consentimiento permanente para lo técnico** (24-dic-2026): no preguntar para instalar herramientas gratis, usar las cuentas del canal, lanzar pruebas o desbloquear un vídeo; hacerlo y avisar (NORMAS §9). Las aprobaciones de contenido por Telegram siguen igual.
- **Informar sin que pregunte:** en las tareas largas (renders, jornadas), avisar al terminar, también si falla. Por Telegram
  (`notifica.py`), en lenguaje llano.
- **Tras una corrección de un vídeo, responder y ESPERAR** (20-dic-2026): no se vuelve a montar ni a grabar sin la orden del
  usuario, que puede querer dar normas nuevas.
- **La última norma manda y la anterior se BORRA** (20-dic-2026): nunca dos normas que choquen.
- **Revisar antes de entregar:** mirar los fotogramas de cada escena antes de mandar un vídeo; no darlo por bueno sin verlo.
- **Nada se sube sin pasar antes por Telegram** (22-dic-2026, sustituye a la publicación automática): la jornada manda
  el largo y los Shorts por Telegram y espera; se suben (`subir.py`) solo con el OK del usuario, en los dos canales. Antes de rehacer algo, comprobar en YouTube si ya está
  publicado: lo publicado no se toca.
- Las búsquedas web sencillas se pueden delegar en un ayudante barato; el diseño, el análisis y los cambios de código, nunca.
- No proponer de nuevo lo que el usuario ya descartó (está en `oficina/HISTORIAL_DECISIONES.md`): ritmo «TikTok» de cortes
  en los Shorts, LTX, caricaturas IA, voces de OpenAI/ElevenLabs, voz propia o clonada de personas reales (24-dic-2026: sí se permite convertir con un timbre sintético para canciones, NORMAS §4), estilo tablero, fondos borrosos, emojis animados (12-dic-2026: «no quedan profesionales»), filo de luz de color detrás de los personajes y escenas del pasado en blanco y negro (12-dic-2026).

## Mapa técnico (dónde está cada cosa)
- **EL HOYFORMATIVO Y GRADA 47, PARADOS HASTA NUEVA ORDEN (2-ene-2027, NORMAS §5):** no se hace ningún vídeo en estos dos canales, tampoco a demanda, hasta que el usuario lo ordene. Solo sigue el canal infantil.
- **Si se reactivan, sin vídeos automáticos (29-dic-2026, NORMAS §5):** las jornadas de los dos canales están pausadas en el cron (`#PAUSADO_29DIC`); el usuario elige cada noticia. No lanzarlas sin su orden. Lo que sigue describe cómo funcionan si se reactivan.
- **Jornada:** cron del servidor → `jornada.sh lanza --si-hora 10` (10:30 Madrid) → `jornada.py` (fases con programas y
  Gemini en cada puesto; Opus para escaleta, guiones y Shorts; Claude de respaldo). Si no termina, `claude -p
  "/edicion-diaria"` retoma (`.claude/skills/edicion-diaria/`). `jornada.sh vigila --si-hora 14` avisa si no hay vídeo.
  Consumo en `archivo/consumo.tsv`; objetivo ≤ 8 % semanal del plan de Claude.
- **Recogida:** `recopila.py`, `temas.py`/`temas_gemini.py`, `investiga.py` (dossieres con Gemini), `redes.py`,
  `x_oficiales.py` (lista cerrada de cuentas comprobadas, cookies en `.env`), `ganchos.py`.
- **Guion:** agentes de `.claude/agents/`, `prechequeo.py`, `coletillas.py`, `shorts_guion.py` (`repeticiones`),
  `prevuelo_voz.py` + `voz_calidad.py` (control de calidad de voz y guion, local y gratis). LLM: `gem.py` (Gemini, dos claves) → freellmpool (`~/.local/bin/freellmpool`; desde el 19-dic-2026 con claves gratuitas de Groq, OpenRouter y NVIDIA dadas de alta con `freellmpool keys add`; Mistral descartado: su API ya no es gratis) → con imágenes, `gem._vision_libre` (modelos de visión gratis de OpenRouter/NVIDIA, para la revisión de fotogramas) → Claude.
- **Voz:** `voz.py` (Azure Tristán HD, caché en `cache/voz`, Whisper para tiempos; Orus de Gemini solo para pruebas con `EH_VOZ_GEMINI=1`). Clave con `clave_azure.py`.
- **Estándar visual (29-dic-2026, NORMAS §6):** el Short de Trump y los chips (`dia/2026-12-28-taiwan/shorts/`), hecho con HyperFrames (instalado aparte en `/home/miguel/animacion`, `env.sh`). Lo monta `montaje_hf/hf.py` (motor `motor.js`, guía `GUIA_DIRECTOR.md`, ejemplo aprobado en `ejemplo/`), dirigido por Opus 5.6 en los Shorts de los dos canales; los largos y la reserva, `presentador.py`.
- **Montaje (formato «presentador», SIEMPRE desde el 20-nov-2026):** `presentador.py <fecha> largo|N` con SOLO las imágenes
  de `Imagenes/` (`Fondos`, `Presentador`, `Políticos`; las amplía el usuario; `presentador.py catalogo` las lista; la
  biblioteca COMÚN a los dos canales desde el 19-dic-2026: el fondo que falte se genera gratis con Gemini/FLUX,
  `imagen_fondo.fondo_catalogo`, y el personaje que no esté en ninguna de las dos, `figura_ia`: con OpenAI en Grada 47 y con Gemini en Vertex en El Hoyformativo; los fondos vetados, en `archivo/fondos_vetados.json`) y
  `musica.py`. Descartado hasta nueva orden: `render_ambiente.py`, `ia_vinetas.py`, `motion_comic.py`,
  `biblioteca_ambiente.py`, `fotos.py`, `biblioteca_fotos.py` (siguen en el repo, sin usarse). Miniatura: `miniatura_auto.py`, `imagen_fondo.py`, `miniatura.py`, `director_arte.py`.
- **Grada 47 (canal de fútbol, independiente):** cron → `jornada_futbol.sh --si-hora 07` (7:30 Madrid, antes de la jornada de
  política) → `jornada_futbol.py` (recogida de `futbol/fuentes.py` y X, candidatos con puntuación, guion del Short y del
  largo con `.claude/agents/redactor-futbol.md`, controles, montaje con `futbol/imagenes`, subida con `subir.py
  <fecha>-futbol` (largo, 14:00) y `subir.py <fecha>-futbol shorts` (20:00) a Grada 47). Todo a demanda desde el 29-dic-2026. Todo en `dia/<fecha>-futbol/`.
- **Publicación:** `subir.py <fecha> [shorts]` (privado; `autorizar` si caduca el token), `descripcion.py`,
  `plataforma.py`, `apto_anuncios.py`, `comenta.py` (cron horario), `notifica.py`, `analitica.py`, `informe_semanal.py`.
- **Pendientes conocidos:** consulta con un abogado de propiedad intelectual antes de monetizar; avatar y banner EH a mano;
  «Vídeo relacionado» de los Shorts y fijar comentarios, sin API (no se pueden automatizar); TikTok aparcado (solo API oficial, en borrador).
