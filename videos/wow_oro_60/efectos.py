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
         "UgzHXX_phQkvtWZV7SN4AaABAg": "Javi Carrillo", "UgzUGwsaLfxwnm-UX2F4AaABAg": "The Blumer"}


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
            (250.91, 255.15, "W3 desollando escorpiones (030 Silithus)"),
            (417.38, 420.44, "W5 devilsaurio tirano en Un'Goro (049)"),
            (563.87, 567.37, "W8 Feralas camino a las ruinas (066)")]
# Ventanas cuyo beat de abajo NO sirve (033 = Nagrand de TBC, 052 = retail): el clip va ENCIMA de la toma, de otro beat.
def _clipW(a, b, esc, desde, nota):
    return dict(tipo="video", ruta=os.path.join(_D, "medios", esc + ".mp4"), de=a, a=b, desde=desde, entra=_FV, sale=_FV,
                nombre=f"clip {nota}")
_FV = .3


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
                                                ("ability_mount_blackpanther", "Montura épica", 200)], 1200, sello="MÁS O MENOS")
ENFRIA = M.enfriamientos("CADA CUÁNTO SE TRANSMUTA", [("inv_ingot_02", "Hierro en Oro", 1, 24),
                                                       ("inv_ingot_08", "Mitril en Plata verdadera", 1, 24),
                                                       ("inv_misc_stonetablet_05", "Arcanita", 47, None),
                                                       ("spell_fire_volcano", "Esencias (8 recetas)", 23, None)],
                          sello="LA ARCANITA NO SE APURA")   # 3.ª animación nueva (alq_1)
TRANSMUTA = M.transmuta("HIERRO EN ORO", "inv_ingot_iron", "Barra de hierro", "inv_ingot_02", "Barra de oro", "24 h", "1 h",
                        sello="CADA HORA")

