"""Datos de los 10 vídeos atemporales cripto (1-12-2026). Cada vídeo: slug, frases (texto con *verde* #rojo# ^dorado^), escenas, entrega (descripción) y portada4 (7 diseños)."""
def ic(n, size=380, x=None, y=340, at=0.1, enter='slam', anim='bob'):
    d = {"type": "icon", "name": n, "size": size, "y": y, "at": at, "enter": enter, "anim": anim}
    if x is not None: d["x"] = x
    return d
def st(t, tone='gold', size=100, y=950, at=0.8, rot=-3): return {"type": "stamp", "text": t, "tone": tone, "size": size, "y": y, "at": at, "rot": rot}
def co(sym, size=320, x=None, y=340, at=0.1, mode='spin', enter='pop'):
    d = {"type": "coin", "sym": sym, "size": size, "y": y, "at": at, "mode": mode, "enter": enter}
    if x is not None: d["x"] = x
    return d
def rain(sym='btc', n=22, dir='down', at=0.2): return {"type": "rain", "sym": sym, "n": n, "dir": dir, "at": at, "spread": 3}
def odo(v, suf='', size=170, y=760, at=0.6, color='#34F5B0', dur=1.6): return {"type": "odo", "value": v, "suffix": suf, "size": size, "y": y, "at": at, "color": color, "dur": dur}
def vs(a, b, y=700, at=0.6): return {"type": "vs", "a": a, "b": b, "y": y, "at": at}
def logo(src, size=380, y=340, at=0.1): return {"type": "logo", "src": src, "size": size, "y": y, "at": at, "enter": "zoom"}
def sc(s, tag, comps, mood='', fx=None): return {"s": s, "tag": tag, "mood": mood, "comps": comps, "fx": fx or []}

V = {}

V[1] = dict(slug="atemporal_01_mayores_hackeos_cripto", audio="v1", frases=[
 "*6.300 millones* de dólares robados de golpe.",
 "Estos son los *mayores hackeos* de la historia cripto.",
 "*Binance*, octubre de 2026: más de *6.000 millones*, y el FBI apunta a *Corea del Norte*.",
 "*Bybit*, en 2025: unos *1.500 millones*.",
 "*Ronin*, en 2022: unos *600 millones*.",
 "Y *Mt. Gox*, en 2014, perdió unos *850.000 bitcoin*.",
 "En casi todos falló la *seguridad humana*, no la blockchain."],
 escenas=[
  sc([0, 1], "HACKEOS CRIPTO", [ic('skull', 360), odo('6.300', ' M$', 170, 800, 0.6, '#ff4d5a'), st('ROBADOS DE GOLPE', 'red', 80, 1080, 1.8)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.8, "text": "HACKEO"}]),
  sc([2], "BINANCE · 2026", [logo('img/logos/binance.svg', 380), st('+6.000M $', 'red', 130, 900, 0.9), ic('siren', 220, 820, 400, 2.0)], 'red'),
  sc([3], "BYBIT · 2025", [ic('bomb', 400), st('1.500M $', 'red', 130, 900, 0.8)], 'red'),
  sc([4], "RONIN · 2022", [ic('warning', 400), st('600M $', 'red', 130, 900, 0.8)], 'red'),
  sc([5], "MT. GOX · 2014", [co('btc', 360, None, 330, 0.1, 'spin'), st('850.000 BTC', 'gold', 120, 900, 0.9)]),
  sc([6], "FALLA HUMANA", [ic('lock', 400), st('¡NO LA BLOCKCHAIN!', 'white', 86, 940, 0.9)])],
 titulo="Los mayores hackeos de la historia cripto: Binance, Bybit, Ronin y Mt. Gox",
 desc="6.300 millones de dólares robados de golpe 🚨\n\nEstos son los mayores hackeos de la historia cripto: Binance (octubre de 2026, más de 6.000 millones; el FBI señala a Corea del Norte), Bybit (2025, unos 1.500 millones), Ronin (2022, unos 600 millones) y Mt. Gox (2014, unos 850.000 bitcoin).\n\nEn casi todos falló la seguridad humana, no la blockchain. ¿Dónde guardas tú tu cripto? Te leo en comentarios 👇",
 tags=["hackeos", "binance", "bybit", "criptomonedas", "bitcoin", "ciberseguridad", "noticiascripto", "seguridad", "finanzas", "4lphamarkets"],
 p=dict(kicker="HACKEOS CRIPTO", cifra="6.300M $", cifra_unidad="ROBADOS A BINANCE", pregunta="¿Cuál fue el *mayor robo* cripto?", sub="<b>Binance</b>, <b>Bybit</b>, <b>Ronin</b> y <b>Mt. Gox</b>: los grandes golpes.",
  antes=dict(t="BYBIT · 2025", v="1.500M $"), hoy=dict(t="BINANCE · 2026", v="6.300M $"), versus_pie="EL MAYOR HACKEO CRIPTO", icono="skull", pie_icono="HACKEOS CRIPTO", frase="6.300 millones robados de golpe",
  veredicto=dict(pre1="¿EL MAYOR", pre2="ROBO CRIPTO?", centro="BINANCE", etq="VEREDICTO", nota_etq="ROBADO", nota="6.300M", lat=["BYBIT", "RONIN"]),
  barras=dict(tit="¿EL MAYOR?", sub="ROBOS *CRIPTO* (M$)", items=[dict(n="RONIN", s="2022", v=600, claro=True), dict(n="BYBIT", s="2025", v=1500, claro=True), dict(n="BINANCE", s="2026", v=6300)], nota="* MILLONES DE DÓLARES"),
  movil=dict(dia="viernes, 30 de octubre", hora="9:41", notifs=[dict(app="ALERTA DE SEGURIDAD", t="ROBO MASIVO", s="Retiradas no autorizadas por miles de millones", rojo=True), dict(app="FBI", cuando="hace 2 min", t="Corea del Norte", s="Señala al grupo TraderTraitor")], cierre1="¿FALLÓ LA", cierre2="BLOCKCHAIN?"),
  ticket=dict(tit_rojo="EL MAYOR ROBO CRIPTO", recibo="HACKEO", filas=[["VÍCTIMA", "BINANCE"], ["FECHA", "OCT 2026"], ["AUTOR", "FBI: COREA N."], ["ESTADO", "ROBADO"]], gran="6.300", unidad="M$", gran_sub="robados de golpe", sello="ROBADO", banda="BINANCE · OCT 2026", fs=110)))

