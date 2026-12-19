# PUBLICAR CON BUFFER (v37, 19-12-2026) — sustituye a Metricool

Metricool se da de baja el 19-12-2026 (orden de Antonio). **Toda mención a Metricool en `RUTINA_DIARIA.md`, `FLUJO_DE_TRABAJO.md`, `REFERENCIA_TECNICA.md` y `plantilla-historias/PROCEDIMIENTO.md` se lee como «Buffer» siguiendo este documento** (`blogId 8199629`, `createScheduledPost`, `getScheduledPosts`, `updateScheduledPost` y `static.metricool.com` ya no existen).

## Datos
- Organización Buffer: `6b21692aeb95e80e647f399d` («My organization», plan gratuito). Zona del usuario: Europe/Madrid.
- Canales: Instagram @4lphamarkets y YouTube. Conectados el 19-12-2026: **Instagram `6b268955b77058c04023f0d1`** (business) y **YouTube `6b26899ab77058c04023f379`**. Si hace falta confirmarlos: `list_channels`. Si `list_channels` devuelve `[]`, no se puede publicar: anotarlo en el registro y avisar con notificación (una sola vez al día).
- Límites del plan gratis: 3 canales, **10 posts programados a la vez**, 100 ideas. Por eso: **programar solo lo inmediato** (hueco actual, hora de publicación ≤ ~3 h) y comprobar antes con `list_posts` (status `scheduled`) que no se llega a 10. Ya no hay «cola» programada con días de antelación.
- Herramientas MCP: `mcp__Buffer__*` (cargar con ToolSearch si están diferidas).

## Procedimiento común (historia o vídeo)
1. Subir el archivo (PNG/MP4) al repo temporal con nombre único (`tmp/AAAA-MM-DD_HHMM_xxx.ext`, `git pull --rebase`, push). URL: `https://raw.githubusercontent.com/4lphamarkets/alpha-markets-media/main/tmp/<archivo>` (los vídeos grandes tardan 30-60 s en dar 200).
2. `upload_asset` con `organizationId` y `url` (+ `name` con extensión). Si `status` = `processing`, esperar y comprobar con `list_assets` hasta `ready`. (Alternativa si la URL no sirve: `upload_asset` con `file` y PUT desde el shell; si el proxy lo bloquea, usar la URL del repo.)
3. `create_post` con `channelId`, `schedulingType: "automatic"`, `mode: "customScheduled"`, `dueAt` ISO con offset de Madrid (+01:00 invierno / +02:00 verano), **siempre en el futuro**; si la hora ya pasó o faltan <3 min, `dueAt` = ahora + 3 min.
4. Comprobar con `list_posts` (status `scheduled`) y después `git rm` del temporal + push (la plantilla NO se borra nunca).
5. Tras la hora, verificar `status: sent`; si es `error`, anotarlo en el registro. En el registro guardar el `id` de Buffer (antes «id de Metricool»).

## Formatos
- **Historia de Instagram:** `assets: [{image:{id}}]`, `metadata.instagram: {type:"story", shouldShareToFeed:false}`, sin texto.
- **Reel de Instagram:** `assets: [{video:{id}}]`, `text` = descripción + hashtags, `metadata.instagram: {type:"reel", shouldShareToFeed:true}`. Portada: `video.metadata.thumbnailOffset` (ms) elige un fotograma; Buffer no acepta imagen de portada aparte, así que **el primer fotograma del vídeo debe ser ya la portada: usar SIEMPRE `scripts/portada_en_video.py` (v40) y `thumbnailOffset: 0`**.
- **Short de YouTube:** otro `create_post` al canal YouTube con el mismo vídeo (subir el asset una vez, reutilizar el `id`), `metadata.youtube: {type:"short", title:<título ≤100>, categoryId:"27", privacy:"public", madeForKids:false}`, `text` = descripción (+ `#Shorts`).
- **Recordatorios manuales** (p. ej. subir un vídeo largo a YouTube Studio): ya no se programan como borrador; avisar con notificación push en su momento.

## Vídeos de PENDIENTES DE SUBIR (atemporales)
Siguen siendo la cola de reserva en el Escritorio, pero **ya no están programados**: para subir uno, `device_stage_files` del `.mp4` (+ `_descripcion.txt`), copiarlo al repo temporal y seguir el procedimiento de Reel + Short. Título y descripción están en `_descripcion.txt`. Borrar su carpeta del Escritorio cuando `list_posts` muestre `sent` (mantenimiento de las 21:00).

## Pendiente de migración (19-12-2026)
- HECHO 19-12: el vídeo de Satoshi Nakamoto (Reel + Short, 20:00) ya está programado en Buffer (ids 6b2689baf5ecdd771cc7f034 IG, 6b2689bb9083c9d1d6ac8f30 YT). Buffer descarga el vídeo desde cualquier URL pública con `upload_asset url`.
- Análisis semanal (`RETENCION_Y_GANCHO.md` §7): sin Metricool se mide con `get_aggregated_post_metrics` de Buffer o a mano.

## REGLA DE TOPE (19-12-2026, orden de Antonio): NUNCA MÁS DE 10 CONTENIDOS PROGRAMADOS
Antes de CADA `create_post`: `list_posts` (organizationId, status `scheduled`, `draft` y `needs_approval`, first 50) y contar. Un vídeo necesita 2 huecos libres (Reel + Short). Si `pendientes + nuevos > 10`: NO programar; esperar o borrar nada ajeno; anotar en el registro y reintentar en el siguiente hueco (nunca borrar posts programados sin orden). Programar siempre con hora de publicación ≤ ~3 h. Si Buffer devuelve error de límite, anotarlo y avisar en el resumen. Si ya hay posts viejos de otros días acumulados, avisar con notificación.

## VERIFICACIÓN DE PUBLICACIÓN (19-12-2026, orden de Antonio)
Estrenamos Buffer: hay que comprobar que lo programado SALE de verdad.
1. Justo tras cada `create_post`: `list_posts` y confirmar `status: scheduled`, sin `error`, con el asset ready. Si falla, **PushNotification inmediata** (qué falló, canal, mensaje de error).
2. **En CADA ejecución, aunque la hora no tenga hueco de vídeo** (comprobación de 1 minuto, antes de terminar): `list_posts` con status `error` y con status `sent` recientes. Cualquier post con `status: error`, o un post programado cuya hora ya pasó hace >15 min y no está `sent`, → **PushNotification** con el id, el canal y el error, y anotarlo en el registro. Si todo está bien, silencio (sin notificación).
3. La primera publicación con Buffer (vídeo W3 del 19-12, publica a las 18:30) se confirma en la ejecución de las 19:00: anotar en el registro «primera publicación Buffer verificada: OK/FALLO».
