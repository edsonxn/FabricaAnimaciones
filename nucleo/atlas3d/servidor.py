# -*- coding: utf-8 -*-
"""Servidor local del kit ATLAS 3D (2-dic-2026): sirve la raíz del proyecto y hace de puente con caché en disco a
wow.zamimg.com (/zam/... → https://wow.zamimg.com/...), porque el visor de modelos de Wowhead pide JSON y texturas
con XHR y zamimg no manda cabeceras CORS. Así los modelos 3D del juego (Classic y retail) cargan en Edge sin ventana.

Caché: E:/FabricaAnimaciones/cache_zam (o FAB_CACHE_ZAM). Solo lectura de recursos públicos; no manda datos del usuario.
"""
import functools
import http.server
import os
import threading
import urllib.request

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CACHE = os.environ.get("FAB_CACHE_ZAM", r"E:\FabricaAnimaciones\cache_zam")
_TIPOS = {".json": "application/json", ".js": "application/javascript", ".webp": "image/webp", ".png": "image/png",
          ".jpg": "image/jpeg", ".blp": "application/octet-stream", ".bin": "application/octet-stream",
          ".m2": "application/octet-stream", ".mo3": "application/octet-stream", ".bone": "application/octet-stream"}


def _bajar(ruta_zam):
    """ruta_zam = 'modelviewer/classic/meta/npc/1693.json' → bytes (con caché) o None si no existe."""
    destino = os.path.join(CACHE, *ruta_zam.split("?")[0].split("/"))
    if os.path.exists(destino):
        return open(destino, "rb").read()
    if os.path.exists(destino + ".404"):
        return None
    req = urllib.request.Request("https://wow.zamimg.com/" + ruta_zam, headers={"User-Agent": "Mozilla/5.0"})
    try:
        datos = urllib.request.urlopen(req, timeout=30).read()
    except Exception:
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        open(destino + ".404", "w").close()
        return None
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, "wb").write(datos)
    return datos


class Manejador(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def do_GET(self):
        if self.path.startswith("/zam/"):
            ruta = self.path[5:]
            datos = _bajar(ruta)
            if datos is None:
                self.send_response(404); self.end_headers(); return
            ext = os.path.splitext(ruta.split("?")[0])[1].lower()
            self.send_response(200)
            self.send_header("Content-Type", _TIPOS.get(ext, "application/octet-stream"))
            self.send_header("Content-Length", str(len(datos)))
            self.end_headers()
            self.wfile.write(datos)
            return
        return super().do_GET()


def servidor(puerto=0):
    h = functools.partial(Manejador, directory=RAIZ)
    s = http.server.ThreadingHTTPServer(("127.0.0.1", puerto), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s
