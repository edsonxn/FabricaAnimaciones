# -*- coding: utf-8 -*-
"""python maqueta.py → previews/_maqueta.jpg: las cámaras de toma/prueba_camarote.json vistas con un trazador en CPU (sin GPU ni luces): set, puertas, dados y muñecos en pose de reposo. Solo para encuadre."""
import io, json, math, os, sys, numpy as np
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, "../.."); sys.path[:0] = [os.path.join(R, "nucleo/atlas3d"), A]
import viste
D = json.load(open(A + "/toma/prueba_camarote.json", encoding="utf8")); M = D["capas"][0]["marco"]; X = lambda u, v: (M[0] + u * (M[1] - M[0]), M[2] + v * (M[3] - M[2])); ZM = float(os.environ.get("ZM", 1)); PLANA = bool(os.environ.get("PLANA")); W, H = int(480 * ZM), int(270 * ZM)
def cl(k, t):
    if not isinstance(k, list): return k or 0
    if t <= k[0][0]: return k[0][1]
    for a, b in zip(k, k[1:]):
        if t <= b[0]: f = (t - a[0]) / max(b[0] - a[0], 1e-6); f = f * f * (3 - 2 * f); return a[1] + (b[1] - a[1]) * f
    return k[-1][1]
TX = {}
def tex(m):
    if m[0] not in TX: TX[m[0]] = np.asarray(Image.open(io.BytesIO(m[0])).convert("RGB"), np.float32) * np.array(m[4]) if m[0] else np.full((2, 2, 3), 200, np.float32)
    return TX[m[0]]
def malla(ruta, M3, o, oculta="zzz"): return [(P @ M3.T + o, U, I.reshape(-1, 3), tex(m)) for P, N, U, I, m in viste.piezas(ruta, oculta)]
ru = lambda g: R + g if g.startswith("/") else g
SET = malla(ru(D["capas"][0]["gltf"]), np.eye(3), np.zeros(3), None); alt = np.concatenate([p[0][p[2]] for p in SET])
def piso(x, z, y0):
    A_, B, C = alt[:, 0], alt[:, 1], alt[:, 2]; d = (B[:, 2]-C[:, 2])*(A_[:, 0]-C[:, 0]) + (C[:, 0]-B[:, 0])*(A_[:, 2]-C[:, 2]); ok = abs(d) > 1e-7; e = np.where(ok, d, 1); u = ((B[:, 2]-C[:, 2])*(x-C[:, 0]) + (C[:, 0]-B[:, 0])*(z-C[:, 2]))/e; v = ((C[:, 2]-A_[:, 2])*(x-C[:, 0]) + (A_[:, 0]-C[:, 0])*(z-C[:, 2]))/e; m = ok & (u >= 0) & (v >= 0) & (u+v <= 1); h = (u*A_[:, 1] + v*B[:, 1] + (1-u-v)*C[:, 1])[m]; h = h[h < y0 + 1.6]; return float(h.max()) if len(h) else y0
def escena(t):
    L = list(SET); P0 = {}
    for c in D["capas"]:
        if c["tipo"] == "puertas":
            for h in c["hojas"]: x, z = X(h["u"], h["v"]); L += malla(ru(h["gltf"]), viste._eje((0, 1, 0), c["giro"]) @ viste._eje(np.array(h["eje"]) / np.linalg.norm(h["eje"]), h["abre"] * cl(h["op"], t)) * c["esc"], np.array([x, h["yg"], z]))
        if c["tipo"] == "dados":
            for q in c["lista"]:
                if t >= q["t0"]: f = min(1, (t - q["t0"]) / (q["t1"] - q["t0"])); a, b = X(*q["va"][0]), X(*q["va"][1]); k = (1 - f) ** 2.1; x, z = b[0] + (a[0] - b[0]) * k, b[1] + (a[1] - b[1]) * k; L += malla(ru(q["gltf"]), viste._m(dict(rotation=q["q"]))[:3, :3] * q["r"], np.array([x, piso(x, z, .5) + q["r"] * .8, z]))
        if c["tipo"] == "actor":
            s = c["tramos"][0]
            for q in c["tramos"]: s = q if t >= q["de"] else s
            if s.get("oculto"): continue
            if "camina" in s: K = s["camina"]; u, v = (np.interp(t, [k[0] for k in K], [k[i] for k in K]) for i in (1, 2))
            else: u, v = s["u"], s["v"]
            P0[c["id"]] = X(u, v); m = s["mira"]; q = X(*m) if isinstance(m, list) else P0.get(m, (0, 0)); x, z = P0[c["id"]]; g = math.degrees(math.atan2(-(q[1] - z), q[0] - x)); oc = "EyeGlow|" + (c.get("oculta") or "zzz") + "|Head_Item|Shoulder|-hand"; b = viste.caja(ru(c["gltf"]), oc)[1][1]; y = s["fijo"] if s.get("fijo") is not None else piso(x, z, .5); k = c["altoYd"] / b * (.62 if "Kneel" in s.get("reposo", "") else 1)
            L += malla(ru(c["gltf"]), viste._eje((0, 1, 0), g) * (c["altoYd"] / b) * np.array([1, k / (c["altoYd"] / b), 1])[:, None], np.array([x, y, z]), oc)
            aj = c.get("adjuntos")
            for cl_, no in (("cabeza", "Head_Item"), ("hombroL", "Shoulder (L)"), ("hombroR", "Shoulder (R)")) if isinstance(aj, dict) else ():
                if __import__("re").search(c.get("oculta") or "zzz", no): continue
                if any(__import__("re").search(r[0], no) and not (r[1] <= t < (r[2] if len(r) > 2 else 99)) for r in c.get("prenda", [])): continue
                e_ = c["altoYd"] / b; G_ = viste._eje((0, 1, 0), g) * e_; otros = "|".join(["^v_.*_", "-hand"] + [__import__("re").escape(o) for o in ("Head_Item", "Shoulder (L)", "Shoulder (R)") if o != no]); L += malla(ru(c["gltf"]), G_, np.array([x, y, z]) + G_ @ np.array(aj[cl_]), otros)
    return L
