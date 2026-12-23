"""Tira de movimiento (§R75): python _tira.py nombre t0 t1 [n] → previews/movimiento_<nombre>.jpg (n cuadros seguidos, 2 filas)."""
import sys; sys.path.insert(0, "../../../nucleo")
import numpy as np, cv2
import escenas
n = int(sys.argv[4]) if len(sys.argv) > 4 else 8
ts = np.linspace(float(sys.argv[2]), float(sys.argv[3]), n)
ims = []
for t in ts:
    im = cv2.resize((np.clip(escenas.cuadro(t), 0, 1)[..., ::-1] * 255).astype(np.uint8), (480, 270), interpolation=cv2.INTER_AREA)
    cv2.putText(im, f"{t:.2f}", (6, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2); ims.append(im)
h = n // 2
cv2.imwrite(f"previews/movimiento_{sys.argv[1]}.jpg", np.vstack([np.hstack(ims[:h]), np.hstack(ims[h:2 * h])]), [cv2.IMWRITE_JPEG_QUALITY, 85])
