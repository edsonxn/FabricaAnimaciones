# -*- coding: utf-8 -*-
"""Escenarios de la segunda mitad (27-dic), sobre la granja REAL de Saldean: python sets3.py camino cocina → set/{camino,cocina}.glb
camino = el sendero de los Páramos (origen a media vereda; la granja queda en (45, 15)); cocina = la casa por dentro (piso en y = 2.07, fogón en (4, -.3), puerta en (9, -13))."""
import io, json, math, os, struct, sys, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import sets1, lugar, viste
from sets2 import H, W, CR, viga, tx, caldo, farol; from fondos import fbm; from sets2 import WX as WX_
SENDA = np.array([(-11, -75), (-10, -57), (-9, -25), (-10, 5), (-3, 20), (7, 33), (12, 45), (9, 57), (-3, 75.)])
def lejos_senda(x, z):
    """distancia a la vereda"""
    P = np.stack([x, z], -1); d = np.full(np.shape(x), 1e9)
    for a, b in zip(SENDA[:-1], SENDA[1:]): t = np.clip(((P - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); d = np.minimum(d, np.linalg.norm(P - a - t[..., None] * (b - a), axis=-1))
    return d
def quemado(x, z):
    """0-1: qué tanto se quemó el trigo ahí (a los dos lados de la vereda, con manchones)"""
    d = lejos_senda(x, z); casa = np.hypot(x - 45, z - 15); return np.clip((d - 2.6) / 1.2, 0, 1) * np.clip((34 - d) / 8, 0, 1) * np.clip((casa - 24) / 6, 0, 1) * np.clip((fbm(np.asarray(x) / 9., np.asarray(z) / 9., 21, 4) - .30) / .10, 0, 1)
def pinta(glb, busca, factor, base=None):
    """material que alumbra (ventanas): factor = color de la luz; base = factor de color"""
    b = open(glb, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); k = 0
    for m in j["materials"]:
        if any(m.get("name", "").endswith(q) for q in busca):
            p = m["pbrMetallicRoughness"]; m["emissiveTexture"] = dict(index=p["baseColorTexture"]["index"]); m["emissiveFactor"] = list(factor); k += 1
            if base: p["baseColorFactor"] = [*base, 1]
    t = json.dumps(j).encode(); t += b" " * (-len(t) % 4); r = b[20 + n:]; open(glb, "wb").write(b[:8] + struct.pack("<II", 20 + len(t) + len(r), len(t)) + b"JSON" + t + r); print("ventanas:", k)
def trigo(S, alt, n=26000):
    """matas de trigo tiznado: casi todas sin espiga y quebradas; unas cuantas enteras, negras"""
    p = next(iter(viste.piezas(A + "/exp/crudo/westfallwheat01.glb", None))); im = Image.open(io.BytesIO(p[4][0])).convert("RGBA"); a = np.asarray(im.resize((384, 768), Image.LANCZOS), np.float32); l = (a[..., :3] @ np.array([.3, .59, .11]))[..., None] / 255
    al = np.clip((a[..., 3:] - 128) * 2.2 + 128, 0, 255); yy = np.linspace(0, 1, 768)[:, None, None]; tizne = np.clip(np.abs(yy - .55) * 2.4, .42, 1); q, viva, gris, ocre = (np.concatenate([np.clip(l ** .75 * np.array(c) * z + b, 0, 255), al], -1) for c, z, b in (((156, 132, 112), tizne, 20), ((214, 172, 92), 1, 14), ((196, 190, 182), 1, 26), ((178, 132, 78), 1 - .45 * (1 - yy), 16)))      # tiznado · vivo · ceniza · tostado: juntos se leen como trigo quemado, no como mancha negra
    r = np.random.default_rng(11); K8 = []      # 27-dic (Ajolote): cada tallo se quiebra a su altura; antes la mata se cortaba parejo y de cerca eran cuadros de orilla recta
    for rota in (0, 1):
        for t_ in (q, viva, gris, ocre):
            b = t_.copy(); nk = 30; c = r.uniform(.40, .80, nk) if rota else r.uniform(0, .10, nk); e_ = np.abs(np.linspace(-1, 1, nk)); c = np.clip(c + np.clip(e_ - .62, 0, 1) * r.uniform(.4, 1.5, nk), 0, .93); X_ = np.arange(384) / 384 * nk; k_ = np.minimum(X_.astype(int), nk - 1); corte = c[k_] + (X_ - k_ - .5) * r.uniform(-.09, .09, nk)[k_]; b[..., 3] *= (yy[..., 0] > corte[None]); K8.append(b)
    m = S.textura(Image.fromarray(np.concatenate(K8, 1).astype(np.uint8)), "trigo_quemado", .97, alfa=True); M = S.J["materials"][m]; M.update(doubleSided=True, alphaMode="MASK", alphaCutoff=.45)
    x, z = r.uniform(-60, 60, (2, n * 3)); d = lejos_senda(x, z); k = (r.random(len(x)) < quemado(x, z) * np.where(d < 9, 1, np.where(d < 18, .5, .22))); k &= np.hypot(x - CARRO[0], z - CARRO[1]) > 4.0; k &= ~((x < CARRO[0]) & (x > -9) & (np.abs(z - CARRO[1] + 1.2) < 4.6))      # la carreta se ve entera desde la vereda
    for fx, fz in FAROLAS: k &= np.hypot(x - fx, z - fz) > 2.4
    x, z = x[k][:n], z[k][:n]; y = alt(x, z); d = lejos_senda(x, z); P, N, U, I = [], [], [], []; vista = (x > -6) & (np.abs((z + 14) - (x + 9.5) * .47) < 5 + np.clip(x + 9, 0, 40) * .22)      # hacia la granja el trigo quedó bajito: la ventana encendida se ve desde la vereda
    for i in range(len(x)):
        s = r.random(); ent = s > .80; vv = s > .965; cerca = d[i] < 5.5; ent &= not vista[i]; h = r.uniform(1.15, 1.55) if ent else r.uniform(.85, 1.7); w = r.uniform(.17, .29) if cerca else r.uniform(.30, .44); t = r.uniform(0, 3.14); ca = r.uniform(-.30, .30, 2) * h * (1.3 if cerca else 1 if not ent else .6); u0 = .125 * (0 if ent else 4) + .125 * int(r.choice([0, 1, 2, 3], p=(.38, .10, .24, .28)) if not vv else 1)
        if vista[i]: h = min(h, 1.05)
        for b in (t, t + 1.57):
            c_, s_ = math.cos(b) * w, math.sin(b) * w; o = len(P); P += [[x[i] - c_, y[i] - .14, z[i] - s_], [x[i] + c_, y[i] - .14, z[i] + s_], [x[i] + c_ + ca[0], y[i] + h, z[i] + s_ + ca[1]], [x[i] - c_ + ca[0], y[i] + h, z[i] - s_ + ca[1]]]; N += [[0, 1, 0]] * 4; U += [[u0 + .003, .955], [u0 + .122, .955], [u0 + .122, .005], [u0 + .003, .005]]; I += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o, o + 2, o + 1], [o, o + 3, o + 2]]
    S.malla(P, N, U, I, m, "matas_trigo"); print(len(x), "matas de trigo quemado")