V[2] = dict(slug="atemporal_02_halving_bitcoin", audio="v2", frases=[
 "Cada *cuatro años*, bitcoin recorta su propio sueldo a la *mitad*.",
 "Se llama *halving*.",
 "Los mineros empezaron cobrando *50 bitcoin* por bloque, y desde abril de 2024 cobran *3,125*.",
 "Así se reduce la emisión de bitcoin nuevo, hasta llegar al límite de *21 millones*.",
 "El último se minará hacia el año *2140*, y el próximo halving llegará en torno a *2028*.",
 "*Escasez programada* que nadie puede cambiar."],
 escenas=[
  sc([0, 1], "HALVING", [co('btc', 380, None, 330, 0.1, 'spin'), st('SUELDO ÷ 2', 'gold', 130, 900, 0.9), st('HALVING', 'white', 90, 1120, 2.4, 3)]),
  sc([2], "50 → 3,125", [vs(dict(label="INICIO", value="50 BTC", tone="g"), dict(label="DESDE ABR 2024", value="3,125", tone="y"), 700, 0.5)]),
  sc([3], "21 MILLONES", [odo('21.000.000', ' BTC', 130, 780, 0.5), co('btc', 300, None, 330, 0.1, 'float')]),
  sc([4], "2140", [ic('clock', 380), st('ÚLTIMO BTC · 2140', 'gold', 90, 920, 0.8), st('PRÓXIMO HALVING ~2028', 'white', 70, 1090, 2.6, 2)]),
  sc([5], "ESCASEZ", [ic('lock', 400), st('PROGRAMADA', 'green', 120, 940, 0.8)])],
 titulo="Halving de bitcoin: por qué cada 4 años se recorta a la mitad",
 desc="Cada cuatro años, bitcoin recorta su propio sueldo a la mitad ⛏️\n\nEs el halving: los mineros empezaron cobrando 50 bitcoin por bloque y, desde abril de 2024, cobran 3,125. Así se reduce la emisión hasta el límite de 21 millones; el último se minará hacia 2140 y el próximo halving llegará en torno a 2028.\n\nEscasez programada que nadie puede cambiar. ¿Crees que sigue importando? Te leo en comentarios 👇",
 tags=["halving", "bitcoin", "btc", "criptomonedas", "mineria", "escasez", "21millones", "finanzas", "4lphamarkets"],
 p=dict(kicker="HALVING", cifra="3,125", cifra_unidad="BTC POR BLOQUE HOY", pregunta="¿Por qué bitcoin recorta *su sueldo*?", sub="Cada <b>4 años</b> los mineros cobran la <b>mitad</b> por bloque.", pct=100,
  antes=dict(t="AL INICIO · POR BLOQUE", v="50 BTC"), hoy=dict(t="DESDE ABRIL 2024", v="3,125"), versus_pie="CADA HALVING, LA MITAD", icono="clock", pie_icono="HALVING · 21 MILLONES", frase="Cada 4 años, a la mitad",
  veredicto=dict(pre1="¿CUÁNTO", pre2="COBRA UN MINERO?", centro="3,125", etq="HOY", nota_etq="BTC", nota="÷2", lat=["50", "25"]),
  barras=dict(tit="÷ 2", sub="RECOMPENSA *POR BLOQUE*", items=[dict(n="INICIO", s="50 BTC", v=50, claro=True), dict(n="HOY", s="3,125 BTC", v=3)], nota="* APROX. · BTC POR BLOQUE"),
  movil=dict(dia="sábado, 20 de abril de 2024", hora="9:41", notifs=[dict(app="BITCOIN", t="HALVING HECHO", s="La recompensa baja a 3,125 BTC por bloque", rojo=True), dict(app="MINEROS", cuando="hace 2 min", t="Cobran la mitad", s="Próximo halving: en torno a 2028")], cierre1="¿ESCASEZ", cierre2="PROGRAMADA?"),
  ticket=dict(tit_rojo="CADA 4 AÑOS, LA MITAD", recibo="HALVING", filas=[["INICIO", "50 BTC"], ["HOY", "3,125 BTC"], ["LÍMITE", "21 MILLONES"], ["ÚLTIMO BTC", "~2140"]], gran="÷2", unidad="", gran_sub="cada halving", sello="PROGRAMADO", banda="BITCOIN · HALVING", fs=110)))

