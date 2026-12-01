"""Vídeos atemporales 11-15 (lote A): wallets/claves, DeFi, NFTs, Solana, altcoins."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atemporales_data import ic, st, co, rain, odo, vs, logo, sc

V = {}

V[11] = dict(slug="atemporal_11_wallet_claves_publica_privada", audio="v11", frases=[
 "Tu *wallet* no guarda monedas: guarda *claves*.",
 "De tu *clave privada* sale tu *clave pública*, y de ella tu *dirección*, pero nunca al revés.",
 "Para enviar fondos *firmas* con la privada, y la red lo comprueba *sin verla*.",
 "Las *12 o 24 palabras* de la frase semilla son esas claves en versión legible, sacadas de una lista de *2.048 palabras*.",
 "Quien tenga esas palabras #controla todo#.",
 "Comparte tu *dirección*; la *privada*, jamás."],
 escenas=[
  sc([0], "WALLET = CLAVES", [ic('lock', 400), st('NO GUARDA MONEDAS', 'gold', 84, 930, 0.9)]),
  sc([1], "PRIVADA → PÚBLICA", [vs(dict(label="CLAVE PRIVADA", value="SECRETA", tone="r"), dict(label="CLAVE PÚBLICA", value="DIRECCIÓN", tone="g"), 700, 0.5), st('NUNCA AL REVÉS', 'white', 80, 1060, 1.8)]),
  sc([2], "LA FIRMA", [ic('doc', 380), st('FIRMAS SIN ENSEÑARLA', 'green', 76, 930, 0.9)], 'green'),
  sc([3], "FRASE SEMILLA", [odo('2.048', ' PALABRAS', 150, 760, 0.6, '#ffd24d'), ic('shield', 260, 820, 330, 1.2), st('12 O 24 PALABRAS', 'gold', 84, 1080, 1.8)]),
  sc([4], "TU CONTROL", [ic('skull', 380), st('QUIEN LAS TIENE, MANDA', 'red', 76, 930, 0.9)], 'red'),
  sc([5], "DIRECCIÓN SÍ", [co('btc', 340, None, 330, 0.1, 'float'), st('LA PRIVADA, JAMÁS', 'gold', 86, 930, 0.9)])],
 titulo="Qué es una wallet: clave pública, clave privada y frase semilla",
 desc="Tu wallet no guarda monedas: guarda claves 🔑\n\nDe tu clave privada sale tu clave pública, y de ella tu dirección, pero nunca al revés. Para enviar fondos firmas con la privada y la red lo comprueba sin verla. Las 12 o 24 palabras de la frase semilla son esas claves en versión legible, sacadas de una lista de 2.048 palabras.\n\nComparte tu dirección; la privada, jamás. ¿Sabías cómo funcionan tus claves? Te leo en comentarios 👇",
 tags=["wallet", "claves", "fraseSemilla", "clavepublica", "claveprivada", "criptomonedas", "bitcoin", "seguridad", "finanzas", "4lphamarkets"],
 p=dict(kicker="WALLET Y CLAVES", cifra="2.048", cifra_unidad="PALABRAS EN LA LISTA SEMILLA", pregunta="¿Qué guarda *realmente* tu wallet?", sub="<b>Claves</b>, no monedas: la <b>privada</b> firma y la <b>pública</b> se comparte.",
  antes=dict(t="CLAVE PRIVADA", v="SECRETA"), hoy=dict(t="CLAVE PÚBLICA", v="LA COMPARTES"), versus_pie="LA PRIVADA, JAMÁS", icono="lock", pie_icono="WALLET · CLAVES", frase="Tu wallet no guarda monedas: guarda claves",
  veredicto=dict(pre1="¿QUÉ GUARDA", pre2="TU WALLET?", centro="CLAVES", etq="NO MONEDAS", nota_etq="PALABRAS", nota="12 o 24", lat=["PRIVADA", "PÚBLICA"]),
  barras=dict(tit="12 O 24", sub="PALABRAS DE *LA SEMILLA*", items=[dict(n="CORTA", s="12 palabras", v=12, claro=True), dict(n="LARGA", s="24 palabras", v=24)], nota="* FORMATOS HABITUALES"),
  movil=dict(dia="lunes, 1 de diciembre de 2025", hora="9:41", notifs=[dict(app="WALLET", t="FIRMA PEDIDA", s="Confirma el envío con tu clave privada", rojo=True), dict(app="AVISO", cuando="hace 2 min", t="Nunca la compartas", s="Quien tenga la frase, tiene tus fondos")], cierre1="¿QUIÉN TIENE", cierre2="TU FRASE?"),
  ticket=dict(tit_rojo="TUS CLAVES", recibo="WALLET", filas=[["PRIVADA", "SECRETA"], ["PÚBLICA", "COMPARTIBLE"], ["DIRECCIÓN", "DERIVADA"], ["SEMILLA", "12 / 24"]], gran="2.048", unidad="", gran_sub="palabras en la lista", sello="SECRETA", banda="WALLET · CLAVES", fs=110)))

V[12] = dict(slug="atemporal_12_defi_finanzas_descentralizadas", audio="v12", frases=[
 "Un *préstamo* sin pedirle permiso a ningún banco.",
 "Eso es *DeFi*: servicios financieros que corren en *contratos inteligentes*.",
 "En protocolos como *Aave* depositas cripto, y otros piden prestado dejando una *garantía* de más valor.",
 "En exchanges descentralizados como *Uniswap* cambias monedas contra *fondos de liquidez*, sin empresa en medio.",
 "A finales de 2021 había más de *100.000 millones* de dólares bloqueados en DeFi.",
 "El riesgo: un *fallo en el código* puede vaciar un contrato, y no hay ventanilla de #reclamaciones#."],
 escenas=[
  sc([0], "SIN BANCOS", [ic('bank', 400), st('SIN PERMISO', 'gold', 110, 930, 0.9)]),
  sc([1], "QUÉ ES DeFi", [co('eth', 340, None, 330, 0.1, 'spin'), st('CONTRATOS INTELIGENTES', 'green', 70, 930, 0.9)], 'green'),
  sc([2], "PRÉSTAMOS · AAVE", [ic('scales', 360), st('GARANTÍA DE MÁS VALOR', 'gold', 68, 930, 0.9)]),
  sc([3], "EXCHANGES · UNISWAP", [rain('eth,usd', 20, 'down'), ic('bolt', 300), st('FONDOS DE LIQUIDEZ', 'white', 76, 930, 0.9)]),
  sc([4], "DeFi · 2021", [odo('100.000', ' M$', 150, 760, 0.6, '#34F5B0'), ic('boom', 260, 820, 330, 1.0), st('BLOQUEADOS A FINALES DE 2021', 'white', 58, 1080, 1.8)], 'green'),
  sc([5], "EL RIESGO", [ic('warning', 400), st('FALLO DE CÓDIGO', 'red', 100, 940, 0.8)], 'red', [{"at": 0.3, "type": "shake", "dur": 0.8, "amp": 10}])],
 titulo="Qué es DeFi y cómo funcionan las finanzas sin bancos",
 desc="Un préstamo sin pedirle permiso a ningún banco 🏦\n\nEso es DeFi: servicios financieros que corren en contratos inteligentes. En protocolos como Aave depositas cripto y otros piden prestado dejando una garantía de más valor; en exchanges descentralizados como Uniswap cambias monedas contra fondos de liquidez. A finales de 2021 había más de 100.000 millones de dólares bloqueados.\n\nEl riesgo: un fallo en el código puede vaciar un contrato. ¿Te fiarías de un banco sin personas? Te leo en comentarios 👇",
 tags=["defi", "finanzasdescentralizadas", "aave", "uniswap", "contratosinteligentes", "ethereum", "criptomonedas", "prestamos", "finanzas", "4lphamarkets"],
 p=dict(kicker="QUÉ ES DeFi", cifra="100.000M $", cifra_unidad="BLOQUEADOS EN DeFi, FIN 2021", pregunta="¿Hay finanzas *sin bancos*?", sub="<b>Préstamos</b> e <b>intercambios</b> con contratos inteligentes, sin intermediarios.",
  antes=dict(t="BANCO", v="PIDE PERMISO"), hoy=dict(t="DeFi", v="CÓDIGO"), versus_pie="SIN BANCOS, CON RIESGOS", icono="bank", pie_icono="DeFi · SIN BANCOS", frase="Un préstamo sin pedir permiso a un banco",
  veredicto=dict(pre1="¿FINANZAS", pre2="SIN BANCOS?", centro="DeFi", etq="CÓDIGO", nota_etq="BLOQUEADOS", nota="+100.000M", lat=["AAVE", "UNISWAP"]),
  barras=dict(tit="+100.000M", sub="DINERO EN DeFi *FIN 2021*", items=[dict(n="2019", s="ilustrativo", v=1, claro=True), dict(n="2021", s="+100.000M $", v=100)], nota="* ILUSTRATIVO · MILLONES DE $"),
  movil=dict(dia="lunes, 1 de noviembre de 2021", hora="9:41", notifs=[dict(app="DeFi", t="PRÉSTAMO CONCEDIDO", s="Sin banco y sin papeleo", rojo=True), dict(app="CONTRATO", cuando="hace 2 min", t="Garantía depositada", s="Vale más que el préstamo")], cierre1="¿SIN BANCOS,", cierre2="SIN RIESGO?"),
  ticket=dict(tit_rojo="FINANZAS SIN BANCOS", recibo="DeFi", filas=[["PRÉSTAMOS", "AAVE"], ["INTERCAMBIO", "UNISWAP"], ["GARANTÍA", "DE MÁS VALOR"], ["RIESGO", "FALLO CÓDIGO"]], gran="+100.000", unidad="M$", gran_sub="bloqueados a fin de 2021", sello="SIN BANCOS", banda="DeFi · CONTRATOS", fs=96)))

V[13] = dict(slug="atemporal_13_nft_boom_2021_que_quedo", audio="v13", frases=[
 "Una imagen digital vendida por *69 millones* de dólares.",
 "Un *NFT* es un token único en una blockchain que certifica quién es el *dueño* de un archivo.",
 "En marzo de 2021, el artista *Beeple* vendió una obra en *Christie's* por *69,3 millones*.",
 "Ese año estalló el boom: *CryptoPunks*, *Bored Apes* y compras sin freno.",
 "Pero desde enero de 2022 el volumen en *OpenSea* se hundió más de un *90 por ciento*.",
 "Se pinchó la #burbuja#, pero la idea de *propiedad digital* sigue ahí."],
 escenas=[
  sc([0], "69 MILLONES", [odo('69', ' M$', 220, 760, 0.6, '#ffd24d'), ic('money', 260, 820, 330, 1.0), st('POR UNA IMAGEN', 'gold', 86, 1060, 1.6)]),
  sc([1], "QUÉ ES UN NFT", [ic('doc', 380), st('TOKEN ÚNICO', 'green', 100, 930, 0.9)], 'green'),
  sc([2], "BEEPLE · 2021", [ic('trophy', 380), st('69,3M $ · CHRISTIE\'S', 'gold', 70, 930, 0.9)]),
  sc([3], "BOOM · 2021", [ic('rocket', 380), st('BOOM NFT', 'green', 120, 930, 0.9)], 'green', [{"at": 0.2, "type": "pump", "dur": 1.6}]),
  sc([4], "-90 %", [ic('down', 360), odo('-90', ' %', 200, 780, 0.6, '#ff4d5a'), st('VOLUMEN EN OPENSEA', 'red', 70, 1060, 1.6)], 'red'),
  sc([5], "QUÉ QUEDÓ", [ic('lock', 380), st('PROPIEDAD DIGITAL', 'white', 84, 930, 0.9)])],
 titulo="NFTs: qué fueron, el boom de 2021 y qué quedó",
 desc="Una imagen digital vendida por 69 millones de dólares 🖼️\n\nUn NFT es un token único en una blockchain que certifica quién es el dueño de un archivo. En marzo de 2021, Beeple vendió una obra en Christie's por 69,3 millones y estalló el boom con CryptoPunks y Bored Apes. Desde enero de 2022 el volumen en OpenSea se hundió más de un 90 %.\n\nSe pinchó la burbuja, pero la idea de propiedad digital sigue ahí. ¿Crees que los NFT volverán? Te leo en comentarios 👇",
 tags=["nft", "nfts", "beeple", "opensea", "boredapes", "cryptopunks", "criptomonedas", "ethereum", "arteDigital", "4lphamarkets"],
 p=dict(kicker="NFTs", cifra="69,3M $", cifra_unidad="POR UN NFT DE BEEPLE", pregunta="¿Qué pasó con los *NFT*?", sub="Del récord de <b>Beeple</b> en 2021 a caídas de más del <b>90 %</b>.",
  antes=dict(t="MARZO 2021", v="69,3M $"), hoy=dict(t="VOLUMEN OPENSEA", v="-90 %"), versus_pie="DEL BOOM A LA CAÍDA", icono="trophy", pie_icono="NFTs · BOOM 2021", frase="De 69 millones por una imagen al hundimiento",
  veredicto=dict(pre1="¿FUE UNA", pre2="BURBUJA?", centro="NFTs", etq="BOOM 2021", nota_etq="OPENSEA", nota="-90 %", lat=["BEEPLE", "PUNKS"]),
  barras=dict(tit="-90 %", sub="VOLUMEN *EN OPENSEA*", items=[dict(n="ENE 2022", s="pico", v=100, claro=True), dict(n="DESPUÉS", s="caída +90 %", v=10)], nota="* ILUSTRATIVO · CAÍDA SUPERIOR AL 90 %"),
  movil=dict(dia="jueves, 11 de marzo de 2021", hora="9:41", notifs=[dict(app="CHRISTIE'S", t="NFT VENDIDO", s="Beeple: 69,3 millones de dólares", rojo=True), dict(app="NFT", cuando="hace 2 min", t="Récord histórico", s="Una obra 100 % digital")], cierre1="¿BURBUJA", cierre2="O FUTURO?"),
  ticket=dict(tit_rojo="EL NFT DE BEEPLE", recibo="CHRISTIE'S", filas=[["ARTISTA", "BEEPLE"], ["FECHA", "MARZO 2021"], ["CASA", "CHRISTIE'S"], ["PRECIO", "69,3M $"]], gran="69,3", unidad="M$", gran_sub="por una obra digital", sello="VENDIDO", banda="NFT · RÉCORD 2021", fs=110)))

V[14] = dict(slug="atemporal_14_solana_vs_ethereum", audio="v14", frases=[
 "La blockchain que quiere ser *más rápida y barata* que Ethereum.",
 "*Solana* arrancó en 2020, de la mano de *Anatoly Yakovenko*.",
 "Su truco es la *prueba de historia*: un reloj interno que ordena las transacciones y acelera la red.",
 "Las comisiones suelen ser de *céntimos o menos*.",
 "El precio: ha sufrido varias *caídas de red*.",
 "Ethereum apuesta por la *trayectoria*; Solana, por la *velocidad*."],
 escenas=[
  sc([0], "SOLANA VS ETHEREUM", [co('sol', 300, 300, 330, 0.1, 'spin'), co('eth', 300, 780, 330, 0.5, 'spin'), st('MÁS RÁPIDA Y BARATA', 'green', 68, 900, 1.2)], 'green'),
  sc([1], "SOLANA · 2020", [co('sol', 380, None, 330, 0.1, 'spin'), st('NACE EN 2020', 'gold', 100, 930, 0.9)]),
  sc([2], "PRUEBA DE HISTORIA", [ic('clock', 380), st('UN RELOJ INTERNO', 'white', 84, 930, 0.9)]),
  sc([3], "COMISIONES", [rain('sol', 20, 'down'), ic('bolt', 300), st('CÉNTIMOS O MENOS', 'green', 80, 940, 0.9)], 'green'),
  sc([4], "CAÍDAS DE RED", [ic('warning', 400), st('RED CAÍDA', 'red', 110, 930, 0.8)], 'red', [{"at": 0.2, "type": "glitch", "dur": 0.9}]),
  sc([5], "VELOCIDAD VS TRAYECTORIA", [ic('scales', 400), st('TRAYECTORIA VS VELOCIDAD', 'gold', 62, 940, 0.9)])],
 titulo="Qué es Solana y por qué compite con Ethereum",
 desc="La blockchain que quiere ser más rápida y barata que Ethereum ⚡\n\nSolana arrancó en 2020 de la mano de Anatoly Yakovenko. Su truco es la prueba de historia: un reloj interno que ordena las transacciones y acelera la red, con comisiones de céntimos o menos. El precio: ha sufrido varias caídas de red.\n\nEthereum apuesta por la trayectoria; Solana, por la velocidad. ¿Con cuál te quedas? Te leo en comentarios 👇",
 tags=["solana", "sol", "ethereum", "blockchain", "criptomonedas", "altcoins", "pruebadehistoria", "defi", "finanzas", "4lphamarkets"],
 p=dict(kicker="SOLANA VS ETHEREUM", cifra="2020", cifra_unidad="NACE SOLANA", pregunta="¿Por qué *compite* Solana con Ethereum?", sub="Más <b>rápida</b> y <b>barata</b>, pero con <b>caídas de red</b>.",
  antes=dict(t="ETHEREUM", v="TRAYECTORIA"), hoy=dict(t="SOLANA", v="VELOCIDAD"), versus_pie="TRAYECTORIA VS VELOCIDAD", icono="bolt", pie_icono="SOLANA · ETHEREUM", frase="Solana: más rápida y barata, con caídas de red",
  veredicto=dict(pre1="¿SOLANA", pre2="O ETHEREUM?", centro="SOLANA", etq="VELOCIDAD", nota_etq="NACE", nota="2020", lat=["SOL", "ETH"]),
  barras=dict(tit="RÁPIDA", sub="COMISIONES *TÍPICAS*", items=[dict(n="SOLANA", s="céntimos o menos", v=1, claro=True), dict(n="OTRAS REDES", s="ilustrativo", v=10)], nota="* ILUSTRATIVO · NO MEDICIÓN EXACTA"),
  movil=dict(dia="lunes, 16 de marzo de 2020", hora="9:41", notifs=[dict(app="SOLANA", t="RED EN MARCHA", s="Arranca la versión beta de la red principal", rojo=True), dict(app="PRUEBA DE HISTORIA", cuando="hace 2 min", t="Un reloj interno", s="Ordena las transacciones")], cierre1="¿VELOCIDAD", cierre2="O TRAYECTORIA?"),
  ticket=dict(tit_rojo="SOLANA", recibo="BLOCKCHAIN", filas=[["NACE", "2020"], ["FUNDADOR", "A. YAKOVENKO"], ["TRUCO", "PRUEBA HISTORIA"], ["RIESGO", "CAÍDAS DE RED"]], gran="2020", unidad="", gran_sub="nace Solana", sello="RÁPIDA", banda="SOLANA · SOL", fs=110)))

V[15] = dict(slug="atemporal_15_altcoins_diferencia_bitcoin", audio="v15", frases=[
 "Bitcoin es *una*; todas las demás son *altcoins*.",
 "*Altcoin* significa moneda alternativa: cualquier criptomoneda que no sea bitcoin.",
 "Hay *miles*: Ethereum, Solana, XRP y muchas más.",
 "Bitcoin nació en 2009 como dinero digital con un límite de *21 millones*; las altcoins tienen otros objetivos y otras reglas.",
 "Algunas son proyectos serios; muchas han #desaparecido#.",
 "Antes de mirar el precio, entiende *para qué sirve*."],
 escenas=[
  sc([0], "BITCOIN VS ALTCOINS", [co('btc', 300, 300, 330, 0.1, 'spin'), rain('eth,sol', 20, 'down'), st('UNA VS LAS DEMÁS', 'white', 70, 940, 1.2)]),
  sc([1], "QUÉ ES UNA ALTCOIN", [ic('question', 380), st('MONEDA ALTERNATIVA', 'gold', 80, 930, 0.9)]),
  sc([2], "MILES DE MONEDAS", [rain('eth,sol,btc', 26, 'down'), st('MILES', 'green', 150, 930, 0.8)], 'green'),
  sc([3], "BITCOIN · 2009", [co('btc', 340, None, 330, 0.1, 'float'), odo('21.000.000', ' BTC', 120, 780, 0.6, '#ffd24d'), st('NACIÓ EN 2009', 'white', 72, 1080, 1.8)]),
  sc([4], "SERIAS O HUMO", [ic('skull', 360), st('MUCHAS DESAPARECIERON', 'red', 66, 930, 0.9)], 'red'),
  sc([5], "PARA QUÉ SIRVE", [ic('eye', 400), st('ENTIENDE EL PROYECTO', 'gold', 70, 940, 0.9)])],
 titulo="Qué son las altcoins y en qué se diferencian de Bitcoin",
 desc="Bitcoin es una; todas las demás son altcoins 🪙\n\nAltcoin significa moneda alternativa: cualquier criptomoneda que no sea bitcoin. Hay miles: Ethereum, Solana, XRP y muchas más. Bitcoin nació en 2009 como dinero digital con un límite de 21 millones; las altcoins tienen otros objetivos y otras reglas. Algunas son proyectos serios; muchas han desaparecido.\n\nAntes de mirar el precio, entiende para qué sirve. ¿Cuál es tu altcoin favorita? Te leo en comentarios 👇",
 tags=["altcoins", "bitcoin", "ethereum", "solana", "xrp", "criptomonedas", "criptoparaprincipiantes", "inversion", "finanzas", "4lphamarkets"],
 p=dict(kicker="ALTCOINS", cifra="2009", cifra_unidad="NACE BITCOIN", pregunta="¿Qué es una *altcoin*?", sub="Toda <b>criptomoneda</b> que no es <b>bitcoin</b>: hay miles.",
  antes=dict(t="BITCOIN", v="LÍMITE 21M"), hoy=dict(t="ALTCOINS", v="MILES"), versus_pie="UNA VS MILES DE MONEDAS", icono="question", pie_icono="ALTCOINS · BITCOIN", frase="Bitcoin es una; las demás son altcoins",
  veredicto=dict(pre1="¿QUÉ ES UNA", pre2="ALTCOIN?", centro="ALTCOIN", etq="NO BITCOIN", nota_etq="HAY", nota="MILES", lat=["ETH", "SOL"]),
  barras=dict(tit="1 VS MILES", sub="BITCOIN *VS ALTCOINS*", items=[dict(n="BITCOIN", s="1", v=1, claro=True), dict(n="ALTCOINS", s="miles", v=100)], nota="* ILUSTRATIVO · ESCALA NO REAL"),
  movil=dict(dia="sábado, 3 de enero de 2009", hora="9:41", notifs=[dict(app="BITCOIN", t="NACE LA RED", s="Se mina el primer bloque, el bloque génesis", rojo=True), dict(app="ALTCOINS", cuando="hace 2 min", t="Aparecen alternativas", s="Otras monedas, otras reglas")], cierre1="¿SERIA O", cierre2="HUMO?"),
  ticket=dict(tit_rojo="ALTCOIN", recibo="DEFINICIÓN", filas=[["SIGNIFICA", "ALTERNATIVA"], ["EJEMPLOS", "ETH · SOL · XRP"], ["BITCOIN", "LÍMITE 21M"], ["RIESGO", "MUCHAS MUEREN"]], gran="MILES", unidad="", gran_sub="de altcoins", sello="CUIDADO", banda="ALTCOINS · CRIPTO", fs=100)))
