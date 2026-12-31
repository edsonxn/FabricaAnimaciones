# -*- coding: utf-8 -*-
"""Los dos lados de la boca de la cueva: python sets5.py → set/labio_cueva.glb (anexo de «cubierta», «obra» y «camarote»). La pared se cortaba a plomo contra el cielo, como telón; ahora termina en roca quebrada."""
import io, math, numpy as np
from PIL import Image
from sets1 import nuevo, malla_reja, roca_grande, BOCA, A
from recorta_wmo import leer
j, B = leer(f"{A}/set/barco.glb"); m = next(m for m in j["materials"] if m.get("name") == "roca_cueva"); w = j["bufferViews"][j["images"][j["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]["bufferView"]]; o = w.get("byteOffset", 0)
s, v = nuevo(); t = s.textura(Image.open(io.BytesIO(B[o:o + w["byteLength"]])).convert("RGB"), "roca_labio", .95); r = np.random.default_rng(8)
def ruido(y, k): return sum(a * np.sin(y * f + p) for a, f, p in zip((3.4, 2.2, .9, .35), (.045, .11, .23, .53), r.uniform(0, 6.28, 4))) + r.normal(0, .14, len(y)) * k
# el radio de la pared en cada orilla, para que el labio nazca pegado a ella
pr = [q for z in j["meshes"] for q in z["primitives"] if j["materials"][q["material"]].get("name") == "roca_cueva"]; W_ = []
for q in pr: k = j["accessors"][q["attributes"]["POSITION"]]; b = j["bufferViews"][k["bufferView"]]; W_.append(np.frombuffer(B, np.float32, k["count"] * 3, b.get("byteOffset", 0) + k.get("byteOffset", 0)).reshape(-1, 3))
W_ = np.concatenate(W_); wa = np.degrees(np.arctan2(W_[:, 2] - 16, W_[:, 0] - 13)); wr = np.hypot(W_[:, 0] - 13, W_[:, 2] - 16)
def pared(g, Y): z = abs((wa - g + 180) % 360 - 180) < 1.2; k = np.argsort(W_[z, 1]); return np.interp(Y, W_[z, 1][k], wr[z][k])
Y = np.linspace(-34, 130, 84)
for lado in (-1, 1):
    filo = 5.5 + ruido(Y, 1) + 5 * np.clip((Y - 18) / 60, 0, 1) + 5 * np.clip((-Y) / 30, 0, 1); C = np.linspace(0, 1, 9)      # grados que entra la roca en la boca, a cada altura
    g = np.radians(BOCA[0] + lado * (BOCA[1] + 5 - C[None] * (5 + filo[:, None]))); R = pared(BOCA[0] + lado * (BOCA[1] + 4.5), Y)[:, None] - 1.5 + 8 * C[None] ** 2 + 1.6 * np.sin(Y[:, None] * .3 + C[None] * 7) * (C[None] + .2) + r.normal(0, .35, (len(Y), 9))
    P = np.stack([13 + np.cos(g) * R, np.repeat(Y[:, None], 9, 1), 16 + np.sin(g) * R], -1); print(lado, R[::12, 0].round(0)); malla_reja(s, P, np.stack([g * 132 / 88, P[..., 1] / 88], -1), t, "labio_cueva", afuera=lado > 0)
[q.__setitem__("doubleSided", True) for q in s.J["materials"]]; v.cierra(); s.guarda(A + "/set/labio_cueva.glb")