V[3] = dict(slug="atemporal_03_stablecoin_terra", audio="v3", frases=[
 "Un *dólar digital* que acabó valiendo casi cero.",
 "*TerraUSD* intentaba mantener un dólar con un algoritmo y otra moneda, *LUNA*.",
 "En mayo de 2022 perdió su paridad y se evaporaron más de *40.000 millones* de dólares en pocos días.",
 "*USDT* y *USDC* funcionan distinto: dicen respaldarse con *reservas*.",
 "La pregunta clave de una stablecoin es qué hay realmente *detrás* de ese dólar."],
 escenas=[
  sc([0], "STABLECOIN", [rain('usd', 24, 'down'), ic('down', 360), st('CASI 0 $', 'red', 130, 930, 0.9)], 'red'),
  sc([1], "TERRA · LUNA", [ic('scales', 380), st('ALGORITMO + LUNA', 'gold', 84, 930, 0.9)]),
  sc([2], "MAYO 2022", [ic('skull', 360), odo('40.000', ' M$', 150, 800, 0.8, '#ff4d5a'), st('EVAPORADOS', 'red', 100, 1070, 1.8)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.8, "text": "COLAPSO"}]),
  sc([3], "USDT · USDC", [co('usd', 340, None, 330, 0.1, 'spin'), st('RESPALDO EN RESERVAS', 'green', 80, 930, 0.9)], 'green'),
  sc([4], "¿QUÉ HAY DETRÁS?", [ic('question', 420), st('DETRÁS DEL DÓLAR', 'white', 90, 960, 0.9)])],
 titulo="Qué es una stablecoin y cómo se cae una: el caso Terra (UST)",
 desc="Un dólar digital que acabó valiendo casi cero 💸\n\nTerraUSD intentaba mantener un dólar con un algoritmo y otra moneda, LUNA. En mayo de 2022 perdió su paridad y se evaporaron más de 40.000 millones de dólares en pocos días. USDT y USDC funcionan distinto: dicen respaldarse con reservas.\n\nLa pregunta clave de una stablecoin: ¿qué hay realmente detrás de ese dólar? Te leo en comentarios 👇",
 tags=["stablecoins", "terra", "luna", "ust", "usdt", "usdc", "criptomonedas", "finanzas", "noticiascripto", "4lphamarkets"],
 p=dict(kicker="STABLECOINS", cifra="40.000M $", cifra_unidad="SE EVAPORARON EN 2022", pregunta="¿Qué hay *detrás* de tu dólar digital?", sub="<b>TerraUSD</b> perdió su paridad en mayo de 2022 y arrastró a <b>LUNA</b>.", 
  antes=dict(t="OBJETIVO", v="1 $"), hoy=dict(t="TRAS EL COLAPSO", v="~0 $"), versus_pie="UN DÓLAR QUE DEJÓ DE SERLO", icono="down", pie_icono="TERRA · UST · LUNA", frase="Un dólar digital que acabó valiendo casi cero",
  veredicto=dict(pre1="¿DÓLAR DIGITAL", pre2="DE VERDAD?", centro="USDC", etq="RESPALDO", nota_etq="RESERVAS", nota="1:1", lat=["USDT", "UST"]),
  barras=dict(tit="¿1 $?", sub="LO QUE *PROMETÍA* VS LO QUE FUE", items=[dict(n="PROMESA", s="1 dólar", v=100, claro=True), dict(n="REALIDAD", s="casi 0", v=3)], nota="* UST · MAYO 2022"),
  movil=dict(dia="lunes, 9 de mayo de 2022", hora="9:41", notifs=[dict(app="TERRA · UST", t="PIERDE EL 1 $", s="Se rompe la paridad con el dólar", rojo=True), dict(app="LUNA", cuando="hace 2 min", t="Se desploma", s="Más de 40.000 millones evaporados")], cierre1="¿QUÉ HAY", cierre2="DETRÁS?"),
  ticket=dict(tit_rojo="UN DÓLAR QUE SE ROMPIÓ", recibo="TERRAUSD", filas=[["OBJETIVO", "1 DÓLAR"], ["MECANISMO", "ALGORITMO"], ["MONEDA HERMANA", "LUNA"], ["FECHA", "MAYO 2022"]], gran="40.000", unidad="M$", gran_sub="evaporados", sello="COLAPSO", banda="TERRA · UST", fs=110)))

