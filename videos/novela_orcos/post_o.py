# -*- coding: utf-8 -*-
"""Efectos y letrero encima de la escena 3. python post_o.py _p → render/escena3_borrador.mp4 · python post_o.py ver t…"""
import math, os, subprocess, sys, numpy as np, cv2
from PIL import Image, ImageDraw
P = sys.argv[1] if len(sys.argv) > 1 else ""; VE = P == "ver"; TV = sys.argv[2:]; P = "_p" if VE else P; sys.argv = sys.argv[:1] + ["-"]
sys.path[:0] = ["../../nucleo", "../../nucleo/atlas3d"]; import toma3 as T; from mg_atlas import fuente, suave; from comica_post import Efectos
W, H = 1920, 1080; C = T.COR; DUR = T.FIN; AM = (255, 209, 0)
SAC = [(T.FRENA, 10, .22), (T.BRINCA, 13, .3), (T.PUM, 26, .34), (T.VOZ["o1"], 8, .22), (T.PASA, 15, .26), (T.BRINCA2, 11, .25), (T.CHOCA, 22, .3), (T.NIVEL, 9, .25)]
EF = Efectos([("golpe", T.PUM, .26, 900, 700, .7), ("impacto", T.PUM, 900, 700), ("barrido", C[1], .2, 900, 0), ("barrido", C[2], .2, 900, 0), ("barrido", C[5], .2, -1200, 0), ("barrido", C[13], .16, -700, 0), ("barrido", C[14], .2, -1100, 0), ("barrido", C[17], .2, 1200, 0), ("lineas", C[7] + .42, C[8], 960, 560, "#ffffff", .45, 420), ("lineas", C[18], T.CHOCA, 900, 560, "#ffffff", .5, 420), ("golpe", T.CHOCA, .2, 900, 600, .5), ("destello", T.NIVEL, .3, "#ffe9a8", .55)])
L = [(T.NIVEL + .06, C[20], "¡Felicitaciones, has alcanzado el nivel 2!", 960, 150, AM, 72)]
def letra(x, tam, c, _c={}):
    k = (x, tam, c)
    if k not in _c: f = fuente("friz", tam); b = max(3, tam // 13); a = f.getbbox(x, stroke_width=b); im = Image.new("RGBA", (a[2] - a[0] + 16, a[3] - a[1] + 16)); d = ImageDraw.Draw(im); d.text((10 - a[0], 11 - a[1]), x, font=f, fill=(0, 0, 0, 150), stroke_width=b, stroke_fill=(0, 0, 0, 150)); d.text((6 - a[0], 6 - a[1]), x, font=f, fill=c + (255,), stroke_width=b, stroke_fill=(0, 0, 0, 255)); _c[k] = im
    return _c[k]
def encima(t):
    im = None
    for a, b, x, px, py, c, tam in L:
        if a - 1e-3 <= t < b - 1e-3: im = im or Image.new("RGBA", (W, H)); e = letra(x, tam, c); k = min(1, (t - a) / .1); z = 1.35 - .35 * suave(k) if t - a < .1 else 1; e = e if z == 1 else e.resize((int(e.width * z), int(e.height * z))); im.alpha_composite(e, (max(0, int(px - e.width / 2)), max(0, int(py - e.height / 2))))
    return im
def sacude(f, t):
    for t0, a, d in SAC:
        k = (t - t0 + 1e-3) / d
        if 0 <= k < 1: k = a * (1 - k) ** 2; n = round((t - t0) * 30); z = 1 + k / 380; return cv2.warpAffine(f, np.float32([[z, 0, k * .5 * math.cos(n * 2.6 + 1) + W / 2 * (1 - z)], [0, z, k * math.cos(n * 3.14) + H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return f
def cuadro(f, t):
    f = sacude(EF(f, t), t); im = encima(t)
    if im is not None: a = np.asarray(im); k = a[..., 3:].astype(np.uint16); f = ((a[..., :3] * k + f * (255 - k)) // 255).astype(np.uint8)
    return f
def main():
    sal = "render/escena3_borrador.mp4" if P else "render/escena3.mp4"; enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", "audio/mezcla3.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22" if P else "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", sal], stdin=subprocess.PIPE); i = 0
    for x, (a, b) in T.TOM.items():
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"render/{x}{P}.mp4", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); n1 = round(C[b] * 30)
        while i < n1:
            u = dec.stdout.read(W * H * 3)
            if len(u) == W * H * 3: f = np.frombuffer(u, np.uint8).reshape(H, W, 3)
            elif i < n1 - 2: raise SystemExit(f"toma {x}: faltan {n1 - i} cuadros")
            enc.stdin.write(cuadro(f, i / 30).tobytes()); i += 1
        dec.kill()
    enc.stdin.close(); enc.wait(); print(sal, i, "cuadros")
if __name__ == "__main__":
    if VE: o = [cv2.resize(cuadro(np.full((H, W, 3), 90, np.uint8), float(t)), (480, 270)) for t in TV]; o += [o[0] * 0] * (-len(o) % 4); Image.fromarray(np.vstack([np.hstack(o[i:i + 4]) for i in range(0, len(o), 4)])).save("previews/ver.jpg")
    else: main()
