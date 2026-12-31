"""Suelos REALES del juego (Fallout New Vegas) para la capa `tierra_s15` → atlas/texturas/<n>.jpg, y medida del candelero."""
import sys, os
os.chdir("C:/FabricaAnimaciones"); sys.path.insert(0, "nucleo/atlas3d/bethesda")
import bsa, modelo as M
D = "C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/"
T = bsa.abrir([D + "Fallout - Textures2.bsa"]); os.makedirs("videos/fo_misiones_crueles/atlas/texturas", exist_ok=True)
for n in ("crackeddirtwastes01", "scrubwastes01", "dirtwastes01", "dirtpebblescanyon01", "scrubdirtcanyon01", "scrubdirtstripnv01", "pavement", "asphaltwasteland01", "limestoneground02_d"):
    d = bsa.buscar(T, f"textures/landscape/{n}.dds"); d = d[0] if isinstance(d, tuple) else d
    M.a_png(d if isinstance(d, (bytes, bytearray)) else d.lee(f"textures/landscape/{n}.dds"), f"videos/fo_misiones_crueles/atlas/texturas/{n}.png")
