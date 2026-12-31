# -*- coding: utf-8 -*-
"""Escenarios de la parte 1 (además del barco): python sets2.py bodega torre colina arroyo → set/*.glb"""
import cv2, io, json, math, os, sys, csv, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import sets1, barco, lugar, viste
from sets1 import nuevo, malla_reja, WX
from recorta_wmo import leer
H = "world/generic/human/passivedoodads/"; W = "world/azeroth/westfall/passivedoodads/"; CR = A.replace("\\", "/") + "/exp/crudo/"
def tx(nombre, glb="az_deadmines_b", c=1.):
    j, B = leer(f"{CR}{glb}.glb"); m = next(m for m in j["materials"] if m["name"].lower().endswith(nombre)); v = j["bufferViews"][j["images"][j["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]["bufferView"]]; o = v.get("byteOffset", 0)
    im = Image.open(io.BytesIO(B[o:o + v["byteLength"]])).convert("RGB"); return Image.fromarray(np.clip(np.asarray(im, np.float32) * np.array(c), 0, 255).astype(np.uint8))
def viga(s, a, b, g, h, mat, uv=1.4, nombre="viga", arriba=(0, 1, 0)):
    """tablón de a hasta b, g de ancho y h de alto"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; l = np.cross(np.array(arriba, float), d); l /= np.linalg.norm(l); u = np.cross(d, l); P, N, U, I = [], [], [], []
    for n, t, w, e in ((u, l, g, h), (-u, l, g, h), (l, u, h, g), (-l, u, h, g)):
        k = len(P); c = n * e / 2
        for q, r in ((a, 0), (b, L)):
            for z in (-1, 1): P.append(q + c + t * z * w / 2); N.append(n); U.append([r / uv, (z + 1) / 2 * w / uv])
        I += [[k, k + 1, k + 2], [k + 1, k + 3, k + 2]] if np.dot(np.cross(t, d), n) < 0 else [[k, k + 2, k + 1], [k + 1, k + 2, k + 3]]
    for q, n in ((a, -d), (b, d)):
        k = len(P); [(P.append(q + l * y * g / 2 + u * z * h / 2), N.append(n), U.append([y * g / 2 / uv + .5, z * h / 2 / uv + .5])) for y in (-1, 1) for z in (-1, 1)]; I += [[k, k + 1, k + 2], [k + 1, k + 3, k + 2]]
    P, N, I = np.array(P), np.array(N), np.array(I); t = P[I]; mal = (np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]) * N[I[:, 0]]).sum(1) < 0; I[mal] = I[mal][:, ::-1]      # 27-dic: 10 de 12 caras miraban hacia adentro y el motor solo pinta la de enfrente (las «repisas flotantes» de la bodega eran las tapas)
    s.malla(P, N, np.array(U), I, mat, nombre)
def farol():
    """farol colgante sin su halo pintado (el halo lo pone luces_mundo)"""
    sal = A.replace("\\", "/") + "/set/_farol.glb"; q = nuevo()[0]
    for P, N, U, I, m in viste.piezas(os.path.join(WX, H + "hanginglanterns/generalhanginglantern01.glb"), None):
        if m[1] != "BLEND": i = q.textura(Image.open(io.BytesIO(m[0])), "farol", .6, alfa=m[1] == "MASK"); q.malla(P, N, U, I, i, "farol"); q.J["materials"][i].update(dict(alphaMode="MASK", alphaCutoff=.5) if m[1] == "MASK" else dict(emissiveFactor=[.9, .6, .25], emissiveTexture=q.J["materials"][i]["pbrMetallicRoughness"]["baseColorTexture"]))
    q.guarda(sal); return sal
def dobles(s): [m.__setitem__("doubleSided", True) for m in s.J["materials"]]
# ───────────────────────── la bodega
LB, AB, TB = 15., 5.6, 4.7      # medio largo (z), media manga (x) y alto (y). Rampa: baja de la escotilla (z = 9.5, y = 4.7) al piso (z = 0) por x = -3.2
def costado(t, z):
    """t 0 → quilla, 1 → techo; el casco se cierra hacia proa (z+)"""
    f = 1 - .42 * np.clip((z + 2) / (LB + 2), 0, 1) ** 2.2; y = TB * np.clip(t * 1.12 - .12, 0, 1); return AB * f * (.72 + .28 * np.sin(np.clip(t, 0, 1) * np.pi / 2) ** .8), y
def bodega():
    s, v = nuevo(); piso = s.textura(tx("dreadnaughtdeck", c=(.80, .74, .70)), "piso_bodega"); casco = s.textura(tx("tiledrustyplate", c=(1.05, .98, .92)), "casco_bodega"); palo = s.textura(tx("deadminecarvedlog", c=(.50, .38, .27)), "palo_bodega"); techo = s.textura(tx("bridgefloor_01", c=(1.15, 1.02, .90)), "techo_bodega"); tabla = s.textura(tx("bbay_plank", "transportship", (.80, .66, .56)), "tabla_rampa")
    s.suelo(lambda X, Z: X * 0, -6, 6, -LB, LB, 1., piso, 4.5, "piso_bodega")
    z = np.linspace(-LB, LB, 31); t = np.linspace(0, 1, 13); Tt, Zz = np.meshgrid(t, z)
    for l in (-1, 1): x, y = costado(Tt, Zz); malla_reja(s, np.stack([l * x, y, Zz], -1), np.stack([Zz / 3.6, y / 3.6], -1), casco, "casco_bodega", l > 0)
    HX, HZ = (-4.6, -1.8), (3.4, 9.6)                                 # escotilla
    for x0, x1, z0, z1 in ((-6, HX[0], -LB, LB), (HX[1], 6, -LB, LB), (HX[0], HX[1], -LB, HZ[0]), (HX[0], HX[1], HZ[1], LB)):
        g = np.stack(np.meshgrid(np.linspace(x0, x1, 5), np.linspace(z0, z1, 7)), -1); malla_reja(s, np.stack([g[..., 0], g[..., 0] * 0 + TB, g[..., 1]], -1), g[..., ::-1] / 3., techo, "techo_bodega")
    for k, zz in enumerate(np.arange(-LB + .8, LB, 2.6)):              # cuadernas y baos
        for l in (-1, 1):
            q = [np.array([l * (costado(np.array(tt), np.array(zz))[0] - .12), costado(np.array(tt), np.array(zz))[1], zz]) for tt in np.linspace(.1, 1, 6)]
            for a, b in zip(q, q[1:]): viga(s, a, b + (b - a) * .05, .34, .3, palo, nombre="cuaderna", arriba=(l, 0, 0))
        x = float(costado(np.array(1.), np.array(zz))[0])
        if HZ[0] < zz < HZ[1]: viga(s, (HX[1], TB - .2, zz), (x, TB - .2, zz), .34, .38, palo, nombre="bao")
        else: viga(s, (-x, TB - .2, zz), (x, TB - .2, zz), .34, .38, palo, nombre="bao")
    for zz in (-9.6, -1.8, 11.2): viga(s, (1.9, 0, zz), (1.9, TB - .35, zz), .42, .42, palo, nombre="puntal", arriba=(1, 0, 0)); [viga(s, (1.9, TB - 1.1, zz), (1.9 + l * .9, TB - .3, zz), .2, .2, palo, nombre="tornapunta", arriba=(0, 0, 1)) for l in (-1, 1)]
    for a, b in (((HX[0], HZ[0]), (HX[1], HZ[0])), ((HX[0], HZ[1]), (HX[1], HZ[1])), ((HX[0], HZ[0]), (HX[0], HZ[1])), ((HX[1], HZ[0]), (HX[1], HZ[1]))): viga(s, (a[0], TB, a[1]), (b[0], TB, b[1]), .3, .42, palo, nombre="brocal")
    zs = lambda r: -.6 + r * 9.9                                       # rampa
    for i in range(9): x = -4.25 + i * .262; viga(s, (x, .04, zs(0)), (x, TB + .02, zs(1)), .25, .09, tabla, 1.6, "rampa")
    viga(s, (-3.2, -.10, zs(0)), (-3.2, TB - .12, zs(1)), 2.2, .03, palo, 1.6, "fondo_rampa")      # tapa las juntas: a contraluz salía una raya blanca
    for r in np.linspace(.05, .97, 17): viga(s, (-4.3, r * TB + .10, zs(r)), (-2.1, r * TB + .10, zs(r)), .07, .06, palo, nombre="peldano")
    for x in (-4.25, -2.15): viga(s, (x, -.05, zs(.02)), (x, TB - .12, zs(1)), .18, .2, palo, nombre="larguero")
    for r in (.4, .72):
        for x in (-3.95 if r < .5 else -3.65, -2.2): viga(s, (x, 0, zs(r)), (x, r * TB - .1, zs(r)), .2, .2, palo, nombre="pata", arriba=(1, 0, 0))
    for zz, l in ((-LB, 1), (LB, -1)): x = np.linspace(-6, 6, 5); X, Y = np.meshgrid(x, np.linspace(0, TB, 4)); malla_reja(s, np.stack([X, Y, X * 0 + zz], -1), np.stack([X, Y], -1) / 3.6, casco, "mamparo", l < 0)
    K = H + "deadminepowderkeg/deadminepowderkeg.glb"; r = np.random.default_rng(5)
    def pila(x, z, n, m, h, giro=0):
        for k in range(h):
            for i in range(n - k):
                for j in range(m): v.pon(K, x + math.cos(giro) * (i + k * .5) * .66 + math.sin(giro) * j * .66 + r.normal(0, .02), k * .60, z - math.sin(giro) * (i + k * .5) * .66 + math.cos(giro) * j * .66, r.uniform(0, 360), 1., apoya=True)
    pila(2.55, -4.2, 3, 4, 3); pila(2.35, 3.0, 3, 3, 2); pila(-3.85, -5.6, 2, 3, 2); pila(-.6, 12.3, 4, 1, 2)
    for x, z, g in ((-1.2, -2.4, 20), (-.5, -3.3, 70), (.3, -2.7, 130)): v.pon(K, x, 0, z, g, 1., apoya=True)
    for g, x, z, a, e in (("crates/replacecrate01.glb", -3.65, -8.4, 8, 1), ("crates/replacecrate02.glb", -2.5, -9.7, 40, 1), ("crates/stormwindcrate01.glb", 3.0, -9.0, 75, 1), ("cargonetboxes/deadminecargonetboxes.glb", 2.8, -12.2, 0, .8), ("sacks/plaguedgrainsack01.glb", -3.95, -2.15, 0, 1), ("ropes/cavekoboldropecoil.glb", .6, 1.4, 0, 1), ("cargoboxes/deadminecargoboxes.glb", -3.35, -12.4, 90, .8), ("lumberpiles/deadminelumberpilesmall.glb", 2.95, 8.2, 88, .9), ("beerkegs/beerkeg01.glb", 3.0, 6.2, 180, 1), ("buckets/cavekoboldbucket.glb", -1.6, -.3, 0, 1), ("crates/replacecrate02.glb", 1.35, 10.3, 24, .95), ("sacks/plaguedgrainsack01.glb", 2.5, 10.2, 60, 1.)):
        if v.ruta(H + g): v.pon(H + g, x, 0, z, a, e, apoya=True)
        else: print("no hay", g)
    for x, y, z in ((1.9, 2.15, -1.45), (1.9, 2.15, -9.25), (-1.7, 2.3, 3.2), (1.9, 2.15, 10.85)): v.pon(farol(), x, y, z, 0, .8)
    v.cierra(); dobles(s)
    for k, (x, y, z) in enumerate(((1.9, 2.3, -1.2), (1.9, 2.3, -9.), (-1.7, 2.4, 3.2), (1.9, 2.3, 11.1))): s.J["nodes"].append(dict(name=f"farol_{k}", translation=[x, y, z])); s.J["nodes"][0]["children"].append(len(s.J["nodes"]) - 1)
    s.guarda(A + "/set/bodega.glb")
# ───────────────────────── la torre por dentro (GuardTower real, planta baja)
MESA = (1.2, .1, 1.0)
def calzas():
    """las calzas dobladas, con el índigo y la franja ocre de las de Edwin (las mismas que Marda trae puestas en «sopa»)"""
    sal = A.replace("\\", "/") + "/set/_calzas.glb"; q = nuevo()[0]
    for P, N, U, I, m in viste.piezas(os.path.join(WX, H + "clothing/foldedpantsgrey.glb"), None):
        im = np.asarray(Image.open(io.BytesIO(m[0])).convert("L").resize((256, 256)), np.float32) / 255; c = np.array((58, 62, 104)) * (.35 + 1.0 * im[..., None]); u = np.linspace(0, 1, 256)[None, :, None]; f = np.exp(-((u - .5) / .035) ** 2) + np.exp(-((u - .9) / .03) ** 2); c = c * (1 - f) + np.array((206, 128, 58)) * (.4 + .8 * im[..., None]) * f
        q.malla(P, N, U, I, q.textura(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), "calzas", .9), "calzas")
    q.guarda(sal); return sal
def poniente(s, v, x0=17.):
    """lo que se ve por la puerta de la torre (hacia +x): pasto dorado que sube a unas lomas, un carro de paja y árboles de Poniente"""
    alt = lambda X, Z: -.25 + np.clip((X - x0) / 90, 0, 1) ** 1.5 * (5.5 + 2.6 * np.sin(Z / 17 + 1) + 1.4 * np.sin(Z / 7.3)) + .22 * np.sin(X / 5.1) * np.sin(Z / 6.3); n = 1024
    g = np.asarray(Image.open(f"{WX}/tileset/elwynn/" + next(q for q in sorted(os.listdir(f"{WX}/tileset/elwynn")) if "grass" in q.lower() and q.lower().endswith(".png") and "_s" not in q.lower() and "_h" not in q.lower())).convert("L").resize((n // 4, n // 4)), np.float32); g = np.tile(g / g.mean(), (4, 4)); r = np.random.default_rng(4); b = cv2.resize(r.random((9, 9)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC)[..., None]
    c = (np.array((196, 158, 78)) * b + np.array((150, 134, 62)) * (1 - b)) * (.45 + .55 * g[..., None]); s.suelo(alt, x0, 120, -75, 75, 2.5, s.textura(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), "pasto_poniente", .95), 30., "pasto_poniente")
    Y = lambda x, z: float(alt(np.array(float(x)), np.array(float(z)))); T = W + "trees/westfalltree0%d.glb"
    for k, x, z, gi, e in ((1, 31, 6.5, 40, 1.), (3, 38, -5.5, 120, 1.), (2, 52, 12, 200, 1.1), (4, 47, -15, 20, 1.), (1, 66, 2, 300, 1.1), (3, 72, 24, 80, 1.1), (2, 78, -22, 10, 1.1), (4, 90, 10, 60, 1.2), (1, 60, -34, 160, 1.1), (2, 44, 30, 250, 1.)):
        if v.ruta(T % k): v.pon(T % k, x, Y(x, z), z, gi, e, apoya=True)
    if v.ruta(W + "haywagon/westfallhaywagon.glb"): v.pon(W + "haywagon/westfallhaywagon.glb", 40, Y(40, 3.5), 3.5, 60, 1., apoya=True)
def torre():
    s, v = nuevo(); f = lugar.E + "/world/wmo/azeroth/buildings/guardtower/guardtower_set1.obj"; B = lugar.Bolsa((0, 0, 0), 60); B.mete(f, np.eye(3), np.zeros(3), True); C = lugar.C
    for y in csv.DictReader(open(f[:-4] + "_ModelPlacementInformation.csv", encoding="utf8"), delimiter=";"):
        g = lugar.ruta(os.path.dirname(f), y); D = C @ np.array([float(y["Position" + q]) for q in "XYZ"])
        if os.path.exists(g) and D[1] < 8 and math.hypot(D[0] - MESA[0], D[2] - MESA[2]) > 3.4: B.mete(g, C @ lugar.quat(*[float(y["Rotation" + q]) for q in "WXYZ"]) @ C.T * float(y["ScaleFactor"] or 1), D)
    n = B.cierra(s); x, y, z = MESA; M = y + 1.02
    v.pon(H + "tables/inntable.glb", x, y, z, 90, 1.0, apoya=True)
    import prendas; v.pon(prendas.calzas(), x - 1.42, M, z - .42, -42, 1.75); v.pon(prendas.jubon(), x - .2, M, z - .92, -86, 1.3); poniente(s, v)
    v.pon(H + "candelabras/generalcandelabra01.glb", x + 1.75, M, z - .9, 0, .6, apoya=True) if v.ruta(H + "candelabras/generalcandelabra01.glb") else None
    v.pon(H + "scrolls/scrollb03.glb", x + .6, M, z - 1.05, 25, .8, apoya=True)
    palo = s.textura(tx("deadminecarvedlog", c=(.62, .46, .30)), "baston"); viga(s, (x + 1.0, M + .05, z - .95), (x + 1.5, M + .05, z + 1.05), .07, .07, palo, .5, "baston"); viga(s, (x + 1.46, M + .05, z + .9), (x + 1.6, M + .05, z + 1.12), .13, .11, palo, .5, "puno")
    v.cierra(); [(s.J["nodes"].append(dict(name=f"vela_{k}", translation=[x + 1.75, h, z + dz])), s.J["nodes"][0]["children"].append(len(s.J["nodes"]) - 1)) for k, (h, dz) in enumerate(((1.915, -1.045), (1.95, -.9), (1.915, -.75)))]; s.guarda(A + "/set/torre.glb"); print("torre", n)
# ───────────────────────── exteriores reales + su vida
OLLA = (19., -13.5); PUERTA = (31.4, 3.4)
def caldo(s, x, y, z, alto=.84, r=.42):
    """la sopa: disco dentro de la olla, con verdura y ojos de grasa"""
    im = np.zeros((256, 256, 3), np.float32); q = np.random.default_rng(5); im[:] = (142, 88, 40)
    for _ in range(90): cv2.circle(im, tuple(int(e) for e in q.integers(0, 256, 2)), int(q.integers(3, 12)), [float(e) for e in ((196, 112, 34), (92, 108, 40), (172, 118, 60), (110, 64, 28), (206, 168, 96))[int(q.integers(5))]], -1, cv2.LINE_AA)
    i = s.textura(Image.fromarray(im.astype(np.uint8)), "caldo", .35); a = np.linspace(0, 2 * np.pi, 33)[:-1]; P = np.vstack([[x, y + alto, z], np.stack([x + r * np.cos(a), np.full(32, y + alto), z + r * np.sin(a)], -1)]); U = np.vstack([[.5, .5], np.stack([.5 + .5 * np.cos(a), .5 + .5 * np.sin(a)], -1)]); I = np.array([(0, 1 + (k + 1) % 32, 1 + k) for k in range(32)])
    s.malla(P.astype(np.float32), np.tile(np.float32([0, 1, 0]), (33, 1)), U.astype(np.float32), I.astype(np.uint32), i, "caldo")
def vida_colina(s, v, c):
    a = lugar.alto("colina"); Y = lambda x, z: float(a(np.array([float(x)]), np.array([float(z)]))[0]); ox, oz = OLLA
    def p(g, x, z, gi=0, e=1., y=0, **k):
        if g[1] == ":" or v.ruta(g): v.pon(g, x, Y(x, z) + y, z, gi, e, apoya=True, **k)
        else: print("no hay", g)
    p(CR + "cauldron.glb", ox, oz, 20, .68); bx, bz = ox + 0.105, oz + 0.042; caldo(s, bx, Y(ox, oz), bz, .97, .418); a_ = np.linspace(0, 2 * np.pi, 33); hh = np.linspace(.94, 1.02, 3); H_, A_ = np.meshgrid(hh, a_); R_ = np.interp(H_, [.90, .95, 1.02], [.42, .41, .42]); q_ = np.stack([bx + R_ * np.cos(A_), Y(ox, oz) + H_, bz + R_ * np.sin(A_)], -1); malla_reja(s, q_, np.stack([A_, H_ * 4], -1), s.textura(Image.new("RGB", (16, 16), (46, 42, 40)), "hierro_olla", .7), "dentro_olla", True)
    p(H + "tables/inntable.glb", ox - 2.85, oz + .3, 0, .92); T = 1.0 * .92
    for i in range(7): p("world/azeroth/westfall/passivedoodads/utensils/bowl.glb", ox - 3.35 + .5 * (i % 2) + .1, oz - .9 + (i // 2) * .5, i * 40, .62, T + (.07 if i > 4 else 0))
    for i in range(3): p(CR + "../../set/pan.glb", ox - 2.4, oz + .3 + i * .32, 60 + i * 25, 1.1, T)
    p(W + "utensils/stein.glb", ox - 2.4, oz - .6, 30, 1, T)
    for g, x, z, gi in ((H + "sacks/plaguedgrainsack01.glb", -4.0, 1.6, 10), (H + "sacks/sackherbsstack01.glb", -4.3, .1, 60), (H + "crates/crategrainopen.glb", -4.4, -1.6, 15), (H + "crates/crategrain01.glb", -5.7, -.9, 70), (H + "buckets/cavekoboldbucket.glb", -1.6, -2.0, 0), (H + "beerkegs/beerkeg01.glb", -5.8, 1.2, 90),
                        (H + "benches/innbench.glb", 6.2, 4.6, 80), (H + "benches/innbench.glb", 11.0, 4.9, 97), (W + "haywagon/westfallhaywagon.glb", -10.5, 2.6, 30), (W + "barrel/westfallbarrel01.glb", -3.0, 3.4, 0)): p(g, ox + x, oz + z, gi)
def vida_arroyo(s, v, c):
    a = lugar.alto("arroyo"); Y = lambda x, z: float(a(np.array([float(x)]), np.array([float(z)]))[0])
    def p(g, x, z, gi=0, e=1., y=0):
        if g[1] == ":" or v.ruta(g): v.pon(g, x, Y(x, z) + y, z, gi, e, apoya=True)
        else: print("no hay", g)
    for g, x, z, gi in ((H + "crates/crategrainempty.glb", 21.6, 12.4, 25), (H + "crates/crategrainlid.glb", 23.0, 12.9, 70), (W + "brokencart/brokencart.glb", 12.5, 9.5, 40), (W + "barrel/westfallbarrel01.glb", 33.6, 7.1, 0), (H + "crates/replacecrate03.glb", 33.9, 8.32, 20), (H + "dolls/ragdoll01.glb", 24.9, 11.2, 130)): p(g, x, z, gi)
    # por dentro del granero = la boca de la mina: faroles, barriles de pólvora, carro de mineral y cajas
    for x, y, z in ((36.6, 2.55, 3.95), (43.5, 2.9, 1.4)): v.pon(farol(), x, y, z, 0, .8)
    for g, x, z, gi, e in ((H + "crates/replacecrate02.glb", 41.0, 5.4, 35, 1), (H + "crates/replacecrate01.glb", 42.3, 5.9, 80, 1), (H + "deadminepowderkeg/deadminepowderkeg.glb", 38.0, 5.6, 0, 1), (H + "deadminepowderkeg/deadminepowderkeg.glb", 38.7, 5.9, 60, 1), (H + "crates/replacecrate01.glb", 39.8, .4, 15, 1)):
        if g[1] == ":" or v.ruta(g): v.pon(g, x, .05, z, gi, e, apoya=True)
        else: print("no hay", g)
    for k, (x, y, z) in enumerate(((36.7, 2.7, 3.7), (43.4, 3.0, 1.6))): s.J["nodes"].append(dict(name=f"farol_{k}", translation=[x, y, z])); s.J["nodes"][0]["children"].append(len(s.J["nodes"]) - 1)
# ───────────────────────── la obra (anexo de barco.glb, mismas coordenadas): andamio que se sube, cañón colgado, viga baja y cuerda
_h = {}
def cub(x, z):
    """alto de la cubierta en (x, z), en coordenadas del camarote"""
    k = (round(x, 1), round(z, 1))
    if k not in _h: L = [h - 9 for h in barco.alturas(x - 167., z + 76.) if 1 < h - 9 < 4.2]; _h[k] = min(L) if L else 2.2
    return _h[k]
CLAVAN = ((9.2, 36.4, 8.1, 36.6, 2.5), (16.0, 32.4, 17, 33.6, None), (15.7, 18.6, 16.8, 18.8, None), (8.7, 37.4, 8, 37.6, 5.), (6.7, 15.0, 6.0, 13.4, None), (15.9, 21.2, 17.4, 21.6, None))      # x, z, hacia dónde, piso (None = cubierta)
def obra():
    s, v = nuevo(); palo = s.textura(tx("deadminecarvedlog", c=(.64, .50, .36)), "palo_obra"); tabla = s.textura(tx("dreadnaughtdeck", c=(.86, .80, .70)), "tabla_obra"); yy, xx = np.mgrid[0:64, 0:64]; so = s.textura(Image.fromarray(np.clip(np.array((186, 150, 96)) * (.62 + .45 * abs(np.sin((xx + yy) * np.pi / 16)))[..., None], 0, 255).astype(np.uint8)), "soga")
    P = lambda x, z, y=0: np.array([x, cub(x, z) + y, z]); up = (0, 0, 1)
    X0, X1, Z = 8.1, 10.5, (29., 32., 35., 38.); N1, N2 = 2.5, 5.0; b = cub(9, 33.5)                   # andamio de estribor: dos pisos, rampa por proa
    for x in (X0, X1):
        for z in Z: viga(s, (x, cub(x, z) - .05, z), (x, b + N2 + 1.3, z), .16, .16, palo, 1., "poste", (1, 0, 0))
        for y in (N1 - .12, N2 - .12, N2 + 1.1): viga(s, (x, b + y, Z[0] - .4), (x, b + y, Z[-1] + .4), .12, .14, palo, 1., "larguero")
        for a, c in ((0, 1), (2, 3)): viga(s, (x + .02, b + .1, Z[a]), (x + .02, b + N1, Z[c]), .08, .1, palo, 1., "cruz"); viga(s, (x - .02, b + N1 + .1, Z[c]), (x - .02, b + N2, Z[a]), .08, .1, palo, 1., "cruz")
    for y in (N1, N2):
        for z in Z: viga(s, (X0 - .3, b + y - .2, z), (X1 + .3, b + y - .2, z), .12, .14, palo, 1., "travesano")
        for i in range(7): viga(s, (X0 + .15 + i * .35, b + y - .06, Z[0] - .5 + (i % 3) * .1), (X0 + .15 + i * .35, b + y - .06, Z[-1] + .5 - (i % 2) * .15), .32, .06, tabla, 1.6, "tablon")
    for a, c, x in (((38.4 + 4.4, .02), (38.4, N1 - .02), 9.3), ((29.2, N1 + .02), (33.4, N2 - .02), 11.35)):   # rampas: cubierta → piso 1 → piso 2
        q0, q1 = np.array([x, (cub(x, a[0]) if a[1] < 1 else b) + a[1], a[0]]), np.array([x, b + c[1], c[0]])
        for i in range(4): viga(s, q0 + (np.array([(i - 1.5) * .3, 0, 0])), q1 + np.array([(i - 1.5) * .3, 0, 0]), .28, .07, tabla, 1.6, "rampa_obra")
        for r in np.linspace(.08, .95, 9): p = q0 + (q1 - q0) * r; viga(s, p + np.array([-.58, .06, 0]), p + np.array([.58, .06, 0]), .06, .05, palo, 1., "peldano")
    viga(s, (11.35, b + N1 - .15, 28.7), (X0, b + N1 - .15, 28.7), .14, .14, palo, 1., "apoyo"); [viga(s, (12., cub(12, z), z), (12., b + N2 * (z - 28.7) / 4.7 * .53 + N1 - .2, z), .14, .14, palo, 1., "poste", (1, 0, 0)) for z in (29.2, 33.4)]
    Zc, hc = 22.5, 9.6; bc = cub(13, Zc)                                                              # pórtico con el cañón colgado: pasa la gente por debajo
    for x in (7.6, 18.6):
        for d in (-1.5, 1.5): viga(s, (x, cub(x, Zc) - .05, Zc + d), (x, bc + hc, Zc), .3, .3, palo, 1.4, "pata_portico", (1, 0, 0))
        viga(s, (x, bc + 3.2, Zc - 1.1), (x, bc + 3.2, Zc + 1.1), .18, .2, palo, 1., "travesano")
    viga(s, (6.6, bc + hc, Zc), (19.6, bc + hc, Zc), .42, .46, palo, 1.4, "viga_portico"); can = CR + "deadminescannon01.glb"; lo, hi = viste.caja(can); e = 1.25; v.pon(can, 13.1 - (lo[0] + hi[0]) / 2 * e, bc + 3.05 - lo[1] * e, Zc - (lo[2] + hi[2]) / 2 * e, 0, e)
    for x in (11., 15.2):
        for d in (-1.4, 1.4): viga(s, (x, bc + 2.96, Zc + d), (13.1 + (x - 13.1) * .25, bc + hc - .05, Zc), .09, .09, so, .3, "soga")
        viga(s, (x, bc + 3.0, Zc - 1.9), (x, bc + 3.0, Zc + 1.9), .16, .18, palo, 1., "cincha")
    viga(s, (13.1, bc + hc - .1, Zc), (18.4, cub(18.4, 26.5) + .10, 26.5), .07, .07, so, .3, "soga"); v.pon(CR + "deadminecleat.glb", 18.4, cub(18.4, 26.5), 26.5, 90, .9, apoya=True); v.pon(H + "ropes/cavekoboldropecoil.glb", 17.6, cub(17.6, 27.0), 27.0, 40, .9, apoya=True)
    for z, y in ((16.5, 2.22),):                                                            # viga baja (se agachan); la cuerda floja se quitó el 27-dic: nadie la brincaba
        for x in (8.6, 17.4): viga(s, P(x, z), P(x, z, y + .5), .2, .2, palo, 1., "caballete", (1, 0, 0))
        q = [np.array([8.6 + 8.8 * t, cub(13, z) + y - (1.0 if y < 1 else 0) * .22 * 4 * t * (1 - t), z]) for t in np.linspace(0, 1, 9 if y < 1 else 2)]
        for i, j in zip(q, q[1:]): viga(s, i, j, *((.07, .07, so, .3, "soga") if y < 1 else (.28, .3, palo, 1.4, "viga_baja")))
    for g, x, z, gi, e in ((H + "lumberpiles/deadminelumberpilelarge.glb", 16.9, 34, 90, 1), (H + "lumberpiles/deadminelumberpilesmall.glb", 17.0, 12.4, 88, 1), (CR + "deadminecleat.glb", 16.8, 14.4, 40, .8), (CR + "deadminegiantramrod.glb", 16.6, 29.2, 120, .75), (H + "ropes/cavekoboldropecoil.glb", 9.6, 14.5, 0, 1), (H + "deadminepowderkeg/deadminepowderkeg.glb", 17.6, 24.6, 0, 1), (H + "deadminepowderkeg/deadminepowderkeg.glb", 17.9, 25.4, 60, 1)):
        if g[1] == ":" or v.ruta(g): v.pon(g, x, cub(x, z), z, gi, e, apoya=True)
    # lo que clavan (27-dic: martillaban al aire): el banco de Edwin, a la altura de su puño, y un mamparo de tablas frente a cada carpintero
    y = cub(9.15, 11.9) + 1.17; viga(s, (9.12, y - .11, 11.12), (9.12, y - .11, 12.62), .40, .22, tabla, 1.6, "banco"); viga(s, (8.74, y - .09, 11.05), (8.74, y - .09, 12.7), .30, .16, tabla, 1.6, "banco")
    for z in (11.3, 12.45):
        for x in (8.68, 9.24): viga(s, (x + (.10 if x > 9 else -.10), cub(x, z) - .03, z), (x, y - .2, z), .13, .13, palo, 1., "pata_banco", (0, 0, 1))
        viga(s, (8.6, y - 1.0, z), (9.32, y - 1.0, z), .1, .1, palo, 1., "pata_banco")
    for i, (x, z, mx, mz, y0) in enumerate(CLAVAN):
        y0 = cub(x, z) if y0 is None else b + y0; d = np.array([mx - x, 0, mz - z], float); d /= np.linalg.norm(d); l = np.array([d[2], 0, -d[0]]); o = np.array([x, y0, z]) + d * .80
        for k in range(4): viga(s, o + l * (k - 1.5) * .27 - (0, .04, 0), o + l * (k - 1.5) * .27 + (0, 1.72 + .13 * ((k * 5 + i) % 3), 0), .26, .06, tabla, 1.6, "mamparo", tuple(l))
        for h in (.45, 1.35): viga(s, o + d * .07 - l * .56 + (0, h, 0), o + d * .07 + l * .56 + (0, h, 0), .1, .14, palo, 1., "mamparo")
        for q in (-.4, .4): viga(s, o + d * .1 + l * q + (0, 1.3, 0), o + d * .75 + l * q - (0, .03, 0), .1, .1, palo, 1., "mamparo", tuple(l))
    from fondos import bola; fe = s.textura(Image.fromarray((np.random.default_rng(3).random((32, 32, 1)) * 22 + np.array((58, 58, 64))).astype(np.uint8)), "bala_fierro", .45); q0 = np.array([9.2, cub(9.2, 19.4), 19.4]); R = .19      # balas de cañón enteras (las del juego son medias cáscaras)
    for a in (-1, 1): viga(s, q0 + (a * .62, .05, -.66), q0 + (a * .62, .05, .66), .1, .1, palo, 1., "cuna_balas"); viga(s, q0 + (-.66, .05, a * .62), q0 + (.66, .05, a * .62), .1, .1, palo, 1., "cuna_balas")
    for n in (3, 2, 1):
        for i in range(n):
            for j in range(n): bola(s, q0 + ((i - (n - 1) / 2) * 2 * R, R + (3 - n) * R * 1.42, (j - (n - 1) / 2) * 2 * R), (R, R, R), fe, "bala")
    v.cierra(); dobles(s); s.guarda(A + "/set/obra.glb")
def prende(n, que):
    """una llama (nodo vela_N) en la punta de cada vela del modelo"""
    import struct, insp_glb; from scipy.sparse.csgraph import connected_components as cc; from scipy.sparse import coo_matrix
    f = A + f"/set/{n}.glb"; Q = []
    for q in insp_glb.cajas(f):
        if q[4] is None or que not in str(q[3]): continue
        W, inv = np.unique(q[4][0].round(2), axis=0, return_inverse=True); I = inv.reshape(-1)[q[4][1]]; k, l = cc(coo_matrix((np.ones(len(I) * 2), (np.r_[I[:, 0], I[:, 1]], np.r_[I[:, 1], I[:, 2]])), (len(W), len(W))), False)
        for i in range(k): p = W[l == i]; Q.append((*p.mean(0)[[0, 2]], p[:, 1].max()))
    b = open(f, "rb").read(); m = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + m]); r = b[20 + m:]
    for i, (x, z, y) in enumerate(Q): j["nodes"].append(dict(name=f"vela_{i}", translation=[float(x), float(y), float(z)])); j["nodes"][0]["children"].append(len(j["nodes"]) - 1)
    t = json.dumps(j).encode(); t += b" " * (-len(t) % 4); open(f, "wb").write(b[:8] + struct.pack("<II", 20 + len(t) + len(r), len(t)) + b"JSON" + t + r); print(len(Q), "velas encendidas en", n)
if __name__ == "__main__":
    for q in sys.argv[1:]:
        if q in ("bodega", "torre", "obra"): globals()[q](); (__import__("os").system(f'python "{A}/tarjetas.py" torre')) if q == "torre" else None
        else: lugar.arma(q, **getattr(lugar, q.upper()), extra=globals()["vida_" + q], limpio=dict(colina=[(OLLA[0], OLLA[1], 2.2), (OLLA[0] - 2.85, OLLA[1] + .3, 2.4)] + [(OLLA[0] + i, OLLA[1], 1.1) for i in range(2, 16)], arroyo=[(i, 1.2, 3.2) for i in range(-6, 36, 2)] + [(i, -4., 3.) for i in range(-36, -5, 2)] + [(i, 5.5, 4.5) for i in range(24, 34, 3)] + [(35.6, 61, -29, 12), (55, 74, -41, 0)])[q])
        if q == "colina": __import__("os").system(f'python "{A}/retoca_glb.py" olla contrafuertes')      # el caldo pegado a la orilla del caldero (está ladeado)
    __import__("os").system(f'python "{A}/retoca_glb.py" vidrio puntos')      # v.pon apaga el vidrio de los faroles