def vida_camino(s, v, c):
    a = lugar.alto("camino"); Y = lambda x, z: float(a(np.array([float(x)]), np.array([float(z)]))[0]); trigo(s, a)
    def p(g, x, z, gi=0, e=1., y=0, **k):
        if v.ruta(g): v.pon(g, x, Y(x, z) + y, z, gi, e, apoya=True, **k)
        else: print("no hay", g)
    p("world/azeroth/westfall/passivedoodads/scarecrow/westfallscarecrow.glb", -17.5, -9, 70, 1.0, tinte=.8); p("world/azeroth/westfall/passivedoodads/scarecrow/westfallscarecrow.glb", 6, -34, -60, 1.0, tinte=.75)
    q, y_, in_ = apoya4(W + "westfallwagon/westfallwagon01.glb", CARRO, .60, Y); v.pon(W + "westfallwagon/westfallwagon01.glb", CARRO[0], y_, CARRO[1], CARRO[2], .60, in_, tinte=1.25); print("carreta: ruedas a", q, "del piso, inclinada", in_); p(W + "barrel/westfallbarrel01.glb", -5.4, -15.4, 0, y=-.12, tinte=1.1)      # la carreta de Páramos entera, de lado y con las ruedas a la vista (la «rota» era un bulto sin forma)
    for k, (x, z) in enumerate(FAROLAS): farola(s, x, z, Y(x, z)); lampara(s, x - .85, Y(x, z) + 2.42, z, 1.25 if k else 1.7); nodo(s, "farol_%d" % k, (x - .85, Y(x, z) + 2.35, z + .45))
