# -*- coding: utf-8 -*-
"""Texturas del juego ×4 (Real-ESRGAN x4plus) DENTRO de un GLB: postes, barriles, muros y puertas dejan de verse borrosos de cerca, sin tocar mallas ni posiciones.
  python nucleo/atlas3d/texturas_finas.py <entra.glb> <sale.glb> [--hasta 256] [--cuales regex_de_material] [--no regex]
  python nucleo/atlas3d/texturas_finas.py --losetas <carpeta> <a.png> <b.png>…      losetas de suelo (repiten sin costura) para `suelo_fino`
Lo ya reescalado se guarda por huella en videos/_kit_atlas3d/suelo_fino/_cache y no se repite. Usa GPU: dentro de turno.py."""
import hashlib, io, json, os, re, struct, sys, numpy as np
from PIL import Image, ImageFilter
from reescalar import red, x4
AQ = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(AQ, "../../videos/_kit_atlas3d/suelo_fino/_cache"); os.makedirs(CACHE, exist_ok=True); _m = []
def fina(im, M=12, original=.25):
    """imagen PIL → ×4; el margen se rellena dando la vuelta (casi todas las texturas del juego repiten) y se deja un poco del original: ESRGAN alisa el trazo pintado"""
    im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB"); k = f"{CACHE}/{hashlib.md5(im.tobytes() + im.mode.encode()).hexdigest()}.webp"
    if os.path.exists(k): return Image.open(k).copy()
    if not _m: _m.append(red())
    a = np.asarray(im); w, h = im.size; p = np.pad(a, ((M, M), (M, M), (0, 0)), "wrap"); g = Image.fromarray(p).resize(((w + 2 * M) * 4, (h + 2 * M) * 4), Image.LANCZOS)
    o = x4(np.ascontiguousarray(p[..., 2::-1]), _m[0])[..., ::-1].astype(float); b = np.asarray(g, float); o = o * (1 - original) + b[..., :3] * original
    dif = (b[..., :3] - o).mean((0, 1)); o = Image.fromarray(np.clip(o + dif, 0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.6, 45, 2))      # mismo color medio que la original
    if im.mode == "RGBA": o.putalpha(g.getchannel("A"))
    o = o.crop((4 * M, 4 * M, 4 * (M + w), 4 * (M + h))); o.save(k, quality=92, method=4, exact=True); return o
def madera(e, s, de, a, mueve=()):
    """las piezas cuyo material casa con `de` pasan a usar la imagen del material `a` (otra madera del MISMO escenario), con la veta a lo largo. Mismas mallas y sitios.
    mueve = [(nombre, x, z, x2, z2)]: corre un nodo suelto que esté en (x, z) a (x2, z2)"""
    from recorta_wmo import leer, datos
    j, B = leer(e); C = [bytes(B)]; n = len(C[0]); C[0] += b"\0" * (-n % 4); n = len(C[0]); W = lambda m: m.get("name", ""); src = next(m for m in j["materials"] if re.search(a, W(m)))["pbrMetallicRoughness"]["baseColorTexture"]; h = 0
    def mete(x, ct, tipo, meta=False):
        nonlocal n
        b = x.tobytes(); j["bufferViews"].append(dict(buffer=0, byteOffset=n, byteLength=len(b))); C.append(b); n += len(b); q = dict(bufferView=len(j["bufferViews"]) - 1, componentType=ct, count=len(x), type=tipo)
        if meta: q.update(min=x.min(0).tolist(), max=x.max(0).tolist())
        j["accessors"].append(q); return len(j["accessors"]) - 1
    for me in j["meshes"]:
        for p in me["primitives"]:
            if not re.search(de, W(j["materials"][p["material"]])): continue
            I = datos(j, B, p["indices"]).ravel(); P = datos(j, B, p["attributes"]["POSITION"]).astype(np.float32)[I]; t = P.reshape(-1, 3, 3); N = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); lo, hi = P.min(0), P.max(0); q = (P - lo) / np.maximum(hi - lo, 1e-6); k = int(np.argmax(hi - lo)); o = [x for x in range(3) if x != k]
            U = np.zeros((len(P), 2), np.float32)
            for f in range(len(t)):
                r = slice(3 * f, 3 * f + 3); punta = abs(N[f, k]) > .75; ancho = o[int(np.argmin(np.abs(N[f, o])))]
                U[r] = np.stack([q[r, o[0]], q[r, o[1]] * .085], -1) if punta else np.stack([q[r, ancho] * .96 + .02, .1 + .88 * q[r, k]], -1)
            p["attributes"] = dict(POSITION=mete(P, 5126, "VEC3", True), NORMAL=mete(np.repeat(N, 3, 0).astype(np.float32), 5126, "VEC3"), TEXCOORD_0=mete(U, 5126, "VEC2")); p["indices"] = mete(np.arange(len(P), dtype=np.uint32), 5125, "SCALAR"); h += 1
    for m in j["materials"]:
        if re.search(de, W(m)): m["pbrMetallicRoughness"] = {**m["pbrMetallicRoughness"], "baseColorTexture": dict(src)}; m["name"] = W(m) + "_madera"
    for nom, x, z, x2, z2 in mueve:
        q = next(i for i in j["nodes"] if i.get("name") == nom and "translation" in i and abs(i["translation"][0] - x) < .05 and abs(i["translation"][2] - z) < .05); q["translation"] = [x2, q["translation"][1], z2]
    b = b"".join(C); j["buffers"] = [dict(byteLength=len(b))]; js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * (-len(js) % 4); b += b"\0" * (-len(b) % 4)
    open(s, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(b)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(b), 0x4E4942) + b); print(s, h, "mallas con otra madera,", len(mueve), "piezas corridas")
