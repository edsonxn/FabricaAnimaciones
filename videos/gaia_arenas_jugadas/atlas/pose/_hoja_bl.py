import cv2, numpy as np, glob, sys
pref, cuadro, sal = sys.argv[1:4]
g = cv2.resize(cv2.imread(cuadro), (640, 360))
fs = sorted(glob.glob(pref + '_*.jpg')); rows = []
for i, f in enumerate(fs):
    b = cv2.resize(cv2.imread(f), (640, 360)); m = cv2.addWeighted(g, .5, b, .5, 0)
    cv2.putText(m, str(i), (8, 30), 0, 1, (0, 255, 255), 2)
    rows.append(np.hstack([b, m]))
cv2.imwrite(sal, np.vstack([np.hstack([g, g])] + rows) if len(rows) < 3 else np.vstack(rows))
