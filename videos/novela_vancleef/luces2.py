# -*- coding: utf-8 -*-
"""Lumbres de la cubierta (27-dic, el Ajolote vio la llama despegada del plato y una bola partida encima): python luces2.py → set/luces_cubierta.glb y set/caseta.glb (la cara del castillo de proa vestida: portón, marcos, faroles, carga)
Brasero de fierro con patas, brasas y leños a la altura de la llama (nodos bras_N) y tres faroles (farol_cN)."""
import math, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A]
import numpy as np; from PIL import Image
from sets1 import nuevo, malla_reja; from sets2 import tx, viga, dobles, cub, farol, H as HD, W as WD
BRAS = ((5.3, 17.6), (17.0, 22.0), (6.3, 11.0), (13.0, 23.2)); FAR = ((9.95, 3.20, 13.55), (10.15, 2.01, 14.75), (15.6, 1.91, 12.6))
def punto(s, n, q):
    """nodo con un triángulo de 2 cm: luces_mundo no ve los nodos vacíos"""
    s.malla(np.array([[q[0], q[1], q[2]], [q[0] + .01, q[1], q[2]], [q[0], q[1] + .01, q[2]]]), np.tile([0, 1., 0], (3, 1)), np.zeros((3, 2)), np.array([[0, 1, 2]]), s._fi, n)
def torno(s, c, pr, mat, nombre, n=14, afuera=False):
    """perfil [(radio, alto)] alrededor de la vertical"""
    a = np.linspace(0, 2 * np.pi, n + 1); P = np.stack([np.stack([c[0] + np.cos(a) * r, np.full_like(a, c[1] + y), c[2] + np.sin(a) * r], -1) for r, y in pr], 1); U = np.stack(np.broadcast_arrays(a[:, None] / 2, np.linspace(0, 1, len(pr))[None]), -1); malla_reja(s, P, U, mat, nombre, afuera)
def brasero(s, x, z, k, H=.80, y=None):
    fi, br, le = s._fi, s._br, s._le; y = cub(x, z) if y is None else y; c = (x, y, z); rng = np.random.default_rng(40 + k)
    torno(s, c, [(.03, H - .17), (.20, H - .15), (.34, H - .04), (.40, H + .03), (.43, H + .03), (.36, H - .08), (.21, H - .20), (.03, H - .22)], fi, "brasero", afuera=True)      # el perfil empieza por dentro; al revés, el tazón salía con contorno blanco
    for i in range(3):
        a = 2.1 * i + .4 * k; q = lambda r, h: np.array([x + math.cos(a) * r, y + h, z + math.sin(a) * r]); viga(s, q(.40, 0), q(.27, H - .12), .05, .05, fi, 1., "pata_brasero", (math.sin(a), 0, -math.cos(a))); viga(s, q(.02, .30), q(.345, .30), .035, .035, fi, 1., "pata_brasero")
    torno(s, c, [(.37, H - .035), (.26, H + .035), (.12, H + .07), (.0, H + .08)], br, "brasas")
    for i in range(3): a = rng.uniform(0, 6.28); o = np.array([x, y + H + .07, z]); q = np.array([math.cos(a), 0, math.sin(a)]) * .27; viga(s, o - q + (0, -.03, 0), o + q * .8 + (0, .05 + .03 * i, 0), .075, .075, le, .6, "leno_brasero")
    punto(s, f"bras_{k}", (x, y + H + .06, z))
def materiales(s):
    r = np.random.default_rng(5); g = (r.random((64, 64, 1)) * 26 + np.array((46, 44, 46))).clip(0, 255).astype(np.uint8); s._fi = s.textura(Image.fromarray(g), "fierro", .5)
    from scipy.ndimage import gaussian_filter; n = gaussian_filter(r.random((128, 128)), 3, mode="wrap"); n = ((n - n.min()) / np.ptp(n))[..., None]; b = np.array((40, 22, 18)) + np.clip((n - .42) * 3, 0, 1) * np.array((215, 96, 14)); s._br = s.textura(Image.fromarray(b.clip(0, 255).astype(np.uint8)), "brasa_viva", .9)
    s.J["materials"][s._br].update(emissiveFactor=[1., .8, .6], emissiveTexture=dict(index=s.J["materials"][s._br]["pbrMetallicRoughness"]["baseColorTexture"]["index"])); s._le = s.textura(tx("deadminecarvedlog", c=(.36, .27, .20)), "leno")
