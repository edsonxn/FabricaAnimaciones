# -*- coding: utf-8 -*-
"""Asigna a cada beat un clip REAL (url + desde) para fo_commonwealth_despues (9-dic-2026; copiado de fo_mojave_despues).
- Reparto base: los tramos de FUENTES[escena] (`_fuentes.py`, sacados de `_banco.md`) repartidos a lo largo de la escena.
- MOMENTOS[escena] = (id, segundo, qué se ve, «fragmento literal de la voz»): el clip exacto cae en el beat donde la voz
  dice ese fragmento (se busca en los tiempos por palabra de timeline.json), así lo nombrado se ve en ese momento (R04-2).
- FIJOS: correcciones a mano tras mirar las hojas `previews/medios_*.jpg`.
        python _clips.py   → busquedas.json  (+ lista de MOMENTOS que no encontraron su frase)
"""
import json
import re
import unicodedata

from _fuentes import FUENTES, MOMENTOS

beats = json.load(open("beats.json", encoding="utf-8"))
tl = json.load(open("timeline.json", encoding="utf-8"))["escenas"]


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def escena_de(t):
    for e in tl:
        if e["t0"] - 1e-6 <= t < e["t1"]:
            return e["id"]
    return tl[-1]["id"]


def beat_en(t):
    for b in beats:
        if b["t0"] - 1e-6 <= t < b["t1"]:
            return b
    return None


def tiempo_de(esc, frag):
    """inicio GLOBAL de la primera palabra del fragmento `frag` dentro de la escena `esc`."""
    objetivo = _n(frag).split()
    for e in tl:
        if e["id"] != esc:
            continue
        for f in e["frases"]:
            ws = f["words"]
            pal = [_n(w["w"]).strip() for w in ws]
            for i in range(len(pal) - len(objetivo) + 1):
                if all(pal[i + j] == objetivo[j] for j in range(len(objetivo))):
                    return ws[i]["s"]
    return None


por = {}
for b in beats:
    por.setdefault(escena_de((b["t0"] + b["t1"]) / 2), []).append(b)
out = {}
for esc, bs in por.items():
    tramos = FUENTES[esc]
    total = sum(h - d for _, d, h in tramos)
    for k, b in enumerate(bs):
        pos = total * k / max(1, len(bs))
        for vid, d, h in tramos:
            if pos < h - d:
                out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": round(d + pos, 1)}
                break
            pos -= h - d

fijados, perdidos = {}, []
for esc, ms in MOMENTOS.items():
    for m in ms:
        vid, seg, que = m[0], m[1], m[2]
        frag = m[3] if len(m) > 3 else None
        t = tiempo_de(esc, frag) if frag else None
        if t is None:
            perdidos.append(f"{esc}: «{frag}» ({que})")
            continue
        b = beat_en(t + 0.05)
        # si ese beat ya tiene su momento, el siguiente beat de la misma escena
        while b is not None and b["id"] in fijados and escena_de(b["t0"] + 0.01) == esc:
            sig = [x for x in beats if x["t0"] >= b["t1"] - 1e-6]
            b = sig[0] if sig else None
        if b is None:
            perdidos.append(f"{esc}: «{frag}» sin beat libre ({que})")
            continue
        fijados[b["id"]] = (vid, seg, que)
        # arranca ~1 s antes del segundo exacto para que el momento caiga al principio del beat
        out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": max(0, seg - 1)}

