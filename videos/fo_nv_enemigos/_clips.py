# -*- coding: utf-8 -*-
"""Asigna a cada beat un clip REAL de New Vegas del enemigo que se nombra (url + desde) — §R69: el clip de fondo es ESE enemigo.
Tramos de `_fuentes_clips.json` (subagente 10-dic, mirados en hojas: sin facecam, sin tele, sin HUD de mod salvo «reserva»).
Si existe `_ref/_voz.json` (Whisper sobre cada fuente) se recortan los tramos con voz de youtuber (±1 s): monetización en revisión.
FIJOS = el momento con el nombre del enemigo en pantalla (VATS / barra) al empezar «Número X» y a mitad del puesto.
        python _clips.py   → busquedas.json
"""
import json
import os

F = json.load(open("_fuentes_clips.json", encoding="utf-8"))
MOM = F.get("momentos", {})
VOZ = json.load(open("_ref/_voz.json", encoding="utf-8")) if os.path.exists("_ref/_voz.json") else {}


def sin_voz(vid, d, h):
    """Parte [d, h] quitando lo que Whisper oyó hablar en esa fuente."""
    habla = sorted((a - 1, b + 1) for a, b, txt, *_ in VOZ.get(vid, {}).get("habla", []) if not str(txt).startswith("ERR"))
    trozos, ini = [], d
    for a, b in habla:
        if b <= ini or a >= h:
            continue
        if a - ini >= 4:
            trozos.append((vid, ini, a))
        ini = max(ini, b)
    if h - ini >= 4:
        trozos.append((vid, ini, h))
    return trozos


FUENTES, SOLO = {}, set()   # SOLO = fuentes que valen para UNA frase (la otra reina, en Searchlight): solo como FIJAS
for esc, lista in F.items():
    if not isinstance(lista, list) or esc in ("momentos", "reserva"):
        continue
    SOLO |= {t[0] for t in lista if len(t) > 3 and str(t[3]).startswith("SOLO")}
    FUENTES[esc] = [t for vid, d, h, *r in lista if not (r and str(r[0]).startswith("SOLO")) for t in sin_voz(vid, d, h)]

beats = json.load(open("beats.json", encoding="utf-8"))
tl = json.load(open("timeline.json", encoding="utf-8"))["escenas"]


def escena_de(t):
    for e in tl:
        if e["t0"] - 1e-6 <= t < e["t1"]:
            return e["id"]
    return tl[-1]["id"]


por = {}
for b in beats:
    por.setdefault(escena_de((b["t0"] + b["t1"]) / 2), []).append(b)
out = {}
for esc, bs in por.items():
    tramos = FUENTES.get(esc) or FUENTES["intro"]
    total = sum(h - d for _, d, h in tramos)
    for k, b in enumerate(bs):
        pos = total * k / max(1, len(bs))
        dur = b.get("clip_s", b["t1"] - b["t0"])
        for vid, d, h in tramos:
            if pos < h - d:
                out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": round(max(d, min(d + pos, h - dur)), 1)}
                break
            pos -= h - d


def beat_en(t):
    for b in beats:
        if b["t0"] - 1e-6 <= t < b["t1"]:
            return b["id"]


FIJOS = {}
# ventanas de clip real DENTRO de las tomas Atlas (U13): «… (VID @SEG)» en atlas/tomas/_ventanas.json
import re  # noqa: E402
_VJ = "atlas/tomas/_ventanas.json"
for vs in (json.load(open(_VJ, encoding="utf-8")) if os.path.exists(_VJ) else {}).values():
    for a, b, nota in vs:
        m = re.search(r"([\w-]{11}) @(\d+)", nota)
        if m and beat_en(a + .1):
            FIJOS[beat_en(a + .1)] = (m.group(1), max(0, int(m.group(2)) - 1))
for e in tl:
    ms = [m for m in MOM.get(e["id"], []) if m[0] not in SOLO]
    fr = e.get("frases", [])
    if not ms or not fr:
        continue
    puntos = [fr[0]["t0"] + 0.3, (e["t0"] + e["t1"]) / 2, fr[-1]["t0"] + 0.3]   # «Número X», mitad, remate
    for (vid, s, _nota), t in zip(ms, puntos):
        bid = beat_en(t)
        if bid and bid not in FIJOS and not any(v == vid and abs(d - (s - 1)) < 8 for v, d in FIJOS.values()):
            FIJOS[bid] = (vid, max(0, s - 1))
