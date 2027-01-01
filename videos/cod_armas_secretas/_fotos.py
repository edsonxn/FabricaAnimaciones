# -*- coding: utf-8 -*-
"""Fotos del juego (pantallas/) con acercamiento lento → bodega/_crudo/FOTO_<n>@0-<s>.mp4, para frases sin video. Solo procesador."""
import os, subprocess, sys
import numpy as np, cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# nombre: (foto, segundos, centro inicial x,y y zoom, centro final x,y y zoom)
F = {"mallon_per": ("mallon1", 12, (.24, .42, 1.05), (.60, .88, 1.45)),
     "mallon_tit": ("mallon1", 8, (.55, .18, 1.55), (.45, .22, 1.20)),
     "mallon_hosp": ("mallon2", 9, (.50, .50, 1.03), (.22, .62, 1.55)),
     "u731": ("u731", 9, (.50, .50, 1.04), (.50, .48, 1.32)),
     # respaldo con capturas del juego (wiki), 1-ene: se cambian por video cuando baje
     "traje": ("vr11_efecto", 5, (.44, .68, 1.55), (.46, .62, 1.75)), "corbata": ("vr11_efecto", 5, (.47, .74, 2.3), (.47, .70, 2.6)),
     "lentes": ("vr11_efecto", 5, (.485, .42, 2.3), (.485, .42, 2.8)), "traje_ent": ("vr11_efecto", 8, (.485, .45, 1.6), (.50, .50, 1.03)),
     "vr_dispara": ("vr11_dispara", 5, (.50, .50, 1.05), (.48, .42, 1.45)), "traje_piso": ("vr11_victima", 9, (.20, .62, 1.3), (.55, .55, 1.05)),
     "faro": ("cotd_faro2", 5, (.5, .6, 1.15), (.58, .4, 1.3)), "faro_lejos": ("cotd_faro", 5, (.5, .5, 1.04), (.55, .42, 1.3)),
     "hs10": ("hs10_five", 8, (.46, .52, 1.4), (.56, .58, 1.6)), "mallon_sart": ("mallon1", 8, (.60, .88, 1.7), (.45, .78, 1.3)),
     "asc_torre": ("asc_bo1", 6, (.3, .45, 1.15), (.68, .45, 1.3)), "asc_cohete": ("asc_cohete", 6, (.5, .5, 1.05), (.42, .38, 1.35)),
     "asc_modulo": ("asc_plataforma", 8, (.55, .5, 1.4), (.55, .5, 1.05)), "asc_vista": ("asc_vista", 6, (.45, .5, 1.05), (.66, .5, 1.35)),
     "ger_hoyo": ("gersh_agujero", 9, (.5, .5, 1.04), (.5, .36, 1.7)), "ger_bo1": ("gersh_bo1", 7, (.5, .5, 1.25), (.5, .5, 1.02)),
     "ger_caja": ("gersh_tercera", 9, (.5, .45, 1.05), (.45, .42, 1.5)),
     "ix_grupo": ("ix_grupo", 7, (.38, .42, 1.3), (.45, .40, 1.6)), "ix_marcha": ("ix_destructor", 7, (.5, .5, 1.05), (.45, .42, 1.4)),
     "ix_tigre": ("ix_tigre", 7, (.5, .5, 1.05), (.48, .36, 1.35)), "ix_trono": ("ix_trono", 7, (.5, .5, 1.05), (.55, .62, 1.45)),
     "orion": ("orion_azul", 8, (.5, .5, 1.03), (.45, .45, 1.35)), "orion_m": ("orion_mano", 9, (.5, .62, 1.02), (.5, .42, 1.3)),
     "serket_m": ("serket_mano", 9, (.5, .42, 1.3), (.5, .58, 1.04)), "typhoid": ("typhoid_dos", 8, (.5, .62, 1.04), (.5, .75, 1.3)), "typhoid_2": ("typhoid_dos", 6, (.3, .75, 1.6), (.72, .75, 1.6))}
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
