"""Datos atemporales bolsa EEUU (vídeos 21-25)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atemporales_data import ic, st, co, rain, odo, vs, logo, sc

V = {}

V[21] = dict(slug="atemporal_21_que_es_el_sp500", audio="v21", frases=[
 "Si solo pudieras mirar *un número* de la bolsa, sería este.",
 "El *S&P 500* agrupa a unas *500 grandes empresas* de Estados Unidos.",
 "Y está ponderado por *capitalización*: cuanto más vale una empresa, más pesa en el índice.",
 "Por eso las *gigantes* mueven el índice más que las pequeñas.",
 "Es el termómetro de la economía de EEUU y la *referencia* con la que se comparan los fondos.",
 "Cuando alguien dice «la bolsa ha subido», casi siempre habla de él."],
 escenas=[
  sc([0], "UN SOLO NÚMERO", [ic('eye', 380), st('EL TERMÓMETRO', 'gold', 100, 930, 0.8)]),
  sc([1], "S&P 500", [ic('bank', 360), odo('500', ' EMPRESAS', 150, 780, 0.5), st('GRANDES DE EEUU', 'white', 80, 1010, 1.6)]),
  sc([2], "POR CAPITALIZACIÓN", [ic('scales', 380), st('MÁS VALE, MÁS PESA', 'gold', 90, 930, 0.8)]),
  sc([3], "LAS GIGANTES", [co('usd', 340, None, 330, 0.1, 'spin'), st('MANDAN LAS GRANDES', 'green', 86, 920, 0.9)], 'green'),
  sc([4], "REFERENCIA", [ic('trophy', 380), st('EL ÍNDICE DE REFERENCIA', 'gold', 84, 930, 0.8)]),
  sc([5], "LA BOLSA", [ic('up', 380), st('«LA BOLSA HA SUBIDO»', 'white', 80, 930, 0.8)], 'green')],
 titulo="Qué es el S&P 500 y por qué es el índice de referencia de la bolsa",
 desc="Si solo pudieras mirar un número de la bolsa, sería este 📈\n\nEl S&P 500 agrupa a unas 500 grandes empresas de Estados Unidos y está ponderado por capitalización: cuanto más vale una empresa, más pesa en el índice. Por eso las gigantes mueven el índice más que las pequeñas. Es la referencia con la que se comparan la mayoría de fondos.\n\nCuando alguien dice «la bolsa ha subido», casi siempre habla de él. ¿Sigues tú el S&P 500? Te leo en comentarios 👇",
 tags=["sp500", "bolsa", "indices", "wallstreet", "inversion", "acciones", "bolsaeeuu", "finanzas", "educacionfinanciera", "4lphamarkets"],
 p=dict(kicker="S&P 500", cifra="500", cifra_unidad="GRANDES EMPRESAS DE EEUU", pregunta="¿Qué es el *S&P 500*?", sub="Unas <b>500 grandes empresas</b> ponderadas por <b>capitalización</b>.",
  antes=dict(t="EMPRESA PEQUEÑA", v="PESA POCO"), hoy=dict(t="EMPRESA GIGANTE", v="PESA MUCHO"), versus_pie="MÁS VALE, MÁS PESA", icono="bank", pie_icono="S&P 500 · REFERENCIA", frase="El índice de referencia de la bolsa",
  veredicto=dict(pre1="¿EL ÍNDICE", pre2="DE REFERENCIA?", centro="S&P 500", etq="VEREDICTO", nota_etq="EMPRESAS", nota="~500", lat=["DOW", "NASDAQ"]),
  barras=dict(tit="¿CUÁNTAS?", sub="EMPRESAS EN *CADA ÍNDICE*", items=[dict(n="DOW", s="30", v=30, claro=True), dict(n="NASDAQ-100", s="100", v=100, claro=True), dict(n="S&P 500", s="~500", v=500)], nota="* NÚMERO APROXIMADO DE EMPRESAS"),
  movil=dict(dia="lunes, 9 de marzo", hora="9:41", notifs=[dict(app="BOLSA", t="WALL STREET ABRE", s="El S&P 500 marca el ritmo de la sesión", rojo=False), dict(app="FONDOS", cuando="hace 2 min", t="Referencia", s="Se comparan con el S&P 500")], cierre1="¿EL TERMÓMETRO", cierre2="DE LA BOLSA?"),
  ticket=dict(tit_rojo="EL ÍNDICE DE REFERENCIA", recibo="S&P 500", filas=[["EMPRESAS", "~500"], ["PAÍS", "EEUU"], ["PONDERACIÓN", "CAPITALIZ."], ["FUNCIÓN", "REFERENCIA"]], gran="500", unidad="", gran_sub="grandes empresas", sello="REFERENCIA", banda="S&P 500 · EEUU", fs=110)))

V[22] = dict(slug="atemporal_22_nasdaq_dow_sp500", audio="v22", frases=[
 "Dow Jones, Nasdaq y S&P 500: *tres índices*, tres formas de medir la bolsa.",
 "El *Dow Jones* solo tiene *30 empresas* y está ponderado por *precio* de la acción.",
 "El *S&P 500* recoge unas *500* y pondera por *capitalización*.",
 "El *Nasdaq Composite* incluye miles de valores, y el *Nasdaq-100* reúne a las *100 mayores* no financieras.",
 "Por eso el Nasdaq pesa tanto en *tecnología*.",
 "No miden lo mismo: elige bien *cuál* estás mirando."],
 escenas=[
  sc([0], "3 ÍNDICES", [ic('scales', 380), st('DOW · NASDAQ · S&P', 'gold', 90, 930, 0.8)]),
  sc([1], "DOW JONES", [ic('bank', 340), odo('30', ' EMPRESAS', 160, 780, 0.5), st('PONDERADO POR PRECIO', 'white', 70, 1010, 1.6)]),
  sc([2], "S&P 500", [odo('500', ' EMPRESAS', 160, 640, 0.4), st('POR CAPITALIZACIÓN', 'gold', 84, 900, 1.0)]),
  sc([3], "NASDAQ", [ic('bolt', 360), st('NASDAQ-100: 100', 'green', 100, 930, 0.8)], 'green'),
  sc([4], "TECNOLOGÍA", [ic('rocket', 380), st('PESO TECNOLÓGICO', 'green', 90, 930, 0.8)], 'green'),
  sc([5], "NO ES LO MISMO", [ic('question', 380), st('¿CUÁL MIRAS?', 'white', 110, 930, 0.8)])],
 titulo="Nasdaq vs Dow Jones vs S&P 500: qué mide cada índice",
 desc="Dow Jones, Nasdaq y S&P 500: tres índices, tres formas de medir la bolsa 📊\n\nEl Dow Jones solo tiene 30 empresas y pondera por precio de la acción. El S&P 500 recoge unas 500 y pondera por capitalización. El Nasdaq Composite incluye miles de valores y el Nasdaq-100 reúne a las 100 mayores no financieras, de ahí su peso en tecnología.\n\nNo miden lo mismo. ¿Cuál sueles mirar tú? Te leo en comentarios 👇",
 tags=["nasdaq", "dowjones", "sp500", "indices", "bolsa", "wallstreet", "tecnologia", "inversion", "finanzas", "4lphamarkets"],
 p=dict(kicker="ÍNDICES EEUU", cifra="30·500·100", cifra_unidad="DOW · S&P · NASDAQ-100", pregunta="¿Qué mide *cada índice*?", sub="<b>Dow</b>, <b>S&P 500</b> y <b>Nasdaq</b>: tres formas de ver la bolsa.",
  antes=dict(t="DOW JONES", v="30 EMPRESAS"), hoy=dict(t="S&P 500", v="~500"), versus_pie="NO MIDEN LO MISMO", icono="scales", pie_icono="DOW · NASDAQ · S&P", frase="Tres índices, tres formas de medir",
  veredicto=dict(pre1="¿CUÁL MIDE", pre2="MEJOR LA BOLSA?", centro="S&P 500", etq="AMPLIO", nota_etq="DOW", nota="30", lat=["DOW", "NASDAQ"]),
  barras=dict(tit="¿CUÁNTAS?", sub="EMPRESAS EN *CADA ÍNDICE*", items=[dict(n="DOW", s="30", v=30, claro=True), dict(n="NASDAQ-100", s="100", v=100, claro=True), dict(n="S&P 500", s="~500", v=500)], nota="* NÚMERO APROXIMADO DE EMPRESAS"),
  movil=dict(dia="martes, 10 de marzo", hora="9:41", notifs=[dict(app="MERCADOS", t="CIERRE EN WALL STREET", s="Dow, S&P 500 y Nasdaq, cada uno a su ritmo", rojo=False), dict(app="NASDAQ", cuando="hace 2 min", t="Tecnología", s="Pesa mucho en el Nasdaq-100")], cierre1="¿CUÁL ESTÁS", cierre2="MIRANDO?"),
  ticket=dict(tit_rojo="TRES FORMAS DE MEDIR", recibo="ÍNDICES", filas=[["DOW", "30 · PRECIO"], ["S&P 500", "~500 · CAPITALIZ."], ["NASDAQ-100", "100 NO FINANC."], ["NASDAQ COMP.", "MILES"]], gran="3", unidad="", gran_sub="índices, 3 métodos", sello="DISTINTOS", banda="DOW · S&P · NASDAQ", fs=110)))

V[23] = dict(slug="atemporal_23_reserva_federal", audio="v23", frases=[
 "Una reunión de *ocho veces al año* puede mover todas las bolsas del mundo.",
 "Es la *Reserva Federal*, el banco central de Estados Unidos, fundada en *1913*.",
 "Tiene un *mandato dual*: empleo máximo y precios estables.",
 "Su herramienta estrella es el *tipo de interés de referencia*, que marca el precio del dinero.",
 "Y como el dólar es la *moneda de reserva* del mundo, lo que decide la Fed salpica a todos los mercados.",
 "Por eso los inversores le dedican tanta *atención*."],
 escenas=[
  sc([0], "LA REUNIÓN", [ic('clock', 380), odo('8', ' AL AÑO', 170, 800, 0.6, '#FFD54A'), st('REUNIONES CLAVE', 'gold', 80, 1040, 1.6)]),
  sc([1], "LA FED · 1913", [ic('bank', 380), st('FUNDADA EN 1913', 'gold', 100, 930, 0.8)]),
  sc([2], "MANDATO DUAL", [ic('scales', 380), st('EMPLEO + PRECIOS', 'white', 90, 930, 0.8)]),
  sc([3], "TIPO DE INTERÉS", [co('usd', 340, None, 330, 0.1, 'spin'), st('EL PRECIO DEL DINERO', 'gold', 84, 920, 0.9)]),
  sc([4], "EL DÓLAR MANDA", [rain('usd', 20, 'down'), ic('shield', 340), st('MONEDA DE RESERVA', 'white', 84, 930, 0.9)]),
  sc([5], "ATENCIÓN", [ic('eye', 400), st('TODOS MIRAN A LA FED', 'gold', 84, 940, 0.8)])],
 titulo="Qué es la Reserva Federal y por qué mueve todos los mercados",
 desc="Una reunión de ocho veces al año puede mover todas las bolsas del mundo 🏦\n\nEs la Reserva Federal, el banco central de Estados Unidos, fundada en 1913. Tiene un mandato dual (empleo máximo y precios estables) y su herramienta estrella es el tipo de interés de referencia. Como el dólar es la moneda de reserva del mundo, lo que decide la Fed salpica a todos los mercados.\n\nPor eso los inversores le dedican tanta atención. ¿Sigues tú sus reuniones? Te leo en comentarios 👇",
 tags=["reservafederal", "fed", "tiposdeinteres", "bancocentral", "dolar", "bolsa", "economia", "inversion", "finanzas", "4lphamarkets"],
 p=dict(kicker="LA FED", cifra="1913", cifra_unidad="AÑO DE FUNDACIÓN", pregunta="¿Por qué manda *la Fed*?", sub="El <b>banco central de EEUU</b> fija el precio del <b>dinero</b>.",
  antes=dict(t="FUNDADA EN", v="1913"), hoy=dict(t="REUNIONES AL AÑO", v="8"), versus_pie="EL BANCO CENTRAL DE EEUU", icono="bank", pie_icono="RESERVA FEDERAL", frase="Una reunión mueve todas las bolsas",
  veredicto=dict(pre1="¿QUIÉN FIJA EL", pre2="PRECIO DEL DINERO?", centro="LA FED", etq="VEREDICTO", nota_etq="DESDE", nota="1913", lat=["EMPLEO", "PRECIOS"]),
  barras=dict(tit="¿CADA CUÁNTO?", sub="REUNIONES *DE LA FED* (AÑO)", items=[dict(n="TRIMESTRES", s="4", v=4, claro=True), dict(n="REUNIONES", s="8", v=8)], nota="* ILUSTRATIVO · 8 REUNIONES PROGRAMADAS AL AÑO"),
  movil=dict(dia="martes, 23 de diciembre de 1913", hora="9:41", notifs=[dict(app="HISTORIA", t="NACE LA FED", s="Se firma la Ley de la Reserva Federal", rojo=False), dict(app="EEUU", cuando="hace 2 min", t="Banco central", s="Empleo máximo y precios estables")], cierre1="¿QUIÉN MANDA", cierre2="EN LOS MERCADOS?"),
  ticket=dict(tit_rojo="EL BANCO CENTRAL DE EEUU", recibo="LA FED", filas=[["FUNDACIÓN", "1913"], ["MANDATO", "DUAL"], ["HERRAMIENTA", "TIPO DE INTERÉS"], ["REUNIONES", "8 AL AÑO"]], gran="1913", unidad="", gran_sub="nace la Reserva Federal", sello="BANCO CENTRAL", banda="RESERVA FEDERAL · EEUU", fs=110)))

V[24] = dict(slug="atemporal_24_tipos_interes_acciones", audio="v24", frases=[
 "¿Por qué las bolsas se *asustan* cuando suben los tipos de interés?",
 "Porque el dinero se vuelve *más caro*: a empresas y familias les cuesta más endeudarse.",
 "Además, los *bonos* pagan más, y las acciones tienen más competencia.",
 "Y las empresas que valen por *beneficios futuros*, como la tecnología, sufren más.",
 "Cuando los tipos *bajan*, ocurre justo lo contrario: financiarse es más barato y la bolsa suele respirar.",
 "No es una regla exacta, pero *explica* muchos movimientos."],
 escenas=[
  sc([0], "TIPOS SUBEN", [ic('up', 380), st('¿POR QUÉ SE ASUSTA?', 'red', 90, 930, 0.8)], 'red'),
  sc([1], "DINERO + CARO", [ic('money', 380), st('ENDEUDARSE CUESTA MÁS', 'red', 80, 930, 0.8)], 'red'),
  sc([2], "BONOS", [ic('doc', 360), st('LOS BONOS PAGAN MÁS', 'gold', 84, 930, 0.8)]),
  sc([3], "TECNOLOGÍA", [ic('bolt', 360), st('BENEFICIOS FUTUROS', 'red', 86, 930, 0.8)], 'red'),
  sc([4], "TIPOS BAJAN", [ic('down', 380), st('BOLSA RESPIRA', 'green', 100, 930, 0.8)], 'green'),
  sc([5], "NO ES EXACTO", [ic('scales', 380), st('EXPLICA, NO PREDICE', 'white', 80, 930, 0.8)])],
 titulo="Tipos de interés: por qué su subida o bajada cambia el precio de las acciones",
 desc="¿Por qué las bolsas se asustan cuando suben los tipos de interés? 📉\n\nPorque el dinero se vuelve más caro, los bonos pagan más y las acciones tienen más competencia; además, las empresas que valen por beneficios futuros, como la tecnología, sufren más. Cuando los tipos bajan ocurre lo contrario. No es una regla exacta, pero explica muchos movimientos. Contenido educativo, no consejo financiero.\n\n¿Qué efecto crees que pesa más? Te leo en comentarios 👇",
 tags=["tiposdeinteres", "fed", "bolsa", "acciones", "bonos", "inversion", "economia", "educacionfinanciera", "finanzas", "4lphamarkets"],
 p=dict(kicker="TIPOS DE INTERÉS", cifra="TIPOS ↑", cifra_unidad="ACCIONES ↓ (A MENUDO)", pregunta="¿Por qué *caen* las bolsas?", sub="Si <b>suben los tipos</b>, el dinero es más caro y los <b>bonos</b> compiten.",
  antes=dict(t="TIPOS SUBEN", v="BOLSA SUFRE"), hoy=dict(t="TIPOS BAJAN", v="BOLSA RESPIRA"), versus_pie="NO ES UNA REGLA EXACTA", icono="up", pie_icono="TIPOS DE INTERÉS", frase="Dinero más caro, acciones más presionadas",
  veredicto=dict(pre1="¿SUBEN LOS TIPOS,", pre2="SUFRE LA BOLSA?", centro="A MENUDO", etq="VEREDICTO", nota_etq="EFECTO", nota="DINERO +CARO", lat=["BONOS", "TECNOLOGÍA"]),
  barras=dict(tit="¿QUÉ PESA?", sub="EFECTOS *DE SUBIR TIPOS* (1-10)", items=[dict(n="DEUDA", s="+CARA", v=6, claro=True), dict(n="BONOS", s="COMPITEN", v=7, claro=True), dict(n="TECNOLOGÍA", s="SUFRE", v=9)], nota="* ILUSTRATIVO · ESCALA 1-10"),
  movil=dict(dia="miércoles, 18 de marzo", hora="9:41", notifs=[dict(app="BANCOS CENTRALES", t="SUBEN LOS TIPOS", s="El dinero se encarece", rojo=True), dict(app="BOLSA", cuando="hace 2 min", t="Nervios", s="La tecnología es la más sensible")], cierre1="¿DINERO CARO,", cierre2="BOLSA BAJA?"),
  ticket=dict(tit_rojo="SUBEN LOS TIPOS", recibo="EFECTOS", filas=[["DEUDA", "MÁS CARA"], ["BONOS", "PAGAN MÁS"], ["TECNOLOGÍA", "SUFRE MÁS"], ["SI BAJAN", "AL REVÉS"]], gran="↑ TIPOS", unidad="", gran_sub="acciones bajo presión", sello="A MENUDO", banda="TIPOS · ACCIONES", fs=90)))

V[25] = dict(slug="atemporal_25_inflacion_ipc", audio="v25", frases=[
 "Un solo dato puede *hundir* o disparar la bolsa en minutos: la *inflación*.",
 "Se mide con el *IPC*, el índice de precios al consumo: cuánto sube una cesta de productos y servicios.",
 "La Reserva Federal busca una inflación del *2 %* anual.",
 "En junio de 2022 alcanzó en EEUU un *9,1 %*, el nivel más alto en unos *40 años*.",
 "Si la inflación sorprende al alza, el mercado teme *más subidas de tipos*.",
 "Por eso cada dato del IPC se espera con *tanta tensión*."],
 escenas=[
  sc([0], "LA INFLACIÓN", [ic('bomb', 380), st('UN DATO MUEVE TODO', 'red', 86, 930, 0.8)], 'red'),
  sc([1], "IPC", [ic('doc', 360), st('LA CESTA DE PRECIOS', 'gold', 90, 930, 0.8)]),
  sc([2], "OBJETIVO 2 %", [odo('2', ' %', 220, 700, 0.5, '#34F5B0'), st('OBJETIVO DE LA FED', 'gold', 86, 1000, 1.4)]),
  sc([3], "JUNIO 2022", [odo('9,1', ' %', 220, 700, 0.5, '#ff4d5a'), st('MÁXIMO EN ~40 AÑOS', 'red', 86, 1000, 1.4)], 'red'),
  sc([4], "MÁS TIPOS", [ic('warning', 380), st('SORPRESA AL ALZA', 'red', 90, 930, 0.8)], 'red'),
  sc([5], "TENSIÓN", [ic('eye', 400), st('CADA DATO IMPORTA', 'white', 90, 940, 0.8)])],
 titulo="Qué es la inflación (IPC) y por qué el mercado reacciona a cada dato",
 desc="Un solo dato puede hundir o disparar la bolsa en minutos: la inflación 🔥\n\nSe mide con el IPC, el índice de precios al consumo. La Reserva Federal busca una inflación del 2 % anual; en junio de 2022 alcanzó en EEUU un 9,1 %, el nivel más alto en unos 40 años. Si sorprende al alza, el mercado teme más subidas de tipos.\n\nPor eso cada dato del IPC se espera con tanta tensión. ¿Lo sigues tú? Te leo en comentarios 👇",
 tags=["inflacion", "ipc", "reservafederal", "fed", "tiposdeinteres", "bolsa", "economia", "educacionfinanciera", "finanzas", "4lphamarkets"],
 p=dict(kicker="INFLACIÓN · IPC", cifra="9,1 %", cifra_unidad="IPC EEUU · JUNIO 2022", pregunta="¿Por qué importa *el IPC*?", sub="La <b>Fed</b> busca un <b>2 %</b>; en 2022 llegó al <b>9,1 %</b>.",
  antes=dict(t="OBJETIVO DE LA FED", v="2 %"), hoy=dict(t="PICO · JUNIO 2022", v="9,1 %"), versus_pie="EL IPC MUEVE LA BOLSA", icono="warning", pie_icono="INFLACIÓN · IPC", frase="Un dato mueve toda la bolsa",
  veredicto=dict(pre1="¿SUBIÓ", pre2="DEMASIADO?", centro="9,1 %", etq="JUNIO 2022", nota_etq="OBJETIVO", nota="2 %", lat=["IPC", "FED"]),
  barras=dict(tit="¿CUÁNTO?", sub="INFLACIÓN *EEUU* (%)", items=[dict(n="OBJETIVO", s="FED", v=2, claro=True), dict(n="PICO", s="JUN 2022", v=9.1)], nota="* IPC INTERANUAL"),
  movil=dict(dia="miércoles, 13 de julio de 2022", hora="9:41", notifs=[dict(app="IPC EEUU", t="INFLACIÓN 9,1 %", s="El dato de junio, el más alto en unos 40 años", rojo=True), dict(app="MERCADOS", cuando="hace 2 min", t="Temor a tipos", s="El mercado teme más subidas")], cierre1="¿QUÉ DIRÁ", cierre2="EL PRÓXIMO IPC?"),
  ticket=dict(tit_rojo="EL PICO DE LA INFLACIÓN", recibo="IPC EEUU", filas=[["OBJETIVO FED", "2 %"], ["PICO", "9,1 %"], ["FECHA", "JUN 2022"], ["MÁXIMO EN", "~40 AÑOS"]], gran="9,1", unidad="%", gran_sub="inflación en junio de 2022", sello="PICO", banda="IPC · EEUU", fs=110)))
