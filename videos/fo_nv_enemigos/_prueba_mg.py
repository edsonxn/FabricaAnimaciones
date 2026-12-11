# hoja de prueba de las 4 animaciones nuevas (10-dic)
import sys, numpy as np
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo")
from PIL import Image
import mg_fo as F
P = lambda s: f"pegatinas/{s}.png"
fns = [
 ("tamanos", F.tamanos("Geco de fuego legendario", [(P("e13_geco_rec"), .5, "geco de fuego", True), (P("e13_geco_rec"), 1.0, "legendario", False)], nota="×2"), 4.0, [.5, 1.3, 2.2]),
 ("interruptor", F.interruptor(["Tres alienígenas", "Bláster alienígena"], ["Cuatro mercenarios", "Rifle Gauss YCS/186"]), 5.0, [1.0, 1.6, 2.1]),
 ("brujula", F.brujula([(140, "Nipton Road"), (60, "Novac")], (175, "Madriguera"), rumbo_de=100), 4.5, [2.0, 2.8]),
 ("ramas", F.ramas("Misiles de la Divisoria", [("RNC", "Long 15: coronel Royez", P("e2_royez"), True), ("Legión", "Dry Wells: Gaius Magnus", P("e2_magnus"), True), ("No lanzar", "Ninguno de los dos", None, False)]), 5.0, [.8, 1.6, 2.4]),
]
fil = []
for n, fn, dur, m in fns:
    cs = []
    for t in (dur * .25, dur * .6, dur * .85):
        a = fn(t, dur, m); im = Image.fromarray(a[..., [2, 1, 0, 3]])
        bg = Image.new("RGBA", im.size, (90, 80, 60, 255)); bg.alpha_composite(im); bg.thumbnail((620, 400)); cs.append(bg)
    row = Image.new("RGB", (1880, 400), (30, 30, 30))
    for i, c in enumerate(cs): row.paste(c.convert("RGB"), (i * 630, 0))
    fil.append(row)
S = Image.new("RGB", (1880, 400 * len(fil)))
for i, r in enumerate(fil): S.paste(r, (0, i * 400))
S.save("previews/prueba_mg.jpg"); S.resize((1280, int(1280 * S.height / 1880))).save("C:/Users/jaire/AppData/Local/Temp/claude/s/241873814479/scratchpad/prueba_mg.jpg")
print("ok")