V[4] = dict(slug="atemporal_04_custodia_exchange_wallet", audio="v4", frases=[
 "Si tu cripto está en un exchange, *no es tuya*: es una *promesa de pago*.",
 "Lo vimos con *FTX*, que quebró en noviembre de 2022 y dejó a millones de clientes sin poder retirar.",
 "Una *wallet propia* te da el control total, pero también toda la responsabilidad: si pierdes la *frase semilla*, nadie puede recuperarla.",
 "*Control* o *comodidad*, tú eliges."],
 escenas=[
  sc([0], "CUSTODIA", [ic('lock', 400), st('PROMESA DE PAGO', 'gold', 100, 930, 0.9)]),
  sc([1], "FTX · NOV 2022", [ic('warning', 380), st('SIN PODER RETIRAR', 'red', 90, 930, 0.9)], 'red', [{"at": 0.3, "type": "flash", "color": "#ff3b48"}]),
  sc([2], "TU WALLET", [ic('shield', 400), st('TU FRASE SEMILLA', 'green', 96, 930, 0.9), st('NADIE LA RECUPERA', 'white', 70, 1100, 3.5, 2)], 'green'),
  sc([3], "CONTROL O COMODIDAD", [ic('scales', 420), st('TÚ ELIGES', 'gold', 120, 960, 0.8)])],
 titulo="Not your keys, not your coins: exchange vs wallet propia",
 desc="Si tu cripto está en un exchange, no es tuya: es una promesa de pago 🔐\n\nLo vimos con FTX, que quebró en noviembre de 2022 y dejó a millones de clientes sin poder retirar. Una wallet propia te da el control total, pero también toda la responsabilidad: si pierdes la frase semilla, nadie puede recuperarla.\n\nControl o comodidad, tú eliges. ¿Dónde guardas tú la tuya? Te leo en comentarios 👇",
 tags=["custodia", "wallet", "exchange", "ftx", "criptomonedas", "bitcoin", "seguridadcripto", "finanzas", "4lphamarkets"],
 p=dict(kicker="CUSTODIA", cifra="NO ES TUYA", cifra_unidad="SI ESTÁ EN UN EXCHANGE", pregunta="¿Tu cripto es *tuya* de verdad?", sub="En un exchange tienes una <b>promesa de pago</b>, no las claves.",
  antes=dict(t="EN UN EXCHANGE", v="PROMESA"), hoy=dict(t="EN TU WALLET", v="CONTROL"), versus_pie="CONTROL O COMODIDAD", icono="lock", pie_icono="NOT YOUR KEYS, NOT YOUR COINS", frase="En un exchange es una promesa de pago",
  veredicto=dict(pre1="¿EXCHANGE", pre2="O WALLET?", centro="WALLET", etq="CONTROL", nota_etq="CLAVES", nota="TUYAS", lat=["FTX", "CEX"]),
  barras=dict(tit="¿TUYA?", sub="QUIÉN TIENE *LAS CLAVES*", items=[dict(n="EXCHANGE", s="las tiene él", v=40, claro=True), dict(n="WALLET", s="las tienes tú", v=100)], nota="* ILUSTRATIVO"),
  movil=dict(dia="viernes, 11 de noviembre de 2022", hora="9:41", notifs=[dict(app="FTX", t="RETIRADAS PAUSADAS", s="Millones de clientes no pueden retirar", rojo=True), dict(app="WALLET", cuando="hace 2 min", t="Frase semilla", s="Guárdala: nadie puede recuperarla")], cierre1="¿DÓNDE", cierre2="LA GUARDAS?"),
  ticket=dict(tit_rojo="NOT YOUR KEYS", recibo="CUSTODIA", filas=[["EXCHANGE", "PROMESA"], ["WALLET", "CONTROL"], ["CASO", "FTX 2022"], ["RIESGO", "FRASE SEMILLA"]], gran="1", unidad="LLAVE", gran_sub="la tienes tú o no", sello="TUYA", banda="NOT YOUR KEYS, NOT YOUR COINS", fs=100)))

V[5] = dict(slug="atemporal_05_bitcoin_vs_oro", audio="v5", frases=[
 "Solo existirán *21 millones* de bitcoin, y nadie puede imprimir más.",
 "Por eso lo llaman *oro digital*.",
 "Como el oro, es escaso, pero se envía en *minutos* a cualquier parte y se divide en *cien millones* de unidades.",
 "La diferencia es la *volatilidad*: bitcoin se mueve mucho más que el oro.",
 "*Reserva de valor*, sí, pero con un riesgo que el oro no tiene."],
 escenas=[
  sc([0, 1], "21 MILLONES", [co('btc', 340, None, 320, 0.1, 'spin'), odo('21.000.000', ' BTC', 130, 780, 0.5), ic('gold', 250, 820, 1010, 2.4)]),
  sc([2], "100M SATOSHIS", [ic('bolt', 380), st('100.000.000 DE UNIDADES', 'gold', 70, 930, 0.9)]),
  sc([3], "VOLATILIDAD", [vs(dict(label="BITCOIN", value="MUY VOLÁTIL", tone="r"), dict(label="ORO", value="MENOS", tone="y"), 700, 0.5)], 'red'),
  sc([4], "RESERVA DE VALOR", [ic('scales', 400), st('CON MÁS RIESGO', 'white', 100, 950, 0.9)])],
 titulo="Bitcoin vs oro: ¿de verdad es oro digital?",
 desc="Solo existirán 21 millones de bitcoin, y nadie puede imprimir más 🪙\n\nPor eso lo llaman oro digital. Como el oro, es escaso, pero se envía en minutos a cualquier parte y se divide en cien millones de unidades. La diferencia es la volatilidad: bitcoin se mueve mucho más que el oro.\n\nReserva de valor, sí, pero con un riesgo que el oro no tiene. ¿Tú con cuál te quedas? Te leo en comentarios 👇",
 tags=["bitcoin", "oro", "orodigital", "reservadevalor", "21millones", "criptomonedas", "inversiones", "finanzas", "4lphamarkets"],
 p=dict(kicker="BITCOIN VS ORO", cifra="21M", cifra_unidad="BTC ES EL LÍMITE", pregunta="¿Es bitcoin el *oro digital*?", sub="Escaso como el oro, pero mucho más <b>volátil</b>.", 
  antes=dict(t="ORO", v="ESCASO"), hoy=dict(t="BITCOIN", v="21 MILLONES"), versus_pie="ESCASEZ PROGRAMADA VS FÍSICA", icono="gold", pie_icono="BITCOIN VS ORO", frase="Solo existirán 21 millones de bitcoin",
  veredicto=dict(pre1="¿QUÉ ES MEJOR", pre2="RESERVA DE VALOR?", centro="BITCOIN", etq="VS ORO", nota_etq="LÍMITE", nota="21M", lat=["ORO", "USD"]),
  barras=dict(tit="¿ORO?", sub="VOLATILIDAD *RELATIVA*", items=[dict(n="ORO", s="menos volátil", v=30, claro=True), dict(n="BITCOIN", s="mucho más", v=100)], nota="* ILUSTRATIVO"),
  movil=dict(dia="martes, 1 de diciembre", hora="9:41", notifs=[dict(app="BITCOIN", t="ORO DIGITAL", s="Solo existirán 21 millones", rojo=True), dict(app="ORO", cuando="hace 2 min", t="El clásico", s="Escaso, pero se sigue extrayendo")], cierre1="¿CUÁL TE", cierre2="QUEDAS?"),
  ticket=dict(tit_rojo="ORO DIGITAL", recibo="BITCOIN", filas=[["LÍMITE", "21 MILLONES"], ["UNIDADES", "100M SATS"], ["ENVÍO", "MINUTOS"], ["RIESGO", "VOLATILIDAD"]], gran="21", unidad="MILLONES", gran_sub="y nadie imprime más", sello="ESCASO", banda="BITCOIN · RESERVA DE VALOR", fs=100)))

