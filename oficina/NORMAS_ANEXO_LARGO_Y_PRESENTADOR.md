# ANEXO DE NORMAS: vídeos largos y montaje con `presentador.py`

**Forma parte de la guía única (`NORMAS.md`) y obliga igual**, pero solo cuando se hace un vídeo LARGO, un monográfico, un especial de elecciones, una escena de dato
o un montaje con `presentador.py` (también las jornadas automáticas, hoy en pausa). Quien haga una de esas cosas lo lee ENTERO, además de `NORMAS.md`.
Los Shorts normales, con HyperFrames, no lo necesitan. Si algo de aquí choca con `NORMAS.md`, manda `NORMAS.md`.
Texto traído tal cual de `NORMAS.md` el 31-dic-2026, sin cambiar una palabra (copia de antes: `oficina/copias/NORMAS_2026-12-31_antes_de_limpiar.md`).

## Vídeo largo y encargos especiales (de §5)
- **Vídeo largo de 1:30, en los dos canales** (19-dic-2026, el usuario: «los largos deberían durar 1:30 minutos aproximadamente porque no los ve nadie y no merece la pena hacerlos más largos»): **205-220 palabras con la despedida** (22-dic-2026: con 250 salía atropellado) (medido con la voz real: El Hoyformativo, unas 2,7 palabras/s con pausas y relevos; Grada 47, unas 3,1) y **3 piezas**: la **primera, el cruce más duro del día** (unos 30 s, 75-85 palabras): se monta como cruce (el vídeo abre con una opinión del presentador que anuncia el hilo del día, no con la cita), con los dos personajes en pantalla (cita; puente de 12 palabras como mucho con el nombre del que replica; réplica; contrarréplica si la hay). Después, **2 piezas de 20-25 s** (50-65 palabras) con lo más impactante del día, cada una un cruce o una frase con gancho y su réplica. Sin sumario narrado; nada de noticias generalistas ni antecedentes. Lo que no quepa, a los Shorts. El largo se escribe con HILO CONDUCTOR y SENCILLEZ (punto siguiente).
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
- **Día monográfico por encargo del director** (20-nov-2026, el usuario): si `encargo.json` trae `monografico`, el largo y
  los Shorts de ese día tratan SOLO ese tema (mismo formato del largo de 1:30, sus bloques = sus cruces), con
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

## Aspecto y colocación con `presentador.py` (de §6)
  - **Estilo visual de los Shorts de política = el de Grada 47** (16-dic-2026, el usuario: «quiero que se parezca más a G47,
    que tiene más calidad»): fondos por tramos (`fondos_tramos`, 4-6 tramos con el sitio del que se habla en cada momento,
    solo fondos que existan en `Imagenes/Fondos`), 2-4 golpes repartidos por todo el Short, escena «cifra» cuando el material
    trae un número llamativo, portada «cartel» con la cara del protagonista (`portada_quien`, letra Bangers), letreros de los
    fondos difuminados (`EH_VELO`, puesto por `jornada.py`) y `nota` en la descripción cuando haga falta. Lo pide `jornada.py`
    al guionista (Opus) en cada Short.
- **El presentador está a la IZQUIERDA mientras el narrador lee el guion** (es quien narra), con el subtítulo karaoke de lo
  que dice.
- **Cruce de declaraciones:** el que ataca **se queda a la izquierda** y **el que replica entra por la DERECHA** con su
  réplica. Los dos bocadillos se ajustan al hueco entre ellos sin taparse ni tapar a nadie (en el largo, el del ataque arriba
  y la réplica abajo; en los Shorts, los dos encima de los personajes). Al acabar sus citas **salen y vuelve el presentador**
  con su chascarrillo o siguiendo el guion. Nunca dos figuras fundidas en el mismo sitio: primero sale una y luego entra la otra.
- **Ritmo:** la voz lee de corrido cada pieza (lectura entera, §4) y los cambios de imagen caen en las pausas que marca el
  guion; entre noticias del largo, 0,5 s.
