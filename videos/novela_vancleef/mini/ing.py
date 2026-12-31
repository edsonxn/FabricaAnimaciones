"""Ingredientes sueltos de la miniatura: modelos reales de cuerpo entero sobre gris (CPU). python mini/ing.py <n>"""
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A); os.chdir(A); import traza
O = "-hand|Shield|EyeGlow|Shoulder"
C = dict(nina=("npc/nina.glb", dict(giro=20)), edwin=("npc/edwin.glb", dict(giro=20)))
f, k = C[sys.argv[1]]; traza.cara(f, 900, 1300, cuerpo=True, oculta=O, **k).convert("RGB").save(f"mini/ing/nv_{sys.argv[1]}.jpg", quality=95)
