# -*- coding: utf-8 -*-
"""El caldero del juego, lleno: paredes por dentro y caldo con tropiezos.  python caldero.py → modelos/o1_caldero_<rojo|guiso>.glb"""
import io, json, math, os, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); ns = {}; exec(open(os.path.join(A, "mira_glb.py"), encoding="utf8").read().split("def vista")[0], ns)
R = ns["lee"]("C:/FabricaPesados/wowexport/world/generic/human/passivedoodads/cauldrons/cauldron.glb")
P0 = R[1][0]; q = P0[(P0[:, 1] > 1.305) & (P0[:, 1] < 1.345) & (np.hypot(P0[:, 0], P0[:, 2]) < .72)]; cx, cz, w = np.linalg.lstsq(np.c_[2 * q[:, 0], 2 * q[:, 2], np.ones(len(q))], q[:, 0] ** 2 + q[:, 2] ** 2, rcond=None)[0]; RR = math.sqrt(w + cx * cx + cz * cz); print("boca", len(q), cx, cz, "radio", RR)


def caldo(base, claro, trozos, sem):
    r = np.random.default_rng(sem); S = 512; im = Image.new("RGB", (S, S), base); d = ImageDraw.Draw(im)
    for i in range(90):
        a, q, w = r.random() * 6.28, r.random() * S * .5, r.integers(10, 46); x, y = S / 2 + math.cos(a) * q, S / 2 + math.sin(a) * q; t = r.random(); d.ellipse([x - w, y - w * .7, x + w, y + w * .7], fill=tuple(int(b + (c - b) * t) for b, c in zip(base, claro)))
    im = im.filter(ImageFilter.GaussianBlur(9)); d = ImageDraw.Draw(im)
    for i in range(34):
        a, q, w = r.random() * 6.28, math.sqrt(r.random()) * S * .44, r.integers(9, 22); x, y = S / 2 + math.cos(a) * q, S / 2 + math.sin(a) * q; c = trozos[i % len(trozos)]
        pts = [(x + math.cos(k * 1.05 + a) * w * (.7 + .5 * r.random()), y + math.sin(k * 1.05 + a) * w * (.6 + .4 * r.random())) for k in range(6)]; d.polygon([(u + 3, v + 5) for u, v in pts], fill=tuple(int(b * .5) for b in base)); d.polygon(pts, fill=c); d.line(pts[3:6], fill=tuple(min(255, int(v * 1.35)) for v in c), width=3)
    return im.filter(ImageFilter.GaussianBlur(.8))


def arma(nom, tex, brillo):
    n = 40; an = np.arange(n) / n * 2 * np.pi; r, y = RR * .95, 1.30; D = np.c_[cx + r * np.cos(an), np.full(n, y), cz + r * np.sin(an)]; D = np.vstack([[cx, y + .03, cz], D]).astype("f4"); uv = np.vstack([[.5, .5], np.c_[.5 + .49 * np.cos(an), .5 + .49 * np.sin(an)]]).astype("f4"); I = np.array([[0, 1 + (k + 1) % n, 1 + k] for k in range(n)])
    partes = [(p, i, u, Image.fromarray(q[..., :3]), 0, True) for p, i, u, q, am in R] + [(D, I, uv, tex, brillo, False)]
    bn, bv, ac, prim, mat, img = b"", [], [], [], [], []
    def mete(x, tgt=None):
        nonlocal bn
        bn += b"\0" * (-len(bn) % 4); bv.append(dict(buffer=0, byteOffset=len(bn), byteLength=len(x), **({"target": tgt} if tgt else {}))); bn += x; return len(bv) - 1
    for p, i, u, t, em, dos in partes:
        T = p[i].reshape(-1, 3).astype("f4"); W = u[i].reshape(-1, 2).astype("f4"); N = np.cross(T[1::3] - T[0::3], T[2::3] - T[0::3]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; N = np.repeat(N, 3, 0).astype("f4")
        if dos:                                                       # la misma pared vista por dentro
            q = np.arange(len(T)).reshape(-1, 3)[:, ::-1].ravel(); T, W, N = np.vstack([T, T[q] - N[q] * .004]), np.vstack([W, W[q]]), np.vstack([N, -N[q]])
        a = []
        for x, ty in ((T, "VEC3"), (N, "VEC3"), (W, "VEC2")): ac.append(dict(bufferView=mete(x.astype("<f4").tobytes(), 34962), componentType=5126, count=len(x), type=ty, **({"min": x.min(0).tolist(), "max": x.max(0).tolist()} if x is T else {}))); a.append(len(ac) - 1)
        o = io.BytesIO(); t.convert("RGB").save(o, "PNG"); img.append(dict(bufferView=mete(o.getvalue()), mimeType="image/png")); k = len(img) - 1
        mat.append(dict(name=f"m{k}", pbrMetallicRoughness=dict(baseColorTexture=dict(index=k), metallicFactor=0, roughnessFactor=.9 if dos else .35), **(dict(emissiveTexture=dict(index=k), emissiveFactor=[em] * 3) if em else {}))); prim.append(dict(attributes=dict(POSITION=a[0], NORMAL=a[1], TEXCOORD_0=a[2]), material=k))
    bn += b"\0" * (-len(bn) % 4); j = dict(asset=dict(version="2.0"), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0, name=nom)], meshes=[dict(primitives=prim)], materials=mat, textures=[dict(source=k, sampler=0) for k in range(len(img))], samplers=[dict(wrapS=10497, wrapT=10497)], images=img, accessors=ac, bufferViews=bv, buffers=[dict(byteLength=len(bn))])
    c = json.dumps(j).encode(); c += b" " * (-len(c) % 4); f = os.path.join(A, "modelos", nom + ".glb"); open(f, "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(c) + len(bn)) + struct.pack("<I", len(c)) + b"JSON" + c + struct.pack("<I", len(bn)) + b"BIN\0" + bn); print(f, len(bn) // 1024, "KB")


arma("o1_caldero_rojo", caldo((150, 26, 10), (226, 84, 22), [(196, 40, 20), (120, 58, 30), (232, 150, 60), (86, 110, 40)], 3), .35)
arma("o1_caldero_guiso", caldo((112, 62, 26), (170, 104, 48), [(142, 60, 42), (206, 122, 40), (120, 130, 60), (190, 160, 110)], 8), .12)
