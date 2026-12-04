# RUTINA DIARIA v31 — ALPHA MARKETS (desde el 1-12-2026)

> **v33 (2-12-2026, orden de Antonio): GANCHO Y RETENCIÓN EN CADA VÍDEO.** Antes de escribir cada guion y antes de renderizar, leer `RETENCION_Y_GANCHO.md` (análisis de los 5 reels con más vistas): fotograma 0 con protagonista + cifra, voz desde 0,3 s con una de las 7 fórmulas de gancho, pieza nueva cada ≤ 2-3 s, tensión rojo↔verde, re-gancho a mitad, cierre en pregunta de debate, 28-35 s. `montar.py … dinamico` ya ejecuta `scripts/retencion.py` y avisa de lo que falte. La noticia con más gancho (protagonista + tensión) va al hueco de 15:30 o 21:00; los datos sin protagonista solo en historia. Medir cada viernes % que pasa de 3 s, tiempo medio y compartidos.

> **v31 (1-12-2026, orden de Antonio): 7 PORTADAS POR VÍDEO, RADICALMENTE DISTINTAS, Y CARPETA EN EL ESCRITORIO CON 7 PORTADAS + DESCRIPCIÓN + VÍDEO.** `scripts/portadas7.py` (`portadas4.py` es un alias) genera 7 de estos 8 diseños: claro editorial · candado/icono rojo · anillo % · versus antes→ahora · **veredicto** (tarjetas con rayos, ej. «¿Cuál es el mejor perp DEX?») · **barras** («¿RÉCORD?», gráfica de barras con segmento punteado) · **movil** (notificaciones en pantalla de bloqueo) · **ticket** (recibo de liquidación con sello). Los 4 últimos son los ejemplos que Antonio mandó el 1-12. Al bloque `portada4` de `entrega.json` se le añaden los bloques `veredicto`, `barras`, `movil` y `ticket` (campos en la cabecera de `portadas7.py`; rellenar siempre los que encajen con el tema, mínimo para llegar a 7 con datos propios; el resto lo completa el generador con diseños de historia). Todas las reglas de «4 portadas» de §5 pasan a **7**: mirar las 7 (Read), elegir la mejor para subir (nunca parecida a la del reel anterior), enviar las 7 al chat y **dejar en `C:\Users\orden\Desktop\<slug>\` la carpeta con el vídeo, la descripción y las 7 portadas** (`<slug>_portada_1.jpg` … `_7.jpg`, vía `SendUserFile` + `device_commit_files`).

> **v29 (30-11-2026, orden de Antonio): 5 VÍDEOS AL DÍA, TODOS LOS DÍAS (2 de mañana + 3 de tarde/noche) y CONTROL ANTI-ERRORES (§5b).** Motivo: los ~121.000 créditos mensuales de ElevenLabs sobraban (~44.000 sin gastar al mes con 4 vídeos). Se añade el **Vídeo E** (L-V: hueco 19:00 → publica 21:00) y en fin de semana pasan a ser 3 vídeos nuevos + los 2 de la cola atemporal. Las horas de publicación de vídeos (09:00, 12:00, 15:30, 18:30, 21:00) quedan siempre ≥30 min de cualquier historia. Ese mismo día, un vídeo salió con un error de calendario («hoy cierra Wall Street» cuando abría a las 15:30): por eso **toda noticia debe estar actualizada, contrastada y sin errores** (§5b es obligatorio antes de generar audio y antes de publicar).

> **v28 (29-11-2026, orden de Antonio):** de **CADA vídeo** se generan **7 portadas radicalmente distintas entre sí** (`scripts/portadas7.py`, ver §5; v31). Claude elige la mejor para subir el vídeo automáticamente (Instagram + YouTube) y **las 4 se entregan a Antonio** (chat + carpeta del Escritorio) para que pueda cambiarla si quiere.

> **v27 (26-11-2026, orden de Antonio):** (1) los vídeos se montan SIEMPRE con el **MODO DINÁMICO** (`ESTILO_DINAMICO.md`, `montar.py … dinamico`): animado todo el rato, stickers/monedas/imán/gráficas/ruletas que ilustran lo que se dice, y **en noticias de caída: pantalla roja + sirena + glitch (`crash`)**. El modo «analista» queda prohibido. (2) Las **portadas** de los vídeos usan los mismos 10 diseños (sin `foto_epica`; ver `ESTILO_DINAMICO.md` §Portadas). (3) Las historias de noticia usan `historias/estilos/make_story_estilos.py` con **10 diseños radicalmente distintos**: cada una distinta de la anterior (ver §3).

Una sola tarea programada ("RELOJ ALPHA MARKETS") se despierta cada hora en punto (Madrid) y ejecuta SOLO el hueco que toca según la tabla de abajo. Todo es autónomo: **se publica sin pedir permiso**. Si algo falla, se anota en el registro y se sigue con el siguiente hueco (nunca se publica algo roto o con datos antiguos).

Zona horaria: Europe/Madrid. Metricool: blogId 8199629. Instagram @4lphamarkets + YouTube.

> **v31b (1-12-2026, orden de Antonio): carpeta `C:\Users\orden\Desktop\PENDIENTES DE SUBIR` = cola de vídeos atemporales.** Se pueden subir **cualquier día** (también entre semana) cuando encaje. Mantenimiento (cada vez que se toque la cola y a las 21:00): comprobar en Metricool (`getScheduledPosts`) qué vídeos ya están PUBLISHED y **borrar su carpeta** del Escritorio (`device_request_delete_permission` + `rm`); los PENDING (programados) se conservan hasta que salgan. Estado 1-12: borrados HL STRATEGIES, saylor_tomlee, trump_media_bonos_tae, visa_usdpt_western_union (publicados). Programados y pendientes de salir: BTC Y HYPE (12-12 20:00), ETF VS FONDO (12-13 20:00), FISALIDAD ETF VS FONDO (12-19 16:00), RAINBOW (12-13 16:00; ojo: la carpeta tiene una versión NEON más nueva que la programada, sin subir), SATOSHI (reel 12-19 20:00; el vídeo largo se sube a mano a YouTube), TXFLOW (12-12 16:00), hyperliquid_strategies_cftc (12-05 16:00), strategy_compra_bitcoin (12-06 16:00).

> **v32 (1-12-2026, orden de Antonio): HUECO DE VÍDEO SIN NOTICIA BUENA = SE SUBE UN ATEMPORAL.** Si en un hueco de vídeo no hay noticia fresca que pase §5b (mínimo 2 fuentes fiables independientes, actual y verificada), **no se deja el hueco vacío ni se fuerza una noticia floja**: se programa a la hora de ese hueco un vídeo de `C:\Users\orden\Desktop\PENDIENTES DE SUBIR` (el que no esté ya programado/publicado; reprogramar con `createScheduledPost` usando el vídeo y portada de su carpeta, o `updateScheduledPost` si ya estaba en la cola), se anota en el registro y la carpeta se borra cuando salga PUBLISHED. Antonio dio permiso permanente para crear/escribir carpetas en `PENDIENTES DE SUBIR`: **cada vídeo nuevo atemporal que se edite se deja allí en su carpeta** (`<slug>/` con vídeo, descripción y 7 portadas, más la portada elegida marcada en el nombre `_SUBIR`). Cola atemporal en producción (1-12): 10 vídeos cripto (hackeos, halving, stablecoins, custodia, bitcoin vs oro, blockchain, timos, Ethereum, liquidaciones, fundamentales).

## 0. Al despertar (siempre, ≤2 min)
1. Hora y día de la semana de Madrid: `TZ=Europe/Madrid date`. Si la hora no está en la tabla, no hay nada que hacer: termina.
2. Clonar el repo (`GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/4lphamarkets/alpha-markets-media`) y leer `registro/AAAA-MM-DD.json` de hoy (qué se ha hecho ya: noticias usadas, huecos hechos, vídeos). **Si el hueco ya consta como hecho, no repetirlo** (otra ejecución pudo adelantarse).
3. ¿Hoy hay bolsa de EEUU? Consultar la lista de festivos NYSE (sección 6). Si NO hay bolsa (festivo o fin de semana) → **modo 100 % cripto** (todas las noticias, historias y vídeos son de cripto; no se hace la historia de precios de Wall Street). Si hay bolsa → cripto + acciones EEUU.
4. Leer las reglas del canal: `LEEME.md`, `ESTILO_ANALISTA.md`, `FILTRO_NOTICIAS.md`, `FLUJO_DE_TRABAJO.md`, `PLAYBOOK_COMPETENCIA.md` (solo las que necesite el hueco).
5. **Nunca tocar** las carpetas `plantilla-historias` ni `plantilla_alpha_markets` (no borrarlas ni vaciarlas). Trabajar en carpetas nuevas y borrar solo los temporales propios.

## 1. Mapa de huecos — LUNES a VIERNES
| Hora (Madrid) | Qué hacer | Se publica a |
|---|---|---|
| 06:00 | Vídeo A (el más importante de la noche/mañana temprana) · **mañana 1** | 09:00 |
| 09:00 | Historia 1 (noticia fresca) **y después** Vídeo B · **mañana 2** | historia 09:30 · vídeo 12:00 |
| 10:00 | Historia 2 | 10:30 |
| 11:00 | Historia 3 (una de las dos de la mañana es la **gráfica BTC 15 MIN**, al azar) | 11:30 |
| 12:00 | Historia 4 | 12:30 |
| 13:00 | Historia 5 | 13:30 |
| 14:00 | Vídeo C (noticia de la apertura de Wall Street / mañana) · **tarde 1** | 15:30 |
| 15:00 | Historia 6 | 16:00 |
| 16:00 | Historia 7 **y después** Vídeo D · **tarde 2** | historia 17:00 · vídeo 18:30 |
| 17:00 | Historia 8 (una de las de la tarde es la **gráfica BTC 15 MIN**, al azar) | 18:00 |
| 18:00 | Historia 9 | 19:00 |
| 19:00 | Historia 10 **y después** Vídeo E (**NUEVO v29**: «qué pasa mañana»: evento/calendario con hora, o la noticia fuerte de la tarde) · **tarde 3** | historia 20:00 · vídeo 21:00 |
| 21:00 | Historias de precios: leer precios ~21:20 y publicar **"Cripto hoy" a las 21:30** y **"Wall Street hoy" a las 21:31** | 21:30 / 21:31 |

Notas L-V:
- Si en un hueco de historia la mejor noticia es de última hora y crítica (hackeo grande, ETF, caída/subida >5 %, decisión de la SEC/Fed, quiebra, etc.), **priorizarla**: publicarla a +5 min en vez de la hora prevista, y la noticia que iba a tocar pasa al hueco siguiente si sigue vigente.
- Las historias del hueco 09:00…13:00 (mañana) y 15:00…19:00 (tarde): la tarde busca noticias que hayan pasado por la mañana o en la apertura de Wall Street, y **jamás repite** una noticia ya publicada (consultar el registro del día).
- Los vídeos A, B, C, D y E duran **máximo 40 s**, con las reglas y el **estilo dinámico** de la plantilla (`montar.py … dinamico`, `entrega.py`, `qa_video.py`): ilustrar con imagen/animación TODO lo que se nombra, nunca >3 s con la pantalla quieta, gráfica/ruleta si hay BTC/ETH/bolsa, `crash` si es una caída. Cada vídeo sale de una de las noticias ya vistas ese día (las más importantes).
- **L-V: 5 vídeos nuevos (A-E) y ninguno de la cola atemporal** (ya se llega al tope de 5). Cada vídeo es de una noticia/tema distinto; el E mira hacia mañana (calendario, evento con hora) y no repite el tema de A-D. Si a las 19:00 no hay candidata que supere el filtro y el §5b, no se gastan créditos: se hace solo la historia y se anota el motivo.
- Reparto de publicación (nunca coincide con una historia, mínimo 30 min): vídeos 09:00 · 12:00 · 15:30 · 18:30 · 21:00; historias 09:30 · 10:30 · 11:30 · 12:30 · 13:30 · 16:00 · 17:00 · 18:00 · 19:00 · 20:00 · 21:30 · 21:31.
- **Candidatas del día:** el hueco de las 06:00 apunta en el registro (`candidatas`) 6-8 noticias puntuadas con el filtro (≥70 vídeo), con sus fuentes; cada hueco de vídeo toma la mejor no usada y la refresca con una búsqueda nueva antes de escribir el guion. 5 temas distintos al día, mezcla cripto/bolsa según el modo del día.

## 2. Mapa de huecos — SÁBADO y DOMINGO
| Hora (Madrid) | Qué hacer | Se publica a |
|---|---|---|
| 07:00 | **Vídeo W1** (noticia cripto más importante de la noche) · mañana 1 | 09:00 |
| 09:00 | Historia 1 | 10:00 |
| 11:00 | **Vídeo W2** (la noticia cripto más importante de la mañana) · mañana 2 | 12:00 |
| 13:00 | Historia 2 | 14:00 |
| 15:00 | **Vídeo W3** (noticia/tema de la tarde o «qué pasa el lunes») · tarde 3 | 18:30 |
| 17:00 | Historia 3 | 18:00 |
| 21:00 | Leer precios ~21:40 y publicar historia **"Cripto hoy" a las 22:00** | 22:00 |
Además (ya están programados en Metricool, no hay que hacer nada salvo comprobar que han salido): vídeos atemporales de la cola a las 16:00 y 20:00. **Fin de semana v29: 5 vídeos al día = 3 nuevos (W1 09:00, W2 12:00, W3 18:30) + los 2 de la cola (16:00 y 20:00).** Si la cola atemporal se acaba o hay un hueco, se sustituye por un vídeo nuevo con el mismo procedimiento (nunca más de 5 al día).
Fin de semana = modo 100 % cripto. Si hay una noticia crítica, priorizarla igual.
Las horas de ejecución de fin de semana: el reloj se despierta cada hora, pero en fin de semana solo actúa en 07:00, 09:00, 11:00, 13:00, 15:00, 17:00 y 21:00; en el resto termina sin hacer nada.

## 3. Cómo se hace una HISTORIA de noticia (just-in-time) — v27: CADA UNA, UN DISEÑO RADICALMENTE DISTINTO
1. **Buscar la noticia más fresca** (últimos 30-60 min) justo antes: WebSearch (modo `extended` si lo normal sale flojo). Solo dos nichos: **cripto** y **acciones/índices de EEUU**. Relevantes, con atención real, verificadas en 2 fuentes si es posible. Descartar las ya publicadas hoy (registro) y las de más de 12 h (salvo que sigan siendo el tema del día).
2. Escribir el JSON de UNA historia (campos en la cabecera de `historias/estilos/make_story_estilos.py`: `t1`, `t2`, `sub`, `rows` 2-4 filas, `tag`, `fuente` y **`icono`: OBLIGATORIO, 1-2 pegatinas que ilustran la noticia** — `bank` Fed/gobierno, `doc` ley/informe, `lock` bloqueo, `bomb`/`skull`/`siren`/`warning` hackeo-caída, `rocket`/`up` subida, `down` caída, `shield` protección, `magnet`, `clock`, `scales` justicia, `money`, `oil`, `gold`, `bolt`, `eye`, `trophy`, `question`, `fire`, `boom`; y `logo` btc/eth/sol para monedas) y generar la imagen 1080×1920:
   `python3 historias/estilos/make_story_estilos.py datos.json historia.png --hueco K` donde **K = nº de historia del día (1-10)**. **v30 (orden de Antonio 26-11-2026): SOLO 5 DISEÑOS (v34, 04-12-2026: poster eliminado), todos con la identidad de marca (fondo verde oscuro, cabecera logo+fecha, menta; rojo/verde solo para lo que baja/sube)**, en este orden de rotación `ORDEN`: **noticia** (titular + filas de precios + gráfica de barras con oso/toro; modelo «NVIDIA CAE 9%», campos extra `logos`, `grafico`, `nota`) → **alerta** → **velas** (gráfica de velas de 15 min de CUALQUIER activo cripto o de bolsa, modelo «BITCOIN 15 MIN»; datos en `chart`, ver §4) → **gigante** → **tweet**. El hueco K usa `ORDEN[(K-1)%5]`, así que los huecos 6-10 repiten diseño (nunca dos seguidos iguales). Con `--estilo <nombre>` se fuerza uno (p. ej. `alerta` en una noticia crítica). Diseños ELIMINADOS por orden de Antonio: **poster** (icono-pegatina gigante con rayos, p. ej. la balanza «toro sube oso cae» y el ojo «Bitcoin de 2009 se mueve»: parecen infantiles; 04-12-2026), cartel, terminal, periódico, chat, gráfica, stickers, versus, lockscreen, ticket, tv. `velas` y `noticia` valen para cualquier activo; para `velas` el JSON es `{"activo":"NVIDIA","simbolo":"NVDA","chart":"/tmp/chart.json","horas":6,"ref":"15:30","fuente_datos":"Yahoo Finance","pmin":1,"pmax":100000}` (en cripto BTC: `pmin`/`pmax` por defecto). Prohibido el antiguo generador `make_stories.py`.
   Mirar la imagen (Read) antes de publicar: texto sin cortes, sin solapes, cifras correctas.
3. Subir la imagen al repo temporal con **nombre único** (`tmp/AAAA-MM-DD_HHMM_hN.png`, `git pull --rebase` antes del push; si hay conflicto, reintentar), programar en Metricool como STORY de Instagram con la URL `https://raw.githubusercontent.com/4lphamarkets/alpha-markets-media/main/tmp/...` a la hora de publicación; esperar a que Metricool copie el medio a `static.metricool.com`, y después `git rm` del temporal y push.
4. Si la hora de publicación ya ha pasado o faltan <3 min, publicar con la hora actual +3 min.
5. Anotar en `registro/AAAA-MM-DD.json` (añadir sin pisar: leer, fusionar, escribir): hueco, **estilo usado**, titular, fuentes, hora de publicación, id de Metricool.

