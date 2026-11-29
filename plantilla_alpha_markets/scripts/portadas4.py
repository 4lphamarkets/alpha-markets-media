"""PORTADAS x4 (v28, orden de Antonio 29-11-2026): de CADA vídeo salen 4 portadas radicalmente distintas entre sí.
uso: python scripts/portadas4.py [entrega.json] [carpeta_salida=out/entrega]
Lee de entrega.json el bloque "portada4" y escribe <slug>_portada_1.jpg … _portada_4.jpg (sustituye a las 2 de entrega.py).
Diseños (1080x1920, JPG 95): 1 anillo (cifra de 0-100 %) · 2 versus (antes → ahora) · 3 claro (pregunta editorial) · 4 candado/icono (fondo rojo)
Si falta un dato para un diseño, se sustituye por uno del generador (gigante, alerta, noticia, tweet) hasta tener 4.
"portada4": {
  "fecha":"27 NOV 2026", "kicker":"RIESGO CUÁNTICO", "fuente":"Glassnode",
  "cifra":"7,12M", "cifra_unidad":"BTC EXPUESTOS",          # cifra principal (candado y fallbacks)
  "pregunta":"¿Tu *bitcoin* está a la vista?",               # *palabra* = en rojo (diseño claro)
  "sub":"<b>7,12M BTC</b> tienen la clave pública expuesta, el 35,4% del suministro.",
  "pct":35.4, "pct_texto":"DE TODO EL BITCOIN", "pct_pie":"CLAVE PÚBLICA EXPUESTA",   # opcional (anillo)
  "antes":{"t":"MAYO 2026","v":"6,04M"}, "hoy":{"t":"HOY · BTC EXPUESTOS","v":"7,12M"}, "versus_pie":"MÁS BITCOIN CON LA CLAVE PÚBLICA A LA VISTA",  # opcional (versus)
  "icono":"lock", "pie_icono":"RIESGO CUÁNTICO · GLASSNODE", "frase":"El 35,4% del bitcoin, con la clave pública a la vista",
  "t1":"BITCOIN","t2":"7,12M BTC EXPUESTOS","rows":[{"n":"EXPUESTOS","s":"CLAVE PÚBLICA","p":"7,12M","c":"","cc":"r"}],"dir":"down"   # para los fallbacks del generador
}
Siempre se mira cada portada (Read) antes de entregar. Títulos cortos: es una miniatura."""
import json, math, os, pathlib, re, sys, html
D = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D / 'historias' / 'estilos'))
import make_story_estilos as ms
from playwright.sync_api import sync_playwright
from PIL import Image
datos = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else D / 'entrega.json'
salida = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else D / 'out' / 'entrega'
E = json.load(open(datos, encoding='utf-8-sig')); P = E.get('portada4') or {}
slug = re.sub(r'[^a-z0-9_]+', '_', E['slug'].lower()).strip('_'); salida.mkdir(parents=True, exist_ok=True)
esc = html.escape
F = f"""@font-face{{font-family:Mont;src:url(file://{D}/fonts/montserrat-latin-wght-normal.woff2);font-weight:100 900}}
@font-face{{font-family:Mont;src:url(file://{D}/fonts/montserrat-latin-wght-italic.woff2);font-weight:100 900;font-style:italic}}
@font-face{{font-family:Anton;src:url(file://{D}/fonts/anton-latin-400-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:1080px;height:1920px;overflow:hidden;font-family:Mont}}"""
LOGO = f'file://{D}/img/logo_alpha_wordmark.png'
fecha = esc(P.get('fecha', '')); fuente = esc(P.get('fuente', '')); kicker = esc(P.get('kicker', ''))
def rojo(t): return re.sub(r'\*([^*]+)\*', r'<em>\1</em>', esc(t))

