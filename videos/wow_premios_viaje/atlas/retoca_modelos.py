# -*- coding: utf-8 -*-
"""Arreglos de modelos (se corre una vez, o de nuevo si se regenera modelos/alfa): Krolg sin la franja gris de la oreja y cofre con la tapa a dos caras."""
import io, json, math, os, struct
import numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); W = "E:/FabricaAnimaciones/wowexport/world/"
def abre(p):
    b = open(p, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + n]), bytearray(b[28 + n:])
def guarda(p, j, bn):
    while len(bn) % 4: bn.append(0)
    j["buffers"][0]["byteLength"] = len(bn); c = json.dumps(j, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4)
    open(p, "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(c) + len(bn)) + struct.pack("<I", len(c)) + b"JSON" + c + struct.pack("<I", len(bn)) + b"BIN\0" + bytes(bn))
def krolg():
    p = A + "/modelos/alfa/pv_krolg_p.glb"; j, bn = abre(p); i = j["textures"][j["materials"][0]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]; v = j["bufferViews"][j["images"][i]["bufferView"]]; o = v.get("byteOffset", 0)
    im = Image.open(io.BytesIO(bytes(bn[o:o + v["byteLength"]]))).convert("RGBA"); a = np.asarray(im).copy(); s = a.shape[0] / 512; f = a[..., :3].astype(int); z = np.zeros(a.shape[:2], bool); z[int(395 * s):int(484 * s), int(150 * s):int(256 * s)] = True
    g = z & (f[..., 1] >= f[..., 0]) & (f.max(-1) > 55) & (f.max(-1) - f.min(-1) < 60); print("pixeles repintados", int(g.sum()))
    a[g, :3] = np.clip(np.random.default_rng(1).normal(24, 5, (int(g.sum()), 1)) + [2, -2, -4], 0, 255).astype("u1"); q = io.BytesIO(); Image.fromarray(a).save(q, "PNG")
    while len(bn) % 4: bn.append(0)
    j["bufferViews"].append(dict(buffer=0, byteOffset=len(bn), byteLength=len(q.getvalue()))); bn.extend(q.getvalue()); j["images"][i]["bufferView"] = len(j["bufferViews"]) - 1; j["images"][i]["mimeType"] = "image/png"; guarda(p, j, bn)
T_ = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; K_ = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
def lee(j, bn, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = K_[a["type"]]; return np.frombuffer(bytes(bn), T_[a["componentType"]], a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
def mete(j, bn, x, tipo, target):
    while len(bn) % 4: bn.append(0)
    j["bufferViews"].append(dict(buffer=0, byteOffset=len(bn), byteLength=x.nbytes, target=target)); bn.extend(x.tobytes()); a = dict(bufferView=len(j["bufferViews"]) - 1, componentType={"u4": 5125, "f4": 5126}[x.dtype.str[1:]], count=len(x), type=tipo)
    if tipo == "VEC3": a.update(min=x.min(0).tolist(), max=x.max(0).tolist())
    j["accessors"].append(a); return len(j["accessors"]) - 1
def cofre():
    """El motor pinta una sola cara (m.side = FrontSide): se duplican los triángulos al revés para que se vean el fondo, las paredes y el envés de la tapa."""
    j, bn = abre("/FabricaAnimaciones/videos/_kit_atlas3d/wx/world/generic/activedoodads/chest02/chest02.glb")
    for m in j["meshes"]:
        for p in m["primitives"]:
            I = lee(j, bn, p["indices"])[:, 0].reshape(-1, 3); N = p["attributes"].get("NORMAL"); at = {k: lee(j, bn, i) for k, i in p["attributes"].items()}; n = len(at["POSITION"])
            for k, x in at.items():
                y = np.concatenate([x, -x if k == "NORMAL" else x]); i = mete(j, bn, y.astype(x.dtype), j["accessors"][p["attributes"][k]]["type"], 34962) if x.dtype == np.float32 else None
                if i is None:                                       # huesos y pesos en bytes
                    a = dict(j["accessors"][p["attributes"][k]]); 
                    while len(bn) % 4: bn.append(0)
                    j["bufferViews"].append(dict(buffer=0, byteOffset=len(bn), byteLength=y.nbytes, target=34962)); bn.extend(y.tobytes()); a.update(bufferView=len(j["bufferViews"]) - 1, byteOffset=0, count=len(y)); j["accessors"].append(a); i = len(j["accessors"]) - 1
                p["attributes"][k] = i
            p["indices"] = mete(j, bn, np.concatenate([I, I[:, ::-1] + n]).reshape(-1).astype("u4"), "SCALAR", 34963)
    guarda(A + "/modelos/cofre_dos_caras.glb", j, bn)
def elementales():
    """El elemental de P8A sin los aros del hombro (flotan sin brazo) y con 2, 1 o 0 brazales en las muñecas → elemental_b2/b1/b0.glb"""
    for q, z in ((2, ()), (1, (-1,)), (0, (-1, 1))):
        j, bn = abre(A + "/modelos/alfa/pv_elemental_podrido_p.glb")
        for nd in j["nodes"]:
            if "mesh" not in nd: continue
            for p in j["meshes"][nd["mesh"]]["primitives"]:
                I = lee(j, bn, p["indices"])[:, 0].reshape(-1, 3).astype(int); V, U = lee(j, bn, p["attributes"]["POSITION"]), lee(j, bn, p["attributes"]["TEXCOORD_0"]); c = V[I].mean(1); aro = U[I][..., 0].min(1) > .755
                fuera = aro & ((c[:, 1] > 1.655) & (np.abs(c[:, 0]) > .47) if nd["name"].endswith("Geoset0") else np.isin(np.sign(c[:, 2]), z)); I = I[~fuera]
                if not len(I): I = np.zeros((1, 3), int)
                p["indices"] = mete(j, bn, I.reshape(-1).astype("u4"), "SCALAR", 34963)
        guarda(A + f"/modelos/elemental_b{q}.glb", j, bn)
def botas():
    """nov_guardia lleva grebas pintadas sobre un pie descalzo (se le ven los dedos): bota de cuero oscuro pintada en la textura → guardia_botas.glb"""
    from PIL import ImageDraw, ImageFilter
    j, bn = abre("E:/FabricaAnimaciones/wowexport/npc_ok/nov_guardia.glb"); i = j["textures"][j["materials"][0]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]; v = j["bufferViews"][j["images"][i]["bufferView"]]; o = v.get("byteOffset", 0)
    im = Image.open(io.BytesIO(bytes(bn[o:o + v["byteLength"]]))).convert("RGBA"); w, h = im.size; M = Image.new("L", im.size); d = ImageDraw.Draw(M); otros = Image.new("L", im.size); do = ImageDraw.Draw(otros)
    for nd in j["nodes"]:
        if "mesh" not in nd: continue
        for p in j["meshes"][nd["mesh"]]["primitives"]:
            if j["materials"][p["material"]]["name"] != "data-1": continue
            I = lee(j, bn, p["indices"])[:, 0].reshape(-1, 3); U = lee(j, bn, p["attributes"]["TEXCOORD_0"]); V = lee(j, bn, p["attributes"]["POSITION"]); pie = nd["name"].endswith(("Feet1", "Boots1"))
            for t in I:
                q = [(float(a % 1 * w), float(b % 1 * h)) for a, b in U[t]]; (d if pie and V[t][:, 1].max() < .40 else do).polygon(q, fill=255, outline=255)
    m = np.asarray(M) > 0; print("bota", m.mean().round(4), "compartida con otra pieza", (m & (np.asarray(otros) > 0)).sum() / m.sum()); a = np.asarray(im).copy(); g = np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(w / 90))).astype(float); r = np.random.default_rng(2)
    gr = np.asarray(Image.fromarray((r.random((h // 3, w // 3)) * 255).astype("u1")).resize((w, h))).astype(float) / 255; k = (.55 + .55 * g / max(g[m].mean(), 1)).clip(.45, 1.35) * (.90 + .20 * gr)
    mm = np.asarray(M.filter(ImageFilter.MaxFilter(5))) > 0; mm &= ~((np.asarray(otros) > 0) & ~m)
    for c, x in enumerate((44, 33, 27)): a[..., c][mm] = (x * k).clip(0, 255)[mm]
    q = io.BytesIO(); Image.fromarray(a).save(q, "PNG")
    while len(bn) % 4: bn.append(0)
    j["bufferViews"].append(dict(buffer=0, byteOffset=len(bn), byteLength=len(q.getvalue()))); bn.extend(q.getvalue()); j["images"][i]["bufferView"] = len(j["bufferViews"]) - 1; guarda(A + "/modelos/guardia_botas.glb", j, bn)
def bolsa():
    """Bolsa roja con borlas de oro: saquito de cordón de pie (el sack01 teñido se leía como cojín) → bolsa_roja.glb. Frente +X, base en y = 0."""
    j = dict(asset=dict(version="2.0"), scene=0, scenes=[dict(nodes=[])], nodes=[], meshes=[], materials=[], accessors=[], bufferViews=[], buffers=[dict(byteLength=0)]); bn = bytearray()
    def malla(V, I, co, ru, nom):
        V = np.asarray(V, "f4"); I = np.asarray(I, "u4").reshape(-1, 3); f = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); N = np.zeros_like(V)
        for k in range(3): np.add.at(N, I[:, k], f)
        N = (N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)).astype("f4"); p = dict(POSITION=mete(j, bn, V, "VEC3", 34962), NORMAL=mete(j, bn, N, "VEC3", 34962)); j["materials"].append(dict(name=nom, pbrMetallicRoughness=dict(baseColorFactor=[*co, 1], metallicFactor=0, roughnessFactor=ru)))
        j["meshes"].append(dict(primitives=[dict(attributes=p, indices=mete(j, bn, I.reshape(-1), "SCALAR", 34963), material=len(j["materials"]) - 1)])); j["nodes"].append(dict(name=nom, mesh=len(j["meshes"]) - 1)); j["scenes"][0]["nodes"].append(len(j["nodes"]) - 1)
    def rejilla(fn, nu, nv, da_vuelta=False):
        V = [fn(a / nu * 2 * math.pi, b / nv) for b in range(nv + 1) for a in range(nu)]; I = []
        for b in range(nv):
            for a in range(nu):
                p, q = b * nu + a, b * nu + (a + 1) % nu; t = [p, p + nu, q, q, p + nu, q + nu]; I += t[::-1] if da_vuelta else t
        return V, I
    pr = np.array([[0, 0], [.30, .005], [.46, .06], [.545, .20], [.56, .36], [.50, .54], [.36, .70], [.22, .80], [.165, .86], [.20, .92], [.30, .99], [.385, 1.05]]); s = np.linspace(0, 1, len(pr))
    def tela(a, b, d=0):
        r_, y = np.interp(b, s, pr[:, 0]), np.interp(b, s, pr[:, 1]); pl = np.clip((y - .35) / .5, 0, 1); r_ = max(r_ * (1 + .14 * pl * math.sin(11 * a) + .035 * math.sin(3 * a + 1) + .02 * math.sin(5 * a + y * 9)) - d, .0005); y += (.035 * math.sin(11 * a + 1) if b > .97 else 0)
        return [r_ * math.cos(a), y, r_ * math.sin(a)]
    malla(*rejilla(tela, 132, 66), [.62, .035, .045], .72, "tela"); malla(*rejilla(lambda a, b: tela(a, .70 + .30 * b, .012), 132, 22, True), [.22, .012, .02], .9, "forro")
    def toro(R, r_, y, o=0): return rejilla(lambda a, b: [(R + r_ * math.cos(b * 2 * math.pi)) * math.cos(a), y + r_ * math.sin(b * 2 * math.pi) + o * math.sin(2 * a), (R + r_ * math.cos(b * 2 * math.pi)) * math.sin(a)], 48, 12, True)
    oro = [.86, .58, .16]; malla(*toro(.195, .030, .845, .012), oro, .38, "cordon"); malla(*toro(.200, .026, .885, -.012), oro, .38, "cordon2")
    for z, baja in ((.13, .30), (-.15, .22)):                      # dos cabos que cuelgan por delante, con su borla
        pts = np.array([[.215, .86, z * .3], [.30, .80, z * .7], [.44, .66, z], [.545, .50, z * 1.15], [.60, .50 - baja * .5, z * 1.2]]); ts = np.linspace(0, 1, 5); c = lambda b: np.array([np.interp(b, ts, pts[:, k]) for k in range(3)])
        malla(*rejilla(lambda a, b: (c(b) + .017 * np.array([math.cos(a) * .6, math.cos(a) * .8, math.sin(a)])).tolist(), 10, 24, True), oro, .4, "cabo")
        e = pts[-1]; bo = np.array([[0, .02], [.040, .0], [.048, -.03], [.030, -.055], [.052, -.10], [.066, -.19], [0, -.185]]); sb = np.linspace(0, 1, 7); malla(*rejilla(lambda a, b: [e[0] + np.interp(b, sb, bo[:, 0]) * (1 + .12 * math.sin(9 * a)) * math.cos(a), e[1] + np.interp(b, sb, bo[:, 1]), e[2] + np.interp(b, sb, bo[:, 0]) * (1 + .12 * math.sin(9 * a)) * math.sin(a)], 36, 30, True), oro, .45, "borla")
    guarda(A + "/modelos/bolsa_roja.glb", j, bn)
def botin():
    """El mapa de Tuercespina dice «U'OTÍN» (el reescalado se comió la B): se borra el resto y se copia la B de BAHÍA."""
    import cv2
    f = A + "/mapas/tuercespina_4k.jpg"; g = A + "/mapas/_tuercespina_4k_original.jpg"
    if not os.path.exists(g): open(g, "wb").write(open(f, "rb").read())
    a = cv2.imread(g); h, w = a.shape[:2]; e = .14 * w / 1000; P = lambda x, y: (int(.22 * w + x * e), int(.66 * h + y * e)); (x0, y0), (x1, y1) = P(186, 444), P(247, 508); m = np.zeros((h, w), "u1"); z = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1]
    m[y0:y1, x0:x1] = (cv2.dilate((z < np.percentile(z, 70)).astype("u1"), np.ones((5, 5)))) * 255; b = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)
    (u0, v0), (u1, v1) = P(84, 360), P(124, 418); s_ = a[v0:v1, u0:u1].astype(float); fondo = np.percentile(s_, 75, axis=(0, 1)); k = np.clip(s_ / fondo, 0, 1).min(-1, keepdims=True); k = np.clip((k - .30) / .55, 0, 1); (tx, ty) = P(194, 447); q = b[ty:ty + k.shape[0], tx:tx + k.shape[1]].astype(float)
    b[ty:ty + k.shape[0], tx:tx + k.shape[1]] = (q * k + np.array([22, 42, 62]) * (1 - k)).clip(0, 255); (d0, c0), (d1, c1) = P(402, 360), P(424, 392); m[:] = 0; z = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)[c0:c1, d0:d1]; m[c0:c1, d0:d1] = cv2.dilate((z < np.percentile(z, 45)).astype("u1"), np.ones((3, 3))) * 255; b = cv2.inpaint(b, m, 4, cv2.INPAINT_TELEA)
    cv2.imwrite(f, b, [cv2.IMWRITE_JPEG_QUALITY, 96]); (x0, y0), (x1, y1) = P(60, 330), P(620, 530); cv2.imwrite(A + "/previews/_botin.jpg", cv2.resize(b[y0:y1, x0:x1], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC))
if __name__ == "__main__":
    import sys
    for q in sys.argv[1:] or ["krolg", "cofre", "elementales", "botas", "bolsa", "botin"]: globals()[q]()
