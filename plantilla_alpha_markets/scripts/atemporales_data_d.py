"""Vídeos atemporales bolsa EEUU (26-30)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atemporales_data import ic, st, co, rain, odo, vs, logo, sc

V = {}

V[26] = dict(slug="atemporal_26_mercado_alcista_vs_bajista", audio="v26", frases=[
 "¿Toro o oso? Así se llama a *los dos mercados*.",
 "Un mercado *bajista* es una caída del *20%* o más desde máximos.",
 "Y uno *alcista* es una subida del *20%* o más desde mínimos.",
 "Históricamente, los *bajistas* duran menos de un año, unos *10 meses*.",
 "Los *alcistas* duran varios años.",
 "Por eso, las caídas duelen, pero *no suelen durar* tanto como las subidas."],
 escenas=[
  sc([0], "TORO VS OSO", [vs(dict(label="TORO", value="ALCISTA", tone="g"), dict(label="OSO", value="BAJISTA", tone="r"), 700, 0.5)]),
  sc([1], "BAJISTA · -20%", [ic('down', 380), odo('-20', '%', 200, 800, 0.6, '#ff4d5a'), st('DESDE MÁXIMOS', 'red', 80, 1080, 1.4)], 'red'),
  sc([2], "ALCISTA · +20%", [ic('up', 380), odo('+20', '%', 200, 800, 0.6), st('DESDE MÍNIMOS', 'green', 80, 1080, 1.4)], 'green'),
  sc([3], "OSO · ~10 MESES", [ic('clock', 380), st('MENOS DE 1 AÑO', 'red', 100, 940, 0.8)], 'red'),
  sc([4], "TORO · AÑOS", [ic('trophy', 380), st('VARIOS AÑOS', 'green', 110, 940, 0.8)], 'green'),
  sc([5], "LA CLAVE", [ic('scales', 380), st('SUBEN MÁS DE LO QUE CAEN', 'gold', 70, 940, 0.8)])],
 titulo="Mercado alcista vs bajista: qué son y cuánto duran",
 desc="¿Toro o oso? Así se llama a los dos mercados 🐂🐻\n\nUn mercado bajista es una caída del 20% o más desde máximos; uno alcista, una subida del 20% o más desde mínimos. Históricamente, los bajistas duran menos de un año (unos 10 meses de media) y los alcistas, varios años.\n\nLas caídas duelen, pero no suelen durar tanto como las subidas. ¿En qué fase crees que estamos? Te leo en comentarios 👇",
 tags=["mercadoalcista", "mercadobajista", "bolsa", "sp500", "inversion", "wallstreet", "educacionfinanciera", "bolsaeeuu", "finanzas", "4lphamarkets"],
 p=dict(kicker="TORO VS OSO", cifra="20%", cifra_unidad="EL UMBRAL DE CADA MERCADO", pregunta="¿Qué es un mercado *bajista*?", sub="Caída del <b>20%</b> desde máximos; alcista, subida del <b>20%</b> desde mínimos.",
  antes=dict(t="BAJISTA · DURACIÓN", v="~10 MESES"), hoy=dict(t="ALCISTA · DURACIÓN", v="AÑOS"), versus_pie="LAS SUBIDAS DURAN MÁS", icono="scales", pie_icono="ALCISTA VS BAJISTA", frase="Toro sube, oso cae: -20% o +20%",
  veredicto=dict(pre1="¿CUÁNTO DURA", pre2="UN BAJISTA?", centro="~10 MESES", etq="MEDIA", nota_etq="UMBRAL", nota="-20%", lat=["ALCISTA", "AÑOS"]),
  barras=dict(tit="¿QUIÉN DURA MÁS?", sub="DURACIÓN *APROXIMADA*", items=[dict(n="BAJISTA", s="MESES", v=10, claro=True), dict(n="ALCISTA", s="MESES", v=36)], nota="* ILUSTRATIVO · MEDIAS HISTÓRICAS"),
  movil=dict(dia="lunes, 9 de marzo", hora="9:41", notifs=[dict(app="BOLSA", t="MERCADO BAJISTA", s="El índice cae más de un 20% desde máximos", rojo=True), dict(app="ANÁLISIS", cuando="hace 2 min", t="Los osos duran menos", s="Unos 10 meses de media")], cierre1="¿TORO", cierre2="U OSO?"),
  ticket=dict(tit_rojo="TORO VS OSO", recibo="MERCADOS", filas=[["BAJISTA", "-20%"], ["ALCISTA", "+20%"], ["OSO DURA", "~10 MESES"], ["TORO DURA", "AÑOS"]], gran="±20", unidad="%", gran_sub="el umbral que los define", sello="HISTÓRICO", banda="BOLSA · TORO VS OSO", fs=110)))

V[27] = dict(slug="atemporal_27_crash_1929", audio="v27", frases=[
 "Un martes de *octubre de 1929* cambió Wall Street para siempre.",
 "El *29 de octubre*, el «Martes Negro», el Dow se hundió y el pánico se desató.",
 "Pero lo peor aún no había llegado.",
 "El Dow siguió cayendo hasta *1932* y perdió cerca del *90%* desde su máximo.",
 "Llegó la *Gran Depresión*, con quiebras de bancos y mucho paro.",
 "El Dow tardó hasta *1954* en recuperar aquel máximo."],
 escenas=[
  sc([0], "OCTUBRE 1929", [ic('bank', 400), st('WALL STREET', 'gold', 110, 940, 0.8)], 'red'),
  sc([1], "MARTES NEGRO", [ic('boom', 400), st('29 OCT 1929', 'red', 120, 930, 0.8)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.8, "text": "PÁNICO"}]),
  sc([2], "LO PEOR", [ic('warning', 400), st('AÚN NO HABÍA LLEGADO', 'red', 76, 940, 0.8)], 'red'),
  sc([3], "HASTA 1932", [ic('down', 340), odo('-90', '%', 200, 800, 0.6, '#ff4d5a'), st('EL DOW · 1929-1932', 'red', 80, 1080, 1.4)], 'red'),
  sc([4], "GRAN DEPRESIÓN", [ic('skull', 380), st('QUIEBRAS Y PARO', 'red', 100, 940, 0.8)], 'red'),
  sc([5], "RECUPERACIÓN", [ic('clock', 380), odo('1954', '', 190, 780, 0.6, '#FFD166'), st('25 AÑOS DESPUÉS', 'gold', 80, 1060, 1.4)])],
 titulo="El crash de 1929: Martes Negro y la caída del 90% del Dow",
 desc="Un martes de octubre de 1929 cambió Wall Street para siempre 📉\n\nEl 29 de octubre, el «Martes Negro», el Dow se hundió y el pánico se desató. Pero lo peor aún no había llegado: el Dow siguió cayendo hasta 1932 y perdió cerca del 90% desde su máximo. Llegó la Gran Depresión y el Dow no recuperó aquel máximo hasta 1954.\n\n¿Podría repetirse algo así? Te leo en comentarios 👇",
 tags=["crash1929", "martesnegro", "grandepresion", "wallstreet", "dowjones", "bolsa", "historiafinanciera", "crisis", "finanzas", "4lphamarkets"],
 p=dict(kicker="CRASH DE 1929", cifra="-90%", cifra_unidad="CAÍDA DEL DOW HASTA 1932", pregunta="¿Qué fue el *Martes Negro*?", sub="El <b>29 de octubre de 1929</b> empezó la caída más famosa de <b>Wall Street</b>.",
  antes=dict(t="OCTUBRE 1929", v="MARTES NEGRO"), hoy=dict(t="DOW HASTA 1932", v="-90%"), versus_pie="25 AÑOS PARA RECUPERAR", icono="bank", pie_icono="CRASH DE 1929", frase="El Dow tardó hasta 1954 en recuperarse",
  veredicto=dict(pre1="¿CUÁNTO CAYÓ", pre2="EL DOW?", centro="-90%", etq="HASTA 1932", nota_etq="RECUPERÓ", nota="1954", lat=["1929", "1932"]),
  barras=dict(tit="LA GRAN CAÍDA", sub="EL *DOW* DESDE MÁXIMOS", items=[dict(n="MÁXIMO", s="1929", v=100, claro=True), dict(n="MÍNIMO", s="1932", v=11)], nota="* ILUSTRATIVO · BASE 100 = MÁXIMO"),
  movil=dict(dia="martes, 29 de octubre de 1929", hora="9:41", notifs=[dict(app="WALL STREET", t="MARTES NEGRO", s="Venta masiva en la bolsa de Nueva York", rojo=True), dict(app="PRENSA", cuando="hace 2 min", t="Pánico", s="Los inversores venden a cualquier precio")], cierre1="¿LO PEOR", cierre2="AÚN NO LLEGÓ?"),
  ticket=dict(tit_rojo="EL GRAN CRASH", recibo="WALL STREET", filas=[["FECHA", "29 OCT 1929"], ["NOMBRE", "MARTES NEGRO"], ["CAÍDA DOW", "~-90%"], ["RECUPERA", "1954"]], gran="-90", unidad="%", gran_sub="el Dow hasta 1932", sello="HISTORIA", banda="WALL STREET · 1929", fs=110)))

V[28] = dict(slug="atemporal_28_burbuja_puntocom", audio="v28", frases=[
 "Si ponías *.com* en tu nombre, tu empresa se disparaba en bolsa.",
 "Así nació la *burbuja puntocom*, a finales de los noventa.",
 "El Nasdaq tocó su máximo en *marzo de 2000*.",
 "Después se hundió cerca de un *78%*, hasta *octubre de 2002*.",
 "Muchas empresas desaparecieron, y otras, como *Amazon*, sobrevivieron.",
 "El Nasdaq tardó hasta *2015* en recuperar aquel máximo."],
 escenas=[
  sc([0, 1], "BURBUJA PUNTOCOM", [ic('rocket', 400), st('.COM', 'gold', 160, 930, 0.8)]),
  sc([2], "MARZO 2000", [ic('up', 380), st('MÁXIMO DEL NASDAQ', 'green', 84, 930, 0.8)], 'green'),
  sc([3], "HASTA OCT 2002", [ic('down', 340), odo('-78', '%', 200, 800, 0.6, '#ff4d5a'), st('NASDAQ 2000-2002', 'red', 80, 1080, 1.4)], 'red'),
  sc([4], "SOBREVIVIERON", [ic('skull', 320, 300, 340, 0.1), ic('trophy', 320, 780, 340, 0.4), st('MUCHAS CAYERON', 'red', 80, 940, 0.9)]),
  sc([5], "HASTA 2015", [ic('clock', 380), odo('2015', '', 190, 780, 0.6, '#FFD166'), st('RECUPERÓ EL MÁXIMO', 'gold', 80, 1060, 1.4)])],
 titulo="La burbuja puntocom: el Nasdaq cayó un 78% entre 2000 y 2002",
 desc="Si ponías .com en tu nombre, tu empresa se disparaba en bolsa 🚀\n\nAsí nació la burbuja puntocom. El Nasdaq tocó su máximo en marzo de 2000 y después se hundió cerca de un 78% hasta octubre de 2002. Muchas empresas desaparecieron y otras, como Amazon, sobrevivieron; el Nasdaq tardó hasta 2015 en recuperar aquel máximo.\n\n¿Ves hoy alguna burbuja parecida? Te leo en comentarios 👇",
 tags=["puntocom", "burbuja", "nasdaq", "dotcom", "bolsa", "tecnologicas", "historiafinanciera", "wallstreet", "finanzas", "4lphamarkets"],
 p=dict(kicker="BURBUJA PUNTOCOM", cifra="-78%", cifra_unidad="CAÍDA DEL NASDAQ 2000-02", pregunta="¿Qué fue la *burbuja puntocom*?", sub="El <b>Nasdaq</b> se hundió cerca de un <b>78%</b> tras su máximo de 2000.",
  antes=dict(t="MÁXIMO · MARZO 2000", v="NASDAQ"), hoy=dict(t="MÍNIMO · OCT 2002", v="-78%"), versus_pie="15 AÑOS PARA RECUPERAR", icono="rocket", pie_icono="BURBUJA PUNTOCOM", frase="El Nasdaq tardó hasta 2015 en recuperarse",
  veredicto=dict(pre1="¿CUÁNTO CAYÓ", pre2="EL NASDAQ?", centro="-78%", etq="2000-2002", nota_etq="RECUPERÓ", nota="2015", lat=["2000", "2002"]),
  barras=dict(tit="LA BURBUJA", sub="EL *NASDAQ* DESDE MÁXIMOS", items=[dict(n="MÁXIMO", s="MAR 2000", v=100, claro=True), dict(n="MÍNIMO", s="OCT 2002", v=22)], nota="* ILUSTRATIVO · BASE 100 = MÁXIMO"),
  movil=dict(dia="viernes, 10 de marzo de 2000", hora="9:41", notifs=[dict(app="NASDAQ", t="MÁXIMO HISTÓRICO", s="Las tecnológicas marcan su techo del año 2000", rojo=True), dict(app="PRENSA", cuando="hace 2 min", t="Fiebre .com", s="Todo el mundo quiere comprar internet")], cierre1="¿ERA UNA", cierre2="BURBUJA?"),
  ticket=dict(tit_rojo="LA BURBUJA .COM", recibo="NASDAQ", filas=[["MÁXIMO", "MAR 2000"], ["MÍNIMO", "OCT 2002"], ["CAÍDA", "~-78%"], ["RECUPERA", "2015"]], gran="-78", unidad="%", gran_sub="el Nasdaq en 2,5 años", sello="BURBUJA", banda="NASDAQ · 2000-2002", fs=110)))

V[29] = dict(slug="atemporal_29_crisis_2008_lehman", audio="v29", frases=[
 "El *15 de septiembre de 2008* quebró un banco gigante: *Lehman Brothers*.",
 "Todo empezó con las hipotecas *subprime*, concedidas a gente con poca solvencia.",
 "Esas hipotecas se empaquetaron en productos financieros y se vendieron por todo el mundo.",
 "Cuando los impagos se dispararon, el *miedo* se contagió a todo el sistema.",
 "El S&P 500 llegó a caer cerca de un *57%* desde su máximo de 2007 hasta marzo de 2009.",
 "La lección: cuando todos se deben a todos, *un solo fallo* puede arrastrarlo todo."],
 escenas=[
  sc([0], "LEHMAN BROTHERS", [ic('bank', 400), st('15 SEP 2008', 'red', 120, 930, 0.8)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.8, "text": "QUIEBRA"}]),
  sc([1], "SUBPRIME", [ic('warning', 400), st('HIPOTECAS BASURA', 'red', 90, 940, 0.8)], 'red'),
  sc([2], "EMPAQUETADAS", [ic('doc', 380), rain('usd', 18, 'down'), st('VENDIDAS AL MUNDO', 'gold', 84, 940, 0.9)]),
  sc([3], "CONTAGIO", [ic('bomb', 400), st('MIEDO EN CADENA', 'red', 100, 940, 0.8)], 'red'),
  sc([4], "S&P 500 · -57%", [ic('down', 340), odo('-57', '%', 200, 800, 0.6, '#ff4d5a'), st('2007 - MARZO 2009', 'red', 80, 1080, 1.4)], 'red'),
  sc([5], "LA LECCIÓN", [ic('scales', 380), st('UN FALLO ARRASTRA A TODOS', 'gold', 66, 940, 0.8)])],
 titulo="La crisis de 2008: subprime y la quiebra de Lehman Brothers",
 desc="El 15 de septiembre de 2008 quebró un banco gigante: Lehman Brothers 🏦\n\nTodo empezó con las hipotecas subprime, concedidas a gente con poca solvencia y empaquetadas en productos financieros que se vendieron por todo el mundo. Cuando los impagos se dispararon, el miedo se contagió al sistema y el S&P 500 llegó a caer cerca de un 57% desde su máximo de 2007 hasta marzo de 2009.\n\n¿Crees que aprendimos la lección? Te leo en comentarios 👇",
 tags=["crisis2008", "lehmanbrothers", "subprime", "hipotecas", "bolsa", "sp500", "historiafinanciera", "bancos", "finanzas", "4lphamarkets"],
 p=dict(kicker="CRISIS DE 2008", cifra="15 SEP 2008", cifra_unidad="QUIEBRA DE LEHMAN BROTHERS", pregunta="¿Qué pasó con *Lehman Brothers*?", sub="Las hipotecas <b>subprime</b> hundieron a un banco gigante y arrastraron al sistema.",
  antes=dict(t="ORIGEN · HIPOTECAS", v="SUBPRIME"), hoy=dict(t="S&P 500 · 2007-2009", v="~-57%"), versus_pie="DE LAS HIPOTECAS AL CRASH", icono="bank", pie_icono="CRISIS DE 2008", frase="Un solo fallo arrastró a todo el sistema",
  veredicto=dict(pre1="¿QUÉ BANCO", pre2="QUEBRÓ?", centro="LEHMAN", etq="15 SEP 2008", nota_etq="S&P 500", nota="-57%", lat=["SUBPRIME", "2007"]),
  barras=dict(tit="LA CAÍDA", sub="EL *S&P 500* DESDE MÁXIMOS", items=[dict(n="MÁXIMO", s="2007", v=100, claro=True), dict(n="MÍNIMO", s="MAR 2009", v=43)], nota="* ILUSTRATIVO · BASE 100 = MÁXIMO"),
  movil=dict(dia="lunes, 15 de septiembre de 2008", hora="9:41", notifs=[dict(app="WALL STREET", t="LEHMAN QUIEBRA", s="El banco se declara en bancarrota", rojo=True), dict(app="MERCADOS", cuando="hace 2 min", t="Pánico global", s="Las bolsas caen en todo el mundo")], cierre1="¿LA MAYOR", cierre2="QUIEBRA?"),
  ticket=dict(tit_rojo="LA QUIEBRA DE LEHMAN", recibo="CRISIS 2008", filas=[["FECHA", "15 SEP 2008"], ["ORIGEN", "SUBPRIME"], ["S&P 500", "~-57%"], ["MÍNIMO", "MAR 2009"]], gran="-57", unidad="%", gran_sub="el S&P 500 hasta 2009", sello="CRISIS", banda="LEHMAN · 2008", fs=110)))

V[30] = dict(slug="atemporal_30_crash_covid_2020", audio="v30", frases=[
 "En 2020, la bolsa cayó más rápido que nunca.",
 "El *S&P 500* se desplomó cerca de un *34%* en solo *33 días*.",
 "Fue la caída del *20%* más rápida de su historia.",
 "El pánico por el *COVID* paralizó el mundo.",
 "Pero el *23 de marzo de 2020* marcó el mínimo, y empezó la recuperación.",
 "A veces, la caída más rápida también tiene un *rebote rápido*."],
 escenas=[
  sc([0], "BOLSA 2020", [ic('down', 400), st('MÁS RÁPIDO QUE NUNCA', 'red', 76, 940, 0.8)], 'red'),
  sc([1], "S&P 500 · -34%", [ic('boom', 300), odo('-34', '%', 200, 800, 0.6, '#ff4d5a'), st('EN 33 DÍAS', 'red', 100, 1080, 1.4)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.8, "text": "CRASH"}]),
  sc([2], "RÉCORD", [ic('trophy', 380), st('EL -20% MÁS RÁPIDO', 'red', 84, 940, 0.8)], 'red'),
  sc([3], "PÁNICO COVID", [ic('siren', 400), st('EL MUNDO PARALIZADO', 'red', 80, 940, 0.8)], 'red'),
  sc([4], "23 MARZO 2020", [ic('up', 380), st('MÍNIMO Y REBOTE', 'green', 100, 940, 0.8)], 'green'),
  sc([5], "REBOTE RÁPIDO", [ic('bolt', 380), st('CAE RÁPIDO, REBOTA RÁPIDO', 'gold', 66, 940, 0.8)])],
 titulo="El crash del COVID de 2020: el S&P 500 cayó un 34% en 33 días",
 desc="En 2020, la bolsa cayó más rápido que nunca 📉\n\nEl S&P 500 se desplomó cerca de un 34% en solo 33 días, la caída del 20% más rápida de su historia, con el pánico por el COVID. Pero el 23 de marzo de 2020 marcó el mínimo y empezó la recuperación.\n\nA veces, la caída más rápida también tiene un rebote rápido. ¿Tú vendiste o aguantaste? Te leo en comentarios 👇",
 tags=["covid", "crash2020", "sp500", "bolsa", "wallstreet", "pandemia", "historiafinanciera", "inversion", "finanzas", "4lphamarkets"],
 p=dict(kicker="CRASH COVID 2020", cifra="-34%", cifra_unidad="S&P 500 EN 33 DÍAS", pregunta="¿Cuánto cayó la bolsa por el *COVID*?", sub="El <b>S&P 500</b> cayó cerca de un <b>34%</b> en solo <b>33 días</b>.",
  antes=dict(t="FEBRERO 2020", v="MÁXIMO"), hoy=dict(t="23 MARZO 2020", v="MÍNIMO"), versus_pie="CAÍDA Y REBOTE RÁPIDOS", icono="down", pie_icono="CRASH COVID 2020", frase="La caída del 20% más rápida de la historia",
  veredicto=dict(pre1="¿CUÁNTO CAYÓ", pre2="EL S&P 500?", centro="-34%", etq="EN 33 DÍAS", nota_etq="MÍNIMO", nota="23 MAR", lat=["FEB 2020", "MAR 2020"]),
  barras=dict(tit="33 DÍAS", sub="EL *S&P 500* DESDE MÁXIMOS", items=[dict(n="MÁXIMO", s="FEB 2020", v=100, claro=True), dict(n="MÍNIMO", s="23 MAR", v=66)], nota="* ILUSTRATIVO · BASE 100 = MÁXIMO"),
  movil=dict(dia="lunes, 23 de marzo de 2020", hora="9:41", notifs=[dict(app="BOLSA", t="MÍNIMO DEL CRASH", s="El S&P 500 acumula cerca de un -34%", rojo=True), dict(app="MERCADOS", cuando="hace 2 min", t="Pánico COVID", s="La caída más rápida de la historia")], cierre1="¿FUE EL", cierre2="SUELO?"),
  ticket=dict(tit_rojo="CRASH EXPRÉS", recibo="COVID 2020", filas=[["ÍNDICE", "S&P 500"], ["CAÍDA", "~-34%"], ["DURACIÓN", "33 DÍAS"], ["MÍNIMO", "23 MAR 2020"]], gran="33", unidad="DÍAS", gran_sub="para caer cerca de un 34%", sello="RÁPIDO", banda="S&P 500 · COVID", fs=110)))
