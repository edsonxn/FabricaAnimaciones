# -*- coding: utf-8 -*-
"""Puente PRIVADO para ver la webcam en vivo desde el celular (15-dic-2026).
Sirve el HLS que saca `grabar_webcam.ps1 -EnVivo` (C:/Users/jaire/Videos/Webcam/_vivo) en 127.0.0.1:8790, con usuario y
contraseña (HTTP Basic) y bloqueo de 10 min tras 8 intentos malos. Afuera lo saca `cloudflared tunnel --url http://127.0.0.1:8790`
(URL https aleatoria). La clave se genera la primera vez y queda en Videos/Webcam/_vivo_clave.json (fuera del repo).
    python nucleo/webcam_vivo.py            ·   python nucleo/webcam_vivo.py --nueva-clave
"""
import base64
import hmac
import json
import os
import secrets
import sys
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

BASE = "C:/Users/jaire/Videos/Webcam"
VIVO = os.path.join(BASE, "_vivo")
CLAVE = os.path.join(BASE, "_vivo_clave.json")
PUERTO = 8790
os.makedirs(VIVO, exist_ok=True)
if "--nueva-clave" in sys.argv or not os.path.exists(CLAVE):
    json.dump({"usuario": "edson", "clave": secrets.token_urlsafe(12)}, open(CLAVE, "w"))
C = json.load(open(CLAVE))
ESPERADO = "Basic " + base64.b64encode(f"{C['usuario']}:{C['clave']}".encode()).decode()
MALOS = {}

PAGINA = b"""<!doctype html><html><head><meta name=viewport content="width=device-width,initial-scale=1">
<title>Webcam</title><style>body{margin:0;background:#000;color:#ccc;font:14px sans-serif}video{width:100%;max-height:92vh}
p{margin:6px}</style></head><body><video id=v controls autoplay playsinline muted></video>
<p>En vivo (unos 6-10 s de retraso). Toca el video para quitar el silencio.</p>
<script src="https://cdn.jsdelivr.net/npm/hls.js@1.5.17/dist/hls.min.js"></script><script>
var v=document.getElementById('v'),u='vivo.m3u8';
if(window.Hls&&Hls.isSupported()){var h=new Hls({liveSyncDurationCount:3});h.loadSource(u);h.attachMedia(v);
h.on(Hls.Events.ERROR,function(e,d){if(d.fatal)setTimeout(function(){h.loadSource(u)},3000)});}
else{v.src=u}
</script></body></html>"""


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=VIVO, **k)

    def log_message(self, *a):
        pass

    def _ok(self):
        ip = self.headers.get("CF-Connecting-IP") or self.client_address[0]
        n, hasta = MALOS.get(ip, (0, 0))
        if hasta > time.time():
            self.send_error(429, "Demasiados intentos")
            return False
        if hmac.compare_digest(self.headers.get("Authorization", ""), ESPERADO):
            MALOS.pop(ip, None)
            return True
        if self.headers.get("Authorization"):
            n += 1
            MALOS[ip] = (n, time.time() + 600 if n >= 8 else 0)
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="webcam"')
        self.end_headers()
        return False

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if not self._ok():
            return
        if self.path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(PAGINA)
            return
        if not (self.path.endswith(".m3u8") or self.path.endswith(".ts")) or "/" in self.path.strip("/"):
            self.send_error(404)
            return
        super().do_GET()

    def do_HEAD(self):
        if self._ok():
            super().do_HEAD()


print(f"webcam_vivo en 127.0.0.1:{PUERTO} · usuario {C['usuario']} · clave en {CLAVE}", flush=True)
ThreadingHTTPServer(("127.0.0.1", PUERTO), H).serve_forever()
