def mg(fn, de, a, marcas=(), x=.5, y=.5, nombre="mg", ver=2.0, sale=.06):
    """MG de mg_planta con ventana de voz (de/a = anclas o (ancla, s))."""
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=sale, nombre=nombre, ver=ver)


# ======================================================================================================================
# mpm_colgate (18-dic-2026). Datos: investigacion.md (cada uno con fuente). Clips: busquedas.json (_escribir_busquedas.py,
# tramos revisados en hojas) → fuentes.json; recortes de rótulos/logos: _recortes.py.
# Mapas: mapas/xy.json («Lugar@mapa»), generados con _mapa_base.py.
# MENOS TEXTO, MÁS VISUAL (usuario 25-nov): nada encima del 3D salvo el contador y la placa «RECONSTRUCCIÓN»; listas = P.pasos.
# Animaciones nuevas (R48): 42 P.receta_vaso · 43 P.ojo_mito · 44 P.hogares · 3D pasta3d.py (rayas, llenado, ojo, mezcla, tubo).
CAMARA = {}
FUNDIDO = {}

from PIL import Image as _Im, ImageDraw as _Dr
import json as _json

_AQUI = os.path.dirname(os.path.abspath(__file__))
_XY = _json.load(open(os.path.join(_AQUI, "mapas", "xy.json"), encoding="utf-8"))
_FALTAN = []


def xy(lugar):
    return tuple(_XY[lugar][1:])


def _hay(slug):
    if os.path.exists(os.path.join(_PEG, slug + ".png")):
        return True
    _FALTAN.append(slug)
    return False


def pvs(en, slug, titulo, **kw):
    """pv() que no entra si falta la imagen (queda anotada en _FALTAN; `chequeo` la reporta como promesa sin cumplir)."""
    return pv(en, slug, titulo, **kw) if _hay(slug) else None


ESTACIONES = [("Ingredientes", "silo"), ("Pesado", "bascula"), ("Base líquida", "agua"), ("Espesante", "polvo"), ("Activos", "matraz"),
              ("Abrasivo", "molino"), ("Mezcla al vacío", "vacio"), ("Tubo", "tubo"), ("Cuadrito", "cuadrito"), ("Llenado", "llenadora"),
              ("Sellado", "sellado"), ("Caja", "caja")]


def plano(activa, de, a, marcas=(), sub=None):
    """FIRMA: plano de la línea a pantalla completa (estación activa o recorrido con marcas)."""
    return dict(tipo="pantalla", fn=P.plano(ESTACIONES, activa, "Así se hace la pasta Colgate", sub=sub, pieza="tubo"),
                de=de, a=a, marcas=list(marcas), entra=.4, sale=.4, nombre=f"plano {activa}", ver=3.0)


def est(n, nombre, frase, dur_plano=2.6):
    return [plano(n - 1, (frase, -.15), (frase, dur_plano), sub=f"Estación {n} de 12 · {nombre} · dibujo didáctico")]


def et(texto, sub, de, dur=2.6, x=.50, y=.20):
    return mg(P.etiqueta(texto, sub), de, (de, dur), x=x, y=y, nombre="etiqueta " + texto.lower()[:18])


def cf(valor, titulo, texto, de, a, y=.17, x=.42, **kw):
    """Cifra clave, CHICA y contra el borde (nunca al centro)."""
    return mg(P.cifra(valor, titulo=titulo, texto=texto, w=kw.pop("w", 900), h=kw.pop("h", 280), **kw), de, a, x=x, y=y,
              nombre="cifra " + texto.lower()[:16])


def ps(items, de, a, marcas, titulo=None, x=.50, y=.80, nombre="pasos", **kw):
    return mg(P.pasos(items, titulo, **kw), de, a, marcas, x=x, y=y, nombre=nombre)


def _placa(titulo, sub, color):
    """Placa chica abajo a la izquierda: de dónde es el clip, o RECONSTRUCCIÓN en el 3D (cada imagen por identidad)."""
    f1, f2 = P.fuente("b", 26, "Bold Condensed"), P.fuente("b", 19, "SemiBold Condensed")
    w = max(300, min(620, int(15 * max(len(titulo), len(sub or "")) + 60)))
    h = 64 if sub else 46

    def fn(dt, dur, marcas):
        im = _Im.new("RGBA", (w, h), (0, 0, 0, 0))
        d = _Dr.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 6, fill=(15, 18, 22, 190))
        if color == "ref":
            P._franjas(d, 6, 8, 22, h - 8, 255, paso=7)
            col = P.AMARILLO
        else:
            d.rectangle((6, 8, 22, h - 8), fill=P.NARANJA + (255,))
            col = P.NARANJA
        P._txt(d, (34, 22 if sub else h / 2), titulo, f1, col, "lm")
        if sub:
            P._txt(d, (34, 46), sub, f2, P.HUESO, "lm", 230)
        return P._bgra(im, min(P._eo(dt / .4), max(0.0, (dur - dt) / .4)))
    return fn


