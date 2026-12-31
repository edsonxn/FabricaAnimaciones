# -*- coding: utf-8 -*-
"""PNJ REALES de Skyrim SE (31-dic-2026, Gavilán): cara horneada del juego (FaceGen) + tinte de piel y pelo + su ropa del .esm → recetas para actor.hacer.
  receta(edid | formid, armas=…, casco=False) → dict(nifs, tex, …) · hornea(nombre, edid, clips) → modelos_tes/a_<nombre>.glb     (python SIN -I: nifly vive fuera)"""
import json, os, struct, sys
import numpy as np
from PIL import Image
RAIZ = "C:/FabricaAnimaciones"; os.chdir(RAIZ); sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda")
import actor as A  # noqa: E402
import esm, modelo as MO  # noqa: E402
AQ = RAIZ + "/videos/tes_desaparecidos/atlas"; CR = os.path.join(MO.KIT, "bethesda_crudo", "tes"); HOR = AQ + "/pruebas/_tex"; os.makedirs(HOR, exist_ok=True)
QUIERO = (b"NPC_", b"ARMO", b"ARMA", b"OTFT", b"LVLI", b"RACE", b"CLFM", b"LVLN"); _I = {}


def indice(cual="tes"):
    """formid → (tipo, {sub: [bytes…]}) de lo que viste a un PNJ"""
    if cual in _I: return _I[cual]
    esm.ESM.setdefault("tes_db", os.path.dirname(esm.ESM["tes"]) + "/Dragonborn.esm")
    L = esm.Lector(cual); D = {}
    for t, fid, fl, i, tam, _ in L.recorre(lambda e: e in QUIERO):
        if t not in QUIERO: continue
        q = {}
        for st, sd in esm.subregistros(esm.datos(L.buf, i, tam, fl)): q.setdefault(st.decode("latin-1"), []).append(sd)
        D[fid] = (t.decode(), q)
    _I[cual] = D; return D


u32 = lambda b: struct.unpack_from("<I", b)[0]
txt = lambda b: b.rstrip(b"\0").decode("latin-1")


class Juego:
    def __init__(s, cual="tes"): s.c = cual; s.D = indice(cual); s.base = indice("tes") if cual != "tes" else None
    def reg(s, fid):
        if s.base is not None and fid >> 24 == 0: return s.base.get(fid)
        return s.D.get(fid)
    def busca(s, edid): return next((f for f, (t, q) in s.D.items() if t == "NPC_" and txt(q["EDID"][0]).lower() == edid.lower()), None)


def _armo(J, fid, prof=0, pick=0):
    r = J.reg(fid)
    if not r or prof > 6: return []
    t, q = r
    if t == "ARMO": return [fid]
    if t == "LVLI" and q.get("LVLO"): e = [u32(x[4:8]) for x in q["LVLO"]]; todas = bool(q.get("LVLF", [b"\0"])[0][0] & 4); return [z for x in (e if todas else [e[min(pick, len(e) - 1)]]) for z in _armo(J, x, prof + 1, pick)]
    return []


def _arma_nif(J, armo, raza, fem):
    """[(nif, slots)] de una pieza para esa raza"""
    t, q = J.reg(armo); out = []
    for m in q.get("MODL", []):
        if len(m) != 4: continue
        r = J.reg(u32(m))
        if not r or r[0] != "ARMA": continue
        a = r[1]; rz = [u32(a["RNAM"][0])] + [u32(x) for x in a.get("MODL", []) if len(x) == 4]; sl = u32((a.get("BOD2") or a.get("BODT"))[0])
        k = "MOD3" if fem and "MOD3" in a else "MOD2"
        if k in a: out.append((raza in rz, "meshes/" + txt(a[k][0]).replace("\\", "/").lower(), sl))
    b = [x[1:] for x in out if x[0]] or ([x[1:] for x in out][:1]); return b


s_id = lambda J, z: any(b[1] is z for b in J.D.values())


