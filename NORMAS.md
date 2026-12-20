# GUÍA ÚNICA DE *El Hoyformativo* — normas que se cumplen SIEMPRE

**Última actualización: 20-dic-2026 (la toma aprobada es la del vídeo: tomas de prueba con `voz_prueba.py`, §9; un club sale con su escudo, nunca con una figura inventada, §6); 19-dic-2026 (largos de 1:30, 230-250 palabras y 3 piezas, en los dos canales, §5; un solo guionista para los dos canales con guía de oficio y ejemplos, `guionista.md`, §4; las normas y los cambios son COMUNES a todos los canales salvo que el usuario diga lo contrario, cabecera; biblioteca de imágenes COMÚN a los dos canales y fondos sin OpenAI —OpenAI solo para personajes que falten en Grada 47—, §6; HILO CONDUCTOR Y SENCILLEZ en el largo de los dos canales: un relato con un hilo del día, entrada con opinión, cada cita presentada, enlaces por el sentido y no por etiquetas, una cifra por pieza, 3 piezas mejor que 4 apretadas y un paso final del guionista que relee el largo entero, §5; arranque con un comentario irónico del presentador que crea expectación, no con una cita, como el Short de Cancelo; la fluidez de la voz, lo más importante, §6; los guiones que pide el usuario los escribe directamente el agente guionista, §4; el ESTÁNDAR DE ORO —el Short del gato de Laporta— es de TODOS los vídeos de los dos canales, también los largos: cada pieza del largo con escena a medida, golpes y fondos por cita y por tramo, y voz a temperatura 1,0 sin punto final —el usuario: «los vídeos largos son muy aburridos… las normas son para todos los vídeos de todos los canales»—, §6 y §4); 18-dic-2026 (ESTÁNDAR DE ORO de los Shorts: el del gato de Laporta, `dia/2026-12-18-gato-futbol` —«Este es el estándar que quiero»—, §6; OpenAI solo para crear las personas que falten en el catálogo: NUNCA para portadas ni miniaturas —el usuario: «OpenAI es para crear personas que no tenemos»—; las portadas profesionales se hacen con medios gratuitos, §6); 17-dic-2026 (tres ganchos por Short en los dos canales, el guionista elige y se mandan por Telegram, §4; Whisper large-v3 para el control de calidad y las transcripciones y small para los tiempos de los subtítulos, §4; datos oficiales del INE y BOE y desmentidos publicados por los verificadores antes de la mesa, §2; Grada 47 con sus propias listas de reproducción; lecciones de la retención real para el guionista cada lunes); 16-dic-2026 (El Hoyformativo con el estilo visual de Grada 47: mismo presentador, fondos por tramos, 6-9 golpes, escena cifra, portada cartel con caras y letreros difuminados, §6; El Hoyformativo deja de ser neutral: pullas super fuertes e irónicas a quien salga en cada noticia, sin equilibrio ni reparto entre partidos, con los mismos límites que Grada 47 —hechos con fuente, citas literales, nada de delitos sin sentencia, sin insultos propios, `nota` en la descripción—, §3; el defensor de la neutralidad pasa a vigilar solo esos límites; «Gerard» se le escribe «Yerard» a la voz, prueba B del Short de Gerard López; las jugadas reales con foto de agencia se recrean con IA sin caras reconocibles y a pantalla completa —`fondos_tramos` con `sin_presentador`—, el usuario elige la recreación frente a fotos sin licencia); 15-dic-2026 (el guion se aprueba antes que la voz, §9); 14-dic-2026 (sin brillos en las gráficas, §6; control previo antes de montar, `previo.py`, §9; las menciones de personajes duran 2,5-4,5 s, §6; el remate final, una frase completa con nexo, nunca frases cortas a golpes, §4; voz de todos los vídeos: Tristán a +16 %, temperatura 1,5, cifras más lentas, sin pausas añadidas, §4; Tristán «expresivo» —pausas antes de los remates, cifras más lentas, temperatura 1,5— como estándar, §4; la voz vuelve a Tristán en los dos canales tras probar Orus de Gemini, §4; la voz se aprueba antes de montar, §9; VOZ OFICIAL de los dos canales: Orus de Gemini con deje murciano suave, §4; acabado y revisión automática de cada Short: postpro.py, revisor_imagen.py, revisor_sonido.py, zonas seguras de YouTube; §9); 12-dic-2026 (gráfica «columnas» con escudos reales y columna destacada agresiva, `portada_rotulo`; «Gaspart» se le escribe «Gaspár» a la voz, prueba B; letra de TODAS las portadas de los Shorts: Bangers —el usuario, comparativa de 9 letras, «la 9, para todas las portadas a partir de ahora»—; `portada_fuente` en el guion la cambia solo si se pide; el crédito de OpenAI —figuras, fondos, miniaturas y oído de voz— se usa SOLO en Grada 47: `imagen_fondo.es_g47()` deja la clave vacía fuera del canal de fútbol, y El Hoyformativo tira de Gemini/FLUX o de lo que ya hay en el catálogo; portada de Short con hasta cuatro personas; golpes que caen con efecto muelle, tiemblan y brillan, con estilos «tachado» y «corazon»; sonidos reales de `canal/sfx` en lugar de los sintéticos; karaoke con pastilla amarilla fija; contador animado en las cifras; escena «pareja» —dos personas juntas con un corazón que late, `parejas` en el guion—; listas más grandes con sellos que tiemblan; emojis animados y Remotion, descartados; en el fondo de los Shorts, luz viva —focos que laten y motas de luz, `luz_viva`, por defecto— y tono de color según la historia —`"tono": "frio"` en los escándalos, `"calido"` en la ironía—; filo de luz con el color del club detrás de los personajes y escenas del pasado en blanco y negro, descartados: «no me gustan como quedan»); 9-dic-2026 (ningún vídeo se da por terminado sin pasar todos los controles de calidad, también `voz_calidad.py` con Whisper sobre la voz limpia; nada de citas de una palabra ni trozos de cita en mitad de una frase, que entrecortan la imagen); 8-dic-2026 («Racing» se le escribe «Rácin» a la voz, prueba A: lo leía en inglés y la voz lo lee todo en español; excepción a «sin preguntas en mitad del guion»: batería de 2-3 preguntas retóricas cortas antes del remate, con prueba de voz); 7-dic-2026 (en los Shorts con `voz_sin_comas`, dos puntos solo ante una cita: fuera de ellas la voz cambia de tono —prueba B: se enlaza de corrido, «…paga porque…», «…cafecito y ya van…»—; narración de los Shorts en estilo radio: frases enlazadas con «porque», «pero», «donde», como quien lo cuenta, nunca un telegrama de frases sueltas; si la voz pausa en cada coma y suena cortada, el Short puede llevar `voz_sin_comas: true`: la voz no lee las comas y el subtítulo las mantiene —sustituye, para ese Short, a «la voz SÍ pausa en las comas» del 1-dic—; escena «duelo»: dos columnas gigantes, la destacada sale disparada con fogonazo, temblor y sello —gráficas «escandalosas» que pidió el usuario—, siempre desde cero); 6-dic-2026 (Short de hechos sin juicio de valor (AESAF): cuando el guion junta hechos que pueden leerse como insinuación contra personas con nombre, la descripción lleva una «nota» aclaratoria —`nota` en el JSON del Short—: lo que NO consta (sanción, incumplimiento) y el estado real del caso; la portada puede mantenerse; «Tchouaméni» se le escribe «Chuaméni» a la voz, prueba A; la voz suena más fluida con menos puntos: en los Shorts, frases cortas seguidas se unen con comas o dos puntos y sin puntos suspensivos, y el guion puede fijar `voz_temperatura` (el usuario elige «Fluidez 3»: temperatura 1,0, más regular, en el Short «Tan limpio como sus cuentas»); antes de subir, `subir.py` espera a que no haya un render del día en marcha y comprueba que el mp4 está entero); 5-dic-2026 (portada «cartel» para frases cortas: mayúsculas, letra Anton y mucho más grande —`portada_estilo: "cartel"`, el usuario con «Se vende»—; «VIP» se le escribe «vip» a la voz para que lo lea como palabra, prueba A; escena «lista»: renglones que salen al nombrarse con un sello estampado —«VENDIDO», «EN VENTA»—; «Manchester City» se escribe entero y la voz lo lee en inglés con `<lang en-GB>` (`voz.IDIOMA`; prueba H del usuario; sustituye a «City» tal cual del 4-dic); la Juventus se escribe «Juventus» y la voz lee «Yuventus» (`ESCRIBE`, prueba N; «Juve» salía mal según la toma); escena «columnas»: gráfica de columnas de menos a más que salen al nombrar cada equipo, con la destacada en amarillo y su remate —«MÁS DEL DOBLE»—; un golpe que roza una escena se recorta en lugar de quitarse; «debería pitarlo» lo leía mal la voz: el usuario elige la prueba C, «tendría que pitarlo»; en los guiones, «tendría que» en lugar de «debería» + infinitivo; la escena «documento» muestra solo lo que lee la voz —basta con 2 palabras literales—, nunca texto de más; Grada 47 NO es neutral: la ironía va a lo más polémico, sin reequilibrar ni repartir entre clubes; si eso es más a menudo el Barça, salen más vídeos del Barça; El Hoyformativo sigue neutral; cruce «promesa / realidad»: el presentador puede ser una de las dos partes del cruce, en pantalla con su globo, frente al personaje; durante ese cruce comparte el fondo del personaje —excepción a «siempre a pie de campo»—; un trozo de la narración puede ir sobre un fondo propio, p. ej. una pantalla partida de comparación, con el presentador apartado; todo dato del guion, real y con su fuente, también los que van en broma); 4-dic-2026 (los Shorts terminan en el remate que enlaza con la portada, en bucle, sin pregunta ni «Te leo en comentarios» en la voz —la pregunta va en la descripción—; la portada cubre 1,4 s, lo mismo que el gancho, sin destello; el presentador de Grada 47, SIEMPRE a pie de campo, en Shorts y largo; «PSG» se le dice a la voz con fonética IPA `pe ˈese ˈxe` (`voz.FONETICA`; prueba C del usuario: tal cual y como «pe ese ge» sonaba raro); «City» y «sheriff» se quedan como los dice Tristán, prueba A; el acercamiento de la portada del primer segundo, continuo y sin saltos —recorte con decimales, no `zoompan`—); 3-dic-2026 («Chiringuito» con transcripción fonética IPA, prueba D; el primer segundo de cada Short, una portada de calidad tipo miniatura, para TikTok; la voz lee TODO en español de España: «Page» se le escribe «Paje» —«García-Paje», prueba D—; forzar `<lang es-ES>` no basta, así que cada palabra que suene a inglés se escribe a la española en `ESCRIBE`, y antes de grabar se avisa por Telegram de las palabras que pueden sonar a inglés, una vez por palabra (`voz.extranjeras`, `archivo/extranjeras_ok.json`); el largo, de los dos canales, se manda SIEMPRE por Telegram al subirlo; si pasa de 50 MB, una copia comprimida); 2-dic-2026 (la voz sigue siendo Tristán HD, de pago (prueba A/B del usuario contra la voz normal gratuita); la voz de Azure pasa a pago por uso: Tristán HD siempre se paga y la voz normal tiene 0,5 millones de caracteres gratis al mes; `uso_voz.py` cuenta lo que se lee, avisa por Telegram y lo resume en el informe semanal; nueva estrategia: 1 Short y 1 vídeo largo al día por canal; el largo de Grada 47: resumen de las 3-4 polémicas del día de Madrid y Barça en formato conversación, unos 2 minutos, a las 14:00, con la jornada de fútbol a las 7:30; nunca un personaje con la cara en sombra: quien falta se crea con IA y, si no se puede, su frase la lee el presentador; los personajes de rol con camiseta quedan fuera); 1-dic-2026 (el fondo del presentador de fútbol, un sitio de fútbol —sustituido el 4-dic: SIEMPRE a pie de campo—; conversación cara a cara en los dos canales: cuando dos personas se cruzan citas, los dos en pantalla y el globo de quien replica se actualiza; Grada 47 con las MISMAS normas de ritmo, entonación, guion y lectura que el canal de política; sin preguntas en mitad del guion —solo la del cierre— y toda cita con la frase que la presenta y explica; la voz SÍ pausa en las comas (prueba A/B: el usuario elige con comas); «Bellerín» se le escribe «Beyerín» a la voz; «CEOE» se le escribe «Ceoe» a la voz (2-dic, prueba B); «Page» se le escribe «Paje» a la voz (3-dic, prueba D: «García-Paje»); los números con decimales se le dicen a la voz con «con» («3,38» → «tres con treinta y ocho»; en pantalla, «3,38»; prueba C del 2-dic), y el «uno» final concuerda con lo que sigue («seis con veintiuna faltas», «ocho con veintiún millones»; prueba C); si la voz parte mal una cita literal («Vamos, primeros,»), se le escribe con punto en `ESCRIBE` sin tocar el texto en pantalla; personajes de rol con camiseta en lugar de siluetas; la entrevista se atribuye a quien la hizo; noticias sin caras: siluetas de perfil con filo de luz; formato conversación: 2-4 personas con su versión, vídeos transcritos; el modelo del Short del VAR: escena de dentro, personas, decorados, pregunta de dos bandos; incentivo visual: escena «barras» y palabras clave repartidas; quien_citas manda; Shorts: primer fotograma con impacto y caras de quien se nombra; futbolistas con su equipación real; la cita de un medio sale en un recorte de periódico; el presentador de Grada 47 sin la mano en la barbilla; en el largo, el plano cercano del presentador crece hacia abajo y una figura que se sale del encuadre es siempre CORREGIR; OpenAI con crédito: personajes y fondos que falten se generan y se guardan en la biblioteca, en los dos canales; Fútbolgate, fuente de Grada 47: lo que afirma, atribuido; lo que insinúa, no; noticias sin personajes: la cifra y el documento hacen de personaje —escenas «cifra» y «documento» en el sitio del presentador—; el tono es ironía y sarcasmo, no guasa; el día después de unas elecciones: largo monográfico de las reacciones al resultado y Short del partido que se hunde, con las cifras del escrutinio oficial y sin confundir «sin escaños propios» con «sin diputados»); 29-nov-2026 (Grada 47: si no hay polémica de partido, polémica institucional; una historia, un Short; Grada 47 prioriza Real Madrid y Barça; los Shorts, sin miniatura ni portada; canal de YouTube propio para el fútbol; Abascal sale siempre con su figura buena; todo recorte de grupo con sufijo `_grupo`; día de elecciones: largo monográfico y un Short de lo que dicen los líderes al votar; las grafías escritas para la voz no son erratas; en las citas, sin coma ante un vocativo final y punto ante «Pero» si empieza otra idea, porque la coma deja el tono en el aire; «Bellingham» se le escribe «Bélingam» a la voz; el presentador de fútbol con las mismas seis poses que el de política y la cabeza recta; el presentador no anuncia su ironía —nada de «esto lo digo yo»—, se entiende por su imagen; los 45 s de los Shorts son un tope de referencia: pasarse unos segundos no obliga a rehacer; la figura IA de un personaje va vestida según su papel en la noticia —árbitros con equipación de árbitro sin logos—, con nombre completo «NombreApellido»; un Short con varios personajes da el cargo de cada uno en `cargos`); 28-nov-2026 (ESTÁNDAR VISUAL aprobado tras las pruebas: relevos con corte seco a la vez que el fondo, subtítulos por frases sobre franja, cita larga por partes, cambio de pose y plano del presentador en los tramos de más de 5 s, poses extra por cita, acercamiento lento y continuo del fondo, palabras del remate en grande con golpe de bombo y efectos de sonido suaves —sustituye a «fondo estático, sin zoom» y «sin efectos de sonido»—; toda imagen generada con IA se guarda en el catálogo para reutilizarla; en los cruces, cada cita en el fondo de su persona —`fondos_quien`— y el presentador en un fondo neutral; figura nueva para quien falta, automática: ChatGPT `gpt-image-2` desde sus fotos reales y el estilo del catálogo, se guarda en `IA/` y se avisa por Telegram; «Chiringuito» se le dice a la voz con transcripción fonética IPA `tʃiɾiŋˈɡito` (`voz.FONETICA`; 3-dic, prueba D; sustituye a «Chirin-guito»); el guion es la «partitura» de Tristán: signos medidos con Whisper large-v3 — punto y nexo para enlazar, nada de comas tras incisos, dos puntos para las citas, frases de 15 palabras entre pausas —; control de voz con Whisper large-v3 y uniones entre frases; 27-nov: estilo modelo «ironía enlazada»: la pulla va dentro de la frase que la provoca, con conectores, nunca suelta; las imágenes con fondo se recortan solas con `recorta_imagenes.py`; guion como un relato fluido y conexo, nunca un telegrama; primero el largo a las 14:00 y después los Shorts a las 20:00 y 22:00 con el enlace al largo; brief de miniaturas: caras grandes, 2-4 palabras, comillas solo si es literal, cuatro diseños y juez con `miniatura_pro.py`; publicación AUTOMÁTICA: el largo y los Shorts se suben solos, privados y programados en su franja, con aviso por Telegram, sin esperar el OK; los Shorts llevan portada propia en el primer fotograma y de miniatura; 26-nov: los rasgos de la cara de los políticos son intocables: nada de posturas generadas por IA que cambien la cara; formato «presentador» SIEMPRE con personajes estáticos; «¡Virgen del camino seco!» vetada; catálogo de políticos con subcarpetas y nombres «NombreApellido»; 21-nov: control de calidad de voz y guion local; la voz no cambia de ritmo en coletillas; voz «A3 + B3»: temperatura 1,2 y diccionario SAPI; «mitin/mitines» fuera de la lista negra al ir en el diccionario; cierre de los Shorts como antes; nunca estirar la voz grabada; «enterarais» escrita con tilde para la voz; pausa al cerrar y abrir las citas de la narración; voz en LECTURA ENTERA como estándar: el guion gestiona las pausas; globos de cita solo con su personaje y nunca superpuestos; Short de cruce de declaraciones por encargo; 22-nov: voz +8 % de velocidad salvo el cierre; «mitin» fuera del diccionario; el Short de cruce modelo como norma; nada se solapa nunca: relevo limpio en cada cambio de escena; sin efectos de sonido al entrar o salir; nunca se adivina quién dice una cita; X como fuente de los cruces, también en el largo; un cruce son varias voces sobre la misma historia, sin exigir respuesta directa ni equilibrio; «Ester» se le escribe «Estér» a la voz; largo de 2 minutos como mucho con el cruce más duro primero; miniatura «duelo»; etiquetas y hashtags con las búsquedas reales de YouTube).**

