"""RETENCIÓN (v33, 2-12-2026): revisa el GANCHO y el RITMO de un guion dinámico ANTES de renderizar.
uso: python scripts/retencion.py tmp/guion_dinamico.json
Lo llama montar.py automáticamente en modo dinámico. Solo da AVISOS (no para el montaje): léelos y corrige el guion
si el aviso tiene sentido. Reglas completas y por qué: RETENCION_Y_GANCHO.md (análisis de los 5 reels con más vistas de 4LPHA MARKETS)."""
import json, re, sys

for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding='utf-8', errors='replace')
    except Exception: pass

VISUALES = {'coin', 'rain', 'magnet', 'icon', 'candles', 'gauge', 'odo', 'stamp', 'headline', 'vs', 'bars', 'dots', 'logo', 'card', 'stat'}
GOLPES = {'crash', 'pump', 'flash', 'shake', 'zoom', 'glitch'}
GAP_MAX = 3.0            # s sin ninguna pieza o efecto nuevo (regla de ESTILO_DINAMICO: nunca más de 3 s; objetivo: 2 s)
ARRANQUES_LENTOS = re.compile(r'^\s*(hola|buenas|bienvenid|en este v[ií]deo|hoy te cuento|hoy os cuento|vamos a ver|os cuento|te cuento)', re.I)
ANCLA_TIEMPO = re.compile(r'(ma[ñn]ana|hoy|ahora|esta noche|antes de (abrir|que)|en \d+ (horas|minutos|d[ií]as)|a las \d|\d{1,2}:\d{2}|este (lunes|martes|mi[eé]rcoles|jueves|viernes)|ya)', re.I)
CONTRASTE = re.compile(r'(de \d[\d.,]*\s?\$?.{0,25}\ba\b\s?\d|pasa de|nadie|todos|ya no|pierde|pierden|se hunde|se dispara|r[eé]cord|primer[ao]?\b|nunca|por primera vez|acusa|puerta cerrada|a puerta)', re.I)

def limpio(t): return re.sub(r'[*#^]', '', t or '')

