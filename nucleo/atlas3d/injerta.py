# -*- coding: utf-8 -*-
"""Pasa mallas de un personaje de wow.export a otro del MISMO esqueleto (orejas, pelo, guantes que no salieron en la exportación).
python injerta.py destino.glb origen.glb <regex de mallas> salida.glb [--como <malla del destino>]
La malla nueva usa el material (la piel) de `--como` (por defecto la primera malla del destino) y el esqueleto del destino. [Ajolote 25-dic-2026]"""
import json, re, struct, sys
def lee(f):
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), b[28 + n:28 + n + struct.unpack("<I", b[20 + n:24 + n])[0]]
def escribe(f, j, B):
    B += b"\0" * (-len(B) % 4); j["buffers"][0]["byteLength"] = len(B); J = json.dumps(j, ensure_ascii=False).encode(); J += b" " * (-len(J) % 4)
    open(f, "wb").write(b"glTF" + struct.pack("<2I", 2, 28 + len(J) + len(B)) + struct.pack("<I", len(J)) + b"JSON" + J + struct.pack("<I", len(B)) + b"BIN\0" + B)
def injerta(des, ori, rx, sal, como=None):
    a, A = lee(des); b, B = lee(ori); A = bytearray(A)
    nom = lambda j: [j["nodes"][i]["name"] for i in j["skins"][0]["joints"]]
    na, nb = nom(a), nom(b); pasa = {i: na.index(n) for i, n in enumerate(nb) if n in na}
    ref = next(n for n in a["nodes"] if "mesh" in n and (not como or re.search(como, n["name"]))); mat = a["meshes"][ref["mesh"]]["primitives"][0]["material"]
    padre = next(n for n in a["nodes"] if a["nodes"].index(ref) in n.get("children", [])) if any(a["nodes"].index(ref) in n.get("children", []) for n in a["nodes"]) else None
    T = {5121: ("B", 1), 5123: ("H", 2), 5125: ("I", 4), 5126: ("f", 4)}; N = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
    def datos(i):
        c = b["accessors"][i]; v = b["bufferViews"][c["bufferView"]]; t, z = T[c["componentType"]]; k = N[c["type"]]; p = v.get("byteStride", k * z); o = v.get("byteOffset", 0) + c.get("byteOffset", 0)
        return [struct.unpack_from(f"<{k}{t}", B, o + p * q) for q in range(c["count"])], t, c
    def mete(F, t, c):
        while len(A) % 4: A.append(0)
        o = len(A); A.extend(b"".join(struct.pack(f"<{len(x)}{t}", *x) for x in F)); a["bufferViews"].append(dict(buffer=0, byteOffset=o, byteLength=len(A) - o)); k = {q: c[q] for q in ("componentType", "type", "normalized") if q in c}
        a["accessors"].append(dict(bufferView=len(a["bufferViews"]) - 1, count=len(F), min=[min(q) for q in zip(*F)], max=[max(q) for q in zip(*F)], **k)); return len(a["accessors"]) - 1
    cuenta = []
    for n in b["nodes"]:
        if "mesh" not in n or not re.search(rx, n["name"]): continue
        P = []
        for p in b["meshes"][n["mesh"]]["primitives"]:
            I, t, c = datos(p["indices"]); usa = sorted({x[0] for x in I}); nuevo = {v: k for k, v in enumerate(usa)}; q = dict(material=mat, mode=p.get("mode", 4), attributes={})      # solo los vértices de esta malla
            for k, i in p["attributes"].items():
                D, dt, dc = datos(i); D = [D[u] for u in usa]
                if k.startswith("JOINTS"): D = [tuple(pasa.get(x, na.index("bone_Head")) for x in f) for f in D]
                q["attributes"][k] = mete(D, dt, dc)
            q["indices"] = mete([(nuevo[x[0]],) for x in I], t, c); P.append(q); cuenta.append((n["name"], len(I) // 3))
        a["meshes"].append(dict(name=n["name"], primitives=P)); a["nodes"].append({**{k: v for k, v in n.items() if k not in ("mesh", "children")}, "mesh": len(a["meshes"]) - 1, "skin": ref.get("skin", 0)}); i = len(a["nodes"]) - 1
        (padre["children"] if padre else a["scenes"][a.get("scene", 0)]["nodes"]).append(i)
    escribe(sal, a, bytes(A)); print(sal, cuenta, f"{len(pasa)}/{len(nb)} huesos comunes")
if __name__ == "__main__":
    q = sys.argv[1:]; c = q[q.index("--como") + 1] if "--como" in q else None; injerta(*q[:4], c)
