"""3 TIPOS DE PORTADA v33 (orden de Antonio 2-12-2026; sustituyen a veredicto, versus y candado). Nacieron en las portadas a medida del ETF de Malasia.
 · noticia  — «ÚLTIMA HORA» tipo TV: héroe (bandera / foto de persona / icono) + titular gigante + cinta amarilla.  "noticia":{tag,hero:"bandera:MY"|"persona:<nombre>"|"icono",titulo (html, <b>=amarillo),sub,ticker,
              color}
 · pase     — pase negro «ANTES» con sello rojo + «AHORA» enorme sobre papel crema. "pase":{top,antes,sello,ahora1,ahora_hl,ahora2,pie,chip}
 · gigante  — cifra GIGANTE con degradado y 2 recuadros de datos. "gigante":{chip,num,t1,t2,stats:[[label,valor,sub],[..]],pie,color:"#F7931A",coin:"btc"}
Todo es opcional: si falta algo se deriva de "portada4" (kicker, pregunta, sub, antes/hoy, versus_pie, cifra, cifra_unidad, ticket.filas, icono, persona). Se usa desde portadas7.py."""
import math, re, html, os
esc = html.escape
G = {}
def init(F, LOGO, D, ms, P): G.update(F=F, LOGO=LOGO, D=D, ms=ms, P=P)
def _strip(t): return re.sub(r'<[^>]+>|\*', '', t or '')
def _star(cx, cy, R, r, n=14):
    pts = []
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n; rr = R if i % 2 == 0 else r
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return ' '.join(pts)
def flag_my(w=900):
    h = w * 0.5; sh = h / 14
    s = ''.join(f'<rect x="0" y="{i*sh:.2f}" width="{w}" height="{sh+.5:.2f}" fill="{"#CC0001" if i%2==0 else "#fff"}"/>' for i in range(14))
    cw, ch = w * 0.5, sh * 8
    s += f'<rect width="{cw}" height="{ch}" fill="#010066"/><circle cx="{cw*0.36:.1f}" cy="{ch/2:.1f}" r="{ch*0.34:.1f}" fill="#FFCC00"/><circle cx="{cw*0.43:.1f}" cy="{ch/2:.1f}" r="{ch*0.28:.1f}" fill="#010066"/>'
    s += f'<polygon points="{_star(cw*0.6, ch/2, ch*0.3, ch*0.13)}" fill="#FFCC00"/>'
    return f'<svg width="100%" height="100%" viewBox="0 0 {w} {h}" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">{s}</svg>'
FLAGS = {'MY': flag_my}
def _persona(nombre):
    for ext in ('.png', '.jpg', '.jpeg', '.webp'):
        f = os.path.join(G['D'], 'img', 'personas', nombre + ext)
        if os.path.exists(f): return 'file://' + f
    return None

