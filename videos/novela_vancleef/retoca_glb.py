# -*- coding: utf-8 -*-
"""Retoques sobre glb ya hechos (27-dic, notas del Ajolote): python retoca_glb.py pulgares|mamporro|olla|vidrio …
pulgares: la hoja de la niña trae la manga rojiza encima del pulgar; se pinta de piel solo lo que usan los triángulos del pulgar · mamporro: el pelaje es casi negro y ninguna luz lo levantaba · olla: el caldero está ladeado (la orilla va de .95 a 1.02) y el caldo a .97 dejaba ver el otro lado: borde interior pegado a la orilla y caldo más abajo"""
import json, struct, io, sys, os, numpy as np, cv2
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); CT = {5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def leer(f): b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), bytearray(b[28 + n:])
def acc(j, b, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); c = NC[a["type"]]; T = np.dtype(CT[a["componentType"]]); st = v.get("byteStride") or c * T.itemsize
    return np.stack([np.frombuffer(b, T, a["count"], o + k * T.itemsize) if st == T.itemsize else np.ndarray((a["count"],), T, b, o + k * T.itemsize, (st,)) for k in range(c)], -1).copy()
def pone(j, b, i, P):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride") or 12
    for k, p in enumerate(np.asarray(P, np.float32)): b[o + k * st:o + k * st + 12] = p.tobytes()
    a["min"], a["max"] = [float(z) for z in np.min(P, 0)], [float(z) for z in np.max(P, 0)]