CARRO = (-4.3, -19.1, 50); FAROLAS = ((24.0, 1.5), (-11.8, 13.5))
def apoya4(glb, q, e, Y):
    """inclinación y altura para que las cuatro ruedas pisen la loma: ((peor hueco de cada rueda), y, incl)"""
    P = np.concatenate([p[0] for p in viste.piezas(viste.ruta(glb) if hasattr(viste, "ruta") else os.path.join(WX_, glb), None)]); P = P[np.abs(P[:, 0]) < 2.5] * e; me = None
    for a in np.arange(-14, 14.1, 1):
        for b in np.arange(-14, 14.1, 1):
            R = viste.giro3(q[2], (a, b)); V = P @ R.T; h = []
            for i in (-1, 1):
                for j in (-1, 1): k = (P[:, 0] * i > .6 * e) & (P[:, 2] * j > .8 * e); w = V[k]; w = w[w[:, 1].argmin()]; h.append(w[1] - Y(q[0] + w[0], q[1] + w[2]))
            h = np.array(h); c = np.ptp(h) + .002 * (abs(a) + abs(b))
            if me is None or c < me[0]: me = (c, h - h.max() , -float(h.max()) + .03 - .03, (float(a), float(b)))
    return tuple(me[1].round(2)), me[2], me[3]
def lampara(s, x, y, z, e=1.):
    """farol de caja: base, cuatro postes, vidrios encendidos con su flama y techo; se lee completo de lejos (el del juego de noche solo enseñaba rayas)"""
    if not hasattr(s, "_lam"):
        g = np.zeros((128, 96, 3), np.float32); Yv, Xv = np.mgrid[0:128, 0:96]; dx, dy = (Xv - 47.5) / 48, (Yv - 74) / 64; g[:] = np.array((236, 140, 48)); g *= (.62 + .38 * np.exp(-(dx ** 2 + dy ** 2) * 2.2))[..., None]; fl = np.exp(-((dx / (.17 + .13 * np.clip(dy + .35, 0, 1))) ** 2 + (dy / .42) ** 2) ** 1.5); g += fl[..., None] * np.array((60, 110, 130)); g[:, 45:51] *= .22; g[60:65] *= .22; im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8))
        i = s.textura(im, "vidrio_farol", .5); s.J["materials"][i].update(emissiveFactor=[1., .86, .62], emissiveTexture=s.J["materials"][i]["pbrMetallicRoughness"]["baseColorTexture"]); s._lam = (i, s.textura(tx("deadminecarvedlog", c=(.55, .47, .40)), "fierro_farol"))
    vi, fe = s._lam; a, h = .17 * e, .46 * e
    for q, w, t in ((-h / 2 - .02 * e, .46, .05), (h / 2 + .02 * e, .50, .05), (h / 2 + .08 * e, .32, .08), (h / 2 + .15 * e, .14, .07)): viga(s, (x - w * e / 2, y + q, z), (x + w * e / 2, y + q, z), w * e, t * e, fe, nombre="farol_caja")
    for l in (-1, 1):
        for m in (-1, 1): viga(s, (x + l * a, y - h / 2, z + m * a), (x + l * a, y + h / 2, z + m * a), .05 * e, .05 * e, fe, nombre="farol_caja", arriba=(1, 0, 0))
    viga(s, (x, y + h / 2 + .15 * e, z), (x, y + h / 2 + .34 * e, z), .03, .03, fe, nombre="farol_caja", arriba=(1, 0, 0))
    for nx, nz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        c = np.array((x + nx * a * .96, y, z + nz * a * .96)); d = np.array((nz, 0, -nx)) * a; u = np.array((0, h / 2, 0)); P = np.array([c - d - u, c + d - u, c + d + u, c - d + u]); I = np.array([[0, 1, 2], [0, 2, 3]]); n = np.array((nx, 0., nz)); I = I if np.dot(np.cross(P[1] - P[0], P[2] - P[0]), n) > 0 else I[:, ::-1]; s.malla(P, np.tile(n, (4, 1)), np.array([[0, 1.], [1, 1], [1, 0], [0, 0]]), I, vi, "farol_vidrio")