V[6] = dict(slug="atemporal_06_como_funciona_blockchain", audio="v6", frases=[
 "Un *libro de cuentas* que nadie puede borrar.",
 "Una *blockchain* agrupa las transacciones en bloques enlazados con *criptografía*.",
 "Cada bloque guarda la *huella del anterior*, así que cambiar uno obliga a rehacer todos los siguientes.",
 "Y *miles de ordenadores* lo vigilan a la vez.",
 "Por eso falsificarla costaría una *fortuna*.",
 "Así funciona la tecnología detrás de *bitcoin*."],
 escenas=[
  sc([0], "BLOCKCHAIN", [ic('doc', 400), st('NADIE PUEDE BORRAR', 'gold', 84, 930, 0.9)]),
  sc([1], "BLOQUES", [ic('lock', 380), st('BLOQUE → BLOQUE', 'white', 100, 930, 0.8)]),
  sc([2], "HUELLA DEL ANTERIOR", [ic('eye', 380), st('SI CAMBIAS UNO...', 'red', 90, 930, 0.8), st('REHACES TODOS', 'red', 90, 1100, 2.8, 2)]),
  sc([3], "MILES DE NODOS", [ic('eye', 380), st('MILES DE NODOS', 'green', 100, 800, 0.7)]),
  sc([4], "COSTARÍA UNA FORTUNA", [rain('usd', 22, 'down'), ic('money', 360), st('UNA FORTUNA', 'gold', 110, 950, 0.8)]),
  sc([5], "BITCOIN", [co('btc', 380, None, 330, 0.1, 'spin')])],
 titulo="Cómo funciona una blockchain en 30 segundos",
 desc="Un libro de cuentas que nadie puede borrar 📒\n\nUna blockchain agrupa las transacciones en bloques enlazados con criptografía. Cada bloque guarda la huella del anterior, así que cambiar uno obliga a rehacer todos los siguientes, y miles de ordenadores lo vigilan a la vez. Por eso falsificarla costaría una fortuna.\n\nAsí funciona la tecnología detrás de bitcoin. ¿Lo tenías claro? Te leo en comentarios 👇",
 tags=["blockchain", "bitcoin", "criptografia", "criptomonedas", "tecnologia", "aprendecripto", "finanzas", "4lphamarkets"],
 p=dict(kicker="BLOCKCHAIN", cifra="1", cifra_unidad="LIBRO DE CUENTAS COMPARTIDO", pregunta="¿Cómo se *vigila* una blockchain?", sub="Cada bloque guarda la <b>huella del anterior</b>: cambiar uno obliga a rehacer todos.",
  antes=dict(t="BANCO TRADICIONAL", v="1 LIBRO"), hoy=dict(t="BLOCKCHAIN", v="MILES DE COPIAS"), versus_pie="NADIE LO PUEDE BORRAR", icono="doc", pie_icono="BLOCKCHAIN EN 30 S", frase="Un libro de cuentas que nadie puede borrar",
  veredicto=dict(pre1="¿QUIÉN VIGILA", pre2="LA BLOCKCHAIN?", centro="NODOS", etq="MILES", nota_etq="COPIAS", nota="MILES", lat=["BLOQUE", "HASH"]),
  barras=dict(tit="¡BLOQUES!", sub="CADA UNO *ENLAZADO* AL ANTERIOR", items=[dict(n="BLOQUE 1", s="huella", v=40, claro=True), dict(n="BLOQUE 2", s="+ huella 1", v=60, claro=True), dict(n="BLOQUE 3", s="+ huella 2", v=80)], nota="* ILUSTRATIVO"),
  movil=dict(dia="martes, 1 de diciembre", hora="9:41", notifs=[dict(app="BLOCKCHAIN", t="BLOQUE CONFIRMADO", s="Enlazado a la huella del anterior", rojo=True), dict(app="NODOS", cuando="hace 2 min", t="Miles lo vigilan", s="Falsificarlo costaría una fortuna")], cierre1="¿SE PUEDE", cierre2="BORRAR?"),
  ticket=dict(tit_rojo="LIBRO DE CUENTAS", recibo="BLOCKCHAIN", filas=[["UNIDAD", "BLOQUE"], ["ENLACE", "HUELLA"], ["VIGILANTES", "MILES"], ["BORRAR", "IMPOSIBLE"]], gran="∞", unidad="", gran_sub="copias vigilando", sello="INMUTABLE", banda="LA TECNOLOGÍA DE BITCOIN", fs=100)))

