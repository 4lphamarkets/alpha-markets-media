"""Datos atemporales lote B (vídeos 16-20)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atemporales_data import ic, st, co, rain, odo, vs, logo, sc

V = {}

V[16] = dict(slug="atemporal_16_etf_bitcoin_aprobacion", audio="v16", frases=[
 "Un *ETF de bitcoin* te deja invertir sin guardar ni *una sola clave*.",
 "Es un fondo que se negocia en bolsa como una acción y sigue el *precio de bitcoin*.",
 "El *10 de enero de 2024*, la SEC aprobó los primeros ETF de bitcoin al contado en *EEUU*.",
 "Desde entonces, cualquiera puede comprarlos desde su *bróker de siempre*.",
 "Fue un hito de *legitimidad*: Wall Street abría la puerta a bitcoin.",
 "Eso sí, el ETF sube y #baja# igual que bitcoin."],
 escenas=[
  sc([0], "ETF DE BITCOIN", [co('btc', 340, None, 330, 0.1, 'spin'), st('SIN CLAVES', 'gold', 120, 930, 0.9)]),
  sc([1], "FONDO EN BOLSA", [ic('bank', 400), st('COTIZA COMO UNA ACCIÓN', 'white', 76, 930, 0.9)]),
  sc([2], "10 ENE 2024", [ic('doc', 360), st('SEC APRUEBA', 'green', 120, 900, 0.8), st('EEUU · AL CONTADO', 'gold', 70, 1080, 2.0, 2)], 'green'),
  sc([3], "TU BRÓKER", [ic('bolt', 380), st('DESDE TU BRÓKER', 'white', 100, 930, 0.8)]),
  sc([4], "LEGITIMIDAD", [ic('trophy', 400), st('WALL STREET ENTRA', 'gold', 96, 930, 0.8)], 'green'),
  sc([5], "RIESGO", [ic('down', 380), st('TAMBIÉN BAJA', 'red', 110, 930, 0.8)], 'red')],
 titulo="Qué es un ETF de Bitcoin y por qué su aprobación fue histórica",
 desc="Un ETF de bitcoin te deja invertir sin guardar ni una sola clave 🏦\n\nEs un fondo que se negocia en bolsa como una acción y sigue el precio de bitcoin. El 10 de enero de 2024, la SEC aprobó los primeros ETF de bitcoin al contado en EEUU: un hito de legitimidad que abrió la puerta a fondos y particulares. Eso sí, sube y baja igual que bitcoin.\n\nNo es consejo financiero. ¿Prefieres un ETF o tus propias claves? Te leo en comentarios 👇",
 tags=["etf", "etfbitcoin", "bitcoin", "sec", "wallstreet", "criptomonedas", "inversiones", "finanzas", "noticiascripto", "4lphamarkets"],
 p=dict(kicker="ETF DE BITCOIN", cifra="10 ENE 2024", cifra_unidad="LA SEC APRUEBA LOS ETF", pregunta="¿Por qué un *ETF* cambió bitcoin?", sub="La <b>SEC</b> aprobó los primeros <b>ETF de bitcoin</b> al contado en EEUU.",
  antes=dict(t="ANTES DE 2024", v="SOLO EXCHANGES"), hoy=dict(t="CON LOS ETF", v="TU BRÓKER"), versus_pie="BITCOIN ENTRA EN WALL STREET", icono="bank", pie_icono="ETF DE BITCOIN", frase="Wall Street abría la puerta a bitcoin",
  veredicto=dict(pre1="¿ETF O", pre2="TUS CLAVES?", centro="ETF", etq="SIN CLAVES", nota_etq="SEC", nota="2024", lat=["WALLET", "EXCHANGE"]),
  barras=dict(tit="¿ETF?", sub="QUIÉN GUARDA *LAS CLAVES*", items=[dict(n="WALLET", s="las tienes tú", v=100, claro=True), dict(n="ETF", s="las guarda el fondo", v=30)], nota="* ILUSTRATIVO"),
  movil=dict(dia="miércoles, 10 de enero de 2024", hora="9:41", notifs=[dict(app="SEC · EEUU", t="ETF DE BITCOIN APROBADOS", s="Los primeros ETF al contado, aprobados", rojo=True), dict(app="BRÓKER", cuando="hace 2 min", t="Ya cotizan en bolsa", s="Compra bitcoin como una acción")], cierre1="¿ETF O", cierre2="TUS CLAVES?"),
  ticket=dict(tit_rojo="EL ETF QUE LO CAMBIÓ", recibo="ETF BITCOIN", filas=[["APROBADO", "10 ENE 2024"], ["ORGANISMO", "SEC · EEUU"], ["TIPO", "AL CONTADO"], ["SE NEGOCIA", "EN BOLSA"]], gran="2024", unidad="", gran_sub="el año del ETF", sello="APROBADO", banda="ETF · BITCOIN · SEC", fs=110)))

V[17] = dict(slug="atemporal_17_satoshi_nakamoto_wallets", audio="v17", frases=[
 "Hay cerca de *un millón de bitcoin* que nadie ha movido en más de una década.",
 "Se atribuyen a *Satoshi Nakamoto*, el creador anónimo de bitcoin.",
 "Publicó el *libro blanco* en 2008 y desapareció en *2011*.",
 "Nunca se ha demostrado quién es, ni se han movido esas monedas.",
 "Si algún día se movieran, el mercado entero lo *notaría*.",
 "Un misterio que sigue *sin resolverse*."],
 escenas=[
  sc([0], "1 MILLÓN DE BTC", [co('btc', 340, None, 320, 0.1, 'float'), odo('1.000.000', ' BTC', 140, 780, 0.6, '#FFC94A'), st('SIN MOVER', 'gold', 90, 1010, 1.8)]),
  sc([1], "SATOSHI NAKAMOTO", [ic('eye', 400), st('CREADOR ANÓNIMO', 'white', 96, 930, 0.9)]),
  sc([2], "2008 → 2011", [ic('doc', 360), st('LIBRO BLANCO · 2008', 'gold', 84, 900, 0.8), st('DESAPARECE · 2011', 'white', 80, 1080, 2.2, 2)]),
  sc([3], "SIN IDENTIDAD", [ic('question', 400), st('NADIE SABE QUIÉN', 'white', 96, 940, 0.8)]),
  sc([4], "SI SE MOVIERAN", [ic('warning', 380), st('EL MERCADO LO NOTA', 'red', 84, 930, 0.8)], 'red', [{"at": 0.3, "type": "flash", "color": "#ff3b48"}]),
  sc([5], "MISTERIO", [ic('lock', 400), st('SIN RESOLVER', 'gold', 120, 940, 0.8)])],
 titulo="Satoshi Nakamoto y el misterio del millón de bitcoin sin mover",
 desc="Hay cerca de un millón de bitcoin que nadie ha movido en más de una década 🕵️\n\nSe atribuyen a Satoshi Nakamoto, el creador anónimo de bitcoin, que publicó el libro blanco en 2008 y desapareció en 2011. Nunca se ha demostrado quién es y, según las estimaciones, esas monedas siguen sin moverse. Si algún día lo hicieran, el mercado entero lo notaría.\n\n¿Crees que algún día sabremos quién es? Te leo en comentarios 👇",
 tags=["satoshinakamoto", "satoshi", "bitcoin", "btc", "misterio", "criptomonedas", "historiabitcoin", "finanzas", "noticiascripto", "4lphamarkets"],
 p=dict(kicker="SATOSHI NAKAMOTO", cifra="~1M BTC", cifra_unidad="ATRIBUIDOS Y SIN MOVER", pregunta="¿Quién es *Satoshi*?", sub="Cerca de <b>1 millón de BTC</b> atribuido a su creador, <b>sin moverse</b>.",
  antes=dict(t="LIBRO BLANCO", v="2008"), hoy=dict(t="ÚLTIMO MENSAJE", v="2011"), versus_pie="EL MISTERIO MÁS GRANDE DE BITCOIN", icono="eye", pie_icono="SATOSHI NAKAMOTO", frase="Un millón de bitcoin que nadie ha movido",
  veredicto=dict(pre1="¿QUIÉN ES", pre2="SATOSHI?", centro="NADIE SABE", etq="IDENTIDAD", nota_etq="BTC", nota="~1M", lat=["PERSONA", "GRUPO"]),
  barras=dict(tit="¿~1M BTC?", sub="BTC *ATRIBUIDOS* A SATOSHI", items=[dict(n="SATOSHI", s="~1 millón", v=1, claro=True), dict(n="LÍMITE", s="21 millones", v=21)], nota="* MILLONES DE BTC · ESTIMACIÓN"),
  movil=dict(dia="sábado, 3 de enero de 2009", hora="9:41", notifs=[dict(app="BITCOIN", t="NACE EL BLOQUE 0", s="Se mina el primer bloque de la cadena", rojo=True), dict(app="SATOSHI", cuando="hace 2 min", t="Creador anónimo", s="Nadie sabe quién es")], cierre1="¿QUIÉN ES", cierre2="SATOSHI?"),
  ticket=dict(tit_rojo="EL CREADOR ANÓNIMO", recibo="SATOSHI", filas=[["LIBRO BLANCO", "2008"], ["ÚLTIMA SEÑAL", "2011"], ["BTC ATRIBUIDOS", "~1 MILLÓN"], ["MOVIDOS", "NINGUNO"]], gran="~1M", unidad="BTC", gran_sub="atribuidos, sin mover", sello="MISTERIO", banda="SATOSHI NAKAMOTO", fs=110)))

V[18] = dict(slug="atemporal_18_bitcoin_pizza_day", audio="v18", frases=[
 "Dos pizzas costaron *10.000 bitcoin*.",
 "Fue el *22 de mayo de 2010*, cuando el programador *Laszlo Hanyecz* las pagó con bitcoin.",
 "Se considera una de las *primeras compras* de un producto real con bitcoin.",
 "Por eso cada 22 de mayo se celebra el *Bitcoin Pizza Day*.",
 "Aquellos bitcoin hoy valdrían una *fortuna*, pero entonces solo eran un *experimento*.",
 "La lección: el valor tarda en *verse*."],
 escenas=[
  sc([0], "PIZZA DAY", [ic('fire', 340), odo('10.000', ' BTC', 160, 760, 0.6, '#FFC94A'), st('POR DOS PIZZAS', 'gold', 90, 1010, 1.8)]),
  sc([1], "22 MAYO 2010", [co('btc', 320, None, 330, 0.1, 'spin'), st('LASZLO HANYECZ', 'white', 90, 930, 0.9)]),
  sc([2], "PRIMERA COMPRA", [ic('trophy', 380), st('COMPRA REAL', 'green', 110, 930, 0.8)], 'green'),
  sc([3], "BITCOIN PIZZA DAY", [ic('clock', 380), st('CADA 22 DE MAYO', 'gold', 96, 930, 0.8)]),
  sc([4], "UNA FORTUNA", [rain('btc', 22, 'down'), ic('money', 360), st('SOLO UN EXPERIMENTO', 'white', 84, 950, 0.8)]),
  sc([5], "LECCIÓN", [ic('question', 400), st('EL VALOR TARDA', 'gold', 110, 950, 0.8)])],
 titulo="Bitcoin Pizza Day: las dos pizzas de 10.000 bitcoin",
 desc="Dos pizzas costaron 10.000 bitcoin 🍕\n\nFue el 22 de mayo de 2010, cuando el programador Laszlo Hanyecz las pagó con bitcoin. Se considera una de las primeras compras de un producto real con bitcoin y por eso cada 22 de mayo se celebra el Bitcoin Pizza Day. Aquellos bitcoin hoy valdrían una fortuna, pero entonces solo eran un experimento.\n\nLa lección: el valor tarda en verse. ¿Tú qué habrías hecho? Te leo en comentarios 👇",
 tags=["bitcoinpizzaday", "pizzaday", "bitcoin", "btc", "historiabitcoin", "criptomonedas", "curiosidades", "finanzas", "noticiascripto", "4lphamarkets"],
 p=dict(kicker="BITCOIN PIZZA DAY", cifra="10.000 BTC", cifra_unidad="POR DOS PIZZAS EN 2010", pregunta="¿Cuánto *costaron* dos pizzas?", sub="El <b>22 de mayo de 2010</b>, <b>Laszlo Hanyecz</b> pagó con bitcoin.",
  antes=dict(t="2010 · DOS PIZZAS", v="10.000 BTC"), hoy=dict(t="CADA 22 DE MAYO", v="PIZZA DAY"), versus_pie="LA COMPRA MÁS FAMOSA DE BITCOIN", icono="fire", pie_icono="BITCOIN PIZZA DAY", frase="Dos pizzas costaron 10.000 bitcoin",
  veredicto=dict(pre1="¿QUÉ SE COMPRÓ", pre2="CON 10.000 BTC?", centro="2 PIZZAS", etq="22 MAYO 2010", nota_etq="PAGO", nota="BTC", lat=["CAFÉ", "COCHE"]),
  barras=dict(tit="¡10.000!", sub="BTC POR *DOS PIZZAS*", items=[dict(n="1 PIZZA", s="5.000 BTC", v=5000, claro=True), dict(n="2 PIZZAS", s="10.000 BTC", v=10000)], nota="* REPARTO ILUSTRATIVO"),
  movil=dict(dia="sábado, 22 de mayo de 2010", hora="9:41", notifs=[dict(app="BITCOINTALK", t="PIZZA POR BITCOIN", s="Oferta: 10.000 BTC por dos pizzas", rojo=True), dict(app="PEDIDO", cuando="hace 2 min", t="Pizzas en camino", s="Pagadas con bitcoin")], cierre1="¿LAS PAGARÍAS", cierre2="CON BTC?"),
  ticket=dict(tit_rojo="LA PIZZA MÁS CARA", recibo="PIZZA DAY", filas=[["FECHA", "22 MAYO 2010"], ["PRODUCTO", "2 PIZZAS"], ["PAGO", "10.000 BTC"], ["COMPRADOR", "L. HANYECZ"]], gran="10.000", unidad="BTC", gran_sub="por dos pizzas", sello="PAGADO", banda="BITCOIN PIZZA DAY", fs=100)))

V[19] = dict(slug="atemporal_19_memecoins_casi_todas_a_cero", audio="v19", frases=[
 "Una moneda nacida de un *chiste* puede acabar valiendo *cero*.",
 "Eso es una *memecoin*: una cripto sin uso real que vive de la *viralidad*.",
 "Todo empezó con *Dogecoin*, que en 2013 se creó como una *broma*.",
 "Casi todas se desinflan, porque su precio depende de que *entre gente nueva*.",
 "Sin producto ni ingresos, cuando se acaba la *moda*, se acaba el precio.",
 "Quien llega tarde suele #pagar la fiesta#."],
 escenas=[
  sc([0], "MEMECOINS", [rain('btc', 20, 'down'), ic('skull', 360), st('CASI 0', 'red', 140, 930, 0.9)], 'red'),
  sc([1], "SIN USO REAL", [ic('rocket', 380), st('VIVE DE LA VIRALIDAD', 'gold', 76, 930, 0.9)]),
  sc([2], "DOGECOIN · 2013", [ic('fire', 360), st('NACIÓ COMO BROMA', 'gold', 90, 930, 0.9)]),
  sc([3], "SE DESINFLAN", [ic('down', 380), st('DEPENDE DE NUEVOS', 'red', 90, 930, 0.8)], 'red'),
  sc([4], "FIN DE LA MODA", [ic('bomb', 360), st('SIN PRODUCTO', 'red', 110, 930, 0.8)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.4, "text": "A CERO"}]),
  sc([5], "LLEGAR TARDE", [ic('warning', 400), st('LLEGAR TARDE CUESTA', 'white', 80, 950, 0.8)])],
 titulo="Memecoins: qué son y por qué casi todas acaban en cero",
 desc="Una moneda nacida de un chiste puede acabar valiendo cero 🐸\n\nEso es una memecoin: una cripto sin uso real que vive de la viralidad. Todo empezó con Dogecoin, que en 2013 se creó como una broma. Casi todas se desinflan, porque su precio depende de que entre gente nueva; sin producto ni ingresos, cuando se acaba la moda, se acaba el precio.\n\nNo es consejo financiero. ¿Has caído alguna vez en una? Te leo en comentarios 👇",
 tags=["memecoins", "dogecoin", "doge", "criptomonedas", "riesgo", "inversiones", "aprendecripto", "finanzas", "noticiascripto", "4lphamarkets"],
 p=dict(kicker="MEMECOINS", cifra="CASI 0", cifra_unidad="EL FINAL DE LA MAYORÍA", pregunta="¿Por qué las *memecoins* caen a cero?", sub="Sin <b>producto ni ingresos</b>, solo viven de la <b>viralidad</b>.",
  antes=dict(t="AL VOLVERSE VIRAL", v="HYPE"), hoy=dict(t="AL PASAR LA MODA", v="CASI 0"), versus_pie="CUANDO SE ACABA LA MODA", icono="skull", pie_icono="MEMECOINS", frase="Casi todas las memecoins acaban en cero",
  veredicto=dict(pre1="¿INVERSIÓN", pre2="O CHISTE?", centro="MEME", etq="RIESGO", nota_etq="ORIGEN", nota="DOGE", lat=["HYPE", "USO"]),
  barras=dict(tit="¿HYPE?", sub="LO QUE *SOSTIENE* EL PRECIO", items=[dict(n="HYPE", s="viralidad", v=90, claro=True), dict(n="USO REAL", s="productos e ingresos", v=10)], nota="* ILUSTRATIVO"),
  movil=dict(dia="martes, 1 de diciembre", hora="9:41", notifs=[dict(app="NUEVA MEMECOIN", t="+1.000% EN UN DÍA", s="Todo el mundo habla de ella", rojo=True), dict(app="TU CARTERA", cuando="hace 2 min", t="La moda ha pasado", s="El precio se desinfla")], cierre1="¿LLEGAS", cierre2="TARDE?"),
  ticket=dict(tit_rojo="NACIÓ DE UN CHISTE", recibo="MEMECOIN", filas=[["ORIGEN", "DOGECOIN 2013"], ["USO REAL", "CASI NINGUNO"], ["MOTOR", "VIRALIDAD"], ["FINAL HABITUAL", "CERO"]], gran="~0", unidad="", gran_sub="el final habitual", sello="RIESGO", banda="MEMECOINS · DOGE", fs=110)))

V[20] = dict(slug="atemporal_20_cbdc_vs_bitcoin", audio="v20", frases=[
 "Dinero *digital* emitido por un *banco central*: eso es una CBDC.",
 "Es el euro, el yuan o el dólar en versión digital, con el *respaldo del Estado*.",
 "China lleva años probando su *yuan digital*, y el *BCE* estudia el euro digital.",
 "Bitcoin es lo contrario: *descentralizado*, sin emisor y con límite de *21 millones*.",
 "A una CBDC la controla el banco central; a bitcoin no la controla *nadie*.",
 "Mismo dinero digital, *filosofías opuestas*."],
 escenas=[
  sc([0], "CBDC", [ic('bank', 400), st('DINERO DIGITAL ESTATAL', 'gold', 74, 930, 0.9)]),
  sc([1], "RESPALDO DEL ESTADO", [co('usd', 320, None, 330, 0.1, 'spin'), st('EURO · YUAN · DÓLAR', 'white', 76, 930, 0.9)]),
  sc([2], "YUAN DIGITAL · BCE", [ic('doc', 360), st('EN PRUEBAS Y ESTUDIO', 'gold', 80, 930, 0.8)]),
  sc([3], "BITCOIN", [co('btc', 340, None, 320, 0.1, 'float'), odo('21.000.000', ' BTC', 130, 780, 0.6), st('SIN EMISOR', 'green', 90, 1010, 1.8)], 'green'),
  sc([4], "QUIÉN CONTROLA", [vs(dict(label="CBDC", value="BANCO CENTRAL", tone="y"), dict(label="BITCOIN", value="NADIE", tone="g"), 700, 0.5)]),
  sc([5], "OPUESTOS", [ic('scales', 420), st('FILOSOFÍAS OPUESTAS', 'white', 84, 960, 0.8)])],
 titulo="CBDC: qué es el dinero digital de los bancos centrales y en qué se diferencia de Bitcoin",
 desc="Dinero digital emitido por un banco central: eso es una CBDC 🏛️\n\nEs el euro, el yuan o el dólar en versión digital, con el respaldo del Estado. China lleva años probando su yuan digital y el BCE estudia el euro digital. Bitcoin es lo contrario: descentralizado, sin emisor y con límite de 21 millones. A una CBDC la controla el banco central; a bitcoin no lo controla nadie.\n\nMismo dinero digital, filosofías opuestas. ¿Con cuál te quedas? Te leo en comentarios 👇",
 tags=["cbdc", "eurodigital", "yuandigital", "bancoscentrales", "bitcoin", "criptomonedas", "dinerodigital", "finanzas", "noticiascripto", "4lphamarkets"],
 p=dict(kicker="CBDC VS BITCOIN", cifra="1 vs 21M", cifra_unidad="BANCO CENTRAL VS LÍMITE FIJO", pregunta="¿En qué se *diferencia* una CBDC de bitcoin?", sub="Una <b>CBDC</b> la emite el <b>banco central</b>; bitcoin <b>no tiene emisor</b>.",
  antes=dict(t="CBDC", v="BANCO CENTRAL"), hoy=dict(t="BITCOIN", v="NADIE"), versus_pie="QUIÉN CONTROLA EL DINERO", icono="bank", pie_icono="CBDC VS BITCOIN", frase="Mismo dinero digital, filosofías opuestas",
  veredicto=dict(pre1="¿QUIÉN CONTROLA", pre2="EL DINERO?", centro="CBDC", etq="EMISOR", nota_etq="BITCOIN", nota="NADIE", lat=["BCE", "YUAN"]),
  barras=dict(tit="¿CONTROL?", sub="QUIÉN *MANDA* EN CADA UNO", items=[dict(n="BITCOIN", s="nadie", v=5, claro=True), dict(n="CBDC", s="banco central", v=100)], nota="* ILUSTRATIVO"),
  movil=dict(dia="martes, 1 de diciembre", hora="9:41", notifs=[dict(app="BANCO CENTRAL", t="NUEVA MONEDA DIGITAL", s="Emitida y controlada por el Estado", rojo=True), dict(app="BITCOIN", cuando="hace 2 min", t="Sin emisor", s="Límite fijo de 21 millones")], cierre1="¿CBDC O", cierre2="BITCOIN?"),
  ticket=dict(tit_rojo="DOS DINEROS DIGITALES", recibo="CBDC VS BTC", filas=[["CBDC", "BANCO CENTRAL"], ["BITCOIN", "SIN EMISOR"], ["LÍMITE BTC", "21 MILLONES"], ["CONTROL", "OPUESTO"]], gran="2", unidad="MODELOS", gran_sub="de dinero digital", sello="OPUESTOS", banda="CBDC · BITCOIN", fs=100)))