def noticia():
    P = G['P']; F = G['F']; LOGO = G['LOGO']; ms = G['ms']; N = P.get('noticia') or {}
    hero = N.get('hero') or ('persona:' + P['persona'] if P.get('persona') else 'icono')
    if hero.startswith('bandera:') and hero[8:] in FLAGS:
        h = f'<div class=fl>{FLAGS[hero[8:]]()}</div>'
    elif hero.startswith('persona:') and _persona(hero[8:]):
        h = f'<div class=fl style="left:130px;top:290px;width:820px;height:500px;transform:rotate(-2deg)"><img src="{_persona(hero[8:])}" style="width:100%;height:100%;object-fit:cover;object-position:50% 25%"></div>'
    elif hero.startswith('logo:') and os.path.exists(f"{G['D']}/img/logos/{hero[5:]}.png"):
        h = f'<div class=fl style="left:250px;top:260px;width:580px;height:540px;transform:rotate(-2deg);display:flex;align-items:center;justify-content:center;border-radius:36px"><img src="file://{G["D"]}/img/logos/{hero[5:]}.png" style="width:100%;height:100%;object-fit:contain"></div>'
    else:
        h = f'<div class=fl style="border:none;background:none;box-shadow:none;left:140px;top:250px;width:800px;height:540px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))">{ms.icon(P.get("icono", "warning"), 540, -4)}</div>'
    tit = N.get('titulo')
    if not tit:
        tit = re.sub(r'\*([^*]+)\*', r'<b>\1</b>', esc(P.get('pregunta', ''))); tit = tit.replace('¿', '').replace('?', '')
    tl = len(_strip(tit.replace('<br>', ' '))); n = max(len(_strip(l)) for l in re.split(r'<br>', tit)) or 8; fs = min(168, int(980 / (n * 0.47))) if '<br>' in tit else (168 if tl <= 14 else 140 if tl <= 24 else 118)
    sub = esc(N.get('sub') or _strip(P.get('sub', ''))); tick = esc(N.get('ticker') or '★ ' + (P.get('pie_icono') or P.get('kicker', '')) + ' ★'); tag = esc(N.get('tag') or 'ÚLTIMA HORA')
    return f"""<style>{F}
body{{background:linear-gradient(180deg,#05103a 0%,#0a1a5c 45%,#7a0a16 100%);position:relative}}
.glow{{position:absolute;left:-200px;top:380px;width:1480px;height:1100px;background:radial-gradient(closest-side,rgba(255,204,0,.28),transparent)}}
.top{{position:absolute;top:70px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:96px}}.live{{background:#e11d2e;color:#fff;font-weight:900;font-size:44px;letter-spacing:4px;padding:14px 30px;border-radius:12px;display:flex;gap:14px;align-items:center}}
.live i{{width:22px;height:22px;border-radius:50%;background:#fff;display:block}}
.fl{{position:absolute;left:90px;top:330px;transform:rotate(-4deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.6));border:10px solid #fff;border-radius:18px;overflow:hidden;width:900px;height:470px;background:#fff}}
.h{{position:absolute;left:50px;right:50px;top:850px;text-align:center;font-family:Anton;color:#fff;font-size:{fs}px;line-height:.98;text-transform:uppercase;text-shadow:0 8px 0 rgba(0,0,0,.35)}}
.h b{{color:#FFCC00;font-weight:400}}
.sub{{position:absolute;left:70px;right:70px;top:1445px;text-align:center;color:#e9eeff;font-weight:800;font-size:50px;line-height:1.2}}
.tick{{position:absolute;left:0;right:0;bottom:90px;background:#FFCC00;color:#0a1a5c;font-weight:900;font-size:50px;padding:26px 0;text-align:center;white-space:nowrap;letter-spacing:2px;overflow:hidden}}
</style><div class=glow></div><div class=top><img src="{LOGO}"><div class=live><i></i>{tag}</div></div>{h}
<div class=h>{tit}</div><div class=sub>{sub}</div><div class=tick>{tick}</div>"""

def pase():
    P = G['P']; F = G['F']; LOGO = G['LOGO']; ms = G['ms']; Q = P.get('pase') or {}
    a = P.get('antes') or {}; hoy = P.get('hoy') or {}
    top = esc(Q.get('top') or ('ANTES · ' + a.get('t', ''))); antes = Q.get('antes') or a.get('v', '')
    words = str(antes).split(); antes_html = '<br>'.join(esc(w) for w in words) if len(words) == 2 else esc(str(antes))
    mx = max([len(w) for w in words] or [6]); fa = min(140, int(820 / (mx * 0.5)))
    sello = esc(Q.get('sello') or 'SUPERADO'); a1 = esc(Q.get('ahora1') or hoy.get('t', '')); hl = esc(Q.get('ahora_hl') or hoy.get('v', '')); a2 = esc(Q.get('ahora2') or '')
    pie = esc(Q.get('pie') or P.get('versus_pie') or P.get('pie_icono', '')); chip = esc(Q.get('chip') or P.get('kicker', ''))
    fb = min(150, int(980 / (max(len(a1), len(hl) + 1, 6) * 0.5)))
    return f"""<style>{F}
body{{background:#f3ead8;position:relative}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(#d9ccb0 3px,transparent 3px);background-size:48px 48px;opacity:.7}}
.logo{{position:absolute;top:70px;left:60px;height:100px;filter:invert(1) hue-rotate(180deg) brightness(.35)}}
.k{{position:absolute;top:84px;right:60px;background:#111;color:#fff;font-weight:900;font-size:40px;padding:14px 28px;letter-spacing:3px;max-width:560px;white-space:nowrap;overflow:hidden}}
.pass{{position:absolute;left:70px;right:70px;top:300px;height:620px;background:#111;border-radius:36px;transform:rotate(-3deg);box-shadow:0 30px 0 rgba(0,0,0,.12);overflow:hidden}}
.pass:before,.pass:after{{content:"";position:absolute;top:50%;width:120px;height:120px;border-radius:50%;background:#f3ead8;margin-top:-60px}}
.pass:before{{left:-60px}}.pass:after{{right:-60px}}
.pt{{position:absolute;left:100px;top:70px;color:#FFCC00;font-weight:900;font-size:38px;letter-spacing:6px;white-space:nowrap}}
.pb{{position:absolute;left:100px;top:140px;color:#fff;font-family:Anton;font-size:{fa}px;line-height:.98}}
.cx{{position:absolute;left:30px;right:30px;top:720px;transform:rotate(-9deg);text-align:center;font-family:Anton;font-size:150px;color:#e11d2e;border:12px solid #e11d2e;border-radius:22px;padding:0 20px;background:rgba(243,234,216,.92);line-height:1.1}}
.big{{position:absolute;left:60px;right:60px;top:1000px;font-family:Anton;font-size:{fb}px;line-height:1.14;color:#111;text-transform:uppercase}}
.big span{{background:#34F5B0;padding:0 18px}}
.foot{{position:absolute;left:60px;right:60px;bottom:90px;background:#111;color:#fff;border-radius:22px;padding:30px 34px;font-weight:900;font-size:40px;letter-spacing:2px;text-align:center}}
</style><div class=dots></div><img class=logo src="{LOGO}"><div class=k>{chip}</div>
<div class=pass><div class=pt>{top}</div><div class=pb>{antes_html}</div></div><div class=cx>{sello}</div>
<div class=big>{a1}<br><span>{hl}</span><br>{a2}</div><div class=foot>{pie}</div>"""

