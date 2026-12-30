# -*- coding: utf-8 -*-
"""¿Qué pieza de una toma se acuerda del cuadro anterior? (el turbo exige que no haya ninguna)
python memoria.py <toma.json> <cuadro> [calienta=3] [desde0]   → llega de corrido y de golpe al mismo cuadro y lista lo que quedó distinto. Sin tarjeta."""
import json, os, sys, time
os.environ["FAB_SIN_GPU"] = "1"
AQUI = os.path.dirname(os.path.abspath(__file__)); K = os.path.abspath(os.path.join(AQUI, "../../../nucleo/atlas3d")); sys.path.insert(0, K)
import render as R, servidor as S, turbo as T
from playwright.sync_api import sync_playwright
toma, n = sys.argv[1], int(sys.argv[2]); cal = int(sys.argv[3]) if len(sys.argv) > 3 else 3; cero = "desde0" in sys.argv
E = json.load(open(toma, encoding="utf-8")); E["modulos"] = E.get("modulos", []) + ["/videos/_kit_atlas3d/turbo_prueba/memoria.js"]; E["ancho"], E["alto"] = 320, 180
tmp = os.path.join(AQUI, f"_mem_{os.getpid()}_" + os.path.basename(toma)); json.dump(E, open(tmp, "w", encoding="utf-8")); s = S.servidor(); r = []; t0 = time.time()
with sync_playwright() as p:
    for ini in (int(os.environ.get("MEM_DESDE", "0")), max(0, n - cal)):
        b, pg = R.abrir(p, R.url_de(tmp, s.server_address[1]), 320, 180, T.SEMILLA); print("abierta", round(time.time() - t0), "s", flush=True)
        for i in ([0] if cero and ini else []) + list(range(ini, n + 1)):
            x = pg.evaluate("([t,i,d])=>{window.__semilla(i*7919+1);return window.huella(t,d)}", [E["de"] + i / 30, i, i == n])
        r.append(x); b.close()
a, c = r; D = []
def orden(x):                                              # las piezas gemelas cargan en cualquier orden: se emparejan por dónde están, no por número
    G = {}
    for k, v in x.items(): G.setdefault(k.split("#")[0], []).append(v)
    return {f"{k}#{i}": v for k, L in G.items() for i, v in enumerate(sorted(L))}
a, c = orden(a), orden(c)
for k in a:
    if k not in c: D.append((9, k, "falta")); continue
    d = max([abs(x - y) for x, y in zip(a[k], c[k])] or [0])
    if d > 2e-4: D.append((d, k, "visible %s/%s" % (a[k][0], c[k][0])))
print(len(a), "piezas;", len(D), "distintas")
for d in sorted(D, reverse=True)[:45]: print(round(d[0], 5), d[1][-130:], d[2])
os.remove(tmp)
