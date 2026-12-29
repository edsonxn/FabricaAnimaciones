# -*- coding: utf-8 -*-
"""28-dic (identidad): la CARA de cada PNJ con nombre, como en el juego. personas.py arma la cabeza GENÉRICA; aquí se le aplica al .glb ya hecho (CPU, sin Blender):
  1) forma: coeficientes FaceGen del registro NPC_ (FGGS/FGGA) × los .egm de cabeza, ojos, cejas, pelo, barba, lentes y gorra;
  2) piel: su textura facemods/<formid>_0 sobre la difusa de la cabeza; 3) ojos de su color (ENAM); 4) textura ALTERNA de su ropa (MO3S/MODS del ARMO).
Se repite tras personas.py; guarda el original en _base_glb/.   python -X utf8 _cara.py [nombre …]"""
import io, itertools, json, os, re, struct, sys, shutil
import numpy as np
from PIL import Image
from scipy.spatial import cKDTree
AQ = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path[:0] = [AQ, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"]
import modelo as MO, nif as NIF, esm
from _pose import M, K
import personas as PE
ROPA = "textures/armor/"
# nombre: (formid, {imagen del glb: textura del juego})
PNJ = dict(jeannie=(0x8d749, {"outfit01f": ROPA + "1950stylecasual01/outfit02fold.dds"}), boone=(0x92bd2, {}), alice=(0xec7a1, {"nvkimballsuitf": ROPA + "1950stylesuit/outfitdarkf.dds"}),
           cass=(0x133fdd, {}), curtis=(0xe8994, {}), hsu=(0xe8992, {}), crenshaw=(0xf8298, {}), nero=(0x10c6f3, {}), sal=(0x10c6f4, {}), clanden=(0x10c6f9, {"outfit01m": ROPA + "1950stylecasual01/outfit02m.dds"}),
           hidebark=(0x1300aa, {}), cesar=(0x121fef, {}), lanius=(0x1300aa, {}))
mal, tex = MO._abre(MO.JUEGOS["fo"]["mallas"]), MO._abre(MO.JUEGOS["fo"]["texturas"])


def lee(L, r):
    b = MO.bsa.buscar(L, r); return b.lee(r) if b else None


def formas(ruta):
    """{nombre: (verts, uv)} de un .nif"""
    b = lee(mal, ruta); tp, pos, cad, _ = NIF._bloques(b); R = {}
    for t, p in zip(tp, pos):
        if t not in NIF.FORMAS: continue
        L = NIF._L(b, p); n = NIF._net(L, cad); n = n.decode("latin-1") if isinstance(n, bytes) else n; L.o += 4 + 12 + 36 + 4
        for _ in range(L.u32()): L.o += 4
        L.o += 4; d = L.i32()
        if d < 0: continue
        L = NIF._L(b, pos[d]); L.o += 4; nv = L.u16(); L.o += 2
        if not L.u8(): continue
        v = np.frombuffer(b, "<f4", nv * 3, L.o).reshape(-1, 3).astype(float); L.o += nv * 12; fl = L.u16()
        if L.u8():
            L.o += nv * 12
            if fl & 0xF000: L.o += nv * 24
        L.o += 16
        if L.u8(): L.o += nv * 16
        R[n] = (v, np.frombuffer(b, "<f4", nv * 2, L.o).reshape(-1, 2).astype(float) if fl & 1 else None)
    return R


def tris(ruta, nombre):
    """triángulos de una forma (NiTriShapeData o NiTriStripsData)"""
    b = lee(mal, ruta); tp, pos, cad, _ = NIF._bloques(b)
    for t, p in zip(tp, pos):
        if t not in NIF.FORMAS: continue
        L = NIF._L(b, p); n = NIF._net(L, cad); L.o += 56
        for _ in range(L.u32()): L.o += 4
        L.o += 4; d = L.i32()
        if n != nombre: continue
        L = NIF._L(b, pos[d]); L.o += 4; nv = L.u16(); L.o += 2; h = L.u8(); L.o += nv * 12 if h else 0; fl = L.u16()
        if L.u8(): L.o += nv * (36 if fl & 0xF000 else 12)
        L.o += 16; h = L.u8(); L.o += nv * 16 if h else 0; L.o += (nv * 8 if fl & 1 else 0) + 6; nt = L.u16()
        if tp[pos.index(pos[d])] == "NiTriShapeData":
            L.o += 4; assert L.u8(); return np.frombuffer(b, "<u2", nt * 3, L.o).reshape(-1, 3).astype(int)
        k = [L.u16() for _ in range(L.u16())]; assert L.u8(); T = []
        for c in k:
            q = [L.u16() for _ in range(c)]; T += [(q[i], q[i + 1], q[i + 2]) if i % 2 == 0 else (q[i + 1], q[i], q[i + 2]) for i in range(c - 2)]
        return np.array([x for x in T if len(set(x)) == 3])


# pieza del juego que falta en el .glb (cuelga de Bip01 Head), sin pasar por Blender. quita = nodos que sobran
CAMBIOS = dict(boone=("GlassesBlack", [(PE.HA + "shades.nif", None)]), crenshaw=("NoHat", [(PE.HA + "hairspikey.nif", (24, 16, 7)), (PE.HE + "trooperhelmet/trooperhelmglasses.nif", None)]), clanden=("$^", [(PE.HA + "beardgoatee.nif", (101, 71, 50))]),
               lanius=("Head|Beard|Eye|P_Hat", []))


def cambia(n, m):
    """quita y pone piezas en m (M); la colocación sale de las cejas del mismo .glb"""
    if n not in CAMBIOS: return m
    qu, pone = CAMBIOS[n]; J, B = m.J, bytearray(m.B)
    def mete(a, tipo, ct=5126, blanco=34962):
        B.extend(b"\0" * (-len(B) % 4)); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=a.nbytes, target=blanco)); B.extend(a.tobytes()); d = dict(bufferView=len(J["bufferViews"]) - 1, componentType=ct, count=len(a), type=tipo)
        if tipo == "VEC3": d.update(min=[float(c) for c in a.min(0)], max=[float(c) for c in a.max(0)])
        J["accessors"].append(d); return len(J["accessors"]) - 1
    if pone:
        nd = next(d for d in J["nodes"] if "mesh" in d and d["name"].startswith("P_Eyebrow")); q = J["meshes"][nd["mesh"]]["primitives"][0]["attributes"]; v = m.acc(q["POSITION"]).astype(float)
        V = next(iter(formas(PE.HA + "eyebrowm.nif").values()))[0]; best = (9,)
        for pe in itertools.permutations(range(3)):
            for sg in itertools.product((1, -1), repeat=3):
                R = np.zeros((3, 3)); R[range(3), pe] = sg
                if np.linalg.det(R) < 0: continue
                Z = V @ R; tr = (v.min(0) + v.max(0)) / 2 - (Z.min(0) + Z.max(0)) / 2; e = cKDTree(Z + tr).query(v)[0].mean()
                if e < best[0]: best = (e, R, tr)
        assert best[0] < .01, best[0]; _, R, tr = best; jo, we = m.acc(q["JOINTS_0"])[0], m.acc(q["WEIGHTS_0"])[0]; cj = J["accessors"][q["JOINTS_0"]]["componentType"]
        for ruta, tinte in pone:
            for k, (V, U) in formas(ruta).items():
                if "/hair/hair" in ruta and k != "Hat": continue
                f = tris(ruta, k); P = V @ R + tr; no = normales(P, f); d = NIF.difusas(lee(mal, ruta))[k]; I = Image.open(io.BytesIO(lee(tex, d))).convert("RGBA")
                if "shades" in ruta:                                   # cristal: en el juego es un degradado negro; aquí negro entero (con recorte por alfa se veía hueco)
                    a = np.asarray(I).copy(); L_ = a[..., :3].max(2) < 40; a[L_] = (9, 9, 11, 255); I = Image.fromarray(a)
                al = "/hair/" in ruta and "shades" not in ruta; s = io.BytesIO(); I.save(s, "PNG") if al else I.convert("RGB").save(s, "JPEG", quality=92); B.extend(b"\0" * (-len(B) % 4))
                J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(s.getvalue()))); B.extend(s.getvalue()); J["images"].append(dict(bufferView=len(J["bufferViews"]) - 1, mimeType="image/png" if al else "image/jpeg", name=os.path.basename(d)[:-4]))
                J["textures"].append(dict(J["textures"][0], source=len(J["images"]) - 1)); pb = dict(baseColorTexture=dict(index=len(J["textures"]) - 1), metallicFactor=0, roughnessFactor=.35 if "shades" in ruta else .88)
                if tinte: pb["baseColorFactor"] = [min(1, round((c / 255) ** 1.6 * 3.0, 3)) for c in tinte] + [1]
                J["materials"].append(dict(name=k + ".Mat", doubleSided=True, pbrMetallicRoughness=pb, **(dict(alphaMode="MASK", alphaCutoff=.4) if al else {})))
                at = dict(POSITION=mete(P.astype("<f4"), "VEC3"), NORMAL=mete(no.astype("<f4"), "VEC3"), TEXCOORD_0=mete(U.astype("<f4"), "VEC2"), JOINTS_0=mete(np.tile(jo.astype(CTN[cj]), (len(P), 1)), "VEC4", cj), WEIGHTS_0=mete(np.tile(we.astype("<f4"), (len(P), 1)), "VEC4"))
                J["meshes"].append(dict(name=k + ".001", primitives=[dict(attributes=at, indices=mete(f.astype("<u2").reshape(-1), "SCALAR", 5123, 34963), material=len(J["materials"]) - 1)])); J["nodes"].append(dict(nd, name="P_" + k, mesh=len(J["meshes"]) - 1))
                ni = len(J["nodes"]) - 1; pa = next((x for x in J["nodes"] if J["nodes"].index(nd) in x.get("children", [])), None); (pa["children"] if pa else J["scenes"][0]["nodes"]).append(ni)
    for d in J["nodes"][:]:
        if "mesh" in d and re.search(qu, d["name"]) and not (pone and d["name"] in [f"P_{k}" for r_, _ in pone for k in formas(r_)] and J["nodes"].index(d) >= len(J["nodes"]) - 3): d.pop("mesh"); d.pop("skin", None)
    m.B = bytes(B); m.im = {}; return m


