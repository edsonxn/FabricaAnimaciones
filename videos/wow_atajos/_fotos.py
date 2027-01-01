# -*- coding: utf-8 -*-
"""Fotos del juego (pantallas/) con acercamiento lento → bodega/_crudo/FOTO_<n>@0-<s>.mp4, para frases sin video. Solo procesador."""
import os, subprocess, sys
import numpy as np, cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# nombre: (foto, segundos, centro inicial x,y y zoom, centro final x,y y zoom)
F = {"gris": ("sanador", 8, (.5, .40, 1.75), (.5, .5, 1.04)), "gris_b": ("sanador", 6, (.30, .5, 1.5), (.62, .45, 1.5)), "gris_c": ("sanador", 6, (.5, .55, 1.05), (.5, .34, 1.6)),
     "sanador": ("sanador2", 7, (.5, .55, 1.05), (.5, .36, 1.5)),
     "electro": ("electro", 7, (.5, .55, 1.04), (.52, .40, 1.5)), "electro_b": ("electro", 6, (.25, .62, 1.7), (.72, .55, 1.6)),
     "gn_ent": ("gnome_entrada", 8, (.5, .55, 1.04), (.48, .55, 1.6)), "gn_dorm": ("gnome_dorm", 7, (.35, .45, 1.3), (.62, .55, 1.3)), "gn_dorm_b": ("gnome_dorm", 6, (.55, .7, 1.6), (.5, .5, 1.05)),
     "gn_pas": ("gnome_pasillo", 7, (.5, .5, 1.05), (.62, .5, 1.45)), "gn_sala": ("gnome_vieja", 8, (.55, .62, 1.3), (.5, .42, 1.3)), "gn_sala_b": ("gnome_vieja", 6, (.72, .6, 1.7), (.45, .55, 1.5)),
     "gn_tren": ("gnome_tren", 7, (.3, .45, 1.25), (.62, .5, 1.3)),
     "ma_ent": ("mara_entrada", 8, (.5, .45, 1.04), (.47, .62, 1.7)), "ma_ent_b": ("mara_entrada", 6, (.47, .35, 1.6), (.47, .6, 1.5)), "ma_vyle": ("mara_vyle", 8, (.3, .6, 1.2), (.62, .45, 1.25)), "ma_hueco": ("mara_hueco", 8, (.35, .55, 1.15), (.62, .48, 1.35)),
     "thera": ("theradras", 8, (.45, .5, 1.04), (.72, .42, 1.6)), "thera_cas": ("theradras", 6, (.55, .75, 1.5), (.5, .30, 1.5)),
     "garganta": ("garganta", 7, (.35, .5, 1.1), (.62, .55, 1.3)), "garganta_b": ("garganta", 6, (.6, .7, 1.5), (.42, .5, 1.2)), "tierras": ("tierras", 7, (.4, .6, 1.05), (.45, .42, 1.35)), "tierras_b": ("tierras", 6, (.75, .5, 1.45), (.5, .55, 1.3)),
     "gadget": ("gadget3", 8, (.60, .62, 1.55), (.50, .58, 1.8)), "gadget_b": ("gadget4", 7, (.68, .68, 1.5), (.52, .62, 1.5)),
     "everlook": ("everlook", 7, (.5, .55, 1.05), (.42, .58, 1.4)), "everlook_n": ("everlook_noche", 7, (.35, .6, 1.3), (.6, .55, 1.3)), "winter": ("winter", 7, (.5, .75, 1.3), (.6, .4, 1.3)), "winter_l": ("winter_lago", 7, (.3, .6, 1.15), (.68, .5, 1.25)),
     "crest": ("crestagrana", 8, (.3, .6, 1.15), (.6, .45, 1.25)), "crest_p": ("crest_puente", 7, (.55, .55, 1.35), (.42, .42, 1.1)), "crest_c": ("crest_camino", 7, (.35, .6, 1.25), (.62, .5, 1.25)),
     "mene": ("menethil", 7, (.55, .45, 1.1), (.45, .5, 1.45)), "mene_b": ("menethil_n", 7, (.3, .5, 1.2), (.65, .5, 1.25)), "costa": ("costasur_v", 8, (.3, .5, 1.15), (.62, .42, 1.3)), "costa_b": ("costasur", 7, (.5, .6, 1.1), (.4, .5, 1.45)),
     "piedra": ("piedra", 8, (.48, .62, 1.05), (.48, .28, 1.35)), "piedra_b": ("piedra", 6, (.48, .22, 1.5), (.48, .55, 1.1)),
     "grifo": ("grifos", 8, (.42, .42, 1.35), (.36, .48, 1.9)), "grifo_b": ("grifos", 6, (.30, .56, 2.3), (.42, .40, 1.9)), "guiver": ("grifos", 8, (.74, .60, 2.1), (.76, .62, 2.9)), "guiver_b": ("grifos", 6, (.72, .66, 3.2), (.78, .60, 2.5)), "grifo_c": ("grifos", 5, (.44, .30, 2.6), (.34, .50, 2.2)),
     "grifo_s": ("grifo_rep", 8, (.40, .50, 1.05), (.66, .42, 1.6)), "puerto": ("puerto", 8, (.35, .62, 1.05), (.60, .58, 1.4)), "puerto_b": ("puerto_b", 7, (.30, .58, 1.4), (.55, .55, 1.15)), "tanaris": ("tanaris", 6, (.45, .78, 1.35), (.55, .75, 1.6)),
     "auber": ("auberdine", 7, (.35, .45, 1.1), (.60, .62, 1.35)), "casc": ("cascadas", 8, (.50, .78, 1.15), (.52, .35, 1.25)), "casc_b": ("cascadas", 6, (.30, .55, 1.6), (.68, .50, 1.6)),
     "cele": ("celebras", 6, (.50, .75, 1.05), (.52, .25, 1.3)), "elune": ("barco_elune", 8, (.30, .55, 1.15), (.62, .50, 1.3)), "osprey": ("barco_osprey", 6, (.45, .55, 1.1), (.50, .45, 1.5))}
W, H = 1920, 1080
for n, (f, seg, a, b) in F.items():
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    im = cv2.imread(f"pantallas/{f}.jpg"); h, w = im.shape[:2]
    k = 1.6 * max(W / w, H / h); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); h, w = im.shape[:2]
    im = cv2.addWeighted(im, 1.25, cv2.GaussianBlur(im, (0, 0), 2.2), -.25, 0); base = max(W / w, H / h)
    o = f"bodega/_crudo/FOTO_{n}@0-{seg}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264",
                          "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE)
    N = seg * 30
    for i in range(N):
        u = i / (N - 1); cx, cy, z = (a[q] + (b[q] - a[q]) * u for q in range(3)); s = base * z
        x = min(max(cx * w * s, W / 2), w * s - W / 2); y = min(max(cy * h * s, H / 2), h * s - H / 2)
        p.stdin.write(cv2.warpAffine(im, np.float32([[s, 0, W / 2 - x], [0, s, H / 2 - y]]), (W, H), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR).tobytes())
    p.stdin.close(); p.wait(); print(o)
