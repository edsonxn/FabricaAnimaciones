# -*- coding: utf-8 -*-
"""Render de las muestras por código (escena.html?e=<escena> + three.js) a MP4 o a cuadros sueltos (30-nov-2026).
Reusa servidor y navegador de nucleo/tactica3d/render3d.py (Edge sin ventana con GPU).

uso:
  python codigo/render.py a_toon --cuadros 0.5 2 9          → previews/codigo/a_toon_<t>.jpg (+ hoja)
  python codigo/render.py a_toon [--fps 30] [--de 0 --a 5]  → salida/c_a_toon_mudo.mp4
  python codigo/render.py a_toon --url                      → dirección para verlo en vivo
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

W, H = 1920, 1080


def url(puerto, e, extra=""):
    return f"http://127.0.0.1:{puerto}/videos/prueba_aves_conscientes/codigo/escena.html?e={e}&w={W}&h={H}{extra}"


def main():
    from playwright.sync_api import sync_playwright
    e = sys.argv[1]
    a = sys.argv[2:]
    op = lambda k, d: (float(a[a.index(k) + 1]) if k in a else d)
    s = render3d.servidor()
    p_ = s.server_address[1]
    if "--url" in a:
        print(url(p_, e, "&vivo=1")); input("Enter para cerrar."); return
    with sync_playwright() as p:
        b, pg = render3d.abrir(p, url(p_, e), W, H)
        dur = pg.evaluate("window.DUR")
        if "--cuadros" in a:
            dest = os.path.join(V, "previews", "codigo"); os.makedirs(dest, exist_ok=True)
            rutas = []
            for t in map(float, a[a.index("--cuadros") + 1:]):
                d = pg.evaluate("t => window.cuadro(t)", t)
                ruta = os.path.join(dest, f"{e}_{t:05.2f}.jpg")
                open(ruta, "wb").write(base64.b64decode(d.split(",", 1)[1]))
                rutas.append(ruta)
            hoja = os.path.join(dest, f"{e}_hoja.jpg")
            n = len(rutas); cols = 3 if n > 4 else 2
            filas = (n + cols - 1) // cols
            subprocess.run([render3d.FFMPEG, "-v", "error", "-y", *sum([["-i", r] for r in rutas], []), "-filter_complex",
                            "".join(f"[{i}:v]scale=640:360,drawtext=fontfile='C\:/Windows/Fonts/consola.ttf':text='{os.path.basename(r)[len(e)+1:-4]}':x=8:y=8:"
                                    f"fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6[v{i}];" for i, r in enumerate(rutas))
                            + "".join(f"[v{i}]" for i in range(n)) + (f"[n0];color=black:s=640x360:d=1[n1];[n0]" if False else "")
                            + f"xstack=inputs={n}:layout=" + "|".join(f"{(i % cols) * 640}_{(i // cols) * 360}" for i in range(n))
                            + ":fill=black", "-frames:v", "1", hoja] if n > 1 else ["true"], check=False)
            print(hoja, f"(DUR {dur:.2f} s)")
        else:
            fps = int(op("--fps", 30)); de, hasta = op("--de", 0), op("--a", dur)
            os.makedirs(os.path.join(V, "salida"), exist_ok=True)
            destino = os.path.join(V, "salida", f"c_{e}_mudo.mp4" if de == 0 and hasta == dur else f"c_{e}_{de:g}_{hasta:g}_mudo.mp4")
            n = int(round((hasta - de) * fps))
            ff = subprocess.Popen([render3d.FFMPEG, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                                   "-i", "-", "-c:v", "h264_nvenc", "-preset", "p6", "-cq", "17", "-pix_fmt", "yuv420p",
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


if __name__ == "__main__":
    main()