FIJOS = {   # tras mirar previews/medios_*.jpg: "scene-NNN": ("id", segundo)
    "scene-002": ("Plgr4QxiIGY", 8),     # rev 9-dic: el paladín de la serie en vuelo, no Boston
    "scene-010": ("i8qRasXF2pY", 11),    # sin el rótulo de la entrevista
    "scene-011": ("sIKrrgp6-4E", 125),   # sin el logo WATCH NOW
    "scene-015": ("55ItsicJR2A", 61),    # misma toma que 016/018
    "scene-016": ("wH56WysPIFA", 900),   # Mamá Murphy en su sillón
    "scene-020": ("5m0rld_F4hU", 60),    # Mamá Murphy (silla, Señor Mañoso)
    "scene-035": ("WDy3knNTYjo", 58),    # se encimaba con 033
    "scene-037": ("i0KkETc28Vc", 540),   # 3.ª vez el mercado → calle de Boston
    "scene-038": ("bkmmkBxkU7A", 86),    # se encimaba con 040
    "scene-049": ("xB2R6uDmytg", 57),    # Nick de cerca
    "scene-056": ("LLDya3PwguA", 1630),  # Nick de día (salía Nora)
    "scene-063": ("b745uMjSw88", 120),   # Mar Resplandeciente (salía VATS)
    "scene-064": ("B0wSCFBJcSs", 12),    # Far Harbor (salía el logo de Bethesda)
    "scene-067": ("Plgr4QxiIGY", 30),    # vertibird del paladín
    "scene-068": ("4_vsaqaChJw", 30),    # Acadia con DiMA y Nick
    "scene-070": ("B0wSCFBJcSs", 52),    # la isla y su gente
    "scene-071": ("8H8mz8okaj8", 60),    # DiMA de cerca
    "scene-076": ("vDclL_cKdxQ", 64),    # la cabeza congelada
    "scene-078": ("DDkw92U280Y", 335),   # MARKET (chapas)
    "scene-083": ("G6ep0u7r7LE", 4),     # Minuteman en El Castillo
    "scene-087": ("lwaIDnE4K38", 615),   # Preston de cerca
    "scene-090": ("UQ_7CpUPBic", 1065),  # Preston con su mosquete
    "scene-099": ("05u9wLG2biU", 316),   # Prydwen ardiendo
    "scene-100": ("pHUGyLOut0g", 955),   # Desdémona en el cuartel
    "scene-103": ("SO0lKGhklBE", 9),     # Shaun synth
    "scene-110": ("wxKlqhMe74I", 38),   # revisión 9-dic: Prime dispara y estalla el Prydwen
    "scene-108": ("T5HaWDK1Oqw", 330),   # chequeo 9-dic: salía Shaun casi quieto → el creador de personaje cambiando la cara
    "scene-060": ("pUuCAg7tPI0", 698.3),   # verificar 9-dic: corte a negro en 9,6 s → antes
    "scene-109": ("YjFmaYR5diE", 81),   # chequeo 9-dic: negro 5.7 s → corrido 1 s    # sin 0,3 s en negro
    "scene-113": ("KCPVj1NXTWU", 10),    # Lucy y la bandera de la RNC
    "scene-114": ("Nj7ivPkCthA", 45),    # vigía con el dirigible
    "scene-115": ("cXeXwNYU5ec", 85),    # Criolator
    "scene-116": ("TkpH7SKu1jg", 59),    # consola del botón rojo
    "scene-117": ("pUuCAg7tPI0", 99),    # consola del Instituto
    "scene-118": ("pUuCAg7tPI0", 300),   # muebles del Instituto
    "scene-119": ("Cnwa2PWdsEQ", 66),    # el dirigible aterriza
    "scene-121": ("3YiZfygJDJ0", 66),    # clérigo en la tienda
    "scene-122": ("3YiZfygJDJ0", 74.5),  # sin el negro del final
    "scene-126": ("eX7_Gfj95YU", 52),    # embotelladora / niños necrófagos
    "scene-127": ("etxxsCftJ1A", 110),   # supermartillo
    "scene-133": ("dRpy9SYCxuk", 72),    # vertibird y Boston
    "scene-136": ("9SaQyzZcn5A", 200),   # Codsworth (salía «AND… TODD HOWARD»)
    "scene-138": ("6c30ifBwC28", 1200),  # Boston (salía «NEW SERIES 12 APRIL»)
    "scene-140": ("7C-lKLzL2hE", 228),   # el dirigible
}
for k, (v, d) in FIJOS.items():
    out[k] = {"url": "https://youtu.be/" + v, "desde": d}
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), indent=1)
json.dump({k: list(v) for k, v in fijados.items()}, open("_momentos_beats.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(out), "beats con url+desde;", len(fijados), "con su momento exacto;", {e: len(v) for e, v in por.items()})
for p in perdidos:
    print("  SIN FRASE:", p)
