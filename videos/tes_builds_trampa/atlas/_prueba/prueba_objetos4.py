# -*- coding: utf-8 -*-
"""4.ª prueba (18-dic noche): orientación de lo que salió mal en la 3.ª (hacha orca, flecha de hueso, cráneo, libro negro,
diana), cada uno con la pose que se usaría en la toma. Un cuadro por variante (t = i + .5)."""
import json, os
AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MT = "/videos/_kit_atlas3d/modelos_tes/"
V = [("hacha_batalla_orca", dict(ancho=1.6)), ("hacha_batalla_orca", dict(ancho=1.6, tumba=90)),
     ("hacha_batalla_orca", dict(alto=1.6, tumba=90, giro=90)), ("hacha_3_orco", dict(alto=1.2)),
     ("flecha_hueso", dict(alto=1.4)), ("flecha_hueso", dict(alto=1.4, tumba=90)),
     ("craneo", dict(alto=.8, giro=180)), ("craneo", dict(alto=.8, giro=0)),
     ("libro_negro2", dict(ancho=1.2)), ("libro_negro2", dict(ancho=1.2, tumba=-70)),
     ("diana_disco", dict(alto=1.3)), ("diana_disco", dict(alto=1.3, giro=180)),
     ("libro4", dict(ancho=1.2)), ("daga_hierro", dict(alto=1.1, tumba=90))]
V = [(n, o) for n, o in V if os.path.exists("C:/FabricaAnimaciones" + MT + n + ".glb")]
pos = lambda i: (.12 + (i % 8) * .1, .25 + (i // 8) * .15)
capas = [dict(tipo="mapa", textura="/videos/_atlas_tamriel/mapas/skyrim_8k.jpg", segs=8, relieve=0, falda=False, gris=.6)]
for i, (n, o) in enumerate(V):
    u, v = pos(i)
    c = dict(tipo="modelo", gltf=MT + n + ".glb", u=u, v=v, mancha=1.2, opaco=True, dy=.3)
    c.update(o)
    capas.append(c)
cam = []
for i in range(len(V)):
    u, v = pos(i)
    cam += [dict(t=i + .01, u=u, v=v, dist=6, incl=50, giro=0, y=.6), dict(t=i + .99, u=u, v=v, dist=6, incl=50, giro=0, y=.6)]
d = dict(ancho=1920, alto=1080, de=0, a=len(V), capas=capas, camara=cam, sol=[-40, 70, -30], desenfoque=0, fondo="#1d1a16")
json.dump(d, open(os.path.join(AQUI, "tomas", "prueba_objetos4.json"), "w", encoding="utf-8"), indent=1)
print(" | ".join(f"{n} {o}" for n, o in V))
print(" ".join(f"{i + .5:.1f}" for i in range(len(V))))