Esta es **la única guía del canal**. La siguen todos por igual: Claude (sesiones y agentes de `.claude/agents/`), Gemini y
freellmpool en `jornada.py`/`agente_gemini.py`, y cualquier script que genere guion, imagen o vídeo.
- **Si algo de otro fichero (un agente, un prompt, CLAUDE.md, un comentario de código) contradice esta guía, manda esta guía.**
- **NORMAS COMUNES A TODOS LOS CANALES** (19-dic-2026, el usuario: «cuando se haga un cambio, siempre siempre, si no se indica lo contrario, es un cambio para todos los canales; las normas tienen que ser comunes para todos los canales»). Toda decisión, norma o arreglo vale a la vez para El Hoyformativo y Grada 47 (y para los canales que vengan): se aplica en `jornada.py` y en `jornada_futbol.py`, en `redactor` y en `redactor-futbol`, en los dos catálogos. Solo es de un canal si el usuario lo dice. Las diferencias que ya existen y el usuario decidió (temas, marca, horarios, OpenAI solo en Grada 47) siguen. **Vigilancia** (19-dic-2026, el usuario: «muy importante: los dos canales tienen que estar siempre sincronizados; si hago un cambio en uno se tiene que hacer en todos»): `sincronia.py` compara los controles de las dos jornadas, las normas clave de los dos guionistas y la biblioteca común; corre al empezar cada jornada (aviso por Telegram si hay diferencias) y antes de cada commit. Las dos jornadas usan las MISMAS funciones donde se puede (p. ej., Grada 47 llama al control de voz del largo de El Hoyformativo), no copias. Cada canal comenta y sube SOLO con su propia cuenta.
- **Cada decisión nueva del usuario se escribe AQUÍ en el mismo cambio** (y se actualiza la fecha de arriba), sustituyendo
  lo que quede viejo: nunca se añade una norma nueva dejando la antigua contradictoria. La historia de cada decisión está en
  `oficina/HISTORIAL_DECISIONES.md` (solo consulta, no son normas).
- Anexos técnicos (no son normas, son formatos y datos): `oficina/CONTRATOS.md` (ficheros entre fases y catálogo de
  escenas), `oficina/EJEMPLOS_GANCHOS.md` (ganchos elegidos por el director), `archivo/palabras_vetadas.json` (palabras que
  la voz dice mal) y `archivo/coletillas_evitar.txt` (coletillas usadas estos días).

Objetivo: canal diario de política española **monetizable**, **plural**, con **hechos reales y contrastados**, **sin riesgos
legales** y con **tono desenfadado** que enganche. Esto no es asesoramiento jurídico: antes de monetizar, consulta breve con un
abogado de propiedad intelectual.

---

## 1. Identidad
- Canal ***El Hoyformativo***. Lema: «La actualidad, en un minuto» · «Noticias · Contexto · Opinión».
- Logo **EH**: «EH» blanco en círculo azul noche con aro amarillo (`genera_video2.logo`). Nombre «EL HOY FORMATIVO»
  («FORMATIVO» en amarillo). Urni ya no sale en los vídeos ni se nombra.
- Paleta: azul noche `#101C34` (estructura), blanco (texto), amarillo `#FACC15` (palabras clave), rojo `#E52521` (solo
  alerta y polémica, poco).
- Música propia (`musica.py`). Voz: ver §4.

## 2. Veracidad: todo lo que sale es real y contrastado
- Cada dato viene de **al menos dos medios**, o va **atribuido** al único que lo publica. La atribución a medios va **en
  pantalla** («según X» y el recuadro FUENTES), **nunca en la voz**. La voz sí dice quién afirma algo y si no está confirmado
  («sin confirmación oficial», «está previsto»).
- Cada frase se comprueba contra el **texto completo** de las noticias, no solo contra los titulares. Nada de cifras, fechas,
  lugares ni detalles que no estén en las fuentes («por la mañana» sin fuente, no). Si hay duda, se quita.
- **Citas literales intactas**, entre «», con nombre y cargo de quien las dice. Lo literal es solo lo que el medio pone
  entre comillas, nunca su paráfrasis. Nada de citas parciales del periodista.
- **Si lo han dicho, se cita**, haya pruebas o no: va como afirmación o acusación de alguien con nombre, nunca como un hecho,
  y se busca la respuesta del aludido.
- Una sola encuesta no es una tendencia.
- **Datos oficiales y desmentidos** (17-dic-2026, mejoras 4 y 5 aprobadas por el usuario): la jornada saca cada día
  `dia/<fecha>/datos_oficiales.md` (INE: IPC, paro EPA, PIB; BOE: disposiciones generales y nombramientos de altos
  cargos) para las escenas de dato, con la fuente oficial y su fecha; y antes de la mesa de control,
  `revision/verificaciones.md` con lo que ya han desmentido los verificadores (EFE Verifica y, con clave
  `FACTCHECK_API_KEY`, Google Fact Check: Maldita, Newtral, AFP…) sobre las personas del día. Dar por bueno algo
  desmentido es CORREGIR. Los datos oficiales solo entran si tocan la noticia.
- Las imágenes corresponden a lo narrado. Nunca sale una persona que no aparece en la noticia.
- **La foto de una cita es la de QUIEN LA DICE** (no la del destinatario). Mejor sin foto que con la cara equivocada
  (cuidado con apellidos compartidos: García, Sánchez, Díaz…).
- Nunca imágenes realistas generadas con IA de personas reales ni de hechos que parezcan reales.
- Redes: un mensaje en la cuenta **oficial** de un político es una declaración («<nombre>, en X»). Solo cuentas comprobadas.
  Nunca capturas de X: la cita va en nuestra tarjeta.

## 3. Pullas fuertes y salseo (El Hoyformativo deja de ser neutral, 16-dic-2026)
- **El salseo es el eje del canal:** cruces de declaraciones, reproches, acusaciones y respuestas, con las frases literales de
  más gancho. Cada ataque con su respuesta si la hay; si no la hay, **solo la cita** (nunca «no ha respondido»).
- **Plural:** fuentes de todo el espectro (El País, elDiario.es, Público, La Vanguardia, RTVE, Europa Press, EFE, 20minutos,
  El Confidencial, El Mundo, ABC, La Razón). Las fuentes plurales son para contrastar los hechos, no para repartir el tono (16-dic-2026).
- **Tono: pullas SUPER FUERTES e irónicas a quien salga en la noticia, sin neutralidad ni equilibrio** (16-dic-2026, el
  usuario: «No tenemos que ser neutrales: según quién salga en la noticia, a ese le damos una pulla fuerte; no tenemos que
  ser equilibrados: si en la noticia sale alguien del PP le damos fuerte, y si no sale otro no pasa nada; en otra que sí
  salga le damos fuerte también. Pullas super fuertes e irónicas»; sustituye a «ironía y sarcasmo sobre todos por igual,
  nunca tomar partido» del 30-nov y al reequilibrio). Cada vídeo va a por los protagonistas de SU noticia, sean del partido
  que sean, con ironía y sarcasmo afilados, como en Grada 47. **No se reparte ni se reequilibra**: ni dentro del vídeo ni
  entre vídeos, ni cuota por partido. Ni guasa ni chistes blandos.
  - **Lo que NO cambia (límites, igual que en Grada 47):** todo dato real y con su fuente; citas literales y en su contexto;
    nada se da por cometido sin sentencia firme ni se afirman delitos sin pruebas (derecho al honor: «corrupto», «ladrón»,
    «mentiroso» no se dicen como hechos; la ironía lo deja ver con los datos); sin insultos propios ni tacos; si el guion
    junta hechos que pueden leerse como insinuación contra alguien con nombre, la descripción lleva su `nota` aclaratoria
    (estado real del caso, lo que no consta).
  - **La palabra «zasca» NO se usa NUNCA** (19-nov-2026, el usuario), en ninguna forma («menudo zasca», «zasca en toda
    regla»…): ni en el guion, ni en pantalla, ni en títulos o etiquetas (la etiqueta de los Shorts es RÉPLICA, §5). Lo
    comprueban `prechequeo.py` y `shorts_guion.vetadas`.
  - La mesa de control vigila los límites de arriba, **no toca el estilo** (sarcasmo, pullas, coletillas, frases hechas) ni
    pide equilibrio.
- Los conectores no añaden lo que la fuente no dice: «por eso», «tras», «sin embargo»… solo si el dossier lo dice.
- **Insultos y tacos:** descalificaciones políticas literales sí (entre «»), en cualquier sitio. Insultos vejatorios, solo
  dentro de la pieza: **nunca en los primeros 30 s, la miniatura ni el título**. Tacos, **nunca** («con un insulto que no
  reproducimos»). Títulos y miniaturas, sin tacos ni insultos personales (`apto_anuncios.py`).
- Isabel Díaz Ayuso tiene mucho gancho: si ha dicho algo relevante, sale, y con la misma pulla fuerte que cualquiera que salga.

## 4. Guion y voz
### Quién escribe
- **El guion lo escribe SIEMPRE Claude Opus** (largo y Shorts). Gemini y freellmpool pueden preparar material, pero no el
  texto final. Cada Short usa **solo su propio contexto** (nada de material de otro Short o pieza).
- **UN SOLO GUIONISTA PARA LOS DOS CANALES** (19-dic-2026, el usuario: «vamos a centrarnos en el guionista»): el oficio está en `.claude/agents/guionista.md` (guía corta con los ejemplos de oro aprobados por el usuario, lo que rechazó con sus palabras y una autocrítica obligatoria antes de entregar) y **manda en estilo** sobre los ficheros de canal (`redactor.md`, `redactor-futbol.md`), que solo aportan formato y lo propio de cada canal. Los encargos de la jornada ya no repiten instrucciones de estilo: remiten a la guía. Cada guion nuevo que el usuario apruebe o rechace con un comentario se añade a sus ejemplos. **Pullas agresivas por defecto** (19-dic-2026, el usuario: «si las pullas son más agresivas tienen más impacto»): el guionista sube un punto la mala leche de cada pulla antes de entregar, siempre dentro de los límites de §3.
- **Los guiones que pide el usuario los escribe DIRECTAMENTE el agente guionista** del canal (`redactor-futbol` en Grada 47,
  `redactor` en El Hoyformativo), que tiene las directrices (19-dic-2026, el usuario: «cuando te pida un guion, que lo haga
  directamente el guionista que tiene las directrices de cómo lo tiene que hacer»). Claude le pasa la idea, las fuentes y
  los límites, y enseña el guion entero antes de la voz; no lo escribe a mano.

### Tono «Vikingo Blanco / La Pulla»
- Español de España, desenfadado, coloquial, como contándoselo a un amigo en un bar; plural (ver §3). Un guion **plano** de
  lector de titulares es un fallo tan grave como el partidismo.
- Verbos coloquiales («suelta», «va y dice», «le contesta», «se queda tan ancho») en vez de «aseguró», «afirmó», «por su parte».
- Conectores orales («Mira…», «Vale…», «A ver…», «Y claro…», «Pues resulta que…», «Agárrate…»), segunda persona de vez en
  cuando («fíjate», «imagínate»), complicidad con el espectador.
- **1-2 coletillas de la paleta por pieza y por Short** (abajo), adaptadas al contexto, bien colocadas, sin amontonarlas.
  Cada coletilla sale **una sola vez por vídeo** y **no se repite hasta pasados 5 días** (`coletillas.py`).
- La **corrección** (si la hay) va honesta y directa, sin chascarrillos.

### Estructura de cada pieza y de cada Short
- **Gancho primero:** la frase literal de más impacto (3-12 palabras) abre el Short y cada pieza; luego quién la dice, a quién,
  el resto de la cita y el contexto.
- **El gancho, una sola vez:** ni la entrada ni la cita que sigue lo repiten; si la cita empieza por el gancho, después va
  solo el resto. Enlace afirmativo y variado («Y remata:», «Y sigue:», «Y añade:»), nunca «¿Por qué?» ni siempre la misma
  fórmula.
  - Mal: «Estamos como el perro del hortelano». Sánchez se compara con el perro del hortelano. ¿Por qué?: «Estamos como el
    perro del hortelano, el PP y Vox ni regulan ni dejan regular».
  - Bien: «Estamos como el perro del hortelano». Pedro Sánchez tira del refranero, y remata: «el PP y Vox ni regulan ni dejan
    regular».
- **NADA se dice dos veces:** cada dato, cita, idea y muletilla sale una sola vez (en la pieza, en el Short y en el episodio
  entero). Si la entrada ya cuenta quién dice qué, el contexto no lo repite; la réplica ya dicha no se anuncia otra vez; nada
  de «según él» dos veces ni «lo suyo… lo suyo». Lo mide `shorts_guion.repeticiones`; si repite, vuelve a Opus.
- Cierre de los Shorts (4-dic-2026, sustituye al anterior): el Short **termina en el remate**, que enlaza con la portada y
  la primera frase para que se repita en bucle; **sin pregunta ni «Te leo en comentarios» en la voz**. La pregunta de sí o
  no nombrando a quien dijo la frase («¿Tiene razón Ayuso?») va en el campo `pregunta` y sale en la descripción.

### Tres ganchos por Short, en los dos canales (17-dic-2026, el usuario aprueba la mejora de «subir de nivel»: medir y mejorar los 3 primeros segundos)
- La retención real (`archivo/retencion_*.md`) dice que el **gancho y el cierre son donde más gente se va** (4,3 y 4,5 puntos
  por segundo, frente a 0,9 en las citas), y que los peores ganchos son los **crípticos** (una cita sin saber de qué va) y los
  que **empiezan explicando**.
- El guionista escribe **tres aperturas distintas** en `ganchos` ([{`texto`, `tipo`, `por_que`}] ×3), elige la que más retiene
  en `gancho_elegido` (0-2) y **abre la `voz` con ella letra a letra**. Tipos: **cita** (la frase literal más fuerte y, en la
  misma frase, quién la dice y contra qué o quién: «…», le suelta Rufián a Sánchez), **choque** (promesa contra realidad, lo de
  antes contra lo de hoy, en una frase) o **cifra** (el dato que escandaliza con su protagonista). Como mucho **18 palabras**
  hasta el primer punto (unos 3 s), sin preguntas, sin empezar por un medio. Amplía «Gancho primero» de arriba: el gancho
  puede ser también un choque o una cifra si retiene más que la cita sola.
- `ganchos_short.revisa` lo comprueba en las dos jornadas (si falla, vuelve a Opus) y `ganchos_short.avisa` manda los tres
  por Telegram con el elegido marcado: el usuario puede pedir otro antes de la hora de subida. **A mano** (Claude con el
  usuario), se le enseñan los tres ganchos con el guion y elige él.

### Escribir para el presentador (formato de §6, desde el 20-nov-2026)
- El narrador es el **presentador**: cuenta, presenta y da paso. Cada **cita literal** (4+ palabras) va **sola, como su propia
  frase**, y **justo antes** se dice quién la dice y a quién («Y Feijóo le suelta a Sánchez:», «Sánchez le contesta:»), nunca
  después («…», dijo Feijóo), porque en pantalla el personaje entra al empezar su cita. Única excepción: el **gancho que
  abre** la pieza o el Short va primero y quién lo dice, en la frase **inmediatamente siguiente** («…». Sánchez ataca a
  Feijóo). En la frase que introduce una cita, que no haya otro posible hablante como sujeto: si el montaje no sabe con
  seguridad de quién es la cita, no saca a nadie.
- **Cruce:** ataque literal → puente muy corto (≤ 12 palabras: «Y Sánchez le devuelve:») → réplica literal → el presentador
  vuelve con el chascarrillo o sigue. Nada de narración larga entre el ataque y la réplica (si no, se rompe el cruce).
- Tras cada cita o cruce, **una frase del presentador** (chascarrillo de la paleta o seguir el hilo) antes de la siguiente
  cita: así el vídeo alterna presentador y personajes con ritmo. **Las pausas las pone el guion** con su puntuación (punto,
  dos puntos, puntos suspensivos): la voz lee de corrido lo que está escrito (ver «Lectura entera»).
- **Comas: con pausa, puestas con cuidado** (1-dic-2026). Se probó a quitarle las comas a la voz (el usuario: «queda como cortado»), pero en la prueba A/B del mismo guion eligió la versión CON pausa en las comas. La coma hace pausa corta: va solo donde una persona respiraría, nunca tras un inciso ni ante un vocativo final; para enlazar, punto y nexo.
- Una cita = una persona: no mezclar dos voces dentro de las mismas comillas.