# ESCENAS 3D: nucleo/pasta3d.py (arcilla) → tres_d/<toma>.mp4. Mientras no exista el archivo, el FX no entra.
def tres_d(toma, de, a, desde=0.0):
    ruta = os.path.join(_AQUI, "tres_d", f"{toma}.mp4")
    if not os.path.exists(ruta):
        _FALTAN.append("3d:" + toma)
        return []
    return [dict(tipo="video", ruta=ruta, de=de, a=a, desde=desde, recorte=0.0, entra=.25, sale=.25, nombre=f"3d {toma}"),
            dict(tipo="mg", fn=_placa("RECONSTRUCCIÓN 3D", "con las patentes y la empresa · no es la planta", "ref"),
                 de=de, a=a, x=.20, y=.935, sale=.06, nombre="placa 3d " + toma, ver=1.0)]


# placas de los clips que NO son de una planta de Colgate (cada imagen por identidad, §R32)
_MAQ = ("ASÍ FUNCIONA LA MÁQUINA", "fabricante de maquinaria · no es Colgate", "ref")
_PLACAS = {
    "YEM5eG7w8pc": ("COLGATE · MORRISTOWN, TENNESSEE", "gobierno de Tennessee (TNECD)", "real"),
    "q6d-lT-sa2Y": ("COLGATE · GREENWOOD, EE. UU.", "video de la empresa", "real"),
    "s5C6EEghCkQ": ("COLGATE · TUBO RECICLABLE", "video de la empresa", "real"),
    "k3p7R280caw": ("PLANTA DE OTRA MARCA", "Aquafresh, Inglaterra · CNN 2013", "ref"),
    "6FXS_4Hwdwo": ("PASTA DENTAL · OTRA PLANTA", "How It's Made", "ref"),
    "dvY-TdqY_4M": ("PASTA DENTAL · OTRAS PLANTAS", "no es Colgate", "ref"),
    "E4oIQrZ917U": _MAQ, "KX5rhK3yyuE": _MAQ, "dWxrY8pkUXE": _MAQ, "AhoyvJKUp1g": _MAQ, "3aNyvA1Gjx8": _MAQ,
    "euPx7K2ULrE": _MAQ, "rB10xxvrsFk": _MAQ, "AeljcCFg0L8": _MAQ, "Tqm4cZ3xbJI": _MAQ,
    "TUvwSJpnc2o": ("ASÍ SE HACE UN TUBO", "fabricante de tubos · no es Colgate", "ref"),
    "CUJa0oGZJNc": ("COMERCIAL DE COLGATE · 1958", None, "real"),
    "Rm6HgDpd1VU": ("COMERCIAL DE COLGATE · 1953", None, "real"),
    "gsa_Q-7MIdc": ("COMERCIAL DE COLGATE · 1952", None, "real"),
    "brYwwjtVslI": ("COMERCIAL DE COLGATE · MÉXICO", None, "real"),
    "pNWT8gnFkts": ("COMERCIAL DE COLGATE · MÉXICO, 1988", None, "real"),
    "NixqzS9bgu8": ("COLGATE · VIDEO DE LA EMPRESA", None, "real"),
    "ob3bMBRyhBE": ("COLGATE · VIDEO DE LA EMPRESA", None, "real"),
}
_fp = os.path.join(_AQUI, "fuentes.json")
_fu = _json.load(open(_fp, encoding="utf-8")) if os.path.exists(_fp) else {}
_EXJ = _json.load(open(os.path.join(_AQUI, "_extra.json"), encoding="utf-8")) if os.path.exists(os.path.join(_AQUI, "_extra.json")) else {}
_SIN_PLACA = {f"scene-{int(b):03d}" for b in _EXJ if str(b).isdigit()}   # beats armados con pedazos: placa por pedazo
_REF = [dict(tipo="mg", fn=_placa(*_PLACAS[v["video"]]), de=k, a=k + ":fin", x=.18, y=.935, sale=.06, nombre="placa " + k, ver=1.0)
        for k, v in sorted(_fu.items()) if k.startswith("scene-") and v.get("video") in _PLACAS and k not in _SIN_PLACA]

# 9,000 millones de tubos al año (Bloomberg 2022, dicho de la empresa) ÷ 365 ÷ 86 400 s = 285,4 por segundo ≈ 17,000 por minuto
ESTRELLA_CONTADOR = 9e9 / 365 / 86400

