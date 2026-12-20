# -*- coding: utf-8 -*-
"""Vuelo 16 de Starship — kit LÍNEA 3D + video real. Todo el cuadro se dibuja en función del tiempo global (`cuadro(t)`)
con planos encadenados por fundidos cortos. Piezas comunes en comun.py; planos PRE-vuelo en planos_pre.py; los del vuelo
(ascenso, propulsor, órbita, reentrada, capturas) en planos_post.py cuando exista la retransmisión."""
import numpy as np

from comun import TL, TOTAL, pr, smooth, L3, Cam, a_img
import planos_pre as PP
import planos_previa as PV

try:
    import planos_post as PQ
except ImportError:
    PQ = None


def _negro(t):
    return L3(Cam((0, -10, 0), (0, 0, 0)))


def _planos():
    p = PP.PLANOS() + PV.PLANOS()
    if PQ is not None:
        p += PQ.PLANOS()
    p = sorted(p, key=lambda x: x[0])
    if p[0][0] > 0:
        p.insert(0, (0.0, p[0][1]))
    return p


PLANOS = _planos()
FUNDIDO = 0.3


def cuadro(t):
    idx = max(i for i, (t0, _) in enumerate(PLANOS) if t >= t0 or i == 0)
    img = a_img(PLANOS[idx][1](t), t)
    if idx > 0 and t < PLANOS[idx][0] + FUNDIDO:
        u = smooth(pr(t, PLANOS[idx][0], PLANOS[idx][0] + FUNDIDO))
        prev = a_img(PLANOS[idx - 1][1](t), t)
        img = prev * (1 - u) + img * u
    img = img * smooth(pr(t, 0.0, 0.4))
    img = img * (1.0 - smooth(pr(t, TOTAL - 0.6, TOTAL - 0.02)))
    return np.asarray(img, np.float32)


def eventos_sfx():
    v = []
    for m in (PP, PV, PQ):
        if m is not None and hasattr(m, "sfx"):
            v += m.sfx()
    return sorted(v)


try:
    from escena_base import Escena  # noqa: E402

    class Mundo(Escena):
        def preparar(self):
            for t, nom, vol, pan, dur in eventos_sfx():
                if self.t0 <= t < self.t1 or (self.idx == 0 and t < self.t0):
                    kw = {"dur": dur} if dur else {}
                    self.ev(t, nom, vol, pan, **kw)

        def render(self, lz, t):
            return cuadro(t)

    CLASES = {e["id"]: Mundo for e in TL["escenas"]}
except Exception:
    CLASES = {}