SOMB = -20
CTN = {5121: "u1", 5123: "<u2"}


def egm(ruta, S, A):
    d = lee(mal, ruta)
    if not d: return None
    nv, ns, na = struct.unpack_from("<3I", d, 8); o = 64; T = np.zeros((nv, 3))
    for c in [*S[:ns], *A[:na]]:
        k = struct.unpack_from("<f", d, o)[0]; T += c * k * np.frombuffer(d, "<i2", nv * 3, o + 4).reshape(-1, 3); o += 4 + nv * 6
    return T


def registros():
    L = esm.Lector("fo"); N, E = {}, {}
    for t, fid, fl, i, tam, _ in L.recorre(lambda e: e in (b"NPC_", b"EYES")):
        if t == b"EYES": E[fid] = next((s.rstrip(b"\0").decode("latin-1") for k, s in esm.subregistros(esm.datos(L.buf, i, tam, fl)) if k == b"ICON"), None)
        elif t == b"NPC_":
            r = {k: s for k, s in esm.subregistros(esm.datos(L.buf, i, tam, fl))}; e = r.get(b"EDID", b"").rstrip(b"\0").decode("latin-1")
            N[fid] = r; N.setdefault(e, dict(r, fid=fid))
    return N, E


def normales(v, f):
    n = np.zeros_like(v); c = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    for k in range(3): np.add.at(n, f[:, k], c)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)