def gigante():
    P = G['P']; F = G['F']; LOGO = G['LOGO']; D = G['D']; Q = P.get('gigante') or {}
    num = str(Q.get('num') or P.get('cifra', '')); fs = min(470, int(980 / (max(2, len(num)) * 0.5)))
    t = Q.get('t1') and (esc(Q['t1']) + '<br>' + re.sub(r'\*([^*]+)\*', r'<b>\1</b>', esc(Q.get('t2', '')))) or None
    if not t:
        w = (P.get('cifra_unidad') or '').split(); m = max(1, len(w) // 2); t = esc(' '.join(w[:m])) + '<br><b>' + esc(' '.join(w[m:])) + '</b>'
    stats = Q.get('stats') or [[a, b, ''] for a, b in ((P.get('ticket') or {}).get('filas') or [])[:2]]
    cards = ''.join(f'<div>{esc(s[0])}<b style="font-size:{min(100, int(360 / (max(2, len(str(s[1]))) * 0.5)))}px">{esc(str(s[1]))}</b>{esc(s[2] if len(s) > 2 else "")}</div>' for s in stats)
    base = (P.get('kicker', '') + P.get('cifra_unidad', '')).lower()
    col = Q.get('color') or ('#F7931A' if ('bitcoin' in base or 'btc' in base) else '#34F5B0')
    coin = ''
    if str(Q.get('coin','')).startswith('logo:'): coin = f'<div class=coin style="opacity:.16"><img src="file://{D}/img/logos/{Q["coin"][5:]}.png" width=1300></div>'
    if (Q.get('coin') or ('btc' if col == '#F7931A' else '')) == 'btc':
        svg = open(f'{D}/img/bitcoin.svg').read().replace('<svg', f'<svg width="1400" height="1400" fill="{col}"', 1)
        coin = f'<div class=coin>{svg}</div>'
    chip = esc(Q.get('chip') or P.get('kicker', '')); pie = esc(Q.get('pie') or P.get('pie_icono', ''))
    return f"""<style>{F}
body{{background:#080503;position:relative}}
.glow{{position:absolute;left:-300px;top:200px;width:1680px;height:1400px;background:radial-gradient(closest-side,{col}8c,{col}14 70%,transparent)}}
.coin{{position:absolute;left:-160px;top:380px;opacity:.22;transform:rotate(-14deg)}}
.logo{{position:absolute;top:70px;left:60px;height:100px}}
.chip{{position:absolute;top:84px;right:60px;border:4px solid {col};color:{col};font-weight:900;font-size:40px;padding:12px 26px;border-radius:50px;letter-spacing:3px;max-width:560px;white-space:nowrap;overflow:hidden}}
.n{{position:absolute;left:0;right:0;top:300px;text-align:center;font-family:Anton;font-size:{fs}px;line-height:1;background:linear-gradient(180deg,#fff3c4 0%,{col} 55%,#7a3a00 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 20px 40px {col}80)}}
.t{{position:absolute;left:60px;right:60px;top:900px;text-align:center;color:#fff;font-family:Anton;font-size:150px;line-height:1;text-transform:uppercase}}
.t b{{color:{col};font-weight:400}}
.r{{position:absolute;left:60px;right:60px;top:1400px;display:flex;gap:24px}}
.r div{{flex:1;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.22);border-radius:26px;padding:28px 24px;text-align:center;color:#fff;font-weight:800;font-size:40px;line-height:1.2}}
.r div b{{display:block;font-family:Anton;font-weight:400;color:#34F5B0;line-height:1.05}}
.f{{position:absolute;left:0;right:0;bottom:90px;text-align:center;color:#c9b99a;font-weight:800;font-size:40px;letter-spacing:4px}}
</style><div class=glow></div>{coin}<img class=logo src="{LOGO}"><div class=chip>{chip}</div><div class=n>{esc(num)}</div><div class=t>{t}</div><div class=r>{cards}</div><div class=f>{pie}</div>"""
