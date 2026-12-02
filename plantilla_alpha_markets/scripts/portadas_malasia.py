"""Portadas a medida (3) para el vídeo del ETF de bitcoin de Malasia. Uso: python3 scripts/portadas_malasia.py <outdir>"""
import os, sys, math
from playwright.sync_api import sync_playwright
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
F = f"""@font-face{{font-family:Mont;src:url(file://{D}/fonts/montserrat-latin-wght-normal.woff2);font-weight:100 900}}
@font-face{{font-family:Mont;src:url(file://{D}/fonts/montserrat-latin-wght-italic.woff2);font-weight:100 900;font-style:italic}}
@font-face{{font-family:Anton;src:url(file://{D}/fonts/anton-latin-400-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:1080px;height:1920px;overflow:hidden;font-family:Mont}}"""
LOGO = f"file://{D}/img/logo_alpha_wordmark.png"; BTC = open(f'{D}/img/bitcoin.svg').read()
def star(cx, cy, R, r, n=14):
    pts = []
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n; rr = R if i % 2 == 0 else r
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return ' '.join(pts)
def flag(w):
    h = w * 0.5; sh = h / 14
    s = ''.join(f'<rect x="0" y="{i*sh:.2f}" width="{w}" height="{sh+.5:.2f}" fill="{"#CC0001" if i%2==0 else "#fff"}"/>' for i in range(14))
    cw, ch = w * 0.5, sh * 8
    s += f'<rect width="{cw}" height="{ch}" fill="#010066"/>'
    s += f'<circle cx="{cw*0.36:.1f}" cy="{ch/2:.1f}" r="{ch*0.34:.1f}" fill="#FFCC00"/><circle cx="{cw*0.43:.1f}" cy="{ch/2:.1f}" r="{ch*0.28:.1f}" fill="#010066"/>'
    s += f'<polygon points="{star(cw*0.6, ch/2, ch*0.3, ch*0.13)}" fill="#FFCC00"/>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{s}</svg>'

# 1 · NOTICIA TV
A = f"""<html><head><style>{F}
body{{background:linear-gradient(180deg,#05103a 0%,#0a1a5c 45%,#7a0a16 100%);position:relative}}
.glow{{position:absolute;left:-200px;top:380px;width:1480px;height:1100px;background:radial-gradient(closest-side,rgba(255,204,0,.28),transparent)}}
.top{{position:absolute;top:70px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:96px}}.live{{background:#e11d2e;color:#fff;font-weight:900;font-size:44px;letter-spacing:4px;padding:14px 30px;border-radius:12px;display:flex;gap:14px;align-items:center}}
.live i{{width:22px;height:22px;border-radius:50%;background:#fff;display:block}}
.fl{{position:absolute;left:90px;top:330px;transform:rotate(-4deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.6));border:10px solid #fff;border-radius:18px;overflow:hidden;width:900px;height:470px}}
.fl svg{{display:block;width:100%;height:100%}}
.h{{position:absolute;left:50px;right:50px;top:850px;text-align:center;font-family:Anton;color:#fff;font-size:168px;line-height:.98;text-transform:uppercase;text-shadow:0 8px 0 rgba(0,0,0,.35)}}
.h b{{color:#FFCC00;font-weight:400}}
.sub{{position:absolute;left:70px;right:70px;top:1445px;text-align:center;color:#e9eeff;font-weight:800;font-size:50px;line-height:1.2}}
.tick{{position:absolute;left:0;right:0;bottom:90px;background:#FFCC00;color:#0a1a5c;font-weight:900;font-size:50px;padding:26px 0;text-align:center;white-space:nowrap;letter-spacing:2px;overflow:hidden}}
</style></head><body><div class=glow></div>
<div class=top><img src="{LOGO}"><div class=live><i></i>ÚLTIMA HORA</div></div>
<div class=fl>{flag(900).replace('width="900"','width="100%"').replace('height="450.0"','height="100%"')}</div>
<div class=h>MALASIA<br>ABRE <b>BITCOIN</b><br>A TODOS</div>
<div class=sub>Su primer ETF de bitcoin al contado, para minoristas</div>
<div class=tick>★ 2 DIC · BURSA MALAYSIA · ETF BTC ★</div></body></html>"""

