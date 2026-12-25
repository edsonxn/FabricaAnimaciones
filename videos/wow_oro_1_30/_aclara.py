# -*- coding: utf-8 -*-
"""Aclara los clips nocturnos de medios/ (gamma según su brillo medio, sin quemar la interfaz). Correr DESPUÉS de cortar y de _franjas --arregla.
Idempotente: _aclarados.json guarda la fecha del archivo ya tratado. Uso: python _aclara.py [--mide] [scene-0NN …]; --mide solo lista.
--prueba <salida.jpg> scene-… = antes/después sin tocar nada."""
import glob, json, math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# arreglos por video (rótulo del youtuber fuera de cuadro): se aplican antes de aclarar, solo al clip de ese video
AJUSTE = {"HFyD0XxW9Ls": "crop=1664:936:128:144,scale=1920:1080:flags=lanczos,"}   # letrero «Commerce Authority»
CRONO = "crop=1730:974:95:106,scale=1920:1080:flags=lanczos,"     # cronómetro del reto de otro youtuber, arriba al centro (y 24-100)
AJUSTE.update({"uYayLbqWtZQ": CRONO, "nXWFIqvRRxo": CRONO, "9ww-Nv7qMMs": CRONO})
SIN_AJUSTE = {f"scene-{n}" for n in range(119, 125)}               # ahí la voz habla justo de esa medición por horas: se queda
RELL = json.load(open("_relleno.json", encoding="utf-8"))          # un relleno lleva la imagen de su vecino, no la de su propio url
BUSQ = json.load(open("busquedas.json", encoding="utf-8"))
META, UMBRAL, TOPE = 78, 58, 1.9
J = "_aclarados.json"; H = json.load(open(J)) if os.path.exists(J) else {}


def cuadros(f):
    c = cv2.VideoCapture(f); n = int(c.get(7)); r = []
    for i in (n * .2, n * .5, n * .8):
        c.set(1, int(i)); ok, im = c.read()
        if ok: r.append(cv2.resize(im, (480, 270), interpolation=cv2.INTER_AREA))
    return r


def gamma(f):
    q = cuadros(f)
    if not q: return 0, 1.0
    y = float(np.median([np.median(cv2.cvtColor(im[25:220, 90:400], cv2.COLOR_BGR2GRAY)) for im in q]))      # centro: el mundo, no la interfaz
    return y, 1.0 if y >= UMBRAL else round(min(TOPE, math.log(max(y, 8) / 255) / math.log(META / 255)), 2)


def ajuste(k):
    while k in RELL: k = RELL[k]
    return "" if k in SIN_AJUSTE else AJUSTE.get(BUSQ.get(k, {}).get("url", "")[-11:], "")


def filtro(g):
    if g <= 1: return "null"
    p = lambda x, m=1.0: f"{x}/{x ** (1 / g) * m:.3f}"             # sube medios y deja el negro en negro (la gamma sola lo volvía neblina)
    return f"curves=all='0/0 0.03/{.03 + (g - 1) * .02:.3f} {p(.12, .88)} {p(.3, .96)} {p(.6)} 1/1',eq=saturation={1 + (g - 1) * .4:.2f}"


a = sys.argv[1:]; quien = [x for x in a if x.startswith("scene")] or [os.path.basename(x)[:-4] for x in sorted(glob.glob("medios/scene-*.mp4"))]
quien = [k for k in quien if "--prueba" in a or H.get(k) != int(os.path.getmtime(f"medios/{k}.mp4"))]
with ThreadPoolExecutor(6) as ex: G = dict(zip(quien, ex.map(lambda k: gamma(f"medios/{k}.mp4"), quien)))
for k, (y, g) in G.items():
    if g > 1: print(k, f"brillo {y:.0f}", "gamma", g)
if "--prueba" in a:
    filas = []
    for k, (y, g) in G.items():
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1", "-i", f"medios/{k}.mp4", "-frames:v", "1", "-filter_complex", f"split[a][b];[b]{ajuste(k)}{filtro(g)}[c];[a][c]hstack,scale=1280:360", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
        im = cv2.imdecode(np.frombuffer(r, np.uint8), 1); cv2.putText(im, f"{k} g{g}", (6, 18), 0, .55, (0, 255, 255), 1); filas.append(im)
    cv2.imwrite(a[a.index("--prueba") + 1], np.vstack(filas), [1, 86])
elif "--mide" not in a:
    def hace(k):
        f = f"medios/{k}.mp4"; g = G[k][1]
        if g > 1 or ajuste(k):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "3", "-i", f, "-vf", ajuste(k) + filtro(g), "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-an", f + ".tmp.mp4"], check=True); os.replace(f + ".tmp.mp4", f)
        return k, int(os.path.getmtime(f))
    with ThreadPoolExecutor(3) as ex: H.update(dict(ex.map(hace, G)))
    json.dump(H, open(J, "w"), indent=1)
print(len(G), "mirados ·", sum(g > 1 for _, g in G.values()), "oscuros")