def monticulo(e, s, cual, arriba=(2, -1), grumo=.085, semilla=3):
    """un montículo de tierra de 26 vértices → tierra echada con pala: misma huella, altura, sitio y textura, falda que muere en el piso (sin canto) y terrones.
    `cual` = regex del nodo o de la malla · arriba = (eje, signo) de la altura EN LA MALLA (los .obj del juego van acostados: 2, -1)"""
    from recorta_wmo import leer, datos
    j, B = leer(e); C = [bytes(B)]; n = len(C[0]); C[0] += b"\0" * (-n % 4); n = len(C[0]); g = np.random.default_rng(semilla); h = 0; k, sg = arriba; A = [x for x in range(3) if x != k]
    suyas = {o["mesh"] for o in j["nodes"] if "mesh" in o and re.search(cual, o.get("name", "") + " " + j["meshes"][o["mesh"]].get("name", ""))}
    def mete(x, ct, tipo, meta=False):
        nonlocal n
        b = x.tobytes(); j["bufferViews"].append(dict(buffer=0, byteOffset=n, byteLength=len(b))); C.append(b); n += len(b); q = dict(bufferView=len(j["bufferViews"]) - 1, componentType=ct, count=len(x), type=tipo)
        if meta: q.update(min=x.min(0).tolist(), max=x.max(0).tolist())
        j["accessors"].append(q); return len(j["accessors"]) - 1
    def ruido(X, Y, f):      # manchas suaves de tamaño 1/f yardas
        R = g.random((64, 64)); x, y = X * f + 20, Y * f + 20; i, l = np.floor(x).astype(int), np.floor(y).astype(int); a, b = x - i, y - l; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); q = lambda u, v: R[u % 64, v % 64]
        return (q(i, l) * (1 - a) + q(i + 1, l) * a) * (1 - b) + (q(i, l + 1) * (1 - a) + q(i + 1, l + 1) * a) * b - .5
    for i in sorted(suyas):
        for p in j["meshes"][i]["primitives"]:
            P = datos(j, B, p["attributes"]["POSITION"]).astype(float); lo, hi = P[:, A].min(0), P[:, A].max(0); y = P[:, k] * sg; base, H = y.min(), np.ptp(y); NR, NT = 72, 200
            r, th = np.meshgrid(np.linspace(0, 1, NR), np.arange(NT) / NT * 2 * np.pi, indexing="ij"); ce, me = (lo + hi) / 2, (hi - lo) / 2; bo = 1 + .10 * ruido(np.cos(th) * 1.0, np.sin(th) * 1.0, 1.7) + .05 * ruido(np.cos(th), np.sin(th), 5)
            X, Y = ce[0] + me[0] * 1.04 * r * bo * np.cos(th), ce[1] + me[1] * 1.04 * r * bo * np.sin(th); perfil = (1 - r ** 2.1) ** 1.5; w = np.minimum(1, (1 - r) * 5)
            z = base + H * .97 * perfil + w * grumo * (ruido(X, Y, 1.6) + .55 * ruido(X, Y, 4.2) + .42 * np.abs(ruido(X, Y, 9)) + .2 * ruido(X, Y, 19)) - .045 * r ** 8
            V = np.zeros((NR, NT, 3)); V[..., A[0]], V[..., A[1]], V[..., k] = X, Y, z * sg; V = V.reshape(-1, 3); a, b = np.meshgrid(np.arange(NR - 1), np.arange(NT), indexing="ij"); a, b = a.ravel(), b.ravel(); q = lambda i, l: i * NT + l % NT
            F = np.concatenate([np.stack([q(a, b), q(a + 1, b), q(a + 1, b + 1)], 1), np.stack([q(a, b), q(a + 1, b + 1), q(a, b + 1)], 1)]); t = V[F]; f = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
            if f[:, k].sum() * sg < 0: F, f = F[:, ::-1], -f
            N = np.zeros_like(V); [np.add.at(N, F[:, c], f) for c in range(3)]; N[:NT] = N[:NT].sum(0); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); U = np.stack([X.ravel(), Y.ravel()], 1) * .5 + .13
            p["attributes"] = dict(POSITION=mete(V.astype(np.float32), 5126, "VEC3", True), NORMAL=mete(N.astype(np.float32), 5126, "VEC3"), TEXCOORD_0=mete(U.astype(np.float32), 5126, "VEC2")); p["indices"] = mete(F.ravel().astype(np.uint32), 5125, "SCALAR"); h += 1
    b = b"".join(C); j["buffers"] = [dict(byteLength=len(b))]; js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * (-len(js) % 4); b += b"\0" * (-len(b) % 4)
    open(s, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(b)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(b), 0x4E4942) + b); print(s, h, "montículos de tierra")