def sube_casa(glb, dy=3.):
    """la casa queda detrás de una loma de 4.6 yd: desde la vereda solo asomaba el techo. La subo 3 yd (la base no se ve desde ningún lado de la vereda) y ya se le ven las ventanas"""
    b = bytearray(open(glb, "rb").read()); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); bi = 28 + n; k = 0; hecho = set()
    for m in j["meshes"]:
        for p in m["primitives"]:
            q = p["attributes"]["POSITION"]; a = j["accessors"][q]; v = j["bufferViews"][a["bufferView"]]; o = bi + v.get("byteOffset", 0) + a.get("byteOffset", 0)
            if q in hecho or v.get("byteStride", 12) != 12: continue
            hecho.add(q); P = np.frombuffer(b, "<f4", a["count"] * 3, o).reshape(-1, 3).copy()
            if not str(m.get("name", "")).startswith("g_"): continue
            lo, hi = P.min(0), P.max(0)
            if lo[0] < 27 or hi[0] > 73 or lo[2] < -9 or hi[2] > 31 or hi[1] < 8 and lo[1] > -3 and hi[0] - lo[0] < 20: continue
            P[:, 1] += dy; b[o:o + P.nbytes] = P.tobytes(); a["min"] = P.min(0).tolist(); a["max"] = P.max(0).tolist(); k += 1
    t = json.dumps(j).encode(); t += b" " * (-len(t) % 4); r = bytes(b[20 + n:]); open(glb, "wb").write(bytes(b[:8]) + struct.pack("<II", 20 + len(t) + len(r), len(t)) + b"JSON" + t + r); print("casa arriba:", k, "piezas")
def nodo(s, n, q):
    """punto de luz: un triángulo de 1 cm (luces_mundo no enciende los nodos sin malla)"""
    if not hasattr(s, "_pt"): s._pt = s.textura(Image.new("RGB", (8, 8), (90, 70, 40)), "punto_luz")
    q = np.array([float(z) for z in q]); s.malla(np.stack([q, q + (.01, 0, 0), q + (0, .01, 0)]), np.tile([0, 1., 0], (3, 1)), np.zeros((3, 2)), np.array([[0, 1, 2]]), s._pt, n)
def farola(s, x, z, y, alto=2.7):
    """palo con brazo y farol encendido: la seña de que ahí vive alguien"""
    m = s.textura(tx("deadminecarvedlog", c=(1.25, 1.0, .74)), "palo_farola"); viga(s, (x, y - .3, z), (x + .05, y + alto + .35, z), .22, .22, m, nombre="farola", arriba=(1, 0, 0)); viga(s, (x + .3, y + alto + .24, z), (x - 1.0, y + alto + .30, z), .13, .13, m, nombre="farola")
