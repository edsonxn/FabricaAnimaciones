# -*- coding: utf-8 -*-
"""Efectos y letreros encima de una escena. python post_g.py <N> _p → render/escena<N>_borrador.mp4 · python post_g.py <N> ver t…  Lo propio de cada escena vive en pinta<N>.py: SAC, EF (lista para Efectos), L (letreros) y, si hace falta, extra(im, t) → im"""
import importlib, math, os, subprocess, sys, numpy as np, cv2
from PIL import Image, ImageDraw
N = sys.argv[1]; P = sys.argv[2] if len(sys.argv) > 2 else ""; VE = P == "ver"; TV = sys.argv[3:]; P = "_p" if VE else P; sys.argv = sys.argv[:1] + ["-"]
sys.path[:0] = ["../../nucleo", "../../nucleo/atlas3d"]; from letras import *; from comica_post import Efectos; X = importlib.import_module(f"pinta{N}"); S = X.S; C = S.C; EF = Efectos(X.EF)
def encima(t):
    im = None
    for a, b, x, px, py, c, tam in X.L:
        if a - 1e-3 <= t < b - 1e-3: im = im or Image.new("RGBA", (W, H)); e = letra(x, tam, c); k = min(1, (t - a) / .1); z = 1.35 - .35 * suave(k) if t - a < .1 else 1; e = e if z == 1 else e.resize((int(e.width * z), int(e.height * z))); im.alpha_composite(e, (max(0, int(px - e.width / 2)), max(0, int(py - e.height / 2))))
    return X.extra(im, t) if hasattr(X, "extra") else im
def sacude(f, t):
    for t0, a, d in X.SAC:
        k = (t - t0 + 1e-3) / d
        if 0 <= k < 1: k = a * (1 - k) ** 2; n = round((t - t0) * 30); z = 1 + k / 380; return cv2.warpAffine(f, np.float32([[z, 0, k * .5 * math.cos(n * 2.6 + 1) + W / 2 * (1 - z)], [0, z, k * math.cos(n * 3.14) + H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return f
def cuadro(f, t):
    f = sacude(EF(X.tono(f, t) if hasattr(X, "tono") else f, t), t); im = encima(t)
    if im is not None: a = np.asarray(im); k = a[..., 3:].astype(np.uint16); f = ((a[..., :3] * k + f * (255 - k)) // 255).astype(np.uint8)
    return f
def main():
    sal = f"render/escena{N}{'_borrador' if P else ''}.mp4"; cr = "22" if P else "15"; enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", f"audio/mezcla{N}.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", cr, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", sal], stdin=subprocess.PIPE); i = 0
    for x, (a, b) in S.TOM.items():
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"render/e{N}{x}{P}.mp4", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); n1 = round(C[b] * 30)
        while i < n1:
            u = dec.stdout.read(W * H * 3)
            if len(u) == W * H * 3: f = np.frombuffer(u, np.uint8).reshape(H, W, 3)
            elif i < n1 - 2: raise SystemExit(f"toma {x}: faltan {n1 - i} cuadros")
            enc.stdin.write(cuadro(f, i / 30).tobytes()); i += 1
        dec.kill()
    enc.stdin.close(); enc.wait(); print(sal, i, "cuadros")
if __name__ == "__main__":
    if VE: o = [cv2.resize(cuadro(np.full((H, W, 3), 90, np.uint8), float(t)), (640, 360)) for t in TV]; o += [o[0] * 0] * (-len(o) % 3); Image.fromarray(np.vstack([np.hstack(o[i:i + 3]) for i in range(0, len(o), 3)])).save(f"previews/ver{N}.jpg")
    else: main()
