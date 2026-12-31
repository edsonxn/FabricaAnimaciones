# -*- coding: utf-8 -*-
"""Cuerpos ligeros: el mismo GLB sin las animaciones que ninguna toma usa (cada cuerpo del juego trae 96; con 16 en escena el navegador se cae).
python ligero.py [nombre…]  → npc/<nombre>.lig.glb; cine_v.gente lo toma solo si existe y es más nuevo que el original. Sin nombres: todos los papeles."""
import glob, json, os, re, struct, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
def usadas():
    s = "".join(open(f, encoding="utf8").read() for f in glob.glob(A + "/toma/*.json") + glob.glob(A + "/actos_p*.py") + [A + "/cine_v.py", A + "/capas_vancleef.js", A + "/../../nucleo/atlas3d/novela.py", A + "/../../nucleo/atlas3d/capas_accion.js", A + "/../../nucleo/atlas3d/atlas.js"])
    return set(re.findall(r"[\"'`/|(]([A-Z][A-Za-z0-9]{2,})(?=[\"'`/|)])", s)) | {"Stand", "Walk", "Run", "HandsClosed"}
def hace(n, U):
    f = f"{A}/npc/{n}.glb"; b = open(f, "rb").read(); k = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + k]); bi = b[28 + k:]; t0 = len(j["animations"])
    j["animations"] = [a for a in j["animations"] if a["name"].split(" (")[0] in U]; ac = sorted({s[q] for a in j["animations"] for s in a["samplers"] for q in ("input", "output")} | {v for m in j["meshes"] for p in m["primitives"] for v in [*p["attributes"].values(), *([p["indices"]] if "indices" in p else []), *[w for t in p.get("targets", []) for w in t.values()]]} | {s["inverseBindMatrices"] for s in j.get("skins", []) if "inverseBindMatrices" in s})
    na = {o: i for i, o in enumerate(ac)}; j["accessors"] = [j["accessors"][o] for o in ac]; bv = sorted({a["bufferView"] for a in j["accessors"] if "bufferView" in a} | {i["bufferView"] for i in j.get("images", []) if "bufferView" in i}); nb = {o: i for i, o in enumerate(bv)}; out = bytearray(); V = []
    for o in bv:
        v = dict(j["bufferViews"][o]); q = bi[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]]; out += b"\0" * (-len(out) % 4); v["byteOffset"] = len(out); out += q; V.append(v)
    j["bufferViews"] = V
    for a in j["accessors"]:
        assert "sparse" not in a
        if "bufferView" in a: a["bufferView"] = nb[a["bufferView"]]
    for i in j.get("images", []):
        if "bufferView" in i: i["bufferView"] = nb[i["bufferView"]]
    for a in j["animations"]:
        for s in a["samplers"]: s["input"], s["output"] = na[s["input"]], na[s["output"]]
    for m in j["meshes"]:
        for p in m["primitives"]:
            p["attributes"] = {q: na[v] for q, v in p["attributes"].items()}
            if "indices" in p: p["indices"] = na[p["indices"]]
            if p.get("targets"): p["targets"] = [{q: na[v] for q, v in t.items()} for t in p["targets"]]
    for s in j.get("skins", []):
        if "inverseBindMatrices" in s: s["inverseBindMatrices"] = na[s["inverseBindMatrices"]]
    out += b"\0" * (-len(out) % 4); j["buffers"] = [dict(byteLength=len(out))]; t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4)
    open(f"{A}/npc/{n}.lig.glb", "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(t) + len(out)) + struct.pack("<I", len(t)) + b"JSON" + t + struct.pack("<I", len(out)) + b"BIN\0" + bytes(out)); print(n, t0, "→", len(j["animations"]), "animaciones,", len(b) // 10**6, "→", len(out) // 10**6, "MB")
def nombres(f):
    with open(f, "rb") as q: b = q.read(20); return [a["name"].split(" (")[0] for a in json.loads(q.read(struct.unpack("<I", b[12:16])[0]))["animations"]]
def asegura(m, usa=()):
    """ruta del cuerpo ligero al día (lo rehace si el original cambió o si le falta una animación que la escena pide)"""
    f, g = f"{A}/npc/{m}.glb", f"{A}/npc/{m}.lig.glb"
    if not os.path.exists(g) or os.path.getmtime(g) < os.path.getmtime(f) or set(usa) & set(nombres(f)) - set(nombres(g)): hace(m, usadas() | set(usa))
    return m + ".lig"
if __name__ == "__main__":
    import cine_v; U = usadas(); L = sys.argv[1:] or sorted({p["m"] for p in cine_v.P.values()})
    for n in L:
        if os.path.exists(f"{A}/npc/{n}.glb"): hace(n, U)