FX = [
    # ---------------------------------------------------------------- firma: contador (todo el video hasta el cierre)
    mg(P.contador_produccion(ESTRELLA_CONTADOR, "TUBOS", "HIZO ESTA MARCA DESDE QUE EMPEZÓ ESTE VIDEO",
                             nota="9,000 millones de tubos al año entre los segundos del año"),
       0, ("fabricó más de doscientos mil tubos|fin", .6), x=.855, y=.085, nombre="contador tubos", ver=1.0),

    # ---------------------------------------------------------------- gancho
    *tres_d("rayas", 0, ("Y alguna vez te preguntaste", -.1), desde=8.0),
    et("¿CÓMO LE METEN LAS RAYAS?", None, "Y alguna vez te preguntaste", dur=3.2, y=.22),
    ps([("tubo", "Blanco"), ("tubo", "Rojo"), ("tubo", "Azul")], ("Lo lógico sería pensar", -.1), ("Pues no", -.05),
       ["Lo lógico sería pensar", "Uno para cada color", ("Uno para cada color", .5)], titulo="¿Compartimentos?", nombre="pasos compartimentos"),
    mg(P.sellos(["NO"], pie="UN SOLO HUECO"), ("Pues no", -.05), ("adentro hay un solo hueco|fin", .6), x=.72, y=.40, nombre="sello pues no"),
    *tres_d("llenado", ("El tubo también se llena al revés", -.1), ("por la parte de abajo|fin", .3), desde=2.0),
    pvs(("Y el cuadrito de color", -.1), "marca_ojo", "El cuadrito", dur=3.8, x=.74, y=.44, tam=420),
    et("NO ES LO QUE TE CONTARON", None, "no significa lo que te contaron", dur=2.4, x=.32, y=.22),
    cf(9000, "TUBOS AL AÑO · SOLO ESTA MARCA", "9,000 MILLONES", ("fabrica unos nueve mil millones", -.2),
       ("fabrica unos nueve mil millones de tubos al año|fin", .8), y=.80),
    pvs("Hoy entramos a ver cómo se hace", "triple_accion_ancho", "Colgate", dur=3.4, x=.26, y=.46, tam=480, estancia="flota"),
    plano(None, ("Y el negocio que hay detrás", -.1), ("Y mira la esquina", -.1), sub="12 estaciones, del polvo a la caja"),
    et("MIRA LA ESQUINA", None, "Y mira la esquina", dur=2.8, x=.58, y=.24),

    # ---------------------------------------------------------------- origen
    mapa("norteamerica", [xy("Nueva York@norteamerica") + ("Nueva York · 1806", "meta", None)], "Todo empieza en Nueva York",
         ("Vende jabón y velas|fin", .2), ["Todo empieza en Nueva York"], ventana=True, x=.30, y=.40, entrada="foco"),
    pvs("Un joven, William Colgate", "william_colgate", "William Colgate", dur=5.2, x=.76, y=.46, tam=470, marco="polaroid"),
    ps([("olla", "Jabón"), ("lata", "Velas"), ("tubo", "Pasta", "x")], ("No vende pasta de dientes", -.1), ("Vende jabón y velas|fin", .6),
       ["No vende pasta de dientes", "Vende jabón", "y velas"], titulo="Nueva York, 1806", nombre="pasos jabon"),
    mg(P.linea_tiempo("DE JABONERA A PASTA", [("1806", "Jabón y velas"), ("1873", "Pasta en frasco"), ("1896", "Pasta en tubo")]),
       ("Durante más de sesenta años", -.1), ("Colgate no inventó el tubo", -.2),
       ["Durante más de sesenta años", "La primera pasta llega hasta 1873", "En 1896 llega la idea"], y=.82, nombre="linea origen"),
    pvs(("venía en un frasco", -.2), "colgate_frasco", "Frasco de 1873 · RECREACIÓN", dur=5.0, x=.70, y=.52, tam=420),
    pvs("la pasta en tubo plegable", "colgate_ribbon", "Colgate en tubo", dur=3.4, x=.26, y=.40, tam=400),
    et("NO LO INVENTÓ", "un dentista de Connecticut, años antes", "Colgate no inventó el tubo", dur=3.6, y=.22),
    pvs("Y aquellos primeros tubos eran de metal", "tubo_plomo", "Tubo de metal de la época", dur=4.4, x=.74, y=.44, tam=420),
    mg(P.sellos(["ESTAÑO", "PLOMO"], pie="LOS PRIMEROS TUBOS"), ("De estaño, y luego de plomo", -.1), ("De estaño, y luego de plomo|fin", 1.0),
       x=.30, y=.40, nombre="sellos metal"),
    et("1928", "Colgate + Palmolive", "En 1928 se une", dur=3.0, y=.22),
    pvs("la del jabón Palmolive", "palmolive_jabon", "Jabón Palmolive", dur=3.4, x=.74, y=.44, tam=400),
    pvs("De ahí sale el nombre", "colgate_palmolive_logo", "Colgate-Palmolive", dur=3.6, x=.30, y=.46, tam=480),
    pvs("empieza a cotizar en la bolsa", "nyse", "Bolsa de Nueva York · 1930", dur=4.0, x=.74, y=.44, tam=440),
    et("DE LAS MÁS ANTIGUAS", "de la bolsa de Nueva York", "Hoy es una de las empresas más antiguas", dur=3.2, y=.82),

    # ---------------------------------------------------------------- suscripción
    pvs("casi nadie de los que ven Mil por Minuto", "logo_mpm", "Mil por Minuto", dur=4.0, x=.84, y=.80, tam=380),
    mg(P.etiqueta("SUSCRÍBETE", "es gratis"), "suscríbete. Es gratis", ("abrir la siguiente fábrica|fin", .3), x=.50, y=.80,
       nombre="etiqueta suscribete"),
    pvs("Cofia, bata y zapatos", "cofia", "La cofia", dur=3.0, x=.74, y=.44, tam=420),
    mg(P.sellos(["COFIA", "BATA", "ZAPATOS"], pie="PARA ENTRAR A LA LÍNEA"), ("Cofia, bata y zapatos", -.1), ("Vamos a la línea", -.1),
       x=.30, y=.40, nombre="sellos entrada"),

    # ---------------------------------------------------------------- la línea: estaciones 1-7
    *est(1, "Ingredientes", "Estación uno: los ingredientes"),
    ps([("polvo", "Polvos"), ("agua", "Líquidos"), ("silo", "Tolvas de acero")], ("Llegan como polvos y como líquidos", -.1),
       ("se mueven por toda la planta|fin", .3), ["Llegan como polvos", "y como líquidos", "en tolvas de acero"], nombre="pasos llegan"),
    pvs("Si lees la etiqueta de una Colgate Triple Acción", "triple_accion_ancho", "Colgate Triple Acción", dur=3.6, x=.76, y=.44, tam=480, estancia="flota"),
    mg(P.receta_vaso([("Agua", (30, "unos 30 %"), (90, 160, 230)), ("Carbonato de calcio", (35, "20-50 %"), (232, 228, 214)),
                      ("Sorbitol, espesante, flúor, sabor…", (35, "el resto"), (120, 200, 170))],
                     titulo="LA RECETA", nota="pasta blanca típica · Colgate y Silverson"),
       ("el ingrediente número uno no es el flúor", -.1), ("sin rayar el esmalte|fin", .6),
       ["Es agua", "El número dos es carbonato", "Es lo que pule el diente"], x=.32, y=.50, nombre="receta vaso"),
    pvs("piedra caliza molida muy fina", "carbonato_calcio", "Carbonato de calcio", dur=3.8, x=.80, y=.42, tam=400),
    *est(2, "Pesado", "Estación dos: el pesado"),
    et("NADA AL TANTEO", "cada ingrediente se pesa", "porque una receta así no se hace al tanteo", dur=3.0, y=.22),
    *est(3, "Base líquida", "Estación tres: la base líquida"),
    ps([("agua", "Agua"), ("frasco", "Sorbitol o glicerina")], ("Primero va el agua", -.1), ("que la pasta no se seque", 2.2),
       ["Primero va el agua", "junto con sorbitol o glicerina"], titulo="Base líquida", nombre="pasos base"),
    et("QUE NO SE SEQUE", None, "que la pasta no se seque", dur=2.8, y=.22),
    *est(4, "Espesante", "Estación cuatro: el espesante"),
    pvs("se quede quieta sobre el cepillo", "cepillo", "La tira, quieta", dur=3.4, x=.74, y=.44, tam=420),
    mg(P.sellos(["GRUMOS"], pie="SI ENTRA DE GOLPE"), ("se hace grumos", -.1), ("Por eso se mezcla primero aparte|fin", .5),
       x=.70, y=.40, nombre="sello grumos"),
    *est(5, "Activos", "Estación cinco: los activos"),
    ps([("matraz", "Flúor · ~0.3 %"), ("frasco", "Sacarina · ~0.2 %")], ("Aquí entra el flúor", -.1), ("la endulza sin azúcar|fin", .4),
       ["Aquí entra el flúor", "y la sacarina"], titulo="Los activos", nombre="pasos activos"),
    pvs("y la sacarina", "sacarina", "Sacarina", dur=3.2, x=.74, y=.40, tam=420),
    *est(6, "Abrasivo", "Estación seis: el abrasivo"),
    et("POCO A POCO", "cuesta mojarlo", "Entra después, poco a poco", dur=3.0, y=.22),
    *est(7, "Mezcla al vacío", "Estación siete"),
    et("AL VACÍO", None, "se mezcla al vacío", dur=2.6, y=.22),
    *tres_d("mezcla", ("Todos los polvos traen aire", -.2), ("y las burbujas suben y desaparecen|fin", .3)),
    ps([("hoja", "Menta"), ("polvo", "Detergente")], ("entran el sabor a menta y el detergente", -.1), ("Sí, detergente", 1.0),
       ["entran el sabor a menta", "y el detergente"], titulo="Al final", nombre="pasos final mezcla"),
    et("¡ESPUMA!", "por eso va al último", "Es el que hace la espuma", dur=3.0, y=.22),

    # ---------------------------------------------------------------- trivia (pregunta)
    mg(P.trivia("¿Cuántos tubos de pasta de dientes se venden en el mundo cada año?", ["2,000 millones", "20,000 millones", "200,000 millones"],
                correcta=None, cabecera="PREGUNTA RÁPIDA"),
       ("Pregunta rápida", -.1), ("antes de que te la diga|fin", .6),
       ["¿A, dos mil millones", "¿B, veinte mil millones", "¿O C, doscientos mil millones"],
       y=.48, nombre="trivia pregunta"),

    # ---------------------------------------------------------------- las rayas
    ps([("tanque", "Blanco"), ("tanque", "Rojo"), ("tanque", "Azul")], ("Cada color se prepara en su propio tanque", -.1),
       ("hasta el último momento|fin", .4), ["Cada color se prepara", "con su propio colorante", "se mantienen separados"],
       titulo="Un tanque por color", nombre="pasos tanques"),
    pvs("lo patentó un inventor estadounidense en 1955", "patente_1957", "Patente US 2,789,731 · 1955-1957", dur=5.6, x=.70, y=.46, tam=520),
    pvs("La propia Colgate patentó su versión en 1990", "patente_1990", "Patente de Colgate · 1990", dur=5.0, x=.30, y=.46, tam=500),
    mg(P.sellos(["SIN TUBITOS", "SIN COMPARTIMENTOS", "SIN TRUCOS"], pie="HOY, SEGÚN LA EMPRESA"), ("Ni tubitos", -.2),
       ("ni trucos en la tapa|fin", .8), x=.50, y=.40, nombre="sellos hoy"),
    *tres_d("rayas", ("llena el tubo con los colores a la vez", -.1), ("avanza en bloque", -.1), desde=0.0),
    et("AVANZA EN BLOQUE", "no fluye como un líquido", "avanza en bloque", dur=3.2, y=.22),
    pvs("las rayas salen por fuera", "pasta_rayas", "Rayas por fuera", dur=3.6, x=.74, y=.44, tam=440),
    mapa("mundo", [xy("Maidenhead@mundo") + ("Inglaterra · planta de otra marca", "meta", None)], "En una planta de otra marca",
         ("solo para revisar que los colores", -.2), ["en Inglaterra"], ventana=True, x=.72, y=.50, entrada="foco"),
    et("TUBOS DE PRUEBA", "transparentes", "llenan tubos transparentes de prueba", dur=3.4, x=.26, y=.22),
    et("MEDIO GRIS", "al final, todo revuelto", "al final sí sale todo revuelto", dur=3.2, y=.22),

    # ---------------------------------------------------------------- la línea: estaciones 8-12
    *est(8, "Tubo", "Estación ocho: el tubo"),
    *tres_d("tubo", ("El tubo clásico se hace de una lámina", -.1), ("ya con la tapa puesta|fin", .3)),
    pvs("Con el fondo abierto", "tubo_hdpe", "Fondo abierto", dur=2.6, x=.74, y=.44, tam=400),
    *est(9, "Cuadrito", "Estación nueve: el cuadrito"),
    *tres_d("ojo", ("Cada tubo gira en su lugar", -.1), ("y que el sello quede derecho", 1.0)),
    mg(P.sellos(["RECHAZADO"], pie="SIN CUADRITO, AFUERA"), ("Si el sensor no lo encuentra", -.1), ("el tubo se va para afuera|fin", .8),
       x=.70, y=.40, nombre="sello rechazo"),
    *est(10, "Llenado", "Estación diez: el llenado"),
    *tres_d("llenado", ("Los tubos van de cabeza", -.1), ("es lo último que se hace en la fábrica|fin", .2)),
    *est(11, "Sellado", "Estación once: el sellado"),
    ps([("presion", "Aire caliente"), ("prensa", "Mordazas"), ("etiqueta", "Código del lote")], ("Aire caliente derrite la orilla", -.1),
       ("queda grabado el código del lote|fin", .5), ["Aire caliente derrite", "unas mordazas la aplastan", "queda grabado el código"],
       titulo="El sello", nombre="pasos sello"),
    *est(12, "Caja", "Estación doce: la caja"),
    ps([("tubo", "Tubo"), ("caja", "Caja"), ("tarima", "Tarima")], ("Cada tubo entra a su caja", -.1), ("un robot las acomoda en tarimas|fin", .5),
       ["Cada tubo entra a su caja", "las cajas a otras cajas", "un robot las acomoda"], nombre="pasos caja"),
    mapa("norteamerica", [xy("Morristown@norteamerica") + ("Morristown, Tennessee", "meta", None)],
         "Una de las plantas de la marca está en Morristown", ("suficiente para surtir a toda Norteamérica|fin", .3),
         ["Una de las plantas de la marca"], ventana=True, x=.28, y=.44, entrada="mesa"),
    et("MILES DE LIBRAS POR HORA", "según el gobierno de Tennessee", "miles de libras de pasta por hora", dur=3.6, x=.74, y=.34),

    # ---------------------------------------------------------------- la escala
    et("LA ESCALA", None, "Ahora, la escala", dur=2.4, y=.82),
    cf(9000, "MILLONES DE TUBOS AL AÑO · SOLO ESTA MARCA", "9,000 MILLONES", ("Nueve mil millones de tubos al año, solo", -.1),
       ("solo de esta marca|fin", .5), y=.20),
    mg(P.cuenta(["9,000 MILLONES DE TUBOS AL AÑO", "÷ 365 DÍAS", "÷ 1,440 MINUTOS"], "≈ 17,000 POR MINUTO", titulo="LA CUENTA"),
       ("Son unos diecisiete mil tubos por minuto", -.2), ("Diecisiete Mil por Minuto|fin", .6),
       ["Son unos diecisiete mil", ("Son unos diecisiete mil", .8), ("Son unos diecisiete mil", 1.6), "diecisiete mil tubos por minuto"],
       x=.30, y=.46, nombre="cuenta por minuto"),
    et("17 MIL POR MINUTO", "el canal se queda corto", "Diecisiete Mil por Minuto", dur=3.0, x=.60, y=.26),
    cf(41.3, "DE LO QUE SE GASTA EN PASTA DENTAL EN EL MUNDO", "41 DE CADA 100 DÓLARES", ("Y de todo el dinero que se gasta", -.1),
       ("terminan en esta empresa|fin", .6), y=.80),
    pvs("una consultora que mide lo que hay en las alacenas", "kantar_logo", "Kantar · Brand Footprint", dur=3.6, x=.74, y=.42, tam=420),
    ps([("copa", "1.º Coca-Cola"), ("copa", "2.º Colgate")], ("la segunda marca más elegida del planeta", -.1), ("Solo detrás de Coca-Cola|fin", .6),
       ["la segunda marca más elegida", "Solo detrás de Coca-Cola"], titulo="Kantar 2018", nombre="pasos kantar 2018"),
    mg(P.hogares(.616, "6 DE CADA 10", "hogares del mundo la compraron · Kantar 2018"), ("Y con un dato que ninguna otra tenía", -.1),
       ("seis de cada diez hogares del mundo|fin", 1.2), ["Y con un dato que ninguna otra", "seis de cada diez hogares"],
       x=.50, y=.48, nombre="hogares"),
    pvs("un detergente la pasó", "omo", "Omo", dur=3.6, x=.74, y=.44, tam=400),
    ps([("copa", "Coca-Cola"), ("copa", "Omo"), ("copa", "Colgate")], ("en el ranking de 2025", -.1), ("Pero sigue en el podio|fin", .8),
       ["en el ranking de 2025", "un detergente la pasó", "Pero sigue en el podio"], titulo="Kantar 2025", nombre="pasos kantar 2025"),

    # ---------------------------------------------------------------- el negocio
    et("EL DINERO", None, "Ahora, el dinero", dur=2.4, y=.82),
    cf(20382, "VENTAS DE COLGATE-PALMOLIVE · 2025", "$20,382 MILLONES", ("vendió veinte mil trescientos ochenta y dos", -.2),
       ("ochenta y dos millones de dólares|fin", .8), prefijo="$", y=.20),
    mg(P.barras("DE CADA 100 DÓLARES QUE VENDE · 2025", [("Boca: pasta, cepillos, enjuague", 44), ("Hill's: perro y gato", 23),
                                                          ("Cuidado personal", 17), ("Hogar", 16)], "", decimales=0, resalta=0, w=1200),
       ("Casi la mitad de eso", -.1), ("que vendió más de cuatro mil seiscientos", -.3),
       ["Casi la mitad de eso", "la segunda parte más grande", "Es comida para perro y gato"], y=.78, nombre="barras negocio"),
    pvs("La empresa es dueña de la marca Hill's", "hills", "Hill's", dur=4.4, x=.74, y=.36, tam=440),
    cf(4613, "VENTAS DE HILL'S · 2025", "$4,613 MILLONES", ("más de cuatro mil seiscientos millones", -.2), ("Lo más interesante es el margen", -.1),
       prefijo="$", x=.34, y=.20),
    mg(P.cuenta(["VENDE $100", "− LO QUE CUESTA FABRICAR ~$40", "TODAVÍA FALTA: PUBLICIDAD, SUELDOS, IMPUESTOS"], "LE QUEDAN ~$60",
                titulo="EL MARGEN BRUTO · 60.1 %"),
       ("De cada cien dólares que vende", -.2), ("de cuánto vale una marca que todo el mundo reconoce|fin", .4),
       ["De cada cien dólares que vende", "unos sesenta le quedan", "Ojo: de ahí todavía", "Pero da una idea"],
       x=.32, y=.46, nombre="cuenta margen"),
    pvs("Su gran rival es Crest", "crest_ancho", "Crest · Procter & Gamble", dur=4.4, x=.74, y=.42, tam=480, estancia="flota"),
    cf(30, "DEL CUIDADO BUCAL DEL MUNDO · SEGÚN P&G", "CASI 30 %", ("dice tener casi treinta", -.2), ("de cada cien dólares del mundo|fin", .6),
       y=.75),

    # ---------------------------------------------------------------- México
    cf(4776, "VENTAS EN LATINOAMÉRICA · 2025", "$4,776 MILLONES", ("¿Y en Latinoamérica?", -.1), ("Y el país que más empujó", -.1),
       prefijo="$", y=.20),
    mapa("norteamerica", [xy("Guanajuato@norteamerica") + ("Guanajuato · su planta más grande", "inicio", None),
                          xy("San José Iturbide@norteamerica") + ("San José Iturbide · centro de distribución", "meta", None)],
         "Y el país que más empujó ese crecimiento fue México", ("por donde sale la mitad de todo lo que vende en México|fin", .4),
         ["su planta de Guanajuato", "En San José Iturbide"], titulo="Colgate en México", ventana=True, x=.30, y=.42, entrada="pliegue"),
    et("100 AÑOS EN MÉXICO", None, "En 2026 cumplió cien años en el país", dur=3.4, x=.72, y=.22),
    et("LA MÁS GRANDE DEL MUNDO", "según la empresa", "es la más grande que tiene en el mundo", dur=3.4, x=.72, y=.22),
    ps([("planta", "100,000 m²"), ("caja", "La mitad de México")], ("cien mil metros cuadrados", -.1),
       ("todo lo que vende en México|fin", .5), ["cien mil metros cuadrados", "sale la mitad de todo"], titulo="El centro de distribución",
       x=.70, y=.84, nombre="pasos cedis"),
    et("HECHA EN MÉXICO PARA EE. UU.", None, "De México incluso sale pasta para Estados Unidos", dur=3.4, y=.22),
    mg(P.sellos(["«LA COLGATE»"], pie="ASÍ LE DICEN A LA PASTA"), ("se le dice la Colgate", -.1), ("aunque sea de otra marca|fin", .6),
       x=.70, y=.40, nombre="sello la colgate"),
    pvs(("lo protagonizó nada menos que Hugo Sánchez", -.6), "hugo_sanchez", "Hugo Sánchez · comercial de 1988", dur=6.0, x=.50, y=.50, tam=640),   # el clip del comercial trae marca de agua de otro canal al centro: va la imagen grande
    pvs("la autoridad sanitaria de México", "cofepris_logo", "COFEPRIS", dur=3.6, x=.26, y=.40, tam=380),
    pvs("la Colgate Total Clean Mint", "clean_mint_ancho", "Colgate Total Clean Mint", dur=4.6, x=.74, y=.44, tam=480, estancia="flota"),
    et("AGOSTO 2025", "retiro de UNA presentación", "En agosto de 2025", dur=3.4, x=.40, y=.22),
    mapa("mundo", [xy("Uruguay@mundo") + ("Uruguay · un saborizante nuevo", "meta", None)], "En Uruguay",
         ("un saborizante nuevo|fin", .6), ["En Uruguay"], ventana=True, x=.30, y=.40, entrada="foco"),
    et("SOLO ESA PRESENTACIÓN", "el resto no entró en el aviso", "El resto de las pastas de la marca", dur=3.4, x=.70, y=.22),

    # ---------------------------------------------------------------- mitos
    et("MITOS VS. DATOS", None, "Vamos a separarlos con datos", dur=2.6, y=.82),
    mg(P.ojo_mito(), ("En internet circula que el verde", -.1), ("lo de los colores es un rumor viejo|fin", .4),
       ["En internet circula", "Falso", "Es la marca para el sensor"], x=.50, y=.46, nombre="ojo mito"),
    mg(P.sellos(["UN SOLO HUECO"], pie="LA FÍSICA HACE EL RESTO"), ("Hoy, no", -.1), ("la física hace el resto|fin", .6), x=.50, y=.40,
       nombre="sello hueco"),
    pvs("el jugo de naranja sabe horrible", "jugo_naranja", "Jugo de naranja", dur=4.0, x=.74, y=.42, tam=420),
    ps([("polvo", "Detergente de la espuma"), ("hoja", "Lo dulce, apagado", "x")], ("Por el detergente de la espuma", -.1),
       ("y deja pasar lo amargo|fin", .5), ["Por el detergente", "Apaga por un rato"], nombre="pasos jugo", w_item=330),
    mg(P.sellos(["CIERTO"], pie="LO EXPLICA LA MISMA MARCA"), ("Esta sí es cierta", -.1), ("la explica la misma marca|fin", .6),
       x=.30, y=.40, nombre="sello cierto"),
    et("8 DE CADA 10 DENTISTAS", "¿de verdad?", "¿ocho de cada diez dentistas", dur=3.0, y=.22),
    mg(P.sellos(["PROHIBIDO"], pie="REINO UNIDO · 2007"), ("le prohibieron ese anuncio", -.1), ("casi igual de recomendada|fin", .6),
       x=.70, y=.40, nombre="sello prohibido"),
    pvs("Es de unos chicles sin azúcar", "trident", "Chicles Trident", dur=4.0, x=.74, y=.44, tam=420),
    pvs("un escudo invisible llamado Gardol", "gardol_anuncio", "Gardol · anuncio de los 50", dur=5.0, x=.72, y=.44, tam=480),
    mg(P.sellos(["DETERGENTE"], pie="ESO ERA EL «GARDOL»"), ("Era, otra vez, un tipo de detergente", -.1), ("un tipo de detergente|fin", .8),
       x=.30, y=.40, nombre="sello gardol"),
    pvs("tenías que entregar el tubo viejo", "guerra_tubos", "Entrega tu tubo viejo · 1942", dur=5.6, x=.72, y=.44, tam=500),

    # ---------------------------------------------------------------- cierre
    plano(None, ("piensa en todo lo que pasó", -.1), ("La respuesta de la trivia", -.3),
          marcas=["piensa en todo lo que pasó", "Agua y piedra caliza", ("Agua y piedra caliza", .7), ("Agua y piedra caliza", 1.3),
                  "Un tanque al que le sacan el aire", ("Un tanque al que le sacan el aire", .9), "Colores acomodados",
                  "Un tubo que se llena de cabeza", ("Un tubo que se llena de cabeza", .7), "Y un cuadrito que solo existe",
                  ("Y un cuadrito que solo existe", 1.2), ("sepa dónde cortar", .1)],
          sub="Del polvo a la caja"),
    mg(P.trivia("¿Cuántos tubos de pasta de dientes se venden en el mundo cada año?", ["2,000 millones", "20,000 millones", "200,000 millones"],
                correcta=1, cabecera="TRIVIA · LA RESPUESTA"),
       ("La respuesta de la trivia", -.1), ("Y casi la mitad salen", -.1),
       [("La respuesta de la trivia", 0), ("La respuesta de la trivia", .15), ("La respuesta de la trivia", .3), "la B."],
       y=.48, nombre="trivia respuesta"),
    mg(P.etiqueta("MÁS DE 200,000", "tubos mientras veías"), "Y el contador de la esquina", ("más de doscientos mil tubos|fin", .6),
       x=.58, y=.24, nombre="etiqueta contador final"),
    mg(P.etiqueta("¿QUÉ MARCA SIGUE?", "dímelo en los comentarios"), "dime cuál en los comentarios", ("dime cuál en los comentarios|fin", .4),
       x=.50, y=.24, nombre="etiqueta siguiente"),
    pvs("Y suscríbete a Mil por Minuto", "logo_mpm", "Suscríbete", dur=4.6, x=.50, y=.50, tam=520),
] + _REF

