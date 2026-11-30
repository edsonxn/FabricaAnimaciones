# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «30 AJUSTES y MACROS que DEBES poner en WoW Forever» (SECUENCIA YT, Crónicas de Warcraft; 30-nov-2026).
Modelo: videos/wow_oro_30_50/efectos.py (helpers, kit de 4 estilos, tooltips de Wowhead, tarjetas de comentarios y bloque Overgear).
- FICHA de cada puesto (p30…p01) en su pausa "post" de 6,5 s con `nucleo/mg_macros.py` (X.ficha lee `_fichas.json` y elige editor
  de macros / menú de opciones / teclado / rueda; impares madera, pares original). Ventana = fin de la voz del puesto + 0,25 s
  hasta +6,4 s (de timeline.json: se mueve sola si cambia la voz).
- Las mismas animaciones salen DURANTE la explicación cuando la voz recorre el menú o la macro (`aj()`: ancho 1240, en el estilo
  CONTRARIO al de su ficha, con marcas en las palabras de la voz), y el p24 lleva además `barras_accion` y `teclado` con marcas.
- MG del kit para lo demás: consola, chat (comando de cámara, chat vacío), capas (chat por capa), tiempos (secuencia del mago,
  canalización), grupos, enlaces, calendario (9-dic), mg_oro (tope de pociones, etiquetas), E.ficha_e/tarjeta/rótulo del kit
  de 4 estilos en rotación; muro y pila de pegatinas.
- Pegatinas: o_* (hechizos/objetos con TOOLTIP REAL de Wowhead al lado, `tarj()` + `_wowhead_ids.json` → APOYOS; generar con
  `python fab.py wow_ajustes_macros apoyos`), ico_<clase> cuando la voz nombra clases, ico_calavera, logo_wow_forever.
- Comentarios (≤ 10 días, ninguno usado antes; ids en ESTADO.md y pegatinas/_comentarios.txt): reglas Iván (y su respuesta en el
  p04) · burla0 Ricardo · gracias1 Daniel, Jesús · burla1 Luisito · gracias2 Jonathan, Adam, Felipe · burla2 logospod · cierre José María.
- Overgear (escena overgear, 200-275 s): fondo de marca DEBAJO de reseñas, packshot y código; logo blanco en la esquina; captura de
  la página de coaching (medios/_overgear/coaching_pagina_25nov.png → pantallas/og_coaching_25nov.jpg) y la del precio
  (pantallas/og_coaching_precio.jpg, del mismo día); CRONICAS10 del creativo cuando la voz lo dice. Nada contra comprar oro.
- Clips: los baja otro agente (busquedas.json, medios/); CAMARA para planos quietos se afina cuando estén.
  python fab.py wow_ajustes_macros fx --seco | python _revisa.py | FAB_FX_FINAL=1 python fab.py wow_ajustes_macros fx hoja
"""
import json as _json
import os

import mg_macros as X
import mg_oro as O
import mg_tes as T
import mg_wow as M
import mg_wow_estilos as E

_D = os.path.dirname(os.path.abspath(__file__))
_PEG, _PAN = (os.path.join(_D, c) for c in ("pegatinas", "pantallas"))
_PEG_ORO = os.path.join(_D, "..", "wow_oro_30_50", "pegatinas")    # Guarida de Onyxia (la nombra el patrocinio)
_PEG60 = os.path.join(_D, "..", "wow_errores_60", "pegatinas")     # poción de protección contra el fuego (consumibles)
OG = r"medios\_overgear" + "\\"
OGF = OG + "forever\\"
CREATIVO = OG + "CRONICAS10_forever.mp4"
CODIGO = ("Usa el código CRONICAS10", -0.4)   # el código del creativo sale ~3 s después de entrar: así coincide con la voz
FIN_OG = ("Número veintiocho: ver tu", -.4)
TEMA_PEG = "wow"
V, RJ = "verde", "#ff3b3b"
_FICHAS = _json.load(open(os.path.join(_D, "_fichas.json"), encoding="utf-8"))
_ESC = {e["id"]: e for e in _json.load(open(os.path.join(_D, "timeline.json"), encoding="utf-8"))["escenas"]}


def F(slug):
    return os.path.join(_PEG, slug + ".png")


_MARCO_ICO = ("polaroid", "carta", "estampilla", "naipe", "museo", "clasico")
_MARCO_FOTO = ("polaroid", "museo", "carta", "rasgado", "naipe", "estampilla", "cristal", "clasico", "pergamino")
_rot_marco = dict(ico=0, foto=0)


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    base = os.path.basename(str(slug))
    if "marco" not in anim:   # el «vitral» parte el ícono en vidrieras (hojas 22 y 26-nov): marcos en rotación sin él
        k = "ico" if base.startswith(("o_", "ico_")) else "foto"
        lista = _MARCO_ICO if k == "ico" else _MARCO_FOTO
        anim["marco"] = lista[_rot_marco[k] % len(lista)]
        _rot_marco[k] += 1
    if base.startswith(("o_", "ico_")):
        tam = min(tam, 340)                                   # íconos de 320 px: no estirarlos
    ruta = slug if os.path.exists(slug) else F(slug)
    return dict(tipo="mg", fn=PA.variado(ruta, titulo, tam, tema=TEMA_PEG, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + os.path.basename(slug), ver=1.0)


def filav(en, items, y=.62, tam=280, dur=4.2, xs=(.12, .28, .44, .60, .76)):
    """Fila de pegatinas; items = [(slug o ruta, título, ancla o None = la misma[, dict(entrada=…, salida=…)])]."""
    return [pv(it[2] or en, it[0], it[1], dur=dur, x=xs[i], y=y, tam=tam, **(it[3] if len(it) > 3 else {}))
            for i, it in enumerate(items)]


def pil(fotos, de, a, marcas, nombre, x=.50, y=.56, tam=280, marco="polaroid"):
    """Pila de fotos que se reparte (una por marca de la voz); fotos = [(ruta, etiqueta)]."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.pila(list(fotos), tam, TEMA_PEG, marco), de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.06,
                nombre="pegatina pila " + nombre, ver=2.0)


QUIEN = {"UgwYoG6I_S0O159Nh7J4AaABAg": "Iván", "UgyqoiKn6cjetAFGTlF4AaABAg": "Ricardo", "Ugw49xXWugMo1UYWGRp4AaABAg": "Daniel",
         "UgyFwdkk3VhcJpKktRp4AaABAg": "Jesús", "Ugy9DubDoX6kRONfatp4AaABAg": "Luisito", "UgwgvHmKAB2f_Dj_NY94AaABAg": "Jonathan",
         "Ugy6qL19c06IhVsSHUh4AaABAg": "Adam", "UgyeAH1D3oHBGAqDq1t4AaABAg": "Felipe", "UgwRvNTPmIxKWsiPeBB4AaABAg": "logospod",
         "Ugzp2DI242xZJr9n_fp4AaABAg": "José María"}   # nombre en el efecto = el que dice la voz (chequeo narración ↔ imagen)


def com(en, id_, dur=5.4, x=.30, y=.30, tam=760, a=None):
    d = dict(tipo="mg", fn=T.pegatina(F("com_" + id_), "", tam), en=en, x=x, y=y, sale=.3,
             nombre=f"pegatina com_{id_} {QUIEN.get(id_, '')}".strip(), ver=1.0)
    if a is not None:
        d.update(de=d.pop("en"), a=a)
    else:
        d["dur"] = dur
    return d


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0, ruta=None):
    r = ruta or os.path.join(_PAN, slug + ".jpg")
    return dict(tipo="pantalla", fn=M.pantalla(r, zoom, pan, oscuro=oscuro), de=de, a=a, entra=.5, sale=.5,
                nombre="pantalla " + slug, ver=2.0)


_WH = _json.load(open(os.path.join(_D, "_wowhead_ids.json"), encoding="utf-8"))
_TIPS = []


def tarj(en, slug, *a, **k):
    """E.tarjeta_e con el ícono del hechizo u objeto y, al otro lado, su TOOLTIP REAL de Wowhead Forever (APOYO wowhead)."""
    k.setdefault("x", .76)
    k.setdefault("tam", 400)
    out = [E.tarjeta_e(en, F(slug), *a, **k)]
    w = _WH.get(slug) or {}
    if w.get("ref"):
        ref = w["ref"]
        if w.get("tipo") == "spell":                       # forever/116 → forever/spell/116
            pre, n = ref.rsplit("/", 1)
            ref = f"{pre}/spell/{n}"
        lado = .45 if k["x"] > .5 else .55
        _TIPS.append(dict(en=en, wowhead=ref, dur=k.get("dur", 5.0), x=lado, y=.44, size=.28))
    return out


def rot(en, texto, sello=None, dur=4.0):
    """Rótulo inferior del kit (rota estilos): borde izquierdo a 150 px y y=.85."""
    return E.rotulo_e(en, texto, sello=sello, dur=dur, izq=150, y=.85)


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


_ICONO = {k: v["icono"] for k, v in _json.load(open(os.path.join(_PEG, "_creditos.json"), encoding="utf-8")).items() if v.get("icono")}


def tar(en, titulo, icono, lineas, calidad="amarillo", dur=5.0, x=.72, size=.46):
    """Ficha de interfaz (tooltip del juego) a la derecha. icono = nombre de Wowhead o slug de pegatina."""
    if os.path.exists(F(icono)):
        icono = _ICONO.get(icono, icono)
    return dict(en=en, dur=dur, x=x, size=size, tarjeta=dict(titulo=titulo, calidad=calidad, icono=icono, lineas=lineas))