# 2 · PASE VIP CANCELADO
B = f"""<html><head><style>{F}
body{{background:#f3ead8;position:relative}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(#d9ccb0 3px,transparent 3px);background-size:48px 48px;opacity:.7}}
.logo{{position:absolute;top:70px;left:60px;height:100px;filter:invert(1) hue-rotate(180deg) brightness(.35)}}
.k{{position:absolute;top:84px;right:60px;background:#111;color:#fff;font-weight:900;font-size:42px;padding:14px 28px;letter-spacing:3px}}
.pass{{position:absolute;left:70px;right:70px;top:300px;height:620px;background:#111;border-radius:36px;transform:rotate(-3deg);box-shadow:0 30px 0 rgba(0,0,0,.12);overflow:hidden}}
.pass:before,.pass:after{{content:"";position:absolute;top:50%;width:120px;height:120px;border-radius:50%;background:#f3ead8;margin-top:-60px}}
.pass:before{{left:-60px}}.pass:after{{right:-60px}}
.pt{{position:absolute;left:100px;top:70px;color:#FFCC00;font-weight:900;font-size:38px;letter-spacing:6px;white-space:nowrap}}
.pb{{position:absolute;left:100px;top:140px;color:#fff;font-family:Anton;font-size:160px;line-height:.98}}
.ps{{position:absolute;left:100px;bottom:60px;color:#aaa;font-weight:800;font-size:44px;letter-spacing:4px}}
.cx{{position:absolute;left:30px;right:30px;top:690px;transform:rotate(-9deg);text-align:center;font-family:Anton;font-size:150px;color:#e11d2e;border:12px solid #e11d2e;border-radius:22px;padding:0 20px;background:rgba(243,234,216,.92);line-height:1.1}}
.big{{position:absolute;left:60px;right:60px;top:1000px;font-family:Anton;font-size:150px;line-height:1.14;color:#111;text-transform:uppercase}}
.big span{{background:#34F5B0;padding:0 18px}}
.foot{{position:absolute;left:60px;right:60px;bottom:90px;display:flex;align-items:center;gap:26px;background:#111;color:#fff;border-radius:22px;padding:26px 34px;font-weight:900;font-size:40px;letter-spacing:2px}}
.foot svg{{border-radius:8px}}
</style></head><body><div class=dots></div>
<img class=logo src="{LOGO}"><div class=k>MALASIA · ETF BTC</div>
<div class=pass><div class=pt>ACCESO · HASTA AHORA</div><div class=pb>SOLO<br>CUALIFICADOS</div><div class=ps>BITCOIN EN BOLSA</div></div>
<div class=cx>CANCELADO</div>
<div class=big>DESDE EL 2 DIC<br><span>CUALQUIERA</span><br>PUEDE</div>
<div class=foot>{flag(110)}<div>ETF DE BITCOIN EN BOLSA</div></div></body></html>"""

# 3 · 95% GIGANTE BITCOIN
btc = BTC.replace('<svg', '<svg width="1400" height="1400" fill="#F7931A"', 1)
C = f"""<html><head><style>{F}
body{{background:#080503;position:relative}}
.glow{{position:absolute;left:-300px;top:200px;width:1680px;height:1400px;background:radial-gradient(closest-side,rgba(247,147,26,.55),rgba(247,147,26,.08) 70%,transparent)}}
.coin{{position:absolute;left:-160px;top:380px;opacity:.22;transform:rotate(-14deg)}}
.logo{{position:absolute;top:70px;left:60px;height:100px}}
.chip{{position:absolute;top:84px;right:60px;border:4px solid #F7931A;color:#F7931A;font-weight:900;font-size:40px;padding:12px 26px;border-radius:50px;letter-spacing:3px}}
.n{{position:absolute;left:0;right:0;top:300px;text-align:center;font-family:Anton;font-size:470px;line-height:1;background:linear-gradient(180deg,#FFE29A 0%,#F7931A 55%,#B85A00 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 20px 40px rgba(247,147,26,.5))}}
.t{{position:absolute;left:60px;right:60px;top:900px;text-align:center;color:#fff;font-family:Anton;font-size:150px;line-height:1;text-transform:uppercase}}
.t b{{color:#F7931A;font-weight:400}}
.r{{position:absolute;left:60px;right:60px;top:1400px;display:flex;gap:24px}}
.r div{{flex:1;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.22);border-radius:26px;padding:28px 24px;text-align:center;color:#fff;font-weight:800;font-size:40px;line-height:1.2}}
.r div b{{display:block;font-family:Anton;font-weight:400;font-size:100px;color:#34F5B0;line-height:1.05}}
.f{{position:absolute;left:0;right:0;bottom:90px;text-align:center;color:#c9b99a;font-weight:800;font-size:40px;letter-spacing:4px}}
</style></head><body><div class=glow></div><div class=coin>{btc}</div>
<img class=logo src="{LOGO}"><div class=chip>ETF · MALASIA</div>
<div class=n>95%</div>
<div class=t>DEL FONDO<br>ES <b>BITCOIN</b></div>
<div class=r><div>COMISIÓN MÁX.<b>0,60%</b>anual</div><div>ABRE EN BOLSA<b>2 DIC</b>Bursa Malaysia</div></div>
<div class=f>HALOGEN SHARIAH BITCOIN ETF</div></body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    for n, h in (('A_noticia', A), ('B_vip', B), ('C_95', C)):
        fp=f'{out}/{n}.html'; open(fp,'w',encoding='utf-8').write(h); pg.goto('file://'+os.path.abspath(fp)); pg.wait_for_timeout(1200); pg.screenshot(path=f'{out}/malasia_{n}.jpg', type='jpeg', quality=95)
    b.close()
print('ok')
