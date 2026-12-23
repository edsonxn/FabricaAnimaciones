# -*- coding: utf-8 -*-
"""Íconos oficiales de los premios ×4 (Real-ESRGAN) → pegatinas/o_<ícono>.png; fx_comun.pil los prefiere. Dentro de turno.py."""
import json, os, sys
import cv2
D = os.path.dirname(os.path.abspath(__file__)); N = os.path.join(D, "..", "..", "nucleo")
sys.path[:0] = [N, os.path.join(N, "atlas3d")]
import reescalar as R
m = R.red()
for ic in set(json.load(open(os.path.join(D, "_iconos.json"))).values()) | {"inv_letter_15", "inv_misc_pelt_wolf_01", "inv_feather_04", "inv_fishingpole_01"}:
    sal = os.path.join(D, "pegatinas", f"o_{ic}.png")
    if not os.path.exists(sal):
        cv2.imwrite(sal, cv2.resize(R.x4(cv2.imread(os.path.join(N, "datos", "iconos_wow", ic + ".jpg")), m), (320, 320), interpolation=cv2.INTER_AREA)); print(sal)