V[7] = dict(slug="atemporal_07_timos_cripto", audio="v7", frases=[
 "Si te prometen *duplicar* tu dinero, es un *timo*.",
 "Estos son los cinco clásicos: *webs falsas* que roban tus claves, proyectos que *desaparecen* con tu dinero, falsos influencers, *soporte técnico falso* y rentabilidades garantizadas.",
 "*Regla de oro*: nadie serio te pide jamás tu *frase semilla*.",
 "Si algo suena *demasiado bueno*, desconfía."],
 escenas=[
  sc([0], "TIMO", [ic('siren', 380), st('x2 = TIMO', 'red', 130, 930, 0.9)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.6, "text": "TIMO"}]),
  sc([1], "5 TIMOS CLÁSICOS", [ic('warning', 300, None, 320), st('PHISHING', 'red', 90, 700, 1.0, -3), st('RUG PULL', 'red', 90, 840, 3.0, 3), st('FALSOS INFLUENCERS', 'red', 80, 980, 5.0, -2), st('SOPORTE FALSO', 'red', 90, 1120, 7.0, 2), st('RENTABILIDAD GARANTIZADA', 'red', 62, 1260, 8.8, -3)], 'red'),
  sc([2], "REGLA DE ORO", [ic('lock', 400), st('NUNCA TU FRASE SEMILLA', 'gold', 70, 950, 0.9)]),
  sc([3], "DESCONFÍA", [ic('eye', 400), st('DEMASIADO BUENO...', 'white', 84, 950, 0.9)])],
 titulo="Los 5 timos cripto más comunes (y cómo evitarlos)",
 desc="Si te prometen duplicar tu dinero, es un timo 🚨\n\nLos cinco clásicos: webs falsas que roban tus claves, proyectos que desaparecen con tu dinero, falsos influencers, soporte técnico falso y rentabilidades garantizadas.\n\nRegla de oro: nadie serio te pide jamás tu frase semilla. Si algo suena demasiado bueno, desconfía. ¿Te han intentado estafar alguna vez? Te leo en comentarios 👇",
 tags=["timos", "estafas", "criptomonedas", "phishing", "rugpull", "seguridad", "bitcoin", "finanzas", "4lphamarkets"],
 p=dict(kicker="TIMOS CRIPTO", cifra="5", cifra_unidad="TIMOS CLÁSICOS", pregunta="¿Cómo *te estafan* en cripto?", sub="Webs falsas, rug pulls, falsos influencers, soporte falso y <b>rentabilidad garantizada</b>.",
  antes=dict(t="TE PROMETEN", v="x2"), hoy=dict(t="LA REALIDAD", v="TIMO"), versus_pie="SI SUENA DEMASIADO BUENO...", icono="siren", pie_icono="TIMOS CRIPTO", frase="Si te prometen duplicar tu dinero, es un timo",
  veredicto=dict(pre1="¿CUÁL ES EL", pre2="TIMO MÁS COMÚN?", centro="PHISHING", etq="TOP 1", nota_etq="TIMOS", nota="5", lat=["RUG PULL", "FALSO SOPORTE"]),
  barras=dict(tit="¿x2?", sub="LO QUE *PROMETEN* VS LO QUE PASA", items=[dict(n="PROMESA", s="duplicar", v=100, claro=True), dict(n="REALIDAD", s="pierdes", v=5)], nota="* ILUSTRATIVO"),
  movil=dict(dia="martes, 1 de diciembre", hora="9:41", notifs=[dict(app="SOPORTE TÉCNICO", t="ENVÍA TU FRASE SEMILLA", s="Para verificar tu cuenta. Urgente.", rojo=True), dict(app="INFLUENCER", cuando="hace 2 min", t="Duplica tu BTC", s="Rentabilidad garantizada 100%")], cierre1="¿LO", cierre2="ENVÍAS?"),
  ticket=dict(tit_rojo="NO CAIGAS", recibo="TIMOS CRIPTO", filas=[["1", "PHISHING"], ["2", "RUG PULL"], ["3", "FALSO INFLUENCER"], ["4", "SOPORTE FALSO"]], gran="x2", unidad="", gran_sub="duplicar tu dinero", sello="TIMO", banda="NADIE TE PIDE TU FRASE SEMILLA", fs=100)))

