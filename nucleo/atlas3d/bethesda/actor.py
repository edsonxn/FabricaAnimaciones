# -*- coding: utf-8 -*-
"""ACTOR de Skyrim SE con sus animaciones REALES → .glb con piel, esqueleto y clips con nombre (29-dic-2026, tes_enemigos_mal).
Sin Blender ni GPU: malla y pesos con nifly (PyNifly), huesos y clips con hkx.py, .glb escrito a mano. Datos del juego: nunca a git.
  from actor import hacer; hacer("draugr", ["meshes/actors/draugr/character assets/draugrmale.nif", …], "meshes/actors/draugr/character assets/skeleton.hkx",
        "meshes/actors/draugr/animations/", {"idle": "1hmidle", "sale": "alcove_wake"}, armas=[("meshes/weapons/…/sword.nif", "WEAPON")], opaco=True)
  pinta(glb, clip, t, giro, inclina, px) → PIL RGBA (catálogo y pegatinas, CPU)
En la toma: capa `modelo` con `anims=[[t, "sale", vel, bucle], …]`, `frente=180` (miran a −Z). OJO: python SIN -I (nifly vive fuera).
"""
import io
import json
import os
import struct
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, r"C:/Herramientas/pynifly_v19.4/io_scene_nifly"]
import bsa  # noqa: E402
import hkx  # noqa: E402
import modelo as MO  # noqa: E402
_an, _pn = None, None
C4 = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]], float)      # Z arriba (juego) → Y arriba (glTF)


def anims():
    global _an
    _an = _an or bsa.BSA(MO.SK + "Skyrim - Animations.bsa"); return _an


def nifly():
    global _pn
    if _pn is None:
        import logging, pynifly; logging.getLogger().setLevel(logging.ERROR); logging.disable(logging.WARNING); pynifly.NifFile.Load(r"C:/Herramientas/pynifly_v19.4/io_scene_nifly/NiflyDLL.dll"); _pn = pynifly
    return _pn


def M4(b):
    m = np.eye(4); m[:3, :3] = np.array([list(r) for r in b.rotation]) * b.scale; m[:3, 3] = list(b.translation); return m


