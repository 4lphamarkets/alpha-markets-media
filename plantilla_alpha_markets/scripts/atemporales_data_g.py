import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atemporales_data import ic, st, co, rain, odo, vs, logo, sc
def ph(src, size=780, y=300, at=0.1, pos='50% 30%', ratio=1.0): return {"type": "photo", "src": src, "size": size, "y": y, "at": at, "pos": pos, "ratio": ratio}
V = {}
V[41] = dict(slug="2026_12_02_muere_warren_buffett", audio="v41", frases=[
 "*Última hora*: ha muerto *Warren Buffett*, a los *96 años*.",
 "Lo ha anunciado *Berkshire Hathaway*, la empresa que dirigió durante décadas.",
 "Tomó el control en *1965*, cuando era una textil en apuros, y la convirtió en un gigante con casi *200 negocios*.",
 "Desde principios de 2026, el consejero delegado es *Greg Abel*.",
 "Buffett donó más de *76.000 millones* de dólares en acciones a causas benéficas.",
 "Fue el inversor más famoso del mundo, y su mensaje era claro: *paciencia* y largo plazo."],
 escenas=[
  sc([0], "ÚLTIMA HORA", [ph('img/personas/warren_buffett_1.jpg', 800, 260, 0.1, '60% 30%'), st('96 AÑOS', 'white', 120, 1180, 0.9)], '', [{"at": 0.2, "type": "flash", "color": "#ffffff"}]),
  sc([1], "BERKSHIRE HATHAWAY", [ic('bank', 400), st('LO ANUNCIA BERKSHIRE', 'gold', 80, 930, 0.9)]),
  sc([2], "DESDE 1965", [odo('1965', '', 220, 640, 0.3, '#ffd24a', 1.4), st('DE TEXTIL A GIGANTE', 'gold', 84, 960, 1.0), st('~200 NEGOCIOS', 'white', 80, 1120, 2.8, 2), st('1930 · OMAHA', 'white', 64, 1260, 4.6, -2)]),
  sc([3], "GREG ABEL", [ic('scales', 380), st('NUEVO CEO · 2026', 'green', 90, 930, 0.9), st('SUCEDE A BUFFETT', 'white', 64, 1100, 2.4, 2)], 'green'),
  sc([4], "FILANTROPÍA", [odo('76.000', ' M$', 150, 700, 0.4, '#34F5B0', 1.6), ic('money', 260, None, 330, 0.1), st('DONADOS', 'green', 100, 960, 1.8)], 'green'),
  sc([5], "SU MENSAJE", [ph('img/personas/warren_buffett_2.jpg', 760, 260, 0.1, '50% 30%', 0.97), st('PACIENCIA', 'gold', 130, 1160, 0.9)])],
 titulo="Muere Warren Buffett a los 96 años: el legado del Oráculo de Omaha",
 desc="Última hora: ha muerto Warren Buffett, a los 96 años 🕯️\n\nLo ha anunciado Berkshire Hathaway, la empresa que dirigió durante décadas. Tomó el control en 1965, cuando era una textil en apuros, y la convirtió en un gigante con casi 200 negocios. Desde principios de 2026, el consejero delegado es Greg Abel. Donó más de 76.000 millones de dólares en acciones a causas benéficas.\n\nEl inversor más famoso del mundo: paciencia y largo plazo. ¿Qué te enseñó Buffett? Te leo en comentarios 👇",
 tags=["warrenbuffett", "buffett", "berkshirehathaway", "oraculodeomaha", "bolsa", "inversion", "wallstreet", "ultimahora", "finanzas", "4lphamarkets"],
 p=dict(kicker="ÚLTIMA HORA", cifra="96 AÑOS", cifra_unidad="MUERE WARREN BUFFETT", pregunta="Muere *Warren Buffett*", sub="El inversor de <b>Berkshire Hathaway</b> fallece a los <b>96 años</b>.", persona="warren_buffett_1",
  antes=dict(t="1965 · TOMA BERKSHIRE", v="TEXTIL"), hoy=dict(t="HOY", v="~200 NEGOCIOS"), versus_pie="DE TEXTIL A GIGANTE", icono="bank", pie_icono="WARREN BUFFETT · 1930-2026", frase="Muere Warren Buffett a los 96 años",
  veredicto=dict(pre1="¿EL MAYOR", pre2="INVERSOR DE LA HISTORIA?", centro="BUFFETT", etq="1930-2026", nota_etq="MENSAJE", nota="PACIENCIA", lat=["BERKSHIRE", "OMAHA"]),
  barras=dict(tit="76.000M $", sub="DONADOS EN *ACCIONES*", items=[dict(n="DONADO", s="más de", v=76000)], nota="* MILLONES DE DÓLARES · ABC"),
  movil=dict(dia="martes, 1 de diciembre", hora="9:41", notifs=[dict(app="ÚLTIMA HORA", t="MUERE WARREN BUFFETT", s="Berkshire Hathaway anuncia su fallecimiento", rojo=True), dict(app="BERKSHIRE", cuando="hace 2 min", t="Tenía 96 años", s="Greg Abel dirige la empresa desde 2026")], cierre1="EL ORÁCULO", cierre2="DE OMAHA"),
  ticket=dict(tit_rojo="ÚLTIMA HORA", recibo="WARREN BUFFETT", filas=[["EDAD", "96 AÑOS"], ["NACIÓ", "OMAHA 1930"], ["BERKSHIRE", "DESDE 1965"], ["CEO ACTUAL", "GREG ABEL"]], gran="96", unidad="AÑOS", gran_sub="Oráculo de Omaha", sello="EN MEMORIA", banda="BERKSHIRE · BUFFETT", fs=110)))
