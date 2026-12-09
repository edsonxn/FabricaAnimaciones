# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «ORO al 60 en WoW Forever: 15 FARMEOS para tu ÉPICA» (SECUENCIA YT + KIT ATLAS 3D, Crónicas de Warcraft;
5-dic-2026). Modelo: videos/wow_bandas_9dic/efectos.py (helpers, kit de 4 estilos, tomas Atlas con ventanas U13).
- TRAMO 1 (5-dic, para que el usuario vea el kit funcionando): intro 0-85 s + toma Atlas sil_1 (85-167,5) + arranque de sil_2.
  El resto (Overgear con fondo de marca, 11 tomas, comentarios, fx_voces) va el mar 8.
- Animaciones NUEVAS (R48) en nucleo/mg_wow.py: `factura` (recibo de pergamino: equitación + montura = 1 200), `transmuta`
  (hierro → oro, enfriamiento 24 h tachado → 1 h). La tercera, el mar 8.
- scene-004 es retail: el mapa del mundo la tapa entera (f2 de la intro). scene-015 ya está en la 010 (no usarla en ventanas).
  python fab.py wow_oro_60 fx --seco | python fab.py wow_oro_60 chequeo
"""
import json as _json
import os

import mg_tes as T  # noqa: F401
import mg_wow as M
import mg_wow_estilos as E

_D = os.path.dirname(os.path.abspath(__file__))
_PEG, _PAN, _CAR = (os.path.join(_D, c) for c in ("pegatinas", "pantallas", "caras"))
TEMA_PEG = "wow"
V, RJ = "verde", "#ff3b3b"
OG = r"medios\_overgear" + "\\"
OGF = OG + "forever\\"
CREATIVO = OG + "CRONICAS10_forever.mp4"
CODIGO = ("Usa el código CRONICAS10", -1.75)   # como Bandas (revisar-master 3-dic #10): el código del creativo coincide con la voz
FIN_OG = ("Farmeo número cuatro: el cráter", -.4)   # primera frase de la escena siguiente − 0,4
QUIEN = {"UgwE7vwboZ5X7aY_Q714AaABAg": "Jorge Soler", "UgzUEYkp1wGMUgrAizh4AaABAg": "Kaizerola", "UgyUwd8E2hPVUT9ReCN4AaABAg": "Españoleitor",
         "UgzHXX_phQkvtWZV7SN4AaABAg": "Javi Carrillo", "UgzUGwsaLfxwnm-UX2F4AaABAg": "The Blumer",
         "Ugz6Miw51mNBg2042aB4AaABAg": "Sr Periss", "UgzsNrr8YGbldxXzFcF4AaABAg": "Rukiv", "Ugz0nFjcxadUl1pqnHZ4AaABAg": "Alexander Herrera"}


def F(slug):
    return os.path.join(_PEG, slug + ".png")


def Fc(slug):
    """Retrato recortado a cara y hombros (caras/<slug>.png): toda tarjeta de personaje enseña su CARA (regla 25-nov)."""
    c = os.path.join(_CAR, str(slug) + ".png")
    return c if os.path.exists(c) else slug


_MARCO_ICO = ("polaroid", "carta", "estampilla", "naipe", "museo", "clasico")
_MARCO_FOTO = ("polaroid", "museo", "carta", "rasgado", "naipe", "estampilla", "cristal", "clasico", "pergamino")
_rot_marco = dict(ico=0, foto=0, cara=0)
_EST_CARA = ("flota", "inclina", "brillo", "pulso")


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    """Pegatina variada (peg_anim): marcos en rotación; personajes desde caras/ (se les ve la cara)."""
    import peg_anim as PA
    base = os.path.splitext(os.path.basename(str(slug)))[0]
    if "marco" not in anim:
        k = "ico" if base.startswith(("o_", "ico_", "vuelo_")) else "foto"
        lista = _MARCO_ICO if k == "ico" else _MARCO_FOTO
        anim["marco"] = lista[_rot_marco[k] % len(lista)]
        _rot_marco[k] += 1
    if base.startswith(("o_", "ico_", "vuelo_")):
        tam = min(tam, 340)                                   # íconos de 320 px: no estirarlos
    if os.path.exists(str(slug)):
        ruta = slug
    else:
        c = Fc(slug)
        ruta = c if c != slug else F(slug)
    if os.path.dirname(os.path.abspath(ruta)) == os.path.abspath(_CAR) and "estancia" not in anim:
        anim["estancia"] = _EST_CARA[_rot_marco["cara"] % len(_EST_CARA)]
        _rot_marco["cara"] += 1
    return dict(tipo="mg", fn=PA.variado(ruta, titulo, tam, tema=TEMA_PEG, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre=f"pegatina {base} {titulo}", ver=1.0)


def pt(en, slug, titulo, dur=3.2, y=.24, x=.87, tam=280):
    """Pegatina PEQUEÑA sobre una toma 3D (arriba a la derecha, sin tapar la maqueta)."""
    return pv(en, slug, titulo, dur=dur, x=x, y=y, tam=tam)


def filav(en, items, y=.62, tam=280, dur=4.2, xs=(.12, .28, .44, .60, .76)):
    """Fila de pegatinas; items = [(slug o ruta, título, ancla o None = la misma)]."""
    return [pv(it[2] or en, it[0], it[1], dur=dur, x=xs[i], y=y, tam=tam) for i, it in enumerate(items)]


def com(en, id_, dur=5.4, x=.30, y=.30, tam=760):
    return dict(tipo="mg", fn=T.pegatina(F("com_" + id_), "", tam), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre=f"pegatina com_{id_} {QUIEN.get(id_, '')}".strip(), ver=1.0)


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0, ruta=None, nombre=None):
    r = ruta or os.path.join(_PAN, slug + ".jpg")
    return dict(tipo="pantalla", fn=M.pantalla(r, zoom, pan, oscuro=oscuro), de=de, a=a, entra=.5, sale=.5,
                nombre="pantalla " + (nombre or slug), ver=2.0)


def mapa(nom, puntos, de, a, marcas, titulo, sub=None, estilo=None, zmax=1.5):
    """Mapa del KIT (siempre el mapa ORIGINAL, ícono en cada punto). puntos = [(x %, y %, rótulo, sub, ícono)]."""
    return E.mapa_e(nom, [E.P(x, y, r, sb, Fc(f) if f and not str(f).startswith("ico:") else f) for x, y, r, sb, f in puntos],
                    de, a, marcas, titulo, sub, estilo=estilo, zmax=zmax)


def rotA(en, titulo, sub="", dur=3.0, x=.5, y=.84):
    """Rótulo SOBRE una toma Atlas (acabado mg_atlas: placa casi negra con filo dorado, Cinzel + FRIZQT)."""
    import cv2 as _cv2
    import numpy as _np
    import mg_atlas as _MA
    from PIL import ImageDraw as _ID
    f1, f2 = _MA.fuente("cinzel", 40, "Black"), _MA.fuente("friz", 27)
    titulo = titulo.upper()
    tw = int(max(_MA.texto_ancho(f1, titulo), _MA.texto_ancho(f2, sub) if sub else 0) + 64)
    th = 100 if sub else 66
    pl = _MA.placa(tw, th, op=232)
    d = _ID.Draw(pl)
    d.text(((tw - _MA.texto_ancho(f1, titulo)) / 2, 10), titulo, font=f1, fill=(252, 240, 214, 255))
    if sub:
        d.text(((tw - _MA.texto_ancho(f2, sub)) / 2, 60), sub, font=f2, fill=(222, 204, 170, 255))
    sm = _MA.sombra(pl, 7, .55)[0]
    arr = _cv2.cvtColor(_np.array(sm), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=lambda dt, du, m: arr, en=en, dur=dur, x=x, y=y, sale=.3, nombre="rótulo atlas " + titulo, ver=1.0)


def rot(en, texto, sello=None, dur=4.0):
    """Rótulo inferior del kit (rota estilos): borde izquierdo a 150 px y y=.85. NUNCA en los 4,6 s de un relevo."""
    return E.rotulo_e(en, texto, sello=sello, dur=dur, izq=150, y=.85)


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


# ---------------------------------------------------------------- TOMAS 3D (Kit Atlas)
_LUGARES = {
    "sil_1": "Kalimdor sur Silithus Un'Goro Feralas Fuerte Cenarion puesto de vuelo vendedor reparación campamentos del "
             "Crepúsculo cultistas tela rúnica túnica capucha ruta en círculo",
    "sil_3": "Silithus escorpiones Pilapiedra colmenas desuello escamas cuero basto Fuerte Cenarion Un'Goro",
    "ung_1": "Un'Goro cráter volcán devilsaurios élites desuello cuero refugio del Alguacil vuelo",
    "fer_1": "Feralas costa oeste La Masacre Eldre'Thalas tres alas Este Oeste Norte brujo sátiros imps tela vil tela rúnica "
             "Mojache Plumaluna tope 5 mazmorras",
    "tue_1": "Feralas Baldíos Trinquete barco Bahía del Botín Tuercespina Pix Xizzix misión semanal Bolsa Undermine reinicio",
    "cuna_1": "Cuna del Invierno Vista Eterna Frondavil túnel furbolg sables de escarcha osos desuello cuero ruta",
}
try:
    _TOMAS = _json.load(open(os.path.join(_D, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
except (OSError, ValueError):
    _TOMAS = {}
_ORD = sorted(((n, t) for n, t in _TOMAS.items() if os.path.exists(os.path.join(_D, "atlas", "render", n + ".mp4"))),
              key=lambda kv: kv[1][0])
_B0 = [b["t0"] for b in _json.load(open(os.path.join(_D, "beats.json"), encoding="utf-8"))]


def _fin(i):
    """si la toma acaba a < .45 s de un cambio de beat, dura hasta que el empuje termina (t0 + .36) y sale en seco."""
    n, (t0, t1) = _ORD[i]
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        return t1
    cerca = [b for b in _B0 if abs(b - t1) < .45]
    return round(min(cerca, key=lambda b: abs(b - t1)) + .36, 3) if cerca else t1


def _fundido(i):
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 + .05:
        entra = round(min(.5, _ORD[i - 1][1][1] - t0), 2)
    elif i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    elif _fin(i) != t1:
        sale = 0
    return entra, sale


# U13: VENTANAS de clip real dentro de las tomas: en [a, b] la toma se aparta (fundido .3 s) y se ve el clip del beat de abajo;
# después la toma sigue donde iba (desde = b − t0). Puestas a mano según el guion de la toma (huecos de 4-8 s).
VENTANAS = [(111.93, 117.53, "W1 cultistas (013 Fuerte → 014 Geólogo)"),
            (141.2, 145.0, "W2 campamento del Crepúsculo (017; la 018 es retail: no entra)"),
            (248.41, 252.65, "W3 desollando escorpiones (030 Silithus)"),
            (414.61, 417.77, "W5 devilsaurio tirano en Un'Goro (049)"),
            (561.37, 564.87, "W8 Feralas camino a las ruinas (066)")]
# Ventanas cuyo beat de abajo NO sirve (033 = Nagrand de TBC, 052 = retail): el clip va ENCIMA de la toma, de otro beat.
def _clipW(a, b, esc, desde, nota):
    return dict(tipo="video", ruta=os.path.join(_D, "medios", esc + ".mp4"), de=a, a=b, desde=desde, entra=_FV, sale=_FV,
                nombre=f"clip {nota}")
_FV = .3


def ventC(a, b, esc, desde, nota, leyenda):
    """P10 (ref. Plaguelands, 8-dic): VENTANA DE CLIP con marco dorado y leyenda; la toma Atlas sigue debajo, desenfocada."""
    d = _clipW(a, b, esc, desde, nota)
    d.update(marco=True, ancho=.62, leyenda=leyenda, nombre="ventana " + d["nombre"])
    return d


def atl(en, dur, pieza, nombre, **kw):
    """Pieza 2D de mg_atlas (lienzo RGBA 1920x1080, t relativo) como FX mg a cuadro entero."""
    import cv2 as _cv2
    import numpy as _np
    from PIL import Image as _Im

    def fn(dt, du, m):
        im = _Im.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, dur=du, **kw)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=.5, y=.5, sale=.01, nombre="atlas " + nombre, ver=1.0)


def farmeos(en, n, dur=6.0):
    """P13: rastreador «15 FARMEOS» arriba a la derecha; el punto pasa del farmeo n-1 al n."""
    import mg_atlas as _MA
    return atl(en, dur, _MA.linea_tiempo, f"15 farmeos → {n}", marcas=[str(i) for i in range(1, 16)],
               pasos=[(0, max(0, n - 2)), (.8, n - 1)], titulo="15 FARMEOS", color=(255, 209, 0))


def _ico(nombre):
    M.icono(nombre, 64)
    return os.path.join(os.path.dirname(os.path.abspath(M.__file__)), "datos", "iconos_wow", nombre.lower() + ".jpg")


def _piezas(i):
    n, (t0, t1) = _ORD[i]
    e0, s0 = _fundido(i)
    t1 = _fin(i)
    cortes = [(a, b) for a, b, _ in VENTANAS if a < t1 and b > t0]
    out, p0 = [], t0
    for a, b in cortes:
        if a > p0 + .05:
            out.append([p0, a])
        p0 = max(p0, b)
    if t1 > p0 + .05:
        out.append([p0, t1])
    return [(p0, p1, e0 if abs(p0 - t0) < 1e-6 else _FV, s0 if abs(p1 - t1) < 1e-6 else _FV) for p0, p1 in out]


TOMAS = [dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", n + ".mp4"), de=p0, a=p1, desde=round(p0 - t0, 3),
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'} {_LUGARES.get(n, '')}".strip())
         for i, (n, (t0, t1)) in enumerate(_ORD) for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]

# ---------------------------------------------------------------- animaciones NUEVAS de este guion (nucleo/mg_wow.py)
FACTURA = M.factura("CORRER A VELOCIDAD ÉPICA", [("ability_mount_ridinghorse", "Equitación de oficial", 1000),
                                                ("ability_mount_blackpanther", "Montura épica", 200)], 1200, sello="MÁS O MENOS", ancho=860)
ENFRIA = M.enfriamientos("CADA CUÁNTO SE TRANSMUTA", [("inv_ingot_02", "Hierro en Oro", 1, 24),
                                                       ("inv_ingot_08", "Mitril en Plata verdadera", 1, 24),
                                                       ("inv_misc_stonetablet_05", "Arcanita", 47, None),
                                                       ("spell_fire_volcano", "Esencias (8 recetas)", 23, None)],
                          sello="LA ARCANITA NO SE APURA")   # 3.ª animación nueva (alq_1)
DOS_X_UNO = M.cadena("DOS POR UNO", [(_ico("ability_hunter_pet_turtle"), "Tortugas", "Mil Agujas", False),
                                     (_ico("ability_hunter_pet_scorpid"), "Tu escórpido", "sube de nivel", False),
                                     (_ico("inv_misc_leatherscrap_02"), "Desuello", "el alquiler", False)])
MASACRE5 = M.filas("LA MASACRE COMPLETA", [("Jugadores", 5, ["inv_shield_06", "spell_holy_flashheal", "ability_backstab",
                                                            "spell_fire_flamebolt", "ability_marksmanship"]),
                                          ("Alas", 3, ["inv_misc_key_10"])])
AJUSTE = M.expediente("AJUSTE DEL 1 DE DICIEMBRE", [("1-dic", "Immol'thar y Tsu'zee vuelven a aparecer", None),
                                                   ("1-dic", "Mazmorras 50+: los enemigos pegan +10 %", (255, 96, 96)),
                                                   ("=", "Más lento · más reparaciones · menos oro", (255, 96, 96))],
                      ("LA ECONOMÍA SE RÍE", 3))
TEORIA = M.tiempos("CÓMO SE ESCRIBIÓ LA TEORÍA", [("da play", 3, (120, 200, 255)), ("llega a lo que le molesta", 1.4, (255, 96, 96)),
                                                  ("escribe la teoría", 2, (255, 209, 0))], nota="a media reproducción")
CONTEO = M.votacion("LA TEORÍA, CONTADA", ["1 burla", "2 gracias (su teoría)", "5 gracias (hoy)"], remate="SIGUE CONTANDO")
DUAL = M.meta("LA DUAL DE JAVI", [("ability_mount_ridinghorse", "Montura"), ("inv_misc_coin_02", "13 de oro"),
                                  ("inv_misc_book_11", "Dual: 50 de oro")], 2, remate="FALTAN 37 DE ORO")
FURBOLG = M.subasta("SUBASTA, HACE UNAS SEMANAS", [("inv_potion_92", "Aguardiente Nevada", "< 1 de oro", (255, 209, 0)),
                                                   ("inv_stone_01", "E'ko Nevada", "< ½ de oro", (255, 209, 0))],
                    sello="MIRA EL PRECIO")
LUNAR = M.forja("TELA LUNAR · COSTURA 230", [("inv_fabric_felrag", "Tela vil", 2)], ("inv_fabric_moonrag_01", "Tela lunar"),
                remate="espera: 4 días (original)")
CUERO = M.contadores("DESUELLO EN LA PESTE", [("inv_misc_leatherscrap_02", "Cueros bastos por hora", 50, 0, 1),
                                              ("inv_misc_pelt_bear_ruin_02", "Pellejos bastos por hora", 3, 1, 2),
                                              ("inv_misc_coin_01", "Oro por hora", 13, 2, 3)],
                     remate=("EL MEJOR DESUELLO DE LA LISTA", 3))
TRANSMUTA = M.transmuta("HIERRO EN ORO", "inv_ingot_iron", "Barra de hierro", "inv_ingot_02", "Barra de oro", "24 h", "1 h",
                        sello="CADA HORA")
# --- tramo final (strat_2 → cierre), 8-dic: desmentido y balanza son NUEVAS (R48); el resto, del kit con cambios
PALADIN = M.contadores("EL TRUCO DEL PALADÍN", [("inv_fabric_purplefire_01", "Telas rúnicas por hora", 160, 0, 1),
                                               ("inv_misc_coin_01", "Oro por hora", 12, 2, 3)],
                       remate=("+ ESENCIAS E ICORES DE NO-MUERTE", 3))
NOFUN = M.desmentido("LO QUE NO FUNCIONA", [("spell_holy_sealofwrath", "Mano de Tyr", "≈ 1 de oro/h"),
                                            ("inv_misc_note_01", "Fórmulas de encantamiento", "1 cada 75-130 h"),
                                            ("inv_box_01", "Tributo del Rey Gordok", "< 8 de plata/h"),
                                            ("spell_nature_earthbind", "Elementales de Silithus", "≈ 1 de oro/h"),
                                            ("inv_misc_herb_03", "Atriplex salvaje", "2 de plata")],
                     sello="CALDERILLA")
PESCA = M.balanza("LA PESCA DE RUKIV", ("con optimismo", [("inv_misc_coin_01", 1)], "INFLADA"),
                  ("con caña", [("inv_box_02", 16), ("inv_misc_monsterhead_04", 10)], "14-20 de oro/h"),
                  sello="LA CIFRA BUENA ES LA SUYA")
ONYXIA = M.cadena("CONTRA EL ALIENTO DE ONYXIA", [(_ico("inv_potion_48"), "Frasco cromático", "+25 a todo · 2 h", False),
                                                  (_ico("inv_misc_monsterscales_15"), "Ascua Juju", "+15 fuego · 10 min", False),
                                                  (_ico("inv_potion_24"), "Protección fuego sup.", "absorbe 1 950-3 250", False)],
                  remate=("ONYXIA RESPIRA, TÚ BEBES", 3))
NATURAL = M.forja("FRASCO NATURAL", [("inv_drink_06", "Vial imbuido", 1), ("inv_misc_questionmark", "Hierba de Forever", 1)],
                  ("inv_misc_questionmark", "Frasco Natural"), remate="receta: nadie sabe dónde")
SUBASTA2 = M.subasta("SUBASTA, HACE TRES SEMANAS", [("inv_mushroom_08", "Champiñón fantasma", "< ½ de oro", (255, 209, 0)),
                                                    ("inv_misc_herb_16", "Gromsanguina", "¼ de oro", (255, 209, 0)),
                                                    ("inv_misc_food_51", "Carne de gusano de arena", "¼ de oro", (255, 209, 0))],
                     sello="PRECIOS VIEJOS · MÍRALO TÚ", cab=("MATERIAL", "SE PEDÍA"))
FACTURA2 = M.factura("SI ERES HONORABLE", [("ability_mount_ridinghorse", "Equitación de oficial", 900),
                                          ("ability_mount_blackpanther", "Montura épica", 180)], 1080,
                     sello="HONORABLE −10 %", ancho=860)

CAMARA = {}
FUNDIDO = {}
FX = [
    # =========================================================== OVERGEAR: fondo de marca PRIMERO (debajo de reseñas, packshot y código)
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de="Si reservas dos horas", a=FIN_OG,
         entra=.3, nombre="og fondo marca"),
] + TOMAS + [
    # =========================================================== INTRO (0-85 s): MG desde el segundo 0
    # GANCHO (8-dic, pedido del usuario): abre con lo mejor del kit = pelea de farmeo en Un'Goro (relieve que sube de la losa,
    # orco contra demosaurio con interfaz del juego, desuello) hasta «repartidos por el mapa», donde entra el mapa del mundo.
    dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", "gancho.mp4"), de=0, a=("repartidos por el mapa", .6), desde=0,
         entra=0, sale=.4, nombre="GANCHO pelea de farmeo Un'Goro (atlas/_montaje_pelea.py --gancho)"),
    pv(("en World of Warcraft Forever", -.2), "logo_wow_forever", "World of Warcraft Forever", dur=3.6, x=.82, y=.30, tam=380),
    mg(FACTURA, ("Mil doscientos de oro", 2.9), ("Y el miércoles nueve", .3),     # 8-dic: el TOTAL salía en 0 y el sello antes que él
       [("mil por la equitación", -.1), ("unos doscientos por la", -.1), ("unos doscientos por la", 1.0),
        ("Y el miércoles nueve", -.7)], "factura equitación + montura = 1 200", x=.245),   # a la izquierda: la pelea se ve
    # f1: bandas del 9-dic = consumibles y reparación
    filav(("frascos, pociones, comida", -.2),
          [("frasco_titanes", "Frascos", None), ("o_pocion", "Pociones", ("pociones, comida", -.1)),
           ("comida", "Comida", ("comida, y una factura", -.1)), ("o_reparar", "Reparación", ("una factura de reparación", -.1))],
          dur=5.6, xs=(.08, .19, .30, .41), y=.15, tam=190),   # arriba y chica: abajo muere el demosaurio
    # f2: el mapa ORIGINAL del mundo tapa la scene-004 (retail) entera
    mapa("mundo_ruta", [(11.0, 89.5, "Silithus", "las arenas", F("fuerte_cenarion")),
                        (28.49, 11.91, "Cuna del Invierno", "las nieves", F("o_pano_runico")),
                        (93.2, 25.5, "Tierras de la Peste", "Reinos del Este", F("o_oro"))],
         ("repartidos por el mapa", -.1), ("Y una advertencia honesta", .5),
         [("de las arenas de Silithus", -.1), ("a las nieves de Cuna", -.1), ("y a las Tierras de la", -.1)],
         "15 FARMEOS POR EL MAPA", "del desierto a la Peste"),
    # f3: advertencia honesta
    pv(("casi todas las cifras de oro", -.2), "o_oro", "Oro por hora", dur=4.0, x=.80, y=.40),
    rot(("En Forever todavía nadie", -.1), "Cifras del juego original", sello="?", dur=4.2),
    # f4: hierro en oro cada hora
    rot(("Aunque hay una cosa que", -.1), "Suena a mentira… y no lo es", sello="!", dur=3.0),
    mg(TRANSMUTA, ("un alquimista puede convertir", -.4), ("Ya llegaremos a eso", .9),
       [("convertir hierro en oro", -.2), ("en oro cada hora", -.2), ("no cada día", -.2), ("no cada día", .5),
        ("Ya llegaremos a eso", -.2)], "transmutación hierro → oro cada hora"),
    # f5: paladín y brujo, gratis
    filav(("si eres paladín o brujo", -.2), [("montura_paladin", "Paladín", None), ("montura_brujo", "Brujo", ("o brujo, enhorabuena", -.1))],
          dur=5.4, xs=(.25, .75), y=.55, tam=440),
    rot(("Los demás, vayan sacando", -.1), "Los demás: a farmear", sello="!", dur=3.2),
    # f6: hacia Silithus
    pv(("donde el mapa de Kalimdor", -.2), "kalimdor", "Kalimdor", dur=4.2, x=.78, y=.45, tam=520),
    rot(("en un desierto lleno de", -.1), "Silithus", sello="1", dur=3.4),
    # =========================================================== sil_1 (85-167,5): TOMA ATLAS a cuadro entero; encima solo pt() y rotA
    pt(("tienes vendedor y reparación", -.2), "o_reparar", "Vendedor y reparación", dur=3.6),
    rotA(("Farmeo número uno", -.1), "Farmeo 1", "Cultistas del Crepúsculo", dur=3.4),
    rotA(("los seis de oro la", -.2), "≈ 6 de oro por hora", "juego original · estimación", dur=3.6),
    rotA(("pegan un veinte por ciento", -.2), "+20 % de daño", "mundo exterior · ajuste del 1-dic", dur=3.6),
    # =========================================================== sil_2 (167,5-240)
    rot(("Farmeo número dos, en el", -.1), "Campamentos de tela rúnica", sello="2", dur=3.8),
    pv(("vienes por la tela", -.2), "o_pano_runico", "Tela rúnica", dur=4.0, x=.80, y=.40),
    # sil_2_1 primer campamento · sil_2_2 Flamereaver · sil_2_3 ruta en círculo
    pv(("En el primer campamento", -.1), "twilight_avenger", "Vengador Crepuscular", dur=5.6, x=.80, y=.46, tam=440),
    rot(("de nivel cincuenta y ocho", -.2), "Vengadores y Maestros · nivel 58-60", sello="4", dur=4.0),
    pv(("el de los Flamatracadores", -.2), "twilight_flamereaver", "Flamatracador Crepuscular", dur=5.6, x=.20, y=.46, tam=440),
    rot(("seis enemigos de nivel sesenta", -.2), "6 enemigos · ≈ 3 de plata por muerte", sello="6", dur=4.4),
    filav(("limpias uno, cruzas al otro", -.2), [("twilight_avenger", "Campamento 1", None),
                                               ("twilight_flamereaver", "Campamento 2", ("cruzas al otro", -.1)),
                                               ("o_pano_runico", "Y vuelta", ("cuando vuelves ya están", -.1))],
          dur=6.4, xs=(.22, .50, .78), y=.56, tam=320),
    _clipW(229.6, 231.97, "scene-031", 6.0, "sil_2: tapa los subtítulos en inglés de la 027 (OCR, 8-dic)"),
    # sil_2_4/5 agradecimiento: Jorge Soler (1-dic, primera vez que se usa)
    com(("Jorge Soler pidió una guía", -.3), "UgwE7vwboZ5X7aY_Q714AaABAg", dur=7.4),
    pv(("mil doscientos de oro de grind", -.2), "o_montura_epica", "Tu montura épica", dur=4.4, x=.78, y=.44, tam=420),
    rot(("El canal ya cumplió", -.1), "Ahora te toca farmear a ti", sello="!", dur=3.6),
    # =========================================================== sil_3 (240-305): TOMA ATLAS; encima solo pt() y rotA
    rotA(("Farmeo número tres", -.1), "Farmeo 3", "Escorpiones Pilapiedra · nivel 54-58", dur=3.6),
    pt(("los escorpiones Pilapiedra", -.2), "escorpion_pilapiedra", "Escorpión Pilapiedra", dur=3.8),
    pt(("con desuello de doscientos sesenta", -.2), "o_desuello", "Desuello 260+", dur=3.4, y=.52),
    pt(("unas treinta y seis Escamas", -.2), "o_escama_escorpido", "Escama pesada de escórpido", dur=3.6),
    pt(("veintisiete piezas de Cuero", -.2), "o_cuero_basto", "Cuero basto", dur=3.4, y=.52),
    rotA(("rondaba los nueve de oro", -.2), "≈ 9 de oro por hora", "juego original · estimación", dur=3.6),
    _clipW(273.03, 277.09, "scene-032", .4, "W4 desollar todo (032 Silithus; la 033 es Nagrand)"),
    rotA(("cada criatura se desuella", -.2), "1 desuello por criatura", "visto en la beta de Forever", dur=3.8),
    pt(("vendes, reparas", -.2), "o_reparar", "Vendedor y reparación", dur=3.4),
    pt(("en un cráter lleno de", -.2), "ungoro", "Cráter de Un'Goro", dur=3.6, y=.52),
    # =========================================================== OVERGEAR (305-397,5 s): sin tramos de solo fondo de marca > ~1,5 s
    # la scene-037 (309,5-317,2) es Orgrimmar de retail: fondo de marca debajo desde aquí (enlaza con «el patrocinador de hoy»)
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de=("el oro que más rinde es", -.4),
         a=("con su coaching para World", .3), entra=.4, nombre="og fondo previo (tapa 037 retail)"),
    pv(("el oro que más rinde es", -.2), "o_reparar", "Reparaciones", dur=7.6, x=.24, y=.46, tam=340),
    rot(("algo que ningún mapa te", -.2), "El oro que no gastas en reparaciones", sello="!", dur=4.4),
    pant("og_coaching_25nov", ("con su coaching para World", -.1), ("Porque las guías no siempre", -.2), zoom=(1.0, 1.07),
         pan=(0, 0, -.02, .04)),
    pant("og_coaching_precio", ("ahorras un cinco por ciento", -.3), "Y lo que aprendes se queda", zoom=(1.0, 1.06)),
    dict(tipo="video", ruta=OGF + "white-og-small-logo.mp4", croma=True, bucle=True,
         de="Este video lo patrocina Overgear", a="El enlace está en la descripción, y hay", entra=.3, sale=.3, nombre="og logo esquina"),
    dict(tipo="video", ruta=OGF + "cards-1-coaching_green-screen_wow-forever.mp4", croma=True, en=("Este video lo patrocina Overgear", .3),
         dur=4.0, sale=.25, nombre="og coaching"),
    dict(tipo="video", ruta=OGF + "2 pair_green_wow-forever.mp4", croma=True, en="Un coach mira tus talentos", dur=4.0, sale=.25, nombre="og pros"),
    dict(tipo="video", ruta=OGF + "cards-2_green-screen_wow-forever.mp4", croma=True, en="Y si todavía vas camino del", dur=3.6, sale=.25,
         nombre="og leveling"),
    dict(tipo="video", ruta=OGF + "Reviews_v3_redscreen_march_wow-forever.mp4", croma="rojo", en="Y lo que aprendes se queda", dur=4.0,
         sale=.25, nombre="og reseñas"),
    dict(tipo="video", ruta=OGF + "packshot-text_greenscreen_wow-forever.mp4", croma=True, en="El enlace está en la descripción, y hay",
         a=CODIGO, entra=.2, nombre="og packshot", ver=2.5),
    dict(tipo="video", ruta=CREATIVO, croma=True, de=CODIGO, a=FIN_OG, entra=.15, nombre="og CODIGO", ver=3.0),
    pv(("Y para las bandas del nueve", -.1), "guarida_onyxia_carga", "Guarida de Onyxia", dur=6.4, x=.76, y=.42, tam=480),
    pv(("consumibles, y qué equipo previo", -.2), "o_pocion_fuego_superior", "Consumibles", dur=5.4, x=.17, y=.62),
    rot(("En un video de oro, esto", -.2), "Cada muerte = una reparación", sello="×2", dur=4.4),
    pant("og_coaching_wins", ("cada muerte en la banda", .4), ("ahorras un cinco por ciento", -.3), zoom=(1.0, 1.08), pan=(-.6, 0, -.25, .1),
         ruta=OG + "coaching_pagina_25nov_completa.jpg", nombre="og coaching (página completa)"),
    # =========================================================== ung_1 (397,5-470): TOMA ATLAS; encima solo pt() y rotA
    rotA(("Farmeo número cuatro", -.1), "Farmeo 4", "Cráter de Un'Goro · demosaurios", dur=3.6),
    pt(("Aquí vienes por los demosaurios", -.2), "devilsaurio", "Demosaurio", dur=4.0, tam=320),
    pt(("sacas Cuero de demosaurio", -.2), "o_cuero_devilsaurio", "Cuero de demosaurio", dur=3.6),
    _clipW(438.58, 441.92, "scene-050", 2.0, "W6 pelea con devilsaurio (050 Un'Goro; la 052 es retail)"),
    rotA(("un descuido es una visita", -.2), "Pegan como carretas", "un descuido = visita al espíritu", dur=3.6),
    pt(("Para vender y reparar", -.2), "o_reparar", "Vendedor y reparación", dur=3.4),
    rotA(("y un vuelo para salir", -.2), "Refugio del Alguacil", "vendedor · reparación · vuelo", dur=3.6),
    # =========================================================== ung_2 (470-502,5): agradecimiento Kaizerola (2-dic, primera vez)
    com(("Kaizerola nos contó que", -.3), "UgzUEYkp1wGMUgrAizh4AaABAg", dur=7.6),
    mg(DOS_X_UNO, ("Kaizerola, ese es exactamente", -.2), ("Gracias por compartirlo", .8),
       [("subir a la mascota", -.1), ("cobrarle el alquiler", -.1), ("en el mismo viaje", -.1)], "dos por uno (Kaizerola)"),
    rot(("Ahora toca subir por el oeste", -.1), "Siguiente parada: Feralas", sello="→", dur=3.4),
    # =========================================================== fer_2 (clips): La Masacre en grupo + hotfix 1-dic
    mg(MASACRE5, ("Y para los que tienen cuatro amigos", -.2), ("Con el ajuste del primero#2", -.3),
       [("en grupo de cinco", -.1), ("En el juego original era", -.1)], "La Masacre completa: 5 jugadores, 3 alas", y=.44),
    rot(("alrededor de doce", -.4), "≈ 12 de oro por hora · la que más daba (juego original)", sello="12", dur=3.6),
    mg(AJUSTE, ("Con el ajuste del primero#2", -.3), ("Y si vas a La Masacre Norte", -.2),
       [("Immol'thar y Tsu'zee", -.4), ("ahora pegan un diez", -.2), ("Más lento, más reparaciones", -.1),
        ("La economía también", -.1)], "expediente ajuste del 1-dic"),
    rot(("por el tributo del Rey Gordok", -.2), "Tributo del Rey Gordok ≠ montura", sello="✗", dur=3.8),
    # =========================================================== burla1 (clips): crítica a Españoleitor (1-dic, primera vez)
    # =========================================================== fer_1 (502,5-572): TOMA ATLAS; encima solo pt() y rotA
    rotA(("Farmeo número cinco", -.1), "Farmeo 5", "La Masacre Este · brujos", dur=3.6),
    pt(("para brujos", -.2), "ico_brujo", "Brujo", dur=3.6),
    farmeos(("Farmeo número cinco", .3), 5),
    ventC(530.87, 534.47, "scene-062", 5.0, "W7 brujo farmeando La Masacre Este (062; la 063 es un mago)", "Un brujo en La Masacre Este"),
    pt(("doscientos telas rúnicas", -.2), "o_pano_runico", "Tela rúnica", dur=3.6),
    # =========================================================== tue_1 (617-689): TOMA ATLAS
    rotA(("Farmeo número seis", -.1), "Farmeo 6", "misión semanal de Pix · nueva de Forever", dur=3.8),
    farmeos(("Farmeo número seis", .3), 6),
    ventC(640.21, 646.89, "scene-073", 0.5, "W9 Tuercespina vanilla rumbo a Bahía del Botín (la 076 es retail)",
          "Vega de Tuercespina · rumbo a Bahía del Botín"),
    rotA(("La recompensa es una Bolsa Undermine", -.1), "Bolsa Undermine", "pepita · cuarzo · collar · anillo", dur=4.0),
    rotA(("las misiones de Pix que no", -.2), "Reinicio semanal", "lo que no termines, se borra", dur=3.6),
    com(("Españoleitor T mil escribió", -.3), "UgyUwd8E2hPVUT9ReCN4AaABAg", dur=9.0),
    mg(TEORIA, ("Tan seria que la escribió", -.2), ("Y aquí estás, Españoleitor", .3),
       [("a media reproducción", -.1), ("justo al llegar a la parte", -.1), ("que le molestaba", .3), ("sin terminar el video", -.1)],
       "cómo se escribió la teoría (Españoleitor)"),
    rot(("en el lugar exacto que describiste", -.2), "La teoría que se cumple sola", sello="!", dur=4.0),
    mg(CONTEO, ("Para compensar", -.3), ("Volvemos a Kalimdor", -.2),
       [("Para compensar", .2), ("y no dos", -.2), ("hoy van cinco", .2), ("Si sigues contando", -.1)], "la teoría, contada", y=.56),
    # =========================================================== cuna_1 (735-804,5): TOMA ATLAS
    ventC(744.61, 748.21, "scene-090", 2.0, "W10 camino nevado a la puerta de Vista Eterna (090; la 088 trae logo)",
          "Camino a Vista Eterna"),
    farmeos(("Farmeo número siete", .3), 7),
    rotA(("Farmeo número siete", -.1), "Farmeo 7", "sables y osos · desuello 280+", dur=3.8),
    pt(("Esto es desuello", -.2), "o_desuello", "Desuello 280+", dur=3.4),
    pt(("una treintena de Cuero basto", -.2), "o_cuero_basto", "Cuero basto", dur=3.4),
    rotA(("Vendido, rondaba los nueve", -.2), "≈ 9 de oro por hora", "sables · juego original", dur=3.4),
    rotA(("Algo menos: unos siete", -.2), "≈ 7 de oro por hora", "osos · sin medir en Forever", dur=3.4),
    # =========================================================== cuna_2 (805-840, clips): agradecimiento Javi Carrillo (1-dic, primera vez)
    com(("Javi Carrillo es nivel", -.3), "UgzHXX_phQkvtWZV7SN4AaABAg", dur=9.0),
    mg(DUAL, ("Porque después de la montura", -.2), ("Gracias por la suscripción", -.2),
       [("contra una dual", -.2), ("pero sí duelen", -.4)], "la dual de Javi: 13 contra 50"),
    rot(("Gracias por la suscripción, Javi", -.1), "Javi: +1 suscriptor, −37 de oro", sello="+1", dur=4.0),
    # =========================================================== cuna_3 (837,5-902,5): TOMA ATLAS (8-dic); encima rotA/pt y los MG FURBOLG/LUNAR
    rotA(("Farmeo número ocho", -.1), "Farmeo 8", "furbolgs Nevada · Aguardiente y E'ko", dur=3.8),
    farmeos(("Farmeo número ocho", .3), 8),
    mg(FURBOLG, ("Hace unas semanas", -.2), ("Los poblados de furbolgs", -.2),
       [("el Aguardiente se pedía", -.1), ("y el E'ko a menos", -.1), ("mira el precio antes", -.2)], "subasta Aguardiente y E'ko"),
    rotA(("Farmeo número nueve", -.1), "Farmeo 9", "Tela lunar · Costura 230", dur=3.8),
    farmeos(("Farmeo número nueve", .3), 9),
    mg(LUNAR, ("Con dos Telas viles", -.3), ("todavía no está confirmada", 1.2),
       [("Con dos Telas viles", .3), ("haces una Tela lunar", -.1), ("era de cuatro días", -.1)], "forja de la Tela lunar"),
    # =========================================================== alq_1 (905-952,5, clips 107/109 con texto ajeno → MG encima)
    # el MG es un panel al centro: los bordes dejaban ver la 106 (mapa de Nagrand, TBC), la página de Wowhead y la
    # infografía ARTISAN de la 107 y el texto de la 109 (OCR, 8-dic) → fondo limpio de Cuna (103/101, bajo la toma cuna_3)
    dict(_clipW(903.29, 909.5, "scene-103", 0.0, "alq_1: tapa la 106 (Nagrand, TBC)"), entra=0),
    _clipW(908.91, 917.57, "scene-101", 0.0, "alq_1: tapa la 107 (Wowhead + infografía ARTISAN)"),
    mg(ENFRIA, ("lo que sonaba a mentira", -.6), ("Magnus Frostwake", 2.4),
       [("pueden transmutar Hierro", -.1), ("y Mitril en Plata verdadera", -.1), ("La Arcanita, en cambio", -.1),
        ("Y las ocho transmutaciones", -.1), ("cuarenta y siete horas", 1.0)], "enfriamientos de transmutación"),
    _clipW(931.7, 940.8, "scene-105", 1.9, "alq_1: tapa el texto de la 109 y la 110 (Dalaran, Wrath) bajo el MG"),
    # =========================================================== peste_1 (950-1012,5): TOMA ATLAS (8-dic)
    rotA(("Ahora cruzamos el mar", -.1), "Tierras de la Peste del Este", "noreste de los Reinos del Este", dur=3.8),
    farmeos(("Farmeo número diez", .3), 10),
    rotA(("Farmeo número diez", -.1), "Farmeo 10", "Zul'Mashar · trols Fustamusgo 57-59", dur=3.8),
    pt(("Son ocho enemigos", .8), "o_pano_runico", "Tela rúnica", dur=3.4),
    rotA(("la fama no paga", -.4), "Mano de Tyr: todavía no", "ya verás por qué", dur=3.2),
    # =========================================================== peste_2 (1015-1062,5, clips): cuero basto + agradecimiento The Blumer
    rot(("Farmeo número once", -.1), "Farmeo 11 · cuero basto · desuello 275", sello="11", dur=4.0),
    pv(("cuatro patas y mal aliento", -.6), "o_desuello", "Desuello 275", dur=3.6, x=.80, y=.42),
    farmeos(("Farmeo número once", .3), 11),
    _clipW(1025.99, 1035.81, "scene-021", 0.0, "peste_2: tapa la 121 (calabozo con orbe; la voz dice Silithus)"),
    _clipW(1035.81, 1040.33, "scene-026", 1.0, "peste_2: tapa la 121 (segunda mitad)"),
    mg(CUERO, ("En el juego original, aquí y en Silithus", -.2), ("The Blumer nos dijo", -.3),
       [("casi cincuenta Cueros", -.1), ("unos tres Pellejos", -.1), ("Rondaba los trece", -.1), ("el mejor desuello", -.2)],
       "contadores desuello en la Peste"),
    com(("The Blumer nos dijo", -.3), "UgzUGwsaLfxwnm-UX2F4AaABAg", dur=7.4),
    rot(("acusar de tener suerte", -.6), "Ya no es suerte: es método", sello="✓", dur=3.6),
    # =========================================================== strat_1 (1060-1122,5): TOMA ATLAS
    pt(("la ciudad que Arthas purgó", -.6), "arthas", "Arthas", dur=3.6),
    farmeos(("Farmeo número doce", .3), 12),
    rotA(("Farmeo número doce", -.1), "Farmeo 12", "Orbes rectos · Cruzada Escarlata 57-60", dur=3.8),
    rotA(("Unos cuatro de oro la hora", -.2), "≈ 4 de oro por hora", "lado vivo · juego original", dur=3.4),
    pt(("el botín de Jarien y Sothos", -.2), "jarien", "Jarien", dur=3.4, x=.13),
    pt(("el botín de Jarien y Sothos", .2), "sothos", "Sothos", dur=3.4),
    pt(("y Ramstein, que no volvían", -.2), "ramstein", "Ramstein", dur=3.2),
    # =========================================================== strat_2 (1122,5-1167,5, clips 132-136)
    _clipW(1128.30, 1132.68, "scene-131", 0.5, "strat_2: tapa la 132 (título «Bosses / Loot» del youtuber; la 131 quedó bajo el Atlas)"),
    pv(("un paladín que junta", -.4), "paladin", "Paladín", dur=4.6, x=.80, y=.42),
    mg(PALADIN, ("Por hora salían", -.3), ("Antes de que los demás protesten", -.2),
       [("unos ciento sesenta telas", -.1), ("Esencias de no-muerte", -.1), ("Unos doce de oro", -.1), ("más o menos", -.1)],
       "contadores el truco del paladín"),
    rot(("con el diez por ciento extra", -.4), "Mazmorras 50+: los enemigos pegan +10 %", sello="!", dur=4.4),
    # =========================================================== oeste_1 (1167,5-1232,5): TOMA ATLAS
    farmeos(("Farmeo número trece", .3), 13),
    rotA(("Farmeo número trece", -.1), "Farmeo 13", "Vega del Amparo · obreros 55-57", dur=3.8),
    pt(("Uno de cada tres suelta tela", -.1), "o_pano_runico", "Tela rúnica", dur=3.4),
    # =========================================================== est_1 (1232,5-1297,5): TOMA ATLAS
    farmeos(("Farmeo número catorce", .3), 14),
    rotA(("Farmeo número catorce", -.1), "Farmeo 14", "Altar de las Tormentas · Pilar de Ceniza", dur=3.8),
    rotA(("unos nueve de oro la hora", -.2), "Cola de fuego ≈ 9 de oro", "escorpiones 52-57 · juego original", dur=3.4),
    # =========================================================== roca_1 (1297,5-1352,5): TOMA ATLAS
    farmeos(("Farmeo número quince", .3), 15),
    # =========================================================== nofun_1/2 (1352,5-1472,5, clips): lo que NO funciona + Periss + Rukiv
    _clipW(1372.59, 1380.80, "scene-160", 0.0, "nofun_1: tapa la 162 (globo en inglés)"),
    _clipW(1380.80, 1381.95, "scene-161", 8.9, "nofun_1: tapa la 162 (cola)"),
    mg(NOFUN, ("Y ahora, lo que NO funciona", -.2), ("Y hablando de cosas que no funcionan", -.3),
       [("Primero, la Mano de Tyr", -.1), ("Las fórmulas de encantamiento", -.1), ("Segundo, el tributo", -.1),
        ("Tercero, los elementales", -.1), ("Y cuarto, el Atriplex", -.1), ("No la recojas ni por lástima", -.2)],
       "desmentido lo que no funciona"),
    com(("Sr Periss pasó por el último video", -.3), "Ugz6Miw51mNBg2042aB4AaABAg", dur=10.0),
    com(("Rukiv, en cambio, sí vino", -.3), "UgzsNrr8YGbldxXzFcF4AaABAg", dur=12.0),
    _clipW(1463.9, 1465.6, "scene-173", 10.3, "nofun_2: tapa el rótulo Auction House de la 172 (OCR, 8-dic)"),
    mg(PESCA, ("Según sus cuentas", -.3), ("Ironías del oficio", -.1),
       [("Según sus cuentas", .1), ("entre catorce y veinte", -.1), ("tú lo mediste con caña", -.1), ("Así que la cifra buena", -.1)],
       "balanza la pesca de Rukiv"),
    # =========================================================== subasta_1 (1472,5-1535, clips)
    pv(("Para la Guarida de Onyxia", -.3), "guarida_onyxia_carga", "Guarida de Onyxia", dur=3.6, x=.80, y=.40),
    mg(ONYXIA, ("el Frasco de resistencia cromática", -.3), ("Para las Cavernas del Túmulo", -.3),
       [("el Frasco de resistencia cromática", -.1), ("y el Ascua Juju", -.1), ("Y la Poción de protección", -.1),
        ("Onyxia respira", -.1)], "cadena contra el aliento de Onyxia"),
    rot(("los frascos Naturales", -.3), "Frascos Naturales · +30 aguante", sello="T", dur=4.0),
    _clipW(1517.96, 1523.19, "scene-166", 0.5, "subasta_1: tapa la 179 (meme de caras)"),
    # detectores del MASTER (8-dic): 119 = Masacre Norte en 4:3 con franjas; 124 = Tuercespina y congelada 2,5 s;
    # 180 termina en el mapa 4:3 con franjas. Tramos nuevos de Meisio (mismos videos de fuentes.json).
    dict(_clipW(1012.76, 1019.95, "_extra/peste_420", 0.0, "peste_2: bestia de la Peste (tapa la 119 en 4:3)"),
         entra=0, sale=.35),   # hasta 1019.95: el barrido 119→120 dura ~0,4 s y asomaba la 119
    dict(_clipW(1054.21, 1060.4, "_extra/peste_1100", 0.0, "peste_2: bosque de la Peste (tapa la 124 congelada)"),
         entra=0, sale=0),
    dict(_clipW(1530.6, 1535.25, "_extra/ungoro_700", 0.0, "subasta_1: Un'Goro (tapa el mapa 4:3 de la 180)"),
         sale=0),
    mg(NATURAL, ("Se hacen con un Vial imbuido", -.3), ("Los materiales de elixires", -.3),
       [("Se hacen con un Vial imbuido", .1), ("con hierbas que solo existen", -.1), ("El problema", -.1),
        ("no es el frasco", -.1)], "forja del Frasco Natural"),
    # =========================================================== subasta_2 (1535-1582,5, clips)
    _clipW(1540.20, 1546.58, "scene-167", 1.5, "subasta_2: tapa la 182 (caja «Nothing to see»)"),
    _clipW(1546.58, 1556.40, "scene-164", 0.0, "subasta_2: tapa la 183 (logo WoW retail)"),
    _clipW(1556.40, 1558.96, "scene-030", 0.5, "subasta_2: tapa la 183 (cola)"),
    mg(SUBASTA2, ("Los materiales de elixires", -.2), ("Y si algo escaso", -.3),
       [("se pedía el Champiñón", -.1), ("y la Gromsanguina", -.1), ("Y la Carne de gusano", -.1), ("Antes del nueve", -.2)],
       "subasta materiales de elixires"),
    _clipW(1572.89, 1582.79, "scene-170", 0.0, "subasta_2: tapa la 186 (texto Moulder/Timmy)"),
    rot(("Mister Graphed, en Puerto Pólvora", -.2), "Mister Graphed · Puerto Pólvora · precio fijo = techo", sello="$", dur=5.0),
    # =========================================================== montura (1582,5-1647,5, clips)
    mg(FACTURA2, ("Si eres Honorable", -.3), ("Paladines y brujos", -.4),
       [("unos novecientos por la equitación", -.1), ("unos ciento ochenta", -.1), ("según nuestras cuentas", -.3),
        ("según nuestras cuentas", .4)], "factura Honorable −10 %"),
    pv(("Paladines y brujos", -.3), "montura_paladin", "Corcel de guerra · paladín", dur=4.2, x=.20, y=.42),
    pv(("Paladines y brujos", .3), "montura_brujo", "Corcel nefasto · brujo", dur=4.0, x=.80, y=.42),
    rot(("reciben la equitación de oficial gratis", -.3), "Paladín y brujo: equitación de oficial GRATIS con su misión", sello="0", dur=4.2),
    rot(("desde el diez de noviembre se ligan", -.4), "Raciales: ligadas al recogerlas desde el 10-nov", sello="✕", dur=4.4),
    _clipW(1626.49, 1634.84, "scene-169", 0.0, "montura: tapa la 192 (Dalaran)"),
    com(("Alexander Herrera es nivel", -.3), "Ugz0nFjcxadUl1pqnHZ4AaABAg", dur=9.0),
    rot(("Te faltan unos mil ciento", -.3), "Alexander: faltan ~1 159 de oro", sello="41", dur=4.4),
    # =========================================================== cierre (1647,5-1693,75, clips)
    rot(("Quince farmeos, dos continentes", -.2), "15 farmeos · 2 continentes · tope 5 por hora", sello="15", dur=5.0),
    dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", "roca_1c.mp4"), de=1677.34, a=1686.01, desde=4.6,
         entra=_FV, sale=_FV, nombre="clip cierre: el mapa cerrado (roca_1c) tapa la 198 «mándale este mapa»"),
]

FX = [d for x in FX for d in (x if isinstance(x, list) else [x])]

ROTULOS = [   # solo énfasis (nada de subtítulos); paleta amarillo/rojo/blanco; arriba (y .16)
    dict(texto="1 200 DE ORO", en="Mil doscientos de oro", dur=3.0, tam=150, color="amarillo", y=.16),
    dict(texto="9 DE DICIEMBRE", en=("el miércoles nueve de diciembre", .1), dur=3.0, tam=140, color="amarillo", y=.16),
    dict(texto="MORIR JUNTOS SALE CARO", en="decide morir junto", dur=2.6, tam=96, color="rojo", y=.77),   # 8-dic: a .16 pisaba las pegatinas y a .36 el rastreador
    dict(texto="BRÚJULA, NO PROMESA", en="como brújula, no como promesa", dur=2.8, tam=120, color="amarillo", y=.16),
    dict(texto="EQUITACIÓN GRATIS", en="te sale gratis", dur=2.8, tam=130, color="amarillo", y=.16),
    dict(texto="7 DE CADA 10", en=("Unos siete de cada diez", .1), dur=2.8, tam=140, color="amarillo", y=.16),
    dict(texto="LA MISMA MALA SUERTE", en="la misma mala suerte", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="CINCO AGRADECIMIENTOS", en=("hoy van cinco agradecimientos", .1), dur=2.8, tam=110, color="amarillo", y=.16),
    dict(texto="LAS MATEMÁTICAS DUELEN", en=("pero sí duelen", -.2), dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="10 % DE DESCUENTO", en=("un diez por ciento de descuento", .1), dur=2.8, tam=130, color="amarillo", y=.16),
    dict(texto="5 ENTRADAS POR HORA", en=("cinco entradas por hora", .1), dur=2.8, tam=120, color="amarillo", y=.16),
    dict(texto="IRONÍAS DEL OFICIO", en=("Ironías del oficio", .4), dur=2.6, tam=110, color="amarillo", y=.16),
    dict(texto="SUSCRÍBETE", en="suscríbete y compártelo con tu", dur=3.0, tam=150, color="amarillo", y=.16),
]
SFX = {}
# SFX de la pelea del gancho (atlas/render/gancho_sfx.json, mismos segundos que el video; debajo del narrador)
_GSFX = os.path.join(_D, "atlas", "render", "gancho_sfx.json")
PISTAS = [dict(sfx="pelea_" + k.split("__")[-1], en=t, vol=round(v * .5, 2))
          for t, k, v in (_json.load(open(_GSFX)) if os.path.exists(_GSFX) else [])]
APOYOS = []
