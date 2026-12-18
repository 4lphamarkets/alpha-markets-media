#!/bin/bash
cd /home/claude/alpha-markets-media/plantilla_alpha_markets
ORDER="61 63 41 67 68 42 69 70 43 76 77 44 78 79 46 81 82 47 84 90 48 58 59 50 65 64 51 66 62 52 60 57 53 83 75 54 71 89 91 80 88 92 95 96 93 97 98 94 99 100"
for N in $ORDER; do
  SLUG=$(python3 - <<P
import sys,glob,importlib
sys.path.insert(0,'scripts')
import atemporales_data as A
for f in sorted(glob.glob('scripts/atemporales_data_*.py')):
    A.V.update(importlib.import_module(f.split('/')[-1][:-3]).V)
print(A.V[$N]['slug'])
P
)
  [ -f /tmp/entregas/$SLUG/DONE ] && continue
  echo "$(date +%T) START $N $SLUG" >> /tmp/h/queue.log
  python3 scripts/gen_atemporal.py $N >> /tmp/h/queue.log 2>&1 || { echo "FAIL gen $N" >> /tmp/h/queue.log; continue; }
  python3 scripts/montar.py video dinamico tmp/guion_dinamico.json >> /tmp/h/q_$N.log 2>&1 || { echo "FAIL render $N" >> /tmp/h/queue.log; continue; }
  O=/tmp/entregas/$SLUG; mkdir -p $O
  cp out/video_final.mp4 $O/$SLUG.mp4
  python3 - <<P
import json
d=json.load(open('tmp/entrega_atemp.json')); open('$O/_descripcion.txt','w').write(d['titulo_seo']+"\n\n"+d['descripcion']+"\n\n"+" ".join(d['hashtags'] if isinstance(d['hashtags'],list) else [d['hashtags']]))
import sys,glob,importlib
sys.path.insert(0,'scripts')
import atemporales_data as A
for f in sorted(glob.glob('scripts/atemporales_data_*.py')):
    A.V.update(importlib.import_module(f.split('/')[-1][:-3]).V)
json.dump(A.V[$N]['v35'],open('/tmp/h/v35_$N.json','w'),ensure_ascii=False)
P
  python3 portadas/estilo_v35/portadas_v35.py /tmp/h/v35_$N.json $O >> /tmp/h/q_$N.log 2>&1 || echo "FAIL portadas $N" >> /tmp/h/queue.log
  cp $O/${SLUG}_portada_1.jpg $O/_portada_SUBIR.jpg 2>/dev/null
  touch $O/DONE
  echo "$(date +%T) DONE $N" >> /tmp/h/queue.log
done
echo ALLDONE >> /tmp/h/queue.log