def muro(fotos, de, a, marcas, titulo=None, cols=6, alto=560):
    import presenta as PR
    return dict(tipo="mg", fn=PR.muro(list(fotos), cols=cols, tema=TEMA_PEG, alto=alto, titulo=titulo), de=de, a=a,
                marcas=list(marcas), x=.5, y=.53, sale=.06, nombre="muro", ver=4.0)


# ---------------------------------------------------------------- FICHA de cada puesto y animaciones del menú/macro
ICONO = {29: F("o_disparar"), 27: F("o_pocion_sanacion_superior"), 23: F("o_venda_seda"), 21: F("o_llamar_mascota"),
         19: F("o_nova_escarcha"), 17: F("o_descarga_escarcha"), 15: F("o_abrumar"), 13: F("o_miedo"), 11: F("o_tortura_mental"),
         9: F("o_bengala"), 7: F("ico_calavera"), 5: F("o_sanacion_relampago"), 3: "inv_misc_questionmark", 1: F("o_polimorfia")}
TECLAS = {"1": F("o_descarga_escarcha"), "2": F("o_nova_escarcha"), "3": F("o_polimorfia"), "4": F("o_contrahechizo"),
          "Q": F("o_bengala"), "E": F("o_miedo"), "R": F("o_sanacion_relampago"), "F": F("o_pocion_sanacion")}


def post(n):
    """FICHA del puesto n en su pausa "post" (fin de la voz + 0,25 s → +6,4 s), a cuadro casi entero."""
    e = _ESC[f"p{n:02d}"]
    de, a = e["fin_voz"] + .25, min(e["fin_voz"] + 6.4, e["t1"] - .1)
    kw = dict(etiquetas=TECLAS) if n == 24 else {}
    return dict(tipo="mg", fn=X.ficha(n, _FICHAS[f"p{n:02d}"], icono=ICONO.get(n), **kw), de=de, a=a, marcas=[], x=.5, y=.5,
                sale=.4, nombre=f"ficha del ajuste {n}", ver=1.0)


def contrario(n):
    return "original" if n % 2 else "madera"


def aj(n, de, a, marcas, lineas=None, buscar=None, ancho=1240, y=.46, titulo=None, estilo=None, extra=None):
    """La animación del puesto n MIENTRAS la voz recorre el menú o la macro (estilo contrario al de su ficha, más chica)."""
    d = _FICHAS[f"p{n:02d}"]
    lin = list(lineas or d["lineas"])
    tit = titulo or d["titulo"]
    est = estilo or contrario(n)
    if d["tipo"] == "MACRO":
        fn = X.macro(tit, lin, n=n, icono=ICONO.get(n), extra=extra, estilo=est, ancho=ancho)
    else:
        fn = X.opciones(tit, lin, n=n, buscar=buscar, estilo=est, ancho=ancho)
    return mg(fn, de, a, marcas, f"{d['tipo'].lower()} {n} en la voz", y=y)


