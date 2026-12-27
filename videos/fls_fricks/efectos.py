# -*- coding: utf-8 -*-
"""EFECTOS de fls_fricks (Full Loot Stories, §C07): kit propio `nucleo/mg_fls.py` (madera, hierro, pergamino, oro) sobre clips
reales de Albion y las tomas 3D de Gavilán (atlas/tomas/_lista.json → atlas/render/<T>.mp4).
Animaciones NUEVAS (§R48): vaciado de cofres con valores medidos, nota que se desenrolla, balanza de dos versiones,
recompensa que sube hasta «0 returned», reglas con sello de lacre.
  python fab.py fls_fricks fx --seco | fx | fx hoja
"""
import json as _json
import os

import mg_fls as M

_AQUI = os.path.dirname(os.path.abspath(__file__))
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_TOTAL = _json.load(open(os.path.join(_AQUI, "timeline.json"), encoding="utf-8"))["total"]


def mg(fn, de, a, marcas=(), nombre="mg fls"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=1.0)


CAMARA, FUNDIDO = {}, {}
FX = [
    dict(tipo="abre", en=0, dur=.5),
    # -------------------------------------------------------------- intro
    mg(M.cifra(1000000000, "SILVER · THE GUILD MASTER'S COUNT", "+", y=.80, px=130), "over a billion silver", ("drew a sword|fin", .1), [], "cifra gancho"),
    # -------------------------------------------------------------- mundo
    mg(M.letrero("THE OUTLANDS", "Full loot: whoever kills you can take it"), "in the Outlands", ("everything you were carrying|fin", .3), [], "letrero outlands"),
    mg(M.letrero("JANUARY 2020", "The Queen update · Hideouts"), "In January of 2020", ("in the middle of the Outlands|fin", .2), [], "letrero queen"),
    # -------------------------------------------------------------- fricks
    mg(M.letrero("FRICKS", "Newbie-friendly guild · CLAP alliance"), "was called Fricks", ("It was nice|fin", .5), [], "letrero fricks"),
    mg(M.letrero("OFFICERS ARE CHOSEN BY VOTE", px=58), "it chose its officers", ("the inner circle|fin", .3), [], "letrero voto"),
    # -------------------------------------------------------------- noche
    mg(M.letrero("SEPTEMBER 2020", "The stores start going empty"), "September, 2020", ("start going empty|fin", .4), [], "letrero septiembre"),
    mg(M.cifra(1000000000, "SILVER · AND STILL COUNTING", "+", y=.78, px=130), "went past one billion", ("still counting|fin", .4), [], "cifra mil millones"),
    mg(M.cifra(500, "SETS OF GEAR · 2 MILLION SILVER EACH", y=.78, px=150), "A billion is five hundred", ("head to toe|fin", .5), [], "cifra 500"),
    # -------------------------------------------------------------- la nota
    mg(M.carta(["I enjoyed this guild", "Robbing it was always the goal", "Your alliance has enemies", "First the trust, then the rest",
                "*“many rats in the alliance”", "Please remove my permissions"]), "The thief said they had", ("in bad faith|fin", .5),
       ["enjoyed the guild", "robbing it had been", "the alliance had enemies", "first the trust", "many rats in", "please remove their Discord"], "la nota"),
    mg(M.letrero("STOLEN: 1,000,000,000+ SILVER", "Spared: the chat channels", px=62), "A billion silver, gone", ("has to have principles|fin", .4), [], "letrero principios"),
    # -------------------------------------------------------------- dos versiones
    mg(M.versiones("THE PATIENT SPY", "THE SORE LOSER",
                   [(0, "Won the officer vote"), (0, "Said it was the goal"), (1, "Lost a war mammoth"), (1, "Shut out of big fights"),
                    (1, "Stormed off for five days")]), "They'd been shut out of", ("look like a plan|fin", .4),
       [.2, .6, 1.0, "been shut out", "stormed off for"], "balanza"),
    # -------------------------------------------------------------- después
    mg(M.letrero("BANNED FROM THE TRADE DISCORD", "10,000+ members", px=58), "a Discord community with more", ("community banned them|fin", .5), [], "letrero ban"),
    mg(M.letrero("3-DAY COOLDOWN", "According to other players"), "it was a prank", ("three day cooldown|fin", .6), [], "letrero cooldown"),
    # -------------------------------------------------------------- experimento
    mg(M.reglas(["Take a set", "Use it", "Bring it back"], "THE DEAL"), "The deal was simple", ("Bring it back|fin", .6),
       ["Take a set", "Use it", "Bring it back"], "el trato"),
    mg(M.recompensa("BORROW A 2 MILLION SILVER SET · BRING IT BACK", [("×4", "8 M"), ("×10", "20 M"), ("×100", "200 M")]),
       "He promised a reward", ("back was zero|fin", 1.0), ["Four times what", "Then ten times", "Then a hundred", "was zero"], "recompensa"),
    mg(M.letrero("“BECAUSE I CAN”", px=110, y=.80), ("Because I can", -.05), ("Because I can|fin", 1.1), [], "because i can"),
    # -------------------------------------------------------------- la grabación
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "cinta_049.mp4"), de=386.0, a=390.08, desde=0.0, entra=.25, sale=0.0, nombre="cinta 049"),
    mg(M.letrero("EQMS · EUROPE", "Recording published July 2025 · names hidden"), "a recording surfaced", ("called EQMS|fin", .8), [], "letrero eqms"),
    mg(M.vaciado([("FIRST TAB", 3.62, .33), ("ARMOUR", 1.11, 0), ("WEAPONS", 1.51, 0), ("REFINED MATERIALS", 3.49, .12)], "OVER 9 BILLION", 65),
       ("Armor Empty Weapons", -.6), ("row of numbered ones|fin", .6),
       [.1, "Armor Empty Weapons", "Weapons Empty Then", "three and a half billion", "more than nine billion"], "vaciado"),
    mg(M.letrero("TITLE SAYS 15 B", "Counted on screen: 9.28 B", y=.16), "title says fifteen billion", ("there on the screen|fin", .4), [], "letrero 15b"),
    # -------------------------------------------------------------- cierre
    mg(M.boton(), "subscribe There are bigger", ("vaults than this one|fin", 1.2), [.5], "boton subscribe"),
    dict(tipo="cierra", en=_TOTAL - .8, dur=.7),
]
ROTULOS = []
SFX = {
    "madera": ("Heavy wooden sign dropping into place with iron chain rattle, short", 1.0),
    "monedas": ("Many silver coins pouring into a wooden chest, medieval, dry", 2.0),
    "cofre": ("Old iron-bound treasure chest creaking open, medieval, close", 1.6),
    "clic": ("Single dry mouse click, close, clean", 0.5),
    "papel": ("Old parchment scroll unrolling, crisp paper, close", 1.4),
    "pluma": ("Quill pen scratching a short line on parchment", 1.0),
    "votos": ("Small tavern crowd applauding politely, medieval hall", 2.5),
    "mamut": ("War mammoth trumpeting, deep and powerful, distant battlefield", 2.4),
    "cuerno": ("Medieval guard warning horn, single short blast, distant", 1.8),
    "romper": ("Metal armor piece shattering into fragments, short", 1.0),
    "caballo": ("Horse galloping past on dirt, passing by from left to right", 2.4),
    "sello": ("Heavy wax seal stamp slammed onto a wooden table, punchy thud", 0.8),
    "golpe": ("Deep low cinematic drum hit with short tail", 1.6),
}
PISTAS = [
    dict(sfx="cofre", en="over a billion silver", vol=.55),
    dict(sfx="caballo", en="The horse you rode in", vol=.5),
    dict(sfx="madera", en="In January of 2020", vol=.45),
    dict(sfx="madera", en="was called Fricks", vol=.4),
    dict(sfx="votos", en="runs on applause", vol=.5),
    dict(sfx="cofre", en="stores start going empty", vol=.55),
    dict(sfx="monedas", en="went past one billion", vol=.55),
    dict(sfx="papel", en="The thief said they had", vol=.6),
    dict(sfx="pluma", en="robbing it had been", vol=.4),
    dict(sfx="pluma", en="many rats in", vol=.4),
    dict(sfx="mamut", en="lost a mammoth in battle", vol=.6),
    dict(sfx="madera", en="They'd been shut out of", vol=.45),
    dict(sfx="golpe", en="community banned them", vol=.5),
    dict(sfx="sello", en="Take a set", vol=.45),
    dict(sfx="sello", en="Bring it back", vol=.45),
    dict(sfx="monedas", en="Then a hundred", vol=.55),
    dict(sfx="golpe", en="was zero", vol=.6),
    dict(sfx="clic", en="One point eight", vol=.8),
    dict(sfx="clic", en="Eight hundred million", vol=.8),
    dict(sfx="cofre", en="Armor Empty Weapons", vol=.45),
    dict(sfx="cofre", en="Weapons Empty Then", vol=.45),
    dict(sfx="monedas", en="more than nine billion", vol=.55),
    dict(sfx="romper", en="It's destroyed, on purpose", vol=.6),
    dict(sfx="caballo", en="Guildmates ride past", vol=.55),
    dict(sfx="cuerno", en="own guards send a warning", vol=.55),
    dict(sfx="golpe", en="deadliest weapon is trust", vol=.55),
]

