# -*- coding: utf-8 -*-
"""31-dic (revisor): securitron.glb traía la pantalla del policía TIRADA en el piso (su .nif va colgado de un hueso) y tapada con el vidrio. → securitron_poli.glb: la cara del policía del juego (police_neutral), encendida, pegada al tubo del pecho. CPU."""
import io, json, os, struct, numpy as np, trimesh
from PIL import Image
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit_atlas3d"); F = K + "/modelos_fo/securitron.glb"
s = trimesh.load(F, process=False, force="scene"); Mt, g = s.graph["nvsecuritron_000"]; ge = s.geometry[g]; V = trimesh.transform_points(ge.vertices, Mt); T = V[ge.faces]
T = T[(abs(T[:, :, 0]).min(1) < 20) & (T[:, :, 1].max(1) > 112) & (T[:, :, 1].min(1) < 152) & (T[:, :, 2].min(1) < -15)]
def fondo(x, y):                                            # z del tubo en (x, y), visto de frente (-z)
    a, b, c = T[:, 0], T[:, 1], T[:, 2]; d = (b[:, 1] - c[:, 1]) * (a[:, 0] - c[:, 0]) + (c[:, 0] - b[:, 0]) * (a[:, 1] - c[:, 1]); d = np.where(abs(d) < 1e-9, 1e-9, d)
    l0 = ((b[:, 1] - c[:, 1]) * (x - c[:, 0]) + (c[:, 0] - b[:, 0]) * (y - c[:, 1])) / d; l1 = ((c[:, 1] - a[:, 1]) * (x - c[:, 0]) + (a[:, 0] - c[:, 0]) * (y - c[:, 1])) / d; l2 = 1 - l0 - l1
    o = (l0 >= -1e-4) & (l1 >= -1e-4) & (l2 >= -1e-4); z = l0 * a[:, 2] + l1 * b[:, 2] + l2 * c[:, 2]; return z[o].min() if o.any() else 0
CX, CY, RX, RY = 0, 132.7, 17.6, 13.4; NA, NR = 48, 14; perfil = {}
P, U = [], []
for i in range(NR + 1):
    for j in range(NA):
        a = 2 * np.pi * j / NA; c, s_ = np.cos(a), np.sin(a); k = (abs(c) ** 4.2 + abs(s_) ** 4.2) ** (-1 / 4.2) * i / NR; x, y = CX + RX * k * c, CY + RY * k * s_
        zc = fondo(0, y); z = fondo(x, y); z = zc if z < zc - .9 else z; P.append((x, y, z - .35)); U.append((.5 - (x - CX) / 36.6, .5 - (y - CY) / 28.6))
I = []
for i in range(NR):
    for j in range(NA): a, b = i * NA + j, i * NA + (j + 1) % NA; c, d = a + NA, b + NA; I += [a, b, c, b, d, c]
P, U, I = np.array(P, "<f4"), np.array(U, "<f4"), np.array(I, "<u2"); n = np.cross(P[I[1::3]] - P[I[0::3]], P[I[2::3]] - P[I[0::3]]); print("normal z media", n[:, 2].mean())
if n[:, 2].mean() > 0: I = I.reshape(-1, 3)[:, ::-1].reshape(-1)
Nn = np.tile(np.array([0, 0, -1], "<f4"), (len(P), 1))
im = Image.open(K + "/bethesda_crudo/fo/textures/creatures/securitron/police_neutral.png").convert("RGB").resize((512, 512), Image.LANCZOS); a = np.asarray(im, float) / 255
a = np.clip((a - .10) * 1.75, 0, 1) ** .95 * np.array([.80, .95, 1.0]); a[::4] *= .72; a[1::4] *= .9      # tubo encendido con sus renglones
bf = io.BytesIO(); Image.fromarray((a * 255).astype(np.uint8)).save(bf, "PNG"); png = bf.getvalue()
b = open(F, "rb").read(); nl = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + nl]); B = bytearray(b[28 + nl:])
def mete(d): B.extend(b"\0" * (-len(B) % 4)); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(d))); B.extend(d); return len(J["bufferViews"]) - 1
def acc(d, t, ct, **k): J["accessors"].append(dict(bufferView=mete(d.tobytes()), componentType=ct, count=len(d), type=t, **k)); return len(J["accessors"]) - 1
at = dict(POSITION=acc(P, "VEC3", 5126, min=P.min(0).tolist(), max=P.max(0).tolist()), NORMAL=acc(Nn, "VEC3", 5126), TEXCOORD_0=acc(U, "VEC2", 5126)); ix = acc(I, "SCALAR", 5123)
J["images"].append(dict(bufferView=mete(png), mimeType="image/png")); J["textures"].append(dict(source=len(J["images"]) - 1)); tx = len(J["textures"]) - 1
J["materials"].append(dict(name="pantalla_poli", pbrMetallicRoughness=dict(baseColorFactor=[.02, .02, .02, 1], roughnessFactor=.6, metallicFactor=0), emissiveFactor=[1, 1, 1], emissiveTexture=dict(index=tx), doubleSided=True))
J["meshes"].append(dict(name="pantalla_poli", primitives=[dict(attributes=at, indices=ix, material=len(J["materials"]) - 1)])); J["nodes"].append(dict(name="pantalla_poli", mesh=len(J["meshes"]) - 1)); J["scenes"][0]["nodes"].append(len(J["nodes"]) - 1)
for d in J["nodes"]:
    if "policescreen" in d["name"]: d.pop("mesh", None)
B.extend(b"\0" * (-len(B) % 4)); J["buffers"][0]["byteLength"] = len(B); j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
open(K + "/modelos_fo/securitron_poli.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); print("listo", len(P), P[:, 2].min(), P[:, 2].max())