## 4. Historia "BITCOIN 15 MIN" (una al azar por la mañana y otra por la tarde)
Es el hueco de historia normal, pero con gráfica en lugar de noticia. Elegir al azar (dado en el primer hueco del bloque) cuál de las historias de la mañana (09-13) y de la tarde (15-19) lo es; anotar la elección en el registro para que la ejecución siguiente no la repita.
1. Con el navegador integrado, abrir `https://coinmarketcap.com/` y ejecutar con `javascript_tool` el script de la sección 6 de `plantilla-historias/PROCEDIMIENTO.md` (devuelve `{capturado, pts}` con ~289 puntos de 5 min). Guardarlo como `/tmp/chart.json`.
2. `python3 plantilla-historias/btc15m_story.py /tmp/chart.json /tmp/btc15m.png HH:MM 6 [ref=HH:MM]` — compara el precio de una hora anterior (por defecto, hace 6 h; elegir una `ref` con sentido, p. ej. la hora de apertura de Wall Street 15:30 o las 09:00) con el de ahora.
3. Mirar la imagen y publicarla como una historia más (paso 3 de la sección 3). Si el script imprime `ERROR`, hacer una historia de noticia normal en su lugar.

## 5. Cómo se hace un VÍDEO
Seguir `FLUJO_DE_TRABAJO.md` con `montar.py … dinamico` / `entrega.py` / `qa_video.py` (plantilla v25, **modo dinámico**: leer `ESTILO_DINAMICO.md` antes de escribir el guion de montaje): guion ≤40 s con el estilo del analista, voz ElevenLabs Jaime (`43h7ymOnaaYdWr3dRbsS`, modelo `eleven_v4`).
- ElevenLabs: **una sola generación** por audio (`generations_count` 1), **nunca reintentar** (cada reintento cuesta créditos); ≈600 créditos por audio. Antes de generar comprobar `account_get_usage`: si quedan **<4.000 créditos no generar** (hacer en su lugar una historia más y anotar el motivo); pedir OK solo si el audio costaría >2.000 créditos.
- Subir el vídeo automáticamente (sin pedir permiso) a Metricool como REEL de Instagram + Short de YouTube a la hora de publicación indicada en la tabla.
- **Regla del dueño (v28, 29-11-2026): de CADA vídeo, 7 portadas (v31) radicalmente distintas** (nunca parecidas entre sí: fondo, composición y tipografía distintos). Procedimiento: (1) tras `entrega.py`, añadir a `entrega.json` el bloque `"portada4"` (campos en la cabecera de `scripts/portadas4.py`: `kicker`, `cifra`, `pregunta`, `sub`, `pct`, `antes`/`hoy`, `icono`…) y ejecutar `python scripts/portadas7.py entrega.json` → sustituye `<slug>_portada_1.jpg` y crea `_2` … `_7` en `out/entrega/` (diseños: claro editorial · candado/icono rojo · anillo % · versus antes→ahora; si faltan datos para alguno se sustituye por un diseño del generador). (2) **Mirar las 7 (Read)**: texto sin cortes ni solapes, cifras correctas, fecha del día del vídeo. (3) **Elegir la mejor** (la más clara y llamativa como miniatura) y usarla como `videoThumbnailUrl` al programar en Metricool (IG Reel y YT Short); anotar en el registro cuál se subió. (4) **Enviar las 7 al chat** (`SendUserFile`, además del vídeo y la descripción), esté o no accesible el Escritorio, y dejar las 7 en la carpeta del vídeo del Escritorio, para que Antonio pueda cambiarla sin pedirla. **REGLA (orden de Antonio, 30-11-2026): la portada que se sube NUNCA puede parecerse a la del reel anterior subido** (mirar la portada del último vídeo publicado en el registro y en `out/entrega/`; distinto fondo, composición y tipografía; si el anterior fue «claro editorial», subir ahora candado/icono rojo, anillo % o versus; alternar los diseños). El 30-11 salieron dos reels seguidos con la misma plantilla crema y no debe repetirse. Antonio prefirió (29-11) el diseño **claro editorial**, pero solo úsalo si el reel anterior NO lo usó: (fondo crema, titular en pregunta): usarlo como primera opción salvo que otro encaje mejor.
- Entregar la carpeta del vídeo en el Escritorio: `SendUserFile` + `device_commit_files` a `C:\Users\orden\Desktop\<slug>\` (carpeta por vídeo: vídeo, descripción y las **7 portadas**).
- Vídeos de la cola atemporal: no se generan; ya están programados en Metricool. Si se quiere usar uno entre semana, reprogramarlo con `updateScheduledPost` (necesita el `info` completo original; el `id` cambia, el `uuid` no).
- Dos vídeos del mismo día jamás deben ser de la misma noticia.

## 5b. CONTROL ANTI-ERRORES (v29, obligatorio en cada vídeo e historia de noticia)
Origen: el 30-11-2026 un vídeo decía «hoy cierra Wall Street» y la bolsa abría a las 15:30; hubo que borrarlo y rehacerlo (507 créditos y 40 min). Antes de generar el audio y otra vez antes de programar:
1. **Tabla de hechos.** Escribir en el registro (`hechos`) cada afirmación del guion con su fuente y la fecha/hora de la fuente. Lo que no tenga fuente, se quita.
2. **Actualidad.** Noticia de las últimas 12 h (vídeos: hasta 24 h si sigue siendo el tema del día). Fecha y día de la semana de **cada** evento citado, comprobados contra el calendario real (¿hoy es festivo en EEUU?, ¿qué día cae «el jueves»?). Nunca escribir «cierra/abre/hoy/mañana/viernes» sin verificar día y hora de Madrid: **Wall Street abre 15:30 y cierra 22:00 hora de Madrid** (en festivo, no abre). Los cierres de índices y de MSCI/S&P ocurren al terminar la sesión, no antes.
3. **Contrastada.** **Mínimo 2 fuentes independientes y fiables** (Reuters, Bloomberg, CNBC, CoinDesk, Cointelegraph, The Block, comunicados oficiales: SEC, Fed, MSCI, bolsas, empresas). Agregadores, resúmenes automáticos o blogs (KuCoin news, substacks, «live briefs») solo valen como pista, nunca como única fuente. Si dos fuentes discrepan en una cifra, se usa la oficial o se omite la cifra.
4. **Cifras.** Cada cifra se rastrea a su fuente y se recalcula (porcentajes, sumas). Precios y % de índices: leídos del navegador integrado en el momento. Una cifra sin fecha de corte se escribe con ella («a 20 de noviembre»).
5. **Lo no confirmado se dice como no confirmado.** Audiencias sin fecha firme, rumores y «según fuentes» se redactan en condicional o se descartan; nunca como hecho. Sin consejos de inversión ni promesas.
6. **Revisión del guion final** frase a frase contra la tabla de hechos, y del **audio transcrito** (`transcribir.py`) contra el guion (nombres y cifras). Si el audio dice algo distinto de lo verificado y es grave, avisar en el registro; no regenerar salvo error de hecho (cada audio gasta créditos).
7. **Revisión visual** (hoja de contacto y fotogramas finales): cifras y medidores terminan en el valor correcto, sin solapes con subtítulos, textos de sellos/portadas sin las palabras «cierre/abre» incorrectas, portadas con la fecha del día y sin etiquetas heredadas de otra plantilla.
8. **Descripción y portadas** con las mismas reglas (sin «tras el cierre» si no es cierto, aviso «esto no es consejo financiero» al final).
9. **Si no hay noticia que cumpla 2 y 3, no se hace el vídeo**: se hace una historia más o se pasa al siguiente hueco. Mejor 4 vídeos buenos que 5 con un error.
10. **Si se detecta un error ya publicado**: corregir de inmediato, avisar a Antonio (notificación push) y anotarlo en el registro. Las publicaciones ya salidas no se pueden editar con las herramientas: se rehace la pieza y se avisa para que se borre la antigua.

## 5 bis. SEGUIMIENTO DE LA SEMANA CLAVE (orden de Antonio, 30-11-2026)
A Antonio le gustó mucho el vídeo «¿Aguantará bitcoin los 60.000$? 4 citas de la semana» (30-11). **Cada día, sacar en vídeo la noticia de la cita que toca ese día** (uno de los vídeos A-D del día, o el más adecuado; buscar la noticia fresca y verificar antes de guionizar; nunca repetir noticia ni dar consejo de inversión):
- **Mar 1-dic:** ISM manufacturero EEUU + Jensen Huang ante las comisiones de la Cámara (a puerta cerrada) por los chips de Nvidia a China.
- **Mié 2-dic:** Malasia lanza su primer ETF spot de bitcoin.
- **Jue 3-dic:** audiencia pública en el Senado con Nvidia y Lutnick (fecha por confirmar; si no se celebra, usar la noticia real que haya).
- **Vie 4-dic:** informe de empleo de EEUU (payrolls).
Si una cita se cae o se aplaza, decirlo con claridad en el vídeo o elegir otra noticia importante del día y anotarlo en el registro. **Repetir la fórmula cada semana** (vídeo «semana clave» el lunes y, de martes a viernes, un vídeo por cada cita) mientras Antonio no diga lo contrario.

## 6. Historias de precios (cierre del día)
Generador: `plantilla-historias/build_story.py` (ver `plantilla-historias/PROCEDIMIENTO.md`).
- **Cripto hoy:** BTC, ETH, HYPE, SOL, BNB, LIT (Lighter) + Fear & Greed abajo del todo. Datos de coinmarketcap.com (navegador integrado).
- **Wall Street hoy:** S&P 500, Nasdaq, Anthropic (ANT), SpaceX (SPCX), Amazon, Google (GOOGL), Apple, Nvidia, Microsoft (MSFT). Datos de investing.com (navegador integrado). Sin Fear & Greed.
- L-V a las 21:00 se leen precios ~21:20 y se publican **Cripto hoy a las 21:30** y **Wall Street hoy a las 21:31** (seguidas). Wall Street solo si hay bolsa ese día.
- Sáb/Dom: solo **Cripto hoy a las 22:00**.
- Si los datos tienen >45 min o no cuadran, `build_story.py` falla: reintentar la lectura una vez; si sigue mal, no publicar ese precio y anotarlo.
- Festivos NYSE 2026 (cierre total): 26-11 (Thanksgiving), 25-12 (Navidad). Media sesión: 27-11 (cierra 19:00 Madrid) y 24-12 (cierra 19:00 Madrid). 2027: 1-1, 18-1, 15-2, 26-3 (Viernes Santo), 31-5, 18-6 (Juneteenth observado), 5-7 (Día de la Independencia observado), 6-9, 25-11, 24-12 (Navidad observada). En fecha dudosa, consultar `https://www.nyse.com/trade/hours-calendars` con WebSearch.
- Regla del dueño: **festivo en EEUU = 100 % cripto**; cuando la bolsa vuelve a abrir, se vuelve a cripto + acciones.

