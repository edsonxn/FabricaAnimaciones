# -*- coding: utf-8 -*-
"""Captura una pieza 2D del curso (videos/curso_<x>/escena.js, Canvas 2D) con Edge sin ventana. 27-dic-2026, Ajolote.

  python nucleo/curso2d/pinta.py <video> --hoja 1.2 3 5.5 [--cols 3] [--ancho 640] [--sale nombre]   cuadros sueltos → previews/<nombre>.jpg
  python nucleo/curso2d/pinta.py <video> --cuadro 3.2 [--sale nombre]                               un cuadro 1920x1080 en PNG
  python nucleo/curso2d/pinta.py <video> --video [--n 4] [--tramo a b]                              → salida/<video>_mudo.mp4
  python nucleo/curso2d/pinta.py <video> --master                                                   junta mudo + audio/final.wav → salida/<video>_MASTER.mp4

Todo por CPU (sin GPU). El video completo va dentro de nucleo/atlas3d/turno.py. escena.js define window.PIEZA =
{fps, fuentes: ['Familia:wght@700'], prepara(), pinta(g, t)}; los archivos extra (estilo_x.js) se listan en PIEZA_JS en la 1.ª línea:
// usa: estilo_recortes.js
"""
import argparse, base64, io, json, os, re, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
FF = r"C:\ffmpeg\bin\ffmpeg.exe"
sys.stdout.reconfigure(encoding="utf-8")


