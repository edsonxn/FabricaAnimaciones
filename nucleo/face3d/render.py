# -*- coding: utf-8 -*-
"""Render del kit Face 3D (docs/estilo_face3d.md). SIEMPRE dentro de turno.py.
  python nucleo/face3d/render.py <v> --cuadros 1 5 9 [--cada 2.5] [--palabra frase:prefijo …] [--m modulo] [--dir carpeta]  → previews/f3d/<t>.jpg + previews/f3d_hoja.jpg
  python nucleo/face3d/render.py <v> --revisa     → mide TODOS los letreros cada 0.2 s: zona segura de Reels y choques (0 = pasa)
  python nucleo/face3d/render.py <v>              → salida/<v>_mudo.mp4 (se niega si --revisa encuentra algo)"""
import base64, io, json, os, subprocess, sys, time
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "tactica3d"))
import render3d  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

v, a = sys.argv[1], sys.argv[2:]
V = os.path.join(RAIZ, "videos", v)
op = lambda n, d=None: a[a.index(n) + 1] if n in a else d
srv = render3d.servidor()
url = f"http://127.0.0.1:{srv.server_address[1]}/nucleo/face3d/escena.html?v={v}&m={op('--m', 'reel')}"
jpg = lambda d: base64.b64decode(d.split(",", 1)[1])


def revisa(pg, dur):
    f = {}
    for i in range(int(dur / .2)):
        for x in pg.evaluate("t => window.revisa(t)", i * .2):
            t, q = x.split(" s · ", 1); f.setdefault(q, []).append(float(t))
    for q, ts in f.items():
        print(f"  ✗ {ts[0]:.1f}-{ts[-1]:.1f} s · {q}")
    print(f"letreros: {len(f)} fallos"); return len(f)


with sync_playwright() as p:
    b, pg = render3d.abrir(p, url, 1080, 1920)
    dur = pg.evaluate("window.DUR")
    if "--revisa" in a:
        n = revisa(pg, dur); json.dump(pg.evaluate("window.SFX"), open(os.path.join(V, "codigo", "sfx.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        b.close(); sys.exit(1 if n else 0)
    if "--cuadros" in a:
        ts = []
        for x in a[a.index("--cuadros") + 1:]:
            if x.startswith("--"): break
            ts.append(float(x))
        if "--cada" in a: ts = [round(.4 + i * float(op("--cada")), 2) for i in range(int((dur - .4) / float(op("--cada"))) + 1)]
        if "--palabra" in a:   # paga_0:arrollado = 7 cuadros alrededor de cada palabra (lo rápido se escapa con --cada)
            F = json.load(open(os.path.join(V, "codigo", "tiempos.json"), encoding="utf-8"))["frases"]; ts = []
            for q in a[a.index("--palabra") + 1:]:
                if q.startswith("--"): break
                fr, pa = q.split(":"); ti = [x[1] for x in F[fr]["palabras"] if x[0].lower().startswith(pa)][-1]
                ts += [round(ti + d, 2) for d in (-.6, -.1, .2, .45, .75, 1.1, 1.6)]
        D = op("--dir", os.path.join(V, "previews", "f3d")); os.makedirs(D, exist_ok=True); c = min(7, len(ts))
        h = Image.new("RGB", (c * 290, -(-len(ts) // c) * 514), "#000"); t0 = time.time()
        for i, t in enumerate(ts):
            d, fa = pg.evaluate("t => window.cuadro(t)", t); im = Image.open(io.BytesIO(jpg(d))); im.save(os.path.join(D, f"{t:06.2f}.jpg"), quality=93)
            h.paste(im.resize((286, 508), Image.LANCZOS), (i % c * 290, i // c * 514)); ImageDraw.Draw(h).text((i % c * 290 + 8, i // c * 514 + 6), f"{t:.1f}", fill="#ff0")
            for x in fa: print("  ✗", x)
        h.save(D.rstrip("/\\") + "_hoja.jpg", quality=88); print(f"dur {dur:.1f} s · {len(ts)} cuadros en {time.time() - t0:.1f} s")
    else:
        if revisa(pg, dur) and "--aun-asi" not in a:
            raise SystemExit("letreros con fallos: corrige antes de renderizar")
        out = op("--out") or os.path.join(V, "salida", f"{os.path.basename(v)}" + (f"_{op('--m')}" if op("--m") else "") + "_mudo.mp4"); os.makedirs(os.path.dirname(out), exist_ok=True); n = int(round(dur * 30)); t0 = time.time()
        ff = subprocess.Popen([render3d.FFMPEG, "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-c:v", "h264_nvenc", "-preset", "p6", "-cq", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for i in range(n):
            for k in range(4):                       # GPU compartida: si el navegador se cae, se reabre en el mismo cuadro
                try: d = pg.evaluate("t => window.cuadro(t)", i / 30)[0]; break
                except Exception as e: print("reabro", i, str(e)[:90], flush=True); time.sleep(5); b, pg = render3d.abrir(p, url, 1080, 1920)
            else: raise SystemExit("el navegador no aguanta")
            ff.stdin.write(jpg(d))
            if i % 300 == 0: print(f"{i}/{n} · {time.time() - t0:.0f} s", flush=True)
        ff.stdin.close(); ff.wait(); print("listo", out, f"{time.time() - t0:.0f} s")
    b.close()