V[8] = dict(slug="atemporal_08_ethereum_vs_bitcoin", audio="v8", frases=[
 "*Bitcoin* es oro digital; *Ethereum* es una plataforma.",
 "Permite crear *contratos inteligentes*, programas que se ejecutan solos sin intermediarios.",
 "Sobre Ethereum funcionan las *finanzas descentralizadas* y muchas *stablecoins*.",
 "Desde septiembre de 2022 usa *prueba de participación*, y su consumo de energía bajó cerca de un *99 por ciento*.",
 "Mismo mundo, *distinto objetivo*."],
 escenas=[
  sc([0], "BITCOIN VS ETHEREUM", [co('btc', 300, 300, 330, 0.1, 'spin'), co('eth', 300, 780, 330, 0.5, 'spin'), st('ORO DIGITAL VS PLATAFORMA', 'white', 62, 900, 1.2)]),
  sc([1], "CONTRATOS INTELIGENTES", [ic('doc', 380), st('PROGRAMAS QUE SE EJECUTAN SOLOS', 'gold', 62, 930, 0.9)]),
  sc([2], "DeFi · STABLECOINS", [rain('eth,usd', 20, 'down'), co('eth', 340, None, 330, 0.1, 'float'), st('FINANZAS DESCENTRALIZADAS', 'green', 62, 930, 0.9)], 'green'),
  sc([3], "PRUEBA DE PARTICIPACIÓN", [ic('bolt', 330), odo('99', ' % MENOS ENERGÍA', 150, 760, 0.7), st('DESDE SEPT 2022', 'white', 70, 1060, 2.0)]),
  sc([4], "DISTINTO OBJETIVO", [ic('scales', 420), st('DISTINTO OBJETIVO', 'gold', 90, 960, 0.8)])],
 titulo="Ethereum vs Bitcoin: qué los hace distintos",
 desc="Bitcoin es oro digital; Ethereum es una plataforma ⚙️\n\nEthereum permite crear contratos inteligentes, programas que se ejecutan solos sin intermediarios. Sobre él funcionan las finanzas descentralizadas y muchas stablecoins. Desde septiembre de 2022 usa prueba de participación y su consumo de energía bajó cerca de un 99 %.\n\nMismo mundo, distinto objetivo. ¿Con cuál te quedas? Te leo en comentarios 👇",
 tags=["ethereum", "bitcoin", "contratosinteligentes", "defi", "criptomonedas", "staking", "finanzas", "4lphamarkets"],
 p=dict(kicker="ETHEREUM VS BITCOIN", cifra="99 %", cifra_unidad="MENOS ENERGÍA TRAS LA MERGE", pregunta="¿En qué se *diferencia* Ethereum de bitcoin?", sub="Bitcoin es <b>oro digital</b>; Ethereum, una <b>plataforma</b> de contratos inteligentes.",
  antes=dict(t="BITCOIN", v="ORO DIGITAL"), hoy=dict(t="ETHEREUM", v="PLATAFORMA"), versus_pie="MISMO MUNDO, DISTINTO OBJETIVO", icono="bolt", pie_icono="ETHEREUM · BITCOIN", frase="Bitcoin es oro digital; Ethereum, una plataforma",
  veredicto=dict(pre1="¿BITCOIN", pre2="O ETHEREUM?", centro="ETHEREUM", etq="PLATAFORMA", nota_etq="MERGE", nota="2022", lat=["BTC", "ETH"]),
  barras=dict(tit="-99 %", sub="CONSUMO DE ENERGÍA *TRAS LA MERGE*", items=[dict(n="ANTES", s="prueba de trabajo", v=100, claro=True), dict(n="DESPUÉS", s="prueba de participación", v=1)], nota="* SEPT 2022 · APROX."),
  movil=dict(dia="jueves, 15 de septiembre de 2022", hora="9:41", notifs=[dict(app="ETHEREUM", t="THE MERGE HECHO", s="Pasa a prueba de participación", rojo=True), dict(app="ENERGÍA", cuando="hace 2 min", t="-99 %", s="Mucho menos consumo")], cierre1="¿ORO O", cierre2="PLATAFORMA?"),
  ticket=dict(tit_rojo="ETHEREUM", recibo="PLATAFORMA", filas=[["BITCOIN", "ORO DIGITAL"], ["ETHEREUM", "PLATAFORMA"], ["MERGE", "SEPT 2022"], ["ENERGÍA", "-99 %"]], gran="99", unidad="%", gran_sub="menos energía", sello="MERGE", banda="CONTRATOS INTELIGENTES", fs=100)))

V[9] = dict(slug="atemporal_09_liquidaciones_apalancamiento", audio="v9", frases=[
 "Con apalancamiento de *diez veces*, una caída del *diez por ciento* borra tu posición entera.",
 "Cuando el precio llega a ese punto, el exchange la cierra a la fuerza.",
 "Esas ventas empujan el precio más abajo y *liquidan a otros*, en cadena.",
 "El 10 de octubre de 2025 se liquidaron unos *19.000 millones* de dólares en un solo día, un *récord*.",
 "Por eso el *apalancamiento* arruina tantas cuentas."],
 escenas=[
  sc([0], "APALANCAMIENTO", [ic('bomb', 360), st('10x · -10% = 0', 'red', 110, 930, 0.9)], 'red'),
  sc([1], "LIQUIDACIÓN", [ic('siren', 380), st('CIERRE FORZOSO', 'red', 100, 930, 0.8)], 'red', [{"at": 0.2, "type": "crash", "dur": 1.4, "text": "LIQUIDADO"}]),
  sc([2], "EFECTO DOMINÓ", [rain('btc', 22, 'down'), ic('down', 360), st('LIQUIDAN A OTROS', 'red', 90, 940, 0.8)], 'red'),
  sc([3], "10 OCT 2025", [ic('skull', 330), odo('19.000', ' M$', 150, 760, 0.7, '#ff4d5a'), st('RÉCORD EN UN DÍA', 'gold', 84, 1060, 2.2)], 'red', [{"at": 0.2, "type": "shake", "dur": 0.8, "amp": 14}]),
  sc([4], "CUIDADO", [ic('warning', 400), st('ARRUINA CUENTAS', 'red', 100, 950, 0.8)], 'red')],
 titulo="Por qué una caída del 10% puede liquidar miles de millones",
 desc="Con apalancamiento de diez veces, una caída del diez por ciento borra tu posición entera 💥\n\nCuando el precio llega a ese punto, el exchange la cierra a la fuerza. Esas ventas empujan el precio más abajo y liquidan a otros, en cadena. El 10 de octubre de 2025 se liquidaron unos 19.000 millones de dólares en un solo día, un récord.\n\nPor eso el apalancamiento arruina tantas cuentas. ¿Has usado apalancamiento alguna vez? Te leo en comentarios 👇",
 tags=["liquidaciones", "apalancamiento", "trading", "criptomonedas", "bitcoin", "futuros", "riesgo", "finanzas", "4lphamarkets"],
 p=dict(kicker="LIQUIDACIONES", cifra="19.000M $", cifra_unidad="LIQUIDADOS EN UN DÍA", pregunta="¿Por qué un *-10 %* te borra la cuenta?", sub="Con <b>apalancamiento x10</b>, una caída del 10 % liquida tu posición.",
  antes=dict(t="CAÍDA DEL PRECIO", v="-10 %"), hoy=dict(t="TU POSICIÓN x10", v="-100 %"), versus_pie="ASÍ FUNCIONA EL APALANCAMIENTO", icono="bomb", pie_icono="LIQUIDACIONES", frase="Un -10 % borra una posición x10",
  veredicto=dict(pre1="¿CUÁNTO APALANCAS?", pre2="¿Y SI CAE 10%?", centro="x10", etq="RIESGO", nota_etq="CAÍDA", nota="-10%", lat=["x5", "x20"]),
  barras=dict(tit="¡-100%!", sub="CAÍDA *VS* PÉRDIDA EN x10", items=[dict(n="PRECIO", s="cae 10%", v=10, claro=True), dict(n="TU POSICIÓN", s="x10 = 100%", v=100)], nota="* SIN CONTAR COMISIONES"),
  movil=dict(dia="viernes, 10 de octubre de 2025", hora="9:41", notifs=[dict(app="EXCHANGE", t="POSICIÓN LIQUIDADA", s="Tu margen ha llegado a cero", rojo=True), dict(app="MERCADO", cuando="hace 2 min", t="19.000M $ liquidados", s="Récord en un solo día")], cierre1="¿APALANCAS", cierre2="O SOBREVIVES?"),
  ticket=dict(tit_rojo="LIQUIDADO", recibo="POSICIÓN x10", filas=[["APALANCAMIENTO", "x10"], ["CAÍDA", "-10 %"], ["MARGEN", "0"], ["ESTADO", "CERRADA"]], gran="-100", unidad="%", gran_sub="de tu posición", sello="LIQUIDADO", banda="10 OCT 2025 · 19.000M $", fs=100)))

