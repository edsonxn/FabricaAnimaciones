# -*- coding: utf-8 -*-
"""Choque de armas en canon (30-dic): python mide_choque.py <toma.json> <salida.json>  (dentro de turno.py; posa sin dibujar): hoja del bandido, espada, escudo y cabeza de Marda en yd del mundo, 15.20-15.95 a 60/s"""
import json, os, sys, tope, faulthandler; faulthandler.dump_traceback_later(600)
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as SV
from playwright.sync_api import sync_playwright
JS = """T => { const S = ESCENA3D, Y = _MY(1) - _MY(0), o = S.getObjectByName('actor_marda'), q = S.getObjectByName('actor_a2'), V = o.position.constructor, r = v => [v.x, v.y, v.z].map(x => +(x / Y).toFixed(4)), h = (a, n) => { let b = null; a.traverse(x => { if (x.name === 'bone_' + n) b ||= x; }); return b ? r(b.getWorldPosition(new V())) : null; };
  return T.map(t => { window.soloAnclas(t); S.updateMatrixWorld(true); const a = n => { const g = S.getObjectByName(n); return [.12, 1.03].map(x => r(g.localToWorld(new V(x, 0, 0)))); }, E = {}; for (const [k, z, n] of [['cab', o, 'Head'], ['esc', o, 'EXP_L1_Shield1'], ['mano', q, 'HandR'], ['codo', q, 'ElbowR'], ['hombro', q, 'ArmR'], ['mm', o, 'HandR']]) E[k] = h(z, n);
    return { t, hoja: a('a2:arma_garrote.glb'), espada: a('marda:arma_espada_gryan.glb'), ...E, ra2: [r(q.position), q.rotation.y], rm: [r(o.position), o.rotation.y] }; }); }"""
e = json.load(open(sys.argv[1], encoding="utf8")); de = e["de"]; e["modulos"] = [*(e.get("modulos") or []), "/nucleo/atlas3d/mide_cuerpo.js"]; e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia", "lampara")]; tmp = f"{A}/toma/_choque.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = SV.servidor()
try:
    with sync_playwright() as p:
        b, pg = tope.abre(p, f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); print("listo", flush=True)
        O = [pg.evaluate(JS, [round(de + 15.2 + k / 60, 5)])[0] for k in range(46)]
        for x in O: x["t"] = round(x["t"] - de, 4)
        json.dump(O, open(sys.argv[2], "w")); b.close()
finally: os.remove(tmp)
def seg(p1, q1, p2, q2):
    import numpy as np; p1, q1, p2, q2 = map(np.array, (p1, q1, p2, q2)); G = np.linspace(0, 1, 41); X = p1 + np.outer(G, q1 - p1); Z = p2 + np.outer(G, q2 - p2); D = np.linalg.norm(X[:, None] - Z[None], axis=2); i, j = np.unravel_index(D.argmin(), D.shape); return float(D[i, j]), G[i], G[j], (X[i] + Z[j]) / 2
for x in O:
    d, i, j, c = seg(*x["hoja"], *x["espada"]); f = seg(x["mano"], x["codo"], x["cab"], [x["cab"][0], x["cab"][1] + .2, x["cab"][2]])[0]; g = seg(x["codo"], x["hombro"], x["cab"], [x["cab"][0], x["cab"][1] + .2, x["cab"][2]])[0]; k = seg(*x["hoja"], x["cab"], [x["cab"][0], x["cab"][1] + .2, x["cab"][2]])[0]
    print(f"+{x['t']:.3f} hoja-espada {d:.2f} (hoja {i:.2f}, espada {j:.2f}) punto {[round(float(v), 2) for v in c]} · cabeza: antebrazo {f:.2f}, brazo {g:.2f}, hoja {k:.2f}")
