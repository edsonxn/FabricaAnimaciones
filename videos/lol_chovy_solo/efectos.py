# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «CHOVY se quedó SOLO» (documental polémico, 30-nov-2026). El FX `video` cubre TODO el video: VOD oficial de la
final de Worlds 2026 (medios/_fuente/f_<segundo>.mp4 = tramo del VOD fFlOTEiQ9x0 desde ese segundo; tiempos en
investigacion/vod_final.md), videos oficiales (HLE #1-#3, «2027 Gen.G» de Chovy, highlights de Mundiales pasados) y las escenas MG
del kit docu LoL pre-renderizadas (mg_chovy.py → medios/_fuente/mg_<id>.mp4; sus marcas salen de aquí → mg_tiempos.json).
Helpers copiados de videos/tl_josedeodo/efectos.py. La narración original suena donde la voz calla (AUD_VIVOS → vivos_audio.py).
    python fab.py lol_chovy_solo fx --seco | fx | fx hoja
"""
import json as _json
import os
import re as _re
import sys
import unicodedata as _ud

import mg_lol as L

_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, "..", "..", "nucleo"))
import peg_estilos as PE  # noqa: E402

ICO = os.path.join(_D, "iconos")


def EQ(cod):
    for ext in (".png", ".webp"):
        p = os.path.join(ICO, "equipos", cod + ext)
        if os.path.exists(p):
            return p
    return os.path.join(ICO, "equipos", cod + ".png")


def JUG(n):
    return os.path.join(_D, "pegatinas", "jugadores", n + ".png")


def fuente(n):
    return os.path.join(_D, "medios", "_fuente", f"{n}.mp4")


def J(n, de, a, desde, vel=1.0, **kw):
    return dict(tipo="video", de=de, a=a, ruta=fuente(n), desde=desde, vel=vel, nombre=f"{n} {desde:.1f} x{vel:g}", **kw)


def V(seg_vod, de, a, en=None, **kw):
    """VOD de la final: el segundo `seg_vod` del VOD cae en el instante `en` del video (por omisión, en `de`)."""
    base = max(int(k[2:]) for k in TRAMOS if int(k[2:]) <= seg_vod - ((en or de) - de))
    desde = seg_vod - ((en if en is not None else de) - de) - base
    return J(f"f_{base}", de, a, desde, 1.0, **kw)


TRAMOS = {f"f_{s}": s for s in (15838, 16365, 17930, 18140, 20108, 22630, 22960, 24798, 25758, 26030, 26355, 26740, 28895, 29688, 30650,
                                30775, 31950, 32110)}


def mg(fn, de, a, marcas=(), x=.5, y=.45, nombre="MG"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.3, nombre=nombre, ver=2.0)


def tar(de, a, titulo, sub=None, color="oro", logo=None, icono=None, dato=None, x=.72, y=.8, tam=56):
    return mg(L.tarjeta(titulo, sub, color, logo=logo and EQ(logo), icono=icono and os.path.join(ICO, icono + ".png"), dato=dato,
                        tam=tam), de, a, x=x, y=y, nombre="tarjeta " + titulo)


def COM(cid):
    return os.path.join(_D, "pegatinas", f"com_{cid}.png")


def com(en, cid, dur, x=.5, y=.42, tam=1000):
    """captura del comentario REAL (texto exacto, nucleo/comentarios.py)"""
    return mg(L.pegatina(COM(cid), None, "oro", tam=tam), en, en + dur, (), x=x, y=y, nombre="comentario " + cid[:8])


def cam(en, jug, nombre=None, dur=3.0, x=.09, y=.3, tam=210):
    return dict(tipo="mg", fn=PE.camafeo(JUG(jug), nombre or jug, tam, (.5, .3, 1.5), tema="gaming"), en=en, dur=dur, x=x, y=y,
                sale=.3, nombre="pegatina " + (nombre or jug), ver=1.0)


def sil(en, jug, nombre=None, sub=None, dur=4.5, lado="izq", alto=640):
    fn = PE.silueta(JUG(jug), nombre, sub, alto=alto, encuadre=(0, 1), lado=lado, tema="gaming")
    x, y = PE.pos_silueta(fn, lado)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + jug, ver=1.2)


def banda(en, jug, nombre, sub, dur=4.0, y=.5, lado="der"):
    return dict(tipo="mg", fn=PE.banda(JUG(jug), nombre, sub, (.5, .36, 1.3), lado=lado, tema="gaming"), en=en, dur=dur, x=.5, y=y,
                sale=.35, nombre="pegatina " + jug, ver=1.2)


# ───────────────────────────────────────── anclas a la VOZ (timeline.json) ─────────────────────────────────────────────────
_TL = _json.load(open(os.path.join(_D, "timeline.json"), encoding="utf-8"))
_FR = {f["key"]: f for e in _TL["escenas"] for f in e["frases"]}
_ES = {e["id"]: e for e in _TL["escenas"]}


def _n(s):
    s = _ud.normalize("NFD", s.lower())
    return _re.sub(r"[^a-z0-9]", "", "".join(c for c in s if _ud.category(c) != "Mn"))


def T0(k):
    return _FR[k]["t0"]


def T1(k):
    return _FR[k]["t1"]


def W(k, palabra, n=0, fin=False):
    p = _n(palabra)
    hits = [w for w in _FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no encuentro «{palabra}» ({n}) en: {' '.join(w['w'] for w in _FR[k]['words'])}")
    return hits[n]["e" if fin else "s"]


def ES(i):
    return _ES[i]["t0"], _ES[i]["t1"]


# ───────────────────────────────────────── escenas MG pre-renderizadas ──────────────────────────────────────────────────────
MGS = {}


def MG(nombre, fn, ini, hasta, **marcas):
    """registra la escena MG `nombre` (empieza en el instante `ini` del video y dura hasta `fin`); marcas en tiempo ABSOLUTO del
    video (números o listas) → relativas al clip en mg_tiempos.json"""
    rel = {k: (v if k == "col" else [round(x - ini, 2) for x in v] if isinstance(v, (list, tuple)) and v and isinstance(v[0], (int, float))
               else round(v - ini, 2) if isinstance(v, (int, float)) else v) for k, v in marcas.items()}
    MGS[nombre] = dict(fn=fn, dur=round(hasta - ini + .2, 2), ini=round(ini, 2), **rel)


def M(nombre, de, a):
    """tramo [de, a) de la escena MG ya registrada"""
    return J(f"mg_{nombre}", de, a, de - MGS[nombre]["ini"], 1.0)


FX = []
AUD_VIVOS = []          # (escena, fuente, segundo inicial, e0, f0) → vivos_audio.py
C = {"gracias": ["Ugy7xJwM6CLuTPsLLid4AaABAg", "Ugyb1O7bslh_04efIcx4AaABAg", "UgwxjbSBA9EWgHzuCs54AaABAg.AdQcWItnjkBAdRvxqO6dB8",
                 "Ugy9606X8BR9bQyc3tB4AaABAg.AdPgknb0_iMAdQCuVqFC6Y"],
     "whholf": "UgychphDbslxFnP_L7V4AaABAg", "trevol": "UgwY-Rxdq_nOz2eaHGx4AaABAg.AdPWQdprT-JAdS5ZNOeph5",
     "techno": "UgyHfLz0bufLsqSPYbd4AaABAg", "luffy": "UgwxjbSBA9EWgHzuCs54AaABAg",
     "shak": "UgxMvhg8912LENxGqch4AaABAg"}

# ── GANCHO (0-18,5): asedio final del G4 y el nexo cae justo después de «Y la pierde»; la narración original en el post ──
e0, e1 = ES("gancho")
t_pierde = W("gancho_0", "pierde", fin=True)
FX += [V(30698, e0, e1, en=t_pierde + .35),
       tar(.4, 5.5, "WORLDS 2026 · LA FINAL", "Gen.G vs Bilibili Gaming", "oro", logo="GEN", x=.74, y=.16, tam=40),
       cam(W("gancho_0", "Chovy"), "Chovy", "CHOVY", dur=4.0, x=.1, y=.3)]

# ── GANCHO 2 (18,5-48,5) ──
k = "gancho2_0"
FX += [V(30724, ES("gancho2")[0], W(k, "Kiin") - .1),                                         # Gen.G se levanta: Chovy de espaldas
       tar(ES("gancho2")[0] + .3, W(k, "Kiin") - .2, "CHOVY", "da la mano a Bilibili", "oro", logo="GEN", x=.74, y=.82, tam=44),
       J("N1TUH8nlQYA", W(k, "Kiin") - .1, W(k, "semana") - .1, 128.6),
       J("HC1UHGlhjt0", W(k, "semana") - .1, T0("gancho2_1"), 108.4),
       tar(W(k, "camiseta"), T0("gancho2_1"), "HANWHA LIFE ESPORTS", "Kiin y Canyon, 2027", (255, 132, 28), logo="HLE", x=.74, y=.82, tam=44)]
MG("caso", "caso", T0("gancho2_1") - .4, T0("gancho2_2"), pregunta=W("gancho2_1", "mejor"), vod=["f_18140", 8.0])
FX += [M("caso", T0("gancho2_1") - .4, T0("gancho2_2"))]
k = "gancho2_2"
FX += [J("uhsuWEQOVPo", T0(k), W(k, "final"), 900.0),
       V(22676, W(k, "final"), W(k, "dijo")),
       J("wnA5aFbgRZM", W(k, "dijo"), W(k, "equipo"), 60.0),
       tar(W(k, "dijo") + .2, W(k, "equipo"), "OFFICIAL CHOVY", "su canal de YouTube", "oro", x=.74, y=.82, tam=40),
       J("HC1UHGlhjt0", W(k, "equipo"), ES("gancho2")[1], 20.0)]

# ── FRIOVY (48,5-60): el comentario de Whholf → expediente del acusado ──
k = "friovy_0"
MG("expediente", "expediente", W(k, "aqui") - .2, ES("friovy")[1], sello=W(k, "acusado"))
FX += [V(26360, ES("friovy")[0], W(k, "aqui") - .2),
       com(W(k, "Whholf") - .3, C["whholf"], W(k, "aqui") - W(k, "Whholf") + .1, y=.45),
       M("expediente", W(k, "aqui") - .2, ES("friovy")[1])]

# ── ACUSACIÓN (60-83): vitrina del palmarés; el «MVP ×5» sobre el VOD ──
k0, k1 = "acusacion_0", "acusacion_1"
MG("vitrina", "vitrina", ES("acusacion")[0], ES("acusacion")[1],
   items=[W(k0, "Seis"), W(k0, "MSI"), W(k0, "Copa"), W(k0, "medalla"), W(k1, "Cinco")], mundial=W(k1, "Mundial"))
FX += [M("vitrina", ES("acusacion")[0], T0(k1) - .3),
       V(18148, T0(k1) - .3, W(k1, "Pero") - .1),
       tar(T0(k1), W(k1, "Pero") - .2, "MVP DE TEMPORADA ×5", "Liga de Corea", "oro", logo="GEN", x=.74, y=.82, tam=44),
       M("vitrina", W(k1, "Pero") - .1, ES("acusacion")[1])]

# ── 8 MUNDIALES (83-131,5): la línea con los verdugos + clips reales de esas series ──
a = ES("mundiales")
k1, k2, k3 = "mundiales_1", "mundiales_2", "mundiales_3"
anios = [W(k1, "2019"), W(k1, "2020"), W(k2, "2021"), W(k2, "2022"), W(k2, "2023"), W(k3, "2024"), W(k3, "2025"), W(k3, "intentos") + 1.2]
MG("linea", "linea", a[0], a[1], anios=anios, canyon=W(k1, "jungla") - anios[1])
ins = [(W(k1, "Invictus"), W(k1, "cuartos", fin=True) + .4, "uhsuWEQOVPo", 1500.0, "WORLDS 2019 · CUARTOS", "Invictus Gaming 3-1 Griffin", "IG"),
       (W(k2, "DRX"), W(k2, "campeon", fin=True) + .3, "fA1l5faIMmo", 95.0, "WORLDS 2022 · SEMIFINAL", "DRX 3-1 Gen.G", None),
       (W(k3, "T1"), W(k3, "semifinales", fin=True) + .3, "TOqYSo5vv8s", 700.0, "WORLDS 2024 · SEMIFINAL", "T1 3-1 Gen.G", "T1"),
       (W(k3, "KT"), W(k3, "semifinales", 1, fin=True) + .3, "6CfehfjPdVM", 2400.0, "WORLDS 2025 · SEMIFINAL", "KT Rolster 3-1 Gen.G", "KT")]
t = a[0]
for de, hasta, src, desde, tit, sub, logo in ins:
    FX += [M("linea", t, de), J(src, de, hasta, desde), tar(de + .2, hasta, tit, sub, "rojo", logo=logo, x=.74, y=.82, tam=42)]
    t = hasta
FX += [M("linea", t, a[1])]

# ── GRACIAS (131,5-164): el video de Chovy y el muro de comentarios ──
k0, k1, k2 = "gracias_0", "gracias_1", "gracias_2"
MG("muro", "muro", W(k0, "Paco") - .3, T0(k2), coms=[W(k0, "Paco"), W(k1, "MarcheToys"), W(k1, "Noizylol"), W(k1, "MarmoLimitSky")])
FX += [J("wnA5aFbgRZM", ES("gracias")[0], W(k0, "Paco") - .3, 120.0),
       M("muro", W(k0, "Paco") - .3, T0(k2)),
       V(26362, T0(k2), ES("gracias")[1]),
       cam(W(k2, "acusado"), "Chovy", "CHOVY", dur=3.6, x=.1, y=.3)]

# ── EL CAMINO 2026 (164-201) ──
k0, k1, k2 = "camino_0", "camino_1", "camino_2"
MG("camino", "camino", ES("camino")[0], T0(k2), etapas=[W(k0, "suiza"), W(k1, "cuartos"), W(k1, "semifinales"), W(k1, "cien") + 1.2],
   cien=W(k1, "partida"), revancha=W(k1, "mismo"))
MG("cita_chovy0", "cita", T0(k2) - .3, ES("camino")[1], quien="Chovy",
   texto="No hubo un solo Mundial en el que jugara solo para disfrutar.", pie="CHOVY · ANTES DE LA FINAL")
FX += [M("camino", ES("camino")[0], T0(k2) - .3), M("cita_chovy0", T0(k2) - .3, W(k2, "Esta") - .1),
       V(15845, W(k2, "Esta") - .1, ES("camino")[1])]

# ── LA FINAL (201-251,5): carta por partida + el momento real de cada una ──
f0, f1, f2, f3, f4 = (f"final_{i}" for i in range(5))
MG("cartas", "cartas", ES("final")[0], T0(f4), cartas=[W(f0, "Primera"), W(f1, "Segunda"), W(f2, "Tercera"), W(f3, "cuarta")],
   baron=W(f3, "Baron"))
FX += [V(15845, ES("final")[0], T0(f0) - .1),                                                 # «Here we go. Game one…»
       M("cartas", T0(f0) - .1, W(f0, "Syndra", fin=True) + .3),
       V(17966, W(f0, "Syndra", fin=True) + .3, W(f0, "Gen", fin=True), en=W(f0, "pelea")),     # «Gen G yet again. Slam that fight»
       V(18153, W(f0, "Gen", fin=True), T0(f1), en=W(f0, "Gen", fin=True) + .6),             # Syndra: «Scatter the weak»
       M("cartas", T0(f1), W(f1, "Orianna", fin=True) + .2),
       V(22683, W(f1, "Orianna", fin=True) + .2, W(f1, "pierde") - .6, en=W(f1, "roba")),     # Canyon roba el ancestral
       V(22989, W(f1, "pierde") - .6, T0(f2), en=W(f1, "pierde")),                            # Bin mata a Chovy
       M("cartas", T0(f2), W(f2, "Annie", fin=True) + .2),
       V(26761, W(f2, "Annie", fin=True) + .2, T0(f3), en=W(f2, "veinte")),                    # Knight remata
       M("cartas", T0(f3), W(f3, "Akali", fin=True) + .3),
       V(29711, W(f3, "Akali", fin=True) + .3, T0(f4), en=W(f3, "tres")),                      # «BLG take the fight. Three to one»
       V(30783, T0(f4), ES("final")[1]),                                                      # levantan la copa
       tar(T0(f4) + .3, ES("final")[1], "BILIBILI GAMING", "Campeón del mundo 2026", "rojo", logo="BLG", x=.74, y=.82, tam=46),
       tar(W(f4, "eliminó"), ES("final")[1], "ELIMINÓ A LOS 4 COREANOS", "HLE · Dplus KIA · T1 · Gen.G", "oro", x=.26, y=.16, tam=36)]

# ── KNIGHT (251,5-291) ──
k0, k1, k2, k3 = (f"knight_{i}" for i in range(4))
MG("vs", "vs", T0(k1) - .3, T1(k1) + .4, mvp=T0(k1), filas=[W(k1, "trece"), W(k1, "murio"), W(k1, "cuarenta"), W(k1, "dieciocho") + .9])
MG("cita_knight", "cita", T0(k2) - .2, W(k2, "Gracias") - .2, quien="Knight",
   texto="Tras un minuto de línea contra Chovy, les dije a mis compañeros que ganaríamos fácil.", pie="KNIGHT · EN SU DIRECTO",
   col=[232, 64, 87])
FX += [V(31972, ES("knight")[0], T0(k1) - .3, en=W(k0, "Knight")),
       M("vs", T0(k1) - .3, T1(k1) + .4),
       M("cita_knight", T1(k1) + .4, W(k2, "Gracias") - .2),
       V(26360, W(k2, "Gracias") - .2, T0(k3) - .1),
       com(W(k2, "Gracias"), C["trevol"], T0(k3) - W(k2, "Gracias"), y=.45),
       V(22642, T0(k3) - .1, ES("knight")[1], en=W(k3, "Viper")),                              # «Viper with a massive snipe… kills Chovy»
       banda(W(k3, "Viper"), "Viper", "VIPER", "Griffin 2018-2019 · compañero de Chovy", dur=ES("knight")[1] - W(k3, "Viper") - .2)]

# ── CRÍTICAS (291-328): cada comentario sobre un tramo del VOD ──
k0, k1, k2 = "criticas_0", "criticas_1", "criticas_2"
FX += [V(26036, ES("criticas")[0], T0(k1) - .2), com(W(k0, "Luffy") - .2, C["luffy"], W(k0, "Luffy", 1) - W(k0, "Luffy") + .4),
       V(20108, T0(k1) - .2, T0(k2) - .2), com(W(k1, "Techno") - .2, C["techno"], W(k1, "Techno", 1) - W(k1, "Techno") + .4, tam=1150),
       V(24800, T0(k2) - .2, ES("criticas")[1]), com(W(k2, "Shaksword") - .2, C["shak"], W(k2, "Shaksword", 1) - W(k2, "Shaksword") + .4)]

# ── LA DEFENSA (328-371,5): sus palabras, las de su entrenador y las de Ruler ──
d0, d1, d2, d3 = (f"defensa_{i}" for i in range(4))
MG("cita_chovy1", "cita", ES("defensa")[0], T0(d1) - .2, quien="Chovy",
   texto="Quedar subcampeón decepciona, pero mi confianza en que podemos hacerlo mejor no ha cambiado.", pie="CHOVY · TRAS LA FINAL")
MG("cita_chovy2", "cita", T0(d1) - .2, W(d1, "Su") - .2, quien="Chovy",
   texto="En la selección no pudimos ejecutar lo que habíamos decidido.", pie="CHOVY · TRAS LA FINAL")
MG("cita_ruler", "cita", T0(d2) - .2, T0(d3) - .2, quien="Ruler",
   texto="Lo siento por mis compañeros, por no haberlos guiado en la dirección correcta.", pie="RULER · TRAS LA FINAL")
MG("cita_chovy3", "cita", W(d3, "Pero") - .2, ES("defensa")[1], quien="Chovy",
   texto="Que el equipo juegue mal no puede ser excusa para que yo juegue mal.", pie="CHOVY · EN SU DIRECTO", col=[10, 200, 185])
FX += [M("cita_chovy1", ES("defensa")[0], T0(d1) - .2), M("cita_chovy2", T0(d1) - .2, W(d1, "Su") - .2),
       V(22972, W(d1, "Su") - .2, T0(d2) - .2, en=W(d1, "Su")),
       tar(W(d1, "entrenador"), T0(d2) - .3, "ENTRENADOR DE GEN.G", "«Debimos elegir mejor en el lado de arriba»", "oro", logo="GEN",
           x=.7, y=.82, tam=40),
       M("cita_ruler", T0(d2) - .2, T0(d3) - .2),
       V(26372, T0(d3) - .2, W(d3, "Pero") - .2),
       tar(T0(d3), W(d3, "Pero") - .3, "EN SU DIRECTO", "«Ganar es más cuestión de suerte»", "oro", x=.72, y=.82, tam=40),
       M("cita_chovy3", W(d3, "Pero") - .2, ES("defensa")[1])]

# ── SOLO (371,5-418): fin de contrato, los anuncios oficiales de HLE y la nueva HLE ──
s0, s1, s2, s3 = (f"solo_{i}" for i in range(4))
MG("contratos", "traspaso", ES("solo")[0], W(s0, "Tres") - .1, fin=W(s0, "contratos"), canyon=999, kiin=999, career=999,
   kicker="GEN.G · 16 DE NOVIEMBRE")
MG("traspaso", "traspaso", T0(s2) - .4, T1(s2) + .4, fin=-1, canyon=T0(s2), kiin=T0(s2) + 1.4, career=T0(s2) + 2.8)
MG("hle", "traspaso", T1(s2) + .4, ES("solo")[1], fila=T0(s3), guma=W(s3, "Gumayusi"))
FX += [M("contratos", ES("solo")[0], W(s0, "Tres") - .1),
       V(17961, W(s0, "Tres") - .1, T0(s1) - .2),
       tar(W(s0, "racha"), T0(s1) - .3, "27 VICTORIAS SEGUIDAS", "Gen.G 2025", "oro", logo="GEN", x=.74, y=.82, tam=42),
       J("N1TUH8nlQYA", T0(s1) - .2, W(s1, "Kiin") - .1, 128.4),
       tar(T0(s1), W(s1, "Kiin") - .2, "HLE OFFICIAL #1", "24 nov · Canyon", (255, 132, 28), logo="HLE", x=.74, y=.82, tam=40),
       J("HC1UHGlhjt0", W(s1, "Kiin") - .1, W(s1, "Career") - .3, 107.6),
       tar(W(s1, "Kiin"), W(s1, "Career") - .4, "HLE OFFICIAL #2", "26 nov · Kiin", (255, 132, 28), logo="HLE", x=.74, y=.82, tam=40),
       J("M33sXEAWC1Y", W(s1, "Career") - .3, T0(s2) - .4, 111.6),
       tar(W(s1, "Career"), T0(s2) - .5, "HLE OFFICIAL #3", "28 nov · Career", (255, 132, 28), logo="HLE", x=.74, y=.82, tam=40),
       M("traspaso", T0(s2) - .4, T1(s2) + .4),
       tar(W(s2, "2020"), T1(s2) + .3, "WORLDS 2020 · CUARTOS", "DAMWON 3-0 DRX · Canyon en la jungla", "rojo", x=.5, y=.9, tam=38),
       M("hle", T1(s2) + .4, ES("solo")[1])]

# ── EL NUEVO GEN.G (418-454,5) ──
n0, n1, n2 = "nuevo_0", "nuevo_1", "nuevo_2"
MG("plantilla", "plantilla", ES("nuevo")[0], ES("nuevo")[1], sale=W(n0, "reemplazos"), nuevos=[W(n0, "Siwoo"), W(n0, "Sharvel"), W(n0, "Cloud")],
   quedan=W(n1, "quedan"), contrato=W(n2, "contrato"))
FX += [M("plantilla", ES("nuevo")[0], W(n1, "Chovy", 1) - .2),
       J("wnA5aFbgRZM", W(n1, "Chovy", 1) - .2, T0(n2) - .2, 338.0),
       tar(W(n1, "titulo"), T0(n2) - .3, "«2027 Gen.G»", "Official Chovy · 27 nov", "oro", logo="GEN", x=.74, y=.82, tam=44),
       M("plantilla", T0(n2) - .2, ES("nuevo")[1])]

# ── VEREDICTO (454,5-496) y CIERRE (496-512) ──
v0, v1, v2, v3 = (f"veredicto_{i}" for i in range(4))
MG("veredicto", "veredicto", ES("veredicto")[0], ES("cierre")[1], vod=["f_30650", 75.0], favor=W(v0, "favor"),
   contra=W(v1, "diecisiete"), decide=W(v2, "2027"), jurado=W("cierre_0", "jurado"))
FX += [M("veredicto", ES("veredicto")[0], W(v0, "llego") - .1),
       V(18158, W(v0, "llego") - .1, T0(v1) - .2, en=W(v0, "primera", 1)),                     # G1: «Game one win. Gen G»
       V(22989, T0(v1) - .2, W(v1, "mid") - .2, en=W(v1, "murio")),
       M("veredicto", W(v1, "mid") - .2, T0(v2) - .2),
       V(30783, T0(v2) - .2, W(v2, "defensa") - .2),
       M("veredicto", W(v2, "defensa") - .2, T0(v3) - .2),
       V(26362, T0(v3) - .2, ES("veredicto")[1]),
       cam(W(v3, "Friovy"), "Chovy", "FRIOVY", dur=3.0, x=.1, y=.3),
       M("veredicto", ES("cierre")[0], T0("cierre_1") + 1.5),
       J("wnA5aFbgRZM", T0("cierre_1") + 1.5, ES("cierre")[1], 300.0)]

# ── pegatinas de quien la voz nombra sobre el VOD/clips (chequeo 30-nov: densidad de pegatinas 0,5/min contra 2,5 del canal) ──
k = "gancho2_0"
FX += [cam(W(k, "Kiin"), "Kiin", "KIIN", dur=2.6, x=.09, y=.3), cam(W(k, "Canyon"), "Canyon", "CANYON", dur=2.4, x=.09, y=.62)]
for fr, camp, n in (("final_0", "Syndra", "PARTIDA 1"), ("final_1", "Orianna", "PARTIDA 2"), ("final_2", "Annie", "PARTIDA 3"),
                    ("final_3", "Akali", "PARTIDA 4")):
    t_ = W(fr, camp, fin=True) + .4
    FX += [tar(t_, min(t_ + 3.2, T1(fr)), "CHOVY · " + camp.upper(), n + " DE LA FINAL", "oro", icono=camp, x=.24, y=.16, tam=38)]
FX += [sil(W("knight_0", "Knight"), "Knight", "KNIGHT", "MVP DE LA FINAL · BILIBILI", dur=T0("knight_1") - W("knight_0", "Knight") - .4,
           lado="der"),
       cam(W("solo_1", "Career"), "Career", "CAREER", dur=2.4, x=.09, y=.3)]

# ── mg_tiempos.json para mg_chovy.py (solo si cambió) ──
_p = os.path.join(_D, "mg_tiempos.json")
_t = _json.dumps(MGS, ensure_ascii=False, indent=1)
if not os.path.exists(_p) or open(_p, encoding="utf-8").read() != _t:
    open(_p, "w", encoding="utf-8").write(_t)

# narración ORIGINAL donde la voz calla y el VOD de la final corre (≥ 1,2 s): vivos_audio.py la corta de aquí
_pal = sorted((w["s"], w["e"]) for f_ in _FR.values() for w in f_["words"])
_ya = []
for p, q in [(0.0, _pal[0][0])] + [(u[1], v[0]) for u, v in zip(_pal, _pal[1:]) if v[0] - u[1] >= 1.2] + [(_pal[-1][1], _TL["total"])]:
    for f_ in FX:
        if f_.get("tipo") != "video" or os.path.basename(f_["ruta"]).startswith("mg_"):
            continue
        u, v = max(p, f_["de"]), min(q, f_["a"])
        if v - u >= .8 and not any(u < y and x < v for x, y in _ya):
            AUD_VIVOS.append((next(e["id"] for e in _TL["escenas"] if e["t0"] <= u < e["t1"]), f_["ruta"],
                              round(f_["desde"] + u - f_["de"], 3), round(u, 3), round(v, 3)))
            _ya.append((u, v))
AUD_VIVOS.sort(key=lambda x: x[3])
if __name__ != "__main__":
    _p = os.path.join(_D, "investigacion", "vivos.json")
    _t = _json.dumps(AUD_VIVOS, ensure_ascii=False, indent=0)
    if not os.path.exists(_p) or open(_p, encoding="utf-8").read() != _t:
        open(_p, "w", encoding="utf-8").write(_t)

ROTULOS = []
SFX = {}
_entra = sorted({e.get("de", e.get("en", 0)) for e in FX if e.get("tipo") == "mg"})
_mg = sorted({v["ini"] for v in MGS.values()})


def _abs(nombre, *claves):
    """marcas de una escena MG en tiempo absoluto del video (para los SFX)"""
    m = MGS[nombre]
    out = []
    for c in claves:
        v = m.get(c)
        out += [m["ini"] + x for x in (v if isinstance(v, list) else [v]) if isinstance(x, (int, float)) and 0 <= x < m["dur"]]
    return out
PISTAS = ([dict(sfx="whoosh", en=0.1, vol=.6), dict(sfx="golpe", en=0.3, vol=.7)]
          + [dict(sfx="whoosh2", en=t, vol=.22) for t in _entra]
          + [dict(sfx="whoosh", en=t, vol=.35) for t in _mg]
          + [dict(sfx="golpe", en=t, vol=.5) for t in _abs("expediente", "sello") + _abs("veredicto", "decide", "jurado")]
          + [dict(sfx="pop", en=t, vol=.3) for t in _abs("muro", "coms") + _abs("vitrina", "items") + _abs("plantilla", "nuevos")]
          + [dict(sfx="whoosh2", en=t, vol=.3) for t in _abs("cartas", "cartas")]
          + [dict(sfx="clic", en=t, vol=.4) for t in _abs("linea", "anios")])