# ---- beats armados con varios planos (revisión de medios): medios/_extra/ + _extra.json
_EX = os.path.join(_AQUI, "_extra.json")
if os.path.exists(_EX):
    for _b, _ps in _json.load(open(_EX, encoding="utf-8")).items():
        if not str(_b).isdigit():
            continue
        for _p in _ps:
            _r = os.path.join(_AQUI, "medios", "_extra", _p["archivo"])
            if os.path.exists(_r):
                _sid = f"scene-{int(_b):03d}"
                FX.insert(0, dict(tipo="video", ruta=_r, de=(_sid, float(_p["desde_beat"])), a=(_sid, float(_p["desde_beat"]) + float(_p["dura"])),
                                  desde=0.0, entra=0.0, sale=0.0, nombre="pedazo " + _p["archivo"]))
                _vid = _p.get("url", "")[-11:]
                if _vid in _PLACAS:
                    FX.append(dict(tipo="mg", fn=_placa(*_PLACAS[_vid]), de=(_sid, float(_p["desde_beat"])), a=(_sid, float(_p["desde_beat"]) + float(_p["dura"])),
                                   x=.18, y=.935, sale=.06, nombre="placa " + _p["archivo"], ver=1.0))

FX = [f for f in FX if f]
if _FALTAN:
    print("efectos: faltan", sorted(set(_FALTAN)))

