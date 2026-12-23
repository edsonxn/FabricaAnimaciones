# -*- coding: utf-8 -*-
"""Toma YA renderizada + sus letreros, en movimiento:  python _capa_video.py P8C [P4E …]  → previews/<toma>_capa.jpg (16 cuadros)"""
import sys; sys.path[:0] = ['.', '../../nucleo']
import efectos as e, cv2, numpy as np
for T in sys.argv[1:]:
    ini = [t for t in e.TOMAS if t['nombre'].endswith(' ' + T)][0]['de']; v = cv2.VideoCapture(f'atlas/render/{T}.mp4'); fps = v.get(5); D = v.get(7) / fps; cel = []
    print(T, 'de', ini, 'dura', round(D, 2), [(round(d['en'] - ini, 2), round(d['dur'], 2), d.get('nombre')) for d in e.CAPAS if ini - .1 <= d['en'] < ini + D])
    for k in range(16):
        t = min(D - .05, .1 + k * (D - .2) / 15); v.set(1, int(t * fps)); im = v.read()[1].astype(float)
        for d in e.CAPAS:
            if d['en'] <= ini + t < d['en'] + d['dur']:
                c = d['fn'](ini + t - d['en'], d['dur'], []); a = c[..., 3:] / 255.; im = im * (1 - a) + c[..., :3] * a
        im = cv2.resize(im.astype(np.uint8), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (8, 350), 0, .6, (0, 255, 255), 2); cel.append(im)
    cv2.imwrite(f'previews/{T.lower()}_capa.jpg', np.vstack([np.hstack(cel[i:i + 4]) for i in range(0, 16, 4)]))