### X como fuente y cruces también en el largo (22-nov-2026, el usuario: «la mayor fuente de cruce de declaraciones es X»; «también se pueden usar en los vídeos largos»)
- **Un tuit de cuenta oficial vale como fuente de una cita aunque no haya noticia detrás**, con estas condiciones:
  1. Solo cuentas de la lista cerrada de `x_oficiales.py` (comprobadas con `verifica`: nombre, ≥ 10.000 seguidores);
     nunca parodias, cuentas de fans ni capturas que circulan.
  2. Cita literal del propio tuit (se guarda en `articulos/x_cruces.txt` con enlace y fecha, por si lo borran).
  3. **El cruce es real:** uno responde o cita al otro (`cruces_x.json`, sección «CRUCES DE DECLARACIONES EN X» al
     principio de `redes.md`). Nunca se juntan dos tuits sueltos para que parezca que discuten.
  4. Sin noticia detrás, el presentador no añade hechos que no estén en los propios tuits.
  5. Si el tuit se borra antes de publicar, la cita se cae.
  6. El globo dice su fuente: «según X (@cuenta)» (lo pone el montaje solo si la cita está literal en un tuit).
  7. Pulla fuerte a quien sale (§3, 16-dic-2026) e interés informativo: cargos o candidatos con peso.
- **Qué es un cruce (22-nov-2026, el usuario):** no hace falta que uno conteste al otro. Vale juntar **varios personajes
  con su postura sobre la misma historia** (tuits, mítines, entrevistas), aunque no sea una respuesta directa y **aunque
  no quede equilibrado**: lo que importa es que las declaraciones estén relacionadas con la historia principal y tengan
  calidad para el contenido. Lo que nunca se hace: presentar como respuesta («le contesta») algo que no lo es, ni
  sacar una frase de su contexto. La recogida agrupa estas voces en «VARIAS VOCES SOBRE LA MISMA HISTORIA» (`redes.md`).
- **Cruces en el largo igual que en los Shorts:** los dos personajes a la vez, uno a cada lado con su globo, cuando el
  guion nombra a quien habla justo antes de su cita y entre las dos citas hay un puente de 12 palabras como mucho.

### Conversación cara a cara, en los dos canales (1-dic-2026, el usuario: «cuando hay dos personajes intercambiando citas entre ellos quiero que se haga en formato conversación, como si estuvieran lanzándose reproches de verdad a la cara y los dos en pantalla. En el canal de política igual»)
- **Los dos en pantalla.** Entra el primero y dice su frase (a la IZQUIERDA); entra el segundo y dice la suya (a la DERECHA)
  y el primero **se queda**. Si hay réplica, **se actualiza el globo de quien replica** y el otro sigue en su sitio con el
  suyo: una conversación, no una sucesión de planos sueltos. Vale para Shorts y para el largo, en fútbol y en política.
- **Cómo se escribe para que el montaje lo haga:** las citas del intercambio, **seguidas**, cada una con un puente de
  **≤ 12 palabras** que nombra a quien contesta y dice a qué («Y Carvajal le contesta en los comentarios:», «Bellerín se lo
  había dejado en Instagram:»). Si entre las dos citas hay narración más larga, el montaje saca al presentador y la
  conversación se rompe. El contexto largo (quién es, dónde, cuándo) va **antes** del intercambio o **después**, nunca en
  medio.
- **El orden es el de la conversación real**: primero lo que se dijo primero y después la respuesta, salvo que el gancho
  sea la réplica; entonces se abre con ella y el puente lleva a lo que la provocó.
- `presentador.py` lo monta solo: un grupo de cruce (`_ordena_lados`) con los dos personajes a la vez; contesta el que ya
  está y sigue el grupo; su globo nuevo sustituye al suyo anterior.
- **El presentador como parte del cruce** (5-dic-2026, el usuario: «las promesas las cita Laporta y las realidades el
  presentador, como si fuera un cruce de declaraciones, ambos en pantalla, y van actualizándose las citas»): en
  `quien_citas`, las frases del presentador entre «» con el nombre `Presentador`; sale a la DERECHA con su globo (sin
  comillas en pantalla) y su rótulo (`nombres_cortos` → «Grada 47», `cargos` → p. ej. «La realidad»), y el personaje a la
  izquierda con sus citas literales. Las promesas son SIEMPRE citas literales con su fuente y fecha en el rótulo
  (`fuentes_citas`). Modelo: `dia/2026-12-05-futbol/shorts/short_1.json` (Laporta y el Camp Nou).
- **Un trozo de la narración sobre su propio fondo** (5-dic-2026, el usuario: «mientras compara el Camp Nou con el
  Bernabéu, mitad fondo Bernabéu y mitad luces, para impacto visual»): `fondos_tramos` = [{"desde": frase, "fondo": ruta
  en Fondos/, "sin_presentador": true}] parte la narración donde empieza esa frase. Las composiciones (pantallas partidas)
  van en `Fondos/Compuestos/`, en vertical, fuera del catálogo que se elige solo.

### El fondo del presentador de Grada 47: SIEMPRE a pie de campo (4-dic-2026, el usuario: «en el canal de G47 el presentador siempre tiene que estar a pie de campo. Esto es importante»; sustituye a la norma del 1-dic, que solo lo pedía con futbolistas)
- El presentador de Grada 47 sale **siempre a pie de campo** («A pie de campo con el césped verde.png»), en los Shorts y en
  el largo, sea cual sea la historia. `presentador.py` lo fuerza aunque el guion ponga otro `fondo_presentador`.
- Las personas con cita sí salen en el fondo de SU sitio (`fondos_quien`: sala de prensa, sala del VAR, sede…), y la
  portada del primer segundo, en el fondo del protagonista.
- **Excepción (5-dic-2026, el usuario):** cuando el presentador es una de las partes de un cruce, comparte el fondo del
  personaje mientras dura el cruce (p. ej., el Camp Nou en obras frente a Laporta); fuera del cruce, a pie de campo.

### Grada 47 lee y escribe como el canal de política (1-dic-2026, el usuario: «tiene que seguir el mismo criterio que el canal de política, que lo hace muy bien: las mismas normas de ritmo, entonación, guion y lectura»)
- La voz es la misma (Tristán HD, temperatura 1,2, +8 %, lectura entera) y el guion de fútbol sigue la **misma partitura**
  de §4 que el de política: frases de 12-20 palabras, una idea por frase, punto y nexo para enlazar, dos puntos para abrir
  cita, sin ráfagas de frases cortas ni frases kilométricas, contexto y conexión entre todas las frases. La única
  diferencia del canal de fútbol es el tono (más ácido), no la forma de escribir para la voz.

### El Short de cruce modelo (22-nov-2026, el usuario: «ha salido perfecto, guarda las directrices como norma para todos»)
Referencia: `dia/2026-11-22/shorts/short_1.json` (Morant y las «cuatro bofetadas»). Todo Short o pieza con cruce sigue esto:
- **Abre con la frase literal que lo desata**, entera, de la fuente más fiel (transcripción del vídeo o de la noticia, nunca
  la paráfrasis de un rival); quién la dice, en la frase siguiente y muy breve («Lo dijo Morant en un mitin.»).
- **Dos cruces como mucho, de dos personajes cada uno**: el que lanza la frase a la IZQUIERDA y el que replica a la DERECHA,
  con un puente de ≤ 12 palabras que nombra al que replica justo antes de su cita («Ester Muñoz, del PP:», «Y Morant le
  contesta por escrito:»). Entre un cruce y el siguiente, el **presentador** da el contexto (quién es, dónde y cuándo lo dijo,
  si rectifica o no) con una coletilla. El segundo cruce puede ser la réplica de un tercero y la **contrarréplica** del
  primero.
- **Solo personajes con imagen** en `Imagenes/Políticos`; de los demás no se elige cita (no se mete un cruce sin cara).
- **Remate con pulla fuerte e irónica** del presentador a quien sale en la noticia (16-dic-2026, §3) y **pregunta
  corta con el nombre** de quien dijo la frase («¿Se pasó Morant?»): tiene que caber en una línea del cierre.
- **Contexto en cada cita** (23-nov-2026, el usuario): cada cita se entiende sola para quien no sabe nada: antes o
  justo después, una frase corta dice de qué habla y a qué responde; el puente puede llevar el tema («Sobre el voto en
  blanco, Bono le pide:», ≤ 12 palabras). Mejor 2-3 citas bien explicadas que 5 sueltas; si una frase buena necesita
  demasiado contexto, otra. El guionista relee como alguien que no sabe nada y añade contexto o quita la cita.
- **≤ 45 s** (23-nov-2026, el usuario, con los datos de retención: a la mitad de un Short de 35-40 s sigue el 74-91 %; en uno
  de 60 s, el 33-44 %); con la voz a +8 %, unas 105 palabras con el cierre. Es un tope de referencia, no rígido (29-nov-2026,
  el usuario: «si te pasas un poco no pasa nada»): un Short que se pasa por pocos segundos NO se rehace; solo si se va claramente
  de largo se quita narración, nunca citas.
- **En pantalla**: los dos globos del cruce, uno arriba (izquierda) y otro debajo (derecha), sin pisarse entre ellos ni
  tapar a los personajes ni al subtítulo; cada globo con el cargo limpio y **su fuente** («según The Objective», «según X
  (@cuenta)»: `fuentes_citas`). Se revisan los fotogramas de cada cruce antes de mandarlo.

### La voz: Tristán HD «1,2», LECTURA ENTERA (estándar del usuario desde el 21-nov-2026) + diccionario de pronunciación
- **La voz oficial de los dos canales sigue siendo Tristán HD** (13-dic-2026). Se probó Orus de Gemini TTS (gratis): el
  usuario lo eligió y llegó a fijarlo, primero con acento de Madrid y luego con deje murciano suave, pero Gemini no lee
  igual dos veces (la lectura entera no se parecía a la muestra aprobada) y su cuota gratuita (unas 10 peticiones al día por
  clave) se agotó en un día de pruebas. El usuario: «volvemos a Tristán, aunque me gustaría mejorarlo con las
  características que le dimos a Orus» (sorna e incredulidad, pausas dramáticas antes de los remates, énfasis en las
  cifras). Orus queda en el código solo para pruebas (`EH_VOZ_GEMINI=1`).
- **Ritmo y tono de la voz en TODOS los vídeos de los dos canales (Shorts y largos): Tristán a +16 % y temperatura 1,0
  (19-dic-2026, estándar de oro, §6; antes 1,5), con las cifras un 12 % más lentas** (13-dic-2026, el usuario elige la prueba V3 del Short de Tebas: «a partir de ahora
  quiero este ritmo y este tono en todos los vídeos de G47 y El Hoyformativo»; sustituye al +8 % del 22-nov y a la
  temperatura 1,2 del 21-nov). Sin pausas añadidas por el programa: cortaban el ritmo («le falta ritmo tiktok»). Las frases
  cortas del final se enlazan con nexos («y que le tomen la temperatura», «Aunque tranquilos, que aún queda día») en vez
  de ir sueltas con punto. `voz.AZURE_VEL`, `voz.AZURE_TEMP`, `voz.expresiva()`. Un guion que fije `voz_temperatura` la
  sigue cambiando.
- **Tristán HD de Azure** (`es-ES-Tristan:DragonHDLatestNeural`), **temperatura 1,2**, **velocidad +8 %** (22-nov-2026, el usuario: «un punto más de
  velocidad»; `voz.AZURE_VEL`, la misma para toda la pieza), filtro «radio» en
  todo el vídeo, coletillas incluidas (`voz.py`).
- **Lectura entera** (decisión del usuario del 21-nov-2026, estándar para todos los vídeos): la voz lee el guion **de
  corrido, de una vez por pieza** (un Short entero; en el largo, cada sección) y **el guion gestiona las pausas** con su
  puntuación. Nada de partir la voz por frases, por exclamaciones ni por citas, ni de corregirle la velocidad, ni de
  estirar o encoger el audio, ni de meter `<prosody>`: todo eso se probó ese día y sonaba con distintos ritmos o con eco.
  El montaje saca de los tiempos de cada palabra cuándo entra y sale cada personaje (`voz.LECTURA_ENTERA`,
  `presentador._locuta_entero`). Si algo suena acelerado o arrastrado, se arregla **en el guion** (una coma, un punto, un
  punto y seguido, partir la frase), nunca en el audio.
- **Pausa en las comillas:** medio segundo al cerrar una cita y 0,3 s antes de abrirla tras «:» (`voz.pausas_citas`,
  `<break>` de la propia voz). Sin ella, la frase siguiente (una coletilla, por ejemplo) sonaba pegada a la cita.
- **Cierre de los Shorts** (4-dic-2026): ya no se lee; solo en el largo, la despedida y «Te leo en comentarios» van aparte, con su estilo de siempre (temperatura 1,6 y velocidad normal, sin el +8 %; `voz.CIERRE`,
  `voz.AZURE_TEMP_CIERRE`).
- **Diccionario de pronunciación** (`voz.PRONUNCIA`): las palabras que Tristán acentúa o dice mal se le dictan con el
  alfabeto fonético **SAPI** de Azure (la tónica con «1» tras la vocal; p. ej., «mitines» = `m i t i 1 n e s`; en el diccionario: mitines; «mitin» salió el 22-nov-2026 porque con SAPI sonaba «mitón» y sin entrada la dice bien). Si con SAPI no sale, se le **escribe** la palabra de otra forma solo para la voz (`voz.ESCRIBE`, p. ej. «enterarais» → «enterárais», aprobado por el usuario el 21-nov-2026; «Ester» (Muñoz) → «Estér», elegido de oído el 22-nov-2026; «Chiringuito»: desde el 3-dic-2026 con transcripción fonética IPA en `voz.FONETICA` (`tʃiɾiŋˈɡito`, prueba D elegida de oído; «Chirin-guito» tampoco sonaba bien); el diario «AS» → «As», elegido de oído el 30-nov-2026 (prueba A: se leía raro); «Racing» → «Rácin», elegido de oído el 8-dic-2026 (prueba A: lo leía en inglés); en el GUION se escribe siempre «Ester»: la voz lo corrige sola y en pantalla nunca sale la forma de la voz); el texto en pantalla no cambia. Cada
  palabra que el usuario oiga mal se añade ahí y se le manda la prueba por Telegram.
  **Solo puntual** (decisión del usuario, 21-nov-2026): nunca para todas las palabras; dictar todo quita naturalidad.
  Las tomas aprobadas se conservan: añadir una palabra al diccionario solo vuelve a grabar los trozos que la llevan. Licencia comercial. **Sin voz de reserva en producción:** si Azure falla, se reintenta y, si sigue, no se sube
  nada (edge-tts no tiene licencia comercial; solo pruebas a mano). Ni voz propia ni clonada.
- El guion se escribe **para esa energía**: ritmo, frases algo más cortas y punzantes, arranques rápidos, verbos de acción.
- **Sin preguntas en el cuerpo** (Tristán no las entona): la única pregunta es la final. En el cuerpo, en afirmativo.
- **Sin chascarrillos de UNA palabra** tras una cita («Toma.», «Ahí va.»): coletillas más largas y con gancho.
- **Fluidez: un relato, nunca un telegrama** (27-nov-2026, el usuario: «suena a telegrama, frases inconexas; el guionista
  tiene que ser experto en lenguaje y encontrar la forma de que todo sea fluido, coherente y conexo»). El guion se escribe
  como lo contaría de palabra un buen narrador: cada frase nace de la anterior y lleva a la siguiente («Con esa contundencia
  habló…», «Pero la firmeza le duró hasta…», «Y por si quedaba…», «Vamos, que…»). Las citas se presentan e integran en la
  frase («…», remató), no se apilan sueltas. Nada de listas de fragmentos sin verbo («Laporta: “inteligente”. Florentino:
  “listo”.»): se cuentan («Laporta le parece motivador; Florentino, muy inteligente…»). Frases de longitud variada; nunca
  ráfagas de frases de una palabra ni frases kilométricas sin comas; sin dos puntos encadenados. **Para ganar segundos se
  quita una idea entera, nunca los conectores ni los verbos.** Antes de dar un guion por bueno, se lee en voz alta: si
  suena a lista o a titulares encadenados, se reescribe. Vale igual para el canal de fútbol.
- **Compatibilidad con Tristán:** cifras en **dígitos** («35 a 34», «el 41 por ciento»); nombre completo la primera vez y
  luego el apellido; siglas raras desarrolladas la primera vez (las que lee mal se corrigen solas con `voz.SIGLAS`); una
  exclamación o interrogación por frase; texto plano, sin Markdown, sin paréntesis, barras ni direcciones web; nada de «.:».