def main(ruta):
    try: g = json.load(open(ruta, encoding='utf-8-sig'))
    except Exception as e: print(f'RETENCIÓN: no puedo leer {ruta}: {e}'); return
    escenas = g.get('scenes') or []
    if not escenas: print('RETENCIÓN: guion sin escenas'); return
    av = []
    segs = [s for e in escenas for s in (e.get('segs') or [])]
    segs.sort(key=lambda s: s[0])
    fin = max([s[1] for s in segs] + [e.get('a', 0) for e in escenas]) if segs else 0
    # 1. primer fotograma con pieza visual
    e0 = escenas[0]
    grandes0 = [c for c in e0.get('comps', []) if c.get('type') in VISUALES and (e0.get('a', 0) + c.get('at', 0)) <= 0.5]
    if not grandes0:
        av.append('PRIMER SEGUNDO VACÍO: la 1ª escena no tiene ninguna pieza grande (cara/logo/moneda/icono/cifra) en los primeros 0,5 s. Quien desliza decide en ~1 s: pon el protagonista (logo/foto) o una cifra enorme desde `at` ≤ 0.4.')
    # 2. gancho verbal
    if segs:
        s0 = segs[0]; t0 = limpio(s0[2])
        if s0[0] > 0.5: av.append(f'El audio no arranca hasta {s0[0]:.1f} s: recorta el silencio inicial (la voz debe empezar en ≤ 0,5 s).')
        if ARRANQUES_LENTOS.search(t0): av.append('ARRANQUE LENTO («hola», «hoy te cuento»…): empieza directo por el hecho, el protagonista o la cifra.')
        palabras = t0.split()
        if not re.search(r'\d', t0) and len([w for w in palabras[1:] if w[:1].isupper()]) < 1:
            av.append('Gancho sin número ni nombre propio en la 1ª frase: nombra el protagonista (Nvidia, Jensen Huang, BlackRock…) o la cifra clave.')
        if len(palabras) > 18: av.append(f'1ª frase larga ({len(palabras)} palabras): parte el gancho en dos golpes de ≤ 12 palabras; el segundo golpe va con otra pieza visual.')
        ini = ' '.join(limpio(s[2]) for s in segs if s[0] < 6)
        if not ANCLA_TIEMPO.search(ini) and not CONTRASTE.search(ini):
            av.append('El arranque no tiene ancla de tiempo («mañana», «hoy antes de abrir», «en 2 horas») ni contraste/pérdida/récord («de 250$ a 150$», «nadie la quiere»). Los 5 reels con más vistas tienen uno de los dos.')
        if '*' not in s0[2] and '#' not in s0[2] and '^' not in s0[2]:
            av.append('La 1ª frase no resalta ninguna palabra clave (*verde*, #rojo#, ^dorado^): marca la que engancha.')
    # 3. eventos visuales con tiempo absoluto
    ev = []
    for e in escenas:
        a = e.get('a', 0); ev.append(a)
        ev += [a + c.get('at', 0) for c in e.get('comps', []) if c.get('type') in VISUALES]
        ev += [a + f.get('at', 0) for f in e.get('fx', [])]
    ev += [f.get('at', 0) for f in g.get('fx', [])]
    ev = sorted(x for x in ev if x <= fin + 0.01)
    en3 = [x for x in ev if x <= 3.0]
    if len(en3) < 3: av.append(f'Solo {len(en3)} cambios visuales en los primeros 3 s (mínimo 3: pieza, 2ª pieza y un golpe/transición).')
    huecos = []
    for x, y in zip(ev, ev[1:] + [fin]):
        if y - x > GAP_MAX: huecos.append(f'{x:.1f}–{y:.1f} s')
    if huecos: av.append(f'Tramos de más de {GAP_MAX:.1f} s sin pieza ni efecto nuevo: ' + ', '.join(huecos[:6]) + '. Añade una pieza que ilustre lo que se dice o un efecto.')
    # 4. re-gancho a mitad
    lo, hi = fin * 0.35, fin * 0.65
    golpes = []
    for e in escenas:
        a = e.get('a', 0)
        golpes += [a + f.get('at', 0) for f in e.get('fx', []) if f.get('type') in GOLPES]
        golpes += [a + c.get('at', 0) for c in e.get('comps', []) if c.get('type') in ('stamp', 'ticker') or (c.get('type') == 'icon' and c.get('name') in ('question', 'siren', 'warning', 'boom'))]
    golpes += [f.get('at', 0) for f in g.get('fx', []) if f.get('type') in GOLPES]
    if not any(lo <= x <= hi for x in golpes):
        av.append(f'Sin re-gancho a mitad ({lo:.0f}–{hi:.0f} s): pon ahí un sello, un efecto fuerte (crash/pump/zoom) o una frase tipo «y aquí viene lo raro».')
    # 5. cierre con pregunta
    cuerpo = [s for s in segs if not re.search(r's[ií]gueme|alfa markets|4lpha', limpio(s[2]), re.I)]
    ult = ' '.join(limpio(s[2]) for s in cuerpo[-3:])
    if '?' not in ult:
        av.append('El cuerpo no termina con una pregunta de debate o toma polarizante (genera comentarios y compartidos; «¿Será Asia la puerta de entrada?»).')
    # 6. duración
    if fin > 40.5: av.append(f'Dura {fin:.0f} s: el máximo es 40 s salvo petición expresa (más duración = menos retención media).')
    print('== RETENCIÓN Y GANCHO ==')
    for m in av: print('  ! AVISO :', m)
    if not av: print('  ✔ gancho y ritmo correctos')
    else: print(f'  ({len(av)} aviso/s; no paran el montaje, pero léelos antes de renderizar. Guía: RETENCION_Y_GANCHO.md)')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'tmp/guion_dinamico.json')
