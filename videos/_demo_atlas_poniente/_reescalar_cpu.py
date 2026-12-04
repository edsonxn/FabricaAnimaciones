# -*- coding: utf-8 -*-
"""Reescalado ×4 (Real-ESRGAN x4plus) de los mapas M de la demo, en CPU (3-dic-2026): la cola de GPU (turno.py) estaba
detrás de dos `seleccionar` de otras sesiones; la red y el método son los de nucleo/atlas3d/reescalar.py, solo cambia el
dispositivo (float32, mosaicos de 192). ~2-4 min por mapa de 1024 px.

  python videos/_demo_atlas_poniente/_reescalar_cpu.py poniente minas_1 minas_2 ocaso
"""
import os
import sys
import time

import cv2
import numpy as np
import torch

sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo\atlas3d")
import reescalar as RE  # noqa: E402

MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mapas")


@torch.no_grad()
def x4(im, m, mos=192, margen=16):
    h, w = im.shape[:2]
    x = torch.from_numpy(im[..., ::-1].copy()).permute(2, 0, 1).float().div(255)[None]
    out = torch.zeros(1, 3, h * 4, w * 4)
    for y0 in range(0, h, mos):
        for x0 in range(0, w, mos):
            ya, yb = max(y0 - margen, 0), min(y0 + mos + margen, h)
            xa, xb = max(x0 - margen, 0), min(x0 + mos + margen, w)
            r = m(x[..., ya:yb, xa:xb])
            y1, x1 = min(y0 + mos, h), min(x0 + mos, w)
            out[..., y0 * 4:y1 * 4, x0 * 4:x1 * 4] = r[..., (y0 - ya) * 4:(y1 - ya) * 4, (x0 - xa) * 4:(x1 - xa) * 4]
    o = out[0].clamp(0, 1).mul(255).byte().permute(1, 2, 0).numpy()[..., ::-1]
    return np.ascontiguousarray(o)


if __name__ == "__main__":
    torch.set_num_threads(6)
    m = RE.RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
    sd = torch.load(RE.PESOS, map_location="cpu", weights_only=True)
    m.load_state_dict(sd.get("params_ema", sd.get("params", sd)), strict=True)
    m.eval()
    for n in sys.argv[1:]:
        t = time.time()
        sal = os.path.join(MAP, f"{n}_4k.jpg")
        if os.path.exists(sal):
            print("ya existe", sal); continue
        im = cv2.imread(os.path.join(MAP, f"{n}.jpg"))
        o = x4(im, m)
        if o.shape[1] != 4096:
            o = cv2.resize(o, (4096, round(4096 * o.shape[0] / o.shape[1])), interpolation=cv2.INTER_AREA)
        base = cv2.resize(im, (o.shape[1], o.shape[0]), interpolation=cv2.INTER_LANCZOS4)
        o = cv2.addWeighted(o, .8, base, .2, 0)
        cv2.imwrite(sal, o, [cv2.IMWRITE_JPEG_QUALITY, 93])
        print(sal, o.shape, round(time.time() - t), "s", flush=True)
    print("LISTO")