- **Un cuadro de datos nunca se ve vacío** (27-dic-2026): entra 0,6 s antes de su primer número, aunque su frase empiece antes; mientras, sigue el presentador (lo hace el montaje solo).
- **El remate se va antes del cierre** (30-nov-2026, fallo real: «CULPABLES» seguía al entrar la pantalla final): el golpe del remate desaparece 0,35 s antes de que empiece «¿…? Te leo en comentarios».
- **Nadie se sale del encuadre** (30-nov-2026, el usuario: «en el vídeo largo el tamaño del presentador en algunos planos se sale porque es muy grande, el control de calidad debería de solucionar estas cosas antes de dar por terminado el vídeo»). En el largo, el plano cercano del presentador (×1,25) crece hacia abajo: la cabeza se queda a la altura del plano normal, nunca por encima del borde ni del rótulo. Una cabeza cortada o pisando la cabecera es **CORREGIR** en el control de calidad (agente y Gemini), nunca un aviso menor: se arregla antes de dar el vídeo por terminado.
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
  (0) **nunca menos de 1 s de presentador entre dos cosas** (20-dic-2026, el usuario: «haz todos los cambios necesarios para que el vídeo quede profesional y fluido»; se veía al presentador 0,3-0,6 s entre una escena y una cita o antes de una mención): la escena anterior se alarga o la siguiente se adelanta (`presentador._sin_huecos_cortos`); (1) **relevos**: la figura, el fondo y el globo cambian a la vez (en `presentador.py`, en el mismo fotograma; en el estándar del 27-dic-2026, con un fundido de 0,3 s del plano entero); (2) **subtítulos por frases** sobre una franja oscura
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

## Escenas de dato: formatos y detalles (de §6)
- **Escenas de dato: la cifra y el documento en el sitio del presentador** (30-nov-2026, estándar aprobado; guion en §4
  «Noticias sin personajes»). En el guion del Short (`short_N.json`) o del bloque del largo (`bloques/NN.json`), el campo
  `escenas_dato`. Al decirse su frase, **el presentador sale** y entra la tarjeta en su sitio (con un leve
  rebote); la voz sigue narrando y al acabar vuelve el presentador:
  - **«cifra»**: panel oscuro con borde amarillo; arriba un rótulo rojo («SE CONSTITUYEN LAS CORTES»), el número enorme en
    amarillo, que **cuenta hasta su valor** y cae con un golpe de bombo, con su unidad en blanco («23 DIC», «5 DÍAS»),
    un detalle («a las 10:00») y «Fuente: …». El subtítulo sigue arriba. **Cifra negativa (pérdidas, caídas), todo en
    rojo y con gráfica de bolsa** (23-dic-2026, el usuario: «los números negativos, acompañados de una gráfica tipo bolsa
    cuando tiene una gran caída, todo en rojo»): borde y número en rojo y, debajo del número, una gráfica que se dibuja
    subiendo y se desploma. Sale sola con «cifra» que empieza por «-» (o con `"bolsa": true`); el detalle, corto (una línea).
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

