"""Prueba rápida de las hojas y del motor 2.5D sin timeline: python _prueba_hojas.py"""
import sys, time; sys.path.insert(0, "../../../nucleo"); sys.path.insert(0, ".")
import numpy as np, cv2
import acuarela as A
import acuarela25d as D
import piezas_palomita as P
hs = dict(fondo=D.Hoja("fondo", P.fondo_cocina), olla=D.Hoja("olla", P.olla), grano=D.Hoja("grano", P.grano),
          ci=D.Hoja("ci", lambda im, t: P.cascara(im, t, -1), ancla=(P.CX, P.CY)), cd=D.Hoja("cd", lambda im, t: P.cascara(im, t, 1), ancla=(P.CX, P.CY)),
          endo=D.Hoja("endo", P.endospermo), germ=D.Hoja("germ", P.germen), pal=D.Hoja("pal", P.palomita),
          gota=D.Hoja("gota", P.gota_agua), borde=D.Hoja("borde", P.borde_olla))
ims = []
t0 = time.time()
for i, (cam, poses) in enumerate([
    (D.Camara((0, -150, -1400), (0, 0, 0), apertura=8, bruma=(1500, 4000, P.PAPEL_COL, 0.5)),
     [hs["fondo"].en(0, -200, 3000, 3.2, sombra=0), hs["olla"].en(0, 0, 600, 1.4, sombra=0, rx=-20)] +
     [hs["grano"].en(x, y, z, 0.5, rz=r, ry=ry) for x, y, z, r, ry in [(-500, 150, 300, 20, 0), (380, 200, 200, -30, 20), (-150, 260, -300, 60, 0), (0, 40, 0, 5, 25), (600, -20, 500, -10, 0), (260, 360, -600, 40, 0)]] +
     [hs["borde"].en(0, 140, -500, 1.0, sombra=0)]),
    (D.Camara((-700, -200, -1100), (0, 0, 0), apertura=6),
     [hs["ci"].en(0, 0, -160, 1.4, ry=-50, grosor=14), hs["cd"].en(0, 0, -150, 1.4, grosor=14), hs["endo"].en(0, 0, 0, 1.4),
      hs["germ"].en(0, 0, 80, 1.4), hs["gota"].en(-40, -40, -40, 1.2), hs["gota"].en(50, 60, -20, 0.9)]),
    (D.Camara((0, 0, -1400), (0, 0, 0)), [hs["pal"].en(0, 0, 0, 1.6, ry=25, grosor=20)]),
]):
    luz = D.Luz(focos=[((0, 500, -200), (1.0, 0.55, 0.2), 0.7, 900)])
    im = D.componer(0.3, poses, cam, fondo=P.PAPEL_COL, luz=luz)
    A.terminar(im, 0.3)
    ims.append(cv2.resize((np.clip(im, 0, 1)[..., ::-1] * 255).astype(np.uint8), (640, 360), interpolation=cv2.INTER_AREA))
print(f"{(time.time() - t0) / 3:.2f} s/cuadro (con pintado de hojas)")
cv2.imwrite("previews/prueba_hojas.jpg", np.hstack(ims))
