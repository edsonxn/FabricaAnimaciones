# -*- coding: utf-8 -*-
"""Escenario de la pantalla de creación de los orcos de Classic (ui_orc.m2, piezas originales) a tamaño real, cerrado con paredes de cañón: nada de cielo (R87).
python creacion.py → set/creacion.glb + creacion_alto.npz. El orco se para en 0,0 y mira a +z (la cámara)."""
import io, math, os, sys, numpy as np; A = os.path.dirname(os.path.abspath(__file__)); VC = os.path.join(A, "../novela_vancleef")
sys.path[:0] = [A + "/exp"]; from abre import abre; d, ac, img = abre(A + "/exp/crudo/ui_orc.glb"); os.chdir(VC); sys.path[:0] = [VC, os.path.join(A, "../novela_ermitano"), os.path.join(A, "../../nucleo/atlas3d")]
import lugar as L; from arma_set import Set; from PIL import Image, ImageFilter; from scipy.interpolate import griddata; from scipy.ndimage import gaussian_filter
K = 2.5; WX = "C:/FabricaPesados/wowexport/"; TG = "C:/tmp_gavilan/export/world/"; S = Set(); R = np.random.default_rng(11)
def gx(v): v = np.asarray(v, np.float64); return np.stack([-v[:, 2], v[:, 1], v[:, 0]], 1)
def tx(i, k=3, a="RGB"): im = Image.open(io.BytesIO(img(i))).convert(a); return im.resize((im.width * k, im.height * k), Image.LANCZOS)
def mat(im, n, alfa=False, dos=True, corte=.45):
    m = S.textura(im, n, .95, alfa=alfa); q = S.J["materials"][m]; q["doubleSided"] = dos
    if alfa: q.update(alphaMode="MASK", alphaCutoff=corte)
    return m
def normales(V, I):
    t = np.asarray(I).reshape(-1, 3); c = np.cross(V[t[:, 1]] - V[t[:, 0]], V[t[:, 2]] - V[t[:, 0]]); N = np.zeros_like(V); [np.add.at(N, t[:, q], c) for q in range(3)]; return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-9)
# ---- piezas originales: empalizada, pasto, estandartes, suelo, espada, varas, flechas (fuera el cielo, las nubes y el velo)
PISO = None
for i, n, alfa in ((0, "empalizada", 0), (1, "pasto", 1), (2, "estandarte", 1), (3, "estandarte2", 1), (4, "suelo", 0), (6, "espada", 1), (8, "varas", 1), (9, "flechas", 1)):
    p = d["meshes"][i]["primitives"][0]; V = ac(p["attributes"]["POSITION"]); I = ac(p["indices"]).ravel().astype(int); u, inv = np.unique(I, return_inverse=True); P = gx(V[u]) * K; N = gx(ac(p["attributes"]["NORMAL"])[u]); U = np.array(ac(p["attributes"]["TEXCOORD_0"])[u], np.float64)
    if i == 4: PISO = P.copy()
    m = mat(tx(p["material"], 4, "RGBA" if alfa else "RGB"), "o_" + n, bool(alfa)); S.malla(P, N, U, inv, m, n); print(n, P.min(0).round(1), P.max(0).round(1))
