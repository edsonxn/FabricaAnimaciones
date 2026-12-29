"""Hoja de los MG nuevos (29-dic) sobre fondo gris: previews/anim_nueva_hoja.jpg"""
import sys, os, time
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
from PIL import Image
import mg_cod as C
V = r"C:\FabricaAnimaciones\videos"
A = V + r"\cod_prohibidos"
P1, P2 = V + r"\cod_perturbadores\pegatinas\kino_mapa.png", V + r"\cod_perturbadores\pegatinas\zetsubou_mapa.png"
pruebas = [
    ("limite", C.limite("ZONA PROHIBIDA", 10, sub="Aquí no hay nada… ¿verdad?"), [0.1, 2.4], 5.0, (0.4, 1.4, 2.2, 3.6)),
    ("atraviesa", C.atraviesa(P1, P2, "EL CUARTO CERRADO", "Lo que hay detrás de la pared"), [0.6, 2.0], 5.0, (0.3, 1.0, 1.7, 3.8)),
    ("corte", C.corte([("EL SUELO QUE PISAS", "Aquí juegas"), ("VACÍO", "Nada"), ("UN CUARTO ENTERO", "Con luz y muebles")]), [0.4, 1.3, 2.2, 3.1], 5.0, (0.6, 1.8, 2.7, 4.2)),
    ("acceso", C.acceso("LA SALA DE ATRÁS", "Kino der Toten", 2, "SIN COLISIÓN"), [0.9, 2.0, 3.1], 5.0, (0.6, 1.2, 2.3, 3.8)),
]
cel = []
for nom, fn, mk, dur, ts in pruebas:
    for t in ts:
        t0 = time.time(); im = fn(t, dur, mk); print(nom, t, im.shape, round(time.time() - t0, 3))
        fondo = Image.new("RGBA", (1920, 1080), (120, 126, 122, 255))
        im = Image.fromarray(im[..., [2, 1, 0, 3]].copy(), "RGBA")
        fondo.alpha_composite(im, ((1920 - im.width) // 2, max(0, (1080 - im.height) // 2)))
        cel.append(fondo.convert("RGB").resize((640, 360)))
hoja = Image.new("RGB", (640 * 4, 360 * 4))
for i, c in enumerate(cel):
    hoja.paste(c, ((i % 4) * 640, (i // 4) * 360))
os.makedirs(os.path.join(A, "previews"), exist_ok=True)
hoja.save(os.path.join(A, "previews", "anim_nueva_hoja.jpg"), quality=85)
