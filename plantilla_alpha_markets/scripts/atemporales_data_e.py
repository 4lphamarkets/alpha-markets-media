"""Datos atemporales (letra E): vídeos 31-35, bolsa EEUU."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atemporales_data import ic, st, co, rain, odo, vs, logo, sc

V = {}

V[31] = dict(slug="atemporal_31_que_es_un_etf", audio="v31", frases=[
 "Con *un solo clic* compras cientos de empresas a la vez.",
 "Eso es un *ETF*: un fondo que cotiza en bolsa como una acción.",
 "El primero, *SPY*, nació en *1993* y replica el *S&P 500*.",
 "Su gran baza: *comisiones bajas* y *diversificación* inmediata.",
 "Por eso hoy hay *miles* de ETFs en todo el mundo.",
 "Pero ojo: ^diversificar no elimina el riesgo^, solo lo reparte."],
 escenas=[
  sc([0, 1], "¿QUÉ ES UN ETF?", [ic('bank', 380), st('FONDO EN BOLSA', 'gold', 100, 900, 0.9)]),
  sc([2], "SPY · 1993", [ic('up', 380), st('PRIMER ETF · 1993', 'gold', 100, 920, 0.8)]),
  sc([3], "BAJO COSTE", [ic('scales', 380), st('COMISIONES BAJAS', 'green', 100, 920, 0.8)], 'green'),
  sc([4], "MILES DE ETFs", [odo('1.000', '+ ETFs', 150, 780, 0.5), ic('money', 300, None, 330, 0.1)]),
  sc([5], "RIESGO", [ic('warning', 400), st('REPARTE, NO ELIMINA', 'white', 84, 940, 0.9)])],
 titulo="Qué es un ETF y por qué se ha vuelto tan popular",
 desc="Con un solo clic compras cientos de empresas a la vez 📈\n\nUn ETF es un fondo que cotiza en bolsa como una acción. El primero, SPY, nació en 1993 y replica el S&P 500. Su gran baza: comisiones bajas y diversificación inmediata, y por eso hoy hay miles en todo el mundo.\n\nEso sí, diversificar no elimina el riesgo, solo lo reparte. Contenido informativo, no es consejo financiero. ¿Tienes ETFs en tu cartera? Te leo en comentarios 👇",
 tags=["etf", "spy", "sp500", "bolsa", "inversion", "diversificacion", "indexados", "finanzas", "wallstreet", "4lphamarkets"],
 p=dict(kicker="ETF", cifra="1993", cifra_unidad="NACE EL PRIMER ETF", pregunta="¿Qué es un *ETF*?", sub="Un fondo que cotiza como una <b>acción</b> y replica un <b>índice</b>.",
  antes=dict(t="ACCIÓN SUELTA", v="1 EMPRESA"), hoy=dict(t="ETF S&P 500", v="500 EMPRESAS"), versus_pie="UNA VS CIENTOS", icono="bank", pie_icono="QUÉ ES UN ETF", frase="Cientos de empresas con un solo clic",
  veredicto=dict(pre1="¿POR QUÉ SON", pre2="TAN POPULARES?", centro="BAJO COSTE", etq="CLAVE", nota_etq="PRIMERO", nota="SPY 1993", lat=["DIVERSIFICA", "SENCILLO"]),
  barras=dict(tit="EJEMPLO", sub="Nº DE EMPRESAS *COMPRADAS*", items=[dict(n="UNA ACCIÓN", s="1 CLIC", v=1, claro=True), dict(n="ETF S&P 500", s="1 CLIC", v=500)], nota="* ILUSTRATIVO"),
  movil=dict(dia="viernes, 22 de enero de 1993", hora="9:30", notifs=[dict(app="BOLSA DE EEUU", t="NACE SPY", s="Primer ETF cotizado en EEUU", rojo=False), dict(app="S&P 500", cuando="ahora", t="Replica el índice", s="Comisiones bajas, 500 empresas")], cierre1="¿FONDO O", cierre2="ACCIÓN?"),
  ticket=dict(tit_rojo="QUÉ ES UN ETF", recibo="FICHA", filas=[["TIPO", "FONDO COTIZADO"], ["PRIMERO", "SPY · 1993"], ["REPLICA", "UN ÍNDICE"], ["VENTAJA", "COSTE BAJO"]], gran="1993", unidad="", gran_sub="nace el primer ETF", sello="ETF", banda="ETF · SPY · 1993", fs=110)))

V[32] = dict(slug="atemporal_32_interes_compuesto", audio="v32", frases=[
 "¿Quién gana más: el que invierte *mucho* o el que empieza *pronto*?",
 "Imagina que ahorras *1.000 euros* al año con un *7%* anual. Ejemplo ^ilustrativo^.",
 "Ana ahorra solo *10 años*, y luego deja el dinero quieto: *10.000* aportados.",
 "Luis empieza *10 años después* y ahorra *30 años*: *30.000* aportados.",
 "A los *40 años*, Ana tiene unos *105.000*; Luis, unos *94.000*.",
 "El *tiempo* pesa más que la cantidad: eso es el *interés compuesto*."],
 escenas=[
  sc([0], "¿MUCHO O PRONTO?", [ic('question', 380), st('INTERÉS COMPUESTO', 'gold', 90, 920, 0.8)]),
  sc([1], "1.000 € · 7%", [ic('money', 360), st('EJEMPLO ILUSTRATIVO', 'white', 80, 920, 0.8)]),
  sc([2], "ANA · 10 AÑOS", [odo('10.000', ' €', 150, 780, 0.5), st('APORTADOS', 'gold', 90, 980, 1.2)]),
  sc([3], "LUIS · 30 AÑOS", [odo('30.000', ' €', 150, 780, 0.5), st('APORTADOS', 'gold', 90, 980, 1.2)]),
  sc([4], "A LOS 40 AÑOS", [vs(dict(label="ANA", value="~105.000", tone="g"), dict(label="LUIS", value="~94.000", tone="y"), 700, 0.5)], 'green'),
  sc([5], "EL TIEMPO MANDA", [ic('clock', 400), st('EMPIEZA PRONTO', 'green', 100, 940, 0.8)], 'green')],
 titulo="Interés compuesto: por qué empezar pronto importa más que invertir mucho",
 desc="¿Quién gana más: el que invierte mucho o el que empieza pronto? ⏳\n\nEjemplo ilustrativo con 1.000 euros al año y un 7% anual constante (supuesto, no una promesa). Ana ahorra 10 años (10.000 aportados) y deja el dinero quieto; Luis empieza 10 años después y ahorra 30 (30.000 aportados). A los 40 años, Ana tiene unos 105.000 y Luis unos 94.000.\n\nEl tiempo pesa más que la cantidad: eso es el interés compuesto. Contenido informativo, no es consejo financiero. ¿A qué edad empezaste a ahorrar? Te leo en comentarios 👇",
 tags=["interescompuesto", "ahorro", "inversion", "educacionfinanciera", "finanzas", "libertadfinanciera", "bolsa", "largoplazo", "dinero", "4lphamarkets"],
 p=dict(kicker="INTERÉS COMPUESTO", cifra="105.000", cifra_unidad="EJEMPLO ILUSTRATIVO", pregunta="¿Pronto o *mucho*?", sub="Ahorrar <b>10 años</b> puede superar a ahorrar <b>30</b>.",
  antes=dict(t="LUIS · 30 AÑOS", v="~94.000 €"), hoy=dict(t="ANA · 10 AÑOS", v="~105.000 €"), versus_pie="EMPEZAR PRONTO GANA", icono="clock", pie_icono="INTERÉS COMPUESTO", frase="El tiempo pesa más que la cantidad",
  veredicto=dict(pre1="¿QUIÉN GANA", pre2="MÁS?", centro="ANA", etq="EJEMPLO", nota_etq="AÑOS", nota="10 vs 30", lat=["LUIS", "TIEMPO"]),
  barras=dict(tit="¿QUIÉN GANA?", sub="CAPITAL A LOS 40 AÑOS (€)", items=[dict(n="LUIS", s="30 AÑOS", v=94000, claro=True), dict(n="ANA", s="10 AÑOS", v=105000)], nota="* ILUSTRATIVO · 7% ANUAL"),
  movil=dict(dia="lunes, 1 de enero", hora="9:00", notifs=[dict(app="AHORRO", t="1.000 € aportados", s="Primer año de Ana", rojo=False), dict(app="INTERÉS COMPUESTO", cuando="40 años", t="~105.000 €", s="Con solo 10 años de aportes")], cierre1="¿EMPIEZAS", cierre2="PRONTO?"),
  ticket=dict(tit_rojo="EJEMPLO ILUSTRATIVO", recibo="SIMULACIÓN", filas=[["ANA", "10 AÑOS · 10.000 €"], ["LUIS", "30 AÑOS · 30.000 €"], ["RENTA", "7% ANUAL"], ["A LOS 40", "105K VS 94K"]], gran="105.000", unidad="€", gran_sub="Ana, a los 40 años", sello="ILUSTRATIVO", banda="INTERÉS COMPUESTO", fs=100)))

V[33] = dict(slug="atemporal_33_diversificacion_enron", audio="v33", frases=[
 "*Enron* fue una de las mayores empresas de EEUU... y en *2001* quebró.",
 "Su acción llegó a rondar los *90 dólares* en 2000.",
 "Un año después, valía *casi cero*.",
 "Miles de empleados tenían buena parte de sus ahorros en *acciones de su propia empresa*.",
 "Lo perdieron casi *todo*.",
 "Moraleja: no pongas *todos los huevos* en la misma cesta."],
 escenas=[
  sc([0], "ENRON · 2001", [ic('bank', 380), st('QUIEBRA · 2001', 'red', 110, 920, 0.8)], 'red'),
  sc([1], "~90 $ · 2000", [odo('90', ' $', 190, 780, 0.5, '#34F5B0'), ic('up', 260, None, 340, 0.1)], 'green'),
  sc([2], "CASI CERO", [ic('down', 380), st('CASI 0 $', 'red', 130, 920, 0.8)], 'red'),
  sc([3], "AHORROS EN UNA", [ic('warning', 380), st('TODO EN SU EMPRESA', 'gold', 84, 930, 0.8)]),
  sc([4], "LO PERDIERON", [ic('skull', 380), st('CASI TODO', 'red', 130, 920, 0.8)], 'red'),
  sc([5], "DIVERSIFICA", [ic('scales', 400), st('NO UNA SOLA ACCIÓN', 'white', 84, 940, 0.9)])],
 titulo="Diversificación: por qué no poner todo en una sola acción (el caso Enron)",
 desc="Enron fue una de las mayores empresas de EEUU... y en 2001 quebró 💥\n\nSu acción llegó a rondar los 90 dólares en 2000 y un año después valía casi cero. Muchos empleados tenían buena parte de sus ahorros en acciones de su propia empresa y lo perdieron casi todo.\n\nMoraleja: no pongas todos los huevos en la misma cesta. Contenido informativo, no es consejo financiero. ¿Cuántas posiciones tiene tu cartera? Te leo en comentarios 👇",
 tags=["enron", "diversificacion", "bolsa", "inversion", "quiebra", "wallstreet", "riesgo", "carteras", "finanzas", "4lphamarkets"],
 p=dict(kicker="DIVERSIFICACIÓN", cifra="~90 → 0", cifra_unidad="LA ACCIÓN DE ENRON", pregunta="¿Todo en *una* acción?", sub="<b>Enron</b> quebró en <b>2001</b> y su acción cayó a casi cero.",
  antes=dict(t="ENRON · 2000", v="~90 $"), hoy=dict(t="ENRON · 2001", v="CASI 0 $"), versus_pie="EL RIESGO DE UNA SOLA ACCIÓN", icono="down", pie_icono="DIVERSIFICACIÓN", frase="No pongas todos los huevos en la misma cesta",
  veredicto=dict(pre1="¿TODO EN UNA", pre2="ACCIÓN?", centro="ENRON", etq="LECCIÓN", nota_etq="QUIEBRA", nota="2001", lat=["DIVERSIFICA", "RIESGO"]),
  barras=dict(tit="EL DESPLOME", sub="ACCIÓN DE *ENRON* ($)", items=[dict(n="AÑO 2000", s="PICO", v=90), dict(n="AÑO 2001", s="QUIEBRA", v=1, claro=True)], nota="* VALORES APROXIMADOS"),
  movil=dict(dia="domingo, 2 de diciembre de 2001", hora="9:00", notifs=[dict(app="NOTICIAS", t="ENRON QUIEBRA", s="Se acoge al Capítulo 11", rojo=True), dict(app="AHORROS", cuando="ahora", t="Empleados afectados", s="Con ahorros en sus propias acciones", rojo=True)], cierre1="¿TODO EN", cierre2="UNA CESTA?"),
  ticket=dict(tit_rojo="CASO ENRON", recibo="CRISIS", filas=[["EMPRESA", "ENRON"], ["PICO", "~90 $ · 2000"], ["QUIEBRA", "DIC 2001"], ["LECCIÓN", "DIVERSIFICAR"]], gran="2001", unidad="", gran_sub="quiebra de Enron", sello="QUEBRÓ", banda="ENRON · 2001", fs=110)))

V[34] = dict(slug="atemporal_34_que_es_el_per", audio="v34", frases=[
 "¿Cómo sabes si una acción está *cara* o *barata*?",
 "Una pista es el *PER*: el *precio* dividido entre el *beneficio por acción*.",
 "Si una acción vale *100* y gana *5* por acción, su PER es *20*.",
 "Un PER *alto* suele indicar expectativas de crecimiento; uno *bajo*, que el mercado espera menos.",
 "Pero ^ojo^: cada *sector* tiene su nivel normal, y los beneficios pueden *engañar*.",
 "El PER es *una herramienta*, no una respuesta."],
 escenas=[
  sc([0], "¿CARA O BARATA?", [ic('question', 380), st('¿CARA O BARATA?', 'gold', 100, 920, 0.8)]),
  sc([1], "PER = P / B", [ic('doc', 360), st('PRECIO ÷ BENEFICIO', 'gold', 90, 920, 0.8)]),
  sc([2], "100 ÷ 5 = 20", [odo('20', ' PER', 200, 780, 0.5, '#FFD54A'), st('EJEMPLO', 'white', 80, 980, 1.2)]),
  sc([3], "ALTO O BAJO", [vs(dict(label="PER ALTO", value="CRECER", tone="y"), dict(label="PER BAJO", value="MENOS", tone="g"), 700, 0.5)]),
  sc([4], "OJO", [ic('warning', 400), st('DEPENDE DEL SECTOR', 'white', 84, 940, 0.9)]),
  sc([5], "SOLO UNA PISTA", [ic('eye', 400), st('NO ES LA RESPUESTA', 'gold', 90, 940, 0.8)])],
 titulo="Qué es el PER (P/E) y cómo saber si una acción está cara o barata",
 desc="¿Cómo sabes si una acción está cara o barata? 🔍\n\nUna pista es el PER (P/E): el precio dividido entre el beneficio por acción. Si una acción vale 100 y gana 5 por acción, su PER es 20 (ejemplo ilustrativo). Un PER alto suele reflejar expectativas de crecimiento y uno bajo, menos; pero cada sector tiene su nivel normal y los beneficios pueden engañar.\n\nEl PER es una herramienta, no una respuesta. Contenido informativo, no es consejo financiero. ¿Qué métrica miras tú? Te leo en comentarios 👇",
 tags=["per", "pe", "valoracion", "bolsa", "acciones", "inversion", "analisisfundamental", "finanzas", "wallstreet", "4lphamarkets"],
 p=dict(kicker="PER · P/E", cifra="PER", cifra_unidad="PRECIO ÷ BENEFICIO", pregunta="¿Acción *cara* o barata?", sub="El <b>PER</b> divide el <b>precio</b> entre el <b>beneficio</b> por acción.",
  antes=dict(t="PRECIO", v="100 $"), hoy=dict(t="BENEFICIO", v="5 $"), versus_pie="100 ÷ 5 = PER 20", icono="scales", pie_icono="QUÉ ES EL PER", frase="El PER es una pista, no una respuesta",
  veredicto=dict(pre1="¿CARA O", pre2="BARATA?", centro="PER", etq="MÉTRICA", nota_etq="EJEMPLO", nota="100÷5=20", lat=["SECTOR", "BENEFICIOS"]),
  barras=dict(tit="EJEMPLO", sub="PER *ILUSTRATIVO*", items=[dict(n="EMPRESA A", s="PRECIO 50", v=10, claro=True), dict(n="EMPRESA B", s="PRECIO 100", v=20)], nota="* ILUSTRATIVO · BENEFICIO 5 $"),
  movil=dict(dia="lunes, 9 de marzo", hora="9:30", notifs=[dict(app="BOLSA", t="Acción a 100 $", s="Beneficio por acción: 5 $", rojo=False), dict(app="ANÁLISIS", cuando="ahora", t="PER = 20", s="Compáralo con su sector")], cierre1="¿CARA O", cierre2="BARATA?"),
  ticket=dict(tit_rojo="CÓMO LEER EL PER", recibo="FÓRMULA", filas=[["PRECIO", "100 $"], ["BENEFICIO/ACC.", "5 $"], ["PER", "100 ÷ 5 = 20"], ["OJO", "COMPARA SECTOR"]], gran="20", unidad="PER", gran_sub="ejemplo ilustrativo", sello="PISTA", banda="PER · P/E", fs=120)))

V[35] = dict(slug="atemporal_35_dividendos_aristocrats", audio="v35", frases=[
 "Hay empresas que te *pagan* solo por tener sus acciones.",
 "Es el *dividendo*: una parte del beneficio que reparten a sus accionistas.",
 "Y existe un club selecto: los *Dividend Aristocrats*.",
 "Son empresas del *S&P 500* que llevan al menos *25 años seguidos* subiendo su dividendo.",
 "Es una señal de *solidez*, pero ^no es garantía^: un dividendo se puede recortar.",
 "Un dividendo es *un reparto*, no un regalo."],
 escenas=[
  sc([0, 1], "DIVIDENDOS", [ic('money', 380), st('PARTE DEL BENEFICIO', 'green', 90, 920, 0.8)], 'green'),
  sc([2], "ARISTOCRATS", [ic('trophy', 400), st('DIVIDEND ARISTOCRATS', 'gold', 84, 930, 0.8)]),
  sc([3], "25 AÑOS", [odo('25', ' AÑOS', 200, 780, 0.5, '#FFD54A'), st('SUBIENDO DIVIDENDO', 'gold', 84, 990, 1.2)]),
  sc([4], "NO ES GARANTÍA", [ic('shield', 380), st('SE PUEDE RECORTAR', 'red', 90, 930, 0.9)]),
  sc([5], "UN REPARTO", [ic('scales', 400), st('NO ES UN REGALO', 'white', 90, 940, 0.9)])],
 titulo="Dividendos: qué son y qué son los Dividend Aristocrats",
 desc="Hay empresas que te pagan solo por tener sus acciones 💸\n\nEl dividendo es una parte del beneficio que reparten a sus accionistas. Los Dividend Aristocrats son empresas del S&P 500 que llevan al menos 25 años seguidos subiendo su dividendo: una señal de solidez, pero no una garantía, porque un dividendo se puede recortar.\n\nUn dividendo es un reparto, no un regalo. Contenido informativo, no es consejo financiero. ¿Inviertes en dividendos? Te leo en comentarios 👇",
 tags=["dividendos", "dividendaristocrats", "sp500", "bolsa", "inversion", "rentaspasiva", "acciones", "finanzas", "wallstreet", "4lphamarkets"],
 p=dict(kicker="DIVIDENDOS", cifra="25 AÑOS", cifra_unidad="SUBIENDO EL DIVIDENDO", pregunta="¿Qué es un *dividendo*?", sub="Los <b>Aristocrats</b> del <b>S&P 500</b> suben dividendo <b>25 años</b> seguidos.",
  antes=dict(t="DIVIDENDO", v="REPARTO"), hoy=dict(t="ARISTOCRATS", v="25+ AÑOS"), versus_pie="CLUB DE 25 AÑOS", icono="trophy", pie_icono="DIVIDENDOS", frase="Un dividendo es un reparto, no un regalo",
  veredicto=dict(pre1="¿EMPRESAS QUE", pre2="PAGAN?", centro="ARISTOCRATS", etq="CLUB", nota_etq="MÍNIMO", nota="25 AÑOS", lat=["S&P 500", "SOLIDEZ"]),
  barras=dict(tit="EL CRITERIO", sub="AÑOS *SUBIENDO* DIVIDENDO", items=[dict(n="EMPRESA NORMAL", s="CUALQUIERA", v=1, claro=True), dict(n="ARISTOCRAT", s="MÍNIMO", v=25)], nota="* ILUSTRATIVO"),
  movil=dict(dia="viernes, 15 de marzo", hora="10:00", notifs=[dict(app="BROKER", t="Dividendo cobrado", s="Parte del beneficio de la empresa", rojo=False), dict(app="S&P 500", cuando="ahora", t="Aristocrat", s="25+ años subiendo dividendo")], cierre1="¿REPARTO O", cierre2="REGALO?"),
  ticket=dict(tit_rojo="DIVIDEND ARISTOCRATS", recibo="CRITERIO", filas=[["ÍNDICE", "S&P 500"], ["REQUISITO", "25+ AÑOS"], ["QUÉ SUBE", "EL DIVIDENDO"], ["GARANTÍA", "NINGUNA"]], gran="25", unidad="AÑOS", gran_sub="subiendo el dividendo", sello="ARISTOCRAT", banda="DIVIDENDOS", fs=120)))