- **Control de calidad de VOZ Y GUION** (21-nov-2026, el usuario: «que la voz suene lo más humana posible»; es control del
  guion porque la voz lee lo que el guion escribe). En los Shorts y en el largo, antes de montar, `prevuelo_voz.py` genera la
  locución tal como sale en el vídeo (por tramos, con sus pausas) y la escucha `voz_calidad.py`, **100 % local y gratis**:
  - **Pronunciación:** fonemas oídos (wav2vec2) frente a los esperados (espeak-ng); y Whisper large-v3 sin el guion delante
    (si entiende otra palabra, p. ej. «ladrillazo» → «trilazova», o la oye con poca seguridad).
  - **Ritmo y entonación:** tramo de más de ~5 s y 15 palabras sin respirar (la voz se «come» un punto o una coma), tramo
    con la entonación plana, frase atropellada (más de ~8 sílabas por segundo) o arrastrada, y silencios raros a mitad de
    frase. Para cada uno propone **dónde poner la pausa**.
  - Lo que se puede reescribir vuelve a **Opus**: otra palabra, una pausa (coma, dos puntos, punto y seguido) o partir la
    frase; las citas «» no se tocan (si Opus cambia una, vuelve el texto anterior). Se escucha otra vez y lo que quede, al
    parte. Lo que está dentro de una cita o es un nombre propio no se reescribe: se avisa en el parte.
  - Gemini, si tiene cuota, es un oído más; OpenAI (de pago) ya no se usa.
  - **Nada se da por terminado sin pasar TODOS los controles** (9-dic-2026, el usuario, tras un Short de Louzán que se
    entrecortaba: «los vídeos tienen que pasar todos los controles de calidad incluido Whisper antes de darlo por
    finalizado»): también los Shorts hechos a mano en la conversación. Tras montar, `voz_calidad.py` sobre la voz limpia
    (el `.wav` de `cache/voz`, no el mp4 con música) y se reescribe y vuelve a montar hasta que no quede ningún problema,
    o se le cuenta al usuario cuál queda y por qué antes de mandarlo. Cuidado con lo que entrecorta la imagen: una cita
    de una sola palabra o un trozo de cita en mitad de una frase hace saltar del presentador al personaje y vuelta; la
    cita va entera y presentada («X lo dijo así: «…»»), y las palabras sueltas entre comillas las lee el presentador.
  - **Mismo ritmo en todo** (21-nov-2026, el usuario: «no quiero que la voz cambie de ritmo con las frases hechas ni
    coletillas»): el control marca como «cambio de ritmo» cualquier tramo que vaya un 18 % más rápido o más lento que el
    resto, y se arregla **en el guion** (puntuación, partir la frase), porque la voz lee de corrido (lectura entera).
  - **El oído del usuario manda:** el 21-nov suspendió las cinco pruebas que el control daba por buenas o malas («mitines»
    mal acentuado; «¡Venga, que nos vamos!» más rápido que el resto). Las pruebas de sonido se le mandan por Telegram
    (`notifica.py FECHA --audio ruta.mp3 "texto"`) antes de dar por bueno un cambio de voz.
  - El control no lo caza todo (el acento o un tono raro de una palabra bien dicha, como «mitines»), así que lo que el
    usuario oiga mal se arregla primero con el **diccionario de pronunciación** (`voz.PRONUNCIA`, prueba por Telegram); si
    no tiene arreglo (una expresión entera que suena forzada), va a `archivo/palabras_vetadas.json` y **no se usa**
    (tampoco se eligen citas que la lleven). «Mitin/mitines» salió de la lista negra el 21-nov-2026 al entrar en el diccionario.

### Ejemplo de calibración
Entrada: «Ayuso en redes: "Espero que a partir del 29 de noviembre haya una huelga eterna para el PSOE". Sayas pregunta en la
Diputación Permanente si "la resaca de tanta gamba" impidió a los sindicatos ver la realidad.»
Salida: «Vale, ojo a la frase del día. Isabel Díaz Ayuso, en sus redes, justo después de la huelga del 11: «Espero que a partir
del 29 de noviembre haya una huelga eterna para el PSOE». Una huelga eterna… que ya no es un día ni dos, es para siempre. Y la
cosa acabó en la Diputación Permanente, donde se lió. Sergio Sayas, del PP, preguntó si «la resaca de tanta gamba» no había
dejado a los sindicatos ver la realidad… la resaca de la gamba, en pleno Congreso, con dos tazas.»

### Noticias sin personajes: la cifra y el documento hacen de personaje (30-nov-2026, el usuario, tras la prueba del calendario de investidura: «ha salido muy bien, me gusta el tono y los comentarios. Esto es lo que quiero»)
Cuando una noticia no tiene citas ni cruces de declaraciones, el estilo no cambia: la ironía y el sarcasmo nacen de un
**elemento real y comprobable que ocupa el sitio del personaje**, y el presentador lo comenta antes y después.
- **Por este orden, el guionista busca:** 1) **el documento** (frase literal de una ley, el BOE, una sentencia, un auto, un
  comunicado oficial o un informe): se lee tal cual, como una cita; 2) **la cifra** más llamativa (contrastada, con su
  fuente); 3) **el «antes y ahora»** (lo que se prometió o el dato de hace un año frente al de hoy, cada uno con su
  fuente): la contradicción es la mejor ironía cuando nadie habla; 4) **la cifra con tamaño** («eso son 3 pisos al día
  durante 10 años»), con una cuenta sencilla sobre los datos de la fuente que el verificador comprueba.
- **Ritmo modelo (el de la prueba):** presentador → cifra → presentador con la pulla («con el turrón ya en la mesa y las
  Mesas todavía por elegir») → cifra → presentador («más papeleo que villancicos») → documento → remate con golpe. Entre
  dos escenas de dato vuelve siempre el presentador con su ironía; nunca dos tarjetas seguidas. Tres como mucho por pieza.
- **Sin cita, ni documento, ni dato con chispa, la noticia no entra** en el largo de 2 minutos ni en un Short: el jefe de
  edición la descarta o va en una frase dentro de otra pieza.
- Veracidad: la cifra tiene que estar en el material del día y el documento, **letra a letra**; lo comprueba el montaje
  (`presentador.escenas_validas`) y lo que no está, no sale. Los formatos de pantalla, en §6 «Escenas de dato».

### Ironía enlazada: el estilo modelo (27-nov-2026, el usuario: «el guion ahora mucho mejor; guarda este estilo en los estándares del canal para que el guion siga estas normas siempre»)
Vale para todos los guiones (política y fútbol). La ironía no va en frases sueltas tras cada cita, sino **dentro de la frase que
la provoca**, unida con conectores; así suena a alguien que cuenta y comenta a la vez, nunca a telegrama.
- **La pulla nace del dato y lleva a la cita siguiente:** «…aunque sea el único equipo que ha ganado sus cinco partidos; así que,
  o la máquina no ve el fútbol, o Mourinho no lee las estadísticas». Nunca «Al líder. Al único. La máquina no ve el fútbol.».
- **Cada cita llega presentada con intención:** «Con esa delicadeza tan suya respondió…», «y sacó su lado más tierno: «…»»,
  «aunque enseguida se corrigió: «…»». La cita es el remate de la frase, no un bloque aparte.
- **Enlaces entre ideas:** «Como estaba lanzado…», «Y ya puesto…», «En realidad…, así que…». Nada de frases de dos palabras
  («Tiene seis.») ni de remates aislados: el dato que desmiente va en la misma frase que su consecuencia («En realidad tiene
  seis, así que en eso de contar, la máquina y él van empatados»).
- **El presentador no anuncia su ironía** (29-nov-2026, el usuario: «“esto lo digo yo” no tiene que decirlo, se sobreentiende
  con la imagen del presentador»): que la pulla es suya lo dice el corte a su imagen, no el guion. Nada de «esto lo digo yo»,
  «en mi opinión» ni parecidos.
- **En los dos canales, la ironía va a por quien sale, sin repartir** (Grada 47 desde el 5-dic-2026, ver «Grada 47 no es
  neutral»; El Hoyformativo desde el 16-dic-2026, §3). Hechos y cifras siempre de la fuente; la ironía comenta, nunca inventa.
- **Intensidad:** en los dos canales, pullas muy fuertes e irónicas a los protagonistas de cada noticia (§3).
- **Duración:** si se va claramente de 45 s, se quita una idea entera; nunca los enlaces (pasarse unos segundos vale, 29-nov).

Modelo (Short de fútbol, 27-nov-2026, aprobado por el usuario):
«El superordenador ese es una mierda». Con esa delicadeza tan suya respondió Mourinho a Opta, que solo le da al Madrid un diez
por ciento de ganar la Champions, aunque sea el único equipo que ha ganado sus cinco partidos; así que, o la máquina no ve el
fútbol, o Mourinho no lee las estadísticas. Como estaba lanzado, le preguntaron por Vinicius y el banquillo, y sacó su lado más
tierno: «Es problema suyo, no mío». Y ya puesto, bromeó con que las elecciones no le afectan porque no tiene españoles, aunque
enseguida se corrigió: «Solo tenemos tres o cuatro». En realidad tiene seis, así que en eso de contar, la máquina y él van
empatados. ¿Con quién te quedas? Te leo en comentarios.

### Escribir para la voz de Tristán: la partitura (28-nov-2026, el usuario: «el guionista tiene que hacer un esfuerzo máximo para entender la voz que va a leer el guion, para darle desde el guion los tiempos necesarios para que las entonaciones y la conexión entre frases sean naturales», sin perder ironía, acidez ni sarcasmo)
- **El final no se escribe a golpes** (13-dic-2026, el usuario: «cuando dice temperatura y día suena muy abrupto. El
  guionista debería mejorar mucho todo esto para que la voz lea bien»). Nunca dos o tres frases cortas seguidas con punto
  justo antes del final («…la temperatura. Aunque tranquilos: aún queda día»): a +16 % la voz cae en seco en cada punto.
  El remate final es UNA frase completa de 8 a 12 palabras, enlazada con nexo («Tranquilos, que todavía le queda toda la
  tarde para despacharse a gusto»). Las frases cortas de efecto van en mitad del guion, nunca de cierre. Una batería de
  preguntas retóricas (2-3) va antes del remate, no después. (El montaje deja además 0,25 s de cola con fundido.)
El guion es la **partitura** de Tristán: la voz lee de corrido y entona solo con lo que el guion le da. Medido con Whisper
large-v3 y el tono de la voz (`voz_calidad.uniones`, 28-nov-2026), Tristán hace esto con cada signo:
- **Punto:** para 0,6-0,9 s y baja el tono (3-5 semitonos): cierra bien. Es el mejor sitio para respirar; el enlace lo
  pone la **palabra** que abre la frase siguiente («Y José Álvarez…», «Pero Pedrerol…», «Y remató…»), no una coma.
- **Coma normal:** para 0,25-0,35 s y deja el tono **en el aire** (sube): bien para enumerar o para «Desde Barcelona, …».
- **Coma que cierra un inciso o que va justo antes de «porque», «qué casualidad», «se vino…»:** Tristán **baja como si
  fuera un punto** (4-7 semitonos) y la frase se corta: suena a telegrama. Medido: «Pero Pedrerol, lejos de calmarse, se
  vino arriba con la ironía, porque si tan importantes…» y «no se calmó, se vino arriba». Un inciso como mucho por frase y
  sin coletilla detrás; si hay dos ideas, punto y nexo.
- **Dos puntos:** pausa clara y la cita entra con fuerza; es la mejor forma de presentar una cita o una explicación
  («se vino arriba: tan importantes eran los informes, que…»).
  **En los Shorts con `voz_sin_comas`, dos puntos solo ante una cita** (7-dic-2026, el usuario: «después de paga y cafecito
  la voz cambia el tono»; prueba B): fuera de las citas, «…no se toma el cafecito: dos partidos…» y «…paga, porque…» hacen
  que la voz cambie de tono como si empezara otra pieza. Se enlaza de corrido, sin signo: «…paga porque el Barça…»,
  «…el cafecito y ya van dos partidos…».
- **Más de unas 15 palabras entre pausas** o una idea larga tras dos puntos: Tristán acelera (7-9 sílabas por segundo) y
  se oye atropellado. Pártelo o dale una coma donde respiraría una persona.
- **Cita que empieza por «Que», «Cómo», «Cuándo», «Quién»** tras dos puntos: a veces la lee como **pregunta** («¿Qué
  hubieran esperado…?»). Dale aire dentro con comas que marquen cómo se dijo («Que hubieran esperado un año, al menos,
  para disimular»: las palabras no se tocan) o preséntala dentro de la frase.
- **Excepción: batería de preguntas retóricas al final** (8-dic-2026, Short de Galán, prueba v11 elegida por el usuario): en los Shorts de Grada 47 se pueden encadenar 2-3 preguntas cortas dirigidas a alguien («Señor Galán, si era neutralidad, ¿por qué hoy cuesta un descenso?») justo antes del remate, siempre con prueba de voz por Telegram antes de montar. Preguntas cortas: la versión larga («¿por qué hoy la ley lo castiga con el descenso, afecte o no al resultado?») sonaba peor.
- **Sin preguntas en mitad del guion** (1-dic-2026, el usuario: «la pregunta no la lee bien»): Tristán entona mal una pregunta suelta («¿Puede acabar el Barça en Segunda?», «¿El Barça en segunda?»). Se cuenta en enunciativa («Sabat le pregunta si el Barça puede acabar en Segunda y Pedrerol lo descarta en seco:»); la única pregunta es la del cierre.
- **Ninguna cita aislada** (1-dic-2026, el usuario: «la cita del juez no tiene contexto, queda aislada y sin conexión con la historia; todo tiene que tener coherencia y conexión»): antes de cada cita, la frase que dice a qué viene («El error para él es haber pagado al vicepresidente de los árbitros. Y para explicarlo se va a un juzgado: «…»»). Si una cita es un ejemplo o una comparación, se dice qué compara. Los controles automáticos de voz no pueden quitar ese contexto ni convertir frases en preguntas.
- **Cita que es un trozo de frase** (empieza por «a», «que», «de»…, como «A la empresa que hacía informes, no es lo mismo»):
  suelta tras dos puntos suena rara porque le falta el principio. Se mete **dentro** de una frase que la complete («despejó
  como pudo: el dinero fue «a la empresa que hacía informes», y eso «no es lo mismo»»; las palabras de la cita no cambian).
  Las comillas que se abren en mitad de una frase **no se le pasan a la voz** (`voz.comillas_en_frase`, 28-nov-2026: Tristán
  paraba casi medio segundo al abrirlas y rompía la frase); en pantalla y en los globos siguen.
- **Remate de una sola palabra o frase muy corta en medio** («se vino arriba.»): sale más rápido que el resto; mejor
  dentro de una frase con su consecuencia.
- **Exclamación irónica corta al final de la frase** («…justo al irse Negreira, qué casualidad.»): Tristán la exclama
  sola y suena a sorna; es la forma de meter la pulla sin pregunta en el cuerpo.
- **Coma justo después de la palabra que cierra una idea dentro de una cita** («…la mejor cámara que tengo, César», «Me ha
  parecido dudoso, pero Jude…»): Tristán deja esa palabra con el tono en el aire y suena rara, hasta como pregunta
  (29-nov-2026, el usuario lo oyó en «tengo» y «dudoso» y eligió la prueba B en las dos). Para la voz: **sin coma ante un
  vocativo final** («que tengo César») y **punto ante «Pero»** cuando empieza otra idea («dudoso. Pero Jude…»). Las palabras
  de la cita no cambian, solo el signo.
- **Palabras que traga** (Whisper las oye con poca seguridad, p. ej. «justo cuando» tras una frase larga): cambia el orden o
  la palabra («justo al irse Negreira»).
**Whisper: large-v3 para oír, small para alinear** (17-dic-2026, el usuario: «siempre tenemos que usar el mejor Whisper»;
y después: «a los que solo pase el Whisper small no merece la pena el mejor Whisper»): el control de calidad de la voz y las
transcripciones (`voz_calidad.py`, lo que se manda por Telegram, `videos.py`) usan **large-v3**; los tiempos de cada palabra
para subtítulos, golpes y escenas (`voz.alinea`) usan **small**, igual de preciso para eso (medido contra edge-tts: desfase
0,00 s, desviación 0,085 s) y 7 veces más rápido.
**Control:** cada locución pasa por `voz_calidad.py` con **Whisper large-v3** (el de más calidad; tarda unos 6 minutos por
Short) más fonemas y tono: avisa de «coma que suena a punto», «punto comido», «corte sin signo», tramos sin respirar,
atropellados y cambios de ritmo, y el guionista lo arregla **en el guion**. Modelo, el Short del Chiringuito contra el Barça
(28-nov-2026), que pasó de cuatro cortes de entonación y un remate leído como pregunta a ninguno:
«No hay una mentira, hay una realidad: el Barça pagó al vicepresidente arbitral durante unos años». Así abrió fuego Pedrerol
en El Chiringuito. Y José Álvarez, que en esa mesa juega de central del Barça, despejó como pudo: «A la empresa que hacía
informes, no es lo mismo». Pero Pedrerol, lejos de calmarse, se vino arriba: tan importantes eran los informes, que dejaron
de pagarlos justo al irse Negreira, qué casualidad. Y remató con sorna: «Que hubieran esperado un año, al menos, para
disimular». Desde Barcelona, Sport le devuelve hoy la pelota con un titular: «Florentino Pérez no es guionista de El
Chiringuito». ¿Quién escribe el guion? Te leo en comentarios.

### Paleta de coletillas y chascarrillos (lista del usuario; adaptar pronombres al contexto, ritmo normal, sin tacos)
**Sin exclamaciones** (24-nov-2026, el usuario: «para que la voz no las lea distinto al resto»): se escriben como frase normal, con punto; el montaje quita los «¡!» de cualquier coletilla de la paleta (`coletillas.sin_exclamaciones`), nunca los de las citas literales.
- Esto es un sindiós de proporciones bíblicas.
- Esto es un sindiós.
- Estoy más perdido que un pulpo en un garaje.
- Se me está poniendo cara de boniato.
- Esto tiene una pinta regulera.
- Me hallo en una encrucijada existencial.
- Estoy más tieso que la mojama.
- Qué fantasía más turbia.
- Esto es una bacanal de sinsentidos.
- Se me está poniendo el cuerpo como un botijo.
- Qué escándalo de criatura.
- Estoy más agobiado que un gremlin en una sauna.
- Esto es más raro que un ciervo con flequillo.
- Menudo percal.
- Estoy en un sinvivir de categoría.
- Qué despropósito de dimensiones industriales.
- Se ha liao la mundial en el convento.
- Al turrón.
- Venga, que nos vamos.
- Esto es así y punto pelota.
- Qué movida más gorda.
- Ni tan mal.
- Se nos está yendo de las manos.
- Qué barbaridad.
- Estamos apañados.
- Cada palo que aguante su vela.
- Quien mucho abarca, poco aprieta.
- A perro flaco, todo son pulgas.
- El que se pica, ajos come.
- Se barruntaba el percal.
- No se veía venir el estacazo.
- Estaba el asunto más negro que el sobaco de un grillo.
- Ni el tato daba un duro.
- Se ha quedado la cosa como un solar después de la guerra.
- No había por dónde meterle mano al asunto.
- Se ha descubierto el pastel y encima estaba revenío.

