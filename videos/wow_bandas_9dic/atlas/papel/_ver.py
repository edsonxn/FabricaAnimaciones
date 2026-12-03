import json, cv2, numpy as np, sys
R = json.load(open('mapas/_rects.json', encoding='utf-8')); Z = json.load(open('atlas/papel/zonas.json', encoding='utf-8'))
filas = []
for n in sys.argv[1].split(','):
    im = cv2.imread(f'atlas/papel/{n}_papel.jpg'); h, w = im.shape[:2]; k = 1200 / w
    im = cv2.resize(im, (1200, int(h * k))); (X0, Y0), (X1, Y1) = R[n]['rect']
    for z, d in Z.items():
        p = np.array([[(x - X0) / (X1 - X0) * 1200, (y - Y0) / (Y1 - Y0) * im.shape[0]] for x, y in d['lienzo']], np.int32)
        cv2.polylines(im, [p], True, (0, 0, 255), 2); c = p.mean(0).astype(int)
        cv2.putText(im, z, tuple(c), cv2.FONT_HERSHEY_SIMPLEX, .5, (255, 255, 255), 2)
    filas.append(im)
cv2.imwrite('atlas/render/_revision_2dic/_v.jpg', np.vstack(filas))
