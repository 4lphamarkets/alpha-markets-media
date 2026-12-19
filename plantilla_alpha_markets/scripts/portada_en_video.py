#!/usr/bin/env python3
"""v40 (19-12-2026): mete la PORTADA elegida como primeros fotogramas del vídeo.
Buffer no acepta imagen de portada aparte: Instagram usa el fotograma 0 (o thumbnailOffset) y YouTube
Shorts también toma un fotograma del propio vídeo. Así la portada sale SIEMPRE.
Uso: python scripts/portada_en_video.py video_final.mp4 portada.jpg salida.mp4 [segundos=0.15]
"""
import subprocess, sys
v, jpg, out = sys.argv[1:4]
dur = float(sys.argv[4]) if len(sys.argv) > 4 else 0.15
fps = 30
vf = ("[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=%d,format=yuv420p[c];"
      "[0:v]scale=1080:1920,setsar=1,fps=%d,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0[v];"
      "[0:a]adelay=%d|%d[a]") % (fps, fps, int(dur*1000), int(dur*1000))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',v,'-loop','1','-t',str(dur),'-framerate',str(fps),'-i',jpg,
  '-filter_complex',vf,'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-crf','14','-c:a','aac','-b:a','192k',
  '-movflags','+faststart',out],check=True)
print('OK', out, '(portada en los primeros', dur, 's; thumbnailOffset=0)')