def TRS(t, q, s):
    x, y, z, w = q; m = np.eye(4)
    m[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * s
    m[:3, 3] = t; return m


def mundo(L, padres):
    W = []
    for i, p in enumerate(padres): W.append(L[i] if p < 0 else W[p] @ L[i])
    return W


class Glb:
    def __init__(s): s.b, s.v, s.a, s.im, s.tx, s.mt, s._t = bytearray(), [], [], [], [], [], {}
    def vista(s, d, tgt=None):
        s.b += b"\0" * (-len(s.b) % 4); s.v.append(dict(buffer=0, byteOffset=len(s.b), byteLength=len(d), **({"target": tgt} if tgt else {}))); s.b += d; return len(s.v) - 1
    def acc(s, x, tipo, tgt=None, lim=False):
        x = np.ascontiguousarray(x); ct = {"f": 5126, "I": 5125, "H": 5123, "B": 5121}[x.dtype.char if x.dtype.char != "L" else "I"]
        a = dict(bufferView=s.vista(x.tobytes(), tgt), componentType=ct, count=len(x), type=tipo)
        if lim: a["min"], a["max"] = np.atleast_1d(x.min(0)).tolist(), np.atleast_1d(x.max(0)).tolist()
        s.a.append(a); return len(s.a) - 1
    def tex(s, png, tope=1024, normal=False, alfa=True):
        k = (png, normal, alfa)
        if k in s._t: return s._t[k]
        from PIL import Image
        im = Image.open(png)
        if max(im.size) > tope: im = im.resize([max(1, q * tope // max(im.size)) for q in im.size], Image.LANCZOS)
        f = io.BytesIO()
        if normal:
            q = np.array(im.convert("RGB")); q[..., 1] = 255 - q[..., 1]; Image.fromarray(q).save(f, "JPEG", quality=90); m = "image/jpeg"      # Skyrim = verde de DirectX
        elif alfa == "suma":                                     # efectos aditivos del juego: el negro es transparente
            q = np.array(im.convert("RGBA")).astype(float); a = q[..., :3].max(2) * q[..., 3] / 255; q[..., :3] = np.clip(q[..., :3] / np.maximum(q[..., :3].max(2, keepdims=True), 1) * 255, 0, 255); q[..., 3] = a; Image.fromarray(q.astype("u1"), "RGBA").save(f, "PNG"); m = "image/png"
        elif alfa and im.mode == "RGBA": im.save(f, "PNG"); m = "image/png"
        else: im.convert("RGB").save(f, "JPEG", quality=90); m = "image/jpeg"
        s.im.append(dict(bufferView=s.vista(f.getvalue()), mimeType=m)); s.tx.append(dict(source=len(s.im) - 1, sampler=0)); s._t[k] = len(s.tx) - 1; return s._t[k]


def hacer(nombre, nifs, esq, carpeta, clips, armas=(), opaco=True, fuera=(), salida=None, emite=None, tinte=None, normales=True, verbo=True, hojas=()):
    """nifs: con piel · armas: [(nif, hueso[, matriz 4x4])] rígidas colgadas de un hueso · emite: {trozo del nombre: [r,g,b]} · tinte: {trozo: [r,g,b]} · fuera: trozos de nombre que no entran"""
    PN = nifly(); E = hkx.esqueleto(anims().lee(esq)); nom, pad = list(E["nombres"]), list(E["padres"]); n0 = len(nom)
    T, R, S = [list(map(np.array, E[k])) for k in "TRS"]; ix = {n: i for i, n in enumerate(nom)}; low = {n.lower(): i for i, n in enumerate(nom)}
    rutas, falta = MO.preparar("tes", [*nifs, *[a[0] for a in armas]]); G = Glb(); mallas = []; W0 = mundo([TRS(t, r, s) for t, r, s in zip(T, R, S)], pad)
    if falta and verbo: print("   faltan:", falta[:6])
    crudo = os.path.join(MO.KIT, "bethesda_crudo", "tes")
    try: SKN = PN.NifFile(MO.preparar("tes", [esq[:-4] + ".nif"])[0][0])      # jerarquía completa (telas que la animación no trae)
    except (Exception, SystemExit): SKN = None
    def hueso(b, nf):
        """índice del hueso b; los del .nif que el esqueleto de animación no trae cuelgan de su ancestro conocido"""
        if b in ix: return ix[b]
        if b.lower() in low: return low[b.lower()]
        nd = (SKN.nodes.get(b) if SKN else None) or nf.nodes.get(b); L = np.eye(4)
        while nd is not None and nd.name not in ix and nd.name.lower() not in low: L = M4(nd.transform) @ L; nd = nd.parent
        p = 0 if nd is None else ix.get(nd.name, low.get(nd.name.lower()))
        u, sg, vt = np.linalg.svd(L[:3, :3]); q = _quat(u @ vt); nom.append(b); pad.append(p); T.append(L[:3, 3]); R.append(q); S.append(np.full(3, sg.mean())); ix[b] = len(nom) - 1
        if verbo: print("   hueso extra", b, "→", nom[p])
        return ix[b]
    for k, r in enumerate(rutas):
        arma = armas[k - len(nifs)] if k >= len(nifs) else None; nf = PN.NifFile(r)
        for sh in nf.shapes:
            if any(q.lower() in sh.name.lower() for q in fuera): continue
            tex = {}
            try: tex = {a: b.replace("\\", "/").lower() for a, b in sh.textures.items() if b}
            except Exception: pass
            efecto = "Effect" in type(sh.shader).__name__ or "effect" in (sh.shader_block_name or "").lower()
            d = tex.get("Diffuse", ""); p = lambda q: os.path.join(crudo, *(q if q.startswith("textures/") else q[q.find("textures/"):] if "textures/" in q else "textures/" + q).split("/"))[:-4] + ".png"
            if efecto and not any(q.lower() in sh.name.lower() for q in [*(emite or {}), *hojas]):
                if verbo: print("   efecto fuera:", sh.name)
                continue
            V = np.array([list(v)[:3] for v in sh.verts], float); F = np.array([list(t)[:3] for t in sh.tris], int); uv = np.array([list(q)[:2] for q in sh.uvs], float)
            if not len(F): continue
            N = np.array([list(q)[:3] for q in (sh.normals or [])], float); J = np.zeros((len(V), 4), int); P_ = np.zeros((len(V), 4)); IB = {}
            bn = sh.bone_names if not arma else []
            if bn:
                L = [[] for _ in V]
                for b in bn:
                    x = sh.get_shape_skin_to_bone(b); j = hueso(b, nf)
                    if x is None: continue
                    IB[j] = M4(x)
                    for vi, w in sh.bone_weights.get(b, []):
                        if w > 0: L[vi].append((w, j))
                for i, q in enumerate(L):
                    q = sorted(q, reverse=True)[:4]; t = sum(w for w, _ in q) or 1
                    for c, (w, j) in enumerate(q): P_[i, c], J[i, c] = w / t, j
            else:                                                    # rígida: cuelga de su hueso
                if arma: j = ix.get(arma[1], low.get(arma[1].lower())); X = M4(sh.global_transform); X = (arma[2] if len(arma) > 2 else np.eye(4)) @ X
                else:
                    nd = sh.parent; X = M4(sh.transform)
                    while nd is not None and nd.name not in ix and nd.name.lower() not in low: X = M4(nd.transform) @ X; nd = nd.parent
                    j = 0 if nd is None else ix.get(nd.name, low.get(nd.name.lower()))
                J[:, 0], P_[:, 0], IB[j] = j, 1, X
            m = dict(name=sh.name, pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=.85))
            al = sh.alpha_property; corte = bool(al and al.properties.flags & 512) and not opaco
            if d and os.path.exists(p(d)): m["pbrMetallicRoughness"]["baseColorTexture"] = dict(index=G.tex(p(d), alfa="suma" if efecto and sh.name not in hojas else corte or efecto))
            if efecto: m.update(alphaMode="MASK", alphaCutoff=.4, doubleSided=True) if sh.name in hojas else m.update(alphaMode="BLEND", doubleSided=True)
            elif verbo: print("   sin textura:", sh.name, d)
            nn = tex.get("Normal", "")
            if normales and nn.endswith("_n.dds") and os.path.exists(p(nn)): m["normalTexture"] = dict(index=G.tex(p(nn), normal=True))
            if corte: m.update(alphaMode="MASK", alphaCutoff=max(.2, al.properties.threshold / 255)); m["doubleSided"] = True
            if tex.get("Glow") and os.path.exists(p(tex["Glow"])): m.update(emissiveTexture=dict(index=G.tex(p(tex["Glow"]), alfa=False)), emissiveFactor=[1, 1, 1])
            for q, c in (emite or {}).items():
                if q.lower() in sh.name.lower():
                    m["emissiveFactor"] = list(c); m["doubleSided"] = True
                    if "baseColorTexture" in m["pbrMetallicRoughness"] and "emissiveTexture" not in m: m["emissiveTexture"] = dict(m["pbrMetallicRoughness"]["baseColorTexture"])
            for q, c in (tinte or {}).items():
                if q.lower() in sh.name.lower(): m["pbrMetallicRoughness"]["baseColorFactor"] = [*c, 1]
            G.mt.append(m); mallas.append(dict(n=sh.name, V=V, F=F, uv=uv, N=N, J=J, P=P_, IB=IB, mat=len(G.mt) - 1))
            if verbo: print(f"   {os.path.basename(r)} · {sh.name}: {len(V)} v, {len(bn)} huesos, tex {os.path.basename(d) or '—'}{' CORTE' if corte else ''}{' EFECTO' if efecto else ''}")
    # ------------------------------------------------ escribe
    n = len(nom); nodos = [dict(name=nom[i].replace("[", "").replace("]", "").strip().replace(" ", "_"), translation=[float(q) for q in T[i]], rotation=[float(q) for q in R[i]], scale=[float(q) for q in S[i]]) for i in range(n)]
    for i in range(n):
        h = [j for j in range(n) if pad[j] == i]
        if h: nodos[i]["children"] = h
    nodos.append(dict(name="raiz_juego", rotation=[-2 ** -.5, 0, 0, 2 ** -.5], children=[i for i in range(n) if pad[i] < 0])); R0 = n; skins, ms = [], []; Ci = np.linalg.inv(C4); esc = [R0]
    for q in mallas:
        u = sorted(set(q["J"][q["P"] > 0].tolist())); lo = {j: i for i, j in enumerate(u)}; JJ = np.zeros_like(q["J"])
        for j, i in lo.items(): JJ[(q["J"] == j) & (q["P"] > 0)] = i
        V = q["V"] @ C4[:3, :3].T; at = dict(POSITION=G.acc(V.astype("f"), "VEC3", 34962, True), TEXCOORD_0=G.acc(q["uv"].astype("f"), "VEC2", 34962), JOINTS_0=G.acc(JJ.astype("H"), "VEC4", 34962), WEIGHTS_0=G.acc(q["P"].astype("f"), "VEC4", 34962))
        N = q["N"]
        if len(N) != len(V) or not np.isfinite(N).all() or np.linalg.norm(N, axis=1).min() < .3:      # mapas de normales en espacio de modelo: el .nif no trae normales
            N = np.zeros((len(V), 3)); a, b, c = (q["V"][q["F"][:, i]] for i in range(3)); f = np.cross(b - a, c - a)
            _, inv = np.unique(np.round(q["V"], 3), axis=0, return_inverse=True); inv = inv.ravel(); Z = np.zeros((inv.max() + 1, 3))
            for i in range(3): np.add.at(Z, inv[q["F"][:, i]], f)
            N = Z[inv]
        N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); at["NORMAL"] = G.acc((N @ C4[:3, :3].T).astype("f"), "VEC3", 34962)
        ms.append(dict(name=q["n"], primitives=[dict(attributes=at, indices=G.acc(q["F"].astype("I").ravel(), "SCALAR", 34963), material=q["mat"])]))
        ib = np.array([(q["IB"][j] @ Ci).T for j in u]).astype("f").reshape(-1, 16); skins.append(dict(joints=u, inverseBindMatrices=G.acc(ib, "MAT4"), skeleton=R0))
        nodos.append(dict(name=q["n"].replace(" ", "_"), mesh=len(ms) - 1, skin=len(skins) - 1)); esc.append(len(nodos) - 1)
    an = []
    for cl, arch in clips.items():
        arch, de, a_ = (arch if isinstance(arch, tuple) else (arch, 0, None)); r = arch if "/" in arch else carpeta + arch + ".hkx"
        x = hkx.animacion(anims().lee(r)); f0 = int(de * (x["cuadros"] - 1) / x["dur"]) if de else 0; f1 = x["cuadros"] if a_ is None else int(a_ * (x["cuadros"] - 1) / x["dur"]) + 1
        ts = np.arange(f1 - f0) * x["dur"] / max(x["cuadros"] - 1, 1); ti = G.acc(ts.astype("f"), "SCALAR", None, True); sm, ch = [], []
        for i, h in enumerate(x["hueso"]):
            if h >= n0: continue
            for ruta, D, tipo in (("translation", x["T"][f0:f1, i], "VEC3"), ("rotation", x["R"][f0:f1, i].copy(), "VEC4")):
                if ruta == "translation" and h == 0: D = D * 0 + D[0] * 0                  # la raíz no avanza: el recorrido lo pone `camina`
                if ruta == "rotation":
                    for f in range(1, len(D)):
                        if (D[f] * D[f - 1]).sum() < 0: D[f] = -D[f]
                fijo = np.abs(D - D[0]).max() < 1e-4
                sm.append(dict(input=ti if not fijo else _cero(G), output=G.acc((D[:1] if fijo else D).astype("f"), tipo), interpolation="LINEAR")); ch.append(dict(sampler=len(sm) - 1, target=dict(node=int(h), path=ruta)))
        an.append(dict(name=cl, samplers=sm, channels=ch))
        if verbo: print(f"   clip {cl} ← {os.path.basename(r)} {ts[-1]:.2f} s")
    J_ = dict(asset=dict(version="2.0", generator="Fabrica actor.py"), scene=0, scenes=[dict(nodes=esc)], nodes=nodos, meshes=ms, skins=skins, materials=G.mt, accessors=G.a, bufferViews=G.v, buffers=[dict(byteLength=len(G.b) + (-len(G.b) % 4))], samplers=[dict(wrapS=10497, wrapT=10497, magFilter=9729, minFilter=9987)])
    if an: J_["animations"] = an
    if G.im: J_["images"], J_["textures"] = G.im, G.tx
    b = bytes(G.b) + b"\0" * (-len(G.b) % 4); j = json.dumps(J_).encode(); j += b" " * (-len(j) % 4)
    f = salida or os.path.join(MO.KIT, "modelos_tes", nombre + ".glb"); open(f, "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(j) + len(b)) + struct.pack("<I", len(j)) + b"JSON" + j + struct.pack("<I", len(b)) + b"BIN\0" + b)
    print(f"{nombre}: {os.path.getsize(f) // 1024} KB, {len(mallas)} mallas, {n} huesos, {len(an)} clips", flush=True); return f


def _cero(G):
    if not hasattr(G, "_c"): G._c = G.acc(np.zeros(1, "f"), "SCALAR", None, True)
    return G._c


def _quat(m):
    q = np.empty(4); t = np.trace(m)
    if t > 0: s = (t + 1) ** .5 * 2; q[:] = (m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s, s / 4
    else:
        i = int(np.argmax(np.diag(m))); j, k = (i + 1) % 3, (i + 2) % 3; s = max(1 + m[i, i] - m[j, j] - m[k, k], 1e-12) ** .5 * 2
        q[i] = s / 4; q[3] = (m[k, j] - m[j, k]) / s; q[j] = (m[j, i] + m[i, j]) / s; q[k] = (m[k, i] + m[i, k]) / s
    return q


# ------------------------------------------------------------------ pintor en CPU
def lee(glb):
    b = open(glb, "rb").read(); L = struct.unpack_from("<I", b, 12)[0]; j = json.loads(b[20:20 + L]); B = b[28 + L:]; K = {5126: "<f4", 5125: "<u4", 5123: "<u2", 5121: "u1"}; D = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
    def acc(i): a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; return np.frombuffer(B, K[a["componentType"]], a["count"] * D[a["type"]], v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(a["count"], -1)
    def img(i): v = j["bufferViews"][j["images"][j["textures"][i]["source"]]["bufferView"]]; return B[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]
    return j, acc, img


def posa(glb, clip=None, t=0.):
    """vértices en el mundo (Y arriba) de cada malla con el clip en el segundo t → [(V, F, uv, N, material)]"""
    j, acc, _ = lee(glb); nd = [dict(t=np.array(q.get("translation", [0, 0, 0]), float), r=np.array(q.get("rotation", [0, 0, 0, 1]), float), s=np.array(q.get("scale", [1, 1, 1]), float)) for q in j["nodes"]]
    if clip:
        a = next(q for q in j["animations"] if q["name"] == clip)
        for c in a["channels"]:
            s = a["samplers"][c["sampler"]]; ti = acc(s["input"])[:, 0]; o = acc(s["output"]); i = int(np.clip(np.searchsorted(ti, t) - 1, 0, max(len(ti) - 2, 0))); k = 0 if len(ti) < 2 else np.clip((t - ti[i]) / (ti[i + 1] - ti[i]), 0, 1)
            v = o[i] if len(ti) < 2 else o[i] * (1 - k) + o[i + 1] * k
            if c["target"]["path"] == "rotation": v = v / np.linalg.norm(v)
            nd[c["target"]["node"]]["t" if c["target"]["path"] == "translation" else "r"] = v
    W = [None] * len(nd)
    def baja(i, P): W[i] = P @ TRS(nd[i]["t"], nd[i]["r"], nd[i]["s"]); [baja(h, W[i]) for h in j["nodes"][i].get("children", [])]
    for i in j["scenes"][0]["nodes"]: baja(i, np.eye(4))
    out = []
    for q in j["nodes"]:
        if "mesh" not in q: continue
        sk = j["skins"][q["skin"]]; IB = acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1); M = np.array([W[h] for h in sk["joints"]]) @ IB
        for p in j["meshes"][q["mesh"]]["primitives"]:
            a = p["attributes"]; V, Jn, w = acc(a["POSITION"]).astype(float), acc(a["JOINTS_0"]).astype(int), acc(a["WEIGHTS_0"]); X = (M[Jn] * w[:, :, None, None]).sum(1)
            out.append((np.einsum("nij,nj->ni", X[:, :3, :3], V) + X[:, :3, 3], acc(p["indices"]).reshape(-1, 3).astype(int), acc(a["TEXCOORD_0"]).astype(float), np.einsum("nij,nj->ni", X[:, :3, :3], acc(a["NORMAL"]).astype(float)), j["materials"][p["material"]], q["name"]))
    return out


def _raster():
    import numba as nb
    @nb.njit(cache=True)
    def f(X, F, UV, N, tex, em, base, corte, Z, I, L, alf):
        H, W = Z.shape; th, tw = tex.shape[:2]
        for k in range(len(F)):
            a, b, c = F[k]; x0, y0, x1, y1, x2, y2 = X[a, 0], X[a, 1], X[b, 0], X[b, 1], X[c, 0], X[c, 1]; ar = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
            if abs(ar) < 1e-9: continue
            for y in range(max(0, int(min(y0, y1, y2))), min(H - 1, int(max(y0, y1, y2)) + 1) + 1):
                for x in range(max(0, int(min(x0, x1, x2))), min(W - 1, int(max(x0, x1, x2)) + 1) + 1):
                    px, py = x + .5, y + .5; u = ((x1 - px) * (y2 - py) - (x2 - px) * (y1 - py)) / ar; v = ((x2 - px) * (y0 - py) - (x0 - px) * (y2 - py)) / ar; w = 1 - u - v
                    if u < 0 or v < 0 or w < 0: continue
                    z = u * X[a, 2] + v * X[b, 2] + w * X[c, 2]
                    if z <= Z[y, x]: continue
                    s = u * UV[a, 0] + v * UV[b, 0] + w * UV[c, 0]; t = u * UV[a, 1] + v * UV[b, 1] + w * UV[c, 1]; ti, si = int((t % 1.) * th) % th, int((s % 1.) * tw) % tw
                    if corte > 0 and tex[ti, si, 3] < corte: continue
                    if corte < 0:
                        q = tex[ti, si, 3] / 255.
                        for i in range(3): I[y, x, i] = min(1., I[y, x, i] + q * tex[ti, si, i] / 255. * .8)
                        alf[y, x] = max(alf[y, x], q); continue
                    n0 = u * N[a, 0] + v * N[b, 0] + w * N[c, 0]; n1 = u * N[a, 1] + v * N[b, 1] + w * N[c, 1]; n2 = u * N[a, 2] + v * N[b, 2] + w * N[c, 2]; q = (n0 * n0 + n1 * n1 + n2 * n2) ** .5 + 1e-9; n0, n1, n2 = n0 / q, n1 / q, n2 / q
                    if n2 < 0: n0, n1, n2 = -n0, -n1, -n2
                    lu = .34 + 1.05 * max(0., n0 * L[0] + n1 * L[1] + n2 * L[2]) + .22 * max(0., n1) + .55 * (1 - n2) ** 3
                    Z[y, x] = z; alf[y, x] = 1
                    for i in range(3): I[y, x, i] = min(1., (tex[ti, si, i] / 255. * base[i]) ** 1. * lu + em[i] * tex[ti, si, i] / 255.)
    return f


_RA = None


def pinta(glb, clip=None, t=0., giro=35., incl=8., px=1000, ss=2, margen=.04, color=1.25):
    """vista 3/4 con fondo transparente. giro 0 = de frente (mira a −Z), + = gira a su izquierda"""
    global _RA
    from PIL import Image
    _RA = _RA or _raster(); P = posa(glb, clip, t); j, acc, img = lee(glb); g, i_ = np.radians(giro + 180), np.radians(incl)
    Ry = np.array([[np.cos(g), 0, np.sin(g)], [0, 1, 0], [-np.sin(g), 0, np.cos(g)]]); Rx = np.array([[1, 0, 0], [0, np.cos(i_), -np.sin(i_)], [0, np.sin(i_), np.cos(i_)]]); A = Rx @ Ry
    V = [p[0] @ A.T for p in P]; al = np.concatenate(V); lo, hi = al.min(0), al.max(0); k = px * ss * (1 - 2 * margen) / max(hi[0] - lo[0], hi[1] - lo[1]); W, H = [int((hi[i] - lo[i]) * k + 2 * margen * px * ss) for i in (0, 1)]
    Z, I, alf = np.full((H, W), -1e18), np.zeros((H, W, 3)), np.zeros((H, W)); L = np.array([-.45, .55, .70]); L /= np.linalg.norm(L); mg = margen * px * ss
    for v, (_, F, uv, N, m, _n) in sorted(zip(V, P), key=lambda q: q[1][4].get('alphaMode') == 'BLEND'):
        X = np.stack([(v[:, 0] - lo[0]) * k + mg, (hi[1] - v[:, 1]) * k + mg, v[:, 2]], 1); b = m["pbrMetallicRoughness"].get("baseColorTexture"); tx = np.array(Image.open(io.BytesIO(img(b["index"]))).convert("RGBA")) if b else np.full((2, 2, 4), 150, "u1")
        _RA(X, F, uv, N @ A.T, tx, np.array(m.get("emissiveFactor", [0, 0, 0]) if "emissiveTexture" in m else [0, 0, 0], float) * .8, np.array(m["pbrMetallicRoughness"].get("baseColorFactor", [1, 1, 1, 1])[:3], float) * color, 255 * m.get("alphaCutoff", 0) if m.get("alphaMode") == "MASK" else -1. if m.get("alphaMode") == "BLEND" else 0., Z, I, L, alf)
    im = Image.fromarray((np.dstack([I, alf]).clip(0, 1) * 255).astype("u1"), "RGBA"); return im.resize((W // ss, H // ss), Image.LANCZOS)
