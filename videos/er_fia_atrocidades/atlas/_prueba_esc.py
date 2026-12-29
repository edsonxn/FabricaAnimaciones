# -*- coding: utf-8 -*-
"""Escenarios por sus cuatro lados: python -X utf8 _prueba_esc.py mesa|iglesia|raiz [indices…]  → _medir/esc_<n>.jpg (por turno.py; 8 muestras)"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault("FI_MUESTRAS", "8"); sys.path.insert(0, A)
import tomas as T
q = sys.argv[1]; solo = [int(x) for x in sys.argv[2:]]; DV = 66.7      # sin capa mapa, D = 66.7
def C(i, n, x, y, z, d, incl, giro, fov=50): return (n, T.cam(i, .5 + x / 100, .5 + z / DV, d, incl, giro, y=y, fov=fov))
if q == "mesa":
    V = [("salon desde el sur", 0, 1.5, 0, 5.0, 8, 0), ("salon desde el este", 0, 1.5, 0, 5.0, 8, 90), ("salon desde el norte", 0, 1.5, 0, 5.0, 8, 180), ("salon desde el oeste (arco al cuarto)", 0, 1.5, 0, 5.0, 8, -90), ("techo", 0, 3.4, 0, 4.2, -14, 20), ("mesa de cerca", 0, 1.0, 0, 3.2, 28, 30, 45),
         ("cuarto desde la puerta", 10.6, .9, .3, 3.2, 10, -90, 55), ("cuarto desde la chimenea", 9.6, .9, 0, 3.6, 12, 100, 55), ("cuarto: cama", 10.4, .75, 1.6, 2.7, 16, 200, 50), ("cuarto: norte", 9.6, 1.1, -1.4, 3.4, 8, 10, 55), ("cuarto en picado", 10.2, .4, .2, 3.6, 42, -60, 55), ("portón abierto", -5.5, 1.3, 0, 2.9, 6, 90, 55), ("cuarto de D", -8.6, .7, .1, 2.6, 18, 90, 60), ("cuarto de D hacia el salón", -7.4, .9, 0, 3.2, 10, -90, 55), ("maqueta sin techo", 1.6, 0, 0, 27, 52, 18, 45)]
    capa = dict(tipo="mesa_redonda_fi", u=.5, v=.5, dy=0, porton=[[10.4, 0], [10.6, 1]]); arriba, abajo, hor, nie, dens = "#0b0f16", "#0b0d12", "#141a24", "#3a4250", .012
elif q == "iglesia":
    V = [("nave desde la puerta", 0, 1.5, -.6, 5.6, 7, 0), ("nave desde el lecho", 0, 1.6, .6, 5.6, 8, 180), ("muro este", 0, 1.6, 0, 3.4, 5, -90, 60), ("muro oeste", 0, 1.6, 0, 3.4, 5, 90, 60), ("lecho", 1.6, .75, -.8, 3.1, 24, -28, 48), ("vestido", 1.8, .7, -.6, 2.0, 38, -8, 45), ("bóveda", 0, 3.6, -1.5, 4.4, -16, 10, 60), ("maqueta sin techo", 0, 0, 0, 17, 52, 18, 45)]
    capa = dict(tipo="iglesia_fi", u=.5, v=.5, dy=0); arriba, abajo, hor, nie, dens = "#1a130b", "#15100a", "#3a2a16", "#8a6a3c", .014
else:
    V = [("trono de frente (sur)", 0, 2.2, -3, 9, 5, 0), ("3/4 izquierda", 0, 2.0, -3, 9, 6, -38), ("3/4 derecha", 0, 2.0, -3, 9, 6, 38), ("mirando al este", 2, 2.4, 0, 9, 5, -90), ("mirando al sur", 0, 2.4, 3, 9, 5, 180), ("mirando al oeste", -2, 2.4, 0, 9, 5, 90), ("lecho de cerca", 0, .8, -2.6, 4, 14, 12, 45), ("arriba", 0, 1, -1, 17, 38, 10), ("ras del agua", 0, 1.6, -4, 11, 1.5, -14, 42)]
    capa = dict(tipo="raigambre_fi", u=.5, v=.5, dy=0); arriba, abajo, hor, nie, dens = "#3a2611", "#241a1c", "#7a5222", "#7a5630", .020
V = [v for i, v in enumerate(V) if not solo or i in solo]; K = []
for i, v in enumerate(V): _, c = C(i, *v); K.append(c)
if q != "raiz": capa["techo"] = [[len(V) - 1.6, 1], [len(V) - 1.5, 0]] if V[-1][0].startswith("maqueta") else 1
pro, ex = T.LUZ(aire=(), ras=dens, lejos=dens, g0=0, g1=len(V), color=nie, horizonte=0, rayo="#ffd9a0", muestras=8, exposicion=1.0)
pro["lente"]["apertura"] = 1.5; pro["sombraNubes"] = 0; pro["niebla"].update(rayos=0, alto=3)
ex["ambientacion"].update(sol=.02, relleno=.16); ex["ambientacion"]["rim"]["int"] = 0; ex["curva"] = False; ex["fondo"] = arriba
T.toma("_esc_" + q, 0, len(V), [capa, pro], K, **ex)
if os.environ.get("SECO"): raise SystemExit(q + " en seco: bien")
o = os.path.join(A, "_pruebas", q); os.makedirs(o, exist_ok=True); j = os.path.join(A, "tomas", f"_esc_{q}.json")
subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", j, o, "--cuadros"] + [str(i) for i in range(len(V))], cwd="C:/FabricaAnimaciones", check=True)
H = Image.new("RGB", (3 * 640, -(-len(V) // 3) * 360))
for i, v in enumerate(V):
    im = Image.open(f"{o}/a3d__esc_{q}_{i:05.2f}.jpg").convert("RGB"); im.resize((1280, 720)).save(f"{o}/v{i}.jpg", quality=88); im = im.resize((640, 360), Image.LANCZOS); ImageDraw.Draw(im).text((8, 6), v[0], fill="white", stroke_width=2, stroke_fill="black"); H.paste(im, (i % 3 * 640, i // 3 * 360))
H.save(os.path.join(A, "_medir", f"esc_{q}.jpg"), quality=88)