CAMARA = {}
FUNDIDO = {}
FX = [
    # =========================================================== OVERGEAR: fondo de marca PRIMERO (debajo de reseñas, packshot y código)
    dict(tipo="video", ruta=OG + r"background\Background.mp4", bucle=True, de="Si reservas dos horas", a=FIN_OG,
         entra=.3, nombre="og fondo marca"),
    # =========================================================== INTRO (0-50 s): un elemento cada 2-4 s, MG desde el segundo 0
    pv(("Pulsas tu mejor hechizo", -.4), "o_descarga_escarcha", "Tu mejor hechizo", dur=3.6, x=.17, y=.62),
    pv(("tu sanador se quedó sin", -.3), "ico_sacerdote", "Tu sanador · sin maná", dur=3.8, x=.80, y=.46, tam=320),
    rot(("detrás de un ajuste que", -.2), "Un ajuste que viene apagado", sello="!", dur=3.4),
] + tarj(("Y el bicho que te tocaba", -.2), "o_polimorfia", "Polimorfia", "se rompió y nadie lo vio", dur=4.6) + [
    E.peg_e(("Nada de eso se arregla", -.4), "ico_calavera", "No es cosa de nivel", dur=2.5, x=.17, y=.60, tam=300),
    mg(X.opciones("EL MENÚ DE OPCIONES", ["Esc › Opciones › Interfaz", "☐ Texto de estado · ☐ Objetivo del objetivo"], tipo="AJUSTES",
                  estilo="original", ancho=860),
       ("Se arregla en el menú", .1), ("viene apagado de fábrica|fin", .4),
       [("Se arregla en el menú", .2), "y casi todo viene apagado"], "intro opciones", y=.46, x=.27),
    mg(X.macro("EL EDITOR DE MACROS", ["#showtooltip", "/cast Polimorfia"], icono=F("o_polimorfia"), estilo="madera", ancho=860),
       ("y en el editor de macros", -.2), ("viene apagado de fábrica|fin", .4),
       [("y en el editor de macros", .1)], "intro macro", y=.46, x=.73),
    muro([(F(s), t) for s, t in (("o_disparar", "Varita"), ("o_pocion_sanacion_superior", "Pociones"), ("o_venda_seda", "Venda"),
                                 ("o_llamar_mascota", "Mascota"), ("o_nova_escarcha", "Secuencia"), ("o_descarga_escarcha", "Objetivo solo"),
                                 ("o_abrumar", "Actitud"), ("o_miedo", "Emergencia"), ("o_tortura_mental", "Canalizar"),
                                 ("o_bengala", "Bengala"), ("o_sanacion_relampago", "Pega y cura"), ("ico_calavera", "¿El número uno?"))],
         ("Hoy van treinta ajustes y", -.3), ("todo viene dentro del juego|fin", .2),
         [("Hoy van treinta ajustes y", .2 + .3 * k) for k in range(12)], "30 AJUSTES Y MACROS · SIN ADD-ONS"),
    mg(M.tiempos("DEL QUE MENOS CAMBIA AL QUE MÁS", [("N.º 30", 8, M.VERDE), ("DEL 29 AL 2", 14, M.ORO_T), ("N.º 1", 8, M.ROJO)]),
       ("Del que menos cambia tu", -.2), ("Y el número uno, te adelanto", .6),
       ["Del que menos cambia tu", "cambia tu partida al que", "al que más"], "del 30 al 1", y=.50),
    E.peg_e(("es algo que el World", -.1), "logo_wow_forever", "Lo que el de 2004 no tenía", dur=4.6, x=.76, y=.46, tam=440),
    rot(("original de dos mil cuatro", -.2), "El número uno: algo que el de 2004 no tenía", sello="1", dur=3.6),
    # =========================================================== REGLAS (50-112,5 s)
    com(("Antes, una pregunta que nos", -.2), "UgwYoG6I_S0O159Nh7J4AaABAg", a=("porque el chat se siente vacío|fin", .5)),
    rot(("Iván, tu respuesta está en", -.1), "Tu respuesta, Iván: en el número 4", sello="4", dur=3.8),
    E.ficha_e("TRES COSAS ANTES DE EMPEZAR", ["inv_misc_spyglass_02", "inv_misc_note_02", "inv_misc_book_09"],
              ("Primero, tres cosas para que", -.2), ("Primera: el menú de opciones", .4),
              [("Primero, tres cosas para que", .1), ("Primero, tres cosas para que", .7), ("Primero, tres cosas para que", 1.3)],
              etiquetas=["buscador", "macros", "reglas"]),
    mg(X.opciones("EL BUSCADOR DE OPCIONES", ["Esc › Opciones"], buscar="Sonidos de error", nota="Si no encuentras algo, escríbelo aquí",
                  tipo="REGLA 1", estilo="madera", ancho=1240),
       ("tiene un buscador arriba a", -.4), ("así que si no encuentras algo, escríbelo ahí|fin", .5),
       [("tiene un buscador arriba a", 0)], "buscador", y=.46),
    mg(X.macro("TU PRIMERA MACRO", ["#showtooltip", "/cast !Disparar"], icono=F("o_disparar"), estilo="original", ancho=1240),
       ("Segunda: las macros se hacen", -.2), ("y la arrastras a tu barra|fin", .7),
       ["pegas el texto y la", "y la arrastras a tu barra"], "primera macro", y=.46),
    mg(M.consola("EL IDIOMA DE TU MACRO", [("/cast Descarga de Escarcha", "FUNCIONA", M.VERDE, 0),
                                           ("/cast Frostbolt", "NO HACE NADA", M.ROJO, 1)],
                 [("JUEGO EN ESPAÑOL = NOMBRES EN ESPAÑOL", M.ORO_T, 2)], ancho=1400),
       ("Y si tu juego está en", -.2), ("el botón no hace nada|fin", .8),
       ["la macro lleva los nombres", "Si los escribes en inglés", "el botón no hace nada"], "idioma de la macro", y=.50),
    rot(("Tercera: todas estas macros son", -.1), "Macros que Blizzard permite", sello="3", dur=3.4),
    E.peg_e(("Un pulsado, una acción", -.3), "o_disparar", "Un pulsado = una acción", dur=3.6, x=.76, y=.46, tam=320),
    mg(X.ficha(27, _FICHAS["p27"], icono=F("o_pocion_sanacion_superior"), estilo="original", ancho=1400),
       ("vas a tener su ficha", -.3), ("listo para copiar|fin", .5), [], "ficha de muestra", y=.50),
    mg(M.enlaces("EN LA DESCRIPCIÓN", [("inv_misc_note_02", "Todas las macros", "listas para copiar")]),
       ("Todas las macros van también", -.2), ("van también en la descripción|fin", .6),
       ["Todas las macros van también"], "enlaces descripción", y=.42),
    # =========================================================== P30 · SONIDOS DE ERROR (112,5-155 s)
    rot(("Número treinta: apagar la voz", -.2), "La voz de «no tengo suficiente maná»", sello="30", dur=4.0),
    mg(M.consola("LO QUE DICE EN VOZ ALTA", [("SIN MANÁ", "TE LO DICE", M.ROJO, 0), ("SIN IRA", "TE LO DICE", M.ROJO, 1),
                                             ("FUERA DE ALCANCE", "TE LO DICE", M.ROJO, 2)],
                 [("CIENTOS DE VECES POR MAZMORRA", M.ROJO, 3)], ancho=1300),
       ("Cada vez que pulsas un", -.2), ("lo oyes cientos de veces|fin", .6),
       ["pulsas un botón sin maná", "sin ira o fuera", "o fuera de alcance", "lo oyes cientos de veces"], "errores en voz alta", y=.50),
    tar(("Un jugador lo resume así", -.2), "Lo que dice un jugador", "inv_misc_note_02",
        ["«Si ahora no te molesta,", "al nivel 60 te va a molestar", "mucho más»"], dur=5.6),
    aj(30, ("Se apaga en Opciones, Audio", -.3), ("le quitas la palomita a Sonidos de error|fin", 1.0),
       ["Se apaga en Opciones, Audio", "le quitas la palomita a"]),
    pv(("Solo se calla la voz", -.3), "ico_mago", "Solo se calla la voz", dur=3.0, x=.80, y=.46, tam=300),
    rot(("Cinco segundos, y tus oídos", -.2), "Cinco segundos de ajuste", sello="5", dur=3.6),
    post(30),
    # =========================================================== P29 · VARITA (155-200 s)
    rot(("Número veintinueve, para sacerdotes", -.2), "Varita y disparo que no se apagan", sello="29", dur=3.6),
] + filav(("para sacerdotes, magos, brujos", -.2), [("ico_sacerdote", "Sacerdote", None), ("ico_mago", "Mago", ("magos, brujos y", -.2)),
                                                  ("ico_brujo", "Brujo", ("brujos y cazadores", -.2)),
                                                  ("ico_cazador", "Cazador", ("y cazadores: la varita", -.2))],
          y=.56, tam=240, dur=3.4, xs=(.12, .26, .40, .54)) \
  + tarj(("El botón de Disparar funciona", -.2), "o_disparar", "Disparar", "funciona como un interruptor", dur=5.0) + [
    pv(("Si lo pulsas dos veces", -.2), "o_disparar", "Dos veces = se apaga", dur=3.2, x=.12, y=.62, tam=260),
    rot(("Pasa mucho cuando spameas el", -.2), "Spam o ping desde Latinoamérica", sello="!", dur=4.0),
    aj(29, ("La macro lleva un signo", -.3), ("y que nunca la apague|fin", .5),
       ["La macro lleva un signo", "y que nunca la apague"]),
] + tarj(("Para el cazador es lo", -.2), "o_disparo_automatico", "Disparo automático", "lo mismo, para el cazador", dur=3.8) + [
    post(29),
    # =========================================================== OVERGEAR (200-275 s) — logo, coaching, captura, pros, leveling, captura precio, reseñas, packshot, código
    E.peg_e(("saber usar todo esto con", -.2), "ico_paladin", "Con tu personaje", dur=3.6, x=.80, y=.46, tam=320),
    rot(("algo que ningún ajuste arregla", -.3), "Saber usar todo esto con tu personaje", sello="!", dur=4.4),
    pant("og_coaching_25nov", ("Son sesiones individuales por horas", -.2), "Un coach mira tus talentos", zoom=(1.0, 1.07),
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
    pv(("resistencia al fuego para la", -.3), os.path.join(_PEG_ORO, "guarida_onyxia.png"), "Guarida de Onyxia", dur=4.4, x=.76, y=.42, tam=480),
    pv(("consumibles, y qué equipo previo", -.2), os.path.join(_PEG60, "o_pocion_fuego.png"), "Consumibles", dur=3.6, x=.17, y=.62),
    rot(("de nada sirve una barra", -.2), "Una barra perfecta no basta: el orden", sello="×2", dur=4.4),
    # =========================================================== P28 · VIDA Y MANÁ EN NÚMEROS (275-330 s)
    rot(("Número veintiocho: ver tu", -.1), "Vida y maná en números", sello="28", dur=3.8),
    E.ficha_e("VIENE OCULTO", ["classicon_warrior", "classicon_mage"], ("el texto de la vida y", -.3), ("y una barra llena engaña|fin", .5),
              ["el texto de la vida y", "y del maná viene oculto"], etiquetas=["vida", "maná"]),
    tar(("Un jugador lo explica así", -.2), "Lo que dice un jugador", "inv_misc_note_02",
        ["«La barra dice que estás a tope,", "pero si tu vida total es poca,", "dos golpes te tumban»"], dur=6.0),
    aj(28, ("Se pone en Opciones, Interfaz", -.3), ("y el porcentaje a la vez|fin", .6), ["Se pone en Opciones, Interfaz"],
       lineas=_FICHAS["p28"]["lineas"][:1]),
    pv(("Si eres guerrero, sabes justo", -.3), "ico_guerrero", "Guerrero · ya sabes cuándo", dur=3.6, x=.17, y=.60, tam=300),
    aj(28, ("Y en Opciones, Barras de", -.3), ("te cuenta los segundos que le faltan|fin", .4), ["Y en Opciones, Barras de"],
       lineas=_FICHAS["p28"]["lineas"][1:], estilo="original"),
    post(28),
    # =========================================================== BURLA 0 · Ricardo (330-355 s)
    com(("Y aquí va un comentario", -.2), "UgyqoiKn6cjetAFGTlF4AaABAg", a=("sería perfecto|fin", .4)),
    mg(X.ficha(30, _FICHAS["p30"], estilo="original", ancho=860), ("Ricardo, hoy va más pausado", -.2),
       ("con la ruta del menú o la macro|fin", .6), [], "ficha quieta 30", y=.48, x=.27),
    mg(X.ficha(29, _FICHAS["p29"], icono=F("o_disparar"), estilo="madera", ancho=860), ("cada puesto termina con una", .3),
       ("con la ruta del menú o la macro|fin", .6), [], "ficha quieta 29", y=.48, x=.73),
    # =========================================================== P27 · POCIONES (355-400 s)
    rot(("Número veintisiete, para todas las", -.2), "Pociones en un solo botón", sello="27", dur=3.6),
    pil([(F("ico_" + c), c.capitalize().replace("Paladin", "Paladín").replace("Picaro", "Pícaro").replace("Chaman", "Chamán"))
         for c in ("guerrero", "paladin", "cazador", "picaro", "sacerdote", "chaman", "mago", "brujo", "druida")],
        ("para todas las clases: tus", -.2), ("de la mejor a la peor|fin", .5),
        [("para todas las clases: tus", .15 * k) for k in range(9)], "todas las clases", y=.55, tam=220),
    pv(("hay que buscar la nueva", -.3), "o_pocion_sanacion", "Buscar la nueva en la bolsa", dur=3.6, x=.17, y=.62),
    aj(27, ("En esta macro escribes una", -.3), ("pasa sola a la siguiente|fin", .4),
       ["En esta macro escribes una", "y cuando se acaba, pasa"]),
] + tarj(("Poción de sanación superior en", -.3), "o_pocion_sanacion_superior", "Poción de sanación superior", "primera línea", dur=3.0) \
  + tarj(("y Poción de sanación en", -.2), "o_pocion_sanacion", "Poción de sanación", "segunda línea", dur=3.0) + [
    mg(O.tope("UNA POCIÓN POR PULSADO", F("o_pocion_sanacion"), 1, "MISMO TIEMPO DE ESPERA", candado="2.ª NO",
              remate="No hay forma de tomarte dos de golpe"),
       ("Las pociones comparten el mismo", -.2), ("dos de golpe|fin", .4),
       ["Las pociones comparten el mismo", "No hay forma de tomarte", ("No hay forma de tomarte", 1.2)], "una poción", y=.50),
    post(27),
    # =========================================================== P26 · ALT SOBRE LA RANURA (400-440 s)
    rot(("Número veintiséis, y este casi", -.2), "Alt sobre la ranura", sello="26", dur=3.4),
    aj(26, ("Abres tu personaje y dejas", -.3), ("encima de una ranura|fin", .4), ["Abres tu personaje y dejas"],
       lineas=_FICHAS["p26"]["lineas"][:1]),
    E.ficha_e("ALT SOBRE LOS GUANTES", ["inv_gauntlets_29", "inv_misc_bag_10"], ("Por ejemplo, encima de los", -.2),
              ("al lado de la ranura|fin", .4), ["encima de los guantes", "en tus bolsas traes otros"],
              etiquetas=["puestos", "en bolsas"]),
    mg(M.grupos("SIN ABRIR CINCO BOLSAS", [(5, "inv_misc_bag_10", "llenas de verdes", (30, 255, 0))], ancho=900),
       ("Sin abrir cinco bolsas", -.3), ("buscando uno|fin", .6), ["Sin abrir cinco bolsas"], "cinco bolsas", y=.50),
    rot(("las bolsas se llenan de", -.2), "Piezas de misiones: ¿traes algo mejor?", sello="?", dur=4.4),
    post(26),
    # =========================================================== P25 · SEÑAL CON UNA TECLA (440-477,5 s)
    rot(("Número veinticinco: la señal con", -.2), "La señal con una tecla", sello="25", dur=3.4),
    pv(("puedes señalar un punto o", -.3), "ico_calavera", "Todo tu grupo la ve", dur=3.6, x=.17, y=.60, tam=300),
    aj(25, ("ve la señal. Se le asigna", .2), ("en la parte de marcas|fin", .5), [("ve la señal. Se le asigna", .5)],
       lineas=_FICHAS["p25"]["lineas"][:1]),
    mg(X.rueda("MANTÉN PULSADA LA TECLA", ["En camino", "Atacar", "Ayuda", "Advertencia"], ruta="Atajos de teclado › Marcas",
               tecla="TECLA", n=25, estilo="madera", ancho=1240),
       ("Y si dejas pulsada la", -.3), ("ayuda y advertencia|fin", .6),
       ["Y si dejas pulsada la", "sale una rueda con cuatro", "en camino, atacar"], "rueda en la voz", y=.47),
    pv(("señalas al bicho que va", -.3), "ico_calavera", "Al que va primero", dur=3.6, x=.80, y=.46, tam=300),
    post(25),
    # =========================================================== GRACIAS 1 · Daniel y Jesús (477,5-512,5 s)
    com(("Y gracias a quienes nos", -.2), "Ugw49xXWugMo1UYWGRp4AaABAg", a=("Daniel, aquí estás|fin", .3)),
    com(("Y otro, Jesús, nos cuenta", -.2), "UgyFwdkk3VhcJpKktRp4AaABAg", a=("mientras cocina|fin", .6)),
    rot(("si este video te está", -.2), "Suscríbete: los mejores vienen al final", sello="!", dur=4.4),
    # =========================================================== P24 · 48 BOTONES (512,5-565 s)
    rot(("Número veinticuatro: las barras de", -.2), "48 botones sin estirar la mano", sello="24", dur=3.4),
    mg(X.barras_accion("BARRAS DE ACCIÓN 2, 3, 4 Y 5", [F(s) for s in (
        "o_descarga_escarcha", "o_nova_escarcha", "o_polimorfia", "o_contrahechizo", "o_bengala", "o_miedo", "o_abrumar",
        "o_actitud_batalla", "o_pocion_sanacion", "o_venda_seda", "o_disparar", "o_punicion", "o_sanacion_relampago",
        "o_tortura_mental", "o_rejuvenecimiento", "o_fuego_lunar")], ruta="Opciones › Barras de acción", n=24, estilo="madera"),
       ("En Opciones, Barras de acción, enciendes", -.3), ("Ya tienes sitio para todo|fin", .5),
       ["En Opciones, Barras de acción, enciendes", "enciendes las barras dos", "Ya tienes sitio para todo"], "barras de acción", y=.50),
    mg(X.teclado("DOCE TECLAS × CUATRO", combos=[("Montura", "Mayús + Espacio")], total=48, etiquetas=TECLAS, n=24,
                 estilo="madera", ancho=1600),
       ("Luego eliges doce teclas cómodas", -.3), ("en Mayúsculas y Espacio|fin", .6),
       ["Luego eliges doce teclas cómodas", "Cada una con Mayúsculas, con", "son cuarenta y ocho botones",
        "la montura, en Mayúsculas y"], "teclado en la voz", y=.50),
    pv(("la A y la D", -.3), "ico_picaro", "Ahora te mueven de lado", dur=3.6, x=.80, y=.46, tam=300),
    rot(("World of Warcraft Forever salió con", -.2), "Ojo: la A y la D ya no giran, mueven de lado", sello="!", dur=5.0),
    post(24),
    # =========================================================== P23 · VENDA (565-597,5 s)
    rot(("Número veintitrés, sobre todo para", -.2), "Vendarte sin soltar al enemigo", sello="23", dur=3.4),
] + filav(("para guerreros y pícaros", -.2), [("ico_guerrero", "Guerrero", None), ("ico_picaro", "Pícaro", ("y pícaros: vendarte", -.2))],
          y=.58, tam=260, dur=3.6, xs=(.12, .27)) \
  + tarj(("Si usas la venda con", -.2), "o_venda_seda", "Venda de seda", "se va al compañero seleccionado", dur=5.4) + [
    aj(23, ("Esta macro le dice al juego que", -.3), ("tengas a quien tengas seleccionado|fin", .5),
       ["Esta macro le dice al juego que", "tengas a quien tengas"]),
    pv(("la que toca es la Venda", -.3), "o_venda_seda", "Del 30 al 45: Venda de seda", dur=3.6, x=.17, y=.62),
    rot(("Cuando cambies de venda, solo", -.2), "Cambias de venda: cambias el nombre", sello="1", dur=3.8),
    post(23),
    # =========================================================== P22 · CÁMARA LIBRE (597,5-632,5 s)
    rot(("Número veintidós: la cámara que", -.2), "La cámara que no se regresa sola", sello="22", dur=4.0),
    pv(("Por defecto, la cámara siempre", -.2), "ico_guerrero", "Vuelve a tu espalda", dur=3.6, x=.17, y=.60, tam=300),
    E.peg_e(("Si corres y quieres ver", -.2), "ico_calavera", "¿Quién te persigue?", dur=3.6, x=.80, y=.46, tam=300),
    aj(22, ("Se cambia en Opciones, Controles", -.3), ("nunca ajustar la cámara|fin", .8),
       ["Se cambia en Opciones, Controles", "nunca ajustar la cámara"]),
    tar(("Un jugador dice que es obligatorio", -.2), "Lo que dicen los jugadores", "inv_misc_note_02",
        ["«Es obligatorio»", "«La cámara automática se ve", "y se siente horrible»"], dur=6.0),
    post(22),
    # =========================================================== P21 · MASCOTA (632,5-665 s)
    rot(("Número veintiuno, para cazadores: tu", -.2), "Tu mascota en un solo botón", sello="21", dur=3.4),
    pv(("para cazadores: tu mascota", -.2), "ico_cazador", "Cazador", dur=3.0, x=.80, y=.46, tam=300),
] + filav(("Curar a tu mascota, llamarla", -.2), [("o_aliviar_mascota", "Curar", None),
                                               ("o_llamar_mascota", "Llamar", ("llamarla y revivirla", -.1)),
                                               ("o_revivir_mascota", "Revivir", ("y revivirla son tres", -.1))],
          y=.60, tam=260, dur=4.4, xs=(.12, .28, .44)) + [
    aj(21, ("Si tu mascota está contigo", -.3), ("la revive|fin", .2),
       ["Si tu mascota está contigo", "Y si lo pulsas con Mayúsculas"]),
    pv(("Los nombres van en español", -.2), "o_aliviar_mascota", "Aliviar mascota · en español", dur=3.4, x=.17, y=.62),
    post(21),
    # =========================================================== P20 · PLACAS (665-702,5 s)
    rot(("Número veinte: las placas de", -.2), "Placas que avisan", sello="20", dur=3.4),
    pv(("cuando un bicho te está", -.3), "ico_calavera", "Cuando va por ti", dur=3.4, x=.80, y=.46, tam=300),
    aj(20, ("tienen su propia sección en", -.3), ("el aviso de amenaza viene apagado|fin", .5),
       ["tienen su propia sección en", "Y el aviso de amenaza"], lineas=["Opciones › Placas de nombre", "☐ Aviso de amenaza"]),
    E.ficha_e("EL COLOR DE LA PLACA", ["classicon_mage", "classicon_warrior"], ("Lo enciendes, y la barra", -.2),
              ("que siempre lo esté|fin", .5), ["Si no eres el tanque", "Si eres el tanque, que"],
              etiquetas=["nunca", "siempre"]),
    pv(("y activa el color de", -.3), "ico_paladin", "Color de clase", dur=2.6, x=.80, y=.46, tam=300),
    rot(("elige Apilar, para que en", -.2), "Apilar y color de clase", sello="+", dur=4.0),
    post(20),
    # =========================================================== BURLA 1 · Luisito (702,5-725 s)
    com(("Y otro comentario. Un espectador", -.2), "Ugy9DubDoX6kRONfatp4AaABAg", a=("solo nos faltan los emoticonos|fin", .4)),
    mg(X.macro("LA MACRO DE LA CARITA", ["#showtooltip", "/cast ¿?"], icono="inv_misc_questionmark",
               extra="Pendiente: todavía no la encontramos", estilo="original", ancho=1240),
       ("Te debemos una carita sonriente", -.2), ("Esa todavía no la encontramos|fin", .6),
       [("Te debemos una carita sonriente", .3)], "macro de la carita", y=.48),
    # =========================================================== P19 · SECUENCIA DEL MAGO (725-767,5 s)
    rot(("Número diecinueve, para magos: dos", -.2), "Dos hechizos, la misma tecla", sello="19", dur=3.4),
    pv(("para magos: dos hechizos", -.2), "ico_mago", "Mago", dur=3.0, x=.80, y=.46, tam=300),
] + tarj(("Primer pulsado: Nova de Escarcha", -.2), "o_nova_escarcha", "Nova de Escarcha", "primer pulsado", dur=4.0) \
  + tarj(("Segundo pulsado, con la misma", -.2), "o_descarga_escarcha", "Descarga de Escarcha", "segundo pulsado", dur=3.4) + [
    aj(19, ("La secuencia solo avanza cuando", -.3), ("vuelve sola al principio|fin", .5),
       ["La secuencia solo avanza cuando", "Y si pasan seis segundos"]),
    mg(M.tiempos("LA SECUENCIA", [("1.º NOVA", 8, M.VERDE), ("2.º DESCARGA", 10, M.ORO_T), ("6 s · VUELVE", 8, M.ROJO)],
                 "cualquier clase que haga siempre lo mismo"),
       ("Sirve para cualquier clase que", -.2), ("y luego aquello|fin", .6),
       [("Sirve para cualquier clase que", 0), "siempre lo mismo en el", "primero esto, y luego", "y luego aquello"], "secuencia", y=.50),
    post(19),
    # =========================================================== P18 · MANÁ DEL SANADOR (767,5-812,5 s)
    rot(("Número dieciocho, y este es", -.2), "El maná de tu sanador", sello="18", dur=3.6),
] + filav(("Si eres tanque, tienes que", -.2), [("ico_guerrero", "Tú, el tanque", None),
                                            ("ico_sacerdote", "Tu sanador", ("si tu sanador tiene maná", -.2))],
          y=.58, tam=280, dur=4.4, xs=(.12, .29)) + [
    mg(M.consola("MOSTRAR LAS BARRAS DE PODER", [("MARCOS DE GRUPO NORMALES", "NO HACE NADA", M.ROJO, 0),
                                                 ("ESTILO DE BANDA", "FUNCIONA", M.VERDE, 1)], ancho=1400),
       ("En los marcos de grupo", -.2), ("con el estilo de banda|fin", .6),
       ["En los marcos de grupo", "Solo funciona con el estilo"], "barras de poder", y=.50),
    aj(18, ("Así que entras al Modo", -.3), ("y los colores de clase|fin", .5),
       ["Así que entras al Modo", "y luego, en Opciones, enciendes"]),
    pv(("el maná del sanador está", -.3), "ico_sacerdote", "Su maná, a la vista", dur=3.8, x=.80, y=.46, tam=320),
    post(18),
    # =========================================================== P17 · OBJETIVO SOLO (812,5-855 s)
    rot(("Número diecisiete: el hechizo que", -.2), "El hechizo que se busca objetivo", sello="17", dur=3.6),
    pv(("nunca le pega a tu", -.2), "ico_sacerdote", "Tu amigo, a salvo", dur=3.2, x=.80, y=.46, tam=300),
    pv(("te quedas seleccionando un cadáver", -.3), "ico_calavera", "Un cadáver seleccionado", dur=3.6, x=.17, y=.60, tam=300),
    aj(17, ("Esta macro suelta a tu", -.3), ("con un solo pulsado tuyo|fin", .5),
       ["Esta macro suelta a tu", "agarra al enemigo más cercano", "y lanza el hechizo. Todo"]),
] + tarj(("El ejemplo de la ficha es", -.2), "o_descarga_escarcha", "Descarga de Escarcha", "el ejemplo de mago", dur=5.0) + [
    pv(("no la pongas en tus", -.3), "o_sanacion_relampago", "En los de curar, NO", dur=3.6, x=.17, y=.62),
    post(17),
    # =========================================================== P16 · OBJETIVO DEL OBJETIVO (855-890 s)
    rot(("Número dieciséis: saber a quién", -.2), "¿A quién le pega el bicho?", sello="16", dur=3.4),
    E.ficha_e("EL OBJETIVO DE TU OBJETIVO", [F("ico_calavera"), "classicon_warrior"], ("Junto al marco de tu objetivo", -.2),
              ("Y viene apagado|fin", .5), ["Junto al marco de tu objetivo", "el objetivo de tu objetivo"],
              etiquetas=["el bicho", "su blanco"]),
    aj(16, ("Se enciende en Opciones, en", -.3), ("en la parte de Combate|fin", 1.0), ["Se enciende en Opciones, en"]),
] + filav(("si el bicho dejó al", -.2), [("ico_guerrero", "El tanque", None), ("ico_mago", "Tú", ("y va por ti", -.2)),
                                       ("ico_sacerdote", "El sanador", ("o por el sanador", -.2))],
          y=.60, tam=250, dur=3.4, xs=(.12, .27, .42)) + [
    tar(("Un jugador dice que es vital", -.2), "Lo que dice un jugador", "inv_misc_note_02",
        ["«Es vital para cualquier contenido»", "«Debería venir encendido»"], dur=5.6),
    post(16),
    # =========================================================== GRACIAS 2 · Jonathan, Adam, Felipe (890-917,5 s)
    com(("Y gracias también a Jonathan", -.2), "UgwgvHmKAB2f_Dj_NY94AaABAg", a=("dónde farmear el mitril|fin", .3)),
    com(("Y a Adam, que descubrió", -.2), "Ugy6qL19c06IhVsSHUh4AaABAg", a=("subir cualquier profesión|fin", .2)),
    com(("Y a Felipe, que volvió", -.2), "UgyeAH1D3oHBGAqDq1t4AaABAg", a=("dos o tres horas a la semana|fin", .6)),
    rot(("los ajustes se ponen una", -.2), "Se ponen una vez: tus 3 horas rinden más", sello="3", dur=4.4),
    # =========================================================== P15 · ACTITUD + HABILIDAD (917,5-960 s)
    rot(("Número quince, para guerreros: la", -.2), "Actitud y habilidad en un botón", sello="15", dur=3.4),
    pv(("para guerreros: la actitud", -.2), "ico_guerrero", "Guerrero", dur=3.0, x=.80, y=.46, tam=300),
] + tarj(("Abrumar solo se puede usar", -.2), "o_abrumar", "Abrumar", "solo en Actitud de batalla", dur=2.9) \
  + tarj(("Si estás en otra actitud", -.3), "o_actitud_batalla", "Actitud de batalla", "si no estás en ella, no pasa nada", dur=3.4) + [
    aj(15, ("Con esta macro, si no", -.3), ("sin otra tecla|fin", .5),
       ["Con esta macro, si no", "y el segundo lanza Abrumar"]),
] + tarj(("es la del pánico", -.3), "o_actitud_defensiva", "Actitud defensiva", "la macro del pánico", dur=4.6) + [
    rot(("Solo tienes que escribir el", -.2), "El nombre EXACTO de tu arma y tu escudo", sello="!", dur=4.6),
    post(15),
    # =========================================================== P14 · YA VIENEN EN EL JUEGO (960-1005 s)
    rot(("Número catorce: dos cosas que", -.2), "Dos add-ons que ya vienen dentro", sello="14", dur=3.6),
    E.ficha_e("YA VIENEN EN EL JUEGO", ["spell_holy_borrowedtime", "ability_warrior_challange"], ("El temporizador de golpes y", -.3),
              ("y el medidor de daño|fin", .8), ["El temporizador de golpes y", "y el medidor de daño"],
              etiquetas=["golpes", "daño"]),
    mg(M.tiempos("TEMPORIZADOR DE GOLPES", [("GOLPE", 8, M.VERDE), ("GOLPE", 8, M.VERDE), ("GOLPE", 8, M.VERDE)],
                 "cuándo cae tu próximo golpe automático"),
       ("El temporizador es una barra", -.2), ("cuándo moverse sin cortar el disparo|fin", .4),
       ["El temporizador es una barra", "cuándo cae tu próximo golpe", "Al guerrero le dice cuándo", "y al cazador, cuándo moverse"],
       "temporizador", y=.42),
] + filav(("Al guerrero le dice cuándo", -.2), [("ico_guerrero", "Cuándo llega la ira", None),
                                            ("ico_cazador", "Cuándo moverte", ("y al cazador, cuándo moverse", -.2))],
          y=.80, tam=200, dur=3.8, xs=(.10, .90)) + [
    mg(M.grupos("TU GRUPO EN EL MEDIDOR", [(1, "classicon_warrior", "tanque", (255, 255, 255)), (1, "classicon_priest", "sanación", (30, 255, 0)),
                                           (1, "classicon_mage", "daño", (255, 209, 0)), (1, "classicon_rogue", "daño", (255, 209, 0)),
                                           (1, "classicon_hunter", "daño", (255, 209, 0))], ancho=1100),
       ("El medidor te dice cuánto", -.2), ("y cada uno de tu grupo|fin", .5),
       [("y cada uno de tu grupo", -.6 + .2 * k) for k in range(5)], "medidor", y=.50),
    aj(14, ("Los dos están en las", -.3), ("solo para el combate|fin", .3),
       ["Los dos están en las", "escribe su nombre en el", "Y luego, en el Modo"], buscar="temporizador"),
    post(14),
    # =========================================================== P13 · BOTÓN DE EMERGENCIA (1005-1040 s)
    rot(("Número trece: el botón de", -.2), "El botón de emergencia", sello="13", dur=3.4),
    pv(("el botón de emergencia que", -.2), "o_miedo", "Emergencia", dur=3.0, x=.80, y=.46),
    pv(("Estás a media Descarga de", -.3), "ico_brujo", "Brujo", dur=3.0, x=.17, y=.60, tam=300),
] + tarj(("Estás a media Descarga de", -.2), "o_descarga_sombras", "Descarga de las Sombras", "a medio lanzar", dur=3.4) \
  + tarj(("Necesitas el Miedo ya", -.2), "o_miedo", "Miedo", "lo necesitas ya", dur=3.6) + [
    aj(13, ("Con esta macro, la primera", -.3), ("y sin moverte|fin", .4),
       ["Con esta macro, la primera", "y la segunda lanza el"]),
] + filav(("El mago la usa con", -.2), [("o_nova_escarcha", "Nova de Escarcha", ("con Nova de Escarcha o", -.2)),
                                      ("o_contrahechizo", "Contrahechizo", ("o con Contrahechizo", -.2))],
          y=.60, tam=280, dur=4.4, xs=(.12, .29)) + [
    post(13),
    # =========================================================== BURLA 2 · logospod (1040-1062,5 s)
    com(("Y el último comentario", -.2), "UgwRvNTPmIxKWsiPeBB4AaABAg", a=("por culpa de los camperos de la Horda|fin", .4)),
    pv(("por culpa de los camperos", -.4), "ico_picaro", "Los camperos", dur=3.4, x=.80, y=.58, tam=300),
    rot(("Para eso está el número", -.2), "Número 8: ver al campero antes que él a ti", sello="8", dur=5.4),
    # =========================================================== P12 · GESTOR DE REUTILIZACIONES (1062,5-1105 s)
    rot(("Número doce: tus habilidades importantes", -.2), "Tus habilidades, en medio de la pantalla", sello="12", dur=3.6),
    E.ficha_e("GESTOR DE REUTILIZACIONES", [F("o_miedo"), F("o_descarga_sombras"), F("o_contrahechizo")],
              ("Es el gestor de reutilizaciones", -.2), ("lo que le queda a cada efecto|fin", .4),
              ["Es el gestor de reutilizaciones", "los tiempos de espera de", "lo que le queda a cada"],
              etiquetas=["junto a ti", "esperas", "lo que falta"]),
    pv(("El brujo, por ejemplo, ve", -.2), "ico_brujo", "Sus hechizos en el tiempo", dur=4.4, x=.17, y=.60, tam=320),
    aj(12, ("Se enciende en las opciones", -.3), ("y se coloca con el Modo de edición|fin", 0),
       ["Se enciende en las opciones", "y se coloca con el Modo"]),
    E.peg_e(("Y Blizzard lo sigue puliendo", .3), "logo_wow_forever", "Lo sigue puliendo", dur=4.0, x=.78, y=.46, tam=400),
    rot(("Y Blizzard lo sigue puliendo", -.2), "Cuatro correcciones en noviembre", sello="4", dur=4.0),
    tar(("Así no te pasa lo", -.2), "Lo que cuenta un jugador", "inv_misc_note_02", ["«Me morí,", "y tenía la burbuja lista»"], dur=5.0),
    post(12),
    # =========================================================== P11 · CANALIZACIÓN (1105-1142,5 s)
    rot(("Número once, para sacerdotes, y", -.2), "La canalización que no se corta", sello="11", dur=3.4),
    pv(("para sacerdotes, y para cualquier", -.2), "ico_sacerdote", "Sacerdote", dur=3.0, x=.80, y=.46, tam=300),
] + tarj(("la Tortura mental que no", -.3), "o_tortura_mental", "Tortura mental", "no se corta a sí misma", dur=3.4) + [
    mg(M.tiempos("SI SPAMEAS EL BOTÓN", [("CANALIZAS", 10, M.VERDE), ("REINICIA", 7, M.ROJO), ("PIERDES DAÑO", 9, M.ROJO)]),
       ("Si spameas el botón mientras", -.2), ("el daño que te faltaba|fin", .4),
       ["Si spameas el botón mientras", "el juego reinicia la canalización", "y pierdes el daño"], "canalización", y=.50),
    aj(11, ("Esta macro le dice al juego: si", -.3), ("no hagas nada|fin", .8), ["Esta macro le dice al juego: si"]),
    rot(("Solo se corta si te", -.2), "Solo se corta si te mueves o lanzas otra cosa", sello="!", dur=4.6),
    post(11),
    # =========================================================== P10 · MODELOS Y CAMPO DE VISIÓN (1142,5-1177,5 s)
    rot(("Número diez: una decisión que", -.2), "Una decisión que no es para siempre", sello="10", dur=3.6),
    mg(O.etiquetas("MODELOS DE PERSONAJE", F("logo_wow_forever"), "Al empezar, el juego pregunta", ("ORIGINALES", "2004"),
                   ("ACTUALIZADOS", "hoy"), None, "Y esa elección no es para siempre"),
       ("el juego te pregunta si", -.3), ("o los actualizados|fin", .8),
       ["los modelos de personaje originales", "o los actualizados", ("o los actualizados|fin", .4)], "modelos", y=.50),
    aj(10, ("Se cambia cuando quieras, en", -.3), ("Gráficos, Modelos de personaje|fin", .6), ["Se cambia cuando quieras, en"],
       lineas=_FICHAS["p10"]["lineas"][:1]),
    aj(10, ("Y ahí mismo está el", -.3), ("sin mover la cámara|fin", .3), ["Y ahí mismo está el"],
       lineas=_FICHAS["p10"]["lineas"][1:], estilo="madera"),
    post(10),
    # =========================================================== P09 · BENGALA (1177,5-1210 s)
    rot(("Número nueve, para cazadores: la", -.2), "La Bengala que cae en tu ratón", sello="9", dur=3.4),
    pv(("Normalmente, la Bengala te pone", -.3), "ico_cazador", "Cazador", dur=3.2, x=.17, y=.60, tam=300),
] + tarj(("la Bengala que cae justo", -.3), "o_bengala", "Bengala", "cae justo en tu ratón", dur=4.6) + [
    aj(9, ("Con esta macro de una", -.3), ("sin clic de más|fin", .6), ["Con esta macro de una"]),
    pv(("y tienes que hacer clic", -.2), "o_bengala", "Círculo y clic de más", dur=3.0, x=.80, y=.46),
    rot(("Y ese medio segundo de", -.2), "Medio segundo de menos", sello="!", dur=3.6),
    post(9),
    # =========================================================== P08 · MÁS CÁMARA (1210-1245 s)
    rot(("Número ocho: alejar la cámara", -.2), "Alejar la cámara más que el menú", sello="8", dur=3.4),
    aj(8, ("En Opciones, Controles, la distancia", -.3), ("que la aleja todavía más|fin", .2), ["En Opciones, Controles, la distancia"],
       lineas=_FICHAS["p08"]["lineas"][:1]),
    mg(M.chat([("/console cameraDistanceMaxZoomFactor 2.6", M.BLANCO), ("La cámara se va hacia atrás", M.ORO_T)],
              "/console cameraDistanceMaxZoomFactor 2.6", ancho=1100),     # el comando queda como 1.ª línea (se lee el 2.6)
       ("Lo escribes en el chat", -.3), ("se va hacia atrás|fin", .8),
       [("Lo escribes en el chat", .1), ("Lo escribes en el chat", 3.9), "Y la cámara se va"], "comando de cámara", y=.56),
    pv(("Así ves a la patrulla", -.3), "ico_calavera", "La patrulla, antes que ella a ti", dur=4.0, x=.80, y=.46, tam=300),
    post(8),
    # =========================================================== P07 · BUSCA AL BICHO (1245-1285 s)
    rot(("Número siete: encontrar a un", -.2), "Encontrar a un bicho por su nombre", sello="7", dur=3.6),
    mg(M.capas("EL MEGASERVIDOR", "classicon_hunter", "ability_hunter_pet_boar", "TODOS MENOS EL TUYO"),
       ("En el megaservidor, los bichos", -.2), ("todos menos al tuyo|fin", .5),
       ["En el megaservidor, los bichos", "están rodeados de jugadores", "y tabulando seleccionas a todos", "menos al tuyo"],
       "megaservidor", y=.50),
    aj(7, ("Esta macro lleva escrito el", -.3), ("y lo señala con una marca|fin", .5),
       ["Esta macro lleva escrito el", "y lo señala con una marca"], ancho=1300),
    pv(("Y sirve igual para un", -.2), "ico_calavera", "También para un raro", dur=3.6, x=.80, y=.46, tam=300),
    rot(("Ojo, no hace nada sola", -.2), "No hace nada sola: solo cuando tú la pulsas", sello="!", dur=5.0),
    post(7),
    # =========================================================== P06 · TECLA DE INTERACCIÓN (1285-1332,5 s)
    rot(("Número seis: una sola tecla", -.2), "Una sola tecla para todo", sello="6", dur=3.0),
    E.ficha_e("UNA SOLA TECLA", ["inv_misc_book_11", "inv_misc_bag_10", "trade_mining", "inv_misc_note_01"],
              ("Hablar, saquear, minar, y", -.3), ("y recoger objetos de misión|fin", .8),
              ["Hablar, saquear, minar, y", "saquear, minar, y recoger", "minar, y recoger objetos", "y recoger objetos de misión"],
              etiquetas=["hablar", "saquear", "minar", "misión"]),
    aj(6, ("Es la tecla de interacción", -.3), ("o un botón del ratón|fin", .5),
       ["Se enciende en Opciones, Controles, y", "y se le asigna una tecla"], lineas=_FICHAS["p06"]["lineas"][:2]),
    E.ficha_e("SIN APUNTAR CON EL RATÓN", ["inv_misc_book_11", "trade_herbalism", "trade_mining"], ("Con ella hablas con el", -.2),
              ("sin apuntar con el ratón|fin", .6), ["hablas con el personaje más", "o sacas la hierba", "o la veta"],
              etiquetas=["personaje", "hierba", "veta"]),
    mg(M.grupos("TODOS POR EL MISMO OBJETO", [(1, "classicon_rogue", "otro", (255, 255, 255)), (1, "classicon_warrior", "otro", (255, 255, 255)),
                                              (1, "classicon_mage", "tú", (255, 209, 0)), (1, "classicon_hunter", "otro", (255, 255, 255))],
                ancho=900),
       ("Y en el megaservidor, donde", -.2), ("puede que lo agarres antes", -.3),
       [("Y en el megaservidor, donde", .2 * k) for k in range(4)], "mismo objeto", y=.50),
    rot(("puede que lo agarres antes", -.3), "Antes que otro jugador", sello="1", dur=2.9),
    rot(("Ponle al lado el despojar", -.2), "Y al lado: despojar automáticamente", sello="+", dur=4.0),
    post(6),
    # =========================================================== P05 · PEGA Y CURA (1332,5-1380 s)
    rot(("Número cinco, para sacerdotes, druidas", -.2), "Pegar y curar con el mismo botón", sello="5", dur=3.4),
] + filav(("para sacerdotes, druidas, paladines", -.2), [("ico_sacerdote", "Sacerdote", None),
                                                    ("ico_druida", "Druida", ("druidas, paladines y", -.2)),
                                                    ("ico_paladin", "Paladín", ("paladines y chamanes", -.2)),
                                                    ("ico_chaman", "Chamán", ("y chamanes: pegar", -.2))],
          y=.56, tam=240, dur=3.6, xs=(.12, .26, .40, .54)) + [
    mg(O.etiquetas("EL MISMO BOTÓN", F("o_sanacion_relampago"), "Según a quién tengas", ("ENEMIGO", "le pega"), ("ALIADO", "lo cura")),
       ("Con un enemigo seleccionado, el", -.2), ("el botón cura|fin", .6),
       ["Con un enemigo seleccionado, el", "Con un aliado seleccionado, o"], "pega o cura", y=.50),
    aj(5, ("Y si pones el ratón", -.3), ("al enemigo que tienes seleccionado|fin", .5), ["Y si pones el ratón"], ancho=1300),
] + filav(("Para el sacerdote: Sanación relámpago", -.2), [("o_sanacion_relampago", "Sanación relámpago", None),
                                                       ("o_punicion", "Punición", ("y Punición", -.2)),
                                                       ("o_rejuvenecimiento", "Rejuvenecimiento", ("Para el druida: Rejuvenecimiento", -.1)),
                                                       ("o_fuego_lunar", "Fuego lunar", ("y Fuego lunar", -.2))],
          y=.58, tam=260, dur=5.6, xs=(.12, .28, .56, .72)) + [
    E.ficha_e("UN BOTÓN, TRES COSAS", [F("o_punicion"), F("o_sanacion_relampago"), F("o_sanacion_relampago")],
              ("Un botón, tres cosas", -.2), ("quedarte mirando|fin", .4),
              [("Un botón, tres cosas", 0), ("Un botón, tres cosas", .5), ("Un botón, tres cosas", 1.0)],
              etiquetas=["pega", "cura", "al ratón"]),
    post(5),
    # =========================================================== P04 · EL CHAT VACÍO (1380-1442,5 s)
    rot(("Número cuatro, y aquí está", -.2), "El chat que se siente vacío", sello="4", dur=4.4),
    com(("aquí está la respuesta para", -.3), "UgwYoG6I_S0O159Nh7J4AaABAg", dur=4.6, tam=640),
    mg(M.capas("EL CHAT VA POR CAPA", "classicon_warrior", "classicon_mage", "CAPA VACÍA = CHAT VACÍO"),
       ("el chat general va por", -.3), ("Y muchos jugadores cuentan que", -.45),
       [("el chat general va por", 0), ("el chat general va por", 1.0), "Si tu capa está vacía", "tu chat también"], "chat por capa", y=.50),
    mg(M.chat([("[1. General] …", (150, 150, 160)), ("[2. Comercio] …", (150, 150, 160)), ("[4. Buscar grupo] …", (150, 150, 160))],
              "¿Alguien para mazmorra?", ancho=900),
       ("Y muchos jugadores cuentan que", -.3), ("y el de comercio, igual|fin", .8),
       ["Y muchos jugadores cuentan que", "que el de buscar grupo", "y el de comercio, igual", ("y el de comercio, igual|fin", .2)],
       "chat vacío", y=.52),
    tar(("Lo que sí existe es", -.2), "Buscar grupo", "inv_misc_spyglass_02",
        ["La herramienta que sí existe", dict(t="Corregida por Blizzard el 20 de noviembre", c=V), "No es un canal global"], dur=6.0),
    E.ficha_e("BUSCAR GRUPO", ["classicon_warrior", "inv_misc_spyglass_02", "inv_misc_note_02"], ("No te mete en una cola", -.2),
              ("y susurras para entrar|fin", .5), ["Publicas tu papel y la", "o miras los grupos que", "y susurras para entrar"],
              etiquetas=["tu papel", "los grupos", "susurras"]),
    aj(4, ("Y el ajuste escondido: en", -.3), ("a qué capa te mandan|fin", .6), ["Y el ajuste escondido: en"],
       lineas=_FICHAS["p04"]["lineas"][:1]),
    mg(M.consola("SU IDIOMA PREFERIDO", [("IDIOMA PREFERIDO", "FRANCÉS", M.ROJO, 0), ("SU CAPA", "FRANCESES", M.ROJO, 1),
                                         ("LO QUE HABÍA", "POCOS HISPANOS", M.ORO_T, 2)], ancho=1300),
       ("Un jugador lo tenía en", -.2), ("pocos hispanos en su capa|fin", .5),
       ["Un jugador lo tenía en", "el juego lo juntaba con", "Lo que había eran pocos"], "francés sin saberlo", y=.50),
    rot(("Ponlo en español, y tu", -.2), "Ponlo en español", sello="!", dur=4.0),
    post(4),
    # =========================================================== P03 · PÉGALE A LO DEL TANQUE (1442,5-1477,5 s)
    rot(("Número tres, para todos los", -.2), "Pégale a lo que le pega el tanque", sello="3", dur=4.0),
    pv(("a lo que le pega el tanque", -.3), "ico_guerrero", "El tanque", dur=3.6, x=.80, y=.46, tam=300),
    E.peg_e(("Cómo se pone el foco", -.2), "ico_calavera", "El foco: en el número 1", dur=3.4, x=.17, y=.60, tam=300),
    aj(3, ("Y luego, esta macro de", -.3), ("seleccionas el bicho que tiene el tanque|fin", .5), ["Y luego, esta macro de"]),
    pv(("ni rompes el control de", -.3), "o_polimorfia", "Su oveja, intacta", dur=3.4, x=.80, y=.46, tam=320),
    rot(("Y sirve igual en los", -.2), "También en los campos de batalla", sello="+", dur=3.6),
    post(3),
    # =========================================================== P02 · RATÓN, FOCO Y AUTOLANZAMIENTO (1477,5-1527,5 s)
    rot(("Número dos: todo lo de", -.2), "Macros de ratón sin escribir macros", sello="2", dur=4.0),
    aj(2, ("En Opciones, Combate, hay tres", -.3), ("y autolanzamiento|fin", .8),
       ["En Opciones, Combate, hay tres", "lanzamiento sobre el ratón, tecla"]),
    pv(("cualquier botón de tu barra", -.3), "o_rejuvenecimiento", "Cae bajo el ratón", dur=3.6, x=.17, y=.62),
    pv(("el brujo les pone sus", -.3), "ico_brujo", "Maldiciones sin cambiar de objetivo", dur=4.4, x=.80, y=.46, tam=320),
    mg(O.etiquetas("TECLA DE FOCO · MAYÚS", F("o_polimorfia"), "Mayús + hechizo", ("LIBRE", "va al foco"), ("YA ASIGNADA", "gana la otra"),
                   (0, "SI ESTÁ LIBRE")),
       ("Con la tecla de foco", -.2), ("gana la otra|fin", .6),
       ["cualquier hechizo va a tu foco", "si esa combinación ya tiene", "gana la otra"], "tecla de foco", y=.50),
    mg(X.opciones("SI NO LOS ENCUENTRAS", ["Esc › Opciones › Combate"], buscar="ratón", estilo="original", ancho=1240),
       ("Y si no encuentras los", -.3), ("en el buscador de opciones|fin", .5), [("Y si no encuentras los", 0)],
       "buscador ratón", y=.46),
    post(2),
    # =========================================================== P01 · EL FOCO (1527,5-1592,5 s)
    rot(("Y el número uno. Algo", -.2), "El foco", sello="1", dur=4.4),
    E.peg_e(("y que World of Warcraft Forever sí", -.2), "logo_wow_forever", "Forever sí lo trae", dur=3.6, x=.76, y=.46, tam=440),
] + filav(("El foco es un segundo", -.2), [(F("ico_calavera"), "Tu objetivo: la calavera", ("Tienes seleccionada la calavera", -.2)),
                                         ("o_polimorfia", "El foco: otro bicho", ("y además vigilas a otro", -.2))],
          y=.58, tam=300, dur=3.4, xs=(.14, .34)) + [
    mg(X.macro("PONER EL FOCO", ["/focus"], icono=F("ico_calavera"), estilo="original", ancho=1240),
       ("Se pone con una macro", -.3), ("lo quita|fin", .5), [("Se pone con una macro", .2), "Con un bicho seleccionado, lo"],
       "macro foco", y=.46),
    mg(X.macro("POLIMORFIA AL FOCO", ["#showtooltip", "/cast [@focus,harm,nodead][] Polimorfia"], icono=F("o_polimorfia"),
               estilo="madera", ancho=1300),
       ("Y la segunda macro: Polimorfia", -.3), ("cuánto le queda a tu oveja|fin", .3),
       ["Y la segunda macro: Polimorfia", "Le pones la oveja al"], "macro polimorfia", y=.46),
] + filav(("Lo mismo sirve para el", -.2), [("o_miedo", "Miedo del brujo", ("para el Miedo del brujo", -.2)),
                                          ("o_trampa_congelante", "Trampa congelante", ("la Trampa congelante del", -.2)),
                                          ("o_contrahechizo", "Una interrupción", ("o la interrupción de", -.2))],
          y=.58, tam=280, dur=3.2, xs=(.12, .29, .46)) + [
    tar(("Un jugador que lleva años", .2), "Lo que dice un jugador", "inv_misc_note_02",
        ["«El foco no existía en el original»", dict(t="«Traerlo a Forever fue una gran decisión»", c=V)], dur=6.0),
    mg(M.calendario("DICIEMBRE · LAS BANDAS", 4, 5, 6, [(5, 5, "ABREN LAS BANDAS", M.ROJO)]),
       ("Y el nueve de diciembre abren", -.3), ("antes de que se rompa|fin", .4),
       [("Y el nueve de diciembre abren", .3)], "9 de diciembre", y=.50),
    post(1),
    # =========================================================== CIERRE (1592,5-1633,75 s)
    rot(("Y esos son los treinta", -.2), "30 ajustes y macros", sello="30", dur=4.0),
    pv(("de la voz que no", -.3), "o_descarga_escarcha", "La voz que no te deja en paz", dur=3.4, x=.17, y=.62),
    pv(("al foco que el juego", -.3), "o_polimorfia", "al foco", dur=2.6, x=.80, y=.46, tam=320),
    mg(M.enlaces("TODAS EN LA DESCRIPCIÓN", [("inv_misc_note_02", "Las 30 macros y ajustes", "listas para copiar")]),
       ("Todas las macros están en", .3), ("Y si eres como José", -.3), [("Todas las macros están en", .4)], "enlaces cierre: las macros en la descripción", y=.42),
    com(("Y si eres como José", -.2), "Ugzp2DI242xZJr9n_fp4AaABAg", a=("este es para dejarlo abierto|fin", .5)),
    rot(("Cuéntame en los comentarios cuál", -.1), "¿Cuál no conocías? ¿Y tu macro secreta?", sello="?", dur=4.6),
    pv(("Y si tu tanque nunca", -.3), "ico_guerrero", "Tu tanque", dur=3.6, x=.80, y=.46, tam=300),
    pv(("ya sabes a quién mandárselo", -.3), "ico_sacerdote", "y tu sanador", dur=3.2, x=.17, y=.60, tam=300),
    rot(("Nos vemos en la próxima", 0), "Nos vemos en Azeroth", sello="!", dur=3.6),
]
# 30-nov: RECREACIONES de Flow (no hay clip limpio; escenas.md): imagen a cuadro entero, acercamiento lento y marca «RECREACIÓN»
_ROT_FLOW = []


def flow(slug, de, a, zoom=(1.0, 1.10)):
    r = os.path.join(_PEG, f"flow_{slug}.jpg")
    if not os.path.exists(r):
        return []
    _ROT_FLOW.append(dict(texto="RECREACIÓN", en=de, dur=3.0, tam=54, color="blanco", x=.86, y=.07))
    return [pant("flow_" + slug, de, a, zoom=zoom, ruta=r)]


FX += flow("alt_ranura", ("Y con Alt y clic", -.5), ("Sin abrir cinco bolsas|fin", .1), zoom=(1.0, 1.12))
FX += flow("gestor_brujo", ("El brujo, por ejemplo, ve cuánto", -.1), ("sin mirar la barra del bicho|fin", .1))
FX += flow("bengala", ("Cuando necesitas la Bengala", -.1), ("y ese medio segundo de menos cuenta|fin", .1), zoom=(1.0, 1.14))
FX = [d for x in FX for d in (x if isinstance(x, list) else [x])]
_TAR = [d for d in FX if "tarjeta" in d and "tipo" not in d]      # las fichas de interfaz (tar) van a APOYOS
FX = [d for d in FX if not ("tarjeta" in d and "tipo" not in d)]

ROTULOS = [   # solo para énfasis (regla del 30-sep: nada de subtítulos); colores de la paleta (amarillo/rojo/blanco)
    dict(texto="NO TENGO SUFICIENTE MANÁ", en="no tengo suficiente maná", a=("Lo pulsas otra vez", -.05), tam=90, color="rojo", y=.16),
    dict(texto="NO TENGO SUFICIENTE MANÁ", en="Lo pulsas otra vez", a=("y otra vez lo mismo", -.05), tam=100, color="rojo", y=.16),
    dict(texto="NO TENGO SUFICIENTE MANÁ", en="y otra vez lo mismo", dur=2.0, tam=112, color="rojo", y=.16),
    dict(texto="SIN ADD-ONS", en="Sin instalar ningún add-on", dur=2.6, tam=110, color="amarillo", y=.88),
    dict(texto="NADA JUEGA POR TI", en="Nada juega por ti", dur=2.6, tam=110, color="amarillo", y=.16),
    dict(texto="NO TENGO SUFICIENTE MANÁ", en="en letras rojas arriba de", dur=2.6, tam=80, color="rojo", y=.12),
    dict(texto="SOLO SE CALLA LA VOZ", en=("Solo se calla la voz", .2), dur=2.4, tam=100, color="amarillo", y=.16),
    dict(texto="SE APAGA", en="la varita se apaga", dur=2.2, tam=130, color="rojo", y=.16),
    dict(texto="LAS GUÍAS NO SIEMPRE VAN AL DÍA", en="Porque las guías no siempre", dur=3.0, tam=80, color="rojo", y=.16),
    dict(texto="9 DE DICIEMBRE", en="Y para las bandas del nueve", dur=3.0, tam=130, color="amarillo", y=.16),
    dict(texto="UNA BARRA LLENA ENGAÑA", en="y una barra llena engaña", dur=2.6, tam=100, color="rojo", y=.16),
    dict(texto="MÁS PAUSADO", en="Ricardo, hoy va más pausado", dur=2.4, tam=130, color="amarillo", y=.86),
    dict(texto="LA CULPA ES DEL MENÚ", en="la culpa ya es del", dur=2.8, tam=110, color="amarillo", y=.86),
    dict(texto="CASI NADIE LO CONOCE", en="y este casi nadie lo", dur=2.4, tam=100, color="amarillo", y=.16),
    dict(texto="ALT + CLIC", en="Y con Alt y clic", dur=2.4, tam=140, color="amarillo", y=.16),
    dict(texto="VALE ORO", en="esto vale oro", dur=2.4, tam=150, color="amarillo", y=.16),
    dict(texto="DANIEL, AQUÍ ESTÁS", en="Daniel, aquí estás", dur=2.6, tam=110, color="amarillo", y=.80),
    dict(texto="GRACIAS, JESÚS", en="Jesús, gracias por dejarnos", dur=2.8, tam=120, color="amarillo", y=.16),
    dict(texto="SUSCRÍBETE", en="suscríbete, que los mejores", dur=3.0, tam=150, color="amarillo", y=.16),
    dict(texto="Y TÚ, SANGRANDO", en="Y tú te quedas sangrando", dur=2.6, tam=120, color="rojo", y=.16),
    dict(texto="TE LA REGRESA", en="el juego te la regresa", dur=2.4, tam=130, color="rojo", y=.16),
    dict(texto="3 EN 1", en="Con esta macro son uno", dur=2.6, tam=130, color="amarillo", y=.87),
    dict(texto="TIENES RAZÓN", en="Tienes razón, Luisito", dur=2.6, tam=140, color="amarillo", y=.16),
    dict(texto="6 SEGUNDOS", en="Y si pasan seis segundos", dur=2.4, tam=110, color="amarillo", y=.90),
    dict(texto="ESCONDIDO", en="y este es de los escondidos", dur=2.4, tam=140, color="amarillo", y=.16),
    dict(texto="EL HECHIZO NO SALE", en="y el hechizo no sale", dur=2.4, tam=110, color="rojo", y=.90),
    dict(texto="NO EN LOS DE CURAR", en="no la pongas en tus", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="NO LE FALTA RAZÓN", en="No le falta razón", dur=2.4, tam=110, color="amarillo", y=.86),
    dict(texto="PARA TI, FELIPE", en=("Felipe, este video es para", .5), dur=2.6, tam=120, color="amarillo", y=.16),
    dict(texto="PÁNICO", en="es la del pánico", dur=2.4, tam=150, color="rojo", y=.16),
    dict(texto="CAMPEROS NO INCLUIDOS", en="no traía a los camperos", dur=2.8, tam=110, color="amarillo", y=.16),
    dict(texto="PULSA TODO LO QUE QUIERAS", en="Así puedes pulsar todo lo", dur=2.6, tam=90, color="amarillo", y=.16),
    dict(texto="NO ES PARA SIEMPRE", en="Y esa elección no es", dur=2.4, tam=110, color="amarillo", y=.16),
    dict(texto="CÍRCULO + CLIC", en="te pone un círculo en", dur=2.4, tam=120, color="rojo", y=.16),
    dict(texto="TE RODEAN, TE MATAN", en="si te rodean los bichos", dur=2.6, tam=110, color="rojo", y=.16),
    dict(texto="CINE ABSOLUTO", en="cine absoluto", dur=2.4, tam=140, color="amarillo", y=.16),
    dict(texto="SIN CANAL GLOBAL", en="Blizzard no ha anunciado un", dur=2.8, tam=120, color="rojo", y=.16),
    dict(texto="EN EL NÚMERO 1", en="te lo cuento en el", dur=2.4, tam=120, color="amarillo", y=.16),
    dict(texto="UNA BENDICIÓN", en="Un jugador lo llama una", dur=2.6, tam=120, color="amarillo", y=.16),
    dict(texto="EL FOCO", en="sí trae: el foco", dur=2.6, tam=170, color="amarillo", y=.16),
    dict(texto="SUSCRÍBETE", en="suscríbete y compártelo con tu", dur=3.0, tam=150, color="amarillo", y=.16),
] + _ROT_FLOW
SFX = {}
# R17 (si la voz nombra un sonido, se oye): la voz de ERROR del juego («Not enough rage, need more rage. It's too far away»,
# YouTube IYozQuOUovo 0-5,2 s, audio del cliente) en la pausa "post" del p30, con la voz callada, mientras la ficha apaga la casilla.
PISTAS = [dict(sfx="err_ira_es", en=("tus oídos te lo agradecen|fin", 0.25), vol=1.0, voz=True)]

APOYOS = [
    tar("Una rama de talentos escrita", "Rama de talentos de una guía", "inv_misc_book_09",
        ["Escrita antes del último ajuste", dict(t="Puede estar desfasada", c=RJ), dict(t="El coach mira la versión de hoy", c=V)], dur=5.6),
] + _TAR + _TIPS
