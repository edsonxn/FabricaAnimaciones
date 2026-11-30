# -*- coding: utf-8 -*-
"""Asigna a cada beat un clip REAL del juego de lo que se nombra (fo_yermo_capital) (url + desde), repartido a lo largo de los tramos buenos
de cada fuente. Tramos elegidos mirando las hojas `previews/_ref_<id>.jpg` (23-nov): fuera Pip-Boy, menús, tarjetas de
título/suscripción, textos de youtuber y overlays.        python _clips.py   → busquedas.json
"""
import json

from _fuentes import FUENTES, MOMENTOS   # agente de clips 30-nov: tramos mirados en previews/_ref_<id>.jpg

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
    tramos = FUENTES[esc]
    total = sum(h - d for _, d, h in tramos)
    for k, b in enumerate(bs):
        pos = total * k / max(1, len(bs))
        for vid, d, h in tramos:
            if pos < h - d:
                out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": round(d + pos, 1)}
                break
            pos -= h - d
# beats con el momento exacto que nombra la voz (MOMENTOS de _fuentes.py emparejados a mano con el texto de cada beat, 30-nov)
FIJOS = {"scene-001": ("ou2kfqzCgus", 90), "scene-002": ("ou2kfqzCgus", 352), "scene-006": ("EmGMKo_2ntc", 27),
         "scene-007": ("S92a5oNcyFw", 379), "scene-008": ("3hVgye18d1g", 89),
         "scene-011": ("DvTgaeuhXY4", 977), "scene-012": ("XN1nUoKJvkc", 21), "scene-014": ("qjikpeWUprI", 126),
         "scene-018": ("cAcqMofTh70", 9), "scene-020": ("cAcqMofTh70", 249), "scene-023": ("SbRMEV2suFk", 213), "scene-024": ("lNVw3Uy3M08", 153),
         "scene-027": ("Tk9g1L6fHe8", 24), "scene-028": ("5bbYGyoTqB8", 925), "scene-029": ("EmGMKo_2ntc", 27), "scene-031": ("FyUIrR_B3xo", 31),
         "scene-035": ("eiEESvv7GoQ", 24), "scene-036": ("8MYPI-Ccu6g", 59), "scene-037": ("5qucUyDINKg", 18), "scene-040": ("eiEESvv7GoQ", 120),
         "scene-041": ("Opp7_xHqwQU", 868), "scene-043": ("Pt7NA_yaV2A", 173), "scene-045": ("Opp7_xHqwQU", 389),
         "scene-048": ("p4ZozCmBXLE", 394), "scene-049": ("UIpXZkPEYWo", 37), "scene-050": ("X30zfaKzGJI", 56),
         "scene-058": ("2IVSteq0tYU", 438), "scene-059": ("24diFwqHYnA", 35), "scene-060": ("jfv11tD-lJo", 101),
         "scene-062": ("vKqSThPW5gE", 54), "scene-063": ("O6Bb_U0fLmw", 1451), "scene-064": ("O6Bb_U0fLmw", 1476),
         "scene-069": ("M0FZEHSHQNw", 340), "scene-070": ("FCLAkdN9_Hs", 175), "scene-071": ("UcayFZRi_iM", 44), "scene-072": ("vbWQA7npzVc", 93),
         "scene-075": ("e-ZLycuRLwc", 56),
         "scene-077": ("NSVRtHdVJjY", 27), "scene-078": ("aB4YL17uaZk", 137), "scene-079": ("aB4YL17uaZk", 36), "scene-081": ("fgHW9jWuxfs", 4),
         "scene-083": ("oJf6Itu5dQQ", 17), "scene-084": ("oJf6Itu5dQQ", 138), "scene-086": ("v4vatYl_T3Y", 173),
         "scene-088": ("_tDdlpBTbmo", 67), "scene-089": ("a_BHl_W69rQ", 204), "scene-093": ("SCDJpZvrm84", 1857),
         "scene-097": ("SEP9Y5-54UI", 39), "scene-098": ("xL-Npo-yNvU", 416), "scene-101": ("-93prbT7dmY", 39),
         "scene-103": ("DvTgaeuhXY4", 606), "scene-104": ("c0TilnYGgZQ", 136), "scene-105": ("NRdGIyKtxfk", 1714),
         "scene-107": ("K6nHc5RuGpo", 145),
         "scene-108": ("K6nHc5RuGpo", 337), "scene-110": ("ukudNVrXsJQ", 95), "scene-111": ("ukudNVrXsJQ", 21), "scene-112": ("uuiqt3U3i8E", 26),
         "scene-118": ("p4ZozCmBXLE", 768)}
FIJOS.update({   # tras mirar previews/medios_*.jpg (30-nov): menú de pausa, negro, banco de trabajo, HUD en polaco, otro personaje
    "scene-014": ("DvTgaeuhXY4", 985), "scene-026": ("EmGMKo_2ntc", 35), "scene-040": ("8MYPI-Ccu6g", 120),
    "scene-054": ("jfv11tD-lJo", 150), "scene-067": ("OE9HngXr-i4", 420), "scene-070": ("FCLAkdN9_Hs", 100),
    "scene-072": ("UcayFZRi_iM", 200), "scene-094": ("_tDdlpBTbmo", 90), "scene-109": ("DvTgaeuhXY4", 620),
    "scene-112": ("ukudNVrXsJQ", 35),
    # chequeo OCR 30-nov: subtítulos/diálogo del juego que ningún zoom deja fuera → otra fuente
    "scene-017": ("3hVgye18d1g", 95), "scene-034": ("eiEESvv7GoQ", 60), "scene-088": ("_tDdlpBTbmo", 120),
    "scene-095": ("ou2kfqzCgus", 120)})
for k, (v, d) in FIJOS.items():
    out[k] = {"url": "https://youtu.be/" + v, "desde": d}
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), indent=1)
print(len(out), "beats con url+desde;", {e: len(v) for e, v in por.items()})