def html(v):
    car = os.path.join(RAIZ, "videos", v)
    esc = open(os.path.join(car, "escena.js"), encoding="utf-8").read()
    extra = re.findall(r"^// usa: (.+)$", esc, re.M)
    lz = re.search(r"^// lienzo: (\d+)x(\d+)", esc, re.M); w, h = (int(lz.group(1)), int(lz.group(2))) if lz else (1920, 1080)
    js = [open(os.path.join(AQUI, "lib.js"), encoding="utf-8").read().replace("W = 1920, H = 1080", f"W = {w}, H = {h}")]
    for linea in extra:
        for n in linea.split():
            r = os.path.join(car, n) if os.path.isfile(os.path.join(car, n)) else os.path.join(AQUI, n)
            js.append(open(r, encoding="utf-8").read())
    js.append(esc)
    tl = os.path.join(car, "timeline.json")
    tl = open(tl, encoding="utf-8").read() if os.path.isfile(tl) else "null"
    m = re.search(r"fuentes:\s*\[([^\]]*)\]", esc)
    fams = re.findall(r"'([^']+)'", m.group(1)) if m else []
    link = "".join(f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={f.replace(" ", "+")}&display=block">' for f in fams)
    cuerpo = "\n;\n".join(js).replace("</script", "<\\/script")
    ruta = os.path.join(car, "_escena.html")
    open(ruta, "w", encoding="utf-8").write(
        f'<!doctype html><meta charset="utf-8">{link}<style>body{{margin:0;background:#000}}</style>'
        f'<canvas id="c" width="{w}" height="{h}"></canvas><script>window.TIMELINE={tl};</script><script>{cuerpo}\n'
        'window._listo=(async()=>{const g=document.getElementById("c").getContext("2d");window._g=g;'
        'const hs=[...document.querySelectorAll("link")].map(l=>l.sheet?1:new Promise(r=>{l.onload=r;l.onerror=()=>{throw Error("fuente")}}));await Promise.all(hs);'
        'for(const f of document.fonts){await f.load()}await document.fonts.ready;'
        'if(PIEZA.prepara)await PIEZA.prepara(g);return document.fonts.size})();'
        'window._pinta=async(t,q)=>{const g=window._g;if(PIEZA.antes)await PIEZA.antes(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation="source-over";g.filter="none";'
        'g.clearRect(0,0,W,H);g.save();PIEZA.pinta(g,t);g.restore();return g.canvas.toDataURL(q>0?"image/jpeg":"image/png",q)};</script>')
    return ruta


class Hoja:
    """Una página abierta (cada hilo la suya: playwright sync no se comparte entre hilos)."""
    def __init__(self, ruta, gpu=False):
        from playwright.sync_api import sync_playwright
        self.pw = sync_playwright().start()
        self.nav = self.pw.chromium.launch(channel="msedge", headless=True, args=(["--enable-gpu", "--use-angle=d3d11", "--ignore-gpu-blocklist"] if gpu else ["--disable-gpu"]) + ["--allow-file-access-from-files", "--force-color-profile=srgb", "--js-flags=--expose-gc"])
        self.pag = self.nav.new_page(viewport={"width": 1920, "height": 1080})
        self.err = []
        self.pag.on("pageerror", lambda e: self.err.append(str(e)))
        self.pag.goto("file:///" + ruta.replace("\\", "/"))
        try:
            self.pag.evaluate("window._listo")
        except Exception as e:
            self.cierra(); raise SystemExit("ERROR al preparar: " + "; ".join(self.err or [str(e)])[:1500])
        if self.err:
            self.cierra(); raise SystemExit("ERROR de la página: " + "; ".join(self.err)[:1500])

    def cuadro(self, t, q=.96):
        d = self.pag.evaluate("async([t,q])=>{const d=await window._pinta(t,q);if(window.gc)gc();await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));return d}", [t, q])
        return base64.b64decode(d.split(",", 1)[1])

    def dato(self, js):
        return self.pag.evaluate(js)

    def cierra(self):
        self.nav.close(); self.pw.stop()


def main():
    a = argparse.ArgumentParser()
    a.add_argument("video"); a.add_argument("--hoja", nargs="*", type=float); a.add_argument("--cuadro", type=float)
    a.add_argument("--cada", type=float); a.add_argument("--desde", type=float, default=0); a.add_argument("--hasta", type=float)
    a.add_argument("--cols", type=int, default=3); a.add_argument("--ancho", type=int, default=640); a.add_argument("--sale", default="")
    a.add_argument("--video", dest="hacer", action="store_true"); a.add_argument("--n", type=int, default=4); a.add_argument("--tramo", nargs=2, type=float)
    a.add_argument("--gpu", action="store_true", help="lienzo por GPU: SOLO dentro de turno.py"); a.add_argument("--master", action="store_true")
    o = a.parse_args()
    car = os.path.join(RAIZ, "videos", o.video)
    os.makedirs(os.path.join(car, "previews"), exist_ok=True); os.makedirs(os.path.join(car, "salida"), exist_ok=True)
    if o.master:
        s = os.path.join(car, "salida", o.video)
        subprocess.run([FF, "-v", "error", "-y", "-i", s + "_mudo.mp4", "-i", os.path.join(car, "audio", "final.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                        "-shortest", "-movflags", "+faststart", s + "_MASTER.mp4"], check=True)
        print("MASTER", s + "_MASTER.mp4"); return
    ruta = html(o.video)
    if o.cuadro is not None:
        h = Hoja(ruta, o.gpu); s = os.path.join(car, "previews", (o.sale or f"c_{o.cuadro:07.2f}") + ".png")
        open(s, "wb").write(h.cuadro(o.cuadro, 0)); h.cierra(); print(s); return
    tl = json.load(open(os.path.join(car, "timeline.json"), encoding="utf-8")) if os.path.isfile(os.path.join(car, "timeline.json")) else {"total": 10}
    if o.cada:
        fin = o.hasta or tl["total"]; o.hoja = []; x = o.desde
        while x < fin: o.hoja.append(round(x, 3)); x += o.cada
    if o.hoja:
        from PIL import Image, ImageDraw
        h = Hoja(ruta, o.gpu); q0 = Image.open(io.BytesIO(h.cuadro(o.hoja[0]))); al = o.ancho * q0.height // q0.width; cols = min(o.cols, len(o.hoja)); fil = -(-len(o.hoja) // cols)
        im = Image.new("RGB", (cols * o.ancho, fil * al)); d = ImageDraw.Draw(im); t0 = time.time()
        for i, t in enumerate(o.hoja):
            q = Image.open(io.BytesIO(h.cuadro(t))).convert("RGB").resize((o.ancho, al), Image.LANCZOS); x, y = i % cols * o.ancho, i // cols * al
            im.paste(q, (x, y)); d.rectangle((x, y, x + 46, y + 14), fill=(0, 0, 0)); d.text((x + 3, y + 1), f"{t:.2f}", fill=(255, 255, 0))
        h.cierra(); s = os.path.join(car, "previews", (o.sale or "hoja") + ".jpg"); im.save(s, quality=90)
        print(s, f"{(time.time() - t0) / len(o.hoja):.2f} s/cuadro"); return
    if o.hacer:
        h = Hoja(ruta, o.gpu); fps = h.dato("PIEZA.fps||30"); h.cierra()
        ini, fin = o.tramo or (0, tl["total"]); a0, b0 = round(ini * fps), round(fin * fps); n = max(1, min(o.n, 6)); tot = b0 - a0
        m = max(1, -(-tot // (20 if o.gpu else 240))); lim = [a0 + tot * i // m for i in range(m + 1)]; hechos = [0]; candado = threading.Lock(); t0 = time.time()
        def seg(i):
            s = os.path.join(car, "salida", f"_seg_{lim[i]}_{lim[i + 1]}.mp4"); fin_s, s = s, s[:-4] + "_p.mp4"      # navegador nuevo cada ~240 cuadros: la memoria no crece
            if os.path.isfile(fin_s) and os.path.getmtime(fin_s) > viejo: hechos[0] += lim[i + 1] - lim[i]; return fin_s          # reanuda donde se cortó
            p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15",
                                  "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                                  "-g", str(fps * 2), "-threads", "3", s], stdin=subprocess.PIPE)
            g = Hoja(ruta, o.gpu)
            for k in range(lim[i], lim[i + 1]):
                p.stdin.write(g.cuadro(k / fps))
                with candado:
                    hechos[0] += 1
                    if hechos[0] % 150 == 0: print(f"{hechos[0]}/{tot} cuadros, {time.time() - t0:.0f} s", flush=True)
            p.stdin.close(); g.cierra()
            if p.wait(): raise RuntimeError("ffmpeg falló")
            for k in range(40):      # el antivirus a veces retiene el tramo recién cerrado
                try: os.replace(s, fin_s); return fin_s
                except PermissionError: time.sleep(.5)
            raise RuntimeError("no se pudo guardar " + fin_s)
        viejo = max(os.path.getmtime(x) for x in [os.path.join(car, "timeline.json")] + [x for n_ in re.findall(r"^// usa: (.+)$", open(os.path.join(car, "escena.js"), encoding="utf-8").read(), re.M) for y in n_.split() for x in (os.path.join(AQUI, y), os.path.join(car, y)) if os.path.isfile(x)] + [os.path.join(car, "escena.js"), os.path.join(AQUI, "lib.js")])
        with ThreadPoolExecutor(n) as ex: segs = list(ex.map(seg, range(m)))
        l = os.path.join(car, "salida", "_lista.txt"); open(l, "w").write("".join(f"file '{os.path.basename(s)}'\n" for s in segs))
        sale = os.path.join(car, "salida", f"{o.video}_mudo.mp4" if not o.tramo else (o.sale or "tramo") + ".mp4")
        subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", l, "-c", "copy", sale], check=True)
        for s in segs + [l]: os.remove(s)
        print("LISTO", sale, f"{tot} cuadros en {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
