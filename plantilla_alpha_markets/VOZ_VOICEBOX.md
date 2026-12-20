# VOZ DE RESERVA: VOICEBOX (v44, 20-12-2026, orden de Antonio)

Cuando se acaben los créditos de ElevenLabs, los audios de los vídeos se generan con **Voicebox**, aplicación de escritorio en el PC de Antonio (modelo local Qwen3-TTS 1.78, español), con la voz **«Hugo efusivo»**. Antonio la deja abierta en el PC.

## Cuándo usar cada una
1. Antes de cada audio: `account_get_usage` de ElevenLabs. Créditos restantes = `character_limit` − `character_count`.
2. **Si quedan ≥ 700 créditos → ElevenLabs** como siempre (≈540-600 por audio, una sola generación, sin reintentos). El límite de 4.000 de la v29 queda ANULADO: se gastan hasta el final.
3. **Si quedan < 700, o ElevenLabs falla / dice sin créditos → Voicebox** (este documento). Anotar en el registro `"voz": "voicebox"`. El 20-12 quedaban unos 8.100 créditos (≈ 15 audios; se acaban hacia el lunes 21-12). Renovación prevista ~19-01-2027 (o antes si Antonio compra créditos).
4. No gastar créditos de ElevenLabs en reintentos: si el audio de Voicebox sale mal, se regenera en Voicebox (es gratis).

## Cómo generar el audio en Voicebox (computer use, app en segundo plano)
Herramientas `mcp__remote-devices__computer_*` (cárgalas con ToolSearch «computer»; skill `anthropic-skills:computer-use`). Orden:
1. `computer_resolve_access` con `["Voicebox"]` y `computer_request_access` con la entrada devuelta (app `c:\program files\voicebox\voicebox.exe`). Usar siempre las herramientas `computer_app_*` (segundo plano, no quitan la pantalla a Antonio).
2. `computer_app_screenshot` de Voicebox. Si no está abierta: `computer_open_application` «Voicebox». Si no se puede abrir o no responde → PushNotification a Antonio (una vez) y hacer en su lugar una historia (nunca publicar un vídeo sin audio).
3. Pantalla «Generar» (icono altavoz, arriba a la izquierda). En la rejilla de voces, seleccionar la tarjeta **«Hugo efusivo»** (idioma `es`; debe quedar con borde dorado). El cuadro de abajo debe decir «Genera voz con Hugo efusivo…». Idioma: **Spanish**; modelo **Qwen3-TTS 1.78**; efectos: «Sin efectos».
4. Escribir el guion completo (≤ ~600 caracteres, mismo texto que se habría mandado a ElevenLabs, **sin** la etiqueta «[en tono juguetón]», que Voicebox leería en voz alta) en el cuadro y pulsar el botón dorado de generar (varita, abajo a la derecha). Tarda ≈ 30-50 s; el resultado aparece arriba en la lista de la derecha («Hugo efusivo · es · Qwen 1.78 · duración»). Esperar con capturas hasta que aparezca la nueva entrada con su duración (≈ 30-35 s para el vídeo); no volver a pulsar mientras genera.
5. Exportar: en esa entrada, menú «…» (o icono de descarga) → guardar/exportar el audio en una carpeta del Escritorio de Antonio (p. ej. `C:\Users\orden\Desktop\voicebox_audios\AAAA-MM-DD_HHMM.wav`). Anotar el nombre de archivo que aparezca en el diálogo de guardado.
6. Traerlo al área de trabajo: `mcp__remote-devices__device_stage_files` con esa ruta → queda en `/mnt/user-data/uploads/...`; copiarlo a `tmp/voz.wav` (o convertir a `tmp/voz.mp3` con ffmpeg) y seguir el flujo normal: `python scripts/transcribir.py tmp/voz.mp3` (Whisper local, no depende de ElevenLabs) → guion de montaje → `montar.py … dinamico` → `entrega.py` → `qa_video.py`.
7. Comprobar con `ffprobe` que la duración es ≈ 28-38 s y escuchar/transcribir para asegurar que la pronunciación de cifras y siglas es correcta (Voicebox puede leer mal «PCE», «ETF», «BTC»: escribirlas como se pronuncian, p. ej. «pe-ce-e»). Si hay un fallo, regenerar en Voicebox con el texto corregido.

## Notas
- **La ventana de Voicebox NO puede estar minimizada** (Windows no la dibuja y no se puede ver ni escribir en ella; `computer_open_application` no la restaura). Puede estar detrás de otras ventanas. Si `computer_app_screenshot` dice «minimized»: notificar a Antonio («restaura Voicebox, no la minimices») y hacer historia en vez de vídeo. El 20-12 se minimizó sola durante la prueba.
- Este procedimiento se documentó el 20-12-2026 mirando la interfaz; **la exportación (paso 5) aún no se ha probado**: la primera vez, anotar aquí la ruta real y los pasos exactos que funcionaron.
- Si la voz sale con una velocidad o tono muy distintos de ElevenLabs, ajustar el guion (frases más cortas), no el estilo del vídeo.
