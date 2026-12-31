# -*- coding: utf-8 -*-
"""El pañuelo extendido entre las dos manos (triángulo de 36 cm) y las dos puntas del nudo: python panuelo_abierto.py → set/panuelo_abierto.glb, set/panuelo_puntas.glb
Origen = en medio del borde de arriba; x = frente (hacia afuera de la cara), y arriba, z de mano a mano."""
from utileria4 import *
def hoja(s, mt, P, nom):
    U = np.zeros(P.shape[:2] + (2,)); a, b = P.shape[:2]; U[..., 0] = np.linspace(0, 1, a)[:, None]; U[..., 1] = np.linspace(0, .9, b)[None]
    malla_reja(s, P, U, mt, nom); malla_reja(s, P - np.array((.004, 0, 0)), U, mt, nom + "_rev", True)
s, v = nuevo(); mt = s.textura(rojo(), "panuelo", .95); A_, F = 40, 18; u = np.linspace(-1, 1, A_)[:, None]; k = np.linspace(0, 1, F)[None]
an = .18 * (1 - k * .93); z = u * an; y = -.27 * k - .022 * (1 - u ** 2) * (1 - k); x = .035 * (1 - u ** 2) + .012 * np.sin(u * 7 + k * 3) * (.3 + k) + .018 * k
hoja(s, mt, np.stack([x + 0 * z, y + 0 * z, z], -1), "tela"); s.guarda(A + "/set/panuelo_abierto.glb")
s, v = nuevo(); mt = s.textura(rojo(), "panuelo", .95); A_, F = 10, 14; u = np.linspace(-1, 1, A_)[:, None]; k = np.linspace(0, 1, F)[None]
for q in (-1, 1):
    w = .012 + .030 * np.sin(k * 2.6); hoja(s, mt, np.stack([-.02 - .05 * k + .008 * np.sin(k * 6 + q) + 0 * u, -.15 * k ** 1.1 - .02 * u * k * q, q * (.012 + .075 * k) + u * w], -1), "punta%d" % (q > 0))
s.guarda(A + "/set/panuelo_puntas.glb")
