# -*- coding: utf-8 -*-
"""vistas 3/4 transparentes del reparto → pegatinas/<slug>_3d.png (CPU)  ·  python -X utf8 atlas/pegatinas3d.py [slug…]"""
import os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(RAIZ); sys.path.insert(0, "nucleo/atlas3d/bethesda")
import actor as A
from PIL import Image
S = dict(dragon_boca_3d=("dragon", "fuego", 1.2, -30, 7, 3000), tu_espaldas_3d=("tu", "idle", 0, 145, 6, 1500), dragon_cenital=("dragon", "planea", 0, 90, 90, 1900), gargola_3d=("gargola", "quieto", 0, 32, 6, 1200), gargola_piedra_3d=("gargola_piedra", "estatua", 0, 25, 6, 1200), cascarudo_3d=("cascarudo", "idle", 0, 45, 10, 1300),
         draugr_3d=("draugr", "sale", 1.2, 25, 6, 1200), atronach_3d=("atronach", "pelea", .5, 28, 6, 1200), madre_fatua_3d=("madre_fatua", "idle", 0, 25, 6, 1200), esfera_3d=("esfera", "idle", 0, 32, 8, 1200), gato_nieve_3d=("gato_sable_nieve", "idle", 0, 50, 8, 1300), gato_sable_3d=("gato_sable", "corre", .2, 55, 8, 1300),
         spriggan_3d=("spriggan", "idle", 0, 28, 6, 1200), falmer_3d=("falmer", "escucha", 3, 28, 6, 1200), sacerdote_3d=("sacerdote", "idle", 0, 24, 5, 1200), centurion_3d=("centurion", "vapor", 1, 28, 4, 1200), trol_3d=("trol", "ruge", 1, 30, 6, 1200), ebano_3d=("ebano", "bloquea", 0, 30, 6, 1200), vampiro_3d=("vampiro", "idle", 0, 28, 6, 1200), tu_3d=("tu", "idle", 0, 30, 6, 1200), tu_arco_3d=("tu_arco", "tenso", 0, 40, 6, 1200))
for n in sys.argv[1:] or S:
    m, c, t, g, i, px = S[n]; im = A.pinta(f"videos/_kit_atlas3d/modelos_tes/a_{m}.glb", c, t, g, incl=i, px=px); im.save(f"videos/tes_desaparecidos/pegatinas/{n}.png"); print(n, im.size)