ROTULOS = []
SFX = {
    "aprieta": ("Squeezing a toothpaste tube, soft squelch of thick paste coming out, close", 2),
    "golpe_metal": ("Heavy industrial metal clank, a factory machine stamping once, short", 2),
    "maquina": ("Toothpaste factory ambience, filling machines and conveyor belts humming softly, steady loop", 10),
    "vacio": ("Industrial vacuum pump hiss and low hum, air being sucked out of a steel tank", 5),
    "sello_calor": ("Hot air blower whoosh then metal jaws pressing shut with a clack, factory machine", 3),
    "caja": ("Cash register ka-ching, bright and short", 2),
    "sello": ("Rubber stamp hitting paper hard, single thud", 1),
    "pitido": ("Short electronic factory sensor beep, single tone", 1),
}
PISTAS = [dict(sfx="aprieta", en=("Aprietas el tubo y sale una tira", .1), vol=.70), dict(sfx="aprieta", en=("si aprietas el tubo hasta el último gramo", .8), vol=.55)]
PISTAS += [dict(sfx="golpe_metal", en=f"Estación {n}", vol=.40) for n in
           ("uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce")]
PISTAS += [dict(sfx="maquina", de="Estación uno: los ingredientes", a=("Pregunta rápida", -.3), vol=.09),
           dict(sfx="maquina", de="Estación ocho: el tubo", a=("Ahora, la escala", -.3), vol=.09),
           dict(sfx="vacio", en=("Así que se le saca el aire al tanque", -.2), vol=.28),
           dict(sfx="pitido", en=("un sensor de luz encuentra", .6), vol=.35),
           dict(sfx="sello_calor", en=("Aire caliente derrite la orilla", -.1), vol=.30),
           dict(sfx="caja", en="veinte mil trescientos ochenta y dos", vol=.28), dict(sfx="caja", en="cuatro mil seiscientos millones", vol=.28),
           dict(sfx="sello", en=("Pues no", -.05), vol=.40), dict(sfx="sello", en=("le prohibieron ese anuncio", .3), vol=.40),
           dict(sfx="sello", en=("Era, otra vez, un tipo de detergente", .2), vol=.36)]
