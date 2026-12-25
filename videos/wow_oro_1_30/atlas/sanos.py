# -*- coding: utf-8 -*-
"""¿Cada GLB está completo por dentro? (texturas, imágenes, materiales, mallas) SIN GPU [Gavilán 24-dic-2026].
  python -X utf8 sanos.py [archivo.json|.glb …]   sin argumentos: criaturas o1_* + todo lo que citan mis tomas"""
import glob, json, os, re, struct, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", ".."))


def lee(p):
    with open(p, "rb") as f:
        m, _, tot = struct.unpack("<4sII", f.read(12))
        if m != b"glTF": return None, "no es GLB"
        n, _ = struct.unpack("<I4s", f.read(8)); j = json.loads(f.read(n)); c = f.read(8); b = struct.unpack("<I4s", c)[0] if len(c) == 8 else 0
    return (j, b), ("cortado: dice %d y pesa %d" % (tot, os.path.getsize(p)) if tot != os.path.getsize(p) else None)


def fallas(p):
    r, e = lee(p); o = [e] if e else []
    if r is None: return o
    j, b = r; T, I, M, B = (j.get(k, []) for k in ("textures", "images", "materials", "bufferViews"))

    def tx(x, donde):
        if isinstance(x, dict):
            for k, v in x.items():
                if k.lower().endswith("texture") and isinstance(v, dict) and "index" in v:
                    i = v["index"]
                    if i is None or not 0 <= i < len(T): o.append("%s.%s pide textura %s de %d" % (donde, k, i, len(T)))
                else: tx(v, donde)
    for i, m in enumerate(M):
        tx(m, "material %d" % i); q = m.get("pbrMetallicRoughness", {})
        if "baseColorTexture" in q and "index" not in q["baseColorTexture"]: o.append("material %d sin index" % i)
    for i, t in enumerate(T):
        s = t.get("source", (t.get("extensions", {}).get("EXT_texture_webp") or {}).get("source"))
        if s is None or not 0 <= s < len(I): o.append("textura %d pide imagen %s de %d" % (i, s, len(I)))
    for i, m in enumerate(I):
        if "uri" in m and not m["uri"].startswith("data:"):
            if not os.path.exists(os.path.join(os.path.dirname(p), m["uri"])): o.append("imagen %d: falta %s" % (i, m["uri"]))
        elif "uri" not in m and not 0 <= m.get("bufferView", -1) < len(B): o.append("imagen %d sin datos" % i)
    for i, v in enumerate(B):
        if v["buffer"] == 0 and b and v.get("byteOffset", 0) + v["byteLength"] > b: o.append("bufferView %d se sale" % i)
    for i, m in enumerate(j.get("meshes", [])):
        for q in m["primitives"]:
            if q.get("material", 0) >= len(M): o.append("malla %d pide material %s de %d (sin textura)" % (i, q.get("material"), len(M)))
    return o


if __name__ == "__main__":
    F = {}
    for a in sys.argv[1:] or sorted(glob.glob(os.path.join(R, "videos/_kit_atlas3d/wx/creatures/o1_*.glb"))) + sorted(glob.glob(os.path.join(A, "tomas", "[GP][0-9]*.json"))):
        if a.endswith(".json"):
            for g in set(re.findall(r'"(/[^"]+?\.glb)"', open(a, encoding="utf8").read())): F.setdefault(R + g, set()).add(os.path.basename(a)[:-5])
        else: F.setdefault(os.path.abspath(a).replace("\\", "/"), set())
    n = 0
    for p, q in sorted(F.items()):
        e = fallas(p) if os.path.exists(p) else ["NO EXISTE"]
        if e: n += 1; print("MAL", os.path.basename(p), sorted(q), "|", "; ".join(e[:4]))
    print(len(F), "modelos,", n, "con falla"); sys.exit(n > 0)
