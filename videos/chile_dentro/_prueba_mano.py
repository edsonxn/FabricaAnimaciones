import sys; sys.path.insert(0, "../../nucleo")
import numpy as np, cv2, math
import acuarela as A
from piezas_chile import mano, chile_x, jalapeno, llamas
print(A.W, A.H)
im = np.empty((A.H, A.W, 3), np.float32); im[:] = A.rgb("f6ecd9")
for k, c in enumerate((0, 0.35, 0.7, 1.0)):
    mano(im, 160 + k * 430, 260, -0.3, 3.4, 0.0, cierra=c, seed=7000 + k * 50)
def sost(im2):
    chile_x(im2, 1100 + 60, 760 - 10, 2.6, 0.0, rot=-0.3)
mano(im, 1000, 790, -0.3, 3.4, 0.0, cierra=0.62, antes=sost)
mano(im, 380, 800, math.pi - 0.3, 3.4, 0.0, cierra=0.0, lado=-1)
jalapeno(im, 1650, 700, 2.4, 0.0)
llamas(im, 1650, 1000, 1.6, 0.3)
A.terminar(im, 0.0)
cv2.imwrite("previews/prueba_mano.jpg", (np.clip(im, 0, 1)[..., ::-1] * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 85])
