"""PORTADAS v35 (10-12-2026, orden de Antonio: «así sí, guarda este estilo para próximos vídeos»).
7 portadas 1080x1920 RADICALMENTE distintas entre sí (fondo, tipografía y composición), con la identidad de marca (verde oscuro, menta, rojo, blanco):
 1 FOTO/LOGO sobre fondo de marca (persona en círculo con borde menta; si no hay foto en img/personas, logo de la empresa/cripto grande)
 2 EDITORIAL CLARO (crema + cabecera oscura, pregunta enorme)   3 MENTA BRUTALISTA (cifra gigante negra + banda)
 4 ALERTA ROJA (franjas de peligro, palabra partida en 2)       5 DIAGONAL (mitad blanca con logo, mitad oscura con pregunta)
 6 EXPEDIENTE kraft mecanografiado con sello                    7 TERMINAL negro con cronología
Reglas: nada de emojis ni pegatinas; logo oficial de la empresa/cripto (img/logos); foto de persona SOLO de img/personas (aportada por Antonio); fecha del día del vídeo; textos sin cortes (se mira cada una con Read).
uso: python portadas_v35.py datos.json salida_dir      (ver ejemplo_huang.json; todos los campos son obligatorios salvo persona)
"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; D = HERE.parents[1]; R = D.parent
BG = R / 'plantilla-historias/assets/fondo_historia.png'
LOGO = f'file://{D}/img/logo_alpha_wordmark.png'
E = json.load(open(sys.argv[1], encoding='utf-8-sig')); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
NV = f'file://{D}/img/logos/{E["logo"]}.png'
INV = 'invert(1) ' if E.get('logo_blanco') else ''  # logo blanco: se invierte sobre fondos claros
HERO = f'file://{D}/img/personas/{E["persona"]}.png' if E.get('persona') else None
F = f"""@font-face{{font-family:Anton;src:url(file://{D}/fonts/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Mont;src:url(file://{D}/fonts/montserrat-latin-wght-normal.woff2);font-weight:100 900}}
@font-face{{font-family:Mark;src:url(file://{D}/fonts/permanent-marker-latin-400-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Mont;color:#fff}}
.A{{font-family:Anton;font-weight:400;line-height:1}}.g{{color:#34F5B0;text-shadow:0 0 50px #34F5B099}}.c{{position:absolute;left:0;right:0;text-align:center}}"""
def pg(b, css=''): return f'<meta charset=utf-8><style>{F}{css}</style>{b}'
VIG = '<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 30%,#010a07cc 100%)"></div>'
P = []
# 1
hero = (f'<div style="position:absolute;left:110px;top:250px;width:860px;height:860px;border-radius:50%;border:8px solid #34F5B0;box-shadow:0 0 90px #34F5B088,0 30px 60px #000;overflow:hidden;background:#04120d"><img src="{HERO}" style="width:100%;height:100%;object-fit:cover"></div>' if HERO else
        f'<img src="{NV}" style="position:absolute;left:170px;top:230px;width:740px;filter:drop-shadow(0 0 80px #34F5B055)">')
P.append(pg(f"""{VIG}<img src="{LOGO}" style="position:absolute;top:70px;left:60px;height:100px"><div style="position:absolute;top:84px;right:60px;border:3px solid #FF4655;border-radius:40px;padding:12px 30px;color:#FF4655;font:800 38px Mont;letter-spacing:3px;background:#04120dcc">● {E['pill']}</div>{hero}
<div class="A c" style="top:1150px;font-size:190px;text-shadow:0 10px 30px #000">{E['t1']}<br>{E['t2']}</div>
<div class="A c g" style="top:1540px;font-size:150px;white-space:nowrap">{E['t3']}</div>
<div class="c" style="bottom:70px;font:600 30px Mont;color:#ffffffaa;letter-spacing:2px">{E['pie1']}</div>""", f"body{{background:#04120d url(file://{BG}) center/cover}}"))
# 2
q = E['q']
P.append(pg(f"""<div style="position:absolute;inset:0 0 auto 0;height:190px;background:#0a1a14"></div><img src="{LOGO}" style="position:absolute;top:48px;left:60px;height:96px"><div style="position:absolute;top:70px;right:60px;font:800 40px Mont;color:#34F5B0;letter-spacing:3px">{E['fecha']}</div>
<div style="position:absolute;left:70px;top:290px;font:800 44px Mont;letter-spacing:6px;color:#D91F2E">● {E['kicker']}</div>
<div class=A style="position:absolute;left:70px;right:70px;top:390px;font-size:176px;color:#0a1a14;line-height:1.02;white-space:nowrap">{q[0]}<br>{q[1]}<br><span style="color:#D91F2E">{q[2]}</span></div>
<div style="position:absolute;left:70px;top:1290px;width:300px;height:14px;background:#34F5B0"></div>
<div style="position:absolute;left:70px;right:360px;top:1340px;font:600 46px/1.35 Mont;color:#0a1a14">{E['sub2']}</div>
<div style="position:absolute;right:70px;top:1330px;width:250px;height:250px;background:#fff;border-radius:30px;box-shadow:0 20px 50px #0003;display:flex;align-items:center;justify-content:center"><img src="{NV}" style="width:200px;filter:{INV}"></div>
<div style="position:absolute;left:70px;bottom:70px;font:italic 500 32px Mont;color:#0a1a1488">Fuentes: {E['fuentes']}</div>""", "body{background:#F3EFE6 radial-gradient(#0a1a1414 2px,transparent 2px) 0 0/34px 34px}"))
# 3
P.append(pg(f"""<div style="position:absolute;top:60px;left:60px;background:#04120d;border-radius:60px;padding:22px 44px"><img src="{LOGO}" style="height:78px;display:block"></div>
<div class=A style="position:absolute;left:30px;top:230px;font-size:760px;color:#04120d;letter-spacing:-24px;line-height:.95;white-space:nowrap">{E['cifra']}</div>
<div style="position:absolute;left:0;right:0;top:1120px;background:#04120d;transform:rotate(-3deg);padding:30px 60px"><div class=A style="font-size:140px;color:#34F5B0;white-space:nowrap">{E['cifra_txt']}</div></div>
<div style="position:absolute;left:70px;right:70px;top:1420px;font:900 58px/1.2 Mont;color:#04120d">{E['cifra_sub']}</div>
<div style="position:absolute;left:70px;bottom:70px;font:800 34px Mont;letter-spacing:4px;color:#04120d">{E['pie3']}</div>""", "body{background:#34F5B0}"))
# 4
HZ = 'repeating-linear-gradient(-45deg,#111 0 40px,#FFD24A 40px 80px)'
P.append(pg(f"""<div style="position:absolute;left:-200px;right:-200px;top:0;height:120px;background:{HZ}"></div><div style="position:absolute;left:-200px;right:-200px;bottom:0;height:120px;background:{HZ}"></div>
<div style="position:absolute;top:160px;left:50%;transform:translateX(-50%);background:#111;border-radius:16px;padding:20px 40px"><img src="{LOGO}" style="height:80px;display:block"></div>
<div style="position:absolute;left:0;right:0;top:390px;text-align:center;font:900 60px Mont;letter-spacing:14px;color:#fff">{E['alerta0']}</div>
<div class=A style="position:absolute;left:0;right:0;top:470px;text-align:center;font-size:300px;color:#fff;transform:rotate(-4deg);text-shadow:12px 12px 0 #111">{E['alerta1']}<br>{E['alerta2']}</div>
<div style="position:absolute;left:90px;right:90px;top:1150px;background:#111;border-radius:24px;padding:36px 44px;transform:rotate(1.5deg);box-shadow:0 20px 50px #0008"><div style="font:900 62px/1.15 Mont;color:#fff">{E['alerta_txt1']} <span style="color:#FFD24A">{E['alerta_txt2']}</span></div><div style="font:600 36px/1.3 Mont;color:#ffffffcc;margin-top:14px">{E['alerta_sub']}</div></div>
<div style="position:absolute;left:0;right:0;top:1540px;text-align:center;font:900 44px Mont;color:#fff;letter-spacing:6px">{E['pie4']}</div>""", "body{background:radial-gradient(ellipse at 50% 40%,#e0243a,#8c0c1a 80%)}"))
# 5
P.append(pg(f"""<div style="position:absolute;inset:0;background:#fff;clip-path:polygon(0 0,100% 0,100% 52%,0 70%)"></div>
<div style="position:absolute;top:60px;left:60px;background:#04120d;border-radius:20px;padding:16px 34px"><img src="{LOGO}" style="height:72px;display:block"></div>
<img src="{NV}" style="position:absolute;left:230px;top:210px;width:620px;filter:{INV}drop-shadow(0 20px 40px #0004)">
<div class=A style="position:absolute;left:0;right:0;top:840px;text-align:center;font-size:150px;color:#04120d;transform:rotate(-4deg)">{E['diag_top']}</div>
<div class=A style="position:absolute;left:0;right:0;top:1130px;text-align:center;font-size:300px;color:#fff;text-shadow:0 0 60px #34F5B0aa">{E['diag1']}</div>
<div class=A style="position:absolute;left:0;right:0;top:1420px;text-align:center;font-size:240px;color:#34F5B0;text-shadow:0 0 60px #34F5B0aa">{E['diag2']}</div>
<div style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font:700 34px Mont;color:#ffffffaa;letter-spacing:3px">{E['pie5']}</div>""", f"body{{background:#04120d url(file://{BG}) center/cover}}"))
# 6
def bar(w): return f'<span style="display:inline-block;height:44px;width:{w}px;background:#111;vertical-align:middle;border-radius:3px"></span>'
rows = '<br>'.join(f'{k}{"."*max(2,16-len(k))} ' + (f'<b>{v}</b>' if v else bar(340)) for k, v in E['expediente'])
P.append(pg(f"""<div style="position:absolute;top:60px;left:60px;background:#111;border-radius:14px;padding:16px 34px"><img src="{LOGO}" style="height:72px;display:block"></div>
<div style="position:absolute;right:60px;top:78px;font:700 36px 'Courier New',monospace;color:#111;letter-spacing:3px">{E['exp_no']}</div>
<div style="position:absolute;left:80px;right:80px;top:270px;font:700 46px/1.6 'Courier New',monospace;color:#1a1208">{rows}</div>
<div style="position:absolute;left:40px;top:1050px;transform:rotate(-6deg);border:14px solid #C1182A;color:#C1182A;border-radius:24px;padding:10px 36px;font:400 118px Anton;background:#c9b48acc;white-space:nowrap">{E['sello']}</div>
<div style="position:absolute;left:80px;right:80px;top:1400px;font:400 120px/1.0 Mark;color:#1a1208;transform:rotate(-2deg)">{E['marker1']}<br>{E['marker2']}</div>
<img src="{NV}" style="position:absolute;right:70px;bottom:70px;width:210px;filter:{INV}drop-shadow(0 10px 20px #0006)">""", "body{background:#c9b48a linear-gradient(135deg,#d6c299,#bba47a)}"))
# 7
tl = '<br>'.join(f'<span style="color:#ffffff88">{d}</span>  {t}' for d, t in E['terminal'])
P.append(pg(f"""<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,#34F5B008 0 3px,transparent 3px 6px)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:150px;border-bottom:3px solid #34F5B055;display:flex;align-items:center;justify-content:space-between;padding:0 60px"><img src="{LOGO}" style="height:84px"><div style="font:700 34px 'Courier New',monospace;color:#34F5B0">● LIVE · {E['fecha_num']}</div></div>
<div style="position:absolute;left:60px;right:60px;top:230px;font:700 46px/1.5 'Courier New',monospace;color:#34F5B0">&gt; {E['prompt']} <span style="color:#fff">{E['cmd']}</span></div>
<div class=A style="position:absolute;left:60px;right:60px;top:380px;font-size:220px;color:#fff;line-height:1.0">{E['term1']}<br><span style="color:#34F5B0;text-shadow:0 0 50px #34F5B0">{E['term2']}</span></div>
<div style="position:absolute;left:60px;right:60px;top:910px;border:3px solid #34F5B066;border-radius:16px;background:#021008;padding:36px 30px;font:700 33px/1.7 'Courier New',monospace;color:#34F5B0;white-space:nowrap">{tl}</div>
<img src="{NV}" style="position:absolute;right:70px;top:1560px;width:220px">
<div class=A style="position:absolute;left:60px;top:1590px;font-size:96px;color:#fff;line-height:1.05">{E['fin1']}<br><span style="color:#FF4655">{E['fin2']}</span></div>""", "body{background:#010a07}"))
with sync_playwright() as p:
    b = p.chromium.launch(); x = b.new_page(viewport={'width': 1080, 'height': 1920})
    from PIL import Image
    ims = []
    for i, h in enumerate(P, 1):
        f = OUT / f'{E["slug"]}_portada_{i}.html'; f.write_text(h, encoding='utf-8'); x.goto(f'file://{f}'); x.wait_for_timeout(700)
        png = OUT / f'{E["slug"]}_portada_{i}.png'; x.screenshot(path=str(png)); im = Image.open(png).convert('RGB'); im.save(OUT / f'{E["slug"]}_portada_{i}.jpg', quality=94); ims.append(im.resize((360, 640)))
        f.unlink(); png.unlink()
    b.close()
W = Image.new('RGB', (360 * 7, 640))
for i, im in enumerate(ims): W.paste(im, (360 * i, 0))
W.save(OUT / 'hoja_contacto_portadas.jpg', quality=88); print('OK 7 portadas en', OUT)
