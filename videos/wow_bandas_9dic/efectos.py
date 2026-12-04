# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (SECUENCIA YT + KIT ATLAS 3D, Crónicas de Warcraft;
2-dic-2026). Modelo: videos/wow_ajustes_macros/efectos.py (helpers, kit de 4 estilos, tooltips de Wowhead, comentarios y Overgear)
+ videos/wow_oro_30_50/efectos.py (Fc: caras, mapas del kit).
- 15 TOMAS 3D a cuadro entero (rediseño 2-3 dic, estilo «Azeroth Mapped Out») (atlas/tomas/_lista.json → atlas/render/<n>.mp4, tiempos globales; las renderiza el usuario): FX
  `video` sin ancho, por orden de inicio (la siguiente se funde sobre la anterior). Encima solo pegatinas PEQUEÑAS arriba a la
  derecha (`pt()`), nunca mapas ni pantallas (se dibujan encima del video y taparían la toma).
- Animaciones NUEVAS (R48) en nucleo/mg_wow.py: `gema` (5 fragmentos → gema corrupta → los Vigías), `reputacion` (barra de los
  Vigías, broche, estatuilla de búho, ¿Honorable?), `fases` (Onyxia 100/65/40 con sus habilidades, 3 veces), `sellos` (16 misiones
  de la Alianza y 15 de la Horda en un pergamino de lacre) + `relevo` y `votacion` de fx_voces.py.
- Comentarios (≤ 10 días, ninguno usado antes): burla1 bad.3lood · gracias1 Rubén, Héctor · burla2 Cristian, Vill, Jordi ·
  gracias2 Lily, Zona Interditada, Jornada Casual · cierre Lord Solux.
- Overgear (420-510 s, el Profeta): fondo de marca DEBAJO de reseñas, packshot y código; logo blanco en la esquina; capturas de la
  página de coaching (pantallas/og_coaching_25nov.jpg, og_coaching_precio.jpg); CRONICAS10 cuando la voz lo dice. Sin BiS, sin
  prometer botín, nada contra comprar oro. Enlace /CRONICAS/9 en la descripción.
- Esquina abajo-izquierda (x .27, y .86) LIBRE en los relevos (~4,6 s; placa de fx_voces) y el centro libre en las papeletas.
  python fab.py wow_bandas_9dic fx --seco | python fab.py wow_bandas_9dic chequeo | python videos/wow_bandas_9dic/_promesas.py
