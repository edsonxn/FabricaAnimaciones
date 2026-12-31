"""_prueba_t1.py t…: los tramos planos de T1 con sus capas propias, por procesador (sin tarjeta) → previews/_camara/_t1.jpg"""
import http.server, threading, functools, sys, os, io
from playwright.sync_api import sync_playwright
from PIL import Image
R = os.path.abspath("../../.."); H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=R); H.func.log_message = lambda *a: None
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=s.serve_forever, daemon=True).start(); F = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); g = b.new_page(viewport=dict(width=960, height=540)); g.on("console", lambda m: m.type == "error" and print(m.text[:400])); g.on("pageerror", lambda e: print("ERROR", e))
    for t in sys.argv[1:]: g.goto(f"http://127.0.0.1:{s.server_port}/videos/fo_misiones_crueles/atlas/_prueba_t1.html?t={t}"); g.wait_for_function("window.LISTO", timeout=150000); F.append(Image.open(io.BytesIO(g.screenshot())).convert("RGB"))
    b.close()
W = Image.new("RGB", (1920, 540 * ((len(F) + 1) // 2)))
for i, f in enumerate(F): W.paste(f, (i % 2 * 960, i // 2 * 540))
W.save("../previews/_camara/_t1.jpg")
