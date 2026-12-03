# -*- coding: utf-8 -*-
"""Render de las pruebas de estilo de los topes (escena.html?s=<1|2|3> + three.js) a MP4 vertical o a cuadros sueltos.
Reusa servidor y navegador de nucleo/tactica3d/render3d.py (Edge sin ventana con GPU).

uso:
  python codigo/render.py reel --cuadros 2 5 9            → previews/reel_<t>.jpg + hoja (reel completo, m=reel)
  python codigo/render.py reel                            → salida/jch_topes_54_mudo.mp4
  python codigo/render.py prueba --cuadros 1 3        → previews/prueba_<t>.jpg + hoja (módulo codigo/prueba.js)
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

W, H = 1080, 1920
NOMBRES = {"1": "arcilla_oleo_suave", "2": "arcilla_nitida_fondo_oleo", "3": "arcilla_gouache"}


def main():
    from playwright.sync_api import sync_playwright
    s = sys.argv[1]
    a = sys.argv[2:]
    srv = render3d.servidor()
    reel = s == "reel"
    pre = s
    url = f"http://127.0.0.1:{srv.server_address[1]}/videos/jch_topes_54/codigo/escena.html?m={s}&s=1&w={W}&h={H}"
    with sync_playwright() as p:
        b, pg = render3d.abrir(p, url, W, H)
        dur = pg.evaluate("window.DUR")
        if "--cuadros" in a:
            dest = os.path.join(V, "previews"); os.makedirs(dest, exist_ok=True)
            rutas = []
            for t in map(float, a[a.index("--cuadros") + 1:]):
                d = pg.evaluate("t => window.cuadro(t)", t)
                ruta = os.path.join(dest, f"{pre}_{t:05.2f}.jpg")
                open(ruta, "wb").write(base64.b64decode(d.split(",", 1)[1]))
                rutas.append(ruta)
            hoja = os.path.join(dest, f"{pre}_hoja.jpg")
            n = len(rutas)
            subprocess.run([render3d.FFMPEG, "-v", "error", "-y", *sum([["-i", r] for r in rutas], []), "-filter_complex",
                            "".join(f"[{i}:v]scale=270:480[v{i}];" for i in range(n)) + "".join(f"[v{i}]" for i in range(n))
                            + (f"hstack=inputs={n}" if n > 1 else "null"), "-frames:v", "1", hoja], check=False)
            print(hoja)
        else:
            fps = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in a else 30
            os.makedirs(os.path.join(V, "salida"), exist_ok=True)
            destino = os.path.join(V, "salida", "jch_topes_54_mudo.mp4" if reel else f"{s}_mudo.mp4")
            n = int(round(dur * fps))
            ff = subprocess.Popen([render3d.FFMPEG, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                                   "-i", "-", "-c:v", "h264_nvenc", "-preset", "p6", "-cq", "18", "-pix_fmt", "yuv420p",
                                   "-movflags", "+faststart", destino], stdin=subprocess.PIPE)
            t0 = time.time()
            for i in range(n):
                for intento in range(4):          # si el navegador se cae (GPU compartida), se reabre y sigue en el mismo cuadro
                    try:
                        d = pg.evaluate("t => window.cuadro(t)", i / fps)
                        break
                    except Exception as e:
                        print(f"  cuadro {i}: {str(e)[:90]} → reabro el navegador", flush=True)
                        try:
                            b.close()
                        except Exception:
                            pass
                        time.sleep(5)
                        b, pg = render3d.abrir(p, url, W, H)
                else:
                    raise SystemExit(f"cuadro {i}: el navegador se cayó 4 veces")
                ff.stdin.write(base64.b64decode(d.split(",", 1)[1]))
                if i % 60 == 0:
                    print(f"  {i}/{n} cuadros ({time.time() - t0:.0f} s)", flush=True)
            ff.stdin.close(); ff.wait()
            print(f"{destino}: {n} cuadros en {time.time() - t0:.0f} s")
        b.close()


if __name__ == "__main__":
    main()
