"""Hoja de los MG nuevos (25-dic) sobre fondo gris: previews/anim_nueva_hoja.jpg"""
import sys, os, time
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
from PIL import Image
import mg_cod as C
A = r"C:\FabricaAnimaciones\videos\cod_perturbadores"
F = r"C:\FabricaAnimaciones\videos\cod_easter_eggs\pegatinas\five_mapa.png"
R = r"C:\FabricaAnimaciones\videos\cod_easter_eggs\pegatinas\richtofen.png"
pruebas = [
    ("linterna", C.linterna(F, (.62, .5), "EL CUARTO CERRADO", "Five · Black Ops"), [0.1, 1.9], 5.0, (0.6, 1.4, 2.4, 4.0)),
    ("cinta", C.cinta("Radio de Der Riese", [("Fluffy... stay.", "Fluffy... quieta."), ("Where did she go?", "¿A dónde fue?")]), [0.5, 2.5], 5.0, (0.3, 1.0, 2.2, 4.0)),
    ("censurado", C.censurado("SUJETO DE PRUEBAS", [("Nombre", "Doctor Maxis"), ("Estado", "Cerebro extraído"), ("Destino", "Dentro del dron")], foto=R, sello="CONFIRMADO"), [0.7, 1.7, 2.7, 3.6], 5.0, (0.2, 1.0, 1.95, 4.4)),
    ("ciclo", C.ciclo(["Escapan", "Mueren", "Despiertan", "Olvidan"], "MOB OF THE DEAD"), [0.5, 1.3, 2.1, 2.9, 3.7], 6.0, (0.7, 2.5, 4.0, 5.5)),
    ("pulso", C.pulso("Sala 4", sub="Verrückt"), [0.2, 2.6], 5.0, (0.6, 2.3, 3.2, 4.4)),
]
cel = []
for nom, fn, mk, dur, ts in pruebas:
    for t in ts:
        t0 = time.time(); im = fn(t, dur, mk); print(nom, t, im.shape, round(time.time() - t0, 3))
        fondo = Image.new("RGBA", (1920, 1080), (90, 96, 92, 255))
        im = Image.fromarray(im[..., [2, 1, 0, 3]].copy(), "RGBA")
        fondo.alpha_composite(im, ((1920 - im.width) // 2, max(0, (1080 - im.height) // 2)))
        cel.append(fondo.convert("RGB").resize((640, 360)))
hoja = Image.new("RGB", (640 * 4, 360 * 5))
for i, c in enumerate(cel):
    hoja.paste(c, ((i % 4) * 640, (i // 4) * 360))
os.makedirs(os.path.join(A, "previews"), exist_ok=True)
hoja.save(os.path.join(A, "previews", "anim_nueva_hoja.jpg"), quality=85)