# por frase: (frase, palabras, video, segundo)
POR_FRASE = [("p7_2", "otra que sale en el parque de bomberos", "KfKwG6aiHYc", 1692)]   # 10-dic: PK_BQ solo 480p; ToughGamingGuy 1080p, reina 2 de 2 (Searchlight) 1691-1709
for key, frag, vid, seg in POR_FRASE:
    ws = next(f["words"] for e in tl for f in e["frases"] if f["key"] == key)
    w0 = frag.split()[0]
    t = next(w["s"] for w in ws if w["w"].strip(",.:;").lower() == w0)
    FIJOS[beat_en(t + .1)] = (vid, seg)
for k, (v, d) in FIJOS.items():
    out[k] = {"url": "https://youtu.be/" + v, "desde": d}
# nada se repite (§R58): un corte repartido a < 7 s de otro ya usado de la misma fuente se corre dentro de su tramo
TRAMO = {(v, d, h) for ts in FUENTES.values() for v, d, h in ts}
usados = [(o["url"][-11:], o["desde"]) for k, o in out.items() if k in FIJOS]
for b in beats:
    k = b["id"]
    if k in FIJOS or k not in out:
        continue
    v, d0 = out[k]["url"][-11:], out[k]["desde"]
    dur = b.get("clip_s", b["t1"] - b["t0"])
    propio = [(v, a, h) for vv, a, h in TRAMO if vv == v and a <= d0 <= h] or [(v, d0, d0 + 600)]
    otros = [t for t in FUENTES.get(escena_de((b["t0"] + b["t1"]) / 2), []) if t not in propio]
    hecho = False
    for vt, a, h in propio + otros:
        base = d0 if vt == v else a
        for d in [base] + [base + j * 7 for j in range(1, 40)] + [base - j * 7 for j in range(1, 40)]:
            if a <= d <= max(a, h - dur) and all(not (vv == vt and abs(dd - d) < 7) for vv, dd in usados):
                out[k] = {"url": "https://youtu.be/" + vt, "desde": round(d, 1)}
                v, hecho = vt, True
                break
        if hecho:
            break
    usados.append((v, out[k]["desde"]))