"""
import json as _json
import os

import mg_tes as T
import mg_wow as M
import mg_wow_estilos as E

_D = os.path.dirname(os.path.abspath(__file__))
_PEG, _PAN, _CAR = (os.path.join(_D, c) for c in ("pegatinas", "pantallas", "caras"))
_PEG_MAC = os.path.join(_D, "..", "wow_ajustes_macros", "pegatinas")   # ícono de clase (patrocinio: «tu clase»)
OG = r"medios\_overgear" + "\\"
OGF = OG + "forever\\"
CREATIVO = OG + "CRONICAS10_forever.mp4"
CODIGO = ("Usa el código CRONICAS10", -1.75)   # 3-dic (revisar-master #10): con -0.4 el código se leía 1,3 s tarde   # el código del creativo sale ~3 s después de entrar: así coincide con la voz
FIN_OG = ("La cima del Hyjal es una", -.4)    # primera frase de la escena siguiente (relevo_3) − 0,4
TEMA_PEG = "wow"
V, RJ = "verde", "#ff3b3b"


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
        anim["estancia"] = _EST_CARA[_rot_marco["cara"] % len(_EST_CARA)]   # la lupa tapaba la CARA (hoja 2-dic)
        _rot_marco["cara"] += 1
    return dict(tipo="mg", fn=PA.variado(ruta, titulo, tam, tema=TEMA_PEG, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre=f"pegatina {base} {titulo}", ver=1.0)


def pt(en, slug, titulo, dur=3.2, y=.24, x=.87, tam=280):
    """Pegatina PEQUEÑA sobre una toma 3D (arriba a la derecha, sin tapar la maqueta)."""
    return pv(en, slug, titulo, dur=dur, x=x, y=y, tam=tam)


def filav(en, items, y=.62, tam=280, dur=4.2, xs=(.12, .28, .44, .60, .76)):
    """Fila de pegatinas; items = [(slug o ruta, título, ancla o None = la misma)]."""
    return [pv(it[2] or en, it[0], it[1], dur=dur, x=xs[i], y=y, tam=tam) for i, it in enumerate(items)]


QUIEN = {"Ugwbsv9gTlH63G9fUJ54AaABAg": "bad.3lood", "UgzvAkAcoZuhZnMZD194AaABAg": "Rubén", "UgxEvKjJ4fRKU8FzB_t4AaABAg": "Héctor",
         "UgwAETJSs8gCyV3omTJ4AaABAg": "Cristian", "UgwnQogoIgEDlI8gJDl4AaABAg": "Vill", "Ugz3bUg5MzpaJ3yf9AB4AaABAg": "Jordi",
         "UgwKSJBlZ8yukqysGYZ4AaABAg": "Lily", "Ugzztxz77TgBmCEPzuZ4AaABAg": "Zona Interditada",
         "UgyuuXtHHDTRsmXVz0V4AaABAg": "Jornada Casual", "Ugzhgj8jV-2Qu8Q93g54AaABAg": "Lord Solux"}


def com(en, id_, dur=5.4, x=.30, y=.30, tam=760):
    return dict(tipo="mg", fn=T.pegatina(F("com_" + id_), "", tam), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre=f"pegatina com_{id_} {QUIEN.get(id_, '')}".strip(), ver=1.0)


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0, ruta=None, nombre=None):
    r = ruta or os.path.join(_PAN, slug + ".jpg")
    return dict(tipo="pantalla", fn=M.pantalla(r, zoom, pan, oscuro=oscuro), de=de, a=a, entra=.5, sale=.5,
                nombre="pantalla " + (nombre or slug), ver=2.0)


def mapa(nom, puntos, de, a, marcas, titulo, sub=None, estilo=None, zmax=1.5):
    """Mapa del KIT (siempre el mapa ORIGINAL, ícono en cada punto). puntos = [(x, y, rótulo, sub, slug)] de mapas/_puntos.json."""
    return E.mapa_e(nom, [E.P(x, y, r, sb, Fc(f) if f and not str(f).startswith("ico:") else f) for x, y, r, sb, f in puntos],
                    de, a, marcas, titulo, sub, estilo=estilo, zmax=zmax)


_WH = _json.load(open(os.path.join(_D, "_wowhead_ids.json"), encoding="utf-8"))
_TIPS = []


def tarj(en, slug, *a, **k):
    """E.tarjeta_e con el ícono del objeto y, al otro lado, su TOOLTIP REAL de Wowhead Forever (APOYO wowhead)."""
    k.setdefault("x", .76)
    k.setdefault("tam", 420)
    out = [E.tarjeta_e(en, F(slug), *a, **k)]
    w = _WH.get(slug) or {}
    if w.get("ref") and "/achievement/" not in w["ref"]:
        ref = w["ref"]
        if w.get("tipo") == "spell":
            pre, n = ref.rsplit("/", 1)
            ref = f"{pre}/spell/{n}"
        lado = .45 if k["x"] > .5 else .55
        _TIPS.append(dict(en=en, wowhead=ref, dur=k.get("dur", 5.0), x=lado, y=.44, size=.28))
    return out


def tarjc(en, slug, titulo, sub=None, dur=4.4, x=.76, y=.50, tam=480):
    """Tarjeta de criatura o PNJ con su CARA (kit de 4 estilos en rotación)."""
    return E.tarjeta_e(en, Fc(slug), titulo, sub, dur=dur, x=x, y=y, tam=tam)


def _placa(d, desde):
    """3-dic (revisar-master #11): placa oscura difuminada DETRÁS del título de una tarjeta (filas desde `desde` hasta el final
    del dibujo), para que los nombres de jugadores del clip no se lean encima. Sigue el fundido de la propia tarjeta."""
    import cv2 as _cv2
    import numpy as _np
    fn0 = d["fn"]

    def fn(dt, dur, marcas):
        im = _np.asarray(fn0(dt, dur, marcas)).copy()
        h, w = im.shape[:2]
        al = im[..., 3]
        filas = _np.where(al[desde:].max(1) > 0)[0]
        if not len(filas):
            return im
        y0, y1 = desde + filas[0] - 10, desde + filas[-1] + 14
        m = _np.zeros((h, w), _np.float32)
        _cv2.rectangle(m, (18, max(0, y0)), (w - 18, min(h - 1, y1)), 1.0, -1)
        m = _cv2.GaussianBlur(m, (0, 0), 9) * .66 * (al.max() / 255.0)
        a1 = al.astype(_np.float32) / 255.0
        a_out = a1 + m * (1 - a1)
        rgb = im[..., :3].astype(_np.float32) * (a1 / _np.maximum(a_out, 1e-4))[..., None]
        im[..., :3] = _np.clip(rgb, 0, 255).astype(_np.uint8)
        im[..., 3] = _np.clip(a_out * 255, 0, 255).astype(_np.uint8)
        return im
    d["fn"] = fn
    return d


def rotA(en, titulo, sub="", dur=3.0, x=.5, y=.84):
    """Rótulo SOBRE una toma Atlas (estilo_atlas3d.md: dentro de la toma, acabado mg_atlas: placa casi negra con filo dorado,
    Cinzel + FRIZQT; nunca oro ni madera encima del mapa). Revisión antes del render, 3-dic."""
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


def chico(fn, k):
    """MG reducido a k (el panel de fases tapaba el 85 % del cuadro justo cuando la mecánica se veía en el clip)."""
    import cv2 as _cv2

    def g(dt, dur, marcas):
        return _cv2.resize(fn(dt, dur, marcas), None, fx=k, fy=k, interpolation=_cv2.INTER_AREA)
    return g


def rot(en, texto, sello=None, dur=4.0):
    """Rótulo inferior del kit (rota estilos): borde izquierdo a 150 px y y=.85. NUNCA en los 4,6 s de un relevo."""
    return E.rotulo_e(en, texto, sello=sello, dur=dur, izq=150, y=.85)


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


_ICONO = {k: v["icono"] for k, v in _json.load(open(os.path.join(_PEG, "_creditos.json"), encoding="utf-8")).items() if v.get("icono")}


def tar(en, titulo, icono, lineas, calidad="amarillo", dur=5.0, x=.72, size=.46):
    """Ficha de interfaz (tooltip del juego) a la derecha. icono = nombre de Wowhead o slug de pegatina. Va a APOYOS."""
    if os.path.exists(F(icono)):   # 3-dic: pegatina sin ícono de Wowhead → su PNG (antes salía un cuadro negro: zamimg 404)
        icono = _ICONO.get(icono) or os.path.abspath(F(icono))
    return dict(en=en, dur=dur, x=x, size=size, tarjeta=dict(titulo=titulo, calidad=calidad, icono=icono, lineas=lineas))


# ---------------------------------------------------------------- TOMAS 3D (Kit Atlas; el render lo hace el usuario)
_LUGARES = {
    "K1_tres_puertas": "Kalimdor Monte Hyjal Cuna del Invierno Bastión Faucenegra Azshara furbolgs tres entradas portones I II III "
                       "último jefe Profundidades de Roca Negra sin sintonización grupo de diez",
    "K2_prision_hyjal": "Monte Hyjal mapa original puerta de las Cavernas del Túmulo prisión de Illidan Tempestira bajo la Cumbre de "
                        "la Eternidad jaula sello de Malfurion Pozo de la Eternidad cima del Hyjal",
    "K2b_cima_nordrassil": "Cima Hyjal cumbre del Monte Hyjal Nordrassil Árbol del Mundo sello de la prisión debajo",
    "K3_hyjal_pie": "Monte Hyjal Bluebell Fayran Elthas maestros de vuelo huellas techo de runas cumbre Nordrassil tooltip "
                    "sintonización entrada guardián",
    "K4_marjal": "Marjal Revolcafango Theramore Ciénaga de los Dracos Guarida de Onyxia Nefarian Roca Negra Vuelo Negro crías "
                 "Poblado Murohelecho Horda Alianza titiritero",
    "K5_alianza_este": "Estepas Ardientes Vigilia de Morgan Helendis Rivacuerno rastreador de misión Cumbre de Roca Negra cadena de "
                       "la Alianza Piedra de hogar Villa del Lago Crestagrana bajo asedio Solomon Ventormenta Bolvar petición "
                       "DENEGADA lacre de dragón negro Lady Katrana Prestor Maxwell John Andrajoso Ruinas de Thaurissan",
    "K6a_rn_windsor": "Profundidades de Roca Negra Bloque de detención Windsor celda misiones",
    "K6a2_rn_jefes": "Profundidades de Roca Negra piso 2 Argelmach Forjainquina fuga de la prisión",
    "K7a_mazthoril": "Haleh Cuna del Invierno cueva de Mazthoril runa al final de la cueva",
    "K7b_cruce": "cadena de la Alianza Vigilia de Morgan Ventormenta Bolvar cruzar a Kalimdor Haleh",
    "K6b_cumbre_drakkisath": "Cumbre de Roca Negra parte alta mapa original Trono Espiral El Horno General Drakkisath sangre "
                             "estandarte Roca Negra grupo Sello de ascensión anillo umbral",
    "K6c_cumbre_horda": "Cumbre de Roca Negra inferior y superior mapas originales pendón de la Horda Omokk Voone Vermiothalak "
                        "documentos cuatro lugares al azar Eitrigg Thrall capital de la Horda Estadio de Roca Negra Rend Puño Negro",
    "K8_horda_mundo": "Orgrimmar Thrall Rexxar Desolace Sierra Espolón Feralas Myranda la Fada Tierras de la Peste del Oeste caldero "
                      "ojos de dragauro negro prueba de los cráneos cuatro dragones cráneos Amuleto de Subversión Dracónica Brasaliza "
                      "Marjal Revolcafango",
    "K9_craneos": "Brasaliza dragón negro Horda grunt grupo picas prueba de los cráneos cuatro misiones Arúspice Vuelo Azul Mazthoril "
                  "Cuna del Invierno Somnus Vuelo Verde Pantano de las Penas Chronalis Vuelo Bronce Nozdormu Cavernas del Tiempo "
                  "Tanaris Axtroz Vuelo Rojo Grim Batol Humedales El ascenso Amuleto Pirodraco General Drakkisath estandarte de "
                  "Drakkisath sangre Cumbre de Roca Negra Garganta de Fuego Estepas Ardientes Kargath Tierras Inhóspitas Orgrimmar "
                  "Desolace Peste del Oeste Marjal cuatro rincones ruta de la Alianza",
    "K10_guarida": "Guarida de Onyxia mapa de la mazmorra huevos crías guardas onyxianos nova de fuego sala aliento de llamas",
}
_TOMAS = _json.load(open(os.path.join(_D, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
_ORD = sorted(_TOMAS.items(), key=lambda kv: kv[1][0])


def _fundido(i):
    """(entra, sale) de la toma i: .4/.4 suelta; si se solapa con la anterior, entra en ≤ .5 s DENTRO del solape (encima) y la
    anterior no se funde (sale 0): K7a→K7b, K6c→K8, K8→K9, K2b→K3 (3-dic)."""
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 + .05:
        entra = round(min(.5, _ORD[i - 1][1][1] - t0), 2)
    elif i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0                                           # pegadas sin solape (K2b→K3): corte seco, sin hueco al fondo
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    elif _fin(i) != t1:
        sale = 0                                            # sale en seco ya con el clip nuevo en su sitio (ver _fin)
    return entra, sale


_B0 = [b["t0"] for b in _json.load(open(os.path.join(_D, "beats.json"), encoding="utf-8"))]


def _fin(i):
    """3-dic (revisar-master #4/#9): si la toma acaba a < .45 s de un cambio de beat, su fundido dejaba ver el clip viejo y
    enseguida el empuje (dos cambios de imagen en medio segundo). Entonces la toma dura hasta que el empuje termina
    (t0 del beat + .36) y sale en seco: debajo ya está el clip nuevo entero."""
    n, (t0, t1) = _ORD[i]
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        return t1
    cerca = [b for b in _B0 if abs(b - t1) < .45]
    return round(min(cerca, key=lambda b: abs(b - t1)) + .36, 3) if cerca else t1


# U13 (3-dic): VENTANAS de clip real dentro de las tomas. Cada toma se parte donde la voz cuenta un suceso o nombra a alguien:
# en [a, b] la toma se aparta (fundido .3 s) y se ve el clip real del beat de abajo (medios/scene-NNN.mp4, puestos y
# comprobados por _ventanas_clips.py → atlas/_dirigir/ventanas/ventanas_clips.json); después la toma sigue donde iba
# (desde = b − t0). Las 24 del plan (A y B): ninguna animación seguida pasa de ~21 s. V2c tapa el corte K2b → K3 (9:02,4).
_VJ = os.path.join(_D, "atlas", "_dirigir", "ventanas")
_PLAN = _json.load(open(os.path.join(_VJ, "ventanas.json"), encoding="utf-8"))["plan"]
_OK = {v["id"] for v in _json.load(open(os.path.join(_VJ, "ventanas_clips.json"), encoding="utf-8"))["ventanas"]
       if v.get("estado") == "ok"}
VENTANAS = sorted((v["a"], v["b"], v["id"]) for v in _PLAN if v["id"] in _OK or v.get("clip") == "VERIFICADO")
_FV = .3                                                    # fundido toma ↔ clip en cada ventana


def _piezas(i):
    """la toma i partida por las ventanas: [(p0, p1, entra, sale)] con desde = p0 − t0."""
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
_FRAG = [(F("o_fragmento_aullahelada"), "Aullahelada"), (F("o_fragmento_hiladora"), "Hiladora de pavor"),
         (F("o_fragmento_zarpanudo"), "Zarpanudo"), (F("o_fragmento_afligido"), "Pozo de lamento"),
         (F("o_fragmento_amethrax"), "Amethrax")]
GEMA = M.gema("CINCO FRAGMENTOS, UNA GEMA", _FRAG, (F("o_gema_corrupta"), "Gema corrupta"),
              (Fc("nelanna"), "Los Vigías", "Cuna del Invierno"))
_VIGIAS = (Fc("nelanna"), "Los Vigías")
_BROCHE = (F("o_broche_celadores"), "Broche de los Celadores", "La llave de la prisión")
REP_A = M.reputacion("REPUTACIÓN CON LOS VIGÍAS", _VIGIAS, premio=_BROCHE, sube=(F("o_estatuilla_buho"), "Estatuilla de búho"),
                     pasos=("barra", "premio", "sube"))
REP_B = M.reputacion("¿CUÁNTA REPUTACIÓN PIDE EL BROCHE?", _VIGIAS, premio=_BROCHE, lleno=.37, pregunta="¿HONORABLE?",
                     nota_meta="Una pieza de la misión pide Honorable", sello="SIN CONFIRMAR",
                     pasos=("barra", "premio", "meta", "sello"))
_FASES = [dict(hasta=65, nombre="FASE 1", sub="EN EL SUELO", ico="spell_fire_fire",
               habs=["Aliento de llamas: delante", "Barrido de cola: detrás"]),
          dict(hasta=40, nombre="FASE 2", sub="EN EL AIRE", ico="spell_fire_fireball02", aire=True,
               habs=["Bolas de fuego al de más amenaza", "Aliento profundo: cruza la sala"]),
          dict(hasta=0, nombre="FASE 3", sub="SUELO + RUGIDO", ico="ability_warrior_battleshout",
               habs=["Rugido: miedo a toda la banda", "Lava por las grietas"])]
FASE_1 = M.fases(Fc("onyxia"), "Onyxia", _FASES, 0, sello="NO SE PUEDE PROVOCAR")
FASE_2 = M.fases(Fc("onyxia"), "Onyxia", _FASES, 1, vida0=70, sello="YA NO FALLA")
FASE_3 = M.fases(Fc("onyxia"), "Onyxia", _FASES, 2, vida0=45)
SELLOS_A = M.sellos("ALIANZA · 16 MISIONES", 16, {0: (Fc("helendis"), "Estepas Ardientes"), 7: (Fc("windsor"), "Roca Negra"),
                                                 12: (Fc("lady_prestor"), "Ventormenta"), 14: (Fc("haleh"), "Cuna del Invierno"),
                                                 15: (F("o_amuleto_pirodraco"), "Cumbre")},
                    remate="2 MAZMORRAS")
SELLOS_H = M.sellos("HORDA · 15 MISIONES", 15, {0: (Fc("dientegore"), "Sangre y truenos")}, nueva=0, remate="NUEVA EN FOREVER")

CAMARA = {}
FUNDIDO = {}
FX = [
    # =========================================================== OVERGEAR: fondo de marca PRIMERO (debajo de reseñas, packshot y código)
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de="Si reservas dos horas", a=FIN_OG,
         entra=.3, nombre="og fondo marca"),
] + TOMAS + [
    # =========================================================== INTRO (0-52,5 s): MG desde el segundo 0
    pv(("World of Warcraft Forever abre", -.2), "logo_wow_forever", "World of Warcraft Forever", dur=4.2, x=.78, y=.36, tam=440),
    E.ficha_e("TRES BANDAS, UN MISMO DÍA", ["o_logro_profundo", "o_logro_salvaje", "vuelo_negro"],
              ("Una para diez jugadores", -.3), ("ni están en el reino de pruebas|fin", .2),
              ["Una para diez jugadores", "una para veinte", "y una para cuarenta"],
              etiquetas=["Para 10", "Para 20", "Para 40"], x=.5, y=.52),
    pv(("La tercera es la dragona", -.2), "onyxia", "Onyxia", dur=5.0, x=.75, y=.48, tam=620),
] + tarj(("cada uno de los cuarenta necesita", -.2), "o_amuleto_pirodraco", "Amuleto Pirodraco", "no se compra", dur=5.0, y=.60, tam=360, estilo="madera") + [
    pant("cavernas_tumulo_5", ("En una de las nuevas hay", -.2), ("Y en los archivos del juego", -.2), zoom=(1.0, 1.08),
         nombre="cavernas_tumulo_5 las Cavernas por dentro"),
    rot(("aparece un nombre que no", -.2), "Un nombre fuera de la lista de jefes", sello="?", dur=4.0),
    mapa("mundo_ruta", [(23.66, 18.07, "Cavernas del Túmulo y Cima Hyjal", "Monte Hyjal", "cavernas_tumulo_1"),
                        (26.18, 72.55, "Guarida de Onyxia", "Marjal Revolcafango", "onyxia")],
         ("Así que hoy te llevo", -.2), ("Vamos de la más pequeña", .3), ["en el mapa: dónde está", "cómo llegas"],   # 4-dic: +.3 tapa el paso a scene-006
         "LAS TRES BANDAS EN EL MAPA", "dónde está cada entrada"),
    rot(("Vamos de la más pequeña", -.1), "De 10 a 40 jugadores", sello="3", dur=3.4),
    pv(("una cadena de misiones que", -.2), "o_amuleto_pirodraco_apagado", "Medio grupo afuera", dur=3.6, x=.80, y=.42),
    # =========================================================== T_DONDE (52,5-107,5): K1 las tres puertas 62,2-104,9
    pv(("Primera banda: las Cavernas", -.2), "cavernas_tumulo_1", "Cavernas del Túmulo", dur=4.6, x=.75, y=.48, tam=620),
    rot(("Diez jugadores y ocho jefes", -.1), "10 jugadores · 8 jefes", sello="1", dur=3.6),
    # =========================================================== T_LORE (107,5-157,5): K2 prisión de Hyjal 107,9-122,9
    # #18 (revisión 3-dic): sin clip de WoW del Illidan preso → su cara más grande (360 px) arriba a la derecha
    pv(("estuvo encerrado Illidan Tempestira", -.2), "illidan", "Illidan Tempestira", dur=4.0, x=.84, y=.26, tam=340),
    pv(("Malfurion encerró a su propio", -.2), "malfurion", "Malfurion", dur=4.0, x=.84, y=.66, tam=320),
    rotA(("después de la Guerra de", -.1), "Hace 10 000 años", "la Guerra de los Ancestros", dur=3.6),
    tarjc(("Y lo dejó al cuidado", -.2), "maiev", "Maiev Cantosombrío", "y sus carceleras", dur=4.8),
    rot(("la banda está inspirada en", -.2), "Warcraft III: Hermanos de sangre", sello="III", dur=4.6),
    pant("cavernas_tumulo_2", ("Por eso el corazón de", -.2), ("Y los guardianes de esa", -.1), zoom=(1.0, 1.09), pan=(0, 0, .02, -.02),
         nombre="cavernas_tumulo_2 Prisión de Vord'anaar"),
    tarjc(("siguen ahí", -.2), "nelanna", "Los Vigías", "carceleros de los elfos de la noche", dur=6.2),   # 4-dic: legible ya en «Vigías»
    pv(("son carceleros de los elfos", -.1), "thera", "Thera, de los Vigías", dur=3.8, x=.17, y=.62, tam=340),
    pv(("De ellos depende la llave", -.2), "o_broche_celadores", "La llave", dur=4.0, x=.17, y=.62),
    # =========================================================== VOCES (157,5-215): papeleta al centro 178-214 (fx_voces)
    # =========================================================== T_JEFES (230-282,5)
    pv(("Los ocho jefes, con el", -.2), "logro_profundo", "Los 8 jefes", dur=16.6, x=.72, y=.50, tam=720),
    rot(("Esa estadística suele guardarse para", -.2), "¿La jefa final?", sello="?", dur=4.0),
    rot(("De sus peleas no se", -.2), "Nadie las ha visto por dentro", sello="!", dur=4.0),
    pv(("más cerca de la Guarida", -.3), "nefarian", "Guarida Alanegra", dur=4.2, x=.78, y=.44, tam=380),
    rot(("un poco más dura que", -.2), "Más dura que el Núcleo de Magma", sello="!", dur=4.4),
    # =========================================================== T_PUERTA (282,5-340): animaciones NUEVAS gema y reputación
    pant("cavernas_tumulo_3", ("Cerca de la entrada hay", -.2), ("Primero tienes que vencer a", -.3), zoom=(1.0, 1.10),
         nombre="cavernas_tumulo_3 la puerta que no se abre sola"),
    mg(GEMA, ("Primero tienes que vencer a", -.2), ("a su campamento en Cuna", -.3),
       ["Aullahelada, la Hiladora", "la Hiladora de pavor, Zarpanudo", "Zarpanudo, el Pozo de lamento#2", "el Pozo de lamento y Amethrax",
        "y Amethrax. Si los", "Los cinco fragmentos se juntan", "Y esa gema se lleva"],
       "gema fragmentos corruptos Aullahelada Hiladora de pavor Zarpanudo Pozo de lamento Amethrax gema corrupta Vigías", y=.48),
    mapa("cuna_invierno", [(52.8, 40.4, "Campamento de Los Vigías", "Nelanna y Thera", "nelanna")],
         ("a su campamento en Cuna", -.3), ("Con eso, y con suficiente", -.2), ["a su campamento en Cuna"],
         "CUNA DEL INVIERNO", "los Vigías"),
    mg(REP_A, ("Con eso, y con suficiente", -.1), ("dentro de las mismas Cavernas|fin", .3),
       [("Con eso, y con suficiente", 0), "se forja el Broche de", "una estatuilla de búho"],
       "reputación Vigías Broche de los Celadores estatuilla de búho", y=.46),
    # =========================================================== T_PUERTAB (355-420)
    mg(REP_B, ("Y cuánta reputación pide el", -.2), ("A cambio, los Vigías venden", -.3),
       [("Y cuánta reputación pide el", 0), ("Y cuánta reputación pide el", .3), "Una pieza de la misión", "pero eso no garantiza"],
       "reputación Honorable broche", y=.46),
    E.ficha_e("CUATRO LÍNEAS DE ANILLOS", ["o_sello_ferocidad", "o_sello_luminosidad", "o_sello_resolucion",   # los 4 sellos
                                          "o_sello_vigilancia"],                                            # reales (rol por stats)
              ("A cambio, los Vigías venden", -.2), ("O sea: lo más probable", -.2),
              ["para cuerpo a cuerpo y", "para lanzadores", "para sanadores y", "y para tanques"],
              etiquetas=["Melé", "Lanzadores", "Sanadores", "Tanques"], x=.58, y=.50),
] + tarj(("frente a esa puerta", -.3), "o_broche_celadores", "Broche de los Celadores", "sin él, no se abre", dur=5.4) + [
    rot(("Blizzard solo dice que lo", -.2), "Lo descubre cada grupo", sello="?", dur=4.0),
    rot(("Tómalo como rumor", -.2), "Rumor: guárdalo", sello="?", dur=3.6),
    # =========================================================== OVERGEAR (420-510 s)
    # 3-dic (revisar-master #3/#5): sin tramos de solo fondo de marca > ~1,5 s (eran 26 s en 12 huecos)
    # 4-dic (revisar-master #2): «antes de subir a la cima del Hyjal» ya no queda en fondo de marca vacío
    pv(("Y antes de subir a la cima", -.1), "cima_hyjal_1", "Cima Hyjal", dur=4.7, x=.24, y=.46, tam=480),
    pv(("cómo jugar tu clase dentro", -.2), os.path.join(_PEG_MAC, "ico_paladin.png"), "Tu clase, en banda", dur=7.0, x=.80, y=.44, tam=320),
    rot(("algo que ningún mapa te", -.2), "Cómo jugar tu clase en una banda", sello="!", dur=4.4),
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
    rot(("En un video de bandas", -.2), "Tu primera noche en una banda", sello="×2", dur=4.4),
    pant("og_coaching_wins", ("tu primera noche en una", .4), ("ahorras un cinco por ciento", -.3), zoom=(1.0, 1.08), pan=(-.6, 0, -.25, .1),
         ruta=OG + "coaching_pagina_25nov_completa.jpg", nombre="og coaching (página completa)"),
    # =========================================================== H_DONDE (525-580): K2b 533,5-542,4 · K3 542,4-569,7
    pv(("Segunda banda: la Cima", -.2), "cima_hyjal_1", "Cima Hyjal", dur=5.4, x=.75, y=.48, tam=620),
    rot(("Veinte jugadores, y trece jefes", -.1), "20 jugadores · 13 jefes", sello="2", dur=3.4),
    rotA(("en la cumbre del Monte", -.1), "Cumbre del Monte Hyjal", dur=1.7),
    rotA(("junto a Nordrassil", -.1), "Nordrassil", "el Árbol del Mundo", dur=3.0),
    tarjc(582.60, "illidan", "Illidan Tempestira", "10 000 años encerrado ahí abajo", dur=3.3, x=.80, y=.40,
          tam=380),
    # 3-dic (promesa #17): la voz nombra a los dos maestros de vuelo sobre K3; sus nombres en rótulo Atlas (sin re-render de K3)
    rotA(("Bluebell, al sur de la", -.1), "Bluebell y Fayran Elthas", "maestros de vuelo del Monte Hyjal", dur=4.2),
    pt(("mucho más salvaje que la", -.2), "cima_hyjal_2", "Más salvaje que en Cataclysm", dur=2.9, x=.84, y=.26, tam=300),
    pant("cima_hyjal_1", ("Dentro, el camino no es", -.2), ("Y esa cumbre tiene historia", -.3), zoom=(1.12, 1.0), pan=(.02, 0, -.02, 0),
         nombre="cima_hyjal_1 superficie de la montaña"),
    rot(("y también por debajo, por", -.2), "Por la superficie y por túneles", dur=3.6),
    # =========================================================== H_LORE (580-617,5)
] + filav(("elfos de la noche, humanos", -.2), [("malfurion", "Elfos de la noche", None),
                                               ("escudo_alianza", "Humanos", ("humanos y orcos", -.1)),
                                               ("thrall", "Orcos", ("y orcos, juntos contra", -.1))], y=.62, tam=260, dur=3.8,
          xs=(.12, .27, .42)) + [
    rot(("Ahí se libró la Batalla", -.1), "Warcraft III: la Batalla del Monte Hyjal", dur=4.0),
    tarjc(("Archimonde cayó a los pies", -.2), "archimonde", "Archimonde", "cayó en la cumbre del Hyjal", dur=5.0),
    rot(("Y Nordrassil se sacrificó", -.1), "Nordrassil se sacrificó", sello="!", dur=3.8),
    rot(("Y ojo: esta no es", -.2), "No es la banda de Burning Crusade", sello="✕", dur=4.4),
    E.peg_e(("Archimonde ya está muerto", -.2), Fc("archimonde"), "Ya está muerto", dur=3.6, x=.80, y=.44, tam=340),
    # =========================================================== H_JEFES (630-677,5)
    pv(("Los trece jefes. Bandalar", -.2), "logro_salvaje", "Los 13 jefes", dur=18.3, x=.72, y=.58, tam=560),
    E.peg_e(("Y cierran Gharalis el Abisal", -.2), "logro_salvaje", "Cierran la lista", dur=6.6, x=.72, y=.58, tam=560),
    rot(("los archivos del juego ya", -.2), "Pistas sin confirmar", sello="?", dur=4.4),
    tar(("Sylvestris Cantocaso tendría la vida", -.2), "Sylvestris Cantocaso", "spell_shadow_lifedrain02",
        ["Vida compartida con otro ser", dict(t="Lo que le quitas a uno, se lo quitas a los dos", c=V), dict(t="Sin confirmar", c=RJ)],
        dur=7.6),
    tar(("Y Kathris la Atormentada tiene", -.2), "Kathris la Atormentada", "ability_mount_ridinghorse",
        ["Tiene hechizos de montura", "¿Monta algo, o algo la lleva?", dict(t="Sin confirmar", c=RJ)], dur=6.0),
    # =========================================================== BURLA1 (677,5-700)
    com(("alguien resumió este canal como", -.3), "Ugwbsv9gTlH63G9fUJ54AaABAg", dur=7.6),
    rot(("Me parece un intercambio justo", -.2), "13 jefes por 2 palabras", sello="!", dur=4.0),
    # =========================================================== H_REY (700-760)
    rot(("De todos, el que más", -.2), "El Rey Salvaje", sello="!", dur=4.2),
    pv(("la misma inmortalidad que se", -.2), "cima_hyjal_1", "Se perdió en esta cumbre", dur=4.0, x=.78, y=.42, tam=420),
    tar(("de toda la banda, el", -.2), "Estadística: Cima Hyjal", "inv_misc_bone_humanskull_01",
        ["Muertes del Rey Salvaje", "Igual que Sonya Santoscuro abajo", dict(t="¿Jefe final? Sin confirmar", c=RJ)], dur=7.0),
] + tarj(("Hay hasta un objeto de", -.2), "o_amuleto_rey_salvaje", "Amuleto del Rey Salvaje", "oso, ciervo y águila", dur=8.0) + [
    rot(("encuentros, conjuntos nuevos, y una", -.3), "Encuentros, conjuntos y un legendario", sello="!", dur=4.4),
    # =========================================================== H_REYB (772,5-797,5)
    pv(("Ese legendario ya tiene nombre", 1.4), "taldramir_oficial", "Taldramir · imagen oficial", dur=7.2, x=.29, y=.50, tam=600),
    tar(("Ese legendario ya tiene nombre", -.2), "Taldramir, el Bosque Susurrante", "taldramir_cabeza",
        ["Bastón a dos manos", dict(t="Misión: primavera de 2027", c=RJ), "De qué jefe sale: nadie lo sabe"], calidad="naranja",
        dur=11.0),
    rot(("el nueve de diciembre no", -.2), "El 9 de diciembre NO sale", sello="✕", dur=4.0),
    # =========================================================== O_GUARIDA (797,5-855): K4 Marjal 805,8-823,1
    _placa(tarjc(("Y la tercera es la", -.2), "onyxia", "Guarida de Onyxia", "40 jugadores", dur=6.6, y=.34), 500),   # 4-dic: .42 se pegaba a una placa de hermandad
    rotA(("en el Marjal Revolcafango", -.4), "Marjal Revolcafango", "Kalimdor", dur=3.0),
    pt(("al sur de Theramore", -.2), "escudo_alianza", "Theramore, de la Alianza", dur=3.2),
    pt(("es la hermana menor de", -.2), "nefarian", "Nefarian, su hermano", dur=3.6),
    pt(("Una dragona del Vuelo Negro", -.2), "vuelo_negro", "Vuelo Negro", dur=3.4, y=.72),       # y .72: no tapa la flecha que sale
] + tarj(("necesita el Amuleto Pirodraco en", -.2), "o_amuleto_pirodraco", "Amuleto Pirodraco", "en tus bolsas basta", dur=6.4) + [
    rot(("Y de paso da quince", -.2), "+15 de resistencia al fuego", sello="15", dur=4.4),
] + filav(("distinta para la Alianza y", -.2), [("escudo_alianza", "Alianza", None), ("escudo_horda", "Horda", ("y para la Horda", -.1))],
          y=.60, tam=280, dur=3.6, xs=(.14, .32)) + [
    # =========================================================== O_PRESTOR (855-885)
    tarjc(("Lady Katrana Prestor, que tiene", -.3), "lady_prestor", "Lady Katrana Prestor", "consejera de Ventormenta", dur=6.4),
    pv(("tiene al regente Bolvar convencido", -.2), "bolvar", "El regente Bolvar", dur=4.0, x=.17, y=.62, tam=340),
    pv(("es Onyxia disfrazada", -.2), "onyxia", "Onyxia disfrazada", dur=4.6, x=.75, y=.58, tam=520),
    pv(("La hija de Alamuerte", -.2), "alamuerte_arte", "Alamuerte, su padre", dur=3.8, x=.17, y=.62, tam=340),
    rot(("Y toda la cadena de", -.2), "La cadena: quitarle el disfraz", sello="!", dur=4.2),
    # =========================================================== O_ALIANZA1 (885-967,5): K5 Alianza este 885,4-966,7 (relevo_6 919-924)
    pt(("con Helendis Rivacuerno y su", -.2), "helendis", "Helendis Rivacuerno", dur=3.8),
    pt(("entre el Magistrado Solomon, en", -.2), "solomon", "Magistrado Solomon", dur=6.9),
    pt(("y Bolvar, en Ventormenta", -.2), "bolvar", "Bolvar", dur=3.4, y=.50),
    pt(("Exacto: Lady Prestor", -.2), "lady_prestor", "Lady Prestor", dur=3.6),
    pt(("el Mariscal Maxwell te manda", -.2), "maxwell", "Mariscal Maxwell", dur=3.2),
    pt(("con John Andrajoso, que vive", -.2), "john_andrajoso", "John Andrajoso", dur=3.6, y=.66),
    # =========================================================== O_ALIANZA2 (967,5-1045): K6a 967,9-984,5 · K6a2 987,7-997,5 · K7a 1030,2-1040,3 · K7b 1039,7-1044,3
    pt(("El mariscal Windsor", -.2), "windsor", "Mariscal Windsor", dur=3.8),
    pv(("el Señor Gólem Argelmach", -.2), "argelmach", "Señor Gólem Argelmach", dur=2.05, x=.84, y=.40, tam=360),
    pv(("el general Forjainquina", -.2), "forjainquina", "General Forjainquina", dur=2.2, x=.84, y=.40, tam=360),
    tarjc(1042.50, "windsor", "Mariscal Windsor", "La fuga de la prisión", dur=4.1),
    mapa("ventormenta", [(70.4, 85.6, "Escudero Rowe", "las puertas de la ciudad", "rowe"),
                         (77.6, 18.6, "Castillo de Ventormenta", "La gran farsa", "bolvar")],
         ("En Tienes una cita en", -.2), ("Y en La gran farsa", -.1),
         [("En Tienes una cita en", .8), ("las puertas de la ciudad", .2)], "VENTORMENTA", "de la puerta al castillo"),   # 4-dic: Rowe legible en «Rowe»
    pv(("se revela como Onyxia delante", -.2), "onyxia", "Lady Prestor era Onyxia", dur=4.6, x=.75, y=.48, tam=600),
    rot(("Spoiler de veinte años", -.1), "A Windsor no le va muy bien", sello="✕", dur=3.6),
    rot(("Un detalle que ahorra dolores", -.2), "Basta con tocar a los enemigos", sello="!", dur=4.6),
    pt(("Haleh, en Cuna del Invierno", -.2), "haleh", "Haleh", dur=3.8),
    pt(("El Ojo del Dragón", -.2), "o_fragmento_ojo_dragon", "El Ojo del Dragón", dur=3.4, y=.50),
    # =========================================================== O_ALIANZA2B (1060-1085): K6b 1060,4-1076,5 · sellos NUEVO
    pt(("el Amuleto Pirodraco: necesitas", -.2), "o_amuleto_pirodraco", "La última misión", dur=2.0),
    pt(("la sangre del General Drakkisath", -.2), "drakkisath", "General Drakkisath", dur=4.0),
    pt(("el Sello de ascensión", -.2), "o_sello_ascension", "Sello de ascensión", dur=3.8, y=.50),
    mg(SELLOS_A, ("Dieciséis misiones, de las", .1), ("Rubén nos escribió que", -.3),
       [("Dieciséis misiones, de las", .1), ("Dieciséis misiones, de las", .6), "de las Estepas Ardientes a", "con dos mazmorras de"],
       "sellos 16 misiones Alianza Estepas Ardientes Cuna del Invierno", y=.50),
    # =========================================================== GRACIAS1 (1085-1112,5)
    com(("Rubén nos escribió que", -.3), "UgzvAkAcoZuhZnMZD194AaABAg", dur=7.0),
    pv(("el General Nazgrim la llamaría", -.2), "nazgrim", "General Nazgrim", dur=4.0, x=.80, y=.62, tam=340),
    pv(("más honor que Lady Prestor", -.2), "lady_prestor", "Menos honor que Rubén", dur=3.6, x=.80, y=.50, tam=300),
    com(("Y Héctor ya compró la", -.3), "UgxEvKjJ4fRKU8FzB_t4AaABAg", dur=7.6),
    # =========================================================== O_HORDA (1112,5-1180): sellos NUEVO · K6c 1130,8-1159,7 · K8 1159,4-
    mg(SELLOS_H, ("Y aquí World of Warcraft", -.6), ("Te la da el Señor", -.2),
       [("Y aquí World of Warcraft", -.6), ("Y aquí World of Warcraft", .1), "una misión nueva al", "Sangre y truenos"],
       "sellos 15 misiones Horda Sangre y truenos", y=.50),
    mapa("inhospitas", [(5.8, 47.6, "Kargath: Dientegore", "Sangre y truenos", "dientegore")],
         ("Te la da el Señor", -.2), ("Luego, La orden del Señor", -.5), ["el Señor de la guerra Dientegore"],
         "TIERRAS INHÓSPITAS", "Kargath"),
    pt(("caer Omokk, Voone y", -.2), "omokk", "Omokk", dur=2.95, x=.57, y=.22),
    pt(("Voone y Vermiothalak", -.2), "voone", "Voone", dur=2.55, x=.72, y=.22),
    pt(("y Vermiothalak", -.1), "vermiothalak", "Vermiothalak", dur=1.7, x=.87, y=.22),
    pt(("La sabiduría de Eitrigg", -.2), "eitrigg", "Eitrigg", dur=2.7),   # 3-dic: Thrall entraba 1,1 s antes de que saliera
    pt(("a ver a Thrall, en", 0), "thrall", "Thrall", dur=3.4, y=.46),
    # #18: el clip de Rend (O9Gkb73SCuE) se descartó (oscuro, en alemán) → su cara grande mientras la flecha cae en su cráneo
    pv(("Jefe de Guerra Rend Puño", -.2), "rend", "Rend Puño Negro", dur=3.6, x=.84, y=.36, tam=380),
    pt(("buscar a Rexxar, que camina", -.2), "rexxar", "Rexxar", dur=4.0),
    pt(("a Myranda la Fada, en", -.2), "myranda", "Myranda la Fada", dur=3.8),
    pt(("veinte ojos de dragauro negro", -.2), "o_ojo_dragauro", "Ojo de dragauro negro", dur=2.5, y=.46),
    # =========================================================== O_HORDAB (1195-1275): K8 hasta 1208,5 · K9 cráneos 1208,2-1273,3
    pt(("el Amuleto de Subversión Dracónica", -.2), "o_amuleto_subversion", "Amuleto de Subversión Dracónica", dur=4.0),
    pt(("a ver a Brasaliza, un", -.2), "brasaliza", "Brasaliza", dur=3.8, y=.46),
    pt(("Arúspice, del Vuelo Azul", -.2), "o_craneo_aruspice", "Cráneo de Arúspice", dur=4.4),
    pt(("Somnus, del Vuelo Verde", -.2), "o_craneo_somnus", "Cráneo de Somnus", dur=4.4, y=.46),
    pt(("Chronalis, del Vuelo Bronce", -.2), "o_craneo_chronalis", "Cráneo de Chronalis", dur=4.4),
    pt(("Y Axtroz, del Vuelo Rojo", -.2), "o_craneo_axtroz", "Cráneo de Axtroz", dur=4.4, y=.46),
    pt(("La sangre de dragón Negro", -.2), "o_sangre_campeon", "Sangre de dragón negro campeón", dur=4.0),
    pt(("mismo Drakkisath, al fondo", -.2), "drakkisath", "General Drakkisath", dur=3.4, y=.46),
    pt(("el amuleto apagado se enciende", -.3), "o_amuleto_pirodraco", "Amuleto Pirodraco", dur=2.75, y=.46),
    # =========================================================== BURLA2 (1275-1317,5)
    com(("Cristian nos preguntó si es", -.3), "UgwAETJSs8gCyV3omTJ4AaABAg", dur=5.0),
] + filav(("Myranda la Fada, Brasaliza y", -.2), [("myranda", "Myranda la Fada", None),
                                               ("brasaliza", "Brasaliza", ("Brasaliza y Vermiothalak", -.1)),
                                               ("vermiothalak", "Vermiothalak", ("y Vermiothalak en la misma", -.1))],
          y=.24, tam=250, dur=4.0, xs=(.40, .56, .72)) + [
    com(("Y Vill, desde Suiza", -.3), "UgwnQogoIgEDlI8gJDl4AaABAg", dur=8.0),
    com(("Jordi dice que las respuestas", -.3), "Ugz3bUg5MzpaJ3yf9AB4AaABAg", dur=6.4),
    # =========================================================== O_FASES (1330-1450): K10 1330,4-1348,1 · fases NUEVO ×3
    # 2-dic: el aliento se VE primero en la toma 3D de la guarida (hasta «y su barrido»); la ficha entra después
    mg(chico(FASE_1, .6), ("y su barrido de cola", -.7), ("Ojo con la cola: un", -.2),
       [("y su barrido de cola", -.6), ("y su barrido de cola", -.4), "y su barrido de cola", "Y no se le puede"],
       "fases Onyxia fase 1 aliento de llamas barrido de cola", y=.19),
    rot(("Ojo con la cola: un", -.1), "La cola te manda a la cueva de las crías", sello="!", dur=4.6),
    mg(chico(FASE_2, .6), ("En la segunda, del sesenta", -.2), ("Es el único cambio que", -.2),
       [("En la segunda, del sesenta", 0), "y lanza bolas de fuego", "Y la más temida: el", "Es el único cambio que"],
       "fases Onyxia fase 2 en el aire bolas de fuego aliento profundo", y=.19),
    rot(("lo arreglaron para que Onyxia", -.2), "El aliento profundo ya no falla", sello="!", dur=4.6),
    rot(("Y de las cuevas de", -.2), "Las crías: una oleada grande y más", sello="!", dur=4.6),
    mg(chico(FASE_3, .6), ("En la tercera, del cuarenta", -.2), ("Por eso, para Onyxia, la", -.2),
       [("En la tercera, del cuarenta", 0), "y se suma el rugido", "el suelo de la cueva escupe"],
       "fases Onyxia fase 3 rugido lava", y=.19),
] + tarj(("Por eso, para Onyxia, la", -.1), "o_pocion_fuego_superior", "Protección contra el fuego", "cada punto ayuda", dur=6.4) + [
    # =========================================================== PREP (1465-1522,5)
    E.ficha_e("CUATRO COSAS", ["o_pocion_sanacion_sublime", "spell_holy_wordfortitude", "inv_misc_pocketwatch_01", "inv_misc_bag_10"],
              ("Y ahora, cómo llegar preparado", -.2), ("Primera, los consumibles", 1.8),
              [("Y ahora, cómo llegar preparado", .2), ("Y ahora, cómo llegar preparado", .8), ("Y ahora, cómo llegar preparado", 1.4),
               "Cuatro cosas"],
              etiquetas=["Consumibles", "Aguante", "Reinicio", "Botín"], x=.5, y=.50),
] + filav(("la comida, las vendas y", -.2), [("o_queso_alterac", "Comida", None),
                                            ("o_venda_runica", "Vendas", ("las vendas y las pociones", -.1)),
                                            ("o_pocion_sanacion_sublime", "Pociones", ("y las pociones curan", -.1))],
          y=.62, tam=250, dur=3.0, xs=(.11, .27, .43)) \
  + tarj(("Y las bebidas devuelven un", -.2), "o_rocio_gloria", "Bebidas", "+25 % de maná", dur=6.0, estilo="oro") + [
    rot(("Llénala antes del nueve", -.1), "Llena la bolsa antes del 9", sello="1", dur=4.0),
    tar(("Segunda, el aguante", -.2), "Aguante", "spell_holy_wordfortitude",
        ["Cada punto por encima de 20:", dict(t="15 de vida (antes 10)", c=V), "Noticia enorme para los tanques"], dur=8.0),
    rot(("Así que el equipo previo", -.2), "El equipo previo va a costar más", sello="!", dur=4.4),
    # =========================================================== GRACIAS2 (1522,5-1555)
    com(("Lily empezó en World of", -.3), "UgwKSJBlZ8yukqysGYZ4AaABAg", dur=9.6),
    pv(("el Amuleto Pirodraco no se", -.2), "o_amuleto_pirodraco", "No se salta", dur=3.6, x=.80, y=.46),
    com(("Y desde Brasil, Zona Interditada", -.3), "Ugzztxz77TgBmCEPzuZ4AaABAg", dur=6.0, x=.30, y=.28, tam=700),
    com(("y Jornada Casual nos escribieron", -.2), "UgyuuXtHHDTRsmXVz0V4AaABAg", dur=6.0, x=.70, y=.66, tam=700),
    # =========================================================== PREP2 (1555-1585)
    tar(("Tercera, el reinicio", -.2), "Reinicio semanal", "inv_misc_pocketwatch_01",
        ["Una oportunidad por semana", "en cada banda, con el mismo personaje"], dur=7.0),
    rot(("Lo que sí se sabe", -.2), "Abren a la vez en todo el mundo", sello="?", dur=4.0),
    mg(M.calendario("DICIEMBRE · LA APERTURA", 6, 0, 6, [(4, 4, "ASIA: 10 DE DICIEMBRE", M.ORO_T),
                                                          (3, 3, "AMÉRICA: TARDE O NOCHE DEL 9", M.ROJO)]),
       ("En Asia, Blizzard ya anuncia", -.2), ("Y el último punto es", -.4),
       ["En Asia, Blizzard ya anuncia", "lo más probable es que#2"], "calendario apertura Asia América nueve de diciembre", y=.46),
    # =========================================================== PREP2B (1600-1650)
    tar(("Blizzard decidió que las estadísticas", -.2), "Objeto nuevo", "inv_misc_questionmark",
        ["Estadísticas ocultas", dict(t="Se ven cuando alguien lo encuentra", c=V), dict(t="Nadie te puede decir qué sueltan", c=RJ)],
        calidad="morado", dur=9.0),
    rot(("Cada jefe tiene una probabilidad", -.2), "La comunidad descubre lo mejor", sello="4", dur=4.4),
] + filav(("Y los tamaños son fijos", -.2), [("cavernas_tumulo_1", "10", ("diez, veinte y cuarenta", -.1)),
                                          ("cima_hyjal_1", "20", ("veinte y cuarenta", -.1)),
                                          ("guarida_onyxia_carga", "40", ("y cuarenta. Si son", -.1))],
          y=.62, tam=260, dur=4.0, xs=(.13, .33, .53)) + [
    rot(("Y hay una sola dificultad", -.2), "Una sola dificultad", sello="!", dur=3.6),
    rot(("Sus creadores dicen que apuntan", -.2), "Nivel Naxxramas", sello="!", dur=4.6),
    # =========================================================== CIERRE (1650-1732,5): papeleta al centro 1686-1710 (fx_voces)
] + filav(("esas son las tres bandas", -.2), [("cavernas_tumulo_1", "Cavernas del Túmulo", ("las Cavernas del Túmulo, la", -.1)),
                                           ("cima_hyjal_1", "Cima Hyjal", ("la Cima Hyjal y la", -.1)),
                                           ("guarida_onyxia_carga", "Guarida de Onyxia", ("y la Guarida de Onyxia", -.1))],
          y=.76, tam=250, dur=3.4, xs=(.13, .31, .49)) + [
    com(("Lord Solux, desde Cali, pidió", -.3), "Ugzhgj8jV-2Qu8Q93g54AaABAg", dur=10.2),
    rot(("Gracias por aguantar, Lord Solux", -.2), "Justo lo que pide la fase 2", sello="!", dur=4.0),
    rot(("Todos los comentarios se leen", -.2), "¿Quién es Umbrinoth?", sello="?", dur=6.4),
    pv(("todavía cree que Onyxia se", -.2), "o_amuleto_pirodraco_apagado", "Sin amuleto, no entras", dur=3.8, x=.80, y=.44),
    rot(("Nos vemos en la próxima", 0), "Nos vemos en Azeroth", sello="!", dur=3.6),
]

import fx_voces  # noqa: E402  (placas de relevo + papeletas de la votación)
FX += fx_voces.fx()
# lo que la voz manda VER: «avisa con un temblor de pantalla» (revisión antes del render, 3-dic)
FX += [dict(tipo="temblor", en=("El rugido asusta a toda", .1), amp=16, dur=.7),
       dict(tipo="temblor", en=("un temblor de pantalla", -.05), amp=26, dur=1.1)]
FX = [d for x in FX for d in (x if isinstance(x, list) else [x])]
_TAR = [d for d in FX if "tarjeta" in d and "tipo" not in d]      # las fichas de interfaz (tar) van a APOYOS
FX = [d for d in FX if not ("tarjeta" in d and "tipo" not in d)]

ROTULOS = [   # solo énfasis (nada de subtítulos); paleta amarillo/rojo/blanco; arriba (y .16) salvo que se diga
    dict(texto="9 DE DICIEMBRE", en=("El nueve de diciembre", .1), dur=3.0, tam=140, color="amarillo", y=.16),
    dict(texto="NADIE LAS HA JUGADO", en="y nadie las ha jugado", dur=2.8, tam=110, color="rojo", y=.16),
    dict(texto="NO SE COMPRA", en="un amuleto que no se compra", dur=2.6, tam=120, color="rojo", y=.16),
    dict(texto="PRISIÓN DE VORD'ANAAR", en="la Prisión de Vord'anaar", dur=3.0, tam=100, color="amarillo", y=.16),
    dict(texto="ASÍ SUENA HOY", en="ahora esa voz lee el", dur=2.9, tam=120, color="rojo", y=.16),
    dict(texto="PISTA, NO HECHO", en="así que tómalo como pista", dur=2.6, tam=110, color="amarillo", y=.16),
    dict(texto="SORPRESA", en="se va a llevar una sorpresa", dur=2.4, tam=150, color="rojo", y=.16),
    dict(texto="NO SE ABRE SOLA", en="Y no se abre sola", dur=2.6, tam=120, color="rojo", y=.16),
    dict(texto="LA REPUTACIÓN NO SE SALTA", en="La reputación no se salta", dur=2.8, tam=90, color="amarillo", y=.16),
    dict(texto="UMBRINOTH", en="Umbrinoth. Un demonio", dur=3.4, tam=150, color="rojo", y=.16),
    dict(texto="LAS GUÍAS NO SIEMPRE VAN AL DÍA", en="Porque las guías no siempre", dur=3.0, tam=80, color="rojo", y=.16),
    dict(texto="9 DE DICIEMBRE", en="Y para las bandas del nueve", dur=3.0, tam=130, color="amarillo", y=.16),
    dict(texto="INMORTALIDAD", en="perdieron su inmortalidad", dur=2.6, tam=150, color="amarillo", y=.16),
    dict(texto="13 JEFES", en="Los trece jefes. Bandalar", dur=2.4, tam=150, color="amarillo", y=.16),
    dict(texto="IA SLOP", en="ia slop", dur=2.2, tam=160, color="rojo", y=.16),
    dict(texto="UN COSTO DEVASTADOR", en="tendrá un costo devastador", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="CIERAGUILOSO", en="Un cieraguiloso", dur=2.6, tam=130, color="amarillo", y=.16),
    dict(texto="PRIMAVERA 2027", en="primavera de dos mil veintisiete", dur=2.8, tam=130, color="rojo", y=.16),
    dict(texto="LO ESTÁ ADIVINANDO", en="lo está adivinando", dur=2.4, tam=120, color="amarillo", y=.16),
    dict(texto="EN TUS BOLSAS", en="en sus bolsas", dur=2.4, tam=130, color="amarillo", y=.16),
    dict(texto="ONYXIA DISFRAZADA", en="es Onyxia disfrazada", dur=2.6, tam=120, color="rojo", y=.16),
    dict(texto="SPOILER DE 20 AÑOS", en="Spoiler de veinte años", dur=2.6, tam=110, color="amarillo", y=.16),
    dict(texto="ONYXIA TAMBIÉN COBRA", en="Onyxia también cobra", dur=2.6, tam=110, color="amarillo", y=.16),
    dict(texto="Y LO LOGRAMOS", en="Y lo logramos", dur=2.4, tam=130, color="amarillo", y=.16),
    dict(texto="VICTORIA", en="la cuenta como victoria", dur=2.4, tam=160, color="amarillo", y=.16),
    dict(texto="NI DELANTE NI DETRÁS", en="ni delante ni detrás", dur=2.4, tam=110, color="rojo", y=.78),
    dict(texto="BANDA ENTERA MUERTA", en="la banda entera muerta", dur=1.9, tam=110, color="amarillo", y=.16),   # 4-dic: no pisa las fases
    dict(texto="EL QUE ESTÉ EN EL CAMINO, MUERE", en="El que esté en el camino", dur=2.6, tam=80, color="amarillo", y=.78),
    dict(texto="MUCHAS CRÍAS, ENCÁRGUENSE", en="muchas crías, encárguense", dur=3.0, tam=100, color="rojo", y=.16),
    dict(texto="+25 %", en="curan un veinticinco por ciento", dur=2.6, tam=160, color="amarillo", y=.16),
    dict(texto="+20 % EXTERIORES", en="pegan un veinte por ciento", dur=2.6, tam=120, color="rojo", y=.16),
    dict(texto="+10 % MAZMORRAS 50+", en="un diez por ciento más", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="OBRIGADO", en="Obrigado a los dos", dur=2.4, tam=150, color="amarillo", y=.16),
    dict(texto="SE LO ESTÁ INVENTANDO", en="se lo está inventando", dur=2.4, tam=110, color="rojo", y=.16),
    dict(texto="NO EN 45 SEGUNDOS", en="en cuarenta y cinco segundos", dur=2.4, tam=110, color="amarillo", y=.16),
    dict(texto="TODOS SE LEEN", en="Todos los comentarios se leen", dur=2.6, tam=130, color="amarillo", y=.16),
    dict(texto="SUSCRÍBETE", en="suscríbete y compártelo con tu", dur=3.0, tam=150, color="amarillo", y=.16),
]
# R17 (si la voz nombra un sonido, se oye): ElevenLabs (SFX_ELEVEN), cortos y bajos, solo lo que la voz describe de la pelea.
# 3-dic: los 4 ony_*.mp3 de sfx/ ya NO son de ElevenLabs: rugido y crías = sonidos ORIGINALES de WoW Classic (nucleo/datos/sfx_juego/wow/onyxia/_fuentes.json); aliento y lava = candidatos revisados. Los prompts quedan solo de respaldo (sfx_eleven no pisa lo que existe).
SFX = {
    "ony_huevos": ("Dragon eggs cracking open in a dark cave, wet shell cracks, small hatchling screeches", 3),
    "ony_aliento": ("Massive dragon fire breath sweeping across a hall, roaring flame whoosh", 3),
    "ony_rugido": ("Huge dragon bellowing roar in a cavern, deep rumble and screen-shaking low end", 3),
    "ony_lava": ("Lava erupting from cracks in a rocky cave floor, bubbling hiss and fiery bursts", 3),
}
PISTAS = [
    # §R17 (lo que la voz describe se OYE): la base de Microsoft retirada lee la misma frase con fonética francesa
    # (edge-tts fr-FR-RemyMultilingualNeural, 3-dic; Whisper: fr 0,81). voz/final/voces_1.wav calla desde «ahora».
    dict(sfx="voz_francesa", en=("ahora esa voz lee", -.02), vol=1.0, voz=True),
    dict(sfx="ony_huevos", en="hay huevos que se abren", vol=.45),
    dict(sfx="ony_aliento", en=("Lo anuncia, y cruza la", 1.31), vol=.5),
    # 3-dic (revisar-master #1/#8): rugido y lava en su pausa (o_fasesb "pausas"), a nivel de voz y con la música agachada
    dict(sfx="ony_rugido", en=("y se suma el rugido|fin", .15), vol=1.0, voz=True),
    dict(sfx="ony_lava", en=("escupe lava por las grietas|fin", .1), a=("Por eso, para", -.05), sale=.35, vol=.85, voz=True),   # 4-dic: sin cola bajo «Por eso»
]

APOYOS = [
    tar("Una rama de talentos escrita", "Rama de talentos de una guía", "inv_misc_book_09",
        ["Escrita antes del último ajuste", dict(t="Puede estar desfasada", c=RJ), dict(t="El coach mira la versión de hoy", c=V)], dur=5.6),
    tar(("en los archivos del juego hay", -.2), "Umbrinoth", "o_colmillo_izq_umbrinoth",
        ["Aparece en los archivos del juego", dict(t="No está en la lista de los ocho", c=RJ), "Un demonio: colmillos de Sombrallama",
         dict(t="Rumor sin confirmar", c=RJ)], calidad="morado", dur=10.0),
    tar(("De las Cavernas, el juego", -.2), "Estadística: Cavernas del Túmulo", "inv_misc_bone_humanskull_01",
        ["Muertes de Sonya Santoscuro", dict(t="La única jefa con contador", c=V)], dur=6.0),
    # el hechizo DATAMINEADO de verdad (Wowhead Forever 1309321, «Colmillo izquierdo de Umbrinoth»): la prueba del rumor
    dict(en=("con dos colmillos que hacen", -.1), wowhead="forever/spell/1309321", dur=4.6, x=.30, y=.44, size=.28),
    # 4-dic (revisar-master #2): «resistencia al fuego» y «equipo previo» de Overgear se VEN (Wowhead Forever es-MX, comprobados)
    dict(en=("resistencia al fuego para la", -.2), wowhead="forever/16980", dur=3.2, x=.30, y=.44, size=.28),   # Manto Bengala del Núcleo +24 RF
    dict(en=("qué equipo previo a la", -.2), wowhead="forever/12640", dur=4.0, x=.70, y=.44, size=.28),   # Yelmo corazón de león
] + _TAR + _TIPS
