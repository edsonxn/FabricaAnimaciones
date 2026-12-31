"""_glb_sano.py [--arregla]: revisa TODOS los .glb que usan tomas/T*.json: JSON válido (sin NaN), accesores float sin NaN/Inf (min/max incluidos) y archivos que existan. Con --arregla: UV/pesos/normales malos → 0 (posición mala → se queda y avisa) y rehace min/max. Sale con 1 si algo queda mal."""
import glob, json, math, os, struct, sys, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); K = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
def usados():
    U = set()
    def rec(x):
        if isinstance(x, str) and x.lower().endswith(".glb"): U.add(x)
        elif isinstance(x, dict): [rec(v) for v in x.values()]
        elif isinstance(x, list): [rec(v) for v in x]
    for f in glob.glob(os.path.join(A, os.environ.get("FAB_TOMAS", "tomas"), "T?.json")): rec(json.load(open(f, encoding="utf-8")))
    return sorted(U)
def revisa(f, arregla=False):
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:]); mal = []; uso = {}
    for m in J.get("meshes", []):
        for p in m["primitives"]:
            for k, i in p["attributes"].items(): uso.setdefault(i, (m.get("name"), k))
    for i, a in enumerate(J.get("accessors", [])):
        mm = [x for q in ("min", "max") for x in a.get(q, [])]; malo = any(not math.isfinite(x) for x in mm)
        if a["componentType"] == 5126 and "bufferView" in a:
            v = J["bufferViews"][a["bufferView"]]; c = K[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride") or c * 4
            x = np.ndarray((a["count"], c), "<f4", B, o, (st, 4)); q = ~np.isfinite(x)
            if q.any() or malo:
                mal.append((i, uso.get(i, ("?", "animación/otro")), int(q.any(1).sum()), a["count"]))
                if arregla and uso.get(i, ("", "?"))[1] != "POSITION":
                    x[q] = 0
                    if uso.get(i, ("", ""))[1] in ("NORMAL", "TANGENT"): x[q.any(1), 1] = 1
                    for w, g in (("min", x.min(0)), ("max", x.max(0))):
                        if w in a: a[w] = [float(y) for y in g]
        elif malo: mal.append((i, uso.get(i), "min/max", a["count"]))
    if arregla and mal:
        j = json.dumps(J, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode(); j += b" " * (-len(j) % 4)
        open(f + ".tmp", "wb").write(b[:8] + struct.pack("<I", 28 + len(j) + len(B)) + struct.pack("<I", len(j)) + b"JSON" + j + struct.pack("<I", len(B)) + b"BIN\0" + bytes(B)); os.replace(f + ".tmp", f)
    return mal
if __name__ == "__main__":
    U = usados(); peor = 0
    for u in U:
        f = os.path.join(R, u.lstrip("/"))
        if not os.path.exists(f): print("NO EXISTE", u); peor = 1; continue
        m = revisa(f, "--arregla" in sys.argv)
        if m and "--arregla" in sys.argv: print("SANEADO", u, m[:4]); m = revisa(f)
        if m: print("GLB ROTO", u, m[:6]); peor = 1
    print(len(U), "glb revisados", "✘" if peor else "✔"); sys.exit(peor)
