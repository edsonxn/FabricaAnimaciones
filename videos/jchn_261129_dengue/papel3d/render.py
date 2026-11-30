# -*- coding: utf-8 -*-
"""Render del mundo de papel (papel.html + three.js) a MP4 vertical o a cuadros sueltos (29-nov-2026).
Reusa el servidor y el navegador de nucleo/tactica3d/render3d.py (Edge sin ventana con GPU).

uso:
  python papel3d/render.py --cuadros 0.5 2 9 ...        → previews/papel/c_<t>.jpg
  python papel3d/render.py [--de 0 --a 67.33] [--fps 30] → papel3d/papel.mp4
  python papel3d/render.py --url                          → dirección para verlo en vivo
"""
import base64
import os
import subprocess
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(V, "..", "..", "nucleo", "tactica3d"))
import render3d  # noqa: E402

W, H, FIN = 1080, 1920, 67.33


def url(puerto, extra=""):
    return f"http://127.0.0.1:{puerto}/videos/jchn_261129_dengue/papel3d/papel.html?w={W}&h={H}{extra}"


def main():
    from playwright.sync_api import sync_playwright
    a = sys.argv[1:]
    op = lambda k, d: (float(a[a.index(k) + 1]) if k in a else d)
    s = render3d.servidor()
    p_ = s.server_address[1]
    if "--url" in a:
        print(url(p_, "&vivo=1")); input("Enter para cerrar."); return
    with sync_playwright() as p:
        b, pg = render3d.abrir(p, url(p_), W, H)
        if "--cuadros" in a:
            dest = os.path.join(V, "previews", "papel"); os.makedirs(dest, exist_ok=True)
            for t in map(float, a[a.index("--cuadros") + 1:]):
                d = pg.evaluate("t => window.cuadro(t)", t)
                ruta = os.path.join(dest, f"c_{t:05.2f}.jpg")
                open(ruta, "wb").write(base64.b64decode(d.split(",", 1)[1]))
                print(ruta)
        else:
            fps = int(op("--fps", 30)); de, hasta = op("--de", 0), op("--a", FIN)
            destino = os.path.join(AQUI, "papel.mp4" if de == 0 and hasta == FIN else f"papel_{de:g}_{hasta:g}.mp4")
            n = int(round((hasta - de) * fps))
            ff = subprocess.Popen([render3d.FFMPEG, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                                   "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                                   "-movflags", "+faststart", destino], stdin=subprocess.PIPE)
            t0 = time.time()
            for i in range(n):
                d = pg.evaluate("t => window.cuadro(t)", de + i / fps)
                ff.stdin.write(base64.b64decode(d.split(",", 1)[1]))
                if i % 150 == 0:
                    print(f"  {i}/{n} cuadros ({time.time() - t0:.0f} s)", flush=True)
            ff.stdin.close(); ff.wait()
            print(f"{destino}: {n} cuadros en {time.time() - t0:.0f} s")
        b.close()
    s.shutdown()


if __name__ == "__main__":
    main()
