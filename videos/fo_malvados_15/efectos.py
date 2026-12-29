# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 15 personajes más MALVADOS de Fallout» (SECUENCIA YT, Radio Yermo, 28-dic-2026).
Kit Pip-Boy `nucleo/mg_fo.py` + 7 animaciones NUEVAS (R48) de `nucleo/mg_fo_malvados.py`: `recibo` (gancho), `identidad` (Eden, p10),
`cerebro` (Tobar, p9), `lata` (Collins, p8), `ventilacion` (Richardson, p3), `correos` (University Point, p2) y `voces` (el Maestro, p1b);
datos en mg_datos.py. Tomas de mapa = Kit ATLAS 3D (atlas/final); `NV` = capa de p15-p11, que se quita sola donde una toma la cubre.
Fuentes: investigacion.md. «fx --seco» y «fx hoja» en turno.
"""
import json
import os

import mg_datos as MD
import mg_fo as F
import mg_fo_malvados as X
import mg_fo_secretos as N
F._panel = N._panel   # 24-dic (§R72): panel opaco de verdad; el del kit deja transparente una de cada tres filas
import peg_estilos as PE

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "fo"
_CJ = os.path.join(_PEG, "_caras.json")
_CARAS = json.load(open(_CJ, encoding="utf-8")) if os.path.exists(_CJ) else {}


def P(slug):
    return os.path.join(_PEG, slug + ".png")


def pv(en, slug, titulo, dur=4.0, x=.18, y=.62, tam=380, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.76, y=.52, tam=520):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam, tema=TEMA_PEG), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.6, x=.16, y=.66, tam=300, zoom=2.2):
    """Camafeo de personaje con la CARA (R44): foco en el centro de cara medido (pegatinas/_caras.json)."""
    cx, cy = _CARAS.get(slug, (.5, .22))
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, (cx, cy, zoom), tema=TEMA_PEG), en=en, dur=dur, x=x, y=y,
                sale=.3, nombre="pegatina " + slug, ver=1.0)


def com(en, id_com, dur=7.0, x=.34, y=.30, giro=-2.0):
    """Tarjeta del comentario (R18/R50/R74): el id va junto al nombre que lee la voz (guion.py, cabecera)."""
    return dict(tipo="mg", fn=F.pegatina(P("com_" + id_com), None, 760, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + id_com, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5, marcas=None):
    d = dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)
    if marcas:
        d["marcas"] = list(marcas)
    return d


def puesto(en, n, titulo, sub, dur=3.4, y=.20):
    return mg_en(F.puesto(n, titulo, sub, 15, cab="LOS MÁS MALVADOS"), en, dur, f"puesto {n}", y=y)


def av(en, texto, sub=None, icono=None, dur=3.2, x=.70, y=.13):
    return mg_en(N.con_placa(F.aviso(texto, sub, icono=icono)), en, dur, "aviso " + texto, x=x, y=y)


def cont(en, valor, unidad, titulo, desde=0, dur=3.4, x=.76, y=.30):
    return mg_en(F.contador(valor, unidad, titulo, desde=desde), en, dur, "contador " + titulo, x=x, y=y)


def cons(en, lineas, dur=5.6, cab=None, sello="SOLO CONSOLA", marcas=None):
    return mg_en(F.consola(lineas, sello=sello, cab=cab), en, dur, "consola " + lineas[0][0], y=.17, marcas=marcas)


def fic(en, nombre, filas, texto=None, cab="EXPEDIENTE", dur=4.6, x=.74, y=.46, marcas=None):
    return mg_en(F.ficha(nombre, filas, texto, cab), en, dur, "ficha " + nombre, x=x, y=y, marcas=marcas)


_FM = ("monitor", "polaroid", "monitor", "rasgado", "monitor", "cristal")                     # 25-dic: antes las 27 fotos entraban igual (rebote)
_FE = ("glitch", "cae", "cortinilla", "enfoque", "tiras", "volteo", "ventana", "sello", "baldosas", "bisagra", "tijera")
_FS = ("inclina", "kenburns", "flota", "brillo", "quieta")
_NF = []


def foto(en, slug, titulo, dur=3.8, x=.76, y=.52, tam=640, giro=-2.0):
    """Captura REAL del juego (fallout.wiki) en grande, con su nombre; marco, entrada y estancia rotan."""
    import peg_anim as PA
    i = len(_NF); _NF.append(slug)
    m = _FM[i % len(_FM)]
    if m == "polaroid" and len(titulo) > 17: m = "monitor" if False else "cristal"   # la letra a mano de un título largo no se lee
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, marco=m, entrada=_FE[i % len(_FE)], estancia=_FS[i % len(_FS)], salida="funde")
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def nueva(en, cual, marcas, dur, y=.5):
    fn, _ = MD.CASOS[cual](dur)
    return mg_en(fn, en, dur, "NUEVA " + cual, y=y, marcas=marcas)


NV = [
    # ================= 15 · JEANNIE MAY
    cam("El motel del dinosaurio", "p15_jeannie", "Jeannie May", dur=4.0, x=.82, y=.58, tam=360),
    cam("Menos de Carla, la esposa", "p15_boone", "Boone", dur=4.0, x=.18, y=.58, tam=340),
    foto("se llevan solo a Carla", "p15_noche", "NOVAC", dur=4.0, x=.72),
    pv("Te pones la boina", "p15_boina_rec", "BOINA DE BOONE", dur=3.6, x=.22, y=.56, tam=460),
    foto("hace el resto", "p15_dinky", "DINKY", dur=3.4, x=.76, tam=600),
    foto("Guardó el recibo", "p15_recibo", "LA CAJA FUERTE", dur=4.4, x=.28),
    # ================= 14 · McLAFFERTY
    cam("Dirige la Crimson Caravan", "p14_alice", "Alice McLafferty", dur=4.4, x=.82, y=.58, tam=360),
    foto("Primero ardió la caravana", "p14_cassidy", "CARAVANA DE CASSIDY", dur=2.6, x=.24, tam=560),
    foto("Luego la de Griffin", "p14_griffin", "GRIFFIN WARES", dur=2.4, x=.52, y=.44, tam=560),
    foto("Luego la de Durable Dunn", "p14_dunn", "DURABLE DUNN", dur=3.0, x=.78, tam=560),
    cam("La ceniza es la firma", "p14_gloria", "Gloria Van Graff", dur=4.4, x=.82, y=.58, tam=360),
    cam("para que le compres a Cass", "p14_cass", "Cass", dur=5.0, x=.18, y=.58, tam=360),
    # ================= 13 · CURTIS
    cam("el coronel pone al capitán", "p13_hsu", "Coronel Hsu", dur=3.2, x=.18, y=.58, tam=340),
    cam("Curtis te recibe", "p13_curtis", "Capitán Curtis", dur=4.4, x=.82, y=.58, tam=380),
    foto("sube a la torre de control", "p13_torre2", "TORRE DE CONTROL", dur=4.4, x=.72),
    av("Se llama Picus", "NOMBRE EN CLAVE: PICUS", "Espía de la Legión", dur=4.0),
    cam("Y ya tenía listo al culpable", "p13_crenshaw", "Soldado Crenshaw", dur=5.0, x=.18, y=.58, tam=360),
    # ================= 12 · NERO
    foto("en el casino Gomorra", "p12_gomorra", "GOMORRA", dur=3.6, x=.74, tam=560),
    cam("Nero dirige a los Omertas", "p12_nero", "Nero", dur=3.6, x=.82, y=.58, tam=380),
    pv("César lleva meses pagándole", "p12_moneda", "DINERO DE LA LEGIÓN", dur=3.6, x=.24, y=.56, tam=520),
    cam("Para eso contrató a Clanden", "p12_clanden", "Clanden", dur=4.4, x=.18, y=.58, tam=360),
    foto("del casino de la competencia", "p12_ultra", "ULTRA-LUXE", dur=3.4, x=.74),
    cam("Dile a Big Sal", "p12_sal", "Big Sal", dur=4.4, x=.18, y=.58, tam=360),
    # ================= 11 · LANIUS
    cam("espera el general de César", "p11_lanius", "Legado Lanius", dur=4.6, x=.82, y=.56, tam=400),
    cam("César lo curó", "p12_cesar", "César", dur=3.6, x=.18, y=.58, tam=360),
    foto("Al final de New Vegas", "p11_campo", "CAMPAMENTO DEL LEGADO", dur=4.4, x=.74),
    foto("El Monstruo del Este", "p11_tienda", "EL MONSTRUO DEL ESTE", dur=4.0, x=.28),
]

FX = [
    # ================= GANCHO: la mejor animación del video
    foto("En Novac hay una viejita", "p15_jeannie", "JEANNIE MAY", dur=4.0, x=.85, y=.5, tam=520),
    nueva("Y adentro, un recibo", "recibo", ["Mil chapas", "Y quinientas más", "que venía en camino"], 11.6, y=.5),
    foto("Ella es apenas la número quince", "p1_maestro", "¿QUIÉN ES EL NÚMERO UNO?", dur=5.0, x=.5, y=.46, tam=980),
    puesto("Número quince#2", 15, "Jeannie May Crawford", "New Vegas · la señora del motel"),
    puesto("Número catorce", 14, "Alice McLafferty", "New Vegas · Crimson Caravan"),
    com("Luis Gael nos oyó", "Ugwe9PIrjQ8cYp-Wr8N4AaABAg", dur=7.0),
    puesto("Número trece", 13, "El capitán Curtis", "New Vegas · Campamento McCarran"),
    puesto("Número doce", 12, "Nero", "New Vegas · casino Gomorra"),
    puesto("Número once", 11, "El Legado Lanius", "New Vegas · el Monstruo del Este"),
    # ================= 10 · EDEN
    puesto("Número diez", 10, "John Henry Eden", "Fallout 3 · presidente del Enclave"),
    mg_en(F.radio(["Radio Enclave", "Galaxy News Radio", "Agatha"], 0, "John Henry Eden"), "su voz sale en la radio", 7.6, "radio Eden", y=.5),
    nueva("Cuando por fin llegas", "identidad", ["es una computadora", "No tuvo infancia", "y no tuvo perro", "Se inventó una vida", "leyendo sobre otros"], 12.6),
    foto("echar un frasco en el purificador", "p10_frasco", "VEF MODIFICADO", dur=5.0, x=.74, tam=640),
    mg_en(F.objetivo("Echar el virus en el purificador", "Elimina todo lo que tenga mutaciones", cab="MISIÓN DEL PRESIDENTE"), "El virus elimina todo", 5.0, "objetivo Eden", x=.32, y=.22),
    com("Rub quince escribió", "UgxDh_IzA5BVD8VgZWN4AaABAg", dur=7.6),
    av("su lógica da vueltas", "[CIENCIA 60]", "Lógica circular", dur=3.6, x=.26, y=.13),
    foto("el presidente se autodestruye", "p10_boom", "RAVEN ROCK", dur=4.0, x=.5, y=.48, tam=940),
    # ================= 9 · TOBAR
    puesto("Número nueve", 9, "Tobar, el barquero", "Fallout 3 · Point Lookout", y=.80),
    cam("Te vende un boleto", "p9_tobar", "Tobar", dur=4.0, x=.82, y=.58, tam=380),
    foto("a respirar una planta sagrada", "p9_pantano", "EL PANTANO SAGRADO", dur=4.0, x=.26),
    av("tienes una cicatriz", "NUEVO EFECTO: CICATRIZ", "En la cabeza", dur=3.4),
    nueva("Fue Tobar", "cerebro", ["te abrió el cráneo", "pedazo de cerebro"], 9.0),
    pv("se lleva la fruta", "p9_punga", "PUNGA SILVESTRE", dur=3.8, x=.76, y=.56, tam=520),
    com("Georgie nos corrigió", "Ugyk02kjXdKfy24aewV4AaABAg", dur=8.6),
    pv("Georgie, es alienígena", "p9_lanza", "LANZA DE FUEGO", dur=3.0, x=.78, y=.60, tam=520),
    foto("Cae de un platillo#2", "p9_ovni", "EL PLATILLO", dur=3.4, x=.76, y=.5, tam=700),
    # ================= 8 · COLLINS
    puesto("Número ocho", 8, "Theodore Collins", "Fallout 4 · Longneck Lukowski's", y=.80),
    cam("este señor echó a andar", "p8_theo", "Theodore Collins", dur=4.4, x=.82, y=.58, tam=360),
    mg_en(F.objetivo("Mata a las ratas topo", "Y al sótano no bajes", cab="TRABAJO · ENLATADORA"), "Te paga por matar", 5.6, "objetivo Collins", x=.32, y=.22),
    nueva("El elevador se bloquea", "lata", ["ahí está la receta", "No le alcanzaba la carne", "con rata topo", "con necrófago"], 12.0, y=.5),
    av("el dinero llega cada", "CHAPAS RECIBIDAS", "Tu parte de las ganancias", dur=4.0),
    com("Marcos nos oye", "Ugxw71QxxMIh7tJTQk14AaABAg", dur=6.6, x=.72, y=.80),
    # ================= 7 · MYRON
    puesto("Número siete", 7, "Myron", "Fallout 2 · el inventor del Jet"),
    foto("Tiene diecinueve años", "p7_myron", "MYRON · 19 AÑOS", dur=4.6, x=.83, tam=560),
    foto("Una familia criminal de New Reno", "p7_establos2", "EL LABORATORIO", dur=4.6, x=.26, tam=680),
    pv("Myron les inventó el Jet", "p7_jet", "JET", dur=4.6, x=.78, y=.56, tam=420),
    cont("unos cien esclavos", 100, "ESCLAVOS", "SUJETOS DE PRUEBA", dur=4.4, x=.74, y=.34),
    foto("El final del juego te cuenta", "p7_final", "EL FINAL DE MYRON", dur=3.4, x=.20, tam=520),
    foto("Su actor de voz es", "p7_marsden2", "JASON MARSDEN", dur=4.0, x=.19, tam=560),
    cam("hizo a otro personaje", "p15_boone", "Boone", dur=4.4, x=.80, y=.56, tam=380),
    # ================= 6 · CLINT
    puesto("Número seis", 6, "El teniente Clint", "Fallout 4 · la masacre de Quincy"),
    foto("Diez años fue Minuteman", "p6_clint", "CLINT", dur=4.6, x=.74, tam=600),
    foto("El pueblo de Quincy pidió", "p6_quincy", "QUINCY", dur=4.4, x=.28, tam=680),
    mg_en(N.con_placa(F.enemigo("QUINCY", 1.0, 0.0, sub="Resistió una hora")), "El pueblo cayó en una hora", 3.6, "enemigo Quincy", x=.5, y=.20, marcas=["cayó en una hora"]),
    mg_en(X.sobreviven("ESCAPARON DE QUINCY", 20, 5, "Quedan cinco", cols=10), "Veinte personas lograron escapar", 9.0, "NUEVA sobreviven Quincy", y=.76, marcas=["esos son los que quedan"]),
    cam("la próxima vez que Preston", "p6_preston", "Preston Garvey", dur=5.0, x=.18, y=.58, tam=380),
    # ================= SUSCRIPCIÓN
    com("Sander dice que él", "Ugx3a4p_tDG9f5m1aTZ4AaABAg", dur=7.4),
    puesto("Eres el número dieciséis", 16, "Sander", "Fallout 3 · voló Megatón por fea", dur=3.2, y=.80),
    # ================= 5 · CROCKER
    puesto("Número cinco", 5, "El doctor Crocker", "Fallout 4 · Diamond City", y=.80),
    foto("Pagó la cirugía", "p5_clinica", "MEGA SURGERY CENTER", dur=4.4, x=.72),
    cam("El doctor Crocker lo operó", "p5_crocker", "Doctor Crocker", dur=5.0, x=.82, y=.56, tam=400),
    mg_en(F.terminal(["> EXPEDIENTE: EARL STERLING", "Cirugía facial: PAGADA", "Recibo: ENTREGADO", "Paciente: NO HA SALIDO"]), "Sigues el recibo", 5.2, "terminal Crocker", y=.5),
    com("Jeison nos escribe", "UgwArCoeqY5VyPsNXsV4AaABAg", dur=7.6),
    # ================= 4 · WINTER
    puesto("Número cuatro", 4, "Eddie Winter", "Fallout 4 · el mafioso inmortal", y=.80),
    foto("Era un jefe de la mafia", "p4_eddie", "EDDIE WINTER", dur=4.6, x=.74, tam=600),
    foto("El detective del caso", "p4_nick", "NICK VALENTINE", dur=4.6, x=.27, tam=540),
    mg_en(F.contador(210, "AÑOS", "ENCERRADO EN UN BÚNKER", desde=0), "Más de doscientos años", 4.0, "contador Winter", x=.5, y=.30) if False else
    av("Más de doscientos años", "MÁS DE 200 AÑOS", "Encerrado bajo una tienda de sándwiches", dur=4.0, x=.5, y=.18),
    mg_en(F.ficha("CINTAS DE EDDIE WINTER", [("Cintas", "10"), ("Clave", "La suma de todas")], "Cada cinta esconde un número.", "HOLOCINTAS"), "Juntan diez cintas", 5.4, "ficha cintas", x=.78, y=.46),
    # ================= 3 · RICHARDSON
    puesto("Número tres", 3, "Dick Richardson", "Fallout 2 · presidente de Estados Unidos", y=.80),
    foto("vive en una plataforma petrolera", "p3_oficina", "LA PLATAFORMA DEL ENCLAVE", dur=4.4, x=.72, tam=700),
    mg_en(F.antes_despues("VEF", ["Crea supermutantes"], ["Mata a todo", "el que no esté vacunado"], cab_a="EL VIRUS", cab_d="CURLING-13"), "Su gente tomó el virus", 7.4, "antes despues VEF", y=.80),
    foto("Y te lo explica desde", "p3_rich", "PRESIDENTE RICHARDSON", dur=5.0, x=.16, y=.56, tam=460),
    nueva("Entonces recita un poema", "ventilacion", ["suelta el veneno"], 7.7),
    com("Francisco nos cuenta", "UgwiwLbsnNU2PyO4_Jx4AaABAg", dur=6.0),
    # ================= 2 · KELLOGG
    puesto("Número dos", 2, "Kellogg", "Fallout 4 · mercenario del Instituto", y=.80),
    foto("mató a tu pareja", "p2_shaun", "REFUGIO 111", dur=3.6, x=.26, tam=640),
    foto("En University Point", "p2_univ", "UNIVERSITY POINT", dur=4.4, x=.72, tam=700),
    cam("Kellogg llegó a exigir", "p2_kellogg", "Kellogg", dur=5.0, x=.82, y=.56, tam=400),
    nueva("Lo usaron para mandarle", "correos", ["para mandarle", "mensajes", "de odio"], 7.0),
    foto("Ella sigue ahí", "p2_sedg", "SEDGWICK HALL", dur=3.2, x=.5, y=.48, tam=900),
    foto("A Kellogg le mataron", "p2_familia", "KELLOGG Y SARAH", dur=5.4, x=.84, tam=540),
    # ================= 1 · EL MAESTRO
    puesto("Número uno. El Maestro", 1, "El Maestro", "Fallout 1 · debajo de la catedral"),
    foto("Debajo de una catedral", "p1_catedral2", "LA CATEDRAL", dur=4.2, x=.74, tam=560),
    foto("Cayó en una cuba de virus", "p1_cubas", "LAS CUBAS DE MARIPOSA", dur=4.2, x=.27, tam=680),
    foto("Su solución se llamaba la Unidad", "p1_ejercito", "LA UNIDAD", dur=5.0, x=.74, tam=600),
    mg_en(F.objetivo("Supermutantes: ESTÉRILES", "Autopsia de Vree · Hermandad del Acero", hecho=True, cab="HOLODISCO"), "O puedes enseñarle un informe", 6.0, "informe Vree", x=.32, y=.24),
    cam("sus mutantes son estériles", "p1_vree", "Vree", dur=5.0, x=.82, y=.58, tam=360),
    # ================= CIERRE
    com("Sebaz escribió", "UgyNbeqUN8OJmQrsGyV4AaABAg", dur=7.0, x=.22, y=.24),
    av("pásate por Crónicas de Tamriel", "CRÓNICAS DE TAMRIEL", "Nuestro canal hermano", dur=4.0, x=.74, y=.24),
    foto("Y si una viejita te renta", "p15_recibo", "REVISA LA CAJA FUERTE", dur=5.0, x=.84, tam=540),
]

# ---- voz ORIGINAL del Maestro en el hueco de p1b (Fallout 1, Mast19): MG `voces` a segundos del timeline
_TLJ = os.path.join(_AQUI, "timeline.json")
MAESTRO = [0, 5.19, 8.61, 10.67, 12.29]      # segundo de cada renglón en sfx/maestro.mp3 (Mast19 recortado; medido con Whisper)
if os.path.exists(_TLJ):
    _e = {e["id"]: e for e in json.load(open(_TLJ, encoding="utf-8"))["escenas"]}
    if "p1b" in _e:
        T_MAESTRO = _e["p1"]["frases"][-1]["t1"] + .5
        _fin = _e["p1b"]["frases"][0]["t0"] - .1
        FX.append(dict(tipo="mg", fn=MD.CASOS["voces"](_fin - T_MAESTRO)[0], de=T_MAESTRO, dur=_fin - T_MAESTRO, x=.5, y=.745, sale=.4, nombre="MG NUEVA voces", ver=1.0,
                       marcas=[T_MAESTRO + m for m in MAESTRO]))

# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LISTA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TOMAS = json.load(open(_LISTA, encoding="utf-8")) if os.path.exists(_LISTA) else {}
_ORD = sorted(_TOMAS.items(), key=lambda kv: kv[1][0])


def _fundido(i):
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    return entra, sale


_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
_FV = .3


def _piezas(i):
    n, (t0, t1) = _ORD[i]
    e0, s0 = _fundido(i)
    out, p0 = [], t0
    for a, b, *_ in sorted(VENTANAS.get(n, [])):
        if a > p0 + .05:
            out.append([p0, a])
        p0 = max(p0, b)
    if t1 > p0 + .05:
        out.append([p0, t1])
    return [(p0, p1, e0 if abs(p0 - t0) < 1e-6 else _FV, s0 if abs(p1 - t1) < 1e-6 else _FV) for p0, p1 in out]


TOMAS = [dict(tipo="video", ruta=os.path.join(_AQUI, "atlas", "final", n + ".mp4"), de=p0, a=p1, desde=round(p0 - t0, 3),
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'}")
         for i, (n, (t0, t1)) in enumerate(_ORD) if os.path.exists(os.path.join(_AQUI, "atlas", "final", n + ".mp4"))
         for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]


def _t(en):
    """Segundo del ancla en la línea de tiempo (para quitar la capa NV donde haya toma Atlas)."""
    import re
    import unicodedata
    def nz(s):
        s = unicodedata.normalize("NFD", s.lower())
        return re.sub(r"[^a-z0-9 ]+", "", "".join(ch for ch in s if unicodedata.category(ch) != "Mn"))
    r = os.path.join(_AQUI, "timeline.json")
    if not os.path.exists(r):
        return None
    for e in json.load(open(r, encoding="utf-8"))["escenas"]:
        for f in e["frases"]:
            tx = nz(re.sub(r"\[.*?\]", "", f.get("texto", "")))
            k = tx.find(nz(en))
            if k >= 0:
                return f["t0"] + (f["t1"] - f["t0"]) * k / max(1, len(tx))
    return None


def _libre(fx):
    t = _t(fx["en"])
    return t is None or not any(v["de"] - .2 < t + fx["dur"] and t < v["a"] + .2 for v in TOMAS)


FX = TOMAS + [f for f in NV if _libre(f)] + FX

# ---- SFX del JUEGO debajo del Profeta (pipboy/terminal del banco)
PISTAS = [dict(sfx="pipboy", en="Número " + n, vol=.80) for n in ("quince#2", "catorce", "trece", "doce", "once", "diez", "nueve", "ocho",
                                                                  "siete", "seis", "cinco", "cuatro", "tres", "dos", "uno. El Maestro")]
PISTAS += [dict(sfx="terminal", en=e, vol=.9) for e in ("Sigues el recibo", "Lo usaron para mandarle", "Cuando por fin llegas")]
_MA = os.path.join(_AQUI, "sfx", "maestro.mp3")
if os.path.exists(_MA) and os.path.exists(_TLJ):
    PISTAS += [dict(sfx="maestro", de=T_MAESTRO, vol=1.0)]

# ---- SONIDO DE LAS TOMAS 3D (atlas/sonidos.py: medido uno por uno contra la voz; mp3 copiados a sfx/)
_SON = os.path.join(_AQUI, "atlas", "tomas", "_sonidos.json")
if os.path.exists(_SON) and TOMAS:
    PISTAS += json.load(open(_SON, encoding="utf-8"))["PISTAS"]
