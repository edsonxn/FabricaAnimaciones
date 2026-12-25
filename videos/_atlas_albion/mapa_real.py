# Mapa del mundo ORIGINAL (textura plana 512×1024 del juego) -> tablero de la toma. python mapa_real.py recorta | (reescalar.py) | python mapa_real.py rotula
# El recorte y lo reescalado viven fuera de git, en modelos/ (C:/FabricaPesados/albion).
import cv2, json, os, sys
import numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); B = "C:/FabricaPesados/albion/"
if sys.argv[1] == "recorta":
    im = Image.open(B + "tex/worldmap_upscaled_Texture2D.png").convert("RGB").crop((0, 0, 512, 563)); im.save(B + "mapa_recorte.png")
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2HSV); h, s, v = a[..., 0], a[..., 1], a[..., 2]
    tierra = cv2.morphologyEx((~((h > 80) & (h < 118) & (v < 84)) & (v > 34)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, L, st, _ = cv2.connectedComponentsWithStats(tierra)
    k = 1 + np.argmax([st[i, 4] if st[i, 1] < 200 and st[i, 1] + st[i, 3] < 400 else 0 for i in range(1, n)]); m = (L == k).astype(np.uint8); c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0]
    n = 260; c = c[np.linspace(0, len(c) - 1, n, endpoint=False).astype(int)]; json.dump([[round(x / 512, 4), round(y / 563, 4)] for x, y in c.tolist()], open(A + "/mapas/costa_real.json", "w"))
    est = (((h > 8) & (h < 24) & (s > 90) & (v > 120)) & (m > 0)).astype(np.float32); den = cv2.blur(est, (91, 91), borderType=cv2.BORDER_CONSTANT); den[:110] = 0; den[-1:] = 0; den[:, :90] = 0; den[:, -90:] = 0
    y, x = np.unravel_index(np.argmax(den), den.shape); print("tierra", st[k].tolist(), "estepa", x, y, "u,v", round(x / 512, 4), round(y / 563, 4), "densidad", round(float(den.max()), 2))
    q = np.array(im)[..., ::-1].copy(); cv2.polylines(q, [c.astype(np.int32)], True, (40, 70, 255), 1); cv2.circle(q, (int(x), int(y)), 45, (255, 255, 255), 1); cv2.imwrite(A + "/previews/_mapa.jpg", q)
else:
    Image.open(B + "mapa_4k.png").convert("RGB").save(B + "mapa_real.jpg", quality=92)      # el letrero va en la escena, no pintado en el mapa
