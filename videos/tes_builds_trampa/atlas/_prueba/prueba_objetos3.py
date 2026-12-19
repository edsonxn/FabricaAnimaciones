# -*- coding: utf-8 -*-
"""3.ª prueba (18-dic noche): los modelos nuevos de las builds 10-5 (textura, frente, tamaño), un cuadro por objeto (t = i + .5).
Cada uno con `ancho` 1,4 para ver la forma entera, sin depender de su altura (engranajes y libros son planos).
  python atlas/_prueba/prueba_objetos3.py → tomas/prueba_objetos3.json ; cuadros dentro de turno.py"""
import json, os
AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MT = "/videos/_kit_atlas3d/modelos_tes/"
N = ["libro_negro", "guantelete_daedrico", "cubo", "linterna", "tomo_conjuracion", "hacha_batalla_orca", "craneo", "diana",
     "engranaje_enano", "chatarra_enana", "yunque", "costillar", "daga_hierro", "flecha_hueso", "estatua_mago", "muro_palabras"]
N = [n for n in N if os.path.exists("C:/FabricaAnimaciones" + MT + n + ".glb")]
pos = lambda i: (.12 + (i % 8) * .1, .25 + (i // 8) * .15)
capas = [dict(tipo="mapa", textura="/videos/_atlas_tamriel/mapas/skyrim_8k.jpg", segs=8, relieve=0, falda=False, gris=.6)]
for i, n in enumerate(N):
    u, v = pos(i)
    capas.append(dict(tipo="modelo", gltf=MT + n + ".glb", u=u, v=v, ancho=1.4, giro=0, mancha=1.2, opaco=True))
cam = []
for i in range(len(N)):
    u, v = pos(i)
    cam += [dict(t=i + .01, u=u, v=v, dist=5, incl=55, giro=-10, y=.6), dict(t=i + .99, u=u, v=v, dist=5, incl=55, giro=-10, y=.6)]
d = dict(ancho=1920, alto=1080, de=0, a=len(N), capas=capas, camara=cam, sol=[-40, 70, -30], desenfoque=0, fondo="#1d1a16")
json.dump(d, open(os.path.join(AQUI, "tomas", "prueba_objetos3.json"), "w", encoding="utf-8"), indent=1)
print(" ".join(N))
print(" ".join(f"{i + .5:.1f}" for i in range(len(N))))