Fuera de la paleta, para siempre: «zasca» en cualquier forma, «ladrillazo va, ladrillazo viene» (la voz no la lee bien, 20-nov-2026), «¡Virgen del camino seco!» (queda forzada, 20-nov-2026), tacos («me cago en la leche», «coño», «del copón», «almorrana»…) y lo que esté en
`archivo/palabras_vetadas.json`.

## 5. Formatos y producción diaria
- **Cada día: 1 vídeo largo + hasta 3 Shorts.** Primero los Shorts, luego el largo. Jornada automática a las **10:30 de
  Madrid** (`jornada.sh` → `jornada.py`; Claude solo entra si fallan Gemini/freellmpool o un control de calidad); a las
  14:30 aviso si el vídeo no está subido.
- **VÍDEO LARGO DE 1:30, en los dos canales** (19-dic-2026, el usuario: «los largos deberían durar 1:30 minutos aproximadamente porque no los ve nadie y no merece la pena hacerlos más largos»): **230-250 palabras con la despedida** (medido con la voz real: El Hoyformativo, unas 2,7 palabras/s con pausas y relevos; Grada 47, unas 3,1) y **3 piezas**: la primera de unos 30 s (75-85 palabras) y otras dos de 20-25 s (50-65). Sustituye a los 2:00 y 270-300 palabras del punto siguiente, que sigue valiendo en todo lo demás.
- **Vídeo largo, formato «2 minutos»** (23-nov-2026; sustituye al «todo breves» de 2:30-3:00; el usuario: «el vídeo largo hay que hacerlo más dinámico, de 2 minutos como mucho, porque la gente no ve más de 2 minutos, con el contenido más impactante del día y el cruce más duro»; la analítica lo confirma: en los largos casi nadie pasa del minuto y medio). El largo dura **1:30 aproximadamente, con la despedida** (unas **230-250 palabras** en total). **3 piezas** (1:30, 19-dic-2026; HILO CONDUCTOR): la **primera, el cruce más duro del día** (unos 30 s, 75-85 palabras): se monta como cruce (el vídeo abre con una opinión del presentador que anuncia el hilo del día, no con la cita), con los dos personajes en pantalla (cita; puente de 12 palabras como mucho con el nombre del que replica; réplica; contrarréplica si la hay). Después, **2 piezas de 20-25 s** (50-65 palabras) con lo más impactante del día, cada una un cruce o una frase con gancho y su réplica. Sin sumario narrado; nada de noticias generalistas ni antecedentes. Lo que no quepa, a los Shorts. *(Desde el 19-dic-2026 el largo se escribe con HILO CONDUCTOR y SENCILLEZ, ver el punto siguiente: abre con una opinión del presentador, no con una cita, y las piezas pueden ser 3 si así se entienden mejor.)*
- **HILO CONDUCTOR Y SENCILLEZ EN EL LARGO, en los dos canales** (19-dic-2026, el usuario: «uno de los grandes problemas de los vídeos largos es que no tienen un hilo conductor entre noticias y citas, es como todo muy mecánico, no hay fluidez. El guionista no consigue enlazar bien y todo tiene que ser más sencillo para que se entienda perfecto todo»). El largo es UN relato del presentador, no cuatro piezas pegadas:
  - **Un hilo del día:** antes de escribir se busca lo que une las noticias (el mismo personaje, una contradicción que se repite, «decir una cosa y hacer otra», el mismo juzgado…). La entrada, 1-2 frases de **opinión irónica del presentador** que anuncia ese hilo y crea expectación (como el arranque del Short de Cancelo); nada de «Vamos con ello» ni sumario.
  - **Cada pieza, en orden llano:** 1) quién es y qué ha pasado, en una frase sencilla con nombre y cargo («Mariano Rajoy, el expresidente del PP, pasó hoy por los pasillos del Congreso»); 2) la cita, ya presentada; 3) la réplica o el dato que la desmonta; 4) el remate irónico, que **deja el pie a la siguiente pieza**. Nunca una cita sin decir antes quién habla y de qué.
  - **El paso entre piezas va por el sentido, no por etiquetas:** se enlaza por el personaje, la consecuencia o el contraste («Y si Rajoy se fue riendo, en Ferraz no se ríe nadie: …»). Prohibido empezar una pieza con un lugar y dos puntos («En el PP:», «En Ceuta:») y las fórmulas de plantilla («Y de los despachos al césped», «Y de agentes va también…»); no todas las frases empiezan por «Y».
  - **Sencillo para que se entienda a la primera:** se escribe para quien no ha leído ninguna noticia hoy. Una cifra como mucho por pieza, redondeada si se puede («casi un millón»); nada de números de artículo, siglas sin explicar ni nombres de pila sueltos («Dolores» → «María Dolores de Cospedal»); frases de sujeto, verbo y complemento; una idea por frase. Si una noticia necesita demasiada explicación, sale del largo: mejor **3 piezas bien contadas que 4 apretadas**.
  - **Lo escribe uno solo de principio a fin:** en El Hoyformativo, con el episodio ya cerrado, el guionista (`redactor`, Opus) relee el largo ENTERO y reescribe la narración para darle el hilo, sin tocar las citas «» ni los hechos (`jornada.py`, paso «hilo»); en Grada 47, `redactor-futbol` ya lo escribe entero de una vez y sigue estas reglas.
  - **Prueba final:** leído en voz alta de corrido, tiene que sonar a alguien contando lo que ha pasado hoy, no a titulares encadenados.
  El sumario de `episodio.json` solo alimenta miniatura y título; no hay sección de breves aparte.
  Corrección (si la hay) al final, antes de la despedida: «Si te ha servido, suscríbete y dale a la campanita. Y si no, también, hombre, que no cuesta nada.
  Gracias por vernos. Mañana, más.» Tragedias: tono sobrio, sin ganchos llamativos, música baja.
- **Short temático por encargo** (23-nov-2026, el usuario: «un Short de Vox y sus políticos con lo más impactante de
  ayer y hoy»): `encargo.json` → `"short_tema": {"tema", "instrucciones"}`, con `"busca_x"` (cuentas oficiales comprobadas
  del tema, 48 h) y `"claves"` (dossier propio). El primer Short del día trata ese tema con sus frases más fuertes,
  literales y comprobadas.
- **Día monográfico por encargo del director** (20-nov-2026, el usuario): si `encargo.json` trae `monografico`, el largo y
  los Shorts de ese día tratan SOLO ese tema (mismo formato «2 minutos», sus bloques = sus cruces), con
  pullas fuertes a quien sale, sin cuota de equilibrio (16-dic-2026, §3). Los Shorts pueden ser de **«mejores frases»** de una persona
  (`shorts_personas` → `mejores_frases`): 2-3 frases suyas literales del tema, cada una con su contexto breve y su pulla.
  Todas las demás normas no cambian.
- **Jornada electoral: lo que dicen los líderes al votar** (29-nov-2026, el usuario: «quiero que el vídeo largo sea de las
  reacciones y declaraciones de los principales políticos después de votar y un short también dedicado a esto y dale
  prioridad»): el día de unas elecciones, el largo es monográfico de las declaraciones de los principales candidatos al
  votar (cada uno con su cita literal, contrastada en dos medios si se puede, y su pulla fuerte, §3) y un Short
  también, con el contraste más vistoso entre ellos. Es crónica, nunca petición de voto: nada de encuestas, ganadores ni
  resultados. Fondos de colegio electoral en `Imagenes/Fondos/` («Colegio electoral con urnas», «Mesa electoral con
  urna y papeletas»).
- **El día después de unas elecciones: las reacciones al resultado** (30-nov-2026, el usuario: «los vídeos de política de
  hoy tienen que centrarse en las reacciones de los políticos después del resultado de las elecciones. Un Short específico
  a Podemos…»): el largo es monográfico de las reacciones y comentarios de los líderes al resultado (cada uno con su cita
  literal y su pulla fuerte, §3) y un Short para la noticia más llamativa de la noche (p. ej. un partido que se
  queda fuera o un líder que dimite). Aquí sí se dan resultados, pero solo las cifras del escrutinio oficial tal como las
  publican los medios, con precisión: «sin escaños con sus siglas» no es «sin diputados» si los suyos entran en coalición.
- **Las grafías para la voz no son erratas** (29-nov-2026): lo que va escrito a propósito para Tristán (p. ej. «Estér»,
  «Paje», «Bélingam») no se «corrige» en el vídeo siguiente ni se anuncia como error.
- **Short de cruce de declaraciones por encargo del director** (21-nov-2026, el usuario): si `encargo.json` trae `cruce`
  (tuits o frases con su enlace), cada frase se comprueba por separado (`encargo.py`: autor y texto literal por oEmbed) y
  solo se usan las comprobadas; con `busca_x` la recogida de ese día trae además los tuits recientes de esas cuentas y la
  búsqueda en X (solo de cuentas oficiales, nunca anónimas) y el tema entra en los dossieres (`claves`). El primer Short es
  ese cruce: quien lanza la frase, a la izquierda con su cita; quien replica, a la derecha con la suya; el presentador da el
  contexto entre medias, con la contrarréplica si la hay y sin declarar ganador. Su noticia entra también en el largo. Si
  varias fuentes citan la frase con palabras distintas, se usa la literal (vídeo o noticia) y nunca una paráfrasis.
  Si el director pide el Short antes de la jornada, se monta a mano y se apunta en `shorts_hechos`: la jornada lo
  conserva tal cual y hace los demás Shorts de otros temas. En el globo, la fuente de cada cita (`fuentes_citas`: X,
  medio) y el cargo limpio, sin notas internas.
- **Shorts de 25-45 s como mucho** (también los de varios ganchos con un hilo común, sin numerarlos), uno por frase con más gancho
  (sobre todo de redes), de partidos distintos, cita entera literal de 4+ palabras, en el formato presentador (§6). Etiqueta de formato arriba a la derecha:
  ÚLTIMA HORA (solo hechos de hoy), POLÉMICA, RÉPLICA o ANÁLISIS. Termina en el remate que enlaza con la portada; la pregunta, en la descripción (§4, 4-dic-2026).

## 6. Imagen: formato «presentador» (SIEMPRE, desde el 20-nov-2026, decisión del usuario)
Motor: `presentador.py` (`largo` horizontal 1920×1080 y Shorts verticales 1080×1920). Lo de antes (escenas de ambiente con
FLUX, `biblioteca_ambiente`, fotos de `fotos.mejores`/`biblioteca_fotos`, Polaroids, `render_ambiente.py`) **queda descartado
y no se usa hasta nueva orden del usuario.**
- **Imágenes: SOLO las de `Imagenes/`**, que amplía el usuario:
  - `Imagenes/Fondos`: se usa **el fondo que mejor corresponde a cada noticia** (Moncloa, Congreso, hemiciclo, Parlamento
    Europeo, podio de prensa…); en el largo, uno por pieza, sin repetir en piezas seguidas; cambia con un fundido.
    **Si ninguno muestra el lugar de la noticia, se genera** (30-nov-2026, el usuario: «OpenAI vuelve a tener crédito,
    cuando necesites un personaje o fondo puedes utilizarlo para generarlo. Todo lo que se genere se guarda en nuestra
    biblioteca para reutilizar. Esto es igual para ambos canales»): el realizador (`presentador.elige_fondos`) pide como
    mucho 2 por vídeo con un nombre descriptivo y cómo es el sitio por fuera; `imagen_fondo.fondo_catalogo` lo hace con
    OpenAI (→ Gemini → FLUX), nítido, a 1672×941, Gemini comprueba que es ESE sitio (prueba: el «Senado» salió con los
    leones del Congreso y se descartó) y se guarda en `Imagenes/Fondos/` o `futbol/imagenes/Fondos/` para siempre. Los
    personajes que faltan, igual (`figura_ia`, más abajo). Lo generado se revisa a ojo como lo demás.
  - `Imagenes/Presentador`: el **presentador** (personaje ficticio). Con varias poses (también láminas de varias poses), va
    cambiando de pose cada vez que vuelve.
    **Desde el 16-dic-2026 El Hoyformativo usa el MISMO presentador que Grada 47** (el usuario, tras la prueba del Short de
    Feijóo: «la última prueba mucho mejor»; «usa el mismo presentador de G47»): sus seis poses están copiadas en
    `Imagenes/Presentador`; el anterior, dibujado, queda en `Imagenes/Presentador/_antiguas/` sin usarse.
  - **Estilo visual de los Shorts de política = el de Grada 47** (16-dic-2026, el usuario: «quiero que se parezca más a G47,
    que tiene más calidad»): fondos por tramos (`fondos_tramos`, 4-6 tramos con el sitio del que se habla en cada momento,
    solo fondos que existan en `Imagenes/Fondos`), 6-9 golpes repartidos por todo el Short, escena «cifra» cuando el material
    trae un número llamativo, portada «cartel» con la cara del protagonista (`portada_quien`, letra Bangers), letreros de los
    fondos difuminados (`EH_VELO`, puesto por `jornada.py`) y `nota` en la descripción cuando haga falta. Lo pide `jornada.py`
    al guionista (Opus) en cada Short.
    El presentador del canal de fútbol (`futbol/imagenes/Presentador`, otro personaje ficticio) tiene **las mismas seis poses
    que el de política** salvo una (manos abiertas, brazos cruzados, manos juntas, señala, cuenta con los dedos, explica) y
    **la cabeza recta, de frente**, en todas (29-nov-2026, el usuario: «tiene la cabeza inclinada en casi todas las poses…
    tiene que tener las mismas poses que el presentador de política»). Las antiguas, ladeadas, quedan en `_antiguas/` sin
    usarse. **Sin la mano en la barbilla** (30-nov-2026, el usuario: «no me gusta la pose que se lleva la mano a la cara,
    borra esa imagen y sustituye por otra»): borrada; en su lugar, «cuenta con los dedos» (`gpt-image-2` desde sus poses,
    cuerpo entero con el mismo encuadre).
  - `Imagenes/Políticos` (y sus subcarpetas, p. ej. `Nuevas/`): cada político **sin fondo** (PNG transparente), nombrado
    por la persona: `Apellido_….png`, `NombreApellido.png` o `Nombre Apellido.png` (la clave es el apellido, la última
    palabra; si el archivo trae nombre de pila y la cita también, tienen que coincidir, para no confundir apellidos comunes;
    con apellidos que llevan varios políticos —Montero, Muñoz, García…, `presentador.APELLIDOS_AMBIGUOS`— la cita tiene que
    traer el nombre de pila o no sale imagen).
  - **Los rasgos de la cara son intocables** (26-nov-2026, el usuario: «es muy importante que los mantengan, porque si no
    parecen otra persona»). Nunca se usa una imagen de un político generada o retocada por IA que cambie su cara: la prueba
    de posturas con FLUX.2 klein (Rufián señalando, manos abiertas, brazos cruzados) perdió el parecido y queda descartada.
    Posturas nuevas, solo si las aporta el usuario en `Imagenes/` (con la cara revisada por él) o si el montaje mueve la
    imagen original sin redibujarla.
    Si hay varias imágenes de la misma persona, se alternan. Las imágenes con fondo (p. ej., grupos) no se usan; si el
    fondo transparente viene «dibujado» (cuadros grises o blanco), se recorta con rembg (`isnet-general-use`), se revisa
    sobre fondo de color y el original se guarda en `Imagenes/_originales/`.
- **El presentador está a la IZQUIERDA mientras el narrador lee el guion** (es quien narra), con el subtítulo karaoke de lo
  que dice.
- **Cita literal de un personaje:** el presentador **sale y entra el personaje con un corte seco** (estándar visual,
  28-nov-2026, abajo) (QUIETO en pantalla: sin balanceo ni «respiración») con su frase literal en un bocadillo (karaoke: la palabra que suena en amarillo) y su rótulo rojo con nombre,
  cargo real y «según [medio]». Citas de menos de 4 palabras se quedan en la narración **aunque el guion diga quién las dice** (20-dic-2026, el usuario: «hay imágenes que no son fluidas, sobre todo cuando las citas son cortas y entra el personaje»: «Voy con España» metía a Laporta 0,6 s; ahora lo impone `presentador.tramos_de`), y el control previo avisa de las de 4-5 palabras con personaje, que parpadean: el guionista escribe citas con personaje de 6+ palabras (guionista.md).
- **Cruce de declaraciones:** el que ataca **se queda a la izquierda** y **el que replica entra por la DERECHA** con su
  réplica. Los dos bocadillos se ajustan al hueco entre ellos sin taparse ni tapar a nadie (en el largo, el del ataque arriba
  y la réplica abajo; en los Shorts, los dos encima de los personajes). Al acabar sus citas **salen y vuelve el presentador**
  con su chascarrillo o siguiendo el guion. Nunca dos figuras fundidas en el mismo sitio: primero sale una y luego entra la otra.
- **Ritmo:** la voz lee de corrido cada pieza (lectura entera, §4) y los cambios de imagen caen en las pausas que marca el
  guion; entre noticias del largo, 0,5 s.
- **Globos de cita SIEMPRE con su personaje** (usuario, 21-nov-2026): una cita con globo sale solo con la imagen de quien
  la dice. **Sin imagen** de esa persona en `Imagenes/Políticos`, la cita la lee el presentador **sin globo** (como
  narración, con subtítulo) y se avisa al usuario por Telegram de la imagen que falta (`presentador.sin_imagen`). Nunca
  el presentador con un globo de otro, ni una foto de otra fuente ni una cara inventada (antes de llegar aquí se
  intenta la figura automática, abajo).
