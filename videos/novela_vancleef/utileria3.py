# -*- coding: utf-8 -*-
"""Utilería de «carta»: python utileria3.py → set/{sobre,pluma,bulto,bulto_ojos}.glb  (+ previews/_bulto.jpg)
bulto = la niña acostada de lado en la litera, tapada entera, con las botas de fuera; bulto_ojos = la cobija a media nariz y los ojos abiertos."""
import io, os, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A]
from utileria1 import papel, nuevo, sets1; import sets2, viste; from sets1 import malla_reja
from PIL import Image; from scipy import ndimage as nd
BOTA = "world/generic/human/passivedoodads/clothing/bootsleatherbrown01.glb"
def sobre(d, W, H):
    d.line([(0, 0), (W // 2, int(H * .62)), (W, 0)], fill=(120, 92, 60), width=5); c = (W // 2, int(H * .60)); r = int(H * .17)
    d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=(128, 18, 16)); d.ellipse((c[0] - r * .66, c[1] - r * .66, c[0] + r * .66, c[1] + r * .66), outline=(74, 8, 8), width=7)
def pluma():
    """punta en el origen, cañón hacia +y"""
    s, v = nuevo(); c = s.textura(Image.new("RGB", (8, 8), (222, 214, 196)), "canon"); b = s.textura(Image.new("RGB", (8, 8), (196, 202, 210)), "barba"); s.J["materials"][b]["doubleSided"] = True
    sets2.viga(s, (0, 0, 0), (0, .30, 0), .006, .006, c, .5, "canon", (1, 0, 0)); y = np.linspace(.09, .33, 14); w = .030 * np.sin(np.clip((y - .08) / .26, 0, 1) * np.pi) ** .6
    P = np.stack([np.stack([w * k, y + .018 * abs(k), .010 * k * k + (y - .09) * .12], -1) for k in np.linspace(-1, 1, 7)], 1); malla_reja(s, P, P[..., :2] * 8, b, "barba"); s.guarda(A + "/set/pluma.glb")
PIES = -.58      # hasta aquí baja la cobija; más allá asoman las botas (30-dic: antes las tapaba y salían por encima de la tela)
def bulto(nombre, tapa):
    """origen: centro del colchón (su superficie en y = 0), cabeza hacia +z, cara hacia +x; tapa = hasta qué z llega la cobija"""
    s, v = nuevo(); L = list(viste.piezas(A + "/npc/nina.glb", "EyeGlow")); V = np.concatenate([p[0] for p in L]); V0 = V[:, 1].min(); k = 1.28 / (V[:, 1].max() - V0)
    gira = lambda P: np.stack([P[:, 0], -P[:, 2], P[:, 1]], -1); acuesta = lambda P: gira(P) * k + (0, 0, -V0 * k - .60)
    Q = np.concatenate([acuesta(p[0]) for p in L]); bajo = np.percentile(Q[:, 1], 2); Q = Q - (0, bajo, 0)
    sin_pies = lambda P, I: (lambda T: T[acuesta(P)[T][:, :, 2].min(1) > -.50].reshape(-1))(np.asarray(I).reshape(-1, 3))      # los pies descalzos se asomaban por encima de las botas
    for i, (P, N, U, I, m) in enumerate(L): I = sin_pies(P, I); s.malla(acuesta(P) - (0, bajo, 0), gira(N), U, I, s.textura(Image.open(io.BytesIO(m[0])), f"n{i}", .85, alfa=m[1] == "MASK"), f"n{i}")
    # la cobija cae en talud (27-dic: con los lados a plomo parecía una caja roja) y remata en un dobladillo grueso y claro
    n = 120; gx, gz = np.linspace(-.46, .80, n), np.linspace(PIES, tapa, n); H = np.zeros((n, n)); g = np.linspace(-1, 1, 90); AX, AZ = np.meshgrid(g, g); AY = .17 * np.clip(1 - np.maximum(abs(AX), abs(AZ)) ** 3.2, 0, 1) ** .55 * (1 - .35 * np.exp(-(AX ** 2 + AZ ** 2) * 5)); bx, bz = np.meshgrid(np.linspace(-.17, .21, 30), np.linspace(-.62, -.40, 20)); Q = np.concatenate([Q, np.stack([AX * .34 + .03, AY + .02, AZ * .24 + .58], -1).reshape(-1, 3), np.stack([bx, .24 + 0 * bx, bz], -1).reshape(-1, 3)])      # la tela también pasa por encima de la almohada y de las cañas de las botas
    d = (Q[:, 2] <= tapa + .05) & (Q[:, 2] >= PIES - .05); px, pz = gx[1] - gx[0], gz[1] - gz[0]
    ix, iz = (np.clip(((q - g[0]) / (g[-1] - g[0]) * (n - 1)).round().astype(int), 0, n - 1) for q, g in ((Q[:, 0], gx), (Q[:, 2], gz))); np.maximum.at(H, (iz[d], ix[d]), Q[d, 1])
    H = nd.gaussian_filter(nd.grey_dilation(H, (7, 7)), 1.6); K = 34; ky, kx = np.mgrid[-K:K + 1, -K:K + 1]; H = nd.grey_dilation(H, structure=-1.15 * np.hypot(kx * px, ky * pz)); H = nd.gaussian_filter(np.maximum(H, 0), 2.4)
    X, Z = np.meshgrid(gx, gz); an = np.clip(H / .22, 0, 1); H = np.maximum(H + .040 + an * (.014 * np.sin(X * 21 + Z * 11) * np.sin(Z * 13 - X * 5) + .011 * np.sin(Z * 34 + X * 9 + 2 * np.sin(X * 7))), .012); H[:, 0] = H[:, -1] = 0
    X = X + .02 * np.sin(Z * 12) * (np.arange(n) > n - 14); cola = [(.018, -.006), (.030, -.022), (.030, -.042), (.016, -.056), (-.012, -.058)]
    X, H, Z = (np.vstack([M, *[M[-1:] * 1. + k for k in ks]]) for M, ks in ((X, [0] * 5), (H, [q[1] for q in cola]), (Z, [q[0] for q in cola]))); X, H, Z = (np.vstack([M[:1] * 1. + k, M]) for M, k in ((X, 0), (H, -.030), (Z, -.012))); H = np.maximum(H, .004)      # dobladillo del lado de los pies
    rng = np.random.default_rng(4); im = np.full((512, 512, 3), (104, 46, 38), np.float32); im[:, ::64] *= .7; im[:, 200:236] = (150, 116, 74); im *= (.80 + .34 * nd.gaussian_filter(rng.random((512, 512)), 1.2))[..., None]; im[470:] = (176, 150, 112); im[470:474] = im[504:508] = (96, 70, 44)
    U_ = np.stack([X * 2, np.clip(1 - (tapa - Z) / 1.1, 0, .995)], -1); m = s.textura(Image.fromarray(im.clip(0, 255).astype(np.uint8)), "cobija", .95); s.J["materials"][m]["doubleSided"] = True; malla_reja(s, np.stack([X, H, Z], -1), U_, m, "cobija")
    sets1.mete(v, os.path.join(sets1.WX, BOTA), .02, .205, -.86, (.5, .5, .5, .5), .80)
    g = np.linspace(-1, 1, 22); PX, PZ = np.meshgrid(g, g); PY = .17 * np.clip(1 - np.maximum(abs(PX), abs(PZ)) ** 3.2, 0, 1) ** .55 * (1 - .35 * np.exp(-(PX ** 2 + PZ ** 2) * 5)); b = s.textura(Image.new("RGB", (8, 8), (206, 198, 180)), "almohada", .95); s.J["materials"][b]["doubleSided"] = True; malla_reja(s, np.stack([PX * .34 + .03, PY, PZ * .24 + .58], -1), np.stack([PX, PZ], -1), b, "almohada"); v.cierra() if hasattr(v, "cierra") else None; s.guarda(f"{A}/set/{nombre}.glb"); print(nombre, Q.min(0).round(2), Q.max(0).round(2))
if __name__ == "__main__":
    papel("sobre", .20, .13, sobre, .002); pluma(); bulto("bulto", .72); bulto("bulto_ojos", .485)
