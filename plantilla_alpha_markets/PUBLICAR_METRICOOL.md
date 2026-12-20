# PUBLICAR CON METRICOOL (v41, 20-12-2026) — SUSTITUYE A PUBLICAR_BUFFER.md

Orden de Antonio (20-12-2026): Buffer se abandona (límite diario de YouTube del plan gratis: 1 Short/día). Se vuelve a **Metricool, plan Starter**. Toda mención a Buffer en los documentos se lee como «Metricool» siguiendo este documento. `PUBLICAR_BUFFER.md` queda como histórico.

## Datos
- Marca: `blogId 8199629` (4lphamarkets). Zona: Europe/Madrid. Redes conectadas: Instagram, YouTube, TikTok (solo se usan Instagram y YouTube).
- Herramientas: `mcp__Metricool_Social_Media_Management__*` (`createScheduledPost`, `getScheduledPosts`, `updateScheduledPost`, `getBrandSettings`). Cargar con ToolSearch si están diferidas.
- Starter: publicación ilimitada (uso razonable). **Ya NO rige el tope de 10 posts programados** (era de Buffer). Se puede programar como antes, pero se mantiene la costumbre de programar solo el hueco actual (hora de publicación ≤ ~3 h).
- `getScheduledPosts` exige `brandId`, `fromDate`, `toDate` (ISO con offset) y `timezone`.

## Procedimiento (vídeo = 1 Reel IG + 1 Short YT + 1 TikTok, UNA sola llamada; v43)
1. Subir el MP4 (y la portada) al repo temporal con nombre único: `tmp/AAAA-MM-DD_HHMM_xxx.mp4`, `git pull --rebase`, push. URL: `https://raw.githubusercontent.com/4lphamarkets/alpha-markets-media/main/tmp/<archivo>` (los vídeos grandes tardan 30-60 s en dar 200).
2. `createScheduledPost` con `blogId: "8199629"`, `date` ISO con offset de Madrid (+01:00 invierno / +02:00 verano), siempre en el futuro (si la hora ya pasó o faltan <3 min, ahora + 3 min) e `info` JSON:
   - `providers: [{"network":"instagram"},{"network":"youtube"},{"network":"tiktok"}]` (TikTok añadido el 20-12-2026, orden de Antonio: TODOS los vídeos también a TikTok)
   - `tiktokData: {"title":<≤90, titular del vídeo>,"privacyOption":"PUBLIC_TO_EVERYONE","disableComment":false,"disableDuet":false,"disableStitch":false,"isAigc":true}` (el vídeo lleva voz sintética y gráficos generados: declarar `isAigc` true). Si TikTok rechaza la portada (`videoThumbnailUrl`), reintentar con `videoCoverMilliseconds: 0`.
   - `text`: descripción + hashtags
   - `media: [<URL del mp4>]`
   - `videoThumbnailUrl`: portada elegida (jpg/png). Si Metricool rechaza con VIDEO_THUMBNAIL_NOT_APPLICABLE, reintentar con `videoCoverMilliseconds: 0` y, si también falla, sin ninguno de los dos (el primer fotograma ya es la portada: usar `scripts/portada_en_video.py`).
   - `publicationDate: {"dateTime":"AAAA-MM-DDTHH:mm:ss","timezone":"Europe/Madrid"}`
   - `autoPublish: true`, `draft: false`
   - `instagramData: {"type":"REEL","showReelOnFeed":true}`
   - `youtubeData: {"title":<≤100>,"type":"short","privacy":"public","category":"NEWS_POLITICS" (o "EDUCATION"),"madeForKids":false,"tags":[...]}`
   - Si una sola llamada con los tres providers diera problemas, hacer llamadas separadas (una por red) para que el fallo de una red no bloquee las otras. Las historias NO van a TikTok ni a YouTube: solo Instagram.
3. Verificar con `getScheduledPosts` (fromDate/toDate del día) que aparecen programados, y anotar el `id` en el registro.
4. `git rm` del temporal y push (la plantilla NO se borra nunca), cuando Metricool haya copiado el medio (comprobar que la entrada tiene el medio en `static.metricool.com`).

## Historia de Instagram (v42: vuelven, 10 al día L-V)
1. Subir el PNG al repo temporal (`tmp/AAAA-MM-DD_HHMM_hN.png`, `git pull --rebase`, push). URL raw como en los vídeos.
2. `createScheduledPost` con `blogId "8199629"`, `date` = hora de publicación de la tabla (siempre futura; si ya pasó, ahora + 3 min), `info`: `providers: [{"network":"instagram"}]`, `text: ""` (sin texto), `media: [<URL del png>]`, `instagramData: {"type":"STORY"}`, `autoPublish: true`, `draft: false`, `publicationDate: {"dateTime":"...","timezone":"Europe/Madrid"}`.
3. Verificar con `getScheduledPosts`; esperar a que Metricool copie el medio a `static.metricool.com` y entonces `git rm` del temporal + push.

## VERIFICACIÓN en CADA ejecución
`getScheduledPosts` de hoy (y de las últimas horas): si hay un post con error, o uno cuya hora pasó hace >15 min y sigue PENDING / no PUBLISHED, → **PushNotification** (id, red, error) y anotarlo en el registro. Si todo va bien, silencio.
- **Primera publicación con Metricool:** el primer hueco de vídeo tras la migración (20-12, W2 de las 11:00). Anotar en el registro «primera publicación Metricool verificada: OK/FALLO» al comprobarla en la ejecución siguiente (12:00). Si falla el Short de YouTube, avisar con notificación.
- Si las herramientas de Metricool no responden o la marca no aparece: no se puede publicar, anotarlo y **UNA** notificación push al día.