## El largo en pantalla (de §6)
- **El largo, lleno y con todos del mismo tamaño** (22-dic-2026, el usuario: «los vídeos largos quedan muy vacíos y monótonos, un personaje a la izquierda y texto a la derecha… y que el tamaño de los personajes sea el mismo en todos»; aprueba las maquetas). En los dos canales: presentador y personajes en PLANO MEDIO y a la misma escala (se mide la cabeza de cada figura, no el encuadre de la foto); a la derecha del presentador, el panel de **datos** de la sección (1-2 por pieza que expliquen, el dato grande con su fuente; nunca una fecha suelta); citas en letra grande en la mitad derecha; cada pieza con UNA escena a medida y UN golpe (arriba a la derecha); y 1 s de cortinilla «02 / 03» con el titular al empezar cada pieza. Lo que escribe el guionista en su bloque viaja dentro de la sección del episodio, y si una frase cambia (hilo, control de voz) se ajustan sus marcas.
- **Más ritmo en el largo** (22-dic-2026, el usuario: «ok a todos los puntos»): en los dos canales, (1) el largo ARRANCA con su miniatura a pantalla completa 1,3 s (la miniatura se hace antes del montaje: lo que promete se ve en el primer segundo); (2) barra de progreso de las piezas bajo el titular de la sección; (3) la pose del presentador acompaña a la frase (pregunta: encoge los hombros; escándalo: brazos en jarra; tú/usted: señala; cifras: cuenta con los dedos; «pero»: mano en alto; remate: brazos cruzados), con poses nuevas hechas con IA gratis (FLUX.2 de Cloudflare) y SIEMPRE con la cabeza original de sus fotos (el usuario: «le has cambiado la cara»); (4) cara a cara cuando la narración presenta una réplica («…le contesta», hasta 25 palabras entre las dos citas); (5) sonido al entrar un dato, en la cortinilla y en el arranque; (6) 1:30 de verdad: si la narración pasa de 230 palabras, Opus la recorta a 205-220 antes del control de voz; (7) el informe semanal dice en qué segundo y en qué pieza se va la gente de cada largo (`retencion_largo.py`, los dos canales).
- **El largo, claro y sin atropellarse** (22-dic-2026, el usuario: «el montaje queda muy atropellado, no es dinámico y con ritmo; da la sensación de que no se sabe de qué se está hablando… quita los iconos, no queda profesional»): en los dos canales, (1) RÓTULO DE TEMA fijo y grande abajo a la izquierda durante toda la pieza («tema» de 2-4 palabras de la sección o su título); (2) por pieza, como mucho una escena, 1-2 datos que expliquen y un golpe, y cada apoyo dura su frase entera (los datos, 3,5 s como mínimo); (3) la misma estructura en todas las piezas: qué pasó, la cita, el dato, la réplica, el remate; (4) el presentador cambia de pose o de plano como mucho cada 5 s; (5) 205-220 palabras, una cita y una réplica por pieza; (6) sin animaciones de iconos. Y SUPERVISIÓN DEL MONTAJE: antes del render completo, `presentador.py` hace un ENSAYO con un fotograma de cada escena, dato, cita, golpe y cortinilla (detector de choques + revisión con visión gratuita, `ensayo_largo.json/.jpg`); si hay fallos, el montador los corrige en episodio.json y se repite, sin montar el vídeo entero.
- **Plano visual y cámara** (22-dic-2026, el usuario: «ok a 1, 2 y 3»; las animaciones Lottie se quitaron el mismo día: «no queda profesional»), en los dos canales: (1) el guionista marca en el largo, frase a frase, la pose («poses») y el plano («planos»: cerca/medio) del presentador, y el montaje lo respeta; (2) en el largo, fondos con profundidad: la cámara se mece despacio y lo cercano se mueve más que lo lejano.
- **El largo de El Hoyformativo, de una vez** (22-dic-2026, el usuario aprueba la propuesta de gastar menos Claude): el guionista (Opus) escribe todas las piezas en UNA llamada (un fichero por pieza, un solo relato: no hay paso de «hilo» después, salvo que alguna pieza haya tenido que escribirse sola); las correcciones de calidad, de la mesa y del verificador van también en una llamada cada una. Como en Grada 47.
- **Mejoras visuales del 22-dic-2026** (el usuario: «ok a todo»), en los dos canales: el presentador SEÑALA el dato mientras está a su lado; la cita de un mensaje en X sale como TUIT (nombre, insignia, @cuenta oficial de las listas cerradas de cada canal); escena «titular» del medio (literal, en su recorte de periódico); el rótulo del nombre entra deslizándose con una barra del color de su club (amarillo si no tiene); el guionista usa mapa, camino, barras y titular cuando cuentan mejor la historia; y en Grada 47, marcador «POLÉMICAS DE LA SEMANA · MADRID n · BARÇA n» (cuenta los títulos de los últimos 7 días), que se aparta durante golpes y cortinillas.

## El largo de Grada 47 (de §9)
- **El vídeo largo de Grada 47** (2-dic-2026, el usuario elige «la opción A»: resumen de polémicas; y el horario «largo 14:00, Short 20:00»). Cuando el usuario lo pide, un largo de 1:30 con **las 3 polémicas del día de Madrid y Barça, cada una en formato conversación** (2-3 personas con su versión, cruces de dos), con las mismas normas que el Short (citas literales con su contexto, ironía enlazada que reparte, partitura §4, fondos de cada persona y presentador en un sitio de fútbol). Lo escribe `redactor-futbol` en `dia/<fecha>-futbol/episodio.json` (formato del largo de política: sumario solo para la miniatura, piezas «01 / …» con `fondos_quien` y `fondo_presentador`, despedida), lo controla `JornadaFutbol.guion_largo`, lo monta `presentador.py <fecha>-futbol largo` con la marca GRADA 47, `publicacion_largo` escribe `publicacion.md` y `subir.py <fecha>-futbol` lo sube a Grada 47 (Deportes), privado y programado a las **14:00**; los Shorts (a demanda), a las **20:00** con el enlace al largo.
