"""python _contacto.py clip paso [t0 t1] -> previews/k_<clip>.jpg (cuadros 320x180 con su segundo)"""
import sys, cv2, numpy as np
nom, paso = sys.argv[1], float(sys.argv[2])
cap = cv2.VideoCapture(f"clips/{nom}.mp4"); fps = cap.get(cv2.CAP_PROP_FPS); n = cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps
t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0; t1 = float(sys.argv[4]) if len(sys.argv) > 4 else n
cel = []
for t in np.arange(t0, t1, paso):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, im = cap.read()
    if not ok: break
    im = cv2.resize(im, (320, 180)); cv2.putText(im, f"{t:.0f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 220, 255), 2); cel.append(im)
cols = 6
while len(cel) % cols: cel.append(np.zeros_like(cel[0]))
cv2.imwrite(f"previews/k_{nom}.jpg", np.vstack([np.hstack(cel[i:i + cols]) for i in range(0, len(cel), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(nom, len(cel))