def glb(e, s, hasta=256, cuales=None, no=None):
    d = open(e, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; j = json.loads(d[20:20 + n]); B = d[28 + n:]; V = j["bufferViews"]; uso = {}; fu = lambda t: t.get("extensions", {}).get("EXT_texture_webp", {}).get("source", t.get("source"))
    for m in j["materials"]:
        t = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
        if t: uso.setdefault(fu(j["textures"][t["index"]]), []).append(m.get("name", ""))
    P = [B[v.get("byteOffset", 0):v.get("byteOffset", 0) + v["byteLength"]] for v in V]; h = 0; w = set()
    for i, im in enumerate(j["images"]):
        q = Image.open(io.BytesIO(P[im["bufferView"]])); L = " ".join(uso.get(i, []))
        if max(q.size) > hasta or i not in uso or cuales and not re.search(cuales, L, re.I) or no and re.search(no, L, re.I): continue
        o = fina(q); b = io.BytesIO(); al = o.mode == "RGBA" and np.asarray(o.getchannel("A")).min() < 250; (o if al else o.convert("RGB")).save(b, "WEBP", quality=90, exact=True); P[im["bufferView"]] = b.getvalue(); im["mimeType"] = "image/webp"; w.add(i); h += 1
    for t in j["textures"]:
        if fu(t) in w: t["extensions"] = {**t.get("extensions", {}), "EXT_texture_webp": dict(source=fu(t))}; t.pop("source", None)
    if w: j["extensionsUsed"] = sorted({*j.get("extensionsUsed", []), "EXT_texture_webp"})
    c = b""; T = []; x = 0
    for v, b in zip(V, P): v["byteOffset"] = x; v["byteLength"] = len(b); b = bytes(b) + b"\0" * (-len(b) % 4); T.append(b); x += len(b)
    c = b"".join(T); j["buffers"] = [dict(byteLength=len(c))]; js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * (-len(js) % 4)
    open(s, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(c)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(c), 0x4E4942) + c); print(s, h, "de", len(j["images"]), "texturas", f"{len(c) / 1e6:.1f} MB")
if __name__ == "__main__":
    a = sys.argv[1:]; op = lambda k, df=None: a[a.index(k) + 1] if k in a else df
    if a[0] == "--losetas":
        os.makedirs(a[1], exist_ok=True)
        for f in a[2:]: o = fina(Image.open(f).convert("RGB")); s = f"{a[1]}/{os.path.splitext(os.path.basename(f))[0]}.webp"; o.save(s, quality=93); print(s, o.size)
    else: glb(a[0], a[1], int(op("--hasta", 256)), op("--cuales"), op("--no"))
