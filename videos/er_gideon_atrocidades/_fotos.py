# -*- coding: utf-8 -*-
"""Fotos del juego (pantallas/) con acercamiento lento → bodega/_crudo/FOTO_<n>@0-<s>.mp4, para frases sin video. Solo procesador."""
import os, subprocess, sys
import numpy as np, cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# nombre: (foto, segundos, centro inicial x,y y zoom, centro final x,y y zoom)
F = {"gid_pel": ("gideon_pelea", 7, (.62, .45, 1.05), (.66, .36, 1.55)), "gid_pel_b": ("gideon_pelea", 6, (.22, .28, 1.6), (.62, .40, 1.5)), "gid_cen": ("gideon_pelea2", 7, (.48, .55, 1.04), (.48, .48, 1.7)), "gid_cen_b": ("gideon_pelea2", 6, (.42, .42, 1.6), (.48, .55, 1.5)),
     "gid_tumba": ("gideon_mesa", 8, (.55, .5, 1.05), (.28, .38, 1.6)),
     "nep_velo": ("nepheli_velo", 7, (.5, .26, 1.0), (.5, .15, 1.35)), "nep_velo_b": ("nepheli_velo", 6, (.5, .22, 1.0), (.5, .18, 1.1)), "selu": ("seluvis_npc", 7, (.62, .28, 1.0), (.66, .22, 1.5)),
     "hewg": ("hewg", 8, (.5, .5, 1.03), (.52, .30, 1.45)), "hewg_b": ("hewg", 6, (.82, .62, 1.6), (.45, .32, 1.5)), "rode": ("roderika", 8, (.45, .5, 1.03), (.52, .28, 1.5)), "rode_b": ("roderika", 6, (.1, .6, 1.5), (.5, .45, 1.4)), "rode_p": ("roderika_npc", 7, (.7, .26, 1.0), (.72, .22, 1.45)),
     "ensha": ("ensha_inv", 7, (.56, .28, 1.0), (.58, .22, 1.4)),
     "mesa": ("mesa_4k", 8, (.5, .6, 1.04), (.5, .45, 1.4)), "mesa_b": ("mesa_4k", 7, (.25, .55, 1.4), (.7, .6, 1.4)), "mesa_c": ("mesa_redonda", 6, (.5, .35, 1.6), (.5, .6, 1.3)),
     "desp": ("despacho", 9, (.45, .5, 1.03), (.62, .52, 1.45)), "desp_b": ("despacho", 7, (.24, .55, 1.6), (.45, .6, 1.5)), "desp_c": ("despacho", 7, (.82, .5, 1.6), (.55, .55, 1.3)), "desp_d": ("despacho", 6, (.30, .35, 1.7), (.30, .62, 1.6)),
     "sala": ("mesa_sala", 7, (.5, .7, 1.05), (.5, .45, 1.6)), "este": ("mesa_este", 7, (.35, .6, 1.1), (.60, .5, 1.6)), "norte": ("mesa_norte", 7, (.75, .6, 1.3), (.45, .5, 1.25)), "balcon": ("mesa_balcon", 7, (.5, .55, 1.04), (.5, .55, 1.7)), "comedor": ("mesa_comedor", 7, (.3, .5, 1.2), (.62, .5, 1.3)),
     "dedos": ("mesa_dedos", 8, (.5, .6, 1.04), (.5, .35, 1.6)), "dedos_b": ("mesa_dedos", 6, (.25, .7, 1.6), (.5, .4, 1.5)), "dedos_art": ("dos_dedos", 7, (.35, .6, 1.05), (.70, .35, 1.5)),
     "ald": ("aldea_a", 8, (.5, .5, 1.04), (.45, .65, 1.6)), "ald_b": ("aldea_a", 6, (.8, .4, 1.6), (.5, .35, 1.4)), "ald_g": ("aldea_gracia", 7, (.5, .5, 1.05), (.52, .6, 1.6)), "ald_l": ("aldea", 7, (.5, .6, 1.05), (.45, .35, 1.5)),
     "cen_t": ("ceniza_trono", 8, (.5, .6, 1.04), (.5, .35, 1.6)), "cen_t_b": ("ceniza_trono", 6, (.75, .25, 1.6), (.45, .35, 1.5)), "cen_s": ("ceniza_santuario", 7, (.4, .5, 1.05), (.65, .45, 1.5)), "cen_cam": ("ceniza_cama", 7, (.5, .5, 1.05), (.35, .4, 1.5)), "cen_c": ("ceniza_capital", 8, (.35, .55, 1.1), (.65, .4, 1.3)), "cen_l": ("leyndell_ceniza", 7, (.5, .55, 1.04), (.45, .35, 1.5)),
     "esp": ("espinas", 7, (.4, .5, 1.05), (.62, .4, 1.5)), "esp_m": ("espinas_muro", 7, (.5, .75, 1.0), (.58, .40, 1.3)), "arb": ("arbol_4k", 8, (.5, .6, 1.04), (.58, .3, 1.5)), "arb_b": ("arbol_4k", 6, (.25, .6, 1.5), (.6, .45, 1.3)), "forja": ("forja_gigantes", 8, (.4, .55, 1.05), (.7, .4, 1.5)), "forja_b": ("forja_gigantes", 6, (.25, .3, 1.5), (.65, .55, 1.4)),
     "mohg_a": ("mohg_1", 7, (.5, .5, 1.04), (.45, .62, 1.6)), "mohg_b": ("mohg_2", 7, (.5, .55, 1.05), (.52, .35, 1.6)), "mohg_c": ("mohg_grande", 7, (.5, .55, 1.0), (.52, .42, 1.3)), "pal": ("palacio_mohgwyn", 8, (.5, .6, 1.05), (.42, .3, 1.6)), "pal_b": ("palacio_mohgwyn", 6, (.8, .6, 1.4), (.4, .45, 1.3)),
     "cap": ("capullo", 8, (.5, .55, 1.04), (.30, .40, 1.6)), "cap_b": ("capullo", 7, (.30, .30, 1.8), (.34, .62, 1.9)), "cap_c": ("capullo", 6, (.75, .6, 1.3), (.35, .45, 1.3)),
     "velo": ("velo", 8, (.3, .6, 1.1), (.6, .35, 1.4)), "velo_b": ("velo", 6, (.3, .75, 1.6), (.55, .6, 1.3)), "godrick": ("godrick_grande", 7, (.5, .55, 1.05), (.57, .30, 1.6)), "morg": ("morgott_grande", 7, (.5, .30, 1.0), (.5, .20, 1.45)), "male": ("malenia_grande", 7, (.5, .55, 1.05), (.78, .28, 1.6)), "ryk": ("rykard_grande", 7, (.5, .5, 1.04), (.60, .5, 1.5)), "hier": ("arbol_hieratico", 7, (.4, .55, 1.05), (.65, .35, 1.4)), "miq": ("miquella_perfil", 7, (.5, .62, 1.0), (.5, .58, 1.25))}