def anillo():
    c = 2 * math.pi * 330; on = c * float(P['pct']) / 100
    return f"""<style>{F}body{{background:radial-gradient(circle at 50% 42%,#0b3b2c,#03140f 70%);color:#fff}}
.l{{position:absolute;left:60px;top:70px;width:420px}}.t{{position:absolute;top:230px;left:0;right:0;text-align:center;font:900 64px Mont;letter-spacing:6px;color:#34F5B0}}
.d{{position:absolute;left:100px;top:420px}}.n{{position:absolute;left:0;right:0;top:715px;text-align:center;font:400 200px Anton}}
.s{{position:absolute;left:0;right:0;top:950px;text-align:center;font:900 40px Mont;color:#ff8a93;letter-spacing:3px}}
.b{{position:absolute;left:70px;right:70px;top:1260px;text-align:center;font:900 92px/1.05 Mont;text-transform:uppercase}}.b em{{color:#34F5B0;font-style:normal}}
.f{{position:absolute;bottom:90px;left:0;right:0;text-align:center;font:italic 500 32px Mont;color:#9bd9c4}}</style>
<img class=l src={LOGO}><div class=t>{kicker}</div>
<svg class=d width=880 height=880 viewBox="0 0 880 880"><circle cx=440 cy=440 r=330 fill=none stroke="#12392d" stroke-width=70 /><circle cx=440 cy=440 r=330 fill=none stroke="#ff4d5a" stroke-width=70 stroke-linecap=round stroke-dasharray="{on} {c}" transform="rotate(-90 440 440)" style="filter:drop-shadow(0 0 28px #ff4d5a)"/></svg>
<div class=n>{esc(str(P['pct']).replace('.', ','))}%</div><div class=s>{esc(P.get('pct_texto', ''))}</div>
<div class=b>{rojo(P.get('pct_pie', ''))}<br>{esc(P.get('cifra', ''))} {esc(P.get('cifra_unidad', ''))}</div><div class=f>Fuente: {fuente} · {fecha}</div>"""

def versus():
    a, h = P['antes'], P['hoy']
    return f"""<style>{F}body{{background:#06110d}}
.a{{position:absolute;inset:0;background:linear-gradient(160deg,#0f6b4b 0 50%,transparent 50%)}}.r{{position:absolute;inset:0;background:linear-gradient(160deg,transparent 50%,#b5121f 50%)}}
.l{{position:absolute;left:60px;top:60px;width:400px}}
.x1{{position:absolute;left:70px;top:330px;font:900 56px Mont;letter-spacing:5px;color:#c9ffe9}}.n1{{position:absolute;left:60px;top:400px;font:400 330px/1 Anton;color:#fff}}
.x2{{position:absolute;right:70px;top:1010px;font:900 56px Mont;letter-spacing:5px;color:#ffd5d8;text-align:right}}.n2{{position:absolute;right:60px;top:1070px;font:400 330px/1 Anton;color:#fff;text-align:right}}
.ar{{position:absolute;left:0;right:0;top:700px;text-align:center;font:900 130px Mont;color:#fff;text-shadow:0 8px 30px #000}}
.q{{position:absolute;left:70px;right:70px;bottom:110px;font:900 62px/1.1 Mont;text-transform:uppercase;color:#fff;text-align:right}}</style>
<div class=a></div><div class=r></div><img class=l src={LOGO}>
<div class=x1>{esc(a['t'])}</div><div class=n1>{esc(a['v'])}</div><div class=ar>⬇</div>
<div class=x2>{esc(h['t'])}</div><div class=n2>{esc(h['v'])}</div><div class=q>{esc(P.get('versus_pie', ''))}</div>"""

def claro():
    pct = float(P.get('pct', 0) or 0)
    barra = (f"<div class=bar><i style='width:{pct}%'></i></div><div class=cap><span>{esc(P.get('pct_etq', 'EXPUESTO'))} {esc(str(P['pct']).replace('.', ','))}%</span><span>100%</span></div>") if pct else ''
    return f"""<style>{F}body{{background:#f4f1ea;color:#0a1a14}}
.top{{position:absolute;left:0;right:0;top:0;height:170px;background:#0a1a14}}.top img{{position:absolute;left:60px;top:40px;width:340px}}.top span{{position:absolute;right:60px;top:60px;color:#34F5B0;font:900 44px Mont;letter-spacing:4px}}
.k{{position:absolute;left:60px;top:260px;font:900 52px Mont;letter-spacing:6px;color:#d71f2d}}
.h{{position:absolute;left:60px;right:60px;top:340px;font:400 185px/.95 Anton;text-transform:uppercase}}.h em{{font-style:normal;color:#d71f2d}}
.sub{{position:absolute;left:60px;right:60px;top:1130px;font:600 58px/1.2 Mont}}.sub b{{background:#34F5B0;padding:0 14px}}
.bar{{position:absolute;left:60px;right:60px;top:1470px;height:70px;background:#dcd8cc;border-radius:35px;overflow:hidden}}.bar i{{display:block;height:100%;background:#d71f2d}}
.cap{{position:absolute;left:60px;right:60px;top:1560px;display:flex;justify-content:space-between;font:800 40px Mont}}
.f{{position:absolute;left:60px;bottom:80px;font:italic 500 32px Mont;color:#555}}</style>
<div class=top><img src={LOGO}><span>{fecha}</span></div><div class=k>● {kicker}</div><div class=h>{rojo(P['pregunta'])}</div>
<div class=sub>{P.get('sub', '')}</div>{barra}<div class=f>Fuente: {fuente}</div>"""