def imagen(j, b, i): v = j["bufferViews"][j["images"][i]["bufferView"]]; o = v.get("byteOffset", 0); return np.asarray(Image.open(io.BytesIO(bytes(b[o:o + v["byteLength"]]))).convert("RGBA"), np.float32).copy()
def cambia(j, b, i, a):
    q = io.BytesIO(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA").save(q, "PNG"); q = q.getvalue(); b += b"\0" * (-len(b) % 4); j["bufferViews"].append(dict(buffer=0, byteOffset=len(b), byteLength=len(q))); b += q; b += b"\0" * (-len(b) % 4); j["images"][i].update(bufferView=len(j["bufferViews"]) - 1, mimeType="image/png"); j["buffers"][0]["byteLength"] = len(b)
def guarda(f, j, b): t = json.dumps(j).encode(); t += b" " * (-len(t) % 4); b += b"\0" * (-len(b) % 4); open(f + ".tmp", "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(t) + len(b)) + struct.pack("<I", len(t)) + b"JSON" + t + struct.pack("<I", len(b)) + b"BIN\0" + b); os.replace(f + ".tmp", f)
def tex(j, p): return j["textures"][j["materials"][p["material"]]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]
def pulgares(f):
    j, b = leer(f); jn = [j["nodes"][k]["name"] for k in j["skins"][0]["joints"]]; D = [i for i, n in enumerate(jn) if n.endswith(("ThumbL", "ThumbR"))]; p = j["meshes"][0]["primitives"][0]; at = p["attributes"]; ti = tex(j, p); a = imagen(j, b, ti); H = a.shape[0]; dentro = np.zeros(a.shape[:2], np.uint8); fuera = dentro.copy()
    for me in j["meshes"]:
        for p in me["primitives"]:
            if tex(j, p) != ti: continue
            at = p["attributes"]; U = acc(j, b, at["TEXCOORD_0"]) % 1 * H; w = (np.isin(acc(j, b, at["JOINTS_0"]), D) * acc(j, b, at["WEIGHTS_0"])).sum(1); I = acc(j, b, p["indices"]).reshape(-1, 3)
            for t in I: cv2.fillPoly(dentro if w[t].max() > .3 else fuera, [np.round(U[t]).astype(np.int32)], 255)
    print(os.path.basename(f), "pulgar", (dentro > 0).sum(), "compartido", ((dentro > 0) & (fuera > 0)).sum())
    m = (cv2.dilate(dentro, np.ones((5, 5))) > 0) & ~((fuera > 0) & (dentro == 0)); k = H / 256; piel = a[int(150 * k):int(200 * k), int(12 * k):int(40 * k), :3].reshape(-1, 3).mean(0); lab = cv2.cvtColor((a[..., :3] / 255).astype(np.float32), cv2.COLOR_RGB2LAB); pl = cv2.cvtColor((piel / 255).astype(np.float32)[None, None], cv2.COLOR_RGB2LAB)[0, 0]
    malo = m & ((lab[..., 0] < pl[0] - 9) | (lab[..., 1] > pl[1] + 7) | (np.abs(lab[..., 2] - pl[2]) > 14)); g = cv2.GaussianBlur(cv2.dilate(malo.astype(np.uint8), np.ones((9, 9))).astype(np.float32) * m, (0, 0), 2.)[..., None] * m[..., None]
    nue = np.stack([np.full(lab.shape[:2], pl[0]) + (lab[..., 0] - cv2.GaussianBlur(lab[..., 0], (0, 0), 6)) * .5, np.full(lab.shape[:2], pl[1]), np.full(lab.shape[:2], pl[2])], -1).astype(np.float32); a[..., :3] = a[..., :3] * (1 - g) + cv2.cvtColor(nue, cv2.COLOR_LAB2RGB) * 255 * g; print("pintado", int(malo.sum()), piel.round()); cambia(j, b, ti, a); guarda(f, j, b)
def mamporro(f):
    j, b = leer(f); a = imagen(j, b, 0); l = a[..., :3].max(-1, keepdims=True) / 255; k = np.clip((.42 - l) / .3, 0, 1); n = 255 * np.clip(a[..., :3] / 255, 1e-4, 1) ** .60; n = n * np.array((1.10, .94, .80)); a[..., :3] = a[..., :3] * (1 - k) + n * k; cambia(j, b, 0, a); guarda(f, j, b); print(os.path.basename(f), "pelaje aclarado")
def olla(f, cx, cz, radio, borde, caldo):
    """borde(a) = altura de la orilla en el ángulo a; radio = el de la orilla por dentro (yd del set)"""
    j, b = leer(f); hechos = []
    for me in j["meshes"]:
        for p in me["primitives"]:
            n = j["materials"][p["material"]].get("name", "") + "|" + (me.get("name") or "")
            if "caldo" in n: i = p["attributes"]["POSITION"]; P = acc(j, b, i); r = np.hypot(P[:, 0] - cx, P[:, 2] - cz); s = np.where(r > .05, radio[1] / np.maximum(r, .05), 1); P[:, 0] = cx + (P[:, 0] - cx) * s; P[:, 2] = cz + (P[:, 2] - cz) * s; P[:, 1] = caldo; pone(j, b, i, P); hechos.append("caldo")
            if "dentro_olla" in n: i = p["attributes"]["POSITION"]; P = acc(j, b, i); an = np.arctan2(P[:, 2] - cz, P[:, 0] - cx); y0, y1 = P[:, 1].min(), P[:, 1].max(); u = (P[:, 1] - y0) / (y1 - y0); P[:, 0] = cx + radio[0] * np.cos(an); P[:, 2] = cz + radio[0] * np.sin(an); P[:, 1] = (caldo - .04) * (1 - u) + borde(an) * u; pone(j, b, i, P); hechos.append("borde")
    guarda(f, j, b); print(os.path.basename(f), hechos)
def vidrio(nombres=("arroyo", "bodega", "fondo_bodega", "caseta")):
    """v.pon pierde el brillo del vidrio de sets2.farol(): se busca por su textura (no por nombre) y se vuelve a prender. Se puede repetir."""
    mini = lambda a: cv2.resize(a[..., :3], (16, 16), interpolation=cv2.INTER_AREA); j, b = leer(A + "/set/_farol.glb"); i = next(k for k, m in enumerate(j["materials"]) if m.get("emissiveFactor")); V = mini(imagen(j, b, tex(j, dict(material=i))))
    for n in nombres:
        f = f"{A}/set/{n}.glb"; j, b = leer(f); ya = []
        for k, m in enumerate(j["materials"]):
            if m.get("name", "").startswith("relleno") and m.get("alphaMode") != "MASK" and "baseColorTexture" in m.get("pbrMetallicRoughness", {}):
                d = float(np.abs(mini(imagen(j, b, tex(j, dict(material=k)))) - V).mean())
                if d < 6: m.update(emissiveFactor=[.9, .6, .25], emissiveTexture=m["pbrMetallicRoughness"]["baseColorTexture"]); ya.append(m["name"])
        if ya: guarda(f, j, b)
        print(n, "vidrio prendido:", ya)
def puntos(nombres=("arroyo", "bodega", "torre")):
    """los nodos vacíos farol_N / vela_N: luces_mundo solo ve nodos con malla, y estas luces nunca prendieron. Se les cuelga un triángulo de 1 cm. Se puede repetir."""
    import re
    for n in nombres:
        f = f"{A}/set/{n}.glb"; j, b = leer(f); V = [q for q in j["nodes"] if re.match(r"(farol|vela)_\d+$", q.get("name") or "") and "mesh" not in q and not q.get("children")]
        if not V: print(n, "sin puntos vacíos"); continue
        b += b"\0" * (-len(b) % 4); o = len(b); P = np.array([[0, 0, 0], [.01, 0, 0], [0, .01, 0]], np.float32); b += P.tobytes() + np.tile(np.float32([0, 1, 0]), 3).tobytes() + np.zeros(6, np.float32).tobytes() + np.array([0, 1, 2, 0], np.uint16).tobytes(); k, c = len(j["bufferViews"]), len(j["accessors"])
        for d, l in ((0, 36), (36, 36), (72, 24), (96, 6)): j["bufferViews"].append(dict(buffer=0, byteOffset=o + d, byteLength=l))
        j["accessors"] += [dict(bufferView=k, componentType=5126, count=3, type="VEC3", min=[0, 0, 0], max=[.01, .01, 0]), dict(bufferView=k + 1, componentType=5126, count=3, type="VEC3"), dict(bufferView=k + 2, componentType=5126, count=3, type="VEC2"), dict(bufferView=k + 3, componentType=5123, count=3, type="SCALAR")]
        for q in V: j["meshes"].append(dict(name=q["name"], primitives=[dict(attributes=dict(POSITION=c, NORMAL=c + 1, TEXCOORD_0=c + 2), indices=c + 3, material=0)])); q["mesh"] = len(j["meshes"]) - 1
        j["buffers"][0]["byteLength"] = len(b); guarda(f, j, b); print(n, "prendidos:", [q["name"] for q in V])
def plato_frio():
    """la sopa de `papi`, a un palmo del farol: el caldo normal se quema a rosa; este es el mismo plato con el caldo más oscuro"""
    j, b = leer(A + "/set/plato_sopa.glb"); next(m for m in j["materials"] if m["name"] == "sopa").setdefault("pbrMetallicRoughness", {})["baseColorFactor"] = [.42, .50, .55, 1]; guarda(A + "/set/plato_frio.glb", j, b); print("plato_frio")
def contrafuertes(f):
    """los contrafuertes de la torre traían un bloque estirado a 22 px/yd y se veían lisos (28-dic): llevan la misma piedra del muro, a su escala"""
    j, b = leer(f); N_ = [n for n in j["nodes"] if "mesh" in n]; muro = next(j["meshes"][n["mesh"]]["primitives"][0]["material"] for n in N_ if n.get("name") == "g_130066"); n_ = 0
    for n in [n for n in N_ if n.get("name") == "g_129403"]:
        p = j["meshes"][n["mesh"]]["primitives"][0]; at = p["attributes"]; a, nn = acc(j, b, at["POSITION"]), acc(j, b, at["NORMAL"]); I = acc(j, b, p["indices"]).ravel().astype(int).reshape(-1, 3); _, inv = np.unique(a.round(2), axis=0, return_inverse=True); inv = inv.ravel(); par = np.arange(inv.max() + 1)
        for _ in range(60):
            m = par[inv[I]].min(1); par2 = par.copy(); [np.minimum.at(par2, inv[I[:, k]], m) for k in range(3)]
            if (par2 == par).all(): break
            par = par2
        c = par[inv[I[:, 0]]]; van = np.zeros(len(I), bool)
        for q in np.unique(c): y = a[I[c == q]][..., 1]; van |= (c == q) & (y.min() < 0) & (y.max() < 12) & (y.max() - y.min() > 10)
        if not van.any() or a[:, 1].max() < 30: continue
        P = a[I[van]]; M_ = nn[I[van]]; g = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); g /= np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-9); h = np.stack([-g[:, 2], 0 * g[:, 0], g[:, 0]], 1); l = np.linalg.norm(h, axis=1); h = np.where(l[:, None] > .5, h / np.maximum(l[:, None], 1e-9), np.array([1., 0, 0])); h *= np.where(h[:, :1] + h[:, 2:] * .01 < 0, -1, 1)
        w = np.where((l > .5)[:, None, None], np.stack([np.einsum("nkd,nd->nk", P, h), P[..., 1]], -1), P[..., [0, 2]]) * .142; w[..., 1] *= -1
        def mete(x, tipo, ct, **k): b.extend(b"\0" * (-len(b) % 4)); j["bufferViews"].append(dict(buffer=0, byteOffset=len(b), byteLength=x.nbytes)); b.extend(x.tobytes()); j["accessors"].append(dict(bufferView=len(j["bufferViews"]) - 1, componentType=ct, count=len(x), type=tipo, **k)); return len(j["accessors"]) - 1
        V = P.reshape(-1, 3).astype(np.float32); j["meshes"][n["mesh"]]["primitives"].append(dict(attributes=dict(POSITION=mete(V, "VEC3", 5126, min=V.min(0).tolist(), max=V.max(0).tolist()), NORMAL=mete(M_.reshape(-1, 3).astype(np.float32), "VEC3", 5126), TEXCOORD_0=mete(w.reshape(-1, 2).astype(np.float32), "VEC2", 5126)), indices=mete(np.arange(len(V), dtype=np.uint32), "SCALAR", 5125), material=muro, mode=4)); p["indices"] = mete(I[~van].astype(np.uint32).ravel(), "SCALAR", 5125); n_ += int(van.sum())
    b.extend(b"\0" * (-len(b) % 4)); j["buffers"][0]["byteLength"] = len(b); guarda(f, j, b); print("contrafuertes:", n_, "triángulos con la piedra del muro")
if __name__ == "__main__":
    for q in sys.argv[1:]:
        if q == "pulgares": [pulgares(f"{A}/npc/{n}{x}") for n in ("nina", "nina_ceniza") for x in (".glb", ".lig.glb")]
        if q == "mamporro": [mamporro(f"{A}/npc/mamporro{x}") for x in (".glb", ".lig.glb")]
        if q == "olla": olla(A + "/set/colina.glb", 19.105, -13.458, (.436, .47), lambda a: .987 - .036 * np.cos(a - np.radians(15)), .915)
        if q == "contrafuertes": contrafuertes(A + "/set/colina.glb")
        if q == "vidrio": vidrio()
        if q == "puntos": puntos()
        if q == "plato_frio": plato_frio()
