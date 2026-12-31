# -*- coding: utf-8 -*-
"""Capa de EFECTOS del short «NEVER Enter Code 3612 in GTA 6» (vertical, Neon Swamp Files, 31-dic-2026). Letreros y anclas en INGLÉS.
Kit: mg_neon (N) + 4 animaciones nuevas verticales de mg_neon_short (S). Tomas 3D: atlas/render/<toma>.mp4.
Zona libre del Short: y .10-.76 (abajo van el título y los botones).   python efectos.py → comprueba las anclas (sin turno)."""
import json, os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(_D, "..", "..", "nucleo"), _D]
import mg_neon as N, mg_neon_short as S
FUNDIDO = {}; CAMARA = {}; ROTULOS = []
T, A, V, X = N.TURQ, N.AMBAR, N.VERDE, N.ROJO
def mg(fn, de, a, marcas, nombre, x=.5, y=.5): return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.2, nombre="MG " + nombre, ver=1.0)
def en(fn, t, dur, nombre, x=.5, y=.5): return dict(tipo="mg", fn=fn, en=t, dur=dur, x=x, y=y, sale=.2, nombre=nombre, ver=1.0)
def sello(t, txt, col=X, dur=1.8, y=.2, giro=-6, tam=118): return en(N.sello(txt, col, None, tam, giro), t, dur, "sello " + txt, .5, y)

TOMAS, SON = [], []          # los letreros de las tomas van pintados en el propio render
_L = os.path.join(_D, "atlas", "tomas", "_lista.json")
if os.path.exists(_L):
    for _n, (_a, _b) in sorted(json.load(open(_L, encoding="utf8")).items(), key=lambda q: q[1][0]):
        _r = os.path.join(_D, "atlas", "render", _n + ".mp4"); _a, _b = round(_a * 30) / 30, round(_b * 30) / 30
        if not os.path.exists(_r): continue
        TOMAS.append(dict(tipo="video", ruta=_r, de=_a, a=_b, desde=0.0, entra=.12, sale=.12, nombre="toma 3D " + _n))
        for _t, _f, _v in json.load(open(_r[:-4] + "_sfx.json", encoding="utf8")): SON.append((_a + _t, "at_" + os.path.basename(_f)[:-4], _v))

FX = [
    mg(S.codigo(), 0.05, ("into this door|fin", .5), ["three six one", "six one two", "one two into", "two into this", "Not until you"], "código", y=.21),
    sello("whose body is down", "WHOSE BODY?", X, 1.7, y=.2),
    en(N.ficha("Dr. Merle", "Says the water plant *copies people*.", "STOP! DON'T FLUSH", col=T), "leads you to Doctor", 2.4, "ficha Merle", .5, .70),
    mg(S.fotocopia(), "a machine under the", ("He gets in|fin", .1), ["water plant that", "copies people"], "fotocopia", y=.25),
    sello("good as new", "GOOD AS NEW?", V, 1.6, y=.2),
    mg(S.estado(), "But Merle is alive", ("he has no idea", 1.2), ["Merle is alive"], "estado", y=.70),
    mg(S.elige(), "So if your body", ("been playing as|fin", 1.3), ["still in that bunker", "who have you been"], "elige", y=.24),
]
FX = TOMAS + FX

SFX = {
    "s3_tecla": ("Single metal keypad button press beep, short, close, dry", 1),
    "s3_error": ("Electronic door lock denied buzzer, short harsh double buzz", 1.2),
    "s3_golpe": ("Deep cinematic sub impact hit, short tail", 2.5),
    "s3_escaner": ("Photocopier light bar scanning sweep, electric hum rising, sci-fi", 2),
    "s3_copia": ("Wet sci-fi duplication pop with glassy shimmer", 1.5),
    "s3_latido": ("Hospital heart monitor flatline that suddenly returns to steady beeps", 3),
    "s3_sello": ("Heavy rubber stamp slam on paper, close", 1),
    "s3_final": ("Dark reversed riser into a single low piano hit, unsettling, no melody", 3),
}
_S = lambda t, s, v=.22: dict(sfx=s, en=t, vol=v)
PISTAS = [_S(t, s, round(v * .55, 3)) for t, s, v in SON] + [
    _S(0.05, "s3_golpe", .34), _S("three six one", "s3_tecla", .30), _S("six one two", "s3_tecla", .30), _S("one two into", "s3_tecla", .30), _S("two into this", "s3_tecla", .30),
    _S("Not until you", "s3_error", .26), _S("whose body is down", "s3_sello", .26), _S("water plant that", "s3_escaner", .26), _S("copies people", "s3_copia", .26),
    _S("good as new", "s3_sello", .24), _S("Merle is alive", "s3_latido", .20), _S("still in that bunker", "s3_sello", .24), _S("who have you been", "s3_final", .32)]

if __name__ == "__main__":
    import re
    import guion as G
    nn = lambda s: [w for w in ("".join(c for c in p.lower() if c.isalnum()) for p in s.split()) if w]
    pal = [w for e in G.ESCENAS for f in e["frases"] for w in nn(re.sub(r"\[[^\]]*\]", " ", f))]; mal = 0
    def ve(x):
        global mal
        x = x[0] if isinstance(x, tuple) else x
        if isinstance(x, (int, float)): return
        a = nn(re.sub(r"(#\d+)?(\|fin)?$", "", x)); n = sum(pal[i:i + len(a)] == a for i in range(len(pal)))
        if n != 1: mal += 1; print(n, "veces:", x)
    for d in FX: [ve(d[k]) for k in ("en", "de", "a") if k in d]; [ve(m) for m in d.get("marcas", [])]
    [ve(d["en"]) for d in PISTAS]; print(len(FX), "efectos ·", len(PISTAS), "sonidos ·", mal, "anclas por arreglar")