## 7. Concurrencia y seguridad
- Varias ejecuciones pueden coincidir (p. ej. 09:00 termina vídeo cuando llega 10:00): nombres de archivo únicos con fecha y hora, `git pull --rebase` antes de cada push, el registro se fusiona (nunca se sobrescribe a ciegas), y antes de empezar un hueco se comprueba en el registro que no está hecho.
- Si una ejecución empieza con >20 min de retraso sobre su hora, publica con la hora actual +3 min y lo anota.
- Si Metricool rechaza una publicación por cupo o error, anotarlo en el registro y avisar en el resumen final del día (21:xx).
- Nunca publicar noticias sin fecha clara, rumores sin verificar, consejos de inversión ni promesas de rentabilidad. Tono informativo; estilo según `ESTILO_ANALISTA.md`.
- No pedir permiso para publicar. Sí detenerse y anotar si se pide algo irreversible fuera de este flujo (compras, pagos, cambios de cuenta).

## 8. Registro diario (`registro/AAAA-MM-DD.json`)
Estructura mínima: `{"fecha": "...", "modo": "cripto+bolsa|cripto", "huecos": {"06:00": {"estado": "ok|error|omitido", "detalle": "..."}}, "noticias": [{"titular": "...", "hora_pub": "...", "tipo": "historia|video|btc15m"}], "btc15m": {"manana": "11:00", "tarde": "17:00"}}`. Hacer `git pull --rebase` antes y push después.