def caseta():
    s, v = nuevo(); materiales(s); f = farol(); palo = s.textura(tx("deadminecarvedlog", c=(.66, .52, .38)), "palo_caseta"); tab = s.textura(tx("dreadnaughtdeck", c=(.72, .60, .46)), "tabla_caseta"); Z = lambda y: 29.7 - (y - 3.3) / 7.7 * 1.1; p = lambda x, y, d=.0: np.array([x, y, Z(y) - .10 - d]); up = (0, 0, 1)
    for x in (-5.9, -2.9, 2.5, 6.05): viga(s, p(x, 3.1), p(x, 10.9), .34, .30, palo, 1.5, "marco_caseta", up)
    for y in (3.35, 6.95, 10.8): viga(s, p(-6.1, y, .03), p(6.3, y, .03), .32, .30, palo, 1.5, "marco_caseta")
    for a, b in ((-5.8, -3.0), (6.0, 2.6)): viga(s, p(a, 7.1), p(b, 10.6), .22, .16, palo, 1.2, "cruz_caseta", up)
    c = -.2      # portón de dos hojas
    for x in (c - 1.55, c + 1.55): viga(s, p(x, 3.2, .06), p(x, 6.5, .06), .30, .30, palo, 1.2, "marco_porton", up)
    viga(s, p(c - 1.8, 6.5, .08), p(c + 1.8, 6.5, .08), .34, .36, palo, 1.2, "marco_porton")
    for i in range(8): x = c - 1.22 + i * .35; viga(s, p(x, 3.35, .02), p(x, 6.36 - .04 * (i % 3), .02), .32, .09, tab, 1.5, "porton", up)
    for y in (3.9, 5.7): viga(s, p(c - 1.36, y, .10), p(c - .06, y, .10), .16, .05, s._fi, 1., "bisagra"); viga(s, p(c + .06, y, .10), p(c + 1.36, y, .10), .16, .05, s._fi, 1., "bisagra")
    viga(s, p(c - .55, 4.75, .16), p(c + .55, 4.75, .16), .14, .10, palo, 1., "tranca")
    for k, x in enumerate((-2.3, 1.95)): q = p(x, 6.05, .62); viga(s, p(x, 6.25, 0), p(x, 6.30, .72), .09, .09, palo, 1., "brazo_farol", (0, 1, 0)); v.pon(f, q[0], q[1] - .52, q[2], 30 * k, .62); punto(s, f"farol_k{k}", (q[0], q[1] - .40, q[2]))
    y = lambda x, z: cub(x, z)
    for g, x, z, gi, e in (("crates/replacecrate01.glb", -4.5, 28.4, 8, 1), ("crates/replacecrate02.glb", -3.2, 28.2, 34, 1), ("@W", 3.4, 28.5, 0, 1), ("@W", 4.5, 28.7, 50, .92), ("ropes/cavekoboldropecoil.glb", 2.5, 27.6, 0, 1), ("sacks/plaguedgrainsack01.glb", 5.5, 28.3, 120, 1)):
        g = WD + "barrel/westfallbarrel01.glb" if g == "@W" else HD + g
        if v.ruta(g): v.pon(g, x, y(x, z), z, gi, e, apoya=True)
        else: print("falta", g)
    v.cierra(); dobles(s); s.guarda(A + "/set/caseta.glb")
if __name__ == "__main__":
    import shutil; o = A + "/set/luces_cubierta.glb"; os.path.exists(o.replace(".glb", "_v1.glb")) or shutil.copy(o, o.replace(".glb", "_v1.glb")); caseta()
    for sale in ("luces_cubierta", "luces_canon"):      # en la batalla ya no está la mesa de la asamblea: el farol que iba encima se quedaba colgado del aire
      s, v = nuevo(); materiales(s)
      for k, q in enumerate(BRAS): brasero(s, *q, k)
      for k, q in enumerate(FAR):
        if k < 2 and sale == "luces_canon": continue      # y en el piso quedaban en medio del duelo de Edwin y Sombra
        b = 2.97 if k == 0 and sale == "luces_cubierta" else cub(q[0], q[2]); v.pon(HD + "lanterns/generallantern01.glb", q[0], b, q[2], 40 * k, .36, apoya=True); punto(s, f"farol_c{k}", (q[0], b + .20, q[2]))
      v.cierra(); dobles(s); s.guarda(A + f"/set/{sale}.glb")
    __import__("os").system(f'python "{A}/retoca_glb.py" vidrio')      # v.pon apaga el vidrio de los faroles