def receta(edid, juego="tes", ropa=None, casco=False, pick=0, verbo=True):
    J = Juego(juego); f = edid if isinstance(edid, int) else J.busca(edid)
    if f is None: raise SystemExit("no hay PNJ " + edid)
    t, q = J.reg(f); q = dict(q); f0 = f; FL = lambda z: struct.unpack_from("<H", z["ACBS"][0], 18)[0]

    def plantilla(z, bit):
        """sigue la plantilla (TPLT, y la 1.ª opción de una lista por nivel) mientras el PNJ herede eso"""
        y = z
        while "TPLT" in y and FL(y) & bit:
            r = J.reg(u32(y["TPLT"][0])); k = pick
            while r and r[0] == "LVLN": r = J.reg(u32(r[1]["LVLO"][min(k, len(r[1]["LVLO"]) - 1)][4:8])); k = 0
            if not r: break
            y = r[1]
        return y
    tr, inv = plantilla(q, 1), plantilla(q, 0x100)
    if tr is not q: f = next(a for a, b in J.D.items() if b[1] is tr) if s_id(J, tr) else f; [q.__setitem__(k, tr[k]) for k in ("RNAM", "WNAM", "QNAM", "HCLF", "NAM6") if k in tr]; q["ACBS"] = tr["ACBS"]
    if "DOFT" not in inv and "DOFT" not in q: inv = plantilla(q, 0xffff)
    if "DOFT" in inv: q["DOFT"] = inv["DOFT"]
    raza = u32(q["RNAM"][0]); fem = bool(u32(q["ACBS"][0]) & 1); rr = J.reg(raza)[1]; ro = []
    if ropa is not None: ar = ropa
    elif "DOFT" in q: ar = [z for x in struct.iter_unpack("<I", J.reg(u32(q["DOFT"][0]))[1]["INAM"][0]) for z in _armo(J, x[0], pick=pick)]
    else: ar = []
    for a in ar:
        if isinstance(a, str): ro.append((a, 0)); continue
        ro += _arma_nif(J, a, raza, fem)
    if not casco: ro = [(n, s) for n, s in ro if not (s & 0b11) or s & 0b100]
    usado = 0
    for _, s in ro: usado |= s
    piel = [(n, s) for a in [u32((q.get("WNAM") or rr["WNAM"])[0])] for n, s in _arma_nif(J, a, raza, fem) if not (s & usado & 0b10001100)] if ropa is None or not any(isinstance(a, str) for a in ropa) else []
    esp = {"tes": "skyrim.esm", "tes_db": "dragonborn.esm"}[juego if f >> 24 or juego == "tes" else "tes"]; cara = f"meshes/actors/character/facegendata/facegeom/{esp}/{f & 0xffffff:08x}.nif"
    qn = struct.unpack("<3f", q["QNAM"][0]) if "QNAM" in q else (.5, .5, .5); hc = None
    if "HCLF" in q: c = J.reg(u32(q["HCLF"][0])); hc = tuple(x / 255 for x in c[1]["CNAM"][0][:3]) if c else None
    d = dict(formid=hex(f), edid=txt(q["EDID"][0]), raza=txt(rr["EDID"][0]), fem=fem, piel_rgb=qn, pelo_rgb=hc, ropa=[n for n, _ in ro], piel=[n for n, _ in piel], cara=cara, alto=struct.unpack_from("<f", q["NAM6"][0])[0] if "NAM6" in q else 1.)
    if verbo: print(json.dumps(d, ensure_ascii=False))
    return d


def _ov(a, b): return np.where(a < .5, 2 * a * b, 1 - 2 * (1 - a) * (1 - b))


def _png(tex):
    """ruta de textura del juego → .png ya extraída (la saca si falta); None si no está"""
    t = tex.replace("\\", "/").lower(); t = t[t.find("textures/"):] if "textures/" in t else "textures/" + t; p = os.path.join(CR, *t.split("/"))[:-4] + ".png"
    if not os.path.exists(p):
        b = MO.bsa.buscar(MO._abre(MO.JUEGOS["tes"]["texturas"]), t)
        if not b: return None
        os.makedirs(os.path.dirname(p), exist_ok=True); MO.a_png(b.lee(t), p)
    return p


def _im(p, tam=None):
    m = Image.open(p).convert("RGBA")
    if tam and m.size != tam: m = m.resize(tam, Image.LANCZOS)
    return np.asarray(m).astype(float) / 255


def _guarda(a, n):
    f = HOR + "/" + n + ".png"; Image.fromarray((a.clip(0, 1) * 255).astype("u1"), "RGBA").save(f); return f