## 9. Resumen final
A las 21:00 L-V (tras publicar los precios) dejar al dueño un resumen de 5 líneas en el chat: qué salió bien, qué falló, créditos ElevenLabs restantes (objetivo: llegar al 19-dic con <10.000 sobrantes) y cola Metricool de mañana.

> **v32b (1-12-2026):** cola atemporal ampliada a **40 vídeos** en `Escritorio\PENDIENTES DE SUBIR\atemporal_NN_*` (01-10 cripto básicos, 11-20 cripto, 21-40 bolsa EEUU y mercados). Cada carpeta: vídeo, descripción, 7 portadas y `_portada_SUBIR.jpg`. Datos en `scripts/atemporales_data*.py`; se regeneran con `gen_atemporal.py N`. Usar uno cuando un hueco de vídeo no tenga noticia contrastada por ≥2 fuentes; al PUBLICARse en Metricool, borrar su carpeta. Evitar los que solapen con vídeos propios de Antonio ya presentes en la carpeta.

> **v33 (2-12-2026, orden de Antonio): NUEVOS TIPOS DE PORTADA.** Los diseños `veredicto` (tarjetas con rayos), `versus` (antes→ahora verde/rojo) y `candado` (icono rojo) quedan **RETIRADOS**; los sustituyen `noticia` (ÚLTIMA HORA tipo TV: bandera/foto/icono + titular gigante + cinta amarilla), `pase` (pase negro «ANTES» con sello rojo + «AHORA» enorme sobre papel crema) y `gigante` (cifra enorme con degradado + 2 recuadros de datos). Los 7 de cada vídeo salen de: noticia · pase · gigante · claro · barras · movil · ticket (anillo si hay `pct`). Código en `scripts/portadas_tipos.py`, ejemplo con todos los campos en `scripts/ejemplo_portada_tipos.json` (bloques opcionales `noticia`, `pase`, `gigante` dentro de `portada4`; si faltan se derivan de kicker/pregunta/antes/hoy/cifra). **Regla de contenido: toda portada debe decir algo concreto de la noticia (dato, contraste, hecho), nunca etiquetas vacías.** Si el vídeo trata de una persona y hay foto en `img/personas/<nombre>.jpg|png` (campo `persona`), `noticia` la usa; fotos de agencia NO se suben al repo (público).


> **REGLA DE PORTADAS (04-12-2026, Antonio):** portadas SERIAS y VISUALES para adultos; nada simple ni infantil (sin pegatinas de dibujos tipo balanza, ojo, cohete, moneda). Usar logo real, foto real del CEO/protagonista o gráfica real.