# ---- TOMAS ATLAS 3D: capa de video DEBAJO de todos los FX
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TL = sorted(((k, v[0], v[1]) for k, v in _json.load(open(_LA, encoding="utf-8")).items()), key=lambda x: x[1]) if os.path.exists(_LA) else []
_BE = _json.load(open(os.path.join(_AQUI, "beats.json"), encoding="utf-8"))
_CORTES = [0.0, _TOTAL] + [b[c] for b in (_BE if isinstance(_BE, list) else _BE["beats"]) for c in ("t0", "t1")] + [x for t in _TL for x in t[1:]
           if sum(abs(x - y) < .05 for u in _TL for y in u[1:]) > 1]
TOMAS = []
for _k, _de, _a in _TL:
    _mp4 = os.path.join(_RAIZ, "videos", "fls_fricks", "atlas", "render", _k + ".mp4")
    if os.environ.get("FAB_SIN_ATLAS") and not os.path.exists(_mp4):
        continue
    # borde pegado a un corte de clip (o a la toma vecina) = corte seco; si no, fundido: así el clip de abajo no se transparenta
    _seco = lambda t: any(abs(t - c) < .05 for c in _CORTES)
    TOMAS.append(dict(tipo="video", ruta=_mp4, de=_de, a=_a, desde=0.0, entra=0.0 if _seco(_de) else .4,
                      sale=0.0 if _seco(_a) else .4, nombre="toma 3D " + _k))
FX = TOMAS + FX
# al salir de una toma 3D hacia otro clip: corte seco (el empuje destapaba ~0.3 s del clip viejo que quedaba debajo)
FUNDIDO.update({b["id"]: 0 for b in (_BE if isinstance(_BE, list) else _BE["beats"]) for t in _TL if abs(b["t0"] - t[2]) < .05})

# ---- SONIDO DE LAS TOMAS 3D (atlas/render/<T>_sfx.json, segundos dentro de la toma), por debajo del narrador
import subprocess as _sp
for _k, _de, _a in _TL:
    _js = os.path.join(_AQUI, "atlas", "render", _k + "_sfx.json")
    if not os.path.exists(_js):
        continue
    for _t, _ruta, _v in _json.load(open(_js, encoding="utf-8")):
        _nom = _k + "_" + os.path.splitext(os.path.basename(_ruta))[0]
        _mp3 = os.path.join(_AQUI, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3):
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", _ruta, "-ar", "44100", _mp3], check=True)
        PISTAS.append(dict(sfx=_nom, en=round(_de + _t, 3), vol=round(_v * .55, 2)))
