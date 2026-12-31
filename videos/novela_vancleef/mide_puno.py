# -*- coding: utf-8 -*-
"""Palo contra puño y martillo contra cara (30-dic): python mide_puno.py  (dentro de turno.py; posa sin dibujar)
1) sopa2: hueco del puño de quienes llevan antorcha (yd: frente, arriba, derecha, desde HandR/HandL) → corrige `corre` de fila1 y fila8 en toma/_t40_sopa2.json. 2) obra: distancia de la cabeza del martillo a la piel de la cara de Edwin."""
import json, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as SV
from playwright.sync_api import sync_playwright
s = SV.servidor()
def cara():
    """huesos que cuelgan de Head en el modelo de Edwin (cara y pelo)"""
    import struct; g = [c for c in json.load(open(f"{A}/toma/obra.json", encoding="utf8"))["capas"] if c.get("id") == "edwin" and c["tipo"] == "actor"][0]["gltf"]; b = open(R + g, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; N = json.loads(b[20:20 + n])["nodes"]; S = set()
    def baja(i): S.add(N[i].get("name")); [baja(j) for j in N[i].get("children", [])]
    baja([i for i, x in enumerate(N) if x.get("name") == "bone_Head"][0]); return S | {q.replace("bone_", "") for q in S if q}
def abre(p, esc):
    e = json.load(open(f"{A}/toma/{esc}.json", encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia", "lampara")]; tmp = f"{A}/toma/_puno_{esc}.json"; json.dump(e, open(tmp, "w", encoding="utf8"))
    b, pg = tope.abre(p, f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); print(esc, flush=True); return e["de"], b, pg, tmp
with sync_playwright() as p:
    de, b, pg, tmp = abre(p, "sopa2"); H = {}
    for q, m in (("tomas", "R"), ("fila1", "R"), ("fila4", "L"), ("fila8", "R")):
        for t in (38.8, 43., 50.):
            r = pg.evaluate("([t,a,L])=>medirMano(t,a,L)", [de + t, q, ["Hand" + m] + [n + x + m for n in ("IndexFinger", "MiddleFinger", "RingFinger", "PinkyFinger") for x in ("", "Tip")]])
            V = [v for k, L in r.items() if k != "Hand" + m for v in L]; c = [(min(v[i] for v in V) + max(v[i] for v in V)) / 2 for i in range(3)]; me = [sum(v[i] for v in V) / len(V) for i in range(3)]; H[q, t] = c; print(q, t, "centro caja", [round(x, 3) for x in c], "media", [round(x, 3) for x in me], "caja", [[round(min(v[i] for v in V), 3), round(max(v[i] for v in V), 3)] for i in range(3)], flush=True)
    b.close(); os.remove(tmp)
    e = json.load(open(f"{A}/toma/sopa2.json", encoding="utf8"))
    for c in e["capas"]:
        if c.get("id") in ("fila1", "fila8") and c["tipo"] == "actor":
            h = H[c["id"], 38.8]; c["lleva"][0]["corre"] = [round(h[0], 3), round(h[1] - .34, 3), round(h[2], 3)]; print(c["id"], "corre", c["lleva"][0]["corre"], flush=True)
    json.dump(e, open(f"{A}/toma/_t40_sopa2.json", "w", encoding="utf8"), ensure_ascii=False)
    de, b, pg, tmp = abre(p, "obra"); CARA = cara()
    for t in [round(x / 30, 4) for x in (*range(744, 751), *range(890, 897))]:
        L = pg.evaluate("([t,a,n])=>medirPiel(t,a,n)", [de + t, "edwin", "edwin:martillo.glb"]); C = [q for q in L if (q[4] ** 2 + (q[5] - .1) ** 2 + q[6] ** 2) ** .5 < .26 and q[0] in CARA]
        d = lambda q, B: sum(max(l - x, 0, x - h) ** 2 for x, (l, h) in zip(q[1:4], B)) ** .5
        w = lambda B: min(((round(d(q, B), 3), q[0]) for q in C), default=None); print(f"+{t:.2f}", len(C), "cabeza del martillo", w(((.269, .331), (-.085, .13), (-.031, .031))), "mango", w(((-.055, .27), (-.02, .02), (-.02, .02))), flush=True)
    b.close(); os.remove(tmp)
