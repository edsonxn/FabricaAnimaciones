# -*- coding: utf-8 -*-
"""Pega la piel (BLP suelto del juego) a un GLB que salió sin ella o forrado de otra cosa. python piel.py bajar | pegar  [Gavilán 24-dic]
geoset → textura: en las monturas crin/cola/cascos y cuerpo = piel; silla y riendas = saddle. Deja el GLB en creatures/ con otro nombre: no pisa nada."""
import io, json, os, struct, sys
import saca
from saca import js, WX, A
from PIL import Image
P = os.path.join(A, "pieles").replace("\\", "/"); RH, W, ITEM = "creature/ridinghorse/", "creature/direwolf/", "item/objectcomponents/weapon/"
B = {125622: "caballo_cafe", 125627: "caballo_silla", 123421: "lobo_cafe", 123419: "lobo_silla", 147083: "cana", 123283: "cucaracha", 144609: "pico_cafe", 146969: "pez_morado", 146968: "pez_naranja", 1053692: "pico6_blanco", 147956: "espada_cafe"}
F = {"o1_caballo_cafe": ("creatures/o1_caballo", ["caballo_cafe", "caballo_cafe", "caballo_silla"]), "o1_caballo_epico": ("creatures/o1_palomino_epico", ["pvp_cafe", "pvp_cafe", "pvp_silla", "pvp_cafe", "pvp_cafe", "pvp_cafe"]), "o1_lobo_montar": (W + "ridingdirewolf", ["lobo_cafe", "lobo_silla", "lobo_cafe"]),
     "o1_cana_pescar": (ITEM + "misc_2h_fishingpole_a_01", ["cana"]),
     "o1_pico": (ITEM + "axe_1h_pick_a_01", ["pico_cafe"] * 2), "o1_pez_torcido": (ITEM + "misc_1h_fish_a_01", ["pez_morado"]), "o1_pico6": (ITEM + "axe_1h_6miningpick", ["pico6_blanco"]), "o1_espada_larga": (ITEM + "sword_1h_long_a_02", ["espada_cafe"] * 2)}


def bajar():
    os.makedirs(P, exist_ok=True)
    for i, n in B.items():
        js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);await new B(d).saveToPNG(%s,7);return 1" % (i, json.dumps(P + "/" + n + ".png")), 60); print(n, os.path.exists(P + "/" + n + ".png"), flush=True)


def pegar():
    for sal, (src, tx) in F.items():
        if len(sys.argv) > 2 and sal not in sys.argv[2:]: continue
        d = open("%s/%s.glb" % (WX, src), "rb").read(); n = struct.unpack("<I", d[12:16])[0]; j = json.loads(d[20:20 + n]); b = bytearray(d[28 + n:]); M = j["meshes"]
        tx = tx or ["cucaracha"] * len(M); assert len(tx) == len(M), (src, len(M)); un = sorted(set(tx)); j["images"], j["textures"], j["materials"] = [], [], []; j["samplers"] = [{"wrapS": 10497, "wrapT": 10497}]
        for k, t in enumerate(un):
            im = Image.open(P + "/" + t + ".png").convert("RGBA"); a = im.getchannel("A").getextrema()[0]; q = io.BytesIO(); im.save(q, "PNG"); q = q.getvalue(); b += b"\0" * (-len(b) % 4)
            j["bufferViews"].append(dict(buffer=0, byteOffset=len(b), byteLength=len(q))); b += q; j["images"].append(dict(bufferView=len(j["bufferViews"]) - 1, mimeType="image/png")); j["textures"].append(dict(source=k, sampler=0))
            m = dict(name=t, pbrMetallicRoughness=dict(baseColorTexture=dict(index=k), metallicFactor=0, roughnessFactor=.85), doubleSided=True)
            if a < 128: m.update(alphaMode="MASK", alphaCutoff=.5)
            j["materials"].append(m); print(sal, t, im.size, "alfa mín", a)
        for t, m in zip(tx, M):
            for q in m["primitives"]: q["material"] = un.index(t)
        b += b"\0" * (-len(b) % 4); j["buffers"][0]["byteLength"] = len(b); h = json.dumps(j, separators=(",", ":")).encode(); h += b" " * (-len(h) % 4)
        open("%s/creatures/%s.glb" % (WX, sal), "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(b)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(b), b"BIN\0") + b)


if __name__ == "__main__": dict(bajar=bajar, pegar=pegar)[sys.argv[1]]()
