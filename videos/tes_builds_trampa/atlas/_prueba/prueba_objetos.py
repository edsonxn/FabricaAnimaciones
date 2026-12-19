# -*- coding: utf-8 -*-
"""Prueba de los modelos sacados para tes_builds_trampa (textura, frente, tamaño): rejilla sobre el papel, un cuadro por
objeto (t = i + .5). Mecanismo de tes_recompensas_nunca/atlas/_prueba_objetos.py.
  python atlas/_prueba/prueba_objetos.py → tomas/prueba_objetos.json ; cuadros dentro de turno.py"""
import json, os
AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MT = "/videos/_kit_atlas3d/modelos_tes/"
N = ["piedra_guerrero", "piedra_maga", "piedra_ladron", "piedra_senor", "piedra_dama", "piedra_amante", "piedra_atronach",
     "piedra_ritual", "piedra_serpiente", "piedra_sombra", "piedra_corcel", "piedra_torre", "piedra_aprendiz", "piedra_circulo",
     "anillo_hircine", "santuario_hircine", "hombre_lobo", "escudo_rompehechizos", "ballesta", "ballesta_enana", "virote_acero",
     "escudo_guardia_alba", "muro_palabras", "palabra_fus", "espada_ligada", "arco_ligado", "atronach_llama",
     "atronach_escarcha", "senor_vampiro"]
pos = lambda i: (.12 + (i % 8) * .1, .25 + (i // 8) * .15)
capas = [dict(tipo="mapa", textura="/videos/_atlas_tamriel/mapas/skyrim_8k.jpg", segs=8, relieve=0, falda=False, gris=.6)]
PIEDRA = "Beam|Glow|Spikes|swirls|Wisps"          # las piedras traen haces de 4 300 u y halos: sin esto `alto` las encoge a una raya
EXTRA = {"arco_ligado": dict(oculta="Refraction"), "escudo_rompehechizos": dict(escala=.02, alto=None),
         "escudo_guardia_alba": dict(escala=.02, alto=None), "ballesta": dict(escala=.02, alto=None),
         "ballesta_enana": dict(escala=.02, alto=None), "virote_acero": dict(escala=.02, alto=None)}
SOLO = os.environ.get("SOLO")
if SOLO:
    N = [n for n in N if n.startswith("piedra_") or n in EXTRA]
for i, n in enumerate(N):
    u, v = pos(i)
    c = dict(tipo="modelo", gltf=MT + n + ".glb", u=u, v=v, alto=1.6, giro=0, mancha=1.2)
    if n.startswith("piedra_") and n != "piedra_circulo":
        c.update(oculta=PIEDRA, nivel=0)
    c.update(EXTRA.get(n, {}))
    capas.append({k: x for k, x in c.items() if x is not None})
cam = []
for i in range(len(N)):
    u, v = pos(i)
    cam += [dict(t=i + .01, u=u, v=v, dist=5, incl=62, giro=-10, y=.8), dict(t=i + .99, u=u, v=v, dist=5, incl=62, giro=-10, y=.8)]
d = dict(ancho=1920, alto=1080, de=0, a=len(N), capas=capas, camara=cam, sol=[-40, 70, -30], desenfoque=0, fondo="#1d1a16")
json.dump(d, open(os.path.join(AQUI, "tomas", "prueba_objetos.json"), "w", encoding="utf-8"), indent=1)
print("ok", len(N), " ".join(f"{i + .5:.1f}" for i in range(len(N))))
