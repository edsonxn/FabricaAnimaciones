# -*- coding: utf-8 -*-
"""EFECTOS de nfl_philly_special (Snap Theory, §C14). Capa de MG del kit nuevo `nucleo/mg_nfl.py` sobre las tomas del Atlas NFL
(Gavilán: atlas/tomas/_lista.json → atlas/render/<T>.mp4) y el B-roll 3D del estadio (medios/). CERO metraje/fotos de la NFL;
tarjetas de jugador = número de jersey en holograma (sin foto: no hay licencia de fotos de agencia; decisión en ESTADO.md).
Animaciones NUEVAS de la fábrica (§R48): marcador con flip, transcripción de banda con onda, lecturas tachadas de Burton,
genealogía de la jugada sobre una ruta, ecuación de jerseys del anillo, fichas de la línea (6 de 7).
  python fab.py nfl_philly_special fx --seco | fx | fx hoja
"""
import json as _json
import os

import mg_nfl as N

_AQUI = os.path.dirname(os.path.abspath(__file__))
_TL_JSON = _json.load(open(os.path.join(_AQUI, "timeline.json"), encoding="utf-8"))
_TOTAL = _TL_JSON["total"]


def mg(fn, de, a, marcas=(), nombre="mg nfl"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=1.0)


def jug(num, nombre, pos, dato, en, a, equipo="PHI", color=N.CIAN, x=.83, y=.38):
    return mg(N.tarjeta(num, nombre, pos, dato, color=color, equipo=equipo, x=x, y=y), en, a, [], f"tarjeta {num} {nombre}")