FOGON = (4.75, .05); MESA_C = (-3.0, -3.2)
def vida_cocina(s, v, c):
    y = 2.07; ox, oz = FOGON
    v.pon(CR + "cauldron.glb", ox, y + .16, oz, 20, .60, apoya=True); caldo(s, ox + .09, y + .16, oz + .04, .86, .37)
    for g, x, z, gi, e in ((H + "tables/inntable.glb", MESA_C[0], MESA_C[1], 37, .9), (H + "sacks/sackherbsstack01.glb", 1.4, 4.2, 20, .8), (H + "buckets/cavekoboldbucket.glb", 2.3, 1.5, 0, .9)):
        if v.ruta(g): v.pon(g, x, y, z, gi, e, apoya=True)
        else: print("no hay", g)
    d = np.array([math.cos(math.radians(37)), math.sin(math.radians(37))]); n = np.array([d[1], -d[0]])      # TRES sillas (el respaldo del modelo está en -x: miran hacia +x, a la mesa)
    for k, (u, w, gi) in enumerate(((0, 1.12, 233), (.15, -1.12, 53), (1.55, .05, 143))): q = np.array(MESA_C) + d * u + n * w; v.pon(A + "/exp/crudo/generalchairloend01.glb", q[0], y, q[1], GIRO_SILLA + gi, 1., apoya=True)
    for g, u, w, e in ((A + "/set/plato_sopa.glb", -.5, .35, .8), (A + "/set/plato_sopa.glb", .3, -.4, .8), (A + "/set/pan.glb", .75, .1, 1.1), (W + "utensils/stein.glb", -.2, -.1, 1.)): q = np.array(MESA_C) + d * u + n * w; v.pon(g, q[0], y + .92, q[1], 40 * u, e, apoya=True)
    for k, q in enumerate(((5.58, 4.55, -7.95), (3.21, 4.35, -9.60), (13.51, 6.7, -1.35), (MESA_C[0] + .2, y + 2.0, MESA_C[1] - .2))): nodo(s, f"farol_{k}", q)
    [nodo(s, "vela_%d" % k, (x, 5.55, z)) for k, (x, z) in enumerate(((4.91, -7.69), (5.02, -8.41), (5.47, -7.24), (5.69, -8.67), (6.15, -7.5), (6.26, -8.22)))]; nodo(s, "fogon_0", (4.35, 2.5, -.62))
    for k, (a, b) in enumerate(((-.24, -.24), (.28, -.18), (-.2, .3), (.3, .32))): nodo(s, f"lumbre_{k}", (ox + .05 + a, y + .03, oz + .06 + b))      # lenguas bajas repartidas BAJO la olla (una sola flama grande se pintaba delante de la panza)
    q = np.array(MESA_C) + d * .12 + n * .10; cg = 37 + 90; e = .52; v.pon(H + "candelabras/generalcandelabra01.glb", q[0], y + .90, q[1], cg, e, apoya=True)      # el candelabro de la mesa de tres sillas
    for k, w in enumerate(((0, 1.40, 0), (0, 1.31, -.28), (0, 1.31, .28))): w = viste.giro3(cg) @ (np.array(w) * e); nodo(s, "mecha%d_mesa" % k, (q[0] + w[0], y + .90 + w[1], q[1] + w[2]))
    for k, w in enumerate(((3.21, 4.31, -9.93), (3.135, 4.22, -9.70), (3.29, 4.22, -10.16))): nodo(s, "mecha%d_otra" % k, w)      # y las tres velas de la mesa que ya traía la casa
GIRO_SILLA = 0
CAMINO = dict(centro=(16024.6 + 45, 27178. + 15), R=75, lejos=240, casillas=lugar.FINCA["casillas"], dentro=(), menos_m2=("bird", "butterfly", "smoke"))
COCINA = dict(lugar.FINCA, R=60, menos_m2=("bird", "butterfly", "bloodytable", "haunch", "cleaver", "smoke"))
LENTE = ("_130148", "_130064", "_130149")      # vidrios de la casa
if __name__ == "__main__":
    for q in sys.argv[1:]:
        lugar.arma(q, **dict(camino=CAMINO, cocina=COCINA)[q], extra=globals()["vida_" + q], limpio=dict(camino=[(x, z, 3.) for a, b in zip(SENDA[:-1], SENDA[1:]) for x, z in a + (b - a) * np.linspace(0, 1, 9)[:, None]], cocina=[(3, -4, 14)])[q])
        pinta(f"{A}/set/{q}.glb", LENTE, *(((1.0, .62, .26),) if q == "camino" else ((.10, .16, .34), (.25, .35, .6))))
        if q == "camino": sube_casa(f"{A}/set/{q}.glb")
        else: __import__("os").system(f'python "{A}/tarjetas.py" {q}')      # las velas sin su disco café
