# -*- coding: utf-8 -*-
"""Suelo fino de los exteriores (27-dic; ayuda: docs/atlas3d_capas.md §15.2): losetas propias de Páramos en vez de la foto del mapa, que de cerca se veía a rayas.
  python suelo_v.py mascara colina arroyo   → suelo/<set>_mascara.png   (R camino · G pasto · B sombra al pie de las cosas)
  capa(set) → la capa `suelo_fino` para la toma"""
import io, json, os, sys, numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
A = os.path.dirname(os.path.abspath(__file__)); L = "/videos/_kit_atlas3d/suelo_fino/losetas/"; LADO = dict(colina=75, arroyo=85, camino=75, cocina=60)
T = lambda n, yd, t, b: dict(url=f"{L}westfall_{n}.webp", yd=yd, tinte=t, bulto=b)
CAPAS = dict(tierra=T("dirt", 3.4, [.95, .86, .72], .05), tierra2=T("sandgrass", 4.4, [.90, .84, .70], .05), pasto=T("grass", 3.0, [.90, .80, .60], .04), camino=T("cobble", 3.8, [.80, .76, .70], .06))
QUEMADO = dict(CAPAS, tierra=T("cropburned", 3.6, [.62, .58, .56], .07), tierra2=T("dirt", 3.4, [.50, .45, .40], .05), camino=T("dirt", 3.2, [1.0, .95, .88], .05))      # camino: lo quemado manda, la vereda es tierra pisada
# 29-dic (Edson: «ese suelo se ve muy mal»): la hebra salía como un dedo; losetas a tamaño de pasto y, donde anda la gente, tierra pisada (pisado_v.py → <set>_mascara2.png)
FINAS = dict(tierra=T("dirt", 2.1, [.86, .76, .63], .035), tierra2=T("sandgrass", 2.5, [.76, .69, .57], .03), pasto=T("grass", 1.7, [.84, .77, .60], .03), camino=T("cobble", 3.8, [.80, .76, .70], .06))
FINO_Q = dict(FINAS, tierra=T("cropburned", 2.3, [.62, .58, .56], .045), tierra2=T("dirt", 2.2, [.50, .45, .40], .035), camino=T("dirt", 2.1, [1.0, .95, .88], .035))      # lo quemado de la finca, misma idea
def capa(n):
    r = LADO[n]; m2 = os.path.exists(f"{A}/suelo/{n}_mascara2.png") and not os.environ.get("SUELO_VIEJO")
    return dict(tipo="suelo_fino", malla="^suelo_cerca$", marco=[-r, r, -r, r], mascara=f"/videos/novela_vancleef/suelo/{n}_mascara{'2' * m2}.png", capas=(QUEMADO if os.environ.get("SUELO_VIEJO") else FINO_Q) if n == "camino" else FINAS if m2 else CAPAS)
def imagen(f, nombre):
    from recorta_wmo import leer
    j, B = leer(f); m = next(m for m in j["materials"] if m.get("name") == nombre); i = j["images"][j["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]; b = j["bufferViews"][i["bufferView"]]; o = b.get("byteOffset", 0); return Image.open(io.BytesIO(bytes(B[o:o + b["byteLength"]]))).convert("RGB")
def mascara(n, N=1024):
    import sets1; import lugar; from viste import piezas
    f = f"{A}/set/{n}.glb"; r = LADO[n]; q = 2 * r / N; im = np.asarray(imagen(f, "suelo_cerca").resize((N, N), Image.LANCZOS), np.float32) / 255; im = gaussian_filter(im, (3, 3, 0)); mx, mn = im.max(-1), im.min(-1); sat = (mx - mn) / np.maximum(mx, .01); gris = np.clip((.42 - sat) / .16, 0, 1); alt = lugar.alto(n); g = np.random.default_rng(5); H = np.zeros((N, N), np.float32)
    for P, _, _, I, m in piezas(f, r"suelo|matas"):
        t = P[I.reshape(-1, 3)]; ar = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2; k = np.minimum((ar / (q * q) * 3).astype(int) + 1, 4000); j = np.repeat(np.arange(len(t)), k); a, b = g.random(len(j)), g.random(len(j)); u = a + b > 1; a[u], b[u] = 1 - a[u], 1 - b[u]
        p = t[j, 0] + (t[j, 1] - t[j, 0]) * a[:, None] + (t[j, 2] - t[j, 0]) * b[:, None]; y = p[:, 1] - alt(p[:, 0], p[:, 2]); p = p[(y > -.4) & (y < .5) & (np.abs(p[:, 0]) < r) & (np.abs(p[:, 2]) < r)]; H[((p[:, 2] + r) / q).astype(int).clip(0, N - 1), ((p[:, 0] + r) / q).astype(int).clip(0, N - 1)] = 1
    from scipy.ndimage import label; et, k_ = label(gris > .35); tam = np.array([max(np.ptp(np.where(et == e)[0]), np.ptp(np.where(et == e)[1])) * q if e else 0 for e in range(k_ + 1)]); gris = gris * (gaussian_filter((tam[et] > 45).astype(np.float32), 4) > .1)      # camino = lo gris que es largo; los manchones sueltos (montículos blancos) se quedan en tierra
    pie = np.clip(gaussian_filter(H, .22 / q) * 1.7, 0, 1); orilla = np.clip(gaussian_filter(H, .8 / q) * 2.2, 0, 1); ru = np.clip(zoom(g.random((30, 30)), N / 30, order=3)[:N, :N], 0, 1); v = zoom(g.random((110, 110)), N / 110, order=3)[:N, :N]
    R = np.clip(gris * (.55 + .5 * v), 0, 1); G = np.clip((1 - gris) * (.35 + .8 * ru) + orilla * .5, 0, 1); os.makedirs(A + "/suelo", exist_ok=True)
    if n == "camino":
        import sets3; e = np.linspace(-r, r, N); X, Z = np.meshgrid(e, e); qm = gaussian_filter(sets3.quemado(X, Z), 3); G = np.clip((1 - qm) * (.55 + .7 * ru) + orilla * .15 * (1 - qm), 0, 1); d = sets3.lejos_senda(X, Z); R = np.clip((3.1 + 1.1 * (v - .5) - d) / .9, 0, 1); G *= 1 - R
    Image.fromarray((np.stack([R, G, pie], -1) * 255).astype(np.uint8)).save(f"{A}/suelo/{n}_mascara.png"); return im
if __name__ == "__main__":
    for n in sys.argv[2:]: im = mascara(n); o = Image.new("RGB", (1600, 800)); o.paste(Image.fromarray((im * 255).astype(np.uint8)).resize((800, 800)), (0, 0)); o.paste(Image.open(f"{A}/suelo/{n}_mascara.png").resize((800, 800)), (800, 0)); o.save(f"{A}/previews/_suelo_{n}.jpg", quality=88)
