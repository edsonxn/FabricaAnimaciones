# -*- coding: utf-8 -*-
"""Arreglos del revisor del MASTER v1 (29-dic-2026): recompone clips de medios/. Los originales quedan en medios/_orig/ y SIEMPRE se parte
de ahí, así se puede correr otra vez.   python _arregla_master.py <carpeta con casaA/B/C.mp4 y kinoB.mp4> [ids…]"""
import os, shutil, subprocess, sys
S = sys.argv[1]; SOLO = sys.argv[2:]
os.makedirs("medios/_orig", exist_ok=True)
def o(n):
    d = f"medios/_orig/scene-{n}.mp4"
    if not os.path.exists(d): shutil.copy2(f"medios/scene-{n}.mp4", d)
    return d
K = lambda f: os.path.join(S, f + ".mp4")
def arma(n, segs):
    """segs = [(archivo, t0, t1, lento, (x, y, lado) recorte o None, extra)]"""
    if SOLO and n not in SOLO: return
    o(n); ent, fil, et = [], [], ""
    for i, (f, a, b, k, c, ex) in enumerate(segs):
        ent += ["-i", f]
        z = f"crop=iw*{c[2]}:ih*{c[2]}:iw*{c[0]}:ih*{c[1]}," if c else ""
        mi = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1," if k > 1.8 else ""
        fil.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{k},{z}{mi}fps=30,scale=1920:1080:flags=lanczos,setsar=1{',' + ex if ex else ''}[s{i}]"); et += f"[s{i}]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ent, "-filter_complex", ";".join(fil) + f";{et}concat=n={len(segs)}:v=1[v]", "-map", "[v]", "-an",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", f"medios/_n{n}.mp4"], check=True)
    os.replace(f"medios/_n{n}.mp4", f"medios/scene-{n}.mp4"); print(n, "ok")
CT, CC = (0, .08, .66), (0, .10, .86)          # recortes que dejan fuera la garra roja, la etiqueta y la barra del cine
arma("014", [(o("014"), 0, 1.6, 1, None, ""), (o("013"), 2.9, 4.6, 2.7, None, "eq=gamma=1.35:contrast=1.12")])
arma("098", [(o("098"), 0, 4.3, 1, None, ""), (K("casaC"), 2.2, 3.7, 1, CC, ""), (K("casaB"), 2.2, 3.4, 1, CT, "eq=gamma=1.15"),
             (K("casaA"), 0.2, 1.2, 1, CT, ""), (K("casaC"), 13.4, 15.4, 1, CC, "")])
arma("101", [(K("casaC"), 36.2, 37.9, 1.7, (.06, .12, .8), ""), (K("casaC"), 39.2, 41.2, 1.5, (.06, .12, .8), "")])
arma("102", [(o("102"), 0, 2.3, 1, None, ""), (K("casaC"), 30.5, 33.2, 1.45, CC, "")])
arma("133", [(K("kinoB"), 43, 47.4, 1, None, "eq=gamma=1.3")])
arma("134", [(K("kinoB"), 25.3, 34.9, 1, None, "eq=gamma=1.35")])
arma("138", [(K("kinoB"), 18.0, 25.3, 1, None, "eq=gamma=1.3")])
arma("135", [(o("135"), 1.95, 4.25, 2.5, (.28, .15, .625), "")])
arma("136", [(o("136"), 2.6, 5.7, 2.0, None, "")])
arma("137", [(o("135"), 0, 1.15, 2.9, None, "")])
arma("085", [(o("085"), 0, 30, 1, None, "eq=gamma=1.3")])