CAMARA = {}
FUNDIDO = {}
FX = [
    dict(tipo="abre", en=0, dur=.6),
    # ---------------------------------------------------------------- intro (GANCHO: T1 Atlas, la jugada completa)
    # [Neon 21-dic-2026] Ronda 5: Scorebug broadcast CONTINUO (se atenúa limpio en freeze, wipe 0.14s 15->21 + pulso verde-oro en t=22.72s)
    mg(N.marcador("PHI", 15, "NE", 12, "2ND", "0:38", "4TH & GOAL", p1_nuevo=21, down_nuevo="TOUCHDOWN +6", reloj_nuevo="0:34",
                  x=.74, y=.068, compacto=True, pulso_en=11.10, dim_rango=(17.20, 21.35), t_cambio=22.52),
       0.2, 26.80, [], "marcador gancho continuo"),
    # 3 micro-impactos cinematográficos calibrados (Snap 11.30s, Throw 16.40s, Catch TD 22.72s)
    dict(tipo="temblor", en=11.30, dur=.20, amp=12),
    dict(tipo="zoom", en=11.30, dur=.26, cuanto=.035, entra=.06, sale=.16),
    dict(tipo="temblor", en=16.40, dur=.18, amp=11),
    dict(tipo="zoom", en=16.40, dur=.24, cuanto=.04, entra=.05, sale=.15),
    # Bullet-Time congelado (17.4-21.55): barrido láser + HUD con corte mecánico limpio (sin ghosting en 21.5s)
    mg(N.scan_freeze(N.CIAN, salida=False), 17.35, 17.72, [], "scan freeze in"),
    dict(tipo="vineta", de=17.40, a=21.60, color=(3, 8, 16), fuerza=.52, entra=.18, sale=.18),
    mg(N.telemetria("FREEZE · TRICK PLAY", "#88 TE BURTON  TO  #9 QB FOLES", "OPEN WINDOW · 0 DEFENDERS NEARBY"),
       17.65, 21.32, [], "telemetria freeze"),
    mg(N.scan_freeze((255, 206, 68), salida=True), 21.52, 21.86, [], "scan freeze out"),
    dict(tipo="zoom", en=21.58, dur=.28, cuanto=.048, entra=.05, sale=.18),
    # Clímax Catch + Touchdown (22.72s): flare anamórfico 100% suave (cero línea dura) + micro-shake + zoom-punch + banner sincronizado
    dict(tipo="temblor", en=22.72, dur=.28, amp=18),
    dict(tipo="zoom", en=22.72, dur=.36, cuanto=.060, entra=.06, sale=.24),
    mg(N.flare_td(cx=.49, cy=.50), 22.66, 23.06, [], "flare catch td"),
    mg(N.banner_jugada("PHILLY SPECIAL", "4TH & GOAL · 0:34 2ND QTR · SUPER BOWL LII"), "This is the Philly Special",
       ("most famous trick play in football|fin", .6), [], "banner philly special"),
    mg(N.rotulo("Rebuilt in 3D", "player by player"), "Today we're rebuilding it in 3D", ("New England lost it|fin", .4), [],
       "rotulo rebuilt"),
    # ---------------------------------------------------------------- contexto
    mg(N.fecha([("SUPER BOWL LII", 132, N.BLANCO), ("FEBRUARY 4, 2018", 70, N.CIAN),
                ("U.S. BANK STADIUM · MINNEAPOLIS", 54, N.GRIS)]), "Super Bowl fifty-two", ("in Minneapolis|fin", 1.0), [],
       "fecha sb lii"),
    mg(N.rotulo("Patriots favored by 4.5", "Tom Brady · Bill Belichick", N.NARANJA), "On one side, the Patriots",
       ("by four and a half points|fin", .5), [], "rotulo favoritos"),
    jug(9, "Nick Foles", "QB", "backup: Wentz tore his ACL", "On the other, the Eagles", ("in December|fin", .6)),
    mg(N.marcador("PHI", 15, "NE", 12, "2ND", "2:04", "XP NO GOOD"), "New England missed the extra point",
       ("Fifteen to twelve, Eagles|fin", 1.0), [], "marcador 15-12"),
    mg(N.contador(55, "yards on a wheel route", x=.20, y=.30, px=170, sub="Foles to rookie Corey Clement"), "on a wheel route for fifty-five",
       ("for fifty-five yards|fin", 2.6), ["Foles found rookie"], "contador 55"),
    mg(N.marcador("PHI", 15, "NE", 12, "2ND", "0:38", "4TH & GOAL · TIMEOUT PHI"), "Fourth and goal. Thirty-eight seconds left",
       ("called its first timeout|fin", .8), [], "marcador timeout"),
    # ---------------------------------------------------------------- banda
    mg(N.rotulo("Field goal = 3 easy points", "a 6-point lead at halftime", N.GRIS), "Any coach takes the field goal here",
       ("lead at halftime|fin", .4), [], "rotulo field goal"),
    mg(N.rotulo("Doug Pederson", "Eagles head coach"), "Doug Pederson had already told", ("going for it right here|fin", .5),
       [], "rotulo pederson"),
    mg(N.dialogo([("Foles", "“Philly Philly?”", N.CIAN), ("Pederson", "“Yeah, let's do it.”", N.NARANJA)]),
       "Foles looks at his coach", ("Yeah, let's do it|fin", 1.2), ["asks Philly Philly", "Yeah, let's do it"],
       "dialogo banda"),
    mg(N.sello("PHILLY SPECIAL", N.CIAN, y=.30, ang=6, px=130), "In the huddle, he called it right",
       ("he called it right Philly Special|fin", 1.2), [], "sello nombre correcto"),
    # ---------------------------------------------------------------- formación (T Atlas: el campo se arma pieza por pieza)
    mg(N.rotulo("The formation", "4th & goal · NE 1-yard line"), "Let's freeze the field", ("piece by piece|fin", .4), [],
       "rotulo formacion"),
    jug(62, "Jason Kelce", "C", "snaps the ball", "Jason Kelce, number sixty-two", ("at center|fin", .6)),
    jug(30, "Corey Clement", "RB", "undrafted rookie", "Corey Clement, number thirty", ("right behind him|fin", .6)),
    jug(88, "Trey Burton", "TE", "3rd on the depth chart", "Trey Burton, number eighty-eight", ("number eighty-eight|fin", 1.0)),
    jug(17, "Alshon Jeffery", "WR", "alone on the right", "Alone on the right", ("number seventeen|fin", .8)),
    # «seven… only six» lo cuenta la toma T2b de Gavilán en 3D (no se duplica con N.cuenta_linea)
    mg(N.rotulo("Mike Pereira", "rules analyst, on TV", N.NARANJA), "Rules analyst Mike Pereira", ("They lined up wrong|fin", .3),
       [], "rotulo pereira"),
    mg(N.sello("ILLEGAL?", N.NARANJA, y=.30, px=180), "They lined up wrong", ("close enough|fin", .2), [], "sello illegal"),
    # ---------------------------------------------------------------- la jugada (T Atlas: cámara lenta)
    mg(N.rotulo("Slow motion", "the Philly Special, step by step"), "Now, let's run it", ("In slow motion|fin", .8), [],
       "rotulo slow"),
    jug(52, "Elandon Roberts", "LB", "follows Clement", "Linebacker Elandon Roberts", ("step for step|fin", .6),
        equipo="NE", color=N.NARANJA),
    jug(53, "Kyle Van Noy", "LB", "reacts too late", "Linebacker Kyle Van Noy", ("Too late|fin", .8), equipo="NE",
        color=N.NARANJA),
    mg(N.opciones([("RUN", False), ("RUN", False), ("RUN", False), ("PASS", True)]), "Here's what almost nobody knew",
       ("option number four|fin", 1.6), ["His first three", "options were", "to run it", "The pass was option"],
       "lecturas de burton"),
    mg(N.sello("TOUCHDOWN", N.NARANJA, y=.25, ang=-7), "Touchdown. Twenty-two", ("Twenty-two to twelve|fin", 1.0), [],
       "sello touchdown"),
    mg(N.marcador("PHI", 15, "NE", 12, "2ND", "0:34", "TOUCHDOWN PHI", p1_nuevo=22), "Foles catches it alone",
       ("Twenty-two to twelve|fin", 2.2), ["Twenty-two to twelve"], "marcador 22-12"),
    mg(N.dialogo([("Patrick Chung · NE", "“They drew it up good.”", N.NARANJA)], y=.72), "on the New England sideline",
       ("They drew it up good|fin", 1.4), ["They drew it up good"], "dialogo chung"),
    # ---------------------------------------------------------------- origen
    mg(N.arbol([("2011", "Gray Military", "Detroit"), ("2012", "Clemson", "the napkin"), ("2014", "Westlake HS", "Money 5"),
                ("2017", "Chicago Bears", "Clemson Special"), ("2018", "Super Bowl LII", "Philly Special")], y=.89, k=.88, solo_arriba=True),
       "In 2011, at Gray Military Academy", ("the same end zone as the Super Bowl|fin", 1.0),
       ["In 2011, at Gray", "Morris drew it on a napkin", "Then it went to Texas", "On January 1st", "Look at where that happened"],
       "arbol del origen"),
    mg(N.rotulo("Same stadium · same end zone", "13 months before the Super Bowl", N.NARANJA, y=.10), "thirteen months earlier",
       ("thirteen months earlier|fin", 3.0), [], "rotulo mismo estadio"),
    jug(17, "Alshon Jeffery", "WR", "decoy for the Bears too", "And the decoy on that Bears play", ("in the Super Bowl|fin", .8),
        equipo="CHI · PHI"),
    mg(N.rotulo("Press Taylor", "Eagles assistant · kept trick plays in a folder"), "an assistant named Press Taylor",
       ("was in the list|fin", .6), [], "rotulo press taylor"),
    mg(N.carpeta("TRICK PLAYS", "PHILLY SPECIAL", x=.62, y=.42), "kept trick plays in a folder", ("in a folder|fin", 3.2), [],
       "carpeta press taylor"),
    # ---------------------------------------------------------------- brady
    mg(N.contador(36, "yards · Brady catch, 2015", sub="Patriots vs. Eagles", color=N.NARANJA), "Tom Brady caught a pass",
       ("for thirty-six yards|fin", 2.2), ["for thirty-six"], "contador 36"),
    mg(N.marcador("PHI", 9, "NE", 3, "2ND", "12:04", "3RD & 5 · PHI 35"), "Third and five, at the Philadelphia thirty-five",
       ("Wide open|fin", .6), [], "marcador brady"),
    mg(N.sello("DROPPED", N.NARANJA, y=.82, ang=8), "right through Brady's hands", ("And failed|fin", .6), [], "sello dropped"),
    # ---------------------------------------------------------------- después
    mg(N.contador(505, "passing yards · Brady", sub="Super Bowl record ... and lost", color=N.NARANJA, dur_cuenta=.8),
       "Brady threw for five hundred and five yards", ("And lost|fin", 1.0), ["And lost"], "contador 505"),
    mg(N.contador(1151, "total yards", sub="most in any NFL game · only 1 punt"),
       "The two teams combined for", ("only one punt all night|fin", 1.0), ["only one punt"], "contador 1151"),
    jug(55, "Brandon Graham", "DE", "strip-sack · 4Q 2:16", "Brandon Graham stripped the ball", ("Philadelphia won", .1)),
    mg(N.sello("STRIP-SACK", N.NARANJA, x=.30, y=.80, ang=-6, px=140), "stripped the ball from Brady",
       ("Philadelphia won", .1), [], "sello strip-sack"),
    mg(N.marcador("PHI", 41, "NE", 33, "FINAL", "", "FIRST SUPER BOWL TITLE"), "Philadelphia won, forty-one to thirty-three",
       ("first Super Bowl title ever|fin", 1.4), [], "marcador final"),
    mg(N.rotulo("Super Bowl LII MVP", "Nick Foles · threw AND caught a TD", N.NARANJA), "Nick Foles was named MVP",
       ("in the same Super Bowl|fin", .6), [], "rotulo mvp"),
    mg(N.suma([(30, "Clement"), (88, "Burton"), (9, "Foles")], 127, "diamonds on the ring", y=.68, total_primero=True), "The Eagles put the play on",
       ("Clement, Burton, Foles|fin", 1.4), ["Thirty, plus", "plus eighty-eight", "plus nine", "Clement, Burton"], "suma anillo"),
    mg(N.rotulo("Bronze statue", "Foles & Pederson · outside the Eagles' stadium"), "a bronze statue of Foles and Pederson",
       ("that exact conversation|fin", .6), [], "rotulo estatua"),
    mg(N.dialogo([("Kyle Van Noy · NE", "“that dumb Philly Special”", N.NARANJA)], y=.72),
       "When you've been hit with that dumb", ("an everlasting thought in your mind|fin", 1.2), ["that dumb Philly Special"],
       "dialogo van noy"),
    # ---------------------------------------------------------------- cierre
    mg(N.claves(["The QB acted like he wasn't in the play", "The reverse turned the defense around",
                 "A coach who said yes on 4th & goal"], "Why it worked"), "So why did it work",
       ("expected a field goal|fin", 1.0), ["One. The quarterback", "Two. The reverse", "Three. A coach"], "claves cierre"),
    mg(N.boton(), "This is Snap Theory", ("turn on notifications|fin", .6), ["subscribe, and turn on"], "boton subscribe"),
    mg(N.rotulo("Which play should we rebuild next?", "tell us in the comments"), "And tell us in the comments",
       ("which play should we rebuild next|fin", 1.4), [], "rotulo comentarios"),
    dict(tipo="cierra", en=_TOTAL - .8, dur=.7),
]
ROTULOS = []
# SFX de ElevenLabs (propios, sin reclamos)
SFX = {
    "silbato": ("Single short referee whistle blast in a large indoor football stadium, crisp", 1.2),
    "snap": ("American football snap: the center snaps the ball, leather slap into hands, pads rustle, close", 1.0),
    "rugido": ("Huge indoor stadium crowd erupting into a roar after a touchdown, cheering, no music", 5.0),
    "multitud": ("Low distant murmur of a huge indoor stadium crowd, tense, waiting", 8.0),
    "flip": ("Mechanical scoreboard digit flip, short click-clack, then a soft electronic chime", 1.0),
    "sello": ("Heavy rubber stamp slammed onto a desk, punchy thud", 0.8),
    "holo": ("Short futuristic holographic interface whoosh, clean, subtle", 0.8),
    "tic": ("Fast digital counter ticking up, short electronic ticks accelerating", 1.6),
    "radio": ("Coach headset radio click with a short static burst", 0.8),
    "lapiz": ("Marker pen quickly drawing on a napkin, short scribble", 1.4),
    "balon": ("American football bouncing off hands and hitting turf, thud", 1.0),
}
PISTAS = [
    dict(sfx="multitud", en="Fourth and goal from the one", vol=.35),
    dict(sfx="snap", en="The ball goes to the running back", vol=.7),
    dict(sfx="rugido", en="Nobody is anywhere near him", vol=.45),
    dict(sfx="sello", en="This is the Philly Special", vol=.6),
    dict(sfx="holo", en="Super Bowl fifty-two", vol=.45),
    dict(sfx="tic", en="for fifty-five yards", vol=.5),
    dict(sfx="silbato", en="called its first timeout", vol=.6),       # el tiempo fuera se OYE
    dict(sfx="radio", en="on the headset", vol=.6),                  # el auricular se oye
    dict(sfx="radio", en="asks Philly Philly", vol=.45),
    dict(sfx="holo", en="Let's freeze the field", vol=.45),
    dict(sfx="sello", en="They lined up wrong", vol=.6),
    dict(sfx="snap", en="Kelce snaps the ball", vol=.75),             # el snap se oye
    dict(sfx="holo", en="His first three", vol=.4),
    dict(sfx="rugido", en="Touchdown. Twenty-two", vol=.6),           # el touchdown con la tribuna
    dict(sfx="flip", en="Twenty-two to twelve", vol=.55),
    dict(sfx="lapiz", en="Morris drew it on a napkin", vol=.6),       # la servilleta se oye
    dict(sfx="balon", en="right through Brady's hands", vol=.7),      # el balón se cae
    dict(sfx="sello", en="right through Brady's hands", vol=.45),
    dict(sfx="tic", en="Brady threw for five hundred", vol=.5),
    dict(sfx="tic", en="The two teams combined for", vol=.5),
    dict(sfx="rugido", en="Philadelphia won, forty-one", vol=.5),
    dict(sfx="flip", en="plus eighty-eight", vol=.45),
    dict(sfx="holo", en="So why did it work", vol=.45),
]

# ---- TOMAS ATLAS 3D (atlas/tomas/_lista.json → atlas/render/<T>.mp4): capa de video ABAJO de todos los FX (copia de mc_farlands).
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TL = sorted(({"id": k, "de": v[0], "a": v[1], "mp4": os.path.join("videos", "nfl_philly_special", "atlas", "render", k + ".mp4")}
              for k, v in _json.load(open(_LA, encoding="utf-8")).items()), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    if os.environ.get("FAB_SIN_ATLAS") and not os.path.exists(os.path.join(_RAIZ, _x["mp4"])):
        continue
    _en = 0.0 if _x["de"] < .05 else .4
    _sa = 0.0 if _x["a"] > _TOTAL - .8 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX
