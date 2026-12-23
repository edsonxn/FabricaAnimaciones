# -*- coding: utf-8 -*-
"""python render_baile.py --cuadros 0 2.5 …   hoja previews/hoja.jpg   |   python render_baile.py salida.mp4 [--fps 60] (dentro de turno.py)"""
import base64, io, json, os, subprocess, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "../../nucleo/atlas3d"))
import render as R, servidor as S
from playwright.sync_api import sync_playwright

def pagina(p):
    s = S.servidor(); return (*R.abrir(p, f"http://127.0.0.1:{s.server_address[1]}/videos/wow_baile_clika/baile.html", 1080, 1920), s)

def jpg(d): return base64.b64decode(d.split(",", 1)[1])

def hoja(ims, ruta, col=6, w=300):
    from PIL import Image, ImageDraw
    h = int(w * 16 / 9); H = Image.new("RGB", (w * col, h * -(-len(ims) // col)))
    for i, (n, b) in enumerate(ims):
        m = Image.open(io.BytesIO(b)).convert("RGB").resize((w, h), Image.LANCZOS); ImageDraw.Draw(m).text((4, 4), n, fill="#0f0"); H.paste(m, (i % col * w, i // col * h))
    H.save(ruta, quality=88)

if __name__ == "__main__":
    a = sys.argv[1:]
    with sync_playwright() as p:
        b, pg, s = pagina(p)
        if a[0] == "--cuadros":
            hoja([(x, jpg(pg.evaluate("t=>cuadro(t)", float(x)))) for x in a[1:]], os.path.join(AQUI, "previews/hoja.jpg"), 4, 540)
        else:
            fps = int(a[a.index("--fps") + 1]) if "--fps" in a else 60; n = round(pg.evaluate("DUR") * fps); t0 = time.time()
            ff = subprocess.Popen([R.FFMPEG, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                                   "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", a[0]], stdin=subprocess.PIPE)
            for i in range(n):
                ff.stdin.write(jpg(pg.evaluate("t=>cuadro(t)", i / fps)))
                if i % 120 == 0: print(f"{i}/{n} ({time.time() - t0:.0f} s)", flush=True)
            ff.stdin.close(); ff.wait(); print("listo", n, "cuadros", f"{time.time() - t0:.0f} s")
        b.close()
