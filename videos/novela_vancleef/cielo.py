# -*- coding: utf-8 -*-
"""¿Se ve cielo pelón o un hueco? (27-dic, nota de Edson: «se ve vacío, se ve un cielo»). CPU, sin GPU: python cielo.py [escenas] → previews/cielo_<escena>.jpg
Mira cada plano desde su cámara real, cada 0.5 s, contra los sets TAL como los pinta el motor (solo la cara de enfrente) y avisa de:
VACÍO: en un lugar cerrado se ve el fondo · PELÓN: en un exterior el cielo baja hasta el horizonte (menos de 3° sobre él) en más de un octavo del ancho · OCULTA: piezas que el motor esconde por quedar en el 2 % de abajo de la caja (así desapareció el piso de la bodega)."""
import math, os, sys, numpy as np
from PIL import Image, ImageDraw
import prev, traza
from recorta_wmo import leer
sys.stdout.reconfigure(encoding="utf8", errors="replace"); TODAS = "sopa asamblea cien obra carta despedida encargo escolta".split(); W, H = 256, 144
def ocultas(sets):
    C = []
    for g in sets:
        j, _ = leer(g)
        for n in j["nodes"]:
            if "mesh" not in n or "matas" in n.get("name", ""): continue
            q = [j["accessors"][p["attributes"]["POSITION"]] for p in j["meshes"][n["mesh"]]["primitives"]]; d = np.array(n.get("translation", (0, 0, 0))); C.append((n.get("name", "?"), np.min([a["min"] for a in q], 0) + d, np.max([a["max"] for a in q], 0) + d))
    lo, hi = np.min([c[1] for c in C], 0), np.max([c[2] for c in C], 0); return [(n, b[1]) for n, a, b in C if b[1] < lo[1] + .02 * (hi[1] - lo[1]) and n not in ("ancla",) and (b - a)[[0, 2]].max() > 1]
def revisa(n, paso=.5):
    T = prev.Toma(n); a, b = T.D["de"], T.D["a"]; L = [(g, 0, 0, 0, 0, 1, "matas") for g in T.sets]; cerrado = T.sets[0].endswith(("bodega.glb", "camarote.glb", "barco.glb", "torre.glb")); R, F = [], []
    for q in ocultas(T.sets): print(f"{n}: OCULTA {q[0]} (techo de la pieza en y = {q[1]:.2f})")
    for t in np.arange(a + .05, b, paso):
        i = max([k for k, p in enumerate(T.L) if p["de"] <= t + 1e-6] or [0]); o, m, f = T.camara(i, t); im = np.asarray(traza.foto(L, o, m, f, W, H, cielo=(255, 0, 255), niebla=1e7)).astype(int); s = (im[..., 0] > 250) & (im[..., 1] < 4) & (im[..., 2] > 250); d = np.array(m, float) - np.array(o, float); inc = math.asin(d[1] / np.linalg.norm(d)); Y = np.arctan((H / 2 - np.arange(H)) / (H / 2 / math.tan(math.radians(f) / 2))) + inc; bajo = (s & (Y < math.radians(3))[:, None]).any(0).mean(); k = s.mean()
        mal = k > .002 if cerrado else bajo > .125; R.append((t - a, i, k, bajo, mal)); mal and F.append((bajo if not cerrado else k, t - a, i, im))
    pl = {}; [pl.setdefault(r[1], []).append(r) for r in R if r[4]]; print(f"{n}: {len(R)} vistas, {sum(r[4] for r in R)} con {'VACÍO' if cerrado else 'PELÓN'} en {len(pl)} de {len(T.L)} planos")
    for i, q in pl.items(): print(f"   plano {i} · +{q[0][0]:.1f} a +{q[-1][0]:.1f} · fondo a la vista {max(r[2] for r in q):.0%} · horizonte pelón {max(r[3] for r in q):.0%} del ancho")
    F.sort(key=lambda q: -q[0]); S = Image.new("RGB", (6 * W, max(1, math.ceil(min(len(F), 24) / 6)) * H)); d = ImageDraw.Draw(S)
    for k, (v, t, i, im) in enumerate(F[:24]): S.paste(Image.fromarray(im.astype(np.uint8)), (k % 6 * W, k // 6 * H)); d.text((k % 6 * W + 4, k // 6 * H + 2), f"+{t:.1f} p{i}", (255, 255, 0))
    S.save(f"{traza.A}/previews/cielo_{n}.jpg", quality=86); return sum(r[4] for r in R)
if __name__ == "__main__":
    for n in sys.argv[1:] or TODAS: revisa(n)
