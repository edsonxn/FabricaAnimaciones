# -*- coding: utf-8 -*-
"""25-dic (revisor, T2 25.1-26.9): clip «dobla» de Chance: las DOS manos cerradas sobre el cañón que el Demonio sostiene (cinemática inversa sobre
los puntos reales de WDobla1-3 en su clip «tuerce»), con el tronco echado encima y subiendo conforme el cañón se dobla.
  python _agarra.py <glb de Chance sin ext> <glb de salida>      (CPU) """
import os, sys, struct, json, numpy as np
import _parcha_vivos as V
from _pose import M, A
DX, DZ, DY = 63.0, 3.0, 0.0                                              # Demonio respecto a Chance, en unidades del juego (debe casar con _t2.txt)
LEAD, DUR = .15, 2.3
def Rv(a, b):
    a = a / np.linalg.norm(a); b = b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b; K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c + 1e-9)
def eje(u, g): u = u / np.linalg.norm(u); g = np.radians(g); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); return np.eye(3) + np.sin(g) * K + (1 - np.cos(g)) * K @ K
class C(V.E):
    def __init__(s, r): M.__init__(s, r); s.B = bytearray(s.B); s.pad = {c: i for i, d in enumerate(s.J["nodes"]) for c in d.get("children", [])}; s.n = r
    def guarda(s, p):
        s.B += b"\0" * (-len(s.B) % 4); s.J["buffers"][0]["byteLength"] = len(s.B); j = json.dumps(s.J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
        open(p + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(s.B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(s.B), b"BIN\0") + bytes(s.B)); os.replace(p + ".tmp", p); print("ok", p, s.clips())
def corre(ent, sal):
    c, d = C(ent), M("vivo_demonio"); nd = {x.get("name"): i for i, x in enumerate(d.J["nodes"])}; n = c.nodo
    hijos = lambda i: [i] + [y for x in c.J["nodes"][i].get("children", []) for y in hijos(x)]
    tt = np.arange(0, DUR + .001, .05); L = {}; ed = [n("Bip01 Spine"), n("Bip01 Neck")] + [n(f"Bip01 {l} {b}") for l in "LR" for b in ("UpperArm", "Forearm", "Hand")]
    c.recorta("forcejea", "dobla", np.minimum(tt, c.acc(c.J["animations"][[a["name"] for a in c.J["animations"]].index("forcejea")]["samplers"][0]["input"]).max()), tt); peor = 0
    for t in tt:
        G = c.mundo("dobla", t); td = max(0, t - LEAD); W = d.mundo("tuerce", min(td, 1.95))
        def a_c(p): return np.array([DZ - p[0], p[1] + DY, -(DX + p[2])])
        P = [a_c(W[nd[f"WDobla{i}"]][:3, 3]) for i in (1, 2, 3)]
        w3 = W[nd["WDobla3"]]; w2 = W[nd["WDobla2"]]; u2 = np.linalg.inv(w2) @ w3[:, 3]; dl = u2[:3] / np.linalg.norm(u2[:3]); fin = a_c((w3 @ np.r_[dl * 12, 1])[:3])      # 12 u más allá del último codo
        k = min(1, td / .7); k = k * k * (3 - 2 * k)
        def gira(i, R, o):
            T = np.eye(4); T[:3, :3] = R; T[:3, 3] = o - R @ o
            for x in hijos(i): G[x] = T @ G[x]
        gira(ed[0], eje(np.array([1., 0, 0]), -(46 - 17 * k)), G[ed[0]][:3, 3].copy()); gira(ed[1], eje(np.array([1., 0, 0]), 30 - 12 * k), G[ed[1]][:3, 3].copy())
        for l, (p0, p1), f in (("L", (P[0], P[1]), .75), ("R", (P[2], fin), .55)):
            sh, el, ha = (n(f"Bip01 {l} {b}") for b in ("UpperArm", "Forearm", "Hand")); f1, f4 = n(f"Bip01 {l} Finger1"), n(f"Bip01 {l} Finger4"); th = n(f"Bip01 {l} Thumb12"); f2 = n(f"Bip01 {l} Finger22")
            tan = p1 - p0; obj = p0 + tan * f; tu = tan / np.linalg.norm(tan); fu = G[sh][:3, 3] + np.array([14. if l == "R" else -4., 0, 0]) - obj; fu -= (fu @ tu) * tu; obj = obj + fu / np.linalg.norm(fu) * 4.5
            for _ in range(12):
                nud = G[f1][:3, 3] - G[f4][:3, 3]; palma = (G[f1][:3, 3] + G[f4][:3, 3] + G[f2][:3, 3] + G[th][:3, 3]) / 4
                gira(ha, Rv(nud, tan if nud @ tan > 0 else -tan), G[ha][:3, 3].copy()); palma = (G[f1][:3, 3] + G[f4][:3, 3] + G[f2][:3, 3] + G[th][:3, 3]) / 4
                S, E_, H = G[sh][:3, 3].copy(), G[el][:3, 3].copy(), G[ha][:3, 3].copy(); T = H + (obj - palma); a, b = np.linalg.norm(E_ - S), np.linalg.norm(H - E_); v = T - S; m = np.linalg.norm(v); m2 = min(m, (a + b) * .985); u = v / m
                pol = E_ - S - ((E_ - S) @ u) * u; pol /= np.linalg.norm(pol); x = (a * a - b * b + m2 * m2) / (2 * m2); E2 = S + u * x + pol * np.sqrt(max(0, a * a - x * x)); gira(sh, Rv(E_ - S, E2 - S), S); gira(el, Rv(G[ha][:3, 3] - E2, S + u * m2 - E2), E2)
            palma = (G[f1][:3, 3] + G[f4][:3, 3] + G[f2][:3, 3] + G[th][:3, 3]) / 4; e = np.linalg.norm(palma - obj); peor = max(peor, e)
            if abs(t * 20 % 6) < .01: print(f"t{t:.2f} {l} falla {e:.1f} u  obj {obj.round()}")
        for i in ed: L.setdefault(i, []).append(np.linalg.inv(G[c.pad[i]]) @ G[i])
    for i in ed: c.pon("dobla", i, tt, L[i])
    c.guarda(sal); print("peor", round(peor, 1))
if __name__ == "__main__": corre(*sys.argv[1:3])
