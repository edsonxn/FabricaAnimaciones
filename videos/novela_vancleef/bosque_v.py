# -*- coding: utf-8 -*-
"""Cierra el cielo de cada exterior con árboles REALES de los Páramos (Edson, 28-dic; RGC §R87, atlas3d_capas.md §15.5; receta de novela_comica_prueba/lugar_c.py).
  python bosque_v.py colina|camino|cocina|arroyo|torre → set/bosque_<lugar>.glb (anexo en comun1.LUGAR; no rehace el escenario)
Las cámaras y los actores salen de previews/cielo/cam_<escena>.json (mide_camara.py): ningún árbol a menos de su copa + aire de una cámara o de alguien. Las mallas se llaman lejos_* : capas_vancleef.js no les da sombra (con el sol bajo apagarían la acción)."""
import json, math, os, sys, numpy as np
from scipy.spatial import cKDTree
A = os.path.dirname(os.path.abspath(__file__)); import lugar as L, insp_glb
from sets1 import nuevo
T = "C:/tmp_gavilan/export/world/azeroth/westfall/passivedoodads/trees/"
#   nombre: (alto yd, radio de copa) a escala 1
M = {**{f"westfalltree0{k}": (21.3, 6.5) for k in range(1, 5)}, "westfalltreecanopy01": (55.9, 32.)}
# cinturones: (modelos, desde, hasta, paso, escala mín, escala máx) medidos desde el foco
CHICO = tuple(f"westfalltree0{k}" for k in range(1, 5)); COPA = ("westfalltreecanopy01",)
LUG = dict(
 colina=dict(set="colina", esc=("sopa", "tomas", "sopa2"), fijos=((26, -71, .84), (44, -66, .80), (62, -58, .80), (77, -47, .80), (29, 52, .88), (-24, -3, .90)), extra=((-13.4, -53.3, .95),), cin=((CHICO, 34, 60, 7.5, .85, 1.25), (COPA, 54, 108, 16, .62, .86), (CHICO, 60, 100, 9, 1.0, 1.5))),
 camino=dict(set="camino", esc=("camino",), cin=((CHICO, 30, 58, 7.5, .85, 1.25), (COPA, 52, 104, 15, .42, .62), (CHICO, 58, 95, 9, 1.0, 1.5))),
 cocina=dict(set="cocina", esc=("cocina",), cin=((CHICO, 26, 55, 7.5, .85, 1.25), (COPA, 50, 100, 15, .42, .62))),
 arroyo=dict(set="arroyo", esc=("escolta",), fijos=((71, -9, 1.02), (72, 16, .92), (-67, -22, 1.15), (-55, -47, 1.15), (-30, -60, 1.05)), cin=((CHICO, 34, 64, 7.5, .85, 1.25), (COPA, 54, 112, 16, .60, .84), (CHICO, 62, 105, 9, 1.0, 1.5))),
 torre=dict(set="torre", esc=("encargo",), cin=((CHICO, 34, 64, 8, .85, 1.25), (COPA, 55, 100, 15, .42, .62))))
def hace(n):
    q = LUG[n]; r = np.random.default_rng(7); S, v = nuevo(); C, G = [], []
    for e in q["esc"]:
        for _, k in json.load(open(f"{A}/previews/cielo/cam_{e}.json")): C.append(k["c"]); G += [a[1:] for a in k["act"] if abs(a[1]) < 200 and abs(a[3]) < 200]
    C, G = np.array(C), np.array(G); f = np.median(np.concatenate([C, G])[:, [0, 2]], 0); kc, kg = cKDTree(C[:, [0, 2]]), cKDTree(G[:, [0, 2]]); K = insp_glb.cajas(f"{A}/set/{q['set']}.glb"); su = np.concatenate([k[4][0] for k in K if k[4] and str(k[0]).startswith("suelo")]); ks = cKDTree(su[:, [0, 2]])
    # lo que ya ocupa sitio: vértices de casas, carretas, árboles… a más de medio metro del piso y a menos de 12 yd
    ob = np.concatenate([k[4][0] + (k[2] or (0, 0, 0)) for k in K if k[4] and not str(k[0]).startswith(("suelo", "matas"))]); h = ob[:, 1] - su[ks.query(ob[:, [0, 2]])[1], 1]; ko = cKDTree(ob[(h > .5) & (h < 12)][:, [0, 2]]); lim = np.abs(su[:, [0, 2]]).max() - 3
    B = L.Bolsa((0, 0, 0), 400); puestos, cu = [], {}
    for x, z, e in q.get("fijos", ()):      # donde el azar dejó un hueco: copa grande puesta a mano
        ra = 32 * e; print("  fijo", x, z, "cámara a", round(kc.query((x, z))[0], 1), "gente a", round(kg.query((x, z))[0], 1), "cosas a", round(ko.query((x, z))[0], 1), "copa", round(ra, 1)); B.mete(T + COPA[0] + ".obj", L.ry(r.uniform(0, 360)) * e, np.array([x, float(su[ks.query((x, z), 3)[1], 1].min()) - .6 * e, z])); puestos.append((x, z, ra))
    for mods, d0, d1, paso, e0, e1 in q["cin"]:
        for gx in np.arange(-d1, d1, paso):
            for gz in np.arange(-d1, d1, paso):
                x, z = f + (gx, gz) + r.uniform(-.45, .45, 2) * paso; d = math.hypot(x - f[0], z - f[1]); m = mods[r.integers(len(mods))]; e = r.uniform(e0, e1); ra = M[m][1] * e
                if not d0 < d < d1 or max(abs(x), abs(z)) > lim or kc.query((x, z))[0] < ra + 9 or kg.query((x, z))[0] < ra + 7 or ko.query((x, z))[0] < 2.2 or any(math.hypot(x - a, z - b) < .62 * min(ra, c) + 1.5 for a, b, c in puestos): continue
                y = float(su[ks.query((x, z), 3)[1], 1].min()); B.mete(T + m + ".obj", L.ry(r.uniform(0, 360)) * e, np.array([x, y - .6 * e, z])); puestos.append((x, z, ra)); cu[m] = cu.get(m, 0) + 1
    for x, z, e in q.get("extra", ()):      # huecos vistos después a 1080p: van al final para no barajar el bosque ya aprobado
        print("  extra", x, z, "cámara a", round(kc.query((x, z))[0], 1), "gente a", round(kg.query((x, z))[0], 1), "cosas a", round(ko.query((x, z))[0], 1), "copa", round(32 * e, 1)); B.mete(T + COPA[0] + ".obj", L.ry(40 + 77 * x) * e, np.array([x, float(su[ks.query((x, z), 3)[1], 1].min()) - .6 * e, z]))
    k = B.cierra(S)
    for nd in S.J["nodes"]:
        if str(nd.get("name", "")).startswith("g_"): nd["name"] = "lejos_" + nd["name"]
    S.guarda(f"{A}/set/bosque_{n}.glb"); print(n, "foco", f.round(1), cu, k // 1000, "mil triángulos")
if __name__ == "__main__":
    for q in sys.argv[1:]: hace(q)
