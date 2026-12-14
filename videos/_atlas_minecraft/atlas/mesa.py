# -*- coding: utf-8 -*-
"""Toma A de la demo _atlas_minecraft: el MAPA lleno del juego sobre un piso de tablones de roble, con antorchas, una
linterna y un librero (bloques del juego a escala gigante: 1 bloque = 25 unidades; el mapa ocupa 4×4 bloques).
  python videos/_atlas_minecraft/atlas/mesa.py  → atlas/voxel/mesa.{json,bin,_atlas.png}"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "nucleo", "atlas3d", "minecraft"))
import bloques as BQ  # noqa: E402
M = BQ.Mundo()
S = -100.0                                        # ya está puesto desde antes de que empiece la toma
for x in range(-2, 8):
    for z in range(-2, 8):
        M.pon(x, 0, z, "oak_planks", sube=S)
for x in range(-2, 8):                            # librero al fondo (norte), dos de alto
    for y in (1, 2):
        M.pon(x, y, -2, "bookshelf", sube=S)
M.pon(0, 1, 5, "torch", sube=S)
M.pon(5, 1, 0, "torch", sube=S)
M.pon(6, 1, 6, "lantern", sube=S, hanging="false", waterlogged="false")
M.pon(-1, 1, 3, "crafting_table", sube=S)
M.pon(6, 1, 2, "barrel", sube=S, facing="up", open="false")
BQ.Mundo.guarda(M, os.path.join(AQUI, "voxel"), "mesa", DR=.5, DP=.3)