# 11-dic: revisión de las hojas medios_* (subagente, 5 cuadros por clip): enemigo equivocado, menús/Pip-Boy a pantalla
# completa, tramos repetidos → el corte que SÍ muestra al enemigo de la frase (§R69). Sin clip del gnomo: pegatina grande.
REVISION = {
    15: ("qyAXDCMgOnM", 46), 20: ("kCjd_CTybcM", 12), 21: ("bCvGYizEknI", 44), 22: ("bCvGYizEknI", 60),
    26: ("2Kg2Hv1Z7pA", 284), 27: ("2Kg2Hv1Z7pA", 380), 28: ("2Kg2Hv1Z7pA", 393), 29: ("2Kg2Hv1Z7pA", 546), 30: ("2Kg2Hv1Z7pA", 582),
    35: ("QlmjBQjj7Qo", 62), 40: ("WvQ6eGsrCHU", 28), 41: ("WvQ6eGsrCHU", 41), 43: ("WvQ6eGsrCHU", 50), 44: ("OTWHA0o9Ktg", 666),
    47: ("A5tugcZD7Xo", 0.4), 48: ("QsYA3yFqwjs", 53), 51: ("daW4y-Lb4jI", 25), 52: ("daW4y-Lb4jI", 36), 54: ("vEaKpRzBnCk", 16),
    55: ("daW4y-Lb4jI", 55), 56: ("VCJTfagXULc", 205), 58: ("VCJTfagXULc", 156), 60: ("VCJTfagXULc", 232), 61: ("VCJTfagXULc", 62),
    64: ("CXQvSCj_hiM", 14), 65: ("CXQvSCj_hiM", 46), 69: ("OTWHA0o9Ktg", 189), 72: ("tn2C-mGD8KE", 286), 73: ("OTWHA0o9Ktg", 995),
    74: ("OTWHA0o9Ktg", 1004.5), 80: ("lx6gUOlYsEs", 2), 82: ("FbMyjnNB8Tg", 66), 89: ("Us5nZgs2Oxs", 657), 90: ("EsS-lLRnqy8", 217),
    91: ("EsS-lLRnqy8", 231), 92: ("EsS-lLRnqy8", 240), 93: ("Us5nZgs2Oxs", 770), 94: ("Us5nZgs2Oxs", 800),
    97: ("WKEoQpGoZRI", 341.7), 98: ("jYYw8I0OZkE", 37), 99: ("jYYw8I0OZkE", 48), 100: ("9qcLx2p7K5U", 25), 101: ("9qcLx2p7K5U", 64),
    102: ("HbTBlnw9Uus", 96), 103: ("Byvb-NHlfKQ", 225.1), 104: ("HbTBlnw9Uus", 50), 108: ("T7Xplg3Jfk8", 12), 109: ("T7Xplg3Jfk8", 1),
}
REVISION.update({   # choques < 7 s con otros cortes de la misma fuente
    104: ("HbTBlnw9Uus", 36), 93: ("Us5nZgs2Oxs", 790), 13: ("qyAXDCMgOnM", 30), 18: ("kCjd_CTybcM", 25),
    25: ("2Kg2Hv1Z7pA", 544), 28: ("2Kg2Hv1Z7pA", 556), 29: ("2Kg2Hv1Z7pA", 580), 30: ("gRKXaLmXGto", 220),   # remate: ratas NORMALES a propósito
    56: ("VCJTfagXULc", 190), 60: ("VCJTfagXULc", 241),
    50: ("TaA4G-ErtP0", 34), 54: ("daW4y-Lb4jI", 45),   # vEaKpRzBnCk solo 480p   # ajBe9KPAEdI trae HUD de mod (HP:/DT:) — OCR del chequeo
})
REVISION.update({   # 2.ª revisión de los rehechos (subagente, tiras de 1 fps): Pip-Boy/menús, planos negros o repetidos, enemigo ausente
    3: ("HbTBlnw9Uus", 107), 5: ("EsS-lLRnqy8", 253), 13: ("6wy7UjpeYrw", 0), 20: ("bCvGYizEknI", 68), 25: ("2Kg2Hv1Z7pA", 240),
    28: ("2Kg2Hv1Z7pA", 399), 41: ("bb0YtVtNGoA", 355), 43: ("bb0YtVtNGoA", 362), 44: ("OTWHA0o9Ktg", 728), 52: ("daW4y-Lb4jI", 17),
    54: ("3B7C08AY13U", 44), 58: ("VCJTfagXULc", 220), 61: ("VCJTfagXULc", 72.6), 68: ("gPLatj-SmBc", 301.5), 69: ("OTWHA0o9Ktg", 205),
    82: ("lx6gUOlYsEs", 15), 93: ("Us5nZgs2Oxs", 797), 94: ("EsS-lLRnqy8", 274), 98: ("jYYw8I0OZkE", 34), 108: ("Byvb-NHlfKQ", 167),
    109: ("T7Xplg3Jfk8", 34),
    5: ("Us5nZgs2Oxs", 697), 24: ("2Kg2Hv1Z7pA", 544), 57: ("VCJTfagXULc", 100),   # choques < 7 s
})
REVISION.update({   # 3.ª: hojas de promesas — en el «Número N» el clip debe enseñar al enemigo (cuadros comprobados)
    17: ("bCvGYizEknI", 30), 23: ("bCvGYizEknI", 82), 31: ("lPp5HPYk41Q", 372), 36: ("lPp5HPYk41Q", 384),
    38: ("bb0YtVtNGoA", 343), 46: ("A5tugcZD7Xo", 115), 51: ("daW4y-Lb4jI", 0.5),
    70: ("tn2C-mGD8KE", 277.5), 72: ("tn2C-mGD8KE", 287.5),
})
for n, (v, d) in REVISION.items():
    out["scene-%03d" % n] = {"url": "https://youtu.be/" + v, "desde": d}
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), indent=1)
print(len(out), "beats con url+desde;", len(FIJOS), "fijos;", {e: len(v) for e, v in por.items()})
print("segundos sin voz por escena:", {e: round(sum(h - d for _, d, h in t)) for e, t in FUENTES.items()})
