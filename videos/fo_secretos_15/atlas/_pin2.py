"""diorama/<n>_pin2.jpg: la pintura del relieve con el SUELO REAL del juego en mosaico (atlas/texturas) × el tono de <n>_pin.png."""
import cv2, numpy as np
from tomas import DIO
Q = {"chance_tumba": ("dirtwastes01", 620, 4096), "lone_wolf": ("dirtwastes01", 620, 4096), "drifter_camp": ("crackeddirtwastes01", 700, 4096),
     "wolfhorn_colina": ("scrubwastes01", 640, 4096), "hh_fabrica": ("asphaltwasteland01", 640, 4096)}
for n, (tx, tile, px) in Q.items():
    S = DIO(n); c = S["caja"]; an = (c[2] - c[0]) * 100 / S["escala"]
    p = cv2.imread(f"diorama/{n}_pin.png").astype(np.float32); p = cv2.resize(cv2.GaussianBlur(p, (0, 0), 22), (px, px), interpolation=cv2.INTER_CUBIC)
    t = cv2.imread(f"texturas/{tx}.png")[..., :3].astype(np.float32)
    def mos(lado, giro):
        yy, xx = np.mgrid[0:px, 0:px].astype(np.float32); g = np.radians(giro); k = an / px / lado * t.shape[0]
        k = np.float32(k); g = float(g); u = ((xx * np.float32(np.cos(g)) - yy * np.float32(np.sin(g))) * k).astype(np.float32); v = ((xx * np.float32(np.sin(g)) + yy * np.float32(np.cos(g))) * k).astype(np.float32)
        return cv2.remap(t, np.float32(u % t.shape[1]), np.float32(v % t.shape[0]), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    if n == "hh_fabrica": p = p.mean(2, keepdims=True) * np.float32([96, 112, 120]) / 109 * .82
    m = mos(tile, 0); m /= t.mean((0, 1)); b = cv2.GaussianBlur(mos(tile * 3.7, 31), (0, 0), 24); b /= b.mean((0, 1))
    o = p * (.12 + .88 * m) * (.55 + .45 * b) * .92
    cv2.imwrite(f"diorama/{n}_pin2.jpg", np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90]); print(n, round(an), o.mean((0, 1)).round())
