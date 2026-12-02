"""PORTADAS x7 (v31, orden de Antonio 1-12-2026): de CADA vídeo salen 7 portadas radicalmente distintas entre sí (v28 eran 4).
Diseños nuevos v31 (de los 4 ejemplos de Antonio): veredicto (tarjetas+rayos, bloque "veredicto":{pre1,pre2,centro,nota,lat:[a,b]}), barras (¿RÉCORD?, "barras":{tit,sub,items:[{n,s,v,extra,claro}],nota}), movil (notificaciones, "movil":{dia,hora,notifs:[{app,t,s,rojo}],cierre1,cierre2}), ticket (recibo, "ticket":{tit_rojo,recibo,filas:[[a,b]],gran,unidad,gran_sub,sello,banda}). Se generan 7 de los 8 diseños con datos; añadir los 4 bloques nuevos a "portada4" para tener variedad máxima.
uso: python scripts/portadas4.py [entrega.json] [carpeta_salida=out/entrega]
Lee de entrega.json el bloque "portada4" y escribe <slug>_portada_1.jpg … _portada_4.jpg (sustituye a las 2 de entrega.py).
Diseños v33: noticia, pase, gigante (ver portadas_tipos.py) + claro, barras, movil, ticket, anillo. (Retirados: candado, versus, veredicto.) Histórico: 1 anillo (cifra de 0-100 %) · 2 versus (antes → ahora) · 3 claro (pregunta editorial) · 4 candado/icono (fondo rojo)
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
sys.path.insert(0, str(D / 'historias' / 'estilos')); sys.path.insert(0, str(D / 'scripts'))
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
    fa = min(330, int(940 / max(3, len(str(a['v']))) / 0.5)); fh = min(330, int(940 / max(3, len(str(h['v']))) / 0.5))
    return f"""<style>{F}body{{background:#06110d}}
.a{{position:absolute;inset:0;background:linear-gradient(160deg,#0f6b4b 0 50%,transparent 50%)}}.r{{position:absolute;inset:0;background:linear-gradient(160deg,transparent 50%,#b5121f 50%)}}
.l{{position:absolute;left:60px;top:60px;width:400px}}
.x1{{position:absolute;left:70px;top:330px;font:900 56px Mont;letter-spacing:5px;color:#c9ffe9}}.n1{{position:absolute;left:60px;top:400px;font:400 {fa}px/1 Anton;color:#fff;white-space:nowrap}}
.x2{{position:absolute;right:70px;top:1010px;font:900 56px Mont;letter-spacing:5px;color:#ffd5d8;text-align:right}}.n2{{position:absolute;right:60px;top:1070px;font:400 {fh}px/1 Anton;color:#fff;text-align:right;white-space:nowrap}}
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
.m{{position:absolute;left:30px;right:30px;top:1090px;text-align:center;font:400 118px/1.05 Anton;letter-spacing:2px;text-transform:uppercase}}.m em{{font-style:normal;color:#ffd23f}}
.s{{position:absolute;left:70px;right:70px;top:1500px;text-align:center;font:800 50px/1.15 Mont;text-transform:uppercase}}
.tag{{position:absolute;left:0;right:0;top:1700px;text-align:center}}.tag span{{background:#fff;color:#a40f1f;font:900 44px Mont;padding:14px 34px;letter-spacing:4px}}</style>
<img class=l src={LOGO}><div class=ic>{ms.icon(P.get('icono', 'warning'), 900, -6)}</div>
<div class=m>{esc(P.get('cifra', ''))} <em>{esc(P.get('cifra_unidad', '').split(' ')[0])}</em><br>{esc(' '.join(P.get('cifra_unidad', '').split(' ')[1:]))}</div>
<div class=s>{esc(P.get('frase', ''))}</div><div class=tag><span>{esc(P.get('pie_icono', kicker))}</span></div>"""

def veredicto():
    V = P['veredicto']; lat = V.get('lat', ['', ''])
    def ini(t): return esc((t or '?')[:1])
    return f"""<style>{F}body{{background:#120726;color:#fff}}
.ray{{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 62%,rgba(255,255,255,.06) 0 6deg,transparent 6deg 16deg)}}
.lg{{position:absolute;left:0;right:0;top:250px;text-align:center;font:900 54px Mont;letter-spacing:2px}}.lg em{{font-style:normal;color:#34F5B0}}
.p1{{position:absolute;left:0;right:0;top:330px;text-align:center;font:900 100px Mont}}
.p2{{position:absolute;left:0;right:0;top:430px;text-align:center;font:900 italic {min(120,int(880/max(8,len(V['pre2']))/0.66))}px Mont;color:#f7c948;text-shadow:0 6px 0 #8a5a00;white-space:nowrap}}
.cl{{position:absolute;top:830px;width:560px;height:640px;border-radius:50px;border:14px solid #c9ced6}}
.cl.a{{left:-150px;transform:rotate(-10deg);background:#00e387}}.cl.b{{right:-150px;transform:rotate(10deg);background:#1a1a14}}
.cl span{{position:absolute;font:900 340px Mont;opacity:.35;top:80px;left:200px;color:#000}}
.ct{{position:absolute;left:260px;top:760px;width:560px;height:800px;border-radius:50px;border:20px solid #f7c948;background:linear-gradient(160deg,#a9f58a,#46c241 60%,#2f8a2c);box-shadow:0 30px 80px #000a;text-align:center}}
.vd{{margin:48px auto 0;display:inline-block;background:#120a24;color:#f7c948;font:900 44px Mont;letter-spacing:6px;padding:20px 40px;border-radius:50px}}
.ic{{width:300px;height:300px;margin:36px auto 0;border-radius:40px;background:rgba(255,255,255,.35);font:900 220px/300px Mont;color:#0a2a0a}}
.nm{{font:900 italic {min(120,int(400/max(4,len(V['centro']))/0.7))}px/1 Mont;color:#0a1a08;margin-top:24px;white-space:nowrap}}
.nt{{display:inline-block;margin-top:20px;background:#0a1a08;border-radius:26px;padding:10px 44px;font:900 28px Mont;color:#7dff6a;letter-spacing:5px}}.nt b{{font:900 130px/1 Mont;color:#f7c948;margin-left:26px;vertical-align:middle}}
.pie{{position:absolute;left:0;right:0;top:1640px;text-align:center;font:900 42px Mont;letter-spacing:8px;color:#a99cd6}}</style>
<div class=ray></div><div class=lg><b>4LPHA</b> <em>MARKETS</em></div><div class=p1>{esc(V['pre1'])}</div><div class=p2>{esc(V['pre2'])}</div>
<div class="cl a"><span>{ini(lat[0])}</span></div><div class="cl b"><span style="color:#fff">{ini(lat[1] if len(lat)>1 else '')}</span></div>
<div class=ct><div class=vd>★ {esc(V.get('etq','VEREDICTO'))} ★</div><div class=ic>{ini(V['centro'])}</div><div class=nm>{esc(V['centro'])}</div><div class=nt>{esc(V.get('nota_etq','NOTA'))}<b>{esc(V.get('nota',''))}</b></div></div>
<div class=pie>{esc(' · '.join([V['centro']] + lat))}</div>"""

def barras():
    B = P['barras']; it = B['items']; mx = max(float(i['v']) + float(i.get('extra', 0)) for i in it); H = 560; W = 290; g = 45
    cols = ''
    for k, i in enumerate(it):
        x = 60 + k * (W + g); v = float(i['v']); ex = float(i.get('extra', 0)); hv = int(v / mx * H); he = int(ex / mx * H)
        col = 'linear-gradient(#f2f2f0,#a9aaa6)' if i.get('claro') else 'linear-gradient(#ee957a,#c9552f)'
        fx = lambda n: (str(int(n)) if float(n) == int(n) else str(n)).replace('.', ',')
        top = 1500 - hv - he
        cols += f"<div style='position:absolute;left:{x}px;width:{W}px;top:{top-175}px;text-align:center;font:400 130px Anton;color:#fff'>{fx(v+ex) if ex else fx(v)}{'*' if ex else ''}</div>"
        if ex: cols += f"<div style='position:absolute;left:{x}px;width:{W}px;top:{1500-hv-he}px;height:{he}px;border:6px dashed #f4c542;background:#3a2c14;text-align:center;font:400 64px/{he}px Anton;color:#f4c542;border-bottom:0'>+{fx(ex)}</div>"
        cols += f"<div style='position:absolute;left:{x}px;width:{W}px;top:{1500-hv}px;height:{hv}px;background:{col};border-radius:14px 14px 0 0'></div>"
        cols += f"<div style='position:absolute;left:{x-20}px;width:{W+40}px;top:1520px;text-align:center'><div style='font:900 48px Mont;color:#fff'>{esc(i['n'])}</div><div style='font:600 38px/1.1 Mont;color:#d9d1c3'>{esc(i.get('s',''))}</div></div>"
    return f"""<style>{F}body{{background:#0a0a0c;color:#fff}}
.lg{{position:absolute;left:0;right:0;top:130px;text-align:center}}.lg img{{width:430px}}
.t{{position:absolute;left:0;right:0;top:330px;text-align:center;font:400 {min(230, int(980/max(5,len(B['tit']))/0.46))}px/1 Anton;color:#f4c542;white-space:nowrap;text-shadow:0 10px 30px #000}}
.s{{position:absolute;left:0;right:0;top:640px;text-align:center;font:900 italic 64px Mont}}.s em{{font-style:normal;color:#f4c542}}
.base{{position:absolute;left:40px;right:40px;top:1500px;height:8px;background:#f4c542}}
.n{{position:absolute;left:0;right:0;top:1700px;text-align:center;font:800 32px Mont;letter-spacing:3px;color:#cfc7b8}}</style>
<div class=lg><img src={LOGO}></div><div class=t>{esc(B['tit'])}</div><div class=s>{rojo(B.get('sub','')).replace('<em>','<em>')}</div>{cols}<div class=base></div><div class=n>{esc(B.get('nota',''))}</div>"""

def movil():
    M = P['movil']; ns = ''
    for k, n in enumerate(M['notifs'][:3]):
        rojo_ = n.get('rojo')
        ns += f"""<div style="margin:0 40px 22px;padding:26px 30px;border-radius:40px;background:{'rgba(120,20,35,.75)' if rojo_ else 'rgba(30,22,26,.9)'};{'border:3px solid #ff3b48;' if rojo_ else ''}">
<div style="display:flex;justify-content:space-between;font:700 32px Inter,Mont;color:#d8c5c9"><span>{esc(n.get('app',''))}</span><span>{esc(n.get('cuando','ahora'))}</span></div>
<div style="font:900 {70 if rojo_ else 46}px Mont;color:{'#ff4d5a' if rojo_ else '#fff'};margin-top:6px">{esc(n['t'])}</div><div style="font:500 38px/1.25 Mont;color:#e6d9dc">{esc(n.get('s',''))}</div></div>"""
    return f"""<style>{F}body{{background:radial-gradient(circle at 50% 20%,#7a1a28,#2a070d 55%,#050102)}}
.ph{{position:absolute;left:90px;right:90px;top:200px;height:1560px;border-radius:120px;border:16px solid #2a2a30;background:rgba(0,0,0,.25);overflow:hidden}}
.pill{{position:absolute;left:50%;margin-left:-125px;top:40px;width:250px;height:70px;border-radius:40px;background:#000}}
.d{{position:absolute;left:0;right:0;top:150px;text-align:center;font:700 44px Mont;color:#f3dfe2}}.h{{position:absolute;left:0;right:0;top:200px;text-align:center;font:900 330px/1 Mont;color:#ffe9ec;letter-spacing:-10px}}
.nt{{position:absolute;left:0;right:0;top:560px}}
.c1{{position:absolute;left:0;right:0;top:1190px;text-align:center;font:900 italic {min(110, int(740/max(5,len(M['cierre1']))/0.62))}px Mont;color:#fff;white-space:nowrap}}.c2{{position:absolute;left:0;right:0;top:1300px;text-align:center;font:900 italic {min(150, int(740/max(5,len(M['cierre2']))/0.68))}px Mont;white-space:nowrap;color:#ff3b48;text-shadow:0 0 40px #ff3b4888}}</style>
<div class=ph><div class=pill></div><div class=d>{esc(M.get('dia',''))}</div><div class=h>{esc(M.get('hora','9:41'))}</div><div class=nt>{ns}</div>
<div class=c1>{esc(M['cierre1'])}</div><div class=c2>{esc(M['cierre2'])}</div></div>"""

def ticket():
    T = P['ticket']; fs = ''.join(f"<div style='display:flex;justify-content:space-between;margin:34px 0;font:700 46px \"Courier New\",monospace'><span style='color:#1a1a1a'>{esc(a)}</span><span style='color:#c4202b'>{esc(b)}</span></div>" for a, b in T['filas'][:4])
    return f"""<style>{F}body{{background:#0b0305;color:#fff}}
.lg{{position:absolute;left:0;right:0;top:190px;text-align:center}}.lg img{{width:430px}}
.t{{position:absolute;left:40px;right:40px;top:440px;text-align:center;font:400 {T.get('fs',110)}px Anton;color:#ff5a62;text-shadow:0 0 30px #ff5a6266;white-space:nowrap}}
.tk{{position:absolute;left:90px;right:90px;top:600px;height:1010px;background:#f3ead8;transform:rotate(-1.5deg);padding:50px 60px;box-shadow:0 30px 80px #000}}
.tt{{text-align:center;font:400 130px Anton;color:#161616}}.ln{{border-top:5px dashed #333;margin:22px 0}}
.g{{font:400 200px/1 Anton;color:#c4202b}}.g small{{font:400 100px Anton}}.gs{{font:600 40px 'Courier New',monospace;color:#222}}
.st{{position:absolute;right:30px;bottom:-30px;border:8px solid #c4202b;color:#c4202b;font:400 80px Anton;padding:6px 26px;transform:rotate(-8deg);border-radius:14px;background:#f3ead8}}
.bd{{position:absolute;left:0;right:0;top:1680px;height:120px;background:#ff5a62;transform:rotate(1.5deg);text-align:center;font:400 100px/130px Anton;color:#111}}</style>
<div class=lg><img src={LOGO}></div><div class=t>{esc(T['tit_rojo'])}</div>
<div class=tk><div class=tt>{esc(T['recibo'])}</div><div class=ln></div>{fs}<div class=ln></div><div class=g>{esc(T['gran'])}<small>{esc(T.get('unidad',''))}</small></div><div class=gs>{esc(T.get('gran_sub',''))}</div><div class=st>{esc(T.get('sello',''))}</div></div>
<div class=bd>◆ {esc(T['banda'])} ◆</div>"""

import portadas_tipos as PT
PT.init(F, LOGO, D, ms, P)
# v33 (2-12-2026): candado, versus y veredicto quedan RETIRADOS y los sustituyen noticia, pase y gigante (scripts/portadas_tipos.py)
disenos = []
for nombre, fn, req in (('noticia', PT.noticia, ['pregunta']), ('pase', PT.pase, ['antes', 'hoy']), ('gigante', PT.gigante, ['cifra']), ('claro', claro, ['pregunta']), ('barras', barras, ['barras']), ('movil', movil, ['movil']), ('ticket', ticket, ['ticket']), ('anillo', anillo, ['pct'])):
    if all(P.get(k) for k in req): disenos.append((nombre, fn))
fallback = [e for e in ('gigante', 'alerta', 'noticia', 'tweet', 'poster', 'velas')]
paginas = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    tmp = D / 'tmp'; tmp.mkdir(exist_ok=True)
    for nombre, fn in disenos[:7]:
        f = tmp / f'portada4_{nombre}.html'; f.write_text('<meta charset=utf-8>' + fn(), encoding='utf-8')
        pg.goto('file://' + str(f)); pg.wait_for_timeout(700); pg.screenshot(path=str(tmp / f'portada4_{nombre}.png')); paginas.append((nombre, tmp / f'portada4_{nombre}.png'))
    b.close()
base = {k: P[k] for k in ('t1', 't2', 'sub', 'rows', 'dir', 'fecha', 'fuente') if k in P}; base['tag'] = P.get('kicker', ''); base['icono'] = P.get('icono')
json.dump(base, open(tmp / 'portada4_base.json', 'w', encoding='utf-8'), ensure_ascii=False)
for est in fallback:
    if len(paginas) >= 7: break
    if not base.get('t1'): break
    out = tmp / f'portada4_{est}.png'; os.system(f'python3 "{D}/historias/estilos/make_story_estilos.py" "{tmp}/portada4_base.json" "{out}" --estilo {est} >/dev/null')
    if out.exists(): paginas.append((est, out))
for i, (nombre, png) in enumerate(paginas[:7], 1):
    Image.open(png).convert('RGB').save(salida / f'{slug}_portada_{i}.jpg', quality=95, subsampling=0)
    print(f'portada {i} → {nombre}')
if len(paginas) < 7: print('AVISO: menos de 7 portadas; completa "portada4" (ver cabecera del script)')
