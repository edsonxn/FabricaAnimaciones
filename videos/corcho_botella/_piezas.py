"""Hoja de piezas sueltas: python _piezas.py → previews/piezas_N.jpg"""
import sys, time; sys.path.insert(0, "../../nucleo")
import numpy as np, cv2
import acuarela as A, piezas_corcho as P, utiles as Q
P.HO.update(Q.U)
def sobre(h, t=0.3):
    im = np.ones((A.H, A.W, 3), np.float32) * np.float32([.93, .84, .68]); C, Al, (x, y) = h.textura(t)
    R = im[y:y + Al.shape[0], x:x + Al.shape[1]]; R *= 1 - Al; R += C; return im
def ad(**k):
    return P.D.Hoja("ad%s" % len(k), lambda im, t: P.adulto(im, 960, 640, 2.4, t, **k), viva=True)
L = [P.HO[k] for k in sys.argv[1:]] if len(sys.argv) > 1 else [v for v in P.HO.values()] + [ad(quien="tio"), ad(quien="tio", mechon=1, cara="susto", boca="o"),
     ad(quien="tia", boca="abierta", cara="feliz", gorro=False), ad(quien="bodega", careta=True, piernas=False, gorro=False),
     ad(quien="tio", manos=[(800, 560), (1130, 520)], cierra=(1, 1), gorro=True, cara="feliz"), P.placa(["40 KM/H"], 90, P.ROJO), P.letra("−89 °C", 180, P.HIELO), P.kuri_h("feliz")]
ims = []
for h in L:
    ims.append(cv2.resize((np.clip(sobre(h), 0, 1)[..., ::-1] * 255).astype(np.uint8), (480, 270), interpolation=cv2.INTER_AREA))
while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
f = [np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]
for n in range(0, len(f), 6): cv2.imwrite(f"previews/piezas_{n // 6}.jpg", np.vstack(f[n:n + 6]), [1, 85])
