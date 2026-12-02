# -*- coding: utf-8 -*-
"""Reescala ×4 un mapa del juego con Real-ESRGAN x4plus (GPU) para que la maqueta 3D se vea nítida de cerca (2-dic-2026).

  python nucleo/atlas3d/reescalar.py <mapa.jpg> <salida.jpg> [--lado 4096]
Pesos: E:/FabricaAnimaciones/modelos_ia/realesrgan/RealESRGAN_x4plus.pth (github.com/xinntao/Real-ESRGAN v0.1.0), cargados
con weights_only=True. Trabaja por mosaicos con margen para no llenar los 8 GB de la RTX 4060.
"""
import sys

import cv2
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


class RDB(nn.Module):   # misma arquitectura que basicsr.archs.rrdbnet_arch (basicsr no importa con torchvision nuevo)
    def __init__(s, nf=64, gc=32):
        super().__init__()
        s.conv1, s.conv2 = nn.Conv2d(nf, gc, 3, 1, 1), nn.Conv2d(nf + gc, gc, 3, 1, 1)
        s.conv3, s.conv4 = nn.Conv2d(nf + 2 * gc, gc, 3, 1, 1), nn.Conv2d(nf + 3 * gc, gc, 3, 1, 1)
        s.conv5, s.lrelu = nn.Conv2d(nf + 4 * gc, nf, 3, 1, 1), nn.LeakyReLU(.2, True)

    def forward(s, x):
        x1 = s.lrelu(s.conv1(x)); x2 = s.lrelu(s.conv2(torch.cat((x, x1), 1)))
        x3 = s.lrelu(s.conv3(torch.cat((x, x1, x2), 1))); x4 = s.lrelu(s.conv4(torch.cat((x, x1, x2, x3), 1)))
        return s.conv5(torch.cat((x, x1, x2, x3, x4), 1)) * .2 + x


class RRDB(nn.Module):
    def __init__(s, nf, gc):
        super().__init__(); s.rdb1, s.rdb2, s.rdb3 = RDB(nf, gc), RDB(nf, gc), RDB(nf, gc)

    def forward(s, x):
        return s.rdb3(s.rdb2(s.rdb1(x))) * .2 + x


class RRDBNet(nn.Module):
    def __init__(s, num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4):
        super().__init__()
        s.conv_first = nn.Conv2d(num_in_ch, num_feat, 3, 1, 1)
        s.body = nn.Sequential(*[RRDB(num_feat, num_grow_ch) for _ in range(num_block)])
        s.conv_body = nn.Conv2d(num_feat, num_feat, 3, 1, 1)
        s.conv_up1, s.conv_up2 = nn.Conv2d(num_feat, num_feat, 3, 1, 1), nn.Conv2d(num_feat, num_feat, 3, 1, 1)
        s.conv_hr, s.conv_last = nn.Conv2d(num_feat, num_feat, 3, 1, 1), nn.Conv2d(num_feat, num_out_ch, 3, 1, 1)
        s.lrelu = nn.LeakyReLU(.2, True)

    def forward(s, x):
        f = s.conv_first(x); f = f + s.conv_body(s.body(f))
        f = s.lrelu(s.conv_up1(F.interpolate(f, scale_factor=2, mode="nearest")))
        f = s.lrelu(s.conv_up2(F.interpolate(f, scale_factor=2, mode="nearest")))
        return s.conv_last(s.lrelu(s.conv_hr(f)))

PESOS = r"E:\FabricaAnimaciones\modelos_ia\realesrgan\RealESRGAN_x4plus.pth"


def red():
    m = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
    sd = torch.load(PESOS, map_location="cpu", weights_only=True)
    m.load_state_dict(sd.get("params_ema", sd.get("params", sd)), strict=True)
    return m.eval().half().cuda()


@torch.no_grad()
def x4(im, m, mos=256, margen=16):
    h, w = im.shape[:2]
    x = torch.from_numpy(im[..., ::-1].copy()).permute(2, 0, 1).float().div(255)[None].half().cuda()
    out = torch.zeros(1, 3, h * 4, w * 4, dtype=torch.half, device="cuda")
    for y0 in range(0, h, mos):
        for x0 in range(0, w, mos):
            ya, yb = max(y0 - margen, 0), min(y0 + mos + margen, h)
            xa, xb = max(x0 - margen, 0), min(x0 + mos + margen, w)
            r = m(x[..., ya:yb, xa:xb])
            y1, x1 = min(y0 + mos, h), min(x0 + mos, w)
            out[..., y0 * 4:y1 * 4, x0 * 4:x1 * 4] = r[..., (y0 - ya) * 4:(y1 - ya) * 4, (x0 - xa) * 4:(x1 - xa) * 4]
    o = out[0].clamp(0, 1).mul(255).byte().permute(1, 2, 0).cpu().numpy()[..., ::-1]
    return np.ascontiguousarray(o)


if __name__ == "__main__":
    a = sys.argv[1:]
    lado = 4096
    if "--lado" in a:
        i = a.index("--lado"); lado = int(a[i + 1]); del a[i:i + 2]
    im = cv2.imread(a[0])
    o = x4(im, red())
    if o.shape[1] != lado:
        o = cv2.resize(o, (lado, round(lado * o.shape[0] / o.shape[1])), interpolation=cv2.INTER_AREA)
    # un toque del original reescalado suave para no perder la textura pintada (ESRGAN alisa el trazo)
    base = cv2.resize(im, (o.shape[1], o.shape[0]), interpolation=cv2.INTER_LANCZOS4)
    o = cv2.addWeighted(o, .8, base, .2, 0)
    cv2.imwrite(a[1], o, [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(a[1], o.shape)
