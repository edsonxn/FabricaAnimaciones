# -*- coding: utf-8 -*-
"""Brincos de un cuadro (30-dic): python mide_brinco.py <escena[:t0-t1]> …  (dentro de turno.py; posa sin dibujar, los 30 cuadros de cada segundo)
Marca la articulación que de un cuadro al siguiente se mueve ≥ .06 yd, ≥ 3 veces lo que venía moviéndose y ≥ 14 px a 1080p, o que arranca de golpe (de quieta a > .035 yd y 45 px más por cuadro: tomas 559), sin corte de por medio y estando en cuadro. Los golpes de pelea también salen: hay que mirarlos."""
import json, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as SV
from playwright.sync_api import sync_playwright
s = SV.servidor(); D = lambda a, b: sum((x - y) ** 2 for x, y in zip(a, b)) ** .5
with sync_playwright() as p:
    for esc in sys.argv[1:]:
        n, *x = esc.split(":"); z = time.time(); e = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); de = e["de"]; t0, t1 = map(float, x[0].split("-")) if x else (0, e["a"] - de); C = sorted(q["de"] - de for c in e["capas"] if c["tipo"] == "planos" for q in c["lista"])
        e["modulos"] = [*(e.get("modulos") or []), "/nucleo/atlas3d/mide_cuerpo.js"]; e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia", "lampara")]; tmp = f"{A}/toma/_br_{n}_{os.getpid()}.json"; json.dump(e, open(tmp, "w", encoding="utf8"))
        b = None
        try:
            b, pg = tope.abre(p, f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); K = range(round(t0 * 30), round(t1 * 30)); O = []
            for i in range(0, len(K), 150): O += pg.evaluate("T=>T.map(t=>medirCuerpos(t).o)", [round(de + k / 30, 5) for k in K[i:i + 150]])
            H = {}
            for i in range(2, len(O)):
                k = K[i]
                if any((k - 2) / 30 < c <= k / 30 + 1e-6 for c in C): continue
                for q, o in O[i].items():
                    a1, a2 = O[i - 1].get(q), O[i - 2].get(q)
                    if not a1 or not a2: continue
                    for j, w in o["p"].items():
                        sx = o["s"][j]; v, v0 = D(w, a1["p"][j]), D(a1["p"][j], a2["p"][j]); px = D((sx[0] * 960, sx[1] * 540), (a1["s"][j][0] * 960, a1["s"][j][1] * 540)); p0 = D((a1["s"][j][0] * 960, a1["s"][j][1] * 540), (a2["s"][j][0] * 960, a2["s"][j][1] * 540))
                        if (v > .06 and v > 3 * max(v0, .015) and px > 14 or v > .035 and v > 5 * max(v0, .005) and px - p0 > 45) and sx[2] and abs(sx[0]) < 1 and abs(sx[1]) < 1:
                            sg = O[i + 1].get(q) if i + 1 < len(O) else None; H.setdefault((k, q), []).append((round(v, 2), round(px), j, round(D(sg["p"][j], w), 2) if sg else None))
            print(f"== {n}: {len(O)} cuadros, {time.time() - z:.0f} s, {len(H)} avisos", flush=True)
            for (k, q), L in sorted(H.items()): print(f"   {k:5d} +{k / 30:.2f} {q:8s}", " ".join(f"{j} {v} yd {px} px (sigue {sg})" for v, px, j, sg in sorted(L, reverse=True)[:4]), flush=True)
            if x: json.dump([[k / 30, o] for k, o in zip(K, O)], open(f"{A}/toma/_brinco_{n}_{x[0]}.json", "w"))
        except Exception as x_: print(n, "ERROR", str(x_)[:300], flush=True)
        finally: b and b.close(); os.remove(tmp)