def hace(n, N, E):
    fid, telas = PNJ[n]; p = f"{K}/vivo_{n}.glb"; m = M(p)
    base = AQ + f"_base_glb/vivo_{n}.glb"
    if m.J["asset"].get("extras", {}).get("cara"): m = M(base)
    else: os.makedirs(AQ + "_base_glb", exist_ok=True); shutil.copyfile(p, base)
    m = cambia(n, m); r = N[fid]; fid = r.get("fid", fid); S, A = (np.frombuffer(r[k], "<f4") if k in r else np.zeros(50) for k in (b"FGGS", b"FGGA")); B = bytearray(m.B); J = m.J; inf = []
    DIR = {}
    for x in PE.PERS["vivo_" + n]["nifs"]:
        x = x if isinstance(x, str) else x["nif"]
        if "/headgear/" in x or "/hair/" in x or "/head/" in x:
            try:
                for k, g in formas(x).items(): DIR[k.lower()] = (x, *g)
            except Exception as ex: inf.append(f"{os.path.basename(x)}: {ex}")
    for me in J["meshes"]:
        q0 = me["name"].rsplit(".", 1)[0].lower()
        if q0 not in DIR: continue
        ruta, V, U = DIR[q0]; T = None
        for s in ([".egm"] if "/hair/hair" not in ruta else [("no" if q0 == "nohat" else "") + "hat.egm", ".egm"]):
            T = egm(ruta[:-4] + s, S, A)
            if T is not None: break
        if T is None: inf.append(q0 + " sin egm"); continue
        q = me["primitives"][0]["attributes"]; v = m.acc(q["POSITION"]).astype(float); uv = m.acc(q["TEXCOORD_0"]).astype(float); f = m.acc(me["primitives"][0]["indices"]).reshape(-1, 3)
        T = T[:len(V)]; best = None
        for W in (U, np.c_[U[:, 0], 1 - U[:, 1]]):                 # correspondencia por UV sin ambigüedad → afín nif→glb
            t = cKDTree(W); d, i = t.query(uv, k=2); ok = (d[:, 0] < 3e-4) & (d[:, 1] > 2e-3)
            if ok.sum() < 12: continue
            X = np.c_[V[i[ok, 0]], np.ones(ok.sum())]; Af = np.linalg.lstsq(X, v[ok], rcond=None)[0]; e = np.linalg.norm(X @ Af - v[ok], axis=1); g = e < np.median(e) * 3 + 1e-3
            Af = np.linalg.lstsq(X[g], v[ok][g], rcond=None)[0]; e = np.median(np.linalg.norm(X[g] @ Af - v[ok][g], axis=1))
            if best is None or e < best[0]: best = (e, Af)
        if best is None or best[0] > .05:                          # UV en espejo: se prueban los 24 giros de ejes
            for pe in itertools.permutations(range(3)):
                for sg in itertools.product((1, -1), repeat=3):
                    R = np.zeros((3, 3)); R[range(3), pe] = sg
                    if np.linalg.det(R) < 0: continue
                    Z = V @ R; tr = (v.min(0) + v.max(0)) / 2 - (Z.min(0) + Z.max(0)) / 2; e = np.linalg.norm(cKDTree(Z + tr).query(v)[0].mean())
                    if best is None or e < best[0]: best = (e, np.r_[R, tr[None]])
        if best[0] > .05: inf.append(f"{q0} SIN CORRESPONDENCIA {best[0]:.2f}"); continue
        Af = best[1]; d, i = cKDTree(np.c_[V, np.ones(len(V))] @ Af).query(v); w = v + T[i] @ Af[:3]
        na, nb = normales(v, f), normales(w, f); no = m.acc(q["NORMAL"]).astype(float) + nb - na; no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-9
        for at, z in (("POSITION", w), ("NORMAL", no)):
            a = J["accessors"][q[at]]; bv = J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); st = bv.get("byteStride") or 12; z = z.astype("<f4")
            for h in range(len(z)): B[o + h * st:o + h * st + 12] = z[h].tobytes()
            if at == "POSITION": a["min"], a["max"] = [float(c) for c in z.min(0)], [float(c) for c in z.max(0)]
        if n == "sal" and q0 in ("suithat:0",):                     # sombrero echado hacia atrás: con la cámara a 26° el ala le tapaba la cara (§R44)
            ab = np.radians(-SOMB); c_ = w.mean(0) * [1, 1, 1]; c_[1] = w[:, 1].min(); z_ = w - c_; w = np.c_[z_[:, 0], z_[:, 1] * np.cos(ab) - z_[:, 2] * np.sin(ab), z_[:, 1] * np.sin(ab) + z_[:, 2] * np.cos(ab)] + c_ + [0, 1.2, 1.4]
            a = J["accessors"][q["POSITION"]]; bv = J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); st = bv.get("byteStride") or 12; z = w.astype("<f4")
            for h in range(len(z)): B[o + h * st:o + h * st + 12] = z[h].tobytes()
            a["min"], a["max"] = [float(c) for c in z.min(0)], [float(c) for c in z.max(0)]
        inf.append(f"{q0} err {best[0]:.3f}/{d.max():.3f} mueve {np.linalg.norm(w - v, axis=1).max():.2f}")
    for me in J["meshes"] if n == "jeannie" else []:              # cristal de los lentes fuera, queda el armazón: en el juego es transparente y se le ven los ojos (28-dic)
        if not me["name"].startswith("GlassesReading"): continue
        q = me["primitives"][0]; uv = m.acc(q["attributes"]["TEXCOORD_0"]) % 1; f = m.acc(q["indices"]).reshape(-1, 3).astype(int); c = uv[f].mean(1); g = f[~((c[:, 1] > .33) & (c[:, 1] < .58) & (c[:, 0] > .58))]
        a = J["accessors"][q["indices"]]; bv = J["bufferViews"][a["bufferView"]]; o = bv.get("byteOffset", 0) + a.get("byteOffset", 0); z = g.reshape(-1).astype({5123: "<u2", 5125: "<u4", 5121: "u1"}[a["componentType"]]).tobytes()
        B[o:o + len(z)] = z; a["count"] = g.size; a.pop("min", None); a.pop("max", None); inf.append(f"cristal: {len(f) - len(g)} triángulos fuera, quedan {len(g)}")
    def img(im): return Image.open(io.BytesIO(bytes(B[J["bufferViews"][im["bufferView"]].get("byteOffset", 0):][:J["bufferViews"][im["bufferView"]]["byteLength"]])))
    def pon(im, I, cal=93):
        s = io.BytesIO(); I.convert("RGB").save(s, "JPEG", quality=cal); B.extend(b"\0" * (-len(B) % 4)); J["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(s.getvalue()))); B.extend(s.getvalue())
        im["bufferView"] = len(J["bufferViews"]) - 1; im["mimeType"] = "image/jpeg"
    dds = lambda r: Image.open(io.BytesIO(lee(tex, r)))
    ojo = E.get(struct.unpack("<I", r[b"ENAM"])[0]) if b"ENAM" in r else None
    for im in J["images"]:
        k = im["name"].lower()
        if k == "headhuman":
            t = f"textures/characters/facemods/falloutnv.esm/{fid:08x}_0.dds"
            if not lee(tex, t): inf.append("SIN facemod"); continue
            I = img(im).convert("RGB"); F = dds(t).convert("RGB"); F = np.asarray(F.resize(I.size, Image.BICUBIC), float); inf.append(f"facemod media {F.mean((0, 1)).round(0)}")
            pon(im, Image.fromarray(np.clip(np.asarray(I, float) + 2 * (F - 127.5), 0, 255).astype(np.uint8)))
        elif k == "eyedefault" and ojo: pon(im, dds("textures/" + ojo.lower().replace("\\", "/"))); inf.append(os.path.basename(ojo))
        elif k in telas: pon(im, dds(telas[k])); inf.append(k + "→" + os.path.basename(telas[k]))
    J["asset"].setdefault("extras", {})["cara"] = 1; J["buffers"][0]["byteLength"] = len(B); B.extend(b"\0" * (-len(B) % 4))
    j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4)
    open(p + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(B)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)); os.replace(p + ".tmp", p)
    print("==", n, hex(fid), " · ".join(inf), flush=True)


if __name__ == "__main__":
    N, E = registros()
    for n in sys.argv[1:] or PNJ:
        try: hace(n, N, E)
        except Exception as e: print("ERROR", n, repr(e), flush=True)