- **En un cruce, cada uno en su casa** (28-nov-2026, al montar Florentino contra Laporta: Laporta salía en la sala de prensa del Madrid, impropio de un canal neutral). Si las citas son de personas de bandos distintos (clubes, partidos, instituciones), el Short lleva `fondos_quien` = {persona: fondo de `Fondos/`}: cada cita sale en el fondo de su persona y el presentador en un fondo neutral (el de `fondo_short_N.json`), con fundido al cambiar. Nunca se pone a nadie en la sede del rival.
- **Escenas de dato: la cifra y el documento en el sitio del presentador** (30-nov-2026, estándar aprobado; guion en §4
  «Noticias sin personajes»). En el guion del Short (`short_N.json`) o del bloque del largo (`bloques/NN.json`), el campo
  `escenas_dato`. Al decirse su frase, **el presentador sale con un corte seco** y entra la tarjeta en su sitio (con un leve
  rebote); la voz sigue narrando y al acabar vuelve el presentador:
  - **«cifra»**: panel oscuro con borde amarillo; arriba un rótulo rojo («SE CONSTITUYEN LAS CORTES»), el número enorme en
    amarillo, que **cuenta hasta su valor** y cae con un golpe de bombo, con su unidad en blanco («23 DIC», «5 DÍAS»),
    un detalle («a las 10:00») y «Fuente: …». El subtítulo sigue arriba.
  - **«documento»**: hoja de papel algo girada, con el nombre del documento («CONSTITUCIÓN ESPAÑOLA»), el artículo o
    apartado en rojo y el **texto literal** en letra de imprenta, que se **subraya en amarillo palabra a palabra** mientras
    lo lee la voz; «(…)» si se corta. Mientras está la hoja no hay subtítulo (ya se lee en ella).
    En la hoja va **solo lo que lee la voz** (5-dic-2026, el usuario: «hay más texto del que lee, quita el texto que no lee»):
    nada de texto de más; basta con 2 palabras literales («Decepcionado y sorprendido»).
  - **«lista»** (5-dic-2026, Short de lo que vende Laporta): renglones que aparecen cuando la voz los nombra
    (`cuando`) y reciben un sello de goma que cae como un golpe (`sello`: «VENDIDO» en rojo; cualquier otro, en
    naranja, p. ej. «EN VENTA» para lo que solo cuenta un medio). Las cifras de cada renglón, en las fuentes del día.
  - **«columnas»** (5-dic-2026, el usuario: «una tabla gráfica dinámica con columnas subiendo conforme se van diciendo
    sus datos»): columnas verticales ordenadas de menos a más; cada una sale cuando la voz nombra a su equipo
    (`cuando`) y crece hasta su valor (las negativas, hacia abajo); la `destaca` en amarillo, la última, con golpe de
    bombo y su `remate` encima. Cada valor, en las fuentes del día; la fuente de todos, al pie. 12-dic-2026 (el usuario:
    «con sus escudos reales… una columna muy agresiva y con el doble de tamaño»): cada columna puede llevar `escudo`
    (`futbol/imagenes/Escudos/<Nombre>.png`, de Wikipedia); la `destaca` sale disparada con rebote, en rojo con
    resplandor y borde amarillo, raya a la altura de la mayor de las demás, fogonazo, temblor y el `remate` como sello
    grande; las alturas, siempre proporcionales. La portada admite `portada_rotulo` (p. ej. «PENALTIS») en vez del nombre.
  - **Sin brillos en las gráficas** (14-dic-2026, el usuario: «anota para próximos vídeos que no quiero brillos en las
    gráficas»; sustituye al resplandor y al fogonazo de «columnas», «duelo» y «cifra»): ni resplandor detrás de la columna
    destacada, ni rayos, chispas, onda o destello blanco al aterrizar el dato. La gráfica se queda con el crecimiento, el
    rebote, el temblor, el sello, el empujón de cámara y el tambor (`BRILLOS_GRAFICAS`, solo con `EH_BRILLOS=1`).
  - **«duelo»** (7-dic-2026, el usuario: «gráficas muy escandalosas, que visualmente se vea la diferencia»): dos columnas
    gigantes en un panel más alto; la segunda (`destaca`) sale disparada en rojo, rebota, el panel tiembla con un fogonazo
    y cae un sello amarillo enorme con el `remate` («×4,5», «+41 %»), con golpe de bombo. Siempre desde cero: la
    diferencia es la real, nunca un eje recortado. Formato: `{"tipo": "duelo", "desde", "hasta", "rotulo", "lados":
    [{"etiqueta": "Al Barça", "valor": 6, "cuando": "…"}, {"etiqueta": "Al Madrid", "valor": 27, "cuando": "…",
    "destaca": true}], "remate": "×4,5", "fuente"}`. Cada valor, en las fuentes del día.
  - **«barras»** (30-nov-2026, mismo motivo): 2-3 cifras comparadas en barras que crecen mientras la voz las dice
    (lo que presentan las cuentas frente a lo que calcula un medio, antes y después…), cada una con su etiqueta y su
    atribución, y la fuente abajo. Cada valor tiene que estar en el material del día. Formato: `{"tipo": "barras", "desde",
    "hasta", "rotulo", "barras": [{"etiqueta": "Lo que presentan las cuentas", "valor": -168}, …], "unidad": "millones",
    "fuente"}`. En una noticia de cifras (cuentas, fichajes, sueldos, deudas), la escena que más ayuda a no desconectar.
  - **«periódico»** (30-nov-2026, el usuario: «para las imágenes de los vídeos de deporte que no tienes, las de AS, Sport,
    Marca… un trozo de papel imitando un periódico con su texto y su cita»): cuando quien dice la cita es un MEDIO (AS,
    Sport, Marca, El País…, `presentador.es_medio`), en el sitio del presentador sale un recorte de periódico: cabecera en
    banda oscura con el NOMBRE del medio en letra (nunca su logo real: marca registrada; pendiente del abogado), filete rojo,
    etiqueta amarilla «LO PUBLICA», comilla roja de adorno y la cita literal en grande (más grande cuanto más corta), que se
    marca con rotulador amarillo palabra a palabra mientras suena (30-nov-2026, el usuario: «que las citas sean atractivas
    visualmente»). Sin fecha (la cita puede ser de la edición de ayer). Lo pone el montaje solo, en los dos canales: el guionista solo atribuye la cita al
    medio en «quien_citas» (y no se avisa de «falta imagen» de un medio).
  - Formato: `{"tipo": "cifra", "desde": "se constituyen", "hasta": "de la mañana", "cifra": "23", "unidad": "DIC",
    "rotulo": "Se constituyen las Cortes", "detalle": "a las 10:00", "fuente": "Real Decreto 806/2026 · BOE"}` y
    `{"tipo": "documento", "desde": "lo deja escrito", "lee": "si transcurrido", "hasta": "nuevas elecciones", "titulo":
    "Constitución Española", "articulo": "Artículo 99.5", "texto": "…literal… (…)", "fuente": "Texto literal · BOE"}`.
    `desde`/`hasta`/`lee` son palabras tal cual se dicen en la voz; el texto del documento, el mismo que lee la voz.
- **Lo que se genera, se guarda** (28-nov-2026, el usuario: «las imágenes que generes guárdalas para reutilizar»). Toda imagen hecha con IA (ChatGPT `gpt-image-2`) se guarda en el catálogo en el mismo momento, también las de pruebas, con un nombre que diga lo que es: los fondos, en `Imagenes/Fondos/` (o `futbol/imagenes/Fondos/`) con el estilo de los que ya hay (p. ej. «Real Casa de Correos en la Puerta del Sol de Madrid.png», la sede de la Comunidad de Madrid, hecha tomando de modelo el de La Moncloa); las figuras, en `<catálogo>/IA/`; las poses extra de un personaje (cuerpo nuevo con su cabeza ORIGINAL pegada encima, la cara no la toca la IA), en `<catálogo>/IA/poses/NombreApellido_poseN.png`, que el montaje usa solo, una por cita (estándar visual). Nunca se queda una imagen buena solo en una carpeta temporal. La figura va vestida según su papel en la noticia (29-nov-2026, el usuario: «crear los personajes vestidos de árbitro»): los árbitros, con equipación de árbitro sin logos ni escudos; se guarda con su nombre completo (`CesarSotoGrado.png`, `JorgeFigueroaVazquez.png`) para no confundirla con otro del mismo apellido.
- **ESTÁNDAR DE ORO DE TODOS LOS VÍDEOS: Shorts y largos, en los dos canales** (18-dic-2026, el usuario: «Ha salido un vídeo muy bueno. Este es el estándar que quiero»; 19-dic-2026: «Los vídeos largos son muy aburridos, ¿por qué no se están haciendo con las normas de los Shorts? Las normas son para todos los vídeos de todos los canales. Todo lo que se haga tiene que tener de referencia ese vídeo como estándar y adaptarlo en los dos canales»). El modelo es el Short del gato de Laporta (`dia/2026-12-18-gato-futbol/shorts/short_1.json`) y todo vídeo, de Grada 47 o de El Hoyformativo, Short o largo, se compara con él:
  - **Guion:** un concepto con pulla (la idea que lo une todo, no un resumen); frases enlazadas con conectores («Pues mira», «porque», «y después de», «así que»), nunca frases sueltas que hagan subir y cortar la voz; cada cita literal con su contexto; remate final en una frase completa con nexo.
  - **Voz:** Tristán a temperatura 1,0 (sustituye a la 1,5 del 13-dic; `voz.AZURE_TEMP`), sin punto final en la última frase.
  - **Algo nuevo cada 5-7 s:** la cita con el elemento REAL de la historia en su fondo (`fondos_quien`; nunca personajes o mascotas inventados), cada cita en su sitio (`fondos_citas`), el presentador en el lugar de la pulla (`fondos_tramos`), escenas a medida en `escenas_dato` (catálogo en `oficina/CONTRATOS.md`, «Escenas a medida»: cifra, documento, barras, columnas, duelo, lista, ficha, mapa, logro, cuenta, camino, verifica, reloj, jarra, gato, papel), golpes en las pullas (`golpes`: **3-5 por Short y 2-3 por pieza del largo, en los dos canales**, 19-dic-2026, sustituye a los 6-9 de El Hoyformativo del 16-dic) y efectos de sonido; documentos recreados con «Recreación» al pie.
  - **En el largo**, cada pieza se hace como un Short de oro con sus propios campos en su sección de `episodio.json` (o en su bloque, El Hoyformativo): **al menos una escena a medida y 2-3 golpes por pieza**, `fondos_quien`, `fondos_citas` y `fondos_tramos` donde toque, y puentes con conector entre piezas. El montaje del largo (`presentador.largo`) usa lo mismo que el del Short: voz, fondos por tramo y por cita, escenas, golpes, menciones y efectos.
  - **Portada/miniatura** profesional elegida entre varias (`portada_fija` en el Short), sin OpenAI.
  - **Arranque con un comentario del presentador, no con una cita** (19-dic-2026, el usuario, sobre el Short de Cancelo —«Escándalo en la Copa. Un árbitro ha tenido la osadía de expulsar a un jugador del Barça»—: «creo que es el mejor inicio de vídeo que hemos hecho, porque es una opinión que genera expectación y no suena a cita literal, que no es tan atractivo»; y «que alguien le explique al árbitro que eso no se hace queda muy bien, deberíamos seguir esta línea de guion»). Los Shorts y las piezas del largo abren con una frase de opinión irónica del presentador que crea expectación (indignación fingida, la ironía al revés), y la cita literal llega después como prueba. Ironía de ese tipo dentro del guion: fingir que lo escandaloso es lo normal («que alguien le explique al árbitro que eso no se hace»).
  - **Fluidez de la voz, lo más importante** (19-dic-2026, el usuario: «tenemos que tener fluidez en la voz, muy muy importante, que no suene abrupto ni robótico, que sea fluido»): frases enlazadas con conectores, nunca un rosario de frases cortas con punto (que suben el tono y cortan en seco); si una toma suena abrupta o robótica, se reescribe la puntuación antes de montar.
- **OpenAI, solo para personas que faltan** (18-dic-2026, el usuario, tras elegir una portada hecha con OpenAI: «tienes que buscar otra forma de conseguir estos resultados sin gastar OpenAI en las portadas. OpenAI es para crear personas que no tenemos»). Las portadas y miniaturas no gastan OpenAI: se componen con medios gratuitos (catálogo, código, FLUX/Gemini para lo que no sea una persona real). **19-dic-2026 (el usuario: «los fondos con medios gratuitos para todos los canales. OpenAI solo se usa en G47 para crear los personajes que no tengan imagen en la biblioteca»):** los fondos nuevos tampoco gastan OpenAI, en ningún canal (Gemini → FLUX, `imagen_fondo.fondo_catalogo`); OpenAI queda SOLO para `figura_ia` en Grada 47, y solo si la persona no está en NINGUNA de las dos bibliotecas.
- **UN CLUB SALE CON SU ESCUDO, nunca con una persona** (20-dic-2026, el usuario: «para la figura del Barça has creado a Flick; cuando hablas de un club en general la figura tiene que ser el escudo del equipo»; y «borra la figura del PP»). Cuando habla o se cita a un club como institución («FC Barcelona», «Barça», «Real Madrid»…), sale su escudo real (`futbol/imagenes/Escudos`, de Wikipedia) en el sitio de la figura (`presentador.escudo_de`). `figura_ia` nunca crea una cara para un club, un partido ni una institución (se borraron «FcBarcelona», hecha con la cara de Flick, y «PartidoPopular»). Vale para los dos canales.
- **BIBLIOTECA DE IMÁGENES COMÚN A LOS DOS CANALES** (19-dic-2026, el usuario: «la biblioteca de imágenes tiene que ser común para ambos canales, porque en el vídeo de Puigdemont se ha creado el personaje y seguro que estaba en la biblioteca de El Hoyformativo»). **Fondos:** una sola carpeta, `Imagenes/Fondos` (`futbol/imagenes/Fondos` apunta a ella); lo que se añade sirve a los dos canales. **Personajes:** cada canal busca primero en la suya (`Imagenes/Políticos` o `futbol/imagenes/Personajes`) y, si no está, en la del otro (`presentador.catalogo`; los roles, siluetas e instituciones son de cada canal); `jornada_futbol` mira las dos antes de crear una figura con IA.
- **Figura nueva para quien falta, AUTOMÁTICA** (28-nov-2026, el usuario: «para recrear al personaje puedes usar cualquier foto, no hace falta que sea libre. Y puedes usar ChatGPT»; y tras la prueba con Alfredo Duro: «perfecto. Cuando falte una imagen haz lo mismo y la guardas»). Si una cita es de alguien sin figura, `presentador.sin_imagen` llama a `figura_ia.crea`: busca fotos reales suyas (Bing; cualquier foto, solo para el parecido; con el apellido en el título y una sola cara clara), pide a OpenAI (`gpt-image-2`) una figura de cuerpo entero con el estilo de dos figuras del catálogo (encuadre, luz, fondo negro), le quita el fondo y la **guarda** en `<catálogo>/IA/NombreApellido.png` (el original en `IA/_originales/`); sale ya en ese vídeo y se le manda al usuario por Telegram (si no se parece, se borra). Solo con nombre y apellido (un apellido suelto podría ser otra persona). Si falla, la cita la lee el presentador sin globo, se avisa y no se reintenta ese día (`archivo/figuras_ia.json`). Es la excepción a «nunca una cara generada»: se hace desde sus fotos reales, nunca se inventa. Gemini 2.5 Flash Image no sirve sin facturación y FLUX.2 klein bloquea a personas reales. `EH_SIN_FIGURA_IA=1` lo desactiva.
- **`quien_citas` manda** (30-nov-2026, fallo real: el titular de El Triangle «Laporta esconde más de 100 millones…» salió en un globo de Laporta, y el título de YouTube se lo atribuía, porque el protagonista `quien` era Laporta): cada cita es de quien dice `quien_citas`, en el montaje y en el título; un titular o una frase de un medio es del medio, nunca de la persona de la que habla.
- **Nunca se adivina quién dice una cita** (22-nov-2026, fallo real: «Vamos a seguir votando al PSOE», de ocho veteranos
  socialistas, salió con Sánchez, y una ironía de Urtasun salió con Rufián): si la frase que la introduce no nombra a un
  único hablante con imagen, la lee el presentador sin globo. Mismo apellido no es misma persona («Cayetana Álvarez de
  Toledo» no es «Pepe Álvarez»). En el guion, quien dice la cita se nombra justo antes de ella.
- **Nunca dos globos superpuestos ni un globo encima de un personaje:** el globo de una cita se va antes de que entre el
  de la siguiente; la misma persona escrita de dos formas («Feijóo» / «Alberto Núñez Feijóo») es una sola figura (antes
  salía dos veces, una a cada lado, con los globos encima).
