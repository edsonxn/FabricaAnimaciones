# -*- coding: utf-8 -*-
"""Tramos de mapa ORIGINAL en movimiento (31-dic) para el N.º 4: cámara acostada que baja al punto, marca que late y huellas. Se suman a bodega/ como extra.
python _mapas.py [cuadros]   (cuadros = solo previews/mapas_check.jpg)"""
import json, os, subprocess, sys
import cv2
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0, os.path.join(D, "..", "..", "nucleo")); sys.path.insert(0, D)
import efectos as E
Z = {n: cv2.imread(f"../_kit_atlas3d/mapas/zonas4k/{n}.jpg") for n in ("garganta", "devastadas")}
W, H = 1920, 1080
ease = lambda u: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, u)))
def cuadro(zona, t, dur, c0, c1, z0, z1, giro, marcas, ruta=()):
    M = Z[zona]; h, w = M.shape[:2]; u = ease(t / dur * .92 + .02); cx, cy = [(a + (b - a) * u) / 100 for a, b in zip(c0, c1)]; z = z0 * (z1 / z0) ** u; g = np.deg2rad(giro[0] + (giro[1] - giro[0]) * u)
    f = 1500.0; inc = np.deg2rad(40); d = 1500.0 / z                                     # cámara inclinada 40°, mira a (cx,cy)
    R = np.array([[np.cos(g), -np.sin(g), 0], [np.sin(g), np.cos(g), 0], [0, 0, 1]]); X = np.array([[1, 0, 0], [0, np.cos(inc), -np.sin(inc)], [0, np.sin(inc), np.cos(inc)]])
    esc = 1920.0 / w; A = np.array([[esc, 0, -cx * w * esc], [0, esc, -cy * h * esc], [0, 0, 0]]) ; A2 = np.array([[0, 0, 0], [0, 0, 0], [0, 0, 1.0]])
    P = X @ R @ A + np.array([[0, 0, 0], [0, 0, 0], [0, 0, d]])
    K = np.array([[f, 0, W / 2], [0, f, H / 2 + 40], [0, 0, 1]]); Q = K @ P
    im = cv2.warpPerspective(M, Q, (W, H), flags=cv2.INTER_AREA if z < 1.6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(26, 34, 44)).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); b = np.clip(np.abs(yy - H * .53) / H - .27, 0, .3) / .3
    im = im * (1 - b[..., None]) + cv2.GaussianBlur(im, (0, 0), 9) * b[..., None]          # desenfoque de maqueta
    im *= (1.06 - .55 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 1.6)[..., None]
    def p(x, y): q = Q @ np.array([x / 100 * w, y / 100 * h, 1]); return q[0] / q[2], q[1] / q[2]
    im = np.clip(im, 0, 255).astype(np.uint8)
    if ruta:
        n = 26
        for i in range(n):
            s = i / (n - 1)
            if s > (t - .5) / (dur * .7): break
            k = s * (len(ruta) - 1); j = min(len(ruta) - 2, int(k)); a, b2 = ruta[j], ruta[j + 1]; q = p(a[0] + (b2[0] - a[0]) * (k - j), a[1] + (b2[1] - a[1]) * (k - j))
            cv2.circle(im, (int(q[0]), int(q[1])), 11, (20, 24, 30), -1, cv2.LINE_AA); cv2.circle(im, (int(q[0]), int(q[1])), 7, (70, 200, 255), -1, cv2.LINE_AA)
    for (x, y, en) in marcas:
        if t < en: continue
        q = p(x, y); a = t - en; cae = max(0, 1 - a / .35) ** 2 * 260; Xp, Yp = int(q[0]), int(q[1])
        for r0 in (0, .5):
            r = (a * .8 + r0) % 1; cap = im.copy(); cv2.ellipse(cap, (Xp, Yp), (int(20 + 110 * r), int(14 + 78 * r)), 0, 0, 360, (60, 190, 255), 7, cv2.LINE_AA); im = cv2.addWeighted(cap, (1 - r) * .9, im, 1 - (1 - r) * .9, 0)
        Y = int(Yp - cae); cv2.ellipse(im, (Xp, Yp), (22, 10), 0, 0, 360, (12, 14, 18), -1, cv2.LINE_AA)
        pts = np.array([[Xp - 30, Y - 74], [Xp + 30, Y - 74], [Xp, Y]]); cv2.fillPoly(im, [pts + [0, 0]], (24, 26, 30), cv2.LINE_AA); cv2.circle(im, (Xp, Y - 88), 41, (24, 26, 30), -1, cv2.LINE_AA)
        cv2.fillPoly(im, [np.array([[Xp - 22, Y - 72], [Xp + 22, Y - 72], [Xp, Y - 12]])], (40, 60, 225), cv2.LINE_AA); cv2.circle(im, (Xp, Y - 88), 34, (40, 60, 225), -1, cv2.LINE_AA); cv2.circle(im, (Xp, Y - 88), 14, (235, 245, 250), -1, cv2.LINE_AA)
    return im