def foto(t):
    P = next(c for c in D["capas"] if c["tipo"] == "planos")["lista"]; i = max(n for n, p in enumerate(P) if t >= p["de"]); p = P[i]; fin = P[i + 1]["de"] if i + 1 < len(P) else p["de"] + 5; s = (t - p["de"]) / (fin - p["de"]); q = {k: v + (p["hasta"].get(k, v) - v) * s for k, v in p["libre"].items()}; x, z = X(q["u"], q["v"]); T = np.array([x, q["yg"], z]); a, g = math.radians(q["incl"]), math.radians(q["giro"]); d = np.array([math.cos(a) * math.sin(g), math.sin(a), math.cos(a) * math.cos(g)]); C = T + d * q["dist"]
    r = np.cross([0, 1, 0], d); r /= np.linalg.norm(r); u = np.cross(d, r); F = H / 2 / math.tan(math.radians(q["fov"]) / 2); img = np.zeros((H, W, 3), np.float32); Z = np.full((H, W), 1e9, np.float32); near = .04
    for V, U, I, tx in escena(t):
        Q = (V - C) @ np.stack([r, u, -d], 1); n = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; lz = np.ones(len(I)) if PLANA else .45 + .55 * abs(n @ np.array([.4, .7, .59])); th, tw = tx.shape[:2]
        for k, f in enumerate(I):
            pol = [(Q[j], U[j]) for j in f]
            if min(p[0][2] for p in pol) > near: ps = [pol]
            elif max(p[0][2] for p in pol) <= near: continue
            else:
                o = []
                for a_, b_ in zip(pol, pol[1:] + pol[:1]):
                    if a_[0][2] > near: o.append(a_)
                    if (a_[0][2] > near) != (b_[0][2] > near): w = (near - a_[0][2]) / (b_[0][2] - a_[0][2]); o.append((a_[0] + (b_[0] - a_[0]) * w, a_[1] + (b_[1] - a_[1]) * w))
                ps = [[o[0], o[j], o[j + 1]] for j in range(1, len(o) - 1)]
            for tr in ps:
                q3 = np.array([p[0] for p in tr]); uv = np.array([p[1] for p in tr]); sx = W / 2 + q3[:, 0] / q3[:, 2] * F; sy = H / 2 - q3[:, 1] / q3[:, 2] * F; x0, x1, y0, y1 = max(0, int(sx.min())), min(W - 1, int(sx.max()) + 1), max(0, int(sy.min())), min(H - 1, int(sy.max()) + 1)
                if x0 > x1 or y0 > y1: continue
                de = (sy[1] - sy[2]) * (sx[0] - sx[2]) + (sx[2] - sx[1]) * (sy[0] - sy[2])
                if abs(de) < 1e-9: continue
                xx, yy = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5); a_ = ((sy[1] - sy[2]) * (xx - sx[2]) + (sx[2] - sx[1]) * (yy - sy[2])) / de; b_ = ((sy[2] - sy[0]) * (xx - sx[2]) + (sx[0] - sx[2]) * (yy - sy[2])) / de; c_ = 1 - a_ - b_; ok = (a_ >= 0) & (b_ >= 0) & (c_ >= 0)
                if not ok.any(): continue
                iz = a_ / q3[0, 2] + b_ / q3[1, 2] + c_ / q3[2, 2]; z_ = 1 / iz; ok &= z_ < Z[y0:y1 + 1, x0:x1 + 1]
                if not ok.any(): continue
                uu = ((a_ * uv[0, 0] / q3[0, 2] + b_ * uv[1, 0] / q3[1, 2] + c_ * uv[2, 0] / q3[2, 2]) * z_ % 1 * tw).astype(int) % tw; vv = ((a_ * uv[0, 1] / q3[0, 2] + b_ * uv[1, 1] / q3[1, 2] + c_ * uv[2, 1] / q3[2, 2]) * z_ % 1 * th).astype(int) % th
                img[y0:y1 + 1, x0:x1 + 1][ok] = (tx[vv, uu] * lz[k])[ok]; Z[y0:y1 + 1, x0:x1 + 1][ok] = z_[ok]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); ImageDraw.Draw(im).text((6, 4), f"{t:.1f}", fill=(255, 255, 0)); return im
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    TS = [float(x) for x in sys.argv[1:]] or [.4, 1.5, 2.6, 4.4, 5.2, 7.0, 9.4, 10.6, 11.5, 12.6, 13.8]
    with ProcessPoolExecutor(3) as ex: F = list(ex.map(foto, TS))
    S = Image.new("RGB", (W * 3, H * ((len(F) + 2) // 3)))
    for i, f in enumerate(F): S.paste(f, (i % 3 * W, i // 3 * H))
    S.save(A + "/previews/_maqueta.jpg", quality=88)
