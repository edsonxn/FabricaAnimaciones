"""Hoja de prueba de los MG nuevos (dias, escuadra, rondas, anulado) sobre fondo gris: previews/anim_nueva_hoja.jpg"""
import sys, os
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
from PIL import Image
import mg_cod as C
A = r"C:\FabricaAnimaciones\videos\cod_easter_eggs"
pruebas = [
    ("dias", C.dias(9, "Revelations · Black Ops 3", record=None, sello="RÉCORD"), [0.5, 3.2], 5.0, (0.3, 1.2, 2.2, 4.2)),
    ("dias24", C.dias(24, "Classified · Black Ops 4", record=(9, "RÉCORD: 9"), sello="24 DÍAS"), [0.5, 4.0], 6.0, (0.3, 1.8, 3.0, 5.0)),
    ("escuadra", C.escuadra(4, nota="SIN CUATRO, NO HAY FINAL"), [0.5, 1.0, 1.5, 2.0, 2.6], 4.5, (0.4, 1.2, 2.3, 3.6)),
    ("rondas", C.rondas(), [0.4, 3.4], 7.0, (0.3, 1.2, 2.6, 6.0)),
    ("anulado", C.anulado(sub="LA CARRERA DURÓ MÁS DE 11 HORAS"), [0.3, 1.8], 5.0, (0.3, 1.0, 2.2, 4.4)),
]
cel = []
for nom, fn, mk, dur, ts in pruebas:
    for t in ts:
        im = fn(t, dur, mk)
        fondo = Image.new("RGBA", (1920, 1080), (90, 96, 92, 255))
        im = Image.fromarray(im[..., [2, 1, 0, 3]].copy(), "RGBA")
        if im.width > 1900:
            im = im.resize((1900, int(im.height * 1900 / im.width)))
        fondo.alpha_composite(im, ((1920 - im.width) // 2, max(0, (1080 - im.height) // 2)))
        cel.append(fondo.convert("RGB").resize((640, 360)))
hoja = Image.new("RGB", (640 * 4, 360 * 5))
for i, c in enumerate(cel):
    hoja.paste(c, ((i % 4) * 640, (i // 4) * 360))
os.makedirs(os.path.join(A, "previews"), exist_ok=True)
hoja.save(os.path.join(A, "previews", "anim_nueva_hoja.jpg"), quality=85)
print("ok")
