"""Hoja de prueba de los MG nuevos (comparador, parche, onda) sobre fondo gris: previews/anim_nueva_hoja.jpg"""
import sys, os
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
from PIL import Image
import mg_cod as C
A = r"C:\FabricaAnimaciones\videos\cod_cambios_zombies"
S = r"C:\FabricaAnimaciones\videos\cod_sin_resolver\pegatinas"
pruebas = [
    ("comparador", C.comparador(os.path.join(A, "mapas", "nacht_waw_aereo.jpg"), os.path.join(A, "mapas", "nacht_bocw_minimapa.png"),
                                 "WORLD AT WAR · 2008", "COLD WAR · 2020", titulo="NACHT DER UNTOTEN", circulos=[(.5, .5, .12)]),
     [0.6, 3.0], 5.0, (0.3, 1.4, 2.4, 4.0)),
    ("parche", C.parche("Black Ops · Rezurrection", [("=", "Nacht der Untoten: mapa clásico"), ("-", "Luz azul en la puerta"),
                                                       ("+", "Luz roja en la puerta"), ("+", "Sin aviso en las notas")]),
     [], 7.0, (0.5, 2.0, 4.0, 6.2)),
    ("onda", C.onda("ORIGINAL · 2008", "REMASTER · 2017", frase="Mantente vivo, soldado"), [0.5, 2.5], 5.0, (0.4, 1.5, 3.0, 4.5)),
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
hoja = Image.new("RGB", (640 * 4, 360 * 3))
for i, c in enumerate(cel):
    hoja.paste(c, ((i % 4) * 640, (i // 4) * 360))
hoja.save(os.path.join(A, "previews", "anim_nueva_hoja.jpg"), quality=85)
print("ok")