a42 = E.F0["p4_2"] - .08; corte = round(E.T("te manda", k="p4_2") - a42, 2); fin42 = 12.8; d44 = 7.7
L = [("p4_2", 1, corte, dict(zona="garganta", c0=(52, 50), c1=(17, 38), z0=1.05, z1=2.6, giro=(6, -4), marcas=[(14.5, 36.3, 2.2)])),
     ("p4_2", 2, round(fin42 - corte + .3, 2), dict(zona="devastadas", c0=(50, 55), c1=(50.7, 22), z0=1.0, z1=2.3, giro=(-6, 3), marcas=[(50.7, 14.3, .8)])),
     ("p4_4", 1, d44 + .3, dict(zona="garganta", c0=(24, 44), c1=(15, 37), z0=2.0, z1=3.1, giro=(10, -8), marcas=[(14.5, 36.3, .1)])),
     ("p4_1", 1, 5.4, dict(zona="garganta", c0=(62, 60), c1=(44, 48), z0=1.5, z1=1.15, giro=(-8, 2), marcas=[])),
     ("p4_5", 1, 11.8, dict(zona="devastadas", c0=(40, 34), c1=(47, 34), z0=2.4, z1=1.7, giro=(8, -5), marcas=[(39.3, 32.0, .3), (47.1, 35.1, 5.5)], ruta=[(39.3, 32.0), (43, 31), (47.1, 35.1)]))]
if __name__ == "__main__":
    if "cuadros" in sys.argv:
        F = [cv2.resize(cuadro(t=t * d, dur=d, **k), (640, 360), interpolation=cv2.INTER_AREA) for _, _, d, k in L for t in (.05, .5, .97)]
        cv2.imwrite("previews/mapas_check.jpg", np.vstack([np.hstack(F[i:i + 3]) for i in range(0, len(F), 3)])); sys.exit()
    d = json.load(open("bodega/indice.json", encoding="utf-8")); N = {f"{f}_x{n}.mp4" for f, n, _, _ in L}; C = [c for c in d["clips"] if c["archivo"] not in N]
    for f, n, dur, k in L:
        o = f"{f}_x{n}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p", "bodega/" + o], stdin=subprocess.PIPE)
        for i in range(int(dur * 30)): p.stdin.write(cuadro(t=i / 30, dur=dur, **k).tobytes())
        p.stdin.close(); p.wait(); C.append(dict(archivo=o, frase=f, n=n, video=f"mapa_{f}_{n}", canal="", titulo="mapa original del juego", ini=0.0, fin=dur, dur=dur, se_ve="mapa original con marca", extra=True, _firma=f"mapa|{dur}|{json.dumps(k)}")); print("ok", o, dur, flush=True)
    d["clips"] = C; json.dump(d, open("bodega/indice.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
