"""uso: python scripts/gen_atemporal.py N   -> escribe tmp/voz.mp3, tmp/guion_dinamico.json (y tmp/entrega_atemp.json) del vídeo atemporal N (ver atemporales_data.py)."""
import json, os, re, subprocess, sys, shutil
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atemporales_data as A, glob, importlib
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'atemporales_data_*.py'))):
    A.V.update(importlib.import_module(os.path.basename(_f)[:-3]).V)
n = int(sys.argv[1]); v = A.V[n]
aud = f'/tmp/h/aud/{v["audio"]}.mp3'; tj = json.load(open(f'/tmp/h/aud/t{n}.json'))
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', aud], capture_output=True, text=True).stdout)
outro = "Sígueme para no perderte nada de los *mercados financieros*, esto es... *4LPHA MARKETS*"
fr = v['frases'] + [outro]
plain = lambda t: re.sub(r'[*#^]', '', t)
w = [len(plain(t)) + 8 for t in fr]; tot = sum(w)
pauses = [(tj[i]['b'] + tj[i + 1]['a']) / 2 for i in range(len(tj) - 1)]
b = [0.05]; acc = 0
for i in range(len(fr) - 1):
    acc += w[i]; t = acc / tot * dur
    cand = [p for p in pauses if abs(p - t) < 1.0 and p > b[-1] + 0.8]
    b.append(min(cand, key=lambda p: abs(p - t)) if cand else t)
b.append(dur)
segs = [[round(b[i] + (0.02 if i else 0), 2), round(b[i + 1] - 0.08, 2), fr[i]] for i in range(len(fr))]
scenes = []
for k, e in enumerate(v['escenas']):
    i0, i1 = e['s'][0], e['s'][-1]
    a = round(segs[i0][0] if k else 0.0, 2); end = segs[i1][1]
    fx = list(e['fx'])
    if end - a > 4.8: fx.append({"at": round((end - a) / 2, 1), "type": "flash", "color": "#34F5B0"})
    scenes.append({"id": f"s{k+1}", "a": a, "tag": e['tag'], "mood": e['mood'], "comps": e['comps'], "fx": fx, "segs": [segs[i] for i in e['s']]})
scenes.append({"id": f"s{len(scenes)+1}", "a": segs[-1][0], "tag": "4LPHA MARKETS", "tagTone": "g", "comps": [A.co('btc', 320, None, 340, 0.1, 'float'), {"type": "follow", "y": 760, "at": 0.6, "tapAt": 3.4}, {"type": "disc", "y": 990, "at": 1.2}, A.ic('bolt', 200, 850, 420, 3.6)], "fx": [{"at": 3.0, "type": "flash", "color": "#34F5B0"}], "segs": [segs[-1]]})
os.makedirs(f'{D}/tmp', exist_ok=True)
shutil.copy(aud, f'{D}/tmp/voz.mp3')
json.dump({"audio": "tmp/voz.mp3", "tag": v['escenas'][0]['tag'], "scenes": scenes}, open(f'{D}/tmp/guion_dinamico.json', 'w'), ensure_ascii=False, indent=1)
fecha = "ALPHA MARKETS"
P = dict(v['p']); P['fecha'] = fecha; P['fuente'] = P.get('fuente', 'Datos públicos'); P['t1'] = P['kicker']; P['t2'] = P['cifra'] + ' ' + P['cifra_unidad']; P['rows'] = [{"n": P['kicker'], "s": "", "p": P['cifra'], "c": "", "cc": "r"}]; P['dir'] = 'down'
E = dict(slug=v['slug'], titulo_seo=v['titulo'], descripcion=v['desc'] + "\n\n👉 Sígueme en @4lphamarkets para no perderte nada de los mercados financieros.\n\n⚠️ Esto no es consejo financiero.", hashtags=v['tags'], palabras_clave=[v['titulo']],
         portada={"t1": P['kicker'], "t2": P['cifra'], "tag": P['kicker'], "sub": P['sub'], "rows": P['rows'], "dir": "down", "iconos": [P['icono']], "estilos": ["gigante", "poster"]}, portada4=P)
json.dump(E, open(f'{D}/tmp/entrega_atemp.json', 'w'), ensure_ascii=False, indent=1)
print('ok', n, v['slug'], round(dur, 1), 's', len(scenes), 'escenas')