def _tintes(nombre, d, claro=1.):
    """{png del juego: png horneado} con el tinte del FaceGen en la cara, la piel del cuerpo a juego y el pelo de su color"""
    M = {}; f = MO.preparar("tes", [d["cara"]], estricto=False)[0]; q = np.array(d["piel_rgb"]); esp = d["cara"].split("/")[-2]; tint = _png(f"textures/actors/character/facegendata/facetint/{esp}/" + d["cara"].split("/")[-1][:-4] + ".dds")
    for n in f:
        for sh in A.nifly().NifFile(n).shapes:
            t = (sh.textures or {}).get("Diffuse")
            if not t: continue
            p = _png(t); ty = sh.shader.properties.Shader_Type
            if not p or p in M: continue
            if ty == 4:
                a = _im(p); T = _im(tint, (a.shape[1], a.shape[0]))[..., :3] if tint else np.broadcast_to(q, a[..., :3].shape); a[..., :3] = _ov(a[..., :3], T) * claro; M[p] = _guarda(a, nombre + "_cara")
            elif ty == 6:
                a = _im(p); c = np.array(list(sh.shader.properties.hairTintColor)); a[..., :3] = np.clip(a[..., :3] * c * 1.35, 0, 1) * claro; M[p] = _guarda(a, f"{nombre}_pelo{len(M)}")
    for n in MO.preparar("tes", d["piel"] + d["ropa"], estricto=False)[0]:
        for sh in A.nifly().NifFile(n).shapes:
            if getattr(sh.shader.properties, "Shader_Type", 0) != 5: continue
            p = _png(sh.textures["Diffuse"])
            if p and p not in M: a = _im(p); a[..., :3] = _ov(a[..., :3], q) * claro; M[p] = _guarda(a, f"{nombre}_piel{len(M)}")
    return M


_tex0 = A.Glb.tex; _MAPA = {}
_FANT = [False]; _ALFA = set()      # difusas de cejas, barbas, línea del pelo y cicatrices: el juego las MEZCLA; aquí van con recorte


def _tex(s, png, **k):
    png = os.path.normpath(png)
    if png in _ALFA and not k.get("normal"): k["alfa"] = True
    p = _MAPA.get(png, png)
    if _FANT[0] and not k.get("normal"):      # piel de fantasma: la misma pintura, en azul de luz
        a = _im(p); l = (a[..., :3] @ [.3, .59, .11])[..., None]; l = np.clip((l / max(float(np.percentile(l, 92)), .05)), 0, 1) ** .7; a[..., :3] = np.array([.34, .62, .95]) * (.30 + .55 * l) + np.array([.66, .8, .9]) * l ** 3 * .5; p = _guarda(a, "_f_" + os.path.basename(p)[:-4])
    return _tex0(s, p, **k)


A.Glb.tex = _tex


def _recorta(glb, nombres, corte=.42):
    """pone MASK + dos caras a esos materiales del .glb ya escrito"""
    b = open(glb, "rb").read(); n = struct.unpack_from("<I", b, 12)[0]; j = json.loads(b[20:20 + n]); resto = b[20 + n:]
    for m in j["materials"]:
        if m["name"] in nombres and m.get("alphaMode") != "MASK": m.update(alphaMode="MASK", alphaCutoff=corte, doubleSided=True)
    q = json.dumps(j).encode(); q += b" " * (-len(q) % 4); open(glb, "wb").write(b"glTF" + struct.pack("<II", 2, 20 + len(q) + len(resto)) + struct.pack("<I", len(q)) + b"JSON" + q + resto)
AC = "meshes/actors/character/"


def clip(n, fem=False):
    """nombre de la animación → ruta dentro de animations/ (unas viven en male/ o female/)"""
    F = A.anims().archivos; b = AC + "animations/"
    for q in (n, ("female/" if fem else "male/") + n, ("male/" if fem else "female/") + n):
        if b + q + ".hkx" in F: return b + q + ".hkx"
    c = [x for x in F if x.startswith(b) and x.endswith("/" + n + ".hkx")]
    if not c: raise SystemExit("no hay clip " + n)
    return c[0]


def hornea(nombre, edid, clips, armas=(), juego="tes", ropa=None, casco=False, pick=0, quita=(), claro=1., esq=None, mas=(), **k):
    d = receta(edid, juego, ropa, casco, pick); _MAPA.clear(); _MAPA.update({os.path.normpath(a): b for a, b in _tintes(nombre, d, claro).items()})
    MEZ = set(); _ALFA.clear()
    for sh in A.nifly().NifFile(MO.preparar("tes", [d["cara"]], estricto=False)[0][0]).shapes:
        if sh.alpha_property and "eyes" not in sh.name.lower() and "mouth" not in sh.name.lower(): MEZ.add(sh.name); q = _png(sh.textures["Diffuse"]); q and _ALFA.add(os.path.normpath(q))
    n = [x for x in d["ropa"] + d["piel"] + [d["cara"], *mas] if not any(w in x for w in quita)]
    A.hacer("a_" + nombre, n, esq or AC + ("character assets female/skeleton_female.hkx" if d["fem"] else "character assets/skeleton.hkx"), AC + "animations/", {a: clip(b, d["fem"]) if isinstance(b, str) else (clip(b[0], d["fem"]), *b[1:]) for a, b in clips.items()}, armas=armas, opaco=False, fuera=("scb", "blood"), **k); _MAPA.clear()
    _recorta(os.path.join(MO.KIT, "modelos_tes", f"a_{nombre}.glb"), MEZ); return d