V[10] = dict(slug="atemporal_10_fundamentales_cripto", audio="v10", frases=[
 "Antes de comprar una cripto, mira *cuatro cosas*.",
 "Uno: la *tokenomics*, cuántos tokens hay y cuántos faltan por salir.",
 "Dos: *quién los tiene*; si pocas carteras mandan, hay riesgo.",
 "Tres: el *uso real*, con usuarios e ingresos.",
 "Cuatro: el *equipo* y las *auditorías* del código.",
 "Sin eso, compras solo una *historia*."],
 escenas=[
  sc([0], "4 COSAS", [ic('eye', 380), st('ANTES DE COMPRAR', 'gold', 90, 930, 0.9)]),
  sc([1], "1 · TOKENOMICS", [ic('scales', 360), st('1 · TOKENOMICS', 'green', 100, 930, 0.8)], 'green'),
  sc([2], "2 · QUIÉN LOS TIENE", [ic('warning', 360), st('2 · QUIÉN LOS TIENE', 'gold', 84, 930, 0.8)]),
  sc([3], "3 · USO REAL", [ic('rocket', 360), st('3 · USO REAL', 'green', 100, 930, 0.8)], 'green'),
  sc([4], "4 · EQUIPO", [ic('shield', 360), st('4 · EQUIPO Y AUDITORÍAS', 'gold', 70, 930, 0.8)]),
  sc([5], "¿HISTORIA?", [ic('question', 400), st('SOLO UNA HISTORIA', 'white', 90, 950, 0.8)])],
 titulo="Cómo analizar una cripto: 4 cosas que mirar antes de comprar",
 desc="Antes de comprar una cripto, mira cuatro cosas 🔎\n\n1) La tokenomics: cuántos tokens hay y cuántos faltan por salir. 2) Quién los tiene: si pocas carteras mandan, hay riesgo. 3) El uso real: usuarios e ingresos. 4) El equipo y las auditorías del código.\n\nSin eso, compras solo una historia. ¿Qué miras tú primero? Te leo en comentarios 👇",
 tags=["fundamentales", "tokenomics", "criptomonedas", "analisis", "inversiones", "bitcoin", "aprendecripto", "finanzas", "4lphamarkets"],
 p=dict(kicker="FUNDAMENTALES", cifra="4", cifra_unidad="COSAS QUE MIRAR ANTES DE COMPRAR", pregunta="¿Qué *mirar* antes de comprar una cripto?", sub="<b>Tokenomics</b>, quién tiene los tokens, <b>uso real</b> y equipo auditado.",
  antes=dict(t="SIN ANÁLISIS", v="UNA HISTORIA"), hoy=dict(t="CON FUNDAMENTALES", v="4 CHECKS"), versus_pie="NO COMPRES SOLO UNA HISTORIA", icono="eye", pie_icono="FUNDAMENTALES", frase="Cuatro cosas antes de comprar una cripto",
  veredicto=dict(pre1="¿QUÉ MIRAR", pre2="ANTES DE COMPRAR?", centro="TOKENOMICS", etq="CHECK 1", nota_etq="DE", nota="4", lat=["USO", "EQUIPO"]),
  barras=dict(tit="¿4 CHECKS?", sub="LA LISTA *ANTES DE COMPRAR*", items=[dict(n="1", s="tokenomics", v=25, claro=True), dict(n="2", s="quién los tiene", v=50, claro=True), dict(n="3", s="uso real", v=75, claro=True), dict(n="4", s="equipo", v=100)], nota="* ORDEN ILUSTRATIVO"),
  movil=dict(dia="martes, 1 de diciembre", hora="9:41", notifs=[dict(app="NUEVA CRIPTO", t="+500% EN 24 H", s="Solo hay una historia", rojo=True), dict(app="TU ANÁLISIS", cuando="hace 2 min", t="4 checks", s="Tokenomics, holders, uso real, equipo")], cierre1="¿COMPRAS O", cierre2="ANALIZAS?"),
  ticket=dict(tit_rojo="ANTES DE COMPRAR", recibo="CHECKLIST", filas=[["1", "TOKENOMICS"], ["2", "QUIÉN LOS TIENE"], ["3", "USO REAL"], ["4", "EQUIPO + AUDIT."]], gran="4", unidad="CHECKS", gran_sub="antes de comprar", sello="ANALIZA", banda="FUNDAMENTALES CRIPTO", fs=100)))
