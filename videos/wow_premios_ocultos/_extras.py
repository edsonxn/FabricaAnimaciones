# -*- coding: utf-8 -*-
"""Extras (31-dic): tramos reales de la misma zona que entran ANTES de repetir un clip (los usa _colocar.py, campo extra=True).
Correr después de _cortar.py y _prestados.py:  python _extras.py"""
import json, os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
import _cortar as K
XZ, KY, UP, RV, UW, L2, OI, FQ = "XztAXwcfKME", "KY6uK4GaF8c", "uPy9cY7ZEDA", "RVakV_CVtGk", "uWDpryWfG_Y", "L2khCHrHFX0", "Oin1fK3-iNo", "FqX4iqC5o4U"
# frase: [(video, desde, hasta) del crudo | ("V"/"O", escena) de wow_premios_viaje / wow_oro_1_30]
X = {
    "gancho_4": [(XZ, 443, 450)], "p10_0": [(XZ, 380, 392.5)], "p10_2": [(XZ, 427, 433)], "p10_3": [(XZ, 407, 414), (XZ, 420, 427)], "p10_5": [(XZ, 950, 962), (XZ, 962, 967)],
    "p9_5": [("V", 94)], "p9_6": [("V", 4), ("V", 82)],
    "p8_0": [("O", 14)], "p8_1": [("O", 7)], "p8_2": [("O", 15)], "p8_4": [("O", 7), ("O", 14)], "p8_5": [("V", 16)], "p8_6": [("O", 16), ("V", 16), ("O", 15)],
    "p7_0": [("V", 83)], "p7_1": [("V", 5), ("V", 6)], "p7_2": [("V", 6, 4.7), ("V", 15)], "p7_3": [("V", 93)], "p7_4": [("V", 84), ("V", 85)], "p7_5": [("V", 85), ("V", 84)], "p7_6": [("V", 84), ("V", 85), ("V", 83)],
    "p6_0": [("O", 157), ("O", 158)], "p6_1": [("O", 151)], "p6_2": [("O", 174)], "p6_3": [("O", 158)], "p6_4": [("O", 174), ("O", 157)],
    "p5_0": [(KY, 57, 68)], "p5_1": [(KY, 6, 15), (KY, 45, 51)], "p5_4": [(KY, 92, 95)], "p5_5": [(KY, 6, 15), (KY, 27, 30), (KY, 92, 95)],
    "p3_0": [(UP, 19, 23)], "p3_1": [(UP, 34, 41), (UW, 240, 254)], "p3_2": [(RV, 4, 16)], "p3_7": [(UP, 23, 27), (UP, 34, 41), (UW, 240, 254)],
    "p2_0": [(L2, 36, 44), (L2, 16, 21)], "p2_1": [("V", 90)], "p2_3": [("V", 87), (L2, 20, 27)], "p2_4": [("O", 68)], "p2_5": [("V", 50), ("O", 68)], "p2_6": [("V", 91), ("V", 90)], "p2_7": [(L2, 32, 36)],
    "p1_2": [(FQ, 43, 50), (FQ, 97, 106)], "p1_6": [(FQ, 88.5, 92)], "cierre_0": [(XZ, 385, 392), (UP, 29, 34)], "cierre_1": [("O", 177), ("O", 117), ("V", 14)], "cierre_3": [(OI, 125, 131), (FQ, 97, 106)],
}
d = json.load(open("bodega/indice.json", encoding="utf-8")); C = [c for c in d["clips"] if not c.get("extra")]
for c in C: c.setdefault("_firma", f"{c['video']}|{c['ini']}|{c['fin']}|prestado")
for fr, L in X.items():
    for k, t in enumerate(L, 1):
        o = f"{fr}_x{k}.mp4"
        if t[0] in "VO":
            car = "../wow_premios_viaje" if t[0] == "V" else "../wow_oro_1_30"; s = f"scene-{t[1]:03d}"; p = f"{car}/medios/{s}.mp4"; a = 0
            f = json.load(open(f"{car}/fuentes.json", encoding="utf-8")).get(s, {}); v = f.get("video") or f"{car[3:]}:{s}"; ini = float(f.get("desde") or 0)
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout) - .5
            if len(t) > 2: a = t[2]; ini += a; dur -= a      # salta ventanas abiertas y rocas que tapan la cámara
            vf = "scale=1920:1080,fps=30,setsar=1"; canal, tit = f.get("canal") or "", f"{car[3:]} {s}"
        else:
            v, ini, z = t; p, i, nom = K.fuente(v, ini, z)
            if not p: print("sin crudo", fr, t); continue
            a, dur, vf = ini - i, z - ini, K.filtro(v, None); m = K.META.get(nom, {}); canal, tit = m.get("canal", ""), m.get("titulo", "")
        firma = f"{v}|{ini}|{ini + dur:.2f}|{vf}"
        if not os.path.exists("bodega/" + o) or fr in ("p2_3", "p7_2"):
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "4", "-ss", f"{a:.2f}", "-i", p, "-t", f"{dur:.2f}", "-an", "-vf", vf, "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
                            "-pix_fmt", "yuv420p", "bodega/" + o], check=True)
        C.append(dict(archivo=o, frase=fr, n=k, video=v, canal=canal, titulo=tit, ini=ini, fin=ini + dur, dur=round(dur, 2), se_ve="extra de la misma zona", extra=True, _firma=firma))
d["clips"] = C; json.dump(d, open("bodega/indice.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("extras", sum(1 for c in C if c.get("extra")))