- **Lo que engancha: el modelo del Short del VAR** (30-nov-2026, el usuario, tras ver que el Short de los audios del VAR de Figueroa y Soto Grado es el que más visitas y «me gusta» lleva en TikTok: «ok», a dejarlo como norma). Al ELEGIR y al ESCRIBIR un Short: (1) primero, lo que se cuenta «desde dentro» (audios del VAR, la cámara del árbitro, conversaciones captadas, imágenes inéditas, un documento interno) antes que lo que alguien dice en rueda de prensa o publica un medio; (2) una ESCENA con desenlace (quién hace qué, giro y consecuencia), no un tema que se explica; (3) abre una PERSONA con su frase más fuerte (figura y globo), nunca el titular de un medio; (4) hablan personas con cara: los medios, solo de fuente secundaria (en recorte, como mucho uno); (5) cada persona en su sitio (`fondos_quien`: sala del VAR, campo, sala de prensa…): el decorado cambia cada 4-6 s; (6) se entiende sin cifras ni contexto previo (cada persona, vestida de su papel); (7) la pregunta final, de dos bandos: «¿A o B?» (¿Mejor cámara o mejor actor?), que cada afición defiende la suya.
- **El formato que buscamos: la conversación** (30-nov-2026, el usuario, al ver el ejemplo del recurso de Bellingham: «esto es lo que busco en los vídeos, varios personajes opinando o dando su versión sobre el mismo tema […]. Sería como simular un diálogo o una conversación con distintos puntos de vista sobre el mismo tema. Muchos de estos diálogos quizás salen de vídeos y hay que transcribirlos, pero el formato es bueno porque al haber varios personajes en pantalla se llena y visualmente lo que se cuenta es más atractivo»). El Short ideal junta a 2-4 PERSONAS dando su versión del mismo hecho (el que acusa, el que se defiende, el árbitro, el entrenador…), en cruces de dos en pantalla, como si conversaran; el presentador hace de moderador irónico entre una versión y otra. Se buscan sus palabras también en los VÍDEOS: la jornada transcribe con Whisper (`videos.py`) los vídeos cortos de cuentas de la lista cerrada que incrustan las noticias candidatas, y lo que se oye vale como cita literal (atribuida a quien lo dice, «según DAZN»…). En un cruce, la cabeza de cada personaje queda siempre entera y dentro de la pantalla (si algo se corta, el brazo de fuera).
- **Citas de antes, solo como contexto y con fecha** (30-nov-2026, al rehacer el Short de Laporta en formato conversación: la respuesta del tesorero y el libro de Laporta eran de septiembre y la norma de «solo noticias de las últimas 30 h» las quitaba). La NOTICIA del Short es siempre de hoy; una cita de antes vale para dar la otra versión si el guion la marca en `citas_de_contexto` y la voz dice cuándo se dijo («el club ya respondió en septiembre», «lo dejó escrito en su libro»). Nunca se presenta como si fuera de hoy.
- **Nunca un personaje con la cara en sombra** (2-dic-2026, el usuario: «no se monta ningún vídeo con un personaje con cara con sombra, si no tenemos el personaje se crea y se hace el vídeo con él, si no se puede crear y no lo tenemos no sale, su frase la dice el presentador de turno»; fallo real: en el Short de Garamendi se creó su figura pero el vídeo salió con el personaje de rol, porque el rol se ponía antes de intentar la figura). Quien habla sin figura en la biblioteca se crea con `figura_ia` desde sus fotos reales ANTES de montar y el vídeo se hace con ella; si no se puede crear, su cita la lee el presentador como narración, sin globo ni figura. Un medio citado sale en su recorte de periódico. Ni roles con camiseta ni siluetas (`presentador.siluetas_para` ya no los pone; `EH_ROLES=1` solo para pruebas).
- **(Sustituido el 2-dic: nunca caras en sombra)** **Personajes de ROL con camiseta** (1-dic-2026, el usuario: «cuando no tenemos imagen de alguien, añadir un personaje que coja el rol de ese medio o persona: una persona con una camiseta con el nombre del medio; si es un entrevistador, una camiseta que ponga entrevistador»; elige la cara en sombra «mejor hecha» y el nombre «integrado en la camiseta», y «la misma estructura que para todos los personajes»). Sustituyen a las siluetas de perfil. Tres personajes ficticios (`futbol/imagenes/Personajes/Roles/RolSombra*.png`: hombre, mujer, veterano) generados con contraluz: la cara en penumbra y sin reconocerse (se cumple «nunca una cara generada»), la camiseta blanca iluminada. El nombre del medio o del papel («EL TRIANGLE», «ENTREVISTADOR») lo ESTAMPA el código (`camisetas.py`), nunca la IA: sigue el pecho y los pliegues, toma las sombras de la tela y queda por debajo de las manos; nunca el logo real. Salen cuando hablan 2+ partes sin cara, o cuando el guion pone a alguien en `camisetas` {quien: texto}; de pie, mismo plano y misma escala que cualquier personaje, y en su globo «personaje» o su papel. Con un solo medio citado en un Short con personas, el recorte de periódico. Una persona REAL sin imagen se hace antes con `figura_ia` desde sus fotos; el rol es para medios, papeles anónimos (entrevistador, portavoz) o si su figura no se puede hacer.
- **La entrevista, atribuida a quien la hizo** (1-dic-2026, el usuario pregunta si se atribuía la entrevista al entrevistador): se nombra el programa o medio que la hizo (p. ej. «La Fórmula del Éxito», el pódcast de Uri Sabat), no solo la cuenta que difunde el fragmento (Fútbolgate). El entrevistador sale como personaje de rol con el NOMBRE DEL PROGRAMA en la camiseta («LA FÓRMULA / DEL ÉXITO») y SU nombre en el globo («Uri Sabat · Entrevistador · La Fórmula del Éxito»), para que se sepa quién hace la pregunta (1-dic-2026, el usuario); en la voz, «Uri Sabat le pregunta…». Si el programa no tiene un entrevistador fijo conocido, «el entrevistador» del programa. Si no se sabe cuándo se grabó, no se dice «hoy».
- **(Sustituido el 1-dic por los personajes de rol)** Noticias sin caras: siluetas de perfil con un filo de luz (30-nov-2026, el usuario elige la maqueta «6A · solo un filo de luz» entre 14 ideas: «hay que encontrar una forma original para que cuando la noticia no tenga personajes también se pueda hacer tipo conversación»). Si en un Short hablan 2 o más partes sin figura (aunque hable también alguien con cara) (un medio, un club, LaLiga, un comité…), cada una es una silueta anónima de perfil (`Instituciones/PortavozPerfil.png`) con un filo de luz de su color (naranja, granate, azul, verde por orden de entrada), cara a cara en cruce: la de la izquierda mira a la derecha y la de la derecha a la izquierda, con su globo, su nombre y su fuente (`presentador.siluetas_para`). Con una sola parte sin cara (un medio dentro de un Short con personas), el recorte de periódico de siempre.
- **Shorts para TikTok: primer fotograma con impacto y caras de quien se nombra** (30-nov-2026, el usuario: «como los Shorts también los subo a TikTok, el primer fotograma tiene que tener impacto; y cuando habla de los jugadores, aunque no hablen ellos, que salga su imagen»). Los primeros 1,4 s, el `protagonista` en grande con el kicker en letras de golpe y su nombre en un faldón (escena «gancho»); si el Short ya empieza con alguien diciendo su cita (figura y globo), ese es el gancho y no se pone otro encima. Cuando el presentador nombra a alguien con figura en el catálogo, sale esa persona en su sitio hasta que acaba la frase (14-dic-2026, el usuario: «salen y se van muy rápido»: como mínimo 2,5 s y como mucho 4,5 s), con su nombre en un faldón rojo abajo (escena «mencion», `presentador.menciones`): coincidencia más larga del nombre, en mayúscula; un apellido común solo con su nombre de pila; nunca encima de otra escena ni junto a la cita de esa misma persona; la misma, como mucho cada 6 s. Solo en los Shorts (los dos canales). **Futbolistas con su equipación real** (30-nov-2026, el usuario: «los futbolistas vestidos de futbolista con su equipación real, aunque no lleve escudo, sí sus colores reales»): la figura de un jugador se genera con la equipación de su club (colores y diseño reales, sin escudo, marca ni patrocinador), la del portero con la de portero y guantes, la del árbitro de árbitro (`figura_ia.ropa_futbol`, `JornadaFutbol.ropa` desde su cargo).
- **El remate se va antes del cierre** (30-nov-2026, fallo real: «CULPABLES» seguía al entrar la pantalla final): el golpe del remate desaparece 0,35 s antes de que empiece «¿…? Te leo en comentarios».
- **Nadie se sale del encuadre** (30-nov-2026, el usuario: «en el vídeo largo el tamaño del presentador en algunos planos se sale porque es muy grande, el control de calidad debería de solucionar estas cosas antes de dar por terminado el vídeo»). En el largo, el plano cercano del presentador (×1,25) crece hacia abajo: la cabeza se queda a la altura del plano normal, nunca por encima del borde ni del rótulo. Una cabeza cortada o pisando la cabecera es **CORREGIR** en el control de calidad (agente y Gemini), nunca un aviso menor: se arregla antes de dar el vídeo por terminado.
- **Nada se solapa, NUNCA (usuario, 22-nov-2026, «importantísimo»):** ni personajes entre ellos (tampoco el presentador
  con el personaje que entra), ni globos, ni subtítulos con globos. En cada cambio de escena (presentador ↔ personajes,
  o de un cruce a otro) **sale uno del todo y después entra el otro** (desde el 28-nov-2026, con corte seco: en el mismo
  fotograma, nunca los dos a la vez): si la voz no deja hueco, se alarga el silencio
  (`presentador.HUECO_ESCENA`, 0,85 s, lo mete el montaje solo) y el guionista puede poner punto y aparte para dar ese
  respiro. El subtítulo del puente dentro de un cruce va en el hueco del globo derecho y se retira antes de que entre.
  Todo tiene que verse dinámico y natural: relevo limpio, sin esperas largas. En un cruce, cada personaje cabe en su mitad de la
  pantalla y los dos van a la misma escala (con los brazos abiertos se pisaban); entre citas de grupos distintos el
  presentador sale en pantalla (no se queda el escenario vacío).
- **La flecha de cada globo apunta a quien habla** (23-nov-2026: en los cruces, el globo de la derecha señalaba al de la
  izquierda). **Imágenes:** de cada político se usa la imagen individual; las recortadas de una foto de grupo
  (`Grupo/*_grupo.png`, poca resolución) solo si no hay otra (usuario, 23-nov-2026: «la de Sánchez no es la mejor»). Todo recorte de grupo lleva el sufijo `_grupo` (29-nov-2026, el usuario:
  «la imagen de Abascal no está bien recortada y no se parece mucho a él»: su `Grupo/Abascal.png` no lo llevaba y salía).
  Una cita corta (menos de 5 palabras) sale en globo si el guion dice quién la dice (`quien_citas`).
- **Ajustes del 23-nov-2026 (usuario):** (1) si la cita va en mitad de una frase («Les acusa de «…» con el voto útil»), la
  frase entera va en el globo, con las comillas marcando lo literal, y el presentador no vuelve solo para decir la cola;
  (2) **todos los personajes y el presentador, del mismo tamaño** en todo el vídeo: una sola escala (la que necesita el cruce
  más ancho; en un cruce, los brazos del lado de fuera pueden salirse un poco por el borde en vez de encoger a nadie);
  (3) fondo sin saltos de zoom (28-nov-2026: ahora, acercamiento lento y continuo, ver «Estándar visual»).
  **Personajes más grandes en los Shorts** (usuario, 23-nov-2026): plano medio, con la cabeza justo debajo de los globos
  (46 % de la altura) y el cuerpo cortado por el borde inferior; en los cruces puede salir por el borde de fuera hasta un
  tercio de la figura (brazo y hombro de fuera) antes que encoger a nadie.
- **Estándar visual** (28-nov-2026, el usuario, tras las pruebas 1-3c con el Short Sánchez–Ayuso, nota 8,7: «aplica estas
  mejoras para que los vídeos a partir de ahora sigan estos cambios y tengan esta calidad»). Vale para los Shorts, el largo y
  el canal de fútbol (`presentador.VISUAL`; `EH_VISUAL_CLASICO=1` vuelve al montaje anterior solo para comparar):
  (1) **relevos con corte seco**: presentador ↔ personaje cambian en el mismo fotograma que el fondo y el globo, como un
  cambio de cámara (el fundido dejaba 0,4 s el escenario medio vacío); (2) **subtítulos por frases** sobre una franja oscura
  redondeada, 7 palabras por trozo como mucho, cortando en la puntuación o antes de un nexo, con karaoke: la palabra que suena
  en una pastilla amarilla fija, sin saltos (12-dic-2026; el karaoke con muelle de Remotion se descartó: «a la larga es
  incómodo de ver»); los
  puentes entre dos citas de la misma persona también llevan subtítulo (el globo anterior se va antes); (3) **cita larga por
  partes** (más de 12 palabras: se corta en una coma), con el globo del mismo tamaño; (4) **el presentador cambia de pose y de
  plano** (normal ↔ más cerca) en la pausa de un punto en los tramos de más de 5 s (2,5 s como mínimo antes y 1,4 s después);
  (5) **una pose por cita** si el personaje tiene poses extra en `IA/poses/` (su cabeza original); (6) **acercamiento lento y
  continuo del fondo** (0,5 %/s, tope 5 %), que solo vuelve a empezar cuando cambia el fondo, sin saltos ni parpadeo;
  (7) **palabras clave en grande** (`golpes` del Short: amarillo sobre rojo; desde el 12-dic-2026 caen desde grande y girados
  con efecto muelle, tiemblan al llegar y se quedan algo torcidos con un halo rojo —el usuario, tras la prueba B: «hace que
  resalten»—; `"estilo": "tachado"` dibuja una raya roja que avanza —«FOBIA»— y `"corazon"` pone un corazón que late
  —«AMOR»—), que escribe el
  guionista: desde el 30-nov-2026 (el usuario: «es muy denso y visualmente poco atractivo, hace que desconectes; hay que
  encontrar un incentivo visual que mantenga dentro de la noticia») son 3-5 REPARTIDAS por el vídeo, más o menos una cada
  10 s (la idea de cada tramo y la del remate), nunca encima de una escena de dato (el montaje las quita); (8) **efectos de sonido suaves** (sustituye a «sin efectos» del 22-nov): soplo grave al entrar
  cada figura, burbuja al salir cada globo y golpe de bombo con cada palabra del remate, siempre ~7 dB por debajo de la voz;
  desde el 12-dic-2026 son **sonidos reales** de `canal/sfx` (sfx-kit, CC0): impacto en cada golpe, tambor en el último,
  rotulador en el tachado, campanilla en el corazón, sello en cada renglón de lista, contador con su aterrizaje en las
  cifras, soplo al entrar las figuras y «pop» en las citas (`EH_SFX_SINTETICOS=1` vuelve a los sintéticos);
  (9) en los Shorts, la etiqueta y la fecha bajan a la fila del kicker (fuera de los iconos de YouTube) y la cortina del
  cierre es más clara. Se siguen revisando los cambios de escena fotograma a fotograma antes de mandar el vídeo.
- **Largo:** logo «EL HOYFORMATIVO» arriba a la derecha y título de la pieza arriba a la izquierda. **Shorts:** cabecera del
  canal con la etiqueta de formato, kicker rojo, personajes en la mitad de abajo, bocadillo o subtítulo encima, y cierre con
  la pregunta y suscríbete.
- **Sin fondos borrosos.** Una viñeta oscura suave en los bordes para que se lea el texto.
- **Imágenes con fondo** (27-nov-2026, el usuario: «sí, hazlo»): el montaje solo usa figuras con fondo transparente. Las
  que el usuario sube con fondo (negro o liso) las recorta `recorta_imagenes.py` al empezar cada jornada (rembg, en el
  servidor): la copia transparente va a una subcarpeta `recortadas/` junto al original, que no se toca, y la cara no se
  retoca (solo se quita el fondo). Las fotos de grupo («fila», «grupo») no se recortan.
- **Miniaturas: el brief** (27-nov-2026, el usuario: «muy importante, la calidad de las miniaturas tiene que subir mucho»;
  sustituye a todo lo anterior sobre miniaturas, incluidos OpenAI y el estilo de brocha):
  - **Caras GRANDES**, del pecho para arriba, ocupando al menos el 55 % del alto; nítidas y reconocibles a 320 px (móvil).
    Las imágenes de `Imagenes/Políticos`, tal cual (solo escala y recorte; los rasgos son intocables).
  - **Un solo punto de atención**: se entiende en 1 s quién dice qué o quién contra quién.
  - **2-4 palabras**, enormes (Anton), con la palabra clave en un bloque amarillo. **Entre comillas solo si es literal**
    (sale dentro de una cita «…» de lo locutado); si es un titular nuestro, sin comillas.
  - **Nada tapa una cara**; la esquina de abajo a la derecha (la duración de YouTube) queda libre.
  - Contraste alto, fondo de `Imagenes/Fondos` oscurecido (nunca borroso), halo de color detrás de cada persona.
  - El gesto debe encajar con la noticia; hoy hay una o dos imágenes por político, así que se amplía el catálogo con gestos
    (serio, enfadado, señalando) cuando el usuario las aporte.
  - **Proceso** (`miniatura_pro.py`, en la jornada): cuatro diseños (duelo, reacción, primer plano, cita) y un juez con
    visión (Gemini) los puntúa con este brief a tamaño completo y a 320 px; se queda el mejor (informe en
    `revision/miniatura.md`). Si el juez no responde, el duelo (o el primer plano si no hay rival). Se pone sola al subir.
- **El primer segundo de cada Short es una portada de calidad, tipo miniatura** (3-dic-2026, el usuario, para TikTok:
  «los primeros fotogramas más tipo portada o miniatura, pero hecha con calidad»; sustituye a «sin portada» del 29-nov).
  `portada_short.py` la dibuja (persona en plano medio con la cara grande, su frase LITERAL enorme con la palabra clave en
  amarillo, rótulo con el nombre corto, marca del canal) y la pone los primeros 1,2 s con un leve acercamiento; la voz
  arranca a la vez con el gancho. Modelo: la portada de Simeone del 3-dic («Buscábamos que no se lesionara nadie»): SOLO el protagonista, en plano medio con la cara grande, en el fondo de su cita, con su frase gancho literal y su nombre corto. El guion la fija con `portada` (3-7 palabras literales) y `destaca`; `portada_quien` solo si hace falta otra persona. En YouTube sigue
  SIN miniatura aparte (29-nov: «a los shorts no le pongas miniatura, no funciona»). Lo ya subido no se rehace.

