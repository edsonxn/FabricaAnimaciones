# -*- coding: utf-8 -*-
"""Prueba de los modelos del juego sacados para el video (texturas, orientación, tamaño): rejilla sobre el papel.
  python atlas/_prueba_objetos.py → tomas/prueba_objetos.json ; render de cuadros dentro de turno.py"""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__))
MT = "/videos/_kit_atlas3d/modelos_tes/"
N = ["obj_escalofrio", "obj_hoja_ruisenor", "obj_arco_ruisenor", "obj_armadura_ruisenor", "obj_espada_antigua",
     "obj_hoja_negra_gauldur", "obj_arco_negro_gauldur", "obj_daga_valdr", "obj_escudo_ensangrentados", "obj_espada_harkon",
     "obj_amuleto_articulacion", "obj_yelmo_yngol", "obj_amuleto_gauldur", "cofre_noble", "cofre_nordico", "vitrina",
     "placa_arma", "aspen01"]
capas = [dict(tipo="mapa", textura="/videos/_atlas_tamriel/mapas/skyrim_8k.jpg", segs=8, relieve=0, falda=False, gris=.6)]
for i, n in enumerate(N):
    u, v = .2 + (i % 6) * .12, .30 + (i // 6) * .15
    capas.append(dict(tipo="modelo", gltf=MT + n + ".glb", u=u, v=v, escala=.02, giro=0, mancha=False))
cam = []
for i in range(len(N)):          # un cuadro por objeto: t = i + .5 mira al objeto i
    u, v = .2 + (i % 6) * .12, .30 + (i // 6) * .15
    cam += [dict(t=i + .01, u=u, v=v, dist=4.5, incl=55, giro=-10), dict(t=i + .99, u=u, v=v, dist=4.5, incl=55, giro=-10)]
d = dict(ancho=1920, alto=1080, de=0, a=len(N), capas=capas, camara=cam, sol=[-40, 70, -30], desenfoque=0, fondo="#1d1a16")
os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
json.dump(d, open(os.path.join(AQUI, "tomas", "prueba_objetos.json"), "w", encoding="utf-8"), indent=1)
print("ok", len(N))
