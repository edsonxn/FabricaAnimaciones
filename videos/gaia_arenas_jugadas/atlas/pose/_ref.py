"""Máscaras del cuadro del juego para blender_afina.py: peste (GM), válido sin HUD (V), bordes (GB), a 480x270."""
import sys, cv2, numpy as np
sys.path.insert(0, '.')
import ajusta as AJ
cuadro, sal = sys.argv[1:3]
GM = AJ.mascara_juego(cuadro); V = AJ.valido()
g = cv2.resize(cv2.imread(cuadro), (480, 270), interpolation=cv2.INTER_AREA).mean(2).astype(np.float32) / 255
gx = cv2.Sobel(g, cv2.CV_32F, 1, 0); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1)
GB = cv2.GaussianBlur(np.hypot(gx, gy), (0, 0), 1.5)
np.savez(sal, GM=GM, V=V, GB=GB); print(GM.shape, V.mean(), GM.mean())