def candado():
    return f"""<style>{F}body{{background:radial-gradient(circle at 50% 38%,#c3182b 0,#5a0912 45%,#0b0204 85%);color:#fff}}
.l{{position:absolute;left:60px;top:60px;width:400px}}.ic{{position:absolute;left:90px;top:230px}}
.m{{position:absolute;left:0;right:0;top:1130px;text-align:center;font:400 150px/1 Anton;letter-spacing:2px;text-transform:uppercase}}.m em{{font-style:normal;color:#ffd23f}}
.s{{position:absolute;left:70px;right:70px;top:1470px;text-align:center;font:800 56px/1.15 Mont;text-transform:uppercase}}
.tag{{position:absolute;left:0;right:0;top:1700px;text-align:center}}.tag span{{background:#fff;color:#a40f1f;font:900 44px Mont;padding:14px 34px;letter-spacing:4px}}</style>
<img class=l src={LOGO}><div class=ic>{ms.icon(P.get('icono', 'warning'), 900, -6)}</div>
<div class=m>{esc(P.get('cifra', ''))} <em>{esc(P.get('cifra_unidad', '').split(' ')[0])}</em><br>{esc(' '.join(P.get('cifra_unidad', '').split(' ')[1:]))}</div>
<div class=s>{esc(P.get('frase', ''))}</div><div class=tag><span>{esc(P.get('pie_icono', kicker))}</span></div>"""

disenos = []
for nombre, fn, req in (('claro', claro, ['pregunta']), ('candado', candado, ['cifra']), ('anillo', anillo, ['pct']), ('versus', versus, ['antes', 'hoy'])):
    if all(P.get(k) for k in req): disenos.append((nombre, fn))
fallback = [e for e in ('gigante', 'alerta', 'noticia', 'tweet')]
paginas = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    tmp = D / 'tmp'; tmp.mkdir(exist_ok=True)
    for nombre, fn in disenos[:4]:
        f = tmp / f'portada4_{nombre}.html'; f.write_text('<meta charset=utf-8>' + fn(), encoding='utf-8')
        pg.goto('file://' + str(f)); pg.wait_for_timeout(700); pg.screenshot(path=str(tmp / f'portada4_{nombre}.png')); paginas.append((nombre, tmp / f'portada4_{nombre}.png'))
    b.close()
base = {k: P[k] for k in ('t1', 't2', 'sub', 'rows', 'dir', 'fecha', 'fuente') if k in P}; base['tag'] = P.get('kicker', ''); base['icono'] = P.get('icono')
json.dump(base, open(tmp / 'portada4_base.json', 'w', encoding='utf-8'), ensure_ascii=False)
for est in fallback:
    if len(paginas) >= 4: break
    if not base.get('t1'): break
    out = tmp / f'portada4_{est}.png'; os.system(f'python3 "{D}/historias/estilos/make_story_estilos.py" "{tmp}/portada4_base.json" "{out}" --estilo {est} >/dev/null')
    if out.exists(): paginas.append((est, out))
for i, (nombre, png) in enumerate(paginas[:4], 1):
    Image.open(png).convert('RGB').save(salida / f'{slug}_portada_{i}.jpg', quality=95, subsampling=0)
    print(f'portada {i} → {nombre}')
if len(paginas) < 4: print('AVISO: menos de 4 portadas; completa "portada4" (ver cabecera del script)')
