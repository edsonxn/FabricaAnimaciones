# -*- coding: utf-8 -*-
"""Prendas tendidas sobre una mesa, sacadas del cuerpo que las trae puestas (misma tela, misma forma): python prendas.py → set/_calzas_tendidas.glb y _jubon_tendido.glb
Se toman los triángulos de esos huesos entre dos alturas, se aplastan de frente a espalda y se acuestan con el frente hacia arriba: x = de cintura a pies, y = grueso, z = ancho."""
import io, os, re, sys, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
import cine_v, viste
from PIL import Image
from recorta_wmo import leer, datos
from sets1 import nuevo
def prenda(npc, sal, y0, y1, mallas, huesos, grueso=.16, abre=0., orilla=.02, luz=1., semilla=3):
    j, B = leer(f"{A}/npc/{npc}.glb"); J = [j["nodes"][x].get("name", "") for x in j["skins"][0]["joints"]]; ok = np.array([bool(re.search(huesos, n)) for n in J]); q = nuevo()[0]; n0 = 0
    for n in j["nodes"]:
        if "mesh" not in n or not re.search(mallas, n.get("name", "")): continue
        for p in j["meshes"][n["mesh"]]["primitives"]:
            a = p["attributes"]; P = datos(j, B, a["POSITION"]).astype(float); I = datos(j, B, p["indices"]).reshape(-1, 3).astype(int); W = datos(j, B, a["WEIGHTS_0"]).astype(float); W /= W.sum(1, keepdims=True); K = datos(j, B, a["JOINTS_0"]).astype(int)
            w = (W * ok[K]).sum(1) > .5; T = P[I]; y = T[:, :, 1]; I = I[w[I].all(1) & (y.min(1) > y0) & (y.max(1) < y1)]
            if not len(I): continue
            u, k = np.unique(I, return_inverse=True); k = k.reshape(-1, 3); P = P[u]; U = datos(j, B, a["TEXCOORD_0"]).astype(float)[u]; N = datos(j, B, a["NORMAL"]).astype(float)[u]
            f = np.clip((y1 - P[:, 1]) / (y1 - y0), 0, 1); z = P[:, 2] + np.sign(P[:, 2]) * abre * f ** 1.3; cx = np.median(P[:, 0]); r = np.random.default_rng(semilla).uniform(0, 6.3, 4)
            e = np.tanh((P[:, 0] - cx) / .06) * .5 + .5; arr = .012 * (np.sin(P[:, 1] * 19 + z * 7 + r[0]) + np.sin(z * 31 + P[:, 1] * 9 + r[1])) * e
            Q = np.stack([y1 - P[:, 1], orilla * .2 + e * (orilla + grueso * .25) + (P[:, 0] - cx) * grueso + arr, z], 1); M = np.stack([-N[:, 1], N[:, 0] / max(grueso * 2.2, .2), N[:, 2]], 1); M /= np.linalg.norm(M, axis=1, keepdims=True)
            m = j["materials"][p["material"]]; t = j["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]; s = t.get("source", next((x["source"] for x in t.get("extensions", {}).values() if "source" in x), 0)); v = j["bufferViews"][j["images"][s]["bufferView"]]; o = v.get("byteOffset", 0)
            im = Image.open(io.BytesIO(bytes(B[o:o + v["byteLength"]]))).convert("RGB"); im = Image.fromarray(np.clip(np.asarray(im, np.float32) * np.array(luz), 0, 255).astype(np.uint8))
            q.malla(Q, M, U, k, q.textura(im, n["name"][-12:], .95), n["name"][-12:]); n0 += len(k)
    for m in q.J["materials"]: m["doubleSided"] = True
    q.guarda(f"{A}/set/{sal}.glb".replace("\\", "/")); print(sal, n0, "triángulos"); return f"{A}/set/{sal}.glb".replace("\\", "/")
def calzas(): return prenda("marda_mayor", "_calzas_tendidas", .63, 1.21, "Geoset0|Trousers1|Belt1", "^(?!.*(Arm|Hand|Finger|Thumb|Foot)).*", abre=.09, luz=1.45, grueso=.09)
def jubon(): return prenda("olmo", "_jubon_tendido", 1.0, 1.72, "Geoset0|Torso|Belt", "^(?!.*(Leg|Arm2|Hand|Finger|Thumb|Head|Jaw|Foot|Hair|Face|Eye|Brow|Lip)).*", abre=.0, luz=(1.2, .84, .70), grueso=.09)
if __name__ == "__main__":
    import traza; L = [calzas(), jubon()]; W = Image.new("RGB", (1400, 700))
    for k, g in enumerate(L):
        im = traza.foto([(g, 0, 0, 0, 0, 1, None)], (.35, 1.5, .5), (.35, 0, 0), 48, 700, 700, amb=.8); W.paste(im if isinstance(im, Image.Image) else Image.fromarray(im), (k * 700, 0))
    W.save(A + "/previews/_w2.jpg")
