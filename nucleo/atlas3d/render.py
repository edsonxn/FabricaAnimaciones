# -*- coding: utf-8 -*-
"""Renderiza una toma del ATLAS 3D (atlas.html + atlas.js, three.js en Edge sin ventana con GPU) — 2-dic-2026.

uso:
  python nucleo/atlas3d/render.py <toma.json> <salida.mp4> [--fps 30]        video + <salida>.anclas.json (posición en pantalla
                                                                              de cada ancla por cuadro, para las etiquetas 2D)
  python nucleo/atlas3d/render.py <toma.json> <carpeta> --cuadros 0 2.5 6      JPEG sueltos para revisar
  python nucleo/atlas3d/render.py <toma.json> <salida.mp4> --png               capa con alfa (<base>_color.mp4 + <base>_alfa.mp4)
  python nucleo/atlas3d/render.py <toma.json> --url                            dirección para verla en vivo
"""
import base64
import io
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import servidor as S  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"


def url_de(toma, puerto, extra=""):
    rel = os.path.relpath(os.path.abspath(toma), S.RAIZ).replace("\\", "/")
    return f"http://127.0.0.1:{puerto}/nucleo/atlas3d/atlas.html?escena=/{rel}{extra}"


def abrir(p, url, w, h):
    b = p.chromium.launch(channel="msedge", args=["--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist",
                                                   "--disable-gpu-vsync", "--disable-frame-rate-limit"])
    pg = b.new_page(viewport={"width": w, "height": h})
    pg.on("console", lambda m: (m.type in ("error", "warning") or m.text.startswith("[mundo]")) and print("[navegador]", m.type, m.text[:300]))
    pg.on("pageerror", lambda e: print("[navegador] error:", e))
    pg.goto(url)
    pg.wait_for_function("window.LISTO === true || window.ERROR", timeout=300000)
    err = pg.evaluate("window.ERROR || null")
    if err:
        raise SystemExit("la toma 3D falló: " + err)
    return b, pg


def main():
    from playwright.sync_api import sync_playwright
    a = sys.argv[1:]
    toma = a.pop(0)
    fps = 30
    if "--fps" in a:
        i = a.index("--fps"); fps = int(a[i + 1]); del a[i:i + 2]
    png = "--png" in a
    if png:
        a.remove("--png")
    E = json.load(open(toma, encoding="utf-8"))
    w, h = E.get("ancho", 1920), E.get("alto", 1080)
    s = S.servidor()
    puerto = s.server_address[1]
    if a and a[0] == "--url":
        print(url_de(toma, puerto, "&vivo=1"))
        input("Servidor activo; Enter para cerrar.")
        return
    destino = a.pop(0)
    with sync_playwright() as p:
        if a and a[0] == "--cuadros":
            b, pg = abrir(p, url_de(toma, puerto, "&png=1" if png else ""), w, h)
            os.makedirs(destino, exist_ok=True)
            anc = {}
            for t in map(float, a[1:]):
                d = pg.evaluate("t => window.cuadro(t)", t)
                ruta = os.path.join(destino, f"a3d_{os.path.splitext(os.path.basename(toma))[0]}_{t:05.2f}.{'png' if png else 'jpg'}")
                open(ruta, "wb").write(base64.b64decode(d.split(",", 1)[1]))
                anc[f"{t:05.2f}"] = pg.evaluate("window.anclas()")      # para pintar la capa 2D sobre la hoja de revisión
                caja = pg.evaluate("window._sombraCaja || null")      # caja de sombra (ancho, alto, profundidad, dist) para revisar
                print(ruta, f"sombra={[round(x, 1) for x in caja]}" if caja else "")
            json.dump(anc, open(os.path.join(destino, "cuadros.anclas.json"), "w"))
            b.close(); s.shutdown(); return
        de, hasta = E.get("de", 0), E["a"]
        n = int(round((hasta - de) * fps))
        anclas = []
        t0 = time.time()
        if png:
            import numpy as np
            from PIL import Image
            b, pg = abrir(p, url_de(toma, puerto, "&png=1"), w, h)
            base = destino[:-4] if destino.endswith(".mp4") else destino

            def ff(ruta, fmt):
                return subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", fmt, "-s", f"{w}x{h}",
                                         "-framerate", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
                                         "-pix_fmt", "yuv420p", ruta], stdin=subprocess.PIPE)
            fc, fa = ff(base + "_color.mp4", "rgb24"), ff(base + "_alfa.mp4", "gray")
            for i in range(n):
                d = pg.evaluate("t => window.cuadro(t)", de + i / fps)
                anclas.append(pg.evaluate("window.anclas()"))
                im = np.asarray(Image.open(io.BytesIO(base64.b64decode(d.split(",", 1)[1]))).convert("RGBA"))
                fc.stdin.write(im[..., :3].tobytes()); fa.stdin.write(im[..., 3].tobytes())
            for x in (fc, fa):
                x.stdin.close(); x.wait()
            json.dump(dict(fps=fps, de=de, anclas=anclas), open(base + ".anclas.json", "w"))
        else:
            b, pg = abrir(p, url_de(toma, puerto), w, h)
            ff = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                                   "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
                                   "-movflags", "+faststart", destino], stdin=subprocess.PIPE)
            for i in range(n):
                d = pg.evaluate("t => window.cuadro(t)", de + i / fps)
                anclas.append(pg.evaluate("window.anclas()"))
                ff.stdin.write(base64.b64decode(d.split(",", 1)[1]))
                if i % 150 == 0:
                    print(f"  {i}/{n} cuadros ({time.time() - t0:.0f} s)", flush=True)
            ff.stdin.close(); ff.wait()
            json.dump(dict(fps=fps, de=de, anclas=anclas), open(destino[:-4] + ".anclas.json", "w"))
        print(f"{destino}: {n} cuadros en {time.time() - t0:.0f} s")
        b.close()
    s.shutdown()


if __name__ == "__main__":
    main()
