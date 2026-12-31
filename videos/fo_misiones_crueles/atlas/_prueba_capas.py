"""prueba barata (procesador, sin tarjeta) de las capas nuevas de capas_cr.js → previews/_camara/_capas.png"""
import http.server, threading, functools, sys, os
from playwright.sync_api import sync_playwright
R = os.path.abspath("../../.."); H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=R); H.func.log_message = lambda *a: None
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=s.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); g = b.new_page(viewport=dict(width=1280, height=720))
    g.on("console", lambda m: print(m.type, m.text[:600])); g.on("pageerror", lambda e: print("ERROR", e))
    for k in ("", "?sin"):
        g.goto(f"http://127.0.0.1:{s.server_port}/videos/fo_misiones_crueles/atlas/_prueba_capas.html{k}"); g.wait_for_function("window.LISTO", timeout=120000); g.screenshot(path=f"../previews/_camara/_capas{k.strip('?')}.png")
    b.close()