# ---- suelo que sigue hasta las paredes
def ruido(x, z, f, s): r = np.random.default_rng(s); return sum(np.sin(x * f * (1 + .7 * i) * math.cos(a) + z * f * (1 + .7 * i) * math.sin(a) + b) / (1 + i) for i, (a, b) in enumerate(zip(r.uniform(0, 6.3, 5), r.uniform(0, 6.3, 5)))) / 2.2
g = np.arange(-30, 30.01, .5); X, Z = np.meshgrid(g, g); H = griddata(PISO[:, [0, 2]], PISO[:, 1], (X, Z), "linear"); fuera = np.isnan(H); base = -1.25 + .22 * ruido(X, Z, .5, 3); H2 = np.where(fuera, base, H - .07); D = gaussian_filter(np.where(fuera, 1., 0.), 1.2); H2 = np.where(fuera, H2, H2 - .25 * D)
V = np.stack([X.ravel(), H2.ravel(), Z.ravel()], 1); n = len(g); a = (np.arange(n - 1)[:, None] * n + np.arange(n - 1)).ravel(); I = np.stack([a, a + n, a + 1, a + 1, a + n, a + n + 1], 1).ravel(); N = normales(V, I); N *= np.sign(N[:, 1:2])
ti = lambda f, l=1024: Image.open(WX + "tileset/durotar/" + f + ".png").convert("RGB").resize((l, l), Image.LANCZOS); S.malla(V, N, np.stack([V[:, 0], V[:, 2]], 1) / 5.2, I, mat(ti("durotardirt"), "tierra"), "tierra")
# ---- paredes del cañón: anillo irregular, con repisas, más alto que cualquier encuadre
nt, nh = 220, 60; T_ = np.linspace(0, 2 * np.pi, nt + 1); h = np.linspace(0, 1, nh + 1); TT, HH = np.meshgrid(T_, h); ALT = 27.
rr = 14.5 + 2.2 * np.sin(3 * TT + 1) + 1.4 * np.sin(7 * TT + 2.2) + .7 * np.sin(17 * TT) - 4.5 * HH ** 1.5; yy = -2 + ALT * HH
rr += 1.0 * np.abs(((yy * .33 + .6 * np.sin(4 * TT)) % 1) - .5) + .55 * ruido(TT * 14, yy, 1.1, 8) + .35 * np.abs(ruido(TT * 40, yy * 1.6, 1.2, 9)); rr[:, -1] = rr[:, 0]
V = np.stack([rr * np.cos(TT), yy, -1.5 + rr * np.sin(TT)], -1).reshape(-1, 3); w = nt + 1; a = (np.arange(nh)[:, None] * w + np.arange(nt)).ravel(); I = np.stack([a, a + w, a + 1, a + 1, a + w, a + w + 1], 1).ravel(); N = normales(V, I); N *= -np.sign((N * (V - [0, 0, -1.5])).sum(1))[:, None]
im = np.asarray(ti("durotarrock"), np.float32); g_ = im.mean(-1, keepdims=True); im = (im * .5 + g_ * .5) * np.float32([1.12, .88, .74]); S.malla(V, N, np.stack([TT.ravel() * 14 / 5.5, yy.ravel() / 5.5], 1), I[::-1], mat(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)), "canon"), "canon")
# tapa muy arriba, por si acaso
c = np.array([[0, ALT - 2.2, -1.5]]); b = V[-w:]; V2 = np.concatenate([c, b]); I2 = np.array([[0, k + 1, k + 2] for k in range(nt)]).ravel(); S.malla(V2, np.tile([0., -1, 0], (len(V2), 1)), V2[:, [0, 2]] / 5.5, I2[::-1], mat(Image.fromarray(np.clip(im * .5, 0, 255).astype(np.uint8)), "tapa"), "tapa")
# ---- tiendas, braseros y trastes de orcos entre el escenario y la pared
def alto(x, z): return float(H2[int(round((z + 30) / .5)), int(round((x + 30) / .5))])
B = L.Bolsa([0, 0, 0], 60)
def pon(f, x, z, g=0, e=1., dy=0):
    a = math.radians(g); M = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]) * e; q = np.concatenate([p[3].reshape(-1, 3) for p in L.obj(TG + f)]); print(f.split("/")[-1], q.min(0).round(1), q.max(0).round(1)); B.mete(TG + f, M, np.array([x, alto(x, z) + dy, z]))
O_ = "generic/orc/passivedoodads/"
for q in ((O_ + "tents/durotarorctent01.obj", -7.6, -6.6, 35), (O_ + "tents/durotarorctent02.obj", 8.2, -6.8, -40), (O_ + "lampposts/orcbrazier_lightpostbarrens.obj", -3.9, -3.2, 0), (O_ + "lampposts/orcbrazier_lightpostbarrens.obj", 4.3, -3.4, 90), (O_ + "barrelsandcrates/orcbarrel01.obj", 5.6, -2.2, 20), (O_ + "barrelsandcrates/orccrate01.obj", -5.6, -2.4, 30), (O_ + "barrelsandcrates/orcbarrel03.obj", -6.6, -1.6, 80)):
    try: pon(*q)
    except Exception as e: print("NO", q[0], repr(e)[:120])
B.cierra(S); S.guarda(A + "/set/creacion.glb")
g1 = np.arange(-240, 240.01, 1.); GX, GZ = np.meshgrid(np.clip(g1, -29, 29), np.clip(g1, -29, 29)); Hm = griddata(np.stack([X.ravel(), Z.ravel()], 1), np.where(fuera, H2, H).ravel(), (GX, GZ), "nearest"); np.savez_compressed(A + "/set/creacion_alto.npz", H=Hm, x0=-240.); print("suelo en 0,0:", Hm[240, 240], "| alrededor", Hm[239:242, 239:242].round(2).tolist())