CAMARA = {}
FUNDIDO = {}
FX = [
    # =========================================================== OVERGEAR: fondo de marca PRIMERO (debajo de reseñas, packshot y código)
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de="Si reservas dos horas", a=FIN_OG,
         entra=.3, nombre="og fondo marca"),
] + TOMAS + [
    # =========================================================== INTRO (0-85 s): MG desde el segundo 0
    pv(("en World of Warcraft Forever", -.2), "logo_wow_forever", "World of Warcraft Forever", dur=3.6, x=.82, y=.30, tam=380),
    mg(FACTURA, ("Mil doscientos de oro", 2.9), ("Y el miércoles nueve", -.3),
       [("mil por la equitación", -.1), ("unos doscientos por la", -.1), ("unos doscientos por la", 1.5),
        ("Y el miércoles nueve", -1.3)], "factura equitación + montura = 1 200", x=.40),
    # f1: bandas del 9-dic = consumibles y reparación
    filav(("frascos, pociones, comida", -.2),
          [("frasco_titanes", "Frascos", None), ("o_pocion", "Pociones", ("pociones, comida", -.1)),
           ("comida", "Comida", ("comida, y una factura", -.1)), ("o_reparar", "Reparación", ("una factura de reparación", -.1))],
          dur=5.6, xs=(.14, .32, .50, .68), y=.60),
    # f2: el mapa ORIGINAL del mundo tapa la scene-004 (retail) entera
    mapa("mundo_ruta", [(11.0, 89.5, "Silithus", "las arenas", F("fuerte_cenarion")),
                        (28.49, 11.91, "Cuna del Invierno", "las nieves", F("o_pano_runico")),
                        (93.2, 25.5, "Tierras de la Peste", "Reinos del Este", F("o_oro"))],
         ("Así que aquí van quince", -.6), ("Y una advertencia honesta", .5),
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
    # sil_2_1 Punta de Staghelm · sil_2_2 Flamereaver · sil_2_3 ruta en círculo
    pv(("En la Punta de Staghelm", -.1), "twilight_avenger", "Twilight Avenger", dur=5.6, x=.80, y=.46, tam=440),
    rot(("de nivel cincuenta y ocho", -.2), "Punta de Staghelm · nivel 58-60", sello="4", dur=4.0),
    pv(("el campamento de los Twilight", -.2), "twilight_flamereaver", "Twilight Flamereaver", dur=5.6, x=.20, y=.46, tam=440),
    rot(("seis enemigos de nivel sesenta", -.2), "6 enemigos · ≈ 3 de plata por muerte", sello="6", dur=4.4),
    filav(("limpias uno, cruzas al otro", -.2), [("twilight_avenger", "Campamento 1", None),
                                               ("twilight_flamereaver", "Campamento 2", ("cruzas al otro", -.1)),
                                               ("o_pano_runico", "Y vuelta", ("cuando vuelves ya están", -.1))],
          dur=6.4, xs=(.22, .50, .78), y=.56, tam=320),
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
    _clipW(275.53, 279.59, "scene-032", .4, "W4 desollar todo (032 Silithus; la 033 es Nagrand)"),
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
    rotA(("Farmeo número cuatro", -.1), "Farmeo 4", "Cráter de Un'Goro · devilsaurios", dur=3.6),
    pt(("Aquí vienes por los devilsaurios", -.2), "devilsaurio", "Devilsaurio", dur=4.0, tam=320),
    pt(("sacas Cuero de devilsaurio", -.2), "o_cuero_devilsaurio", "Cuero de devilsaurio", dur=3.6),
    _clipW(440.91, 444.15, "scene-050", 2.0, "W6 pelea con devilsaurio (050 Un'Goro; la 052 es retail)"),
    rotA(("un descuido es una visita", -.2), "Pegan como carretas", "un descuido = visita al espíritu", dur=3.6),
    pt(("Para vender y reparar", -.2), "o_reparar", "Vendedor y reparación", dur=3.4),
    rotA(("y un vuelo para salir", -.2), "Refugio del Alguacil", "vendedor · reparación · vuelo", dur=3.6),
    # =========================================================== ung_2 (470-502,5): agradecimiento Kaizerola (2-dic, primera vez)
    com(("Kaizerola nos contó que", -.3), "UgzUEYkp1wGMUgrAizh4AaABAg", dur=7.6),
    pv(("y que encima las desuella", -.2), "o_desuello", "Desuello", dur=3.6, x=.78, y=.44),
    rot(("Ahora toca subir por el oeste", -.1), "Siguiente parada: Feralas", sello="→", dur=3.4),
    # =========================================================== fer_2 (clips): La Masacre en grupo + hotfix 1-dic
    rot(("Y para los que tienen cuatro amigos", -.1), "La Masacre en grupo de 5 · ≈ 12 de oro/h (juego original)", sello="5", dur=4.6),
    rot(("Immol'thar y Tsu'zee vuelven", -.6), "Ajuste del 1-dic: Immol'thar y Tsu'zee vuelven", sello="!", dur=4.2),
    rot(("ahora pegan un diez por ciento más", -.2), "+10 % de daño en mazmorras 50+", sello="!", dur=3.6),
    pv(("Más lento, más reparaciones", -.1), "o_reparar", "Más reparaciones", dur=3.4, x=.80, y=.40),
    rot(("por el tributo del Rey Gordok", -.2), "Tributo del Rey Gordok ≠ montura", sello="✗", dur=3.8),
    # =========================================================== burla1 (clips): crítica a Españoleitor (1-dic, primera vez)
    # =========================================================== fer_1 (502,5-572): TOMA ATLAS; encima solo pt() y rotA
    rotA(("Farmeo número cinco", -.1), "Farmeo 5", "La Masacre Este · brujos", dur=3.6),
    pt(("para brujos", -.2), "ico_brujo", "Brujo", dur=3.6),
    _clipW(533.37, 536.97, "scene-062", 5.0, "W7 brujo farmeando La Masacre Este (062; la 063 es un mago)"),
    pt(("doscientos telas rúnicas", -.2), "o_pano_runico", "Tela rúnica", dur=3.6),
    # =========================================================== tue_1 (617-689): TOMA ATLAS
    rotA(("Farmeo número seis", -.1), "Farmeo 6", "misión semanal de Pix · nueva de Forever", dur=3.8),
    _clipW(642.71, 649.39, "scene-073", 0.5, "W9 Tuercespina vanilla rumbo a Bahía del Botín (la 076 es retail)"),
    rotA(("La recompensa es una Bolsa Undermine", -.1), "Bolsa Undermine", "pepita · cuarzo · collar · anillo", dur=4.0),
    rotA(("las misiones de Pix que no", -.2), "Reinicio semanal", "lo que no termines, se borra", dur=3.6),
    com(("Españoleitor T mil escribió", -.3), "UgyUwd8E2hPVUT9ReCN4AaABAg", dur=9.0),
    rot(("Es una teoría seria", -.1), "Teoría seria: no cupo en un comentario", sello="?", dur=4.0),
    rot(("en el lugar exacto que describiste", -.2), "La teoría que se cumple sola", sello="!", dur=4.0),
    # =========================================================== cuna_1 (735-804,5): TOMA ATLAS
    _clipW(747.11, 750.71, "scene-090", 2.0, "W10 camino nevado a la puerta de Vista Eterna (090; la 088 trae logo)"),
    rotA(("Farmeo número siete", -.1), "Farmeo 7", "sables y osos · desuello 280+", dur=3.8),
    pt(("Esto es desuello", -.2), "o_desuello", "Desuello 280+", dur=3.4),
    pt(("una treintena de Cuero basto", -.2), "o_cuero_basto", "Cuero basto", dur=3.4),
    rotA(("Vendido, rondaba los nueve", -.2), "≈ 9 de oro por hora", "sables · juego original", dur=3.4),
    rotA(("Algo menos: unos siete", -.2), "≈ 7 de oro por hora", "osos · sin medir en Forever", dur=3.4),
    # =========================================================== cuna_2 (805-840, clips): agradecimiento Javi Carrillo (1-dic, primera vez)
    com(("Javi Carrillo es nivel", -.3), "UgzHXX_phQkvtWZV7SN4AaABAg", dur=9.0),
    pv(("contra una dual de cincuenta", -.6), "o_oro", "13 de oro vs. 50", dur=4.4, x=.80, y=.42),
    rot(("Gracias por la suscripción, Javi", -.1), "Javi: +1 suscriptor, −37 de oro", sello="+1", dur=4.0),
    # =========================================================== cuna_3 (840-905): TOMA ATLAS pendiente (mar 8); encima solo rotA/pt
    _clipW(843.4, 853.2, "scene-096", .3, "PROV cuna_3: tapa la 099 (Northrend)"),
    _clipW(887.6, 894.3, "scene-095", 4.0, "PROV cuna_3: tapa la 104 (patrón Rasganorte)"),
    rotA(("Farmeo número ocho", -.1), "Farmeo 8", "furbolgs Winterfall · Firewater y E'ko", dur=3.8),
    rotA(("se pedía a poco menos", -.2), "Firewater < 1 de oro · E'ko < ½", "subasta, hace unas semanas", dur=3.8),
    rotA(("Farmeo número nueve", -.1), "Farmeo 9", "Tela lunar · Costura 230", dur=3.8),
    pt(("con dos telas viles", -.2), "o_pano_runico", "Tela vil ×2 → Tela lunar", dur=3.6),
    rotA(("todavía no está confirmada", -.3), "Espera: 4 días en el original", "en Forever, sin confirmar", dur=3.4),
    # =========================================================== alq_1 (905-952,5, clips 107/109 con texto ajeno → MG encima)
    mg(ENFRIA, ("lo que sonaba a mentira", -.6), ("Magnus Frostwake", 2.4),
       [("pueden transmutar Hierro", -.1), ("y Mitril en Plata verdadera", -.1), ("La Arcanita, en cambio", -.1),
        ("Y las ocho transmutaciones", -.1), ("cuarenta y siete horas", 1.0)], "enfriamientos de transmutación"),
    _clipW(937.3, 943.3, "scene-105", 5.0, "alq_1: tapa la 110 (Dalaran, Wrath) bajo el MG"),
    # =========================================================== peste_1 (952,5-1015): TOMA ATLAS pendiente (mar 8)
    _clipW(988.6, 997.5, "scene-112", 0.0, "PROV peste_1: tapa la 116 (Drakuru, Northrend)"),
    rotA(("Ahora cruzamos el mar", -.1), "Tierras de la Peste del Este", "noreste de los Reinos del Este", dur=3.8),
    rotA(("Farmeo número diez", -.1), "Farmeo 10", "Zul'Mashar · trols Mossflayer 57-59", dur=3.8),
    pt(("Son ocho enemigos", .8), "o_pano_runico", "Tela rúnica", dur=3.4),
    rotA(("la fama no paga", -.4), "Tyr's Hand: todavía no", "ya verás por qué", dur=3.2),
    # =========================================================== peste_2 (1015-1062,5, clips): cuero basto + agradecimiento The Blumer
    rot(("Farmeo número once", -.1), "Farmeo 11 · cuero basto · desuello 275", sello="11", dur=4.0),
    pv(("cuatro patas y mal aliento", -.6), "o_desuello", "Desuello 275", dur=3.6, x=.80, y=.42),
    pv(("casi cincuenta Cueros bastos", -.2), "o_cuero_basto", "≈ 50 Cueros bastos/h", dur=4.4, x=.18, y=.60),
    rot(("el mejor desuello", -.3), "≈ 13 de oro/h · el mejor desuello de la lista (juego original)", sello="!", dur=4.0),
    _clipW(1028.6, 1038.2, "scene-021", 0.0, "peste_2: tapa la 121 (calabozo con orbe; la voz dice Silithus)"),
    _clipW(1038.2, 1042.7, "scene-026", 1.0, "peste_2: tapa la 121 (segunda mitad)"),
    com(("The Blumer nos dijo", -.3), "UgzUGwsaLfxwnm-UX2F4AaABAg", dur=7.4),
    rot(("acusar de tener suerte", -.6), "Ya no es suerte: es método", sello="✓", dur=3.6),
]

FX = [d for x in FX for d in (x if isinstance(x, list) else [x])]

ROTULOS = [   # solo énfasis (nada de subtítulos); paleta amarillo/rojo/blanco; arriba (y .16)
    dict(texto="1 200 DE ORO", en="Mil doscientos de oro", dur=3.0, tam=150, color="amarillo", y=.16),
    dict(texto="9 DE DICIEMBRE", en=("el miércoles nueve de diciembre", .1), dur=3.0, tam=140, color="amarillo", y=.16),
    dict(texto="MORIR JUNTOS SALE CARO", en="decide morir junto", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="BRÚJULA, NO PROMESA", en="como brújula, no como promesa", dur=2.8, tam=120, color="amarillo", y=.16),
    dict(texto="EQUITACIÓN GRATIS", en="te sale gratis", dur=2.8, tam=130, color="amarillo", y=.16),
    dict(texto="7 DE CADA 10", en=("Unos siete de cada diez", .1), dur=2.8, tam=140, color="amarillo", y=.16),
    dict(texto="LA MISMA MALA SUERTE", en="la misma mala suerte", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="CINCO AGRADECIMIENTOS", en=("hoy van cinco agradecimientos", .1), dur=2.8, tam=110, color="amarillo", y=.16),
    dict(texto="LAS MATEMÁTICAS DUELEN", en=("pero sí duelen", -.2), dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="10 % DE DESCUENTO", en=("un diez por ciento de descuento", .1), dur=2.8, tam=130, color="amarillo", y=.16),
]
SFX = {}
PISTAS = []
APOYOS = []