F.update({
 "rad": ("radahn", 7, (.5, .25, 1.0), (.5, .2, 1.3)), "aeo": ("aeonia", 7, (.3, .5, 1.0), (.5, .5, 1.1)), "ran_c": ("ranni_c", 7, (.5, .5, 1.0), (.55, .4, 1.35)),
 "ren1": ("rennala_1", 8, (.5, .5, 1.0), (.49, .45, 1.45)), "ren2": ("rennala_2", 8, (.5, .5, 1.0), (.52, .45, 1.4)), "ren2_b": ("rennala_2", 6, (.5, .3, 1.7), (.5, .6, 1.5)),
 "bola": ("sellen_bola", 8, (.5, .5, 1.0), (.75, .45, 1.45)), "bola_b": ("sellen_bola", 6, (.85, .45, 1.7), (.6, .5, 1.1)),
 "fren": ("frenesi", 7, (.5, .5, 1.0), (.45, .6, 1.45)), "fren_t": ("frenesi_torre", 7, (.5, .5, 1.0), (.25, .4, 1.4)), "tres": ("tres_dedos", 6, (.5, .5, 1.0), (.5, .55, 1.25)),
 "malk": ("maliketh", 7, (.5, .5, 1.0), (.35, .45, 1.35)), "malk2": ("maliketh_2", 7, (.5, .5, 1.0), (.58, .5, 1.4)),
 "enia": ("enia_art", 7, (.5, .6, 1.0), (.5, .48, 1.3)), "enia_b": ("enia_art", 6, (.5, .45, 1.45), (.5, .55, 1.1)),
 "selalt": ("seluvis_alta", 8, (.5, .5, 1.0), (.54, .4, 1.4)), "selalt_b": ("seluvis_alta", 6, (.54, .25, 1.7), (.52, .5, 1.25)),
 "ald2": ("aldea_2", 7, (.5, .5, 1.0), (.4, .35, 1.35)), "forja_g": ("forja_g", 7, (.5, .5, 1.0), (.4, .5, 1.35)),
 "niev1": ("nieve_1", 8, (.5, .5, 1.0), (.45, .5, 1.4)), "niev2": ("nieve_2", 7, (.45, .5, 1.25), (.5, .5, 1.0)), "niev3": ("nieve_3", 7, (.3, .5, 1.0), (.68, .5, 1.05)),
 "miqdlc": ("miq_dlc", 7, (.5, .5, 1.0), (.47, .4, 1.4)), "ordina": ("ordina", 7, (.5, .5, 1.0), (.5, .4, 1.35)),
})
W, H = 1920, 1080
os.makedirs("bodega/_crudo", exist_ok=True)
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