## 7. Monetización (todo lo que se sube tiene que serlo)
- **Riesgo n.º 1: «contenido no auténtico».** Guion original cada día con narrativa propia, estructura variable, imágenes que
  no se repiten, metadatos únicos.
- Licencia comercial de todo: voz Azure, música propia, imágenes de `Imagenes/` (las aporta el usuario para uso en el canal),
  tipografías OFL. Si falta algo, **no se sube**.
- Anuncios: nada de detalles gráficos de víctimas, cuerpos ni violencia; miniatura y título sin morbo ni gritos.
- Elecciones: nunca dar como cierto algo falso sobre cómo, cuándo o dónde votar.
- IA: la descripción dice que hay voz sintética y ayuda de IA, que los fondos, el presentador (ficticio) y las ilustraciones
  de los políticos son de IA y que las frases que se les atribuyen son citas literales publicadas por los medios. Como salen
  personas reales ilustradas, el vídeo se marca como «contenido alterado o sintético» (`subir.py`). Un personaje ilustrado
  **solo «dice» frases literales suyas comprobadas** (§2), nunca una paráfrasis. Las descripciones dicen que las frases están comprobadas y que el equipo
  editorial revisa antes de publicar (es verdad: publica el usuario).
- Metadatos: vídeo con 35-45 etiquetas y 12-15 hashtags; Shorts con 15-25 etiquetas y 8-12 hashtags; solo de personas y temas
  que salen; títulos con verbos neutros.
- **Búsquedas reales primero** (usuario, 22-nov-2026: «llegar al máximo posible de búsquedas»): `palabras_clave.py` investiga lo
  que más se busca en YouTube sobre política española (autocompletado de YouTube en España para cada político, partido y
  tema, y etiquetas de los vídeos más vistos del mes) y lo guarda en `archivo/palabras_clave.json` (se refresca cada 3 días;
  la parte de la API, a mano: `palabras_clave.py investiga`). Al publicar, `para_video()` elige las búsquedas que describen
  ESE vídeo (todas sus palabras salen en él; un apellido ambiguo suelto no vale; nada de «en directo», «entrevista»... si no
  lo es) y pregunta en directo por los temas del día. Van primero en las etiquetas; los hashtags más buscados, tras los 3
  visibles; en la descripción, solo dentro de frases naturales (una lista de palabras clave es spam para YouTube).

## 8. Derechos de autor
- Los hechos se cuentan con **palabras propias**; nunca se lee ni se muestra un artículo, titular o captura de un medio.
- Citas de políticos: cortas, entre «», atribuidas, de declaraciones públicas.
- **Fotos:** solo de licencia libre con crédito en pantalla y en la descripción: CC0, dominio público, CC BY y fuentes oficiales
  que permiten reutilizar citando (Moncloa, Congreso, Senado); CC BY-SA con «foto adaptada» en la descripción. **Nunca** fotos
  de periódicos, agencias (EFE, Europa Press…), Getty ni capturas de televisión, ni con licencia NC o ND. Nunca víctimas ni
  personas ajenas a la noticia.
- Las ilustraciones de políticos son las de `Imagenes/Políticos` (las aporta el usuario); se usan solo para mostrar algo que
  dijeron de verdad (frase literal comprobada) y nunca para hacerles «decir» o «hacer» otra cosa.
- Música propia: sin reclamaciones de Content ID.

## 9. Proceso y control de calidad
- **La toma que se aprueba es la que sale en el vídeo** (20-dic-2026, el usuario: «¿el audio es el que yo aprobé?»; no lo era: la toma de prueba se grababa con otra cola, tenía otra clave de caché y el montaje usó otra lectura de Tristán). Las tomas de prueba de un Short se graban SIEMPRE con `voz_prueba.py <carpeta> [N]`, igual que las pide el montaje; antes de mandar un vídeo se comprueba que su pista de voz es la toma aprobada.
- **El guion se aprueba ANTES que la voz** (15-dic-2026, el usuario: «no hagas nada de voz hasta que se dé el ok al
  guion; cuando se haga un cambio me muestras el guion con el cambio y hasta que no le dé el ok al guion no se hace la voz
  ni nada más»). Orden fijo de los encargos a mano: guion completo → OK → voz por Telegram → OK → montaje. Cada cambio
  vuelve a enseñar el guion entero. Para que la voz lea mejor solo se toca la puntuación, y también se enseña antes.
- **Control previo antes de montar** (14-dic-2026, el usuario: «todo esto el control de calidad debería detectarlo, ya que
  tarda tanto en montar el vídeo»). `previo.py <fecha> <n>` tarda segundos y se pasa SIEMPRE antes del render (la jornada
  de fútbol lo lanza sola y lo manda por Telegram): escenas de dato que el verificador quitará, anclas que no están en la
  voz, documentos que caen dentro de una cita con `quien_citas`, personajes nombrados que no saldrán porque una escena les
  quita el hueco, tramos de más de 15 palabras sin pausa y, sobre la toma de la caché, frases que la voz lee atropelladas
  (más de 9 sílabas/s o un 20 % por encima del resto) o frenadas. Lo que marque se arregla en el guion antes de mandar la
  voz y de montar.
- **La voz se aprueba ANTES de montar** (13-dic-2026, el usuario: «el sonido deberías haberlo enviado antes de montar el
  vídeo porque si ahora falla algo de la voz hay que repetir todo»). Primero se genera la voz definitiva (queda en la
  caché y el montaje la reutiliza), pasa `voz_calidad.py` (Whisper) y se manda por Telegram con sus avisos; el render
  empieza solo con el visto bueno. Un cambio de voz cambia los tiempos de todo el vídeo y obliga a montarlo entero.
- **Acabado y revisión automática de cada Short, en los dos canales** (13-dic-2026, el usuario tras la prueba A/B del
  8-0: «queda un poco mejor»). El render sale sin pérdida y con las pistas por separado (voz, música, efectos); tras la
  portada, `postpro.py` hace el acabado en una pasada (voz «de radio», hueco a la voz en la música, −14 LUFS en dos
  pasadas, color y nitidez, UNA sola compresión final). Luego `revisor_imagen.py` (choques entre elementos, rayas que
  cruzan texto, zona que tapa YouTube, escenas o golpes perdidos) y `revisor_sonido.py` (volumen, pico, silencios, voz
  sobre música) mandan por Telegram el resumen y la hoja de contactos. Lo que hay que leer va por encima de la franja de
  abajo de YouTube Shorts (`ZONAS_SEGURAS`: nombres a 0,765 de alto; gráfica de columnas de 920 px con escudos y equipos
  más arriba; la raya del «doble» empieza en la columna de referencia). Sonido: «tic» al subir cada columna y la música
  se retira justo antes del remate. Cada fallo nuevo que se vea a mano se enseña al revisor para que no vuelva.
- Mesa de control (verificador, defensor de los límites —el antiguo defensor de la neutralidad: desde el 16-dic-2026 vigila honor, insultos y hechos, no el equilibrio—, asesor de cumplimiento) con APTO/CORREGIR por pieza; prechequeo
  mecánico (citas literales, gancho, tono, coletillas, repeticiones, duración).
- **Antes de entregar cualquier vídeo se miran sus fotogramas.** El control de calidad marca CORREGIR si: el tono es plano;
  falta el karaoke o no es TikTok; una escena sale sin personaje (salvo las escenas de dato de §6) o con la cara equivocada; hay repeticiones; un fondo no es
  político; o se incumple cualquier punto de esta guía.
- **Publicación automática** (27-nov-2026, el usuario: «quiero automatizar todo el proceso, no quiero tener que ocuparme
  de nada del canal»; sustituye al OK previo por Telegram del 21-nov): la jornada sube SOLOS el largo (`subir.py FECHA`) y
  los Shorts (`subir.py FECHA shorts`), privados y PROGRAMADOS en su franja, y avisa por Telegram con el enlace y la hora. El largo se manda además SIEMPRE por Telegram, en los dos canales (3-dic-2026, el usuario: «pásame también los largos por Telegram siempre»; `notifica.manda_largo`, desde `subir.py`; si pasa de 50 MB, copia comprimida `episodio_tg.mp4`).
  Hasta esa hora el usuario puede pedir que se pare o se cambie. Antes de subir, el control de calidad y los fotogramas
  se revisan igual. La versión anterior se borra después de subir la nueva, nunca antes.
- **Títulos: quien dijo la frase, por el nombre con que se le conoce** (29-nov-2026: salió «…: Vázquez» por Jorge
  Figueroa Vázquez): si el título se rehace para nombrar a quien la dijo, conserva el resto del título; en el Short,
  `nombres_cortos` = {nombre completo: como se le conoce} («Figueroa», «Soto Grado») cuando no es el último apellido.
- **Grada 47: prioridad Real Madrid y Barça** (29-nov-2026, el usuario: «los clubs con prioridad son Real Madrid y Barça, no
  importa si no hay variedad y solo hay noticias de estos dos equipos, a no ser que haya una noticia o algo muy importante y de
  interés que sí merezca un vídeo propio»): los temas del canal son del Madrid y del Barça aunque no haya variedad; otro club
  solo entra con una noticia de mucho interés general.
- **Grada 47 no es neutral** (5-dic-2026, el usuario: «El tono del canal no es neutral, es ir a hacer ironía sobre lo más
  polémico y como en España lo más polémico es el Barça […] es normal que salgan más vídeos del Barça»; sustituye a la
  neutralidad del 26-nov): se elige la polémica más fuerte del día y la ironía y el sarcasmo van a por ella, sin reequilibrar
  ni repartir entre clubes y sin cuota por club; dos o más días seguidos del Barça (o de quien sea) no es un problema. Lo que
  NO cambia: todo dato real y con su fuente, citas literales, nada se da por cometido sin sentencia ni se afirman delitos,
  trampas o dopaje sin pruebas (derecho al honor: «tramposo», «mentiroso» o «dopado» no se dicen como hechos; la ironía
  lo deja ver con los datos). El canal de política, El Hoyformativo, tampoco es neutral desde el 16-dic-2026 (§3).
- **Grada 47: si no hay polémica de partido, polémica institucional** (29-nov-2026, el usuario: «cuando no hay polémica
  arbitral o relacionada con partidos, se puede buscar otro tipo de noticias atractivas relacionadas con los equipos, como
  algo negativo de Tebas, el Barça y el Madrid: sus obras, sus deudas, sus denuncias, sus polémicas, algo controvertido»):
  primero la polémica de partido con citas; si no la hay (o ya está contada), la institucional (Tebas y LaLiga, deudas,
  obras, denuncias y juicios, elecciones, multas). Mismas exigencias: citas literales y,
  en lo judicial, nada se da por cometido sin sentencia. **Fútbolgate** (@futbolgate_ES; 30-nov-2026, el usuario: «añade
  Fútbolgate a los medios y cuentas oficiales») es fuente de Grada 47 (lista de `futbol/fuentes.py` y lectura diaria): vale
  lo que AFIRMA, atribuido («según Fútbolgate») o contrastado; sus documentos, letra a letra; lo que solo insinúa (un
  «🤔» con imágenes juntas) no es un hecho y no se cuenta. Una historia, un Short: nunca dos ángulos del mismo partido. Solo noticias recientes, del mismo día (últimas 30 h; el usuario, 29-nov: «tienen que ser noticias recientes o del mismo día»).
  Los temas graves (racismo, violencia, muertes, lesiones graves, sucesos) no van en Grada 47: no caben ironía ni sarcasmo con eso.
- **El vídeo largo de Grada 47** (2-dic-2026, el usuario elige «la opción A»: resumen de polémicas; y el horario «largo 14:00, Short 20:00»). Cada día, además del Short, un largo de unos 2 minutos con **las 3-4 polémicas del día de Madrid y Barça, cada una en formato conversación** (2-3 personas con su versión, cruces de dos), con las mismas normas que el Short (citas literales con su contexto, ironía enlazada que reparte, partitura §4, fondos de cada persona y presentador en un sitio de fútbol). Lo escribe `redactor-futbol` en `dia/<fecha>-futbol/episodio.json` (formato del largo de política: sumario solo para la miniatura, piezas «01 / …» con `fondos_quien` y `fondo_presentador`, despedida), lo controla `JornadaFutbol.guion_largo`, lo monta `presentador.py <fecha>-futbol largo` con la marca GRADA 47, `publicacion_largo` escribe `publicacion.md` y `subir.py <fecha>-futbol` lo sube a Grada 47 (Deportes), privado y programado a las **14:00**; el Short, a las **20:00** con el enlace al largo. Para llegar, **la jornada de fútbol va a las 7:30** (cron), antes que la de política (10:30), que la espera si aún sigue.
- **Jornada diaria de Grada 47** (29-nov-2026, el usuario: «monta el cron y deja todo bien montado para que empiecen a
  generar vídeos a partir de mañana»): cada día a las 7:30 (Madrid; hasta el 2-dic, a las 16:30) `jornada_futbol.sh`: el largo y 1 Short (2-dic-2026: 1 Short y 1 largo al día), privado y
  programado en la franja de Grada 47 (20:00), con el vídeo y su enlace por Telegram para pararlo si hace falta.
  Si no hay polémica con citas literales del día, ese día sale uno o ninguno.
- **Canal propio para el fútbol** (29-nov-2026, el usuario: «he creado un canal nuevo de YouTube para los vídeos de
  fútbol»): lo de `dia/*-futbol` se sube a ese canal, nunca al de política, con su autorización aparte
  (proyecto de Google Cloud PROPIO de la cuenta de Grada 47 → `client_secret_futbol.json`; `subir.py autorizar futbol` → `token_youtube_futbol.json`; 29-nov, el usuario: «trata los canales como independientes») y sus franjas (`archivo/programacion_futbol.json`); categoría
  Deportes, con el nombre del canal, «Grada 47» (#Grada47), sin la marca El Hoyformativo ni hashtags de política; `subir.py` comprueba que la autorización es de Grada 47 y si no, no sube nada, y sin las listas de reproducción del canal de política.
- De cada día queda solo la última versión (se borra la anterior si sigue privada). **Antes de rehacer algo se comprueba si ya está publicado: lo publicado no
  se toca.**
- Aviso por Telegram al terminar o si algo falla, en lenguaje llano. Nunca se muestran claves ni secretos.
- Cada cambio de código o de esta guía: commit y push a `origin/main` (el servidor es la propia copia de trabajo).

## Fuentes de las normas de YouTube y derechos
- Contenido no auténtico y reutilizado: https://support.google.com/youtube/answer/1311392
- Contenido alterado o sintético: https://support.google.com/youtube/answer/14328491
- Directrices para anunciantes: https://support.google.com/youtube/answer/6162278
- Requisitos del Programa de Socios: https://support.google.com/youtube/answer/72851
- Preguntas frecuentes de Creative Commons: https://creativecommons.org/faq/
- Ley de Propiedad Intelectual (arts. 32 y 33): https://www.boe.es/buscar/act.php?id=BOE-A-1996-8930

## Mejoras de calidad aprobadas (23-nov-2026, el usuario: «aplica todos menos el 7»)
- **Gancho:** se elige y abre con la frase de más gancho (expresión coloquial, metáfora, insulto político, sorpresa).
- **Cierre de los Shorts:** el remate, que enlaza con la portada y la primera frase para que el Short se repita; sin
  pregunta en la voz (4-dic-2026; la pregunta, en la descripción).
- **Títulos:** ≤ 45 caracteres en Shorts (≤ 60 el largo), apellido que se busca + expresión de gancho; `titulos.py`
  comprueba que la frase va con el nombre de quien la dijo y, si no, lo rehace.
- **Publicación programada** (27-nov-2026, el usuario: «primero se sube el vídeo largo y después los Shorts, espaciados según
  la mejor hora; a los Shorts, el enlace al largo»): se sube privado y PROGRAMADO. **Primero el largo, a las 14:00** (pico de
  la comida en España; si esa hora ya pasó, al siguiente cuarto de hora del mismo día). **Después el Short, a las 20:00** (2-dic-2026, el usuario: «a partir de ahora cambio de estrategia, hacemos 1 Short y un vídeo largo por día y por canal»; antes, dos Shorts a las 20:00 y 22:00), siempre al menos 1 h después del largo y sin repetir franja (un tercer
  Short, a la primera franja libre del día siguiente). Cada Short
  lleva el enlace al largo en la primera línea de la descripción y en el comentario del canal; si el largo no se ha podido
  subir, los Shorts esperan. `subir.py ... --sin-programar` para no programar.
- **Listas de reproducción** automáticas (`listas.py`): «Los cruces del día», «El resumen diario» y una por político principal.
  Grada 47 (17-dic-2026) con las suyas: «Las polémicas del día», «El resumen de Grada 47» y una por personaje principal
  (`archivo/listas_futbol.json`).
- **Calidad de imagen:** codificado final crf 17 preset slow (el sonido ya iba a −14 LUFS).
- **Comentario del canal** con la pregunta y «👍 Sí · 👎 No» (fijarlo y las encuestas de comunidad, a mano: la API no deja).
- **Retención:** `retencion.py` (en el informe semanal) mide la caída a los 3 s, a la mitad, al final y por tramo.
  Círculo cerrado (17-dic-2026, mejora 6): cada lunes saca además `archivo/aprendizajes_retencion.md` (y `_futbol.md`),
  5-8 lecciones con datos («Funciona:» / «Evitar:») que el guionista recibe en cada guion de los dos canales. Son datos,
  no normas: si chocan con NORMAS.md, manda NORMAS.md.
