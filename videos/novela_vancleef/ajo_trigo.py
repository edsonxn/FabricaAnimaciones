# -*- coding: utf-8 -*-
"""Ajolote (29-dic): trigo quemado del camino con tallos de verdad. Edson: «esos pastos dales una mejora, se ven sobrepuestos algo mal».
Antes: dos láminas planas cruzadas por mata (sets3.trigo): el pie cortado en línea recta, encimadas en forma de barda y azules de noche.
Ahora: cada mata nace de un punto, abre en abanico y trae tallos quebrados, enteros con espiga y caídos; de la vereda hacia adentro suben: ceniza y rastrojo → quebrados → enteros. Sin transparencias.
python ajo_trigo.py → set/ajo_trigo.glb (anexo) y set/ajo_camino.glb (camino.glb sin la malla «matas_trigo»)"""
import json, math, os, struct, sys, numpy as np
from PIL import Image; from scipy.spatial import cKDTree
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
import lugar, sets3; from sets1 import nuevo; from fondos import fbm
r = np.random.default_rng(29); alt = lugar.alto("camino")
# paleta: una columna por tono, de la raíz (abajo, en sombra) a la punta
TON = np.array([(74, 58, 46), (104, 82, 60), (138, 106, 68), (166, 126, 74), (120, 108, 94), (52, 44, 40), (186, 144, 84), (92, 86, 56)], np.float32); NT = len(TON)
def paleta():
    v = np.linspace(1, 0, 128)[:, None, None]; som = .36 + .64 * np.clip(v / .55, 0, 1); g = np.random.default_rng(3).normal(0, 1, (128, NT * 8, 1)); c = np.repeat(TON, 8, 0)[None] * som * (1 + .07 * g); c[:, :, :] *= (1 - .55 * np.clip((v - .86) / .14, 0, 1) * (np.arange(NT * 8)[None, :, None] % 16 < 8)); return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
class Hierba:
    def __init__(s): s.P, s.N, s.U, s.I, s.k = [], [], [], [], 0
    def mete(s, V, N, U, I): s.P.append(V.reshape(-1, 3)); s.N.append(N.reshape(-1, 3)); s.U.append(U.reshape(-1, 2)); s.I.append((I + s.k).reshape(-1, 3)); s.k += V.reshape(-1, 3).shape[0]
    def tallos(s, B, az, abre, h, w, ton, seg=3, cae=.25, quiebra=None, v0=0., v1=1.):
        """N tiras: nacen en B (N, 3), se abren hacia az, alto h, ancho w; cae = cuánto se doblan; quiebra = altura (0-1) donde el tallo se parte y cuelga. → punta y dirección de la punta"""
        n = len(B); t = np.linspace(0, 1, seg + 1)[None, :, None]; D = np.stack([np.cos(az), az * 0, np.sin(az)], -1)[:, None]; up = np.array([0, 1., 0]); H_ = h[:, None, None]; ab, ca = abre[:, None, None], np.broadcast_to(cae, n)[:, None, None]
        C = B[:, None] + H_ * (up * (t - .22 * ca * t ** 2) + D * (ab * t + ca * t ** 2))
        if quiebra is not None: q = quiebra[:, None, None]; e = np.clip(t - q, 0, 1); C = np.where(t > q, B[:, None] + H_ * (up * (q - .55 * e) + D * (ab * q + ca * q ** 2 + .85 * e)), C)
        T = np.gradient(C, axis=1); T /= np.linalg.norm(T, axis=-1, keepdims=True) + 1e-9; gi = az + r.uniform(-1.3, 1.3, n) + 1.57; W = np.stack([np.cos(gi), gi * 0, np.sin(gi)], -1)[:, None] * w[:, None, None] * .5 * (1 - .72 * t ** 1.6); V = np.stack([C - W, C + W], 2); no = np.cross(T, W); no /= np.linalg.norm(no, axis=-1, keepdims=True) + 1e-9; no = no * np.sign((no * (D + .001)).sum(-1, keepdims=True) + 1e-9) * .55 + up * .75; no /= np.linalg.norm(no, axis=-1, keepdims=True)
        u = (ton + r.uniform(.12, .88, n)) / NT; vv = 1 - (v0 + (v1 - v0) * t[0, :, 0]); U = np.stack(np.broadcast_arrays(u[:, None, None], vv[None, :, None]), -1); U = np.broadcast_to(U, (n, seg + 1, 2, 2)) if U.shape[2] != 2 else U; a = (np.arange(n)[:, None] * (seg + 1) * 2 + np.arange(seg) * 2).ravel(); f = np.stack([a, a + 1, a + 2, a + 1, a + 3, a + 2, a, a + 2, a + 1, a + 1, a + 2, a + 3], -1); s.mete(V, np.repeat(no[:, :, None], 2, 2), np.array(U), f); return C[:, -1], T[:, -1]
    def espigas(s, P, T, l, w, ton):
        """dos rombos cruzados por espiga, más anchos abajo"""
        n = len(P); T = T + np.array([0, -.35, 0]); T /= np.linalg.norm(T, axis=1, keepdims=True); a = np.cross(T, [0, 1., .02]); a /= np.linalg.norm(a, axis=1, keepdims=True) + 1e-9; b = np.cross(T, a)
        for q in (a, b): V = np.stack([P - T * .02, P + T * l[:, None] * .38 + q * w[:, None], P + T * l[:, None], P + T * l[:, None] * .38 - q * w[:, None]], 1); u = (ton + r.uniform(.2, .8, n)) / NT; U = np.stack([np.repeat(u[:, None], 4, 1), np.tile([.45, .12, .02, .28], (n, 1))], -1); no = np.broadcast_to((np.array([0, .8, 0]) + .5 * np.cross(T, q))[:, None], V.shape); o = np.arange(n) * 4; f = np.stack([o, o + 1, o + 2, o, o + 2, o + 3, o, o + 2, o + 1, o, o + 3, o + 2], -1); s.mete(V, np.array(no), U, f)
