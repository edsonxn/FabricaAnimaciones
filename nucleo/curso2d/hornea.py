# -*- coding: utf-8 -*-
"""Imagen + sonido → MASTER de una o varias piezas del curso, de corrido. SOLO dentro de nucleo/atlas3d/turno.py.
  python nucleo/curso2d/hornea.py curso_pizarra curso_kurz        3 ventanas por procesador (0,2-0,4 s por cuadro)
  python nucleo/curso2d/hornea.py --gpu curso_recortes            1 ventana por tarjeta (recortes por procesador tarda 5 s por cuadro)
Si se corta, volver a lanzarlo: sigue desde el último tramo completo."""
import os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A))
gpu = "--gpu" in sys.argv; vs = [x for x in sys.argv[1:] if not x.startswith("--")]; mal = []
for v in vs:
    q = os.path.join(R, "videos", v); mu = os.path.join(q, "salida", v + "_mudo.mp4"); fu = [os.path.join(q, "escena.js"), os.path.join(q, "timeline.json"), os.path.join(A, "lib.js"), os.path.join(A, "estilo_" + v[6:] + ".js")]
    if not (os.path.isfile(mu) and os.path.getmtime(mu) > max(os.path.getmtime(x) for x in fu if os.path.isfile(x))):  # ya está al día: solo se vuelve a juntar el sonido
        if subprocess.run([sys.executable, os.path.join(A, "pinta.py"), v, "--video", "--n", "1" if gpu else "3"] + (["--gpu"] if gpu else []), cwd=R).returncode: mal.append(v); continue
    if os.path.isfile(os.path.join(R, "videos", v, "audio", "final.wav")): subprocess.run([sys.executable, os.path.join(A, "pinta.py"), v, "--master"], cwd=R, check=True)
if mal: sys.exit("fallaron: " + " ".join(mal))
