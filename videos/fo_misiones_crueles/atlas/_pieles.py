"""31-dic (revisor): pieles de necrófago para la secta. Jason = la MISMA cara y manos del juego teñidas al verde-amarillo de jasonbrightskin.dds (su piel brilla)."""
import cv2, numpy as np
K = "../../_kit_atlas3d/bethesda_crudo/fo/textures/characters/ghoul/"
for n, s in (("headhuman", "jason_cara"), ("handmale", "jason_mano")):
    a = cv2.imread(K + n + ".png").astype(np.float32); L = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); L = np.clip((L - 18) * 1.75, 0, 255)
    cv2.imwrite(f"texturas/{s}.png", np.clip(np.dstack([L * .60, L * .99, L * .95]), 0, 255).astype(np.uint8))