def pie(x, z, k): return np.stack([x, alt(x, z) - .05, z], -1)
def azar(n): return r.uniform(-60, 60, (2, n))
def hace():
    G = Hierba(); KC = [k for _, k in json.load(open(f"{A}/previews/cielo/cam_camino.json"))]; cam = [k["c"] for k in KC]; kc = cKDTree(np.array(cam)[:, [0, 2]]); C, F = sets3.CARRO, sets3.FAROLAS
    def seve(x, z):
        """en cuadro de alguna cámara (con 12° de margen por lado, o a menos de 3 yd): lo que nadie ve no se construye"""
        o = np.zeros(len(x), bool)
        for k_ in KC:
            f = np.array([k_["d"][0], k_["d"][2]]); f /= np.linalg.norm(f); a, b = x - k_["c"][0], z - k_["c"][2]; me = math.atan(math.tan(math.radians(k_["fov"] / 2)) * 16 / 9) + math.radians(12); o |= (np.abs(np.arctan2(a * f[1] - b * f[0], a * f[0] + b * f[1])) < me) | (np.hypot(a, b) < 3)
        return o
    def deja(x, z, aire=2.2): k = np.hypot(x - C[0], z - C[1]) > 3.4; k &= ~((x < C[0]) & (x > -9) & (np.abs(z - C[1] + 1.2) < 4.2)); k &= np.hypot(x + 5.4, z + 15.4) > .9; return k & seve(x, z) & (kc.query(np.stack([x, z], -1))[0] > aire) & np.all([np.hypot(x - a, z - b) > .9 for a, b in F], 0)
    # ── matas de trigo: nacen en montones, no parejas; el alto sube desde la vereda y ondula
    x, z = azar(60000); d = sets3.lejos_senda(x, z) + 1.5 * (fbm(x / 3.1, z / 3.1, 41, 3) - .5); q = sets3.quemado(x, z); cl = fbm(x / 2.3 + 9, z / 2.3, 43, 3); dens = np.clip((cl - .34) / .22, .06, 1) * np.where(d < 5, .62, np.where(d < 12, .80, np.where(d < 20, .42, .20))); k = (r.random(len(x)) < q * dens) & (d > 2.9) & deja(x, z); x, z, d = x[k], z[k], d[k]
    alto = np.clip(.24 + (d - 2.9) * .23, .24, 1.12) * (.72 + .62 * fbm(x / 7, z / 7, 47, 3)); vista = (x > -6) & (np.abs((z + 14) - (x + 9.5) * .47) < 5 + np.clip(x + 9, 0, 40) * .22); alto = np.where(vista, np.minimum(alto, .8), alto); dc = kc.query(np.stack([x, z], -1))[0]; B = pie(x, z, 0); nm = 0
    for a, b, n, seg, g in ((0, 9, 34, 4, .019), (9, 20, 18, 3, .031), (20, 36, 8, 2, .058), (36, 999, 4, 2, .10)):
        i = np.where((dc >= a) & (dc < b))[0]; nm += len(i)
        if not len(i): continue
        j = np.repeat(i, n); m = len(j); az = r.uniform(0, 6.283, m); ra = r.uniform(0, .13, m) ** 1. * (1 + (dc[j] > 20)); p = B[j] + np.stack([np.cos(az) * ra, r.uniform(-.02, .01, m), np.sin(az) * ra], -1); h = alto[j] * r.uniform(.45, 1.15, m); viento = .10; az2 = np.where(r.random(m) < .35, .6 + r.normal(0, .5, m), az)
        ent = (h > .55) & (r.random(m) < .30); rot = ~ent & (r.random(m) < .55); ton = r.choice(NT, m, p=(.17, .22, .18, .08, .15, .15, .02, .03)); ton[ent] = r.choice([1, 2, 3, 4, 6], ent.sum(), p=(.16, .30, .27, .15, .12)); ab = r.uniform(.04, .34, m) + viento; an = g * r.uniform(.75, 1.3, m)
        for e, kw in ((ent, dict(cae=.16)), (rot, dict(cae=.10, quiebra=True)), (~ent & ~rot, dict(cae=.22))):
            if not e.any(): continue
            if kw.get("quiebra") is True: kw["quiebra"] = r.uniform(.42, .80, e.sum())
            P, T = G.tallos(p[e], az2[e], ab[e], h[e], an[e], ton[e], max(seg, 3) if "quiebra" in kw else seg, **kw)
            if e is ent: G.espigas(P, T, r.uniform(.15, .24, len(P)) * (1 if a < 20 else 1.4), r.uniform(.018, .028, len(P)) * (1 if a < 9 else 1.5 if a < 20 else 2.4), ton[e])
    # ── pasto seco y corto al pie de las matas y en la orilla: tapa la raya entre paja y tierra
    x, z = azar(150000); d = sets3.lejos_senda(x, z) + 1.1 * (fbm(x / 2.2, z / 2.2, 51, 3) - .5); dc = kc.query(np.stack([x, z], -1))[0]; k = (d > 2.45) & (d < 13) & (r.random(len(x)) < np.clip((d - 2.45) / 1.3, .10, 1) * np.where(dc < 14, .9, np.where(dc < 26, .35, 0)) * np.clip((fbm(x / 1.7, z / 1.7, 53, 3) - .30) / .22, .12, 1)) & deja(x, z, 1.3); x, z, dc = x[k], z[k], dc[k]; B = pie(x, z, 0); j = np.repeat(np.arange(len(x)), 15); m = len(j); az = r.uniform(0, 6.283, m); ra = r.uniform(0, .16, m); G.tallos(B[j] + np.stack([np.cos(az) * ra, ra * 0, np.sin(az) * ra], -1), az, r.uniform(.15, .8, m), r.uniform(.10, .30, m), r.uniform(.009, .017, m) * np.where(dc[j] < 14, 1, 1.8), r.choice([1, 2, 3, 6, 7], m, p=(.16, .28, .26, .16, .14)), 2, cae=.45, v0=.25); np_ = len(x)
    # ── tallos caídos sobre la tierra
    x, z = azar(60000); d = sets3.lejos_senda(x, z); dc = kc.query(np.stack([x, z], -1))[0]; k = (d > 2.3) & (d < 8) & (dc < 18) & (r.random(len(x)) < .75 * np.clip(sets3.quemado(x, z) + .25, 0, 1)) & deja(x, z, 1.2); x, z = x[k], z[k]; m = len(x); az = r.uniform(0, 6.283, m); l = r.uniform(.2, .6, m); p = pie(x, z, 0) + [0, .065, 0]; e = pie(x + np.cos(az) * l, z + np.sin(az) * l, 0) + [0, .07, 0]; W = np.stack([-np.sin(az), az * 0, np.cos(az)], -1) * r.uniform(.008, .014, m)[:, None]; V = np.stack([p - W, p + W, e + W * .5, e - W * .5], 1); u = (r.choice(NT, m) + .5) / NT; U = np.stack([np.repeat(u[:, None], 4, 1), np.tile([.35, .35, .1, .1], (m, 1))], -1); o = np.arange(m) * 4; G.mete(V, np.broadcast_to([0, 1., 0], V.shape).copy(), U, np.stack([o, o + 1, o + 2, o, o + 2, o + 3, o, o + 2, o + 1, o, o + 3, o + 2], -1))
    S, v = nuevo(); t = S.textura(paleta(), "trigo_tallos", .97); S.J["materials"][t].update(doubleSided=False); I = np.concatenate(G.I); S.malla(np.concatenate(G.P).astype(np.float32), np.concatenate(G.N).astype(np.float32), np.concatenate(G.U).astype(np.float32), I.astype(np.uint32), t, "matas_trigo"); v.cierra(); S.guarda(f"{A}/set/ajo_trigo_tmp.glb"); os.replace(f"{A}/set/ajo_trigo_tmp.glb", f"{A}/set/ajo_trigo.glb"); print(nm, "matas,", np_, "pastos,", m, "caídos,", len(I) // 1000, "mil triángulos", os.path.getsize(f"{A}/set/ajo_trigo.glb") >> 20, "MB")
def quita():
    b = open(f"{A}/set/camino.glb", "rb").read(); l = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + l]); q = {i for i, n in enumerate(j["nodes"]) if "mesh" in n and "matas_trigo" in (n.get("name"), j["meshes"][n["mesh"]].get("name"))}
    for n in j["nodes"]:
        if "children" in n: n["children"] = [c for c in n["children"] if c not in q]
    for e in j["scenes"]: e["nodes"] = [c for c in e["nodes"] if c not in q]
    t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4); r_ = b[20 + l:]; open(f"{A}/set/ajo_camino.glb", "wb").write(b"glTF" + struct.pack("<II", 2, 20 + len(t) + len(r_)) + struct.pack("<I", len(t)) + b"JSON" + t + r_); print("camino sin", len(q), "malla(s) de trigo")
if __name__ == "__main__": hace(); quita()
