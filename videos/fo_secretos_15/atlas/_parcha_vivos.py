# -*- coding: utf-8 -*-
"""25-dic (notas del revisor), por CPU y sobre los .glb ya extraídos (respaldo en _resp_25dic/):
 drifter  «sentado»: la guitarra guarda con el pecho la MISMA relación que en «toca» → las dos manos caen en las cuerdas y en el mástil
 rnc      «tira»: retroceso corto con el fusil a nivel (los primeros .3 s del tiro del juego, ida y vuelta)
 demonio_2 «muere»: solo el desplome de dadsdeath (del 5.9 al 8), que acaba tendido y no se repite"""
import json, os, struct, shutil, sys, numpy as np
from _pose import M, K, A
def quat(R):
    m = R; t = np.trace(m)
    if t > 0: s = 2 * np.sqrt(t + 1); q = [(m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s, s / 4]
    else:
        i = int(np.argmax(np.diag(m))); j, k = (i + 1) % 3, (i + 2) % 3; s = 2 * np.sqrt(max(1e-12, 1 + m[i, i] - m[j, j] - m[k, k])); q = [0, 0, 0, (m[k, j] - m[j, k]) / s]; q[i] = s / 4; q[j] = (m[j, i] + m[i, j]) / s; q[k] = (m[k, i] + m[i, k]) / s
    q = np.array(q); return q / np.linalg.norm(q)
class E(M):
    def __init__(s, n):
        s.n = n; r = os.path.join(A, "_resp_25dic", n + ".glb"); o = os.path.join(K, n + ".glb")
        if not os.path.exists(r): shutil.copy2(o, r)
        super().__init__(r); s.B = bytearray(s.B); s.pad = {c: i for i, d in enumerate(s.J["nodes"]) for c in d.get("children", [])}
    def nodo(s, n): return next(i for i, d in enumerate(s.J["nodes"]) if d.get("name") == n)
    def mete(s, a):
        a = np.asarray(a, "<f4"); a = a[:, None] if a.ndim == 1 else a; s.B += b"\0" * (-len(s.B) % 4); s.J["bufferViews"].append(dict(buffer=0, byteOffset=len(s.B), byteLength=a.nbytes)); s.B += a.tobytes()
        s.J["accessors"].append(dict(bufferView=len(s.J["bufferViews"]) - 1, componentType=5126, count=len(a), type={1: "SCALAR", 3: "VEC3", 4: "VEC4"}[a.shape[1]], min=[float(x) for x in a.min(0)], max=[float(x) for x in a.max(0)])); return len(s.J["accessors"]) - 1
    def anim(s, n): return next(a for a in s.J["animations"] if a["name"] == n)
    def recorta(s, de, nuevo, ts, tn):
        """clip `nuevo` = el clip `de` muestreado en los tiempos ts y puesto en los tiempos tn"""
        a = s.anim(de); s.J["animations"] = [x for x in s.J["animations"] if x["name"] != nuevo]; ti = s.mete(tn); o = dict(name=nuevo, channels=[], samplers=[])
        for ch in a["channels"]:
            sm = a["samplers"][ch["sampler"]]; tt = s.acc(sm["input"])[:, 0]; v = s.acc(sm["output"]).astype(float); w = np.stack([np.interp(ts, tt, v[:, k]) for k in range(v.shape[1])], 1)
            if ch["target"]["path"] == "rotation": w /= np.linalg.norm(w, axis=1, keepdims=True)
            o["samplers"].append(dict(input=ti, output=s.mete(w), interpolation="LINEAR")); o["channels"].append(dict(sampler=len(o["samplers"]) - 1, target=dict(ch["target"])))
        s.J["animations"].append(o)
    def pon(s, clip, nodo, tt, Ms):
        a = s.anim(clip); a["channels"] = [c for c in a["channels"] if c["target"]["node"] != nodo]; ti = s.mete(tt); Q = [quat(m[:3, :3] / np.linalg.norm(m[:3, :3], axis=0)) for m in Ms]
        for i in range(1, len(Q)): Q[i] = -Q[i] if Q[i] @ Q[i - 1] < 0 else Q[i]
        for p, v in (("translation", [m[:3, 3] for m in Ms]), ("rotation", Q)):
            a["samplers"].append(dict(input=ti, output=s.mete(v), interpolation="LINEAR")); a["channels"].append(dict(sampler=len(a["samplers"]) - 1, target=dict(node=nodo, path=p)))
    def guarda(s):
        s.B += b"\0" * (-len(s.B) % 4); s.J["buffers"][0]["byteLength"] = len(s.B); j = json.dumps(s.J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); p = os.path.join(K, s.n + ".glb")
        open(p + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(s.B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(s.B), b"BIN\0") + bytes(s.B)); os.replace(p + ".tmp", p); print("ok", s.n, [(a["name"]) for a in s.J.get("animations", [])])
if __name__ == "__main__":
    d = E("vivo_drifter"); print([(i, x.get("name"), s_) for i, x in enumerate(d.J["nodes"]) for s_ in [d.J["nodes"][d.pad[i]].get("name") if i in d.pad else None] if any(k in x.get("name", "") for k in ("Dummy", "uitar", "Spine", "Weapon"))])
    for i, x in enumerate(d.J["nodes"]):
        if x.get("name") == "P_Guitar:0": print("guitarra", {k: v for k, v in x.items() if k != "children"}, [d.J["nodes"][j]["name"] for j in d.J["skins"][x["skin"]]["joints"]][:80] if "skin" in x else "")
    GU, S2 = "Dummy_Main_Anim", "Bip01 Spine2"
    try: gu, s2 = d.nodo(GU), d.nodo(S2)
    except StopIteration: sys.exit("nombres")
    tt = np.arange(0, 9.001, .05); Ms = []
    for t in tt:
        a, b = d.mundo("toca", t), d.mundo("sentado", t); W = b[s2] @ np.linalg.inv(a[s2]) @ a[gu]; Ms.append(np.linalg.inv(b[d.pad[gu]]) @ W)
    d.pon("sentado", gu, tt, Ms); d.guarda()
    r = E("vivo_rnc"); r.recorta("dispara", "tira", [0, .08, .16, .1, 0, 0], [0, .05, .10, .20, .32, .5]); r.guarda()
    z = E("vivo_demonio_2"); n = 30; r_ = np.linspace(0, 1, n); z.recorta("cae", "muere", 6.7 + 1.3 * r_, .75 * r_); z.guarda()
