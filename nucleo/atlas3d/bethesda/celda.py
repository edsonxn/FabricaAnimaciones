# -*- coding: utf-8 -*-
"""SALAS REALES de Skyrim SE (celdas de interior) → .glb «casa de muñecas» para el Kit Atlas (29-dic-2026, tes_enemigos_mal).
Sin Blender ni GPU: lee la celda del .esm (cada pieza en su sitio), hornea las mallas con nifly y QUITA lo que estorba a la cámara: el techo
(todo lo que mira hacia abajo o pasa de `tope`) y las paredes que le dan la espalda a la cámara. Datos del juego: nunca a git.
  python -X utf8 nucleo/atlas3d/bethesda/celda.py planta BleakFallsBarrow02 <salida.png>     planta con refs, actores y rejilla en unidades del juego
  from celda import refs, arma, vista
"""
import io
import json
import os
import struct
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import actor as A  # noqa: E402
import esm  # noqa: E402
import modelo as MO  # noqa: E402
_L, _B = None, None
MALO = ("bhk", "collision", "editormarker", "marker", "occlusion", "portal", "roombound")


def _bases():
    """formid → (tipo, modelo, EDID) de todo lo que se puede colocar (y los PNJ/criaturas)"""
    global _L, _B
    if _B is None:
        c = os.path.join(MO.KIT, "bethesda_crudo", "tes", "_bases.json")
        _L = esm.Lector("tes")
        if os.path.exists(c): _B = {int(k): v for k, v in json.load(open(c)).items()}
        else:
            _B = {}
            for t, fid, fl, i, tam, _ in _L.recorre(lambda e: e in esm.CON_MODELO or e in (b"NPC_", b"LVLN")):
                if t in (b"GRUP", b"CELL"): continue
                ed = mo = ""
                for st, sd in esm.subregistros(esm.datos(_L.buf, i, tam, fl)):
                    if st == b"EDID": ed = sd.rstrip(b"\0").decode("latin-1")
                    elif st == b"MODL" and not mo: mo = sd.rstrip(b"\0").decode("latin-1").replace("\\", "/").lower()
                _B[fid] = [t.decode(), mo, ed]
            json.dump(_B, open(c, "w"))
    return _B


def refs(celda):
    """[(tipo, modelo, edid, x, y, z, rx, ry, rz, escala)] de una celda de interior (REFR + ACHR)"""
    B = _bases(); fid0, out = None, []
    for t, fid, fl, i, tam, pila in _L.recorre(lambda e: e == b"CELL"):
        if t == b"CELL":
            if fid0 is None and any(st == b"EDID" and sd.rstrip(b"\0").decode("latin-1").lower() == celda.lower() for st, sd in esm.subregistros(esm.datos(_L.buf, i, tam, fl))): fid0 = fid
        elif t in (b"REFR", b"ACHR") and fid0 is not None:
            if not any(g in (6, 8, 9, 10) and struct.unpack("<I", e)[0] == fid0 for e, g in pila): continue
            b = p = None; s = 1.
            for st, sd in esm.subregistros(esm.datos(_L.buf, i, tam, fl)):
                if st == b"NAME": b = struct.unpack("<I", sd)[0]
                elif st == b"DATA": p = struct.unpack_from("<6f", sd)
                elif st == b"XSCL": s = struct.unpack("<f", sd)[0]
            if b in B and p: out.append((("ACHR" if t == b"ACHR" else B[b][0]), B[b][1], B[b][2], *p, s))
    if fid0 is None: raise SystemExit("no hay celda " + celda)
    return out


def mat(r):
    x, y, z, rx, ry, rz, s = r[3:10]; rx, ry, rz = -rx, -ry, -rz; cx, sx, cy, sy, cz, sz = np.cos(rx), np.sin(rx), np.cos(ry), np.sin(ry), np.cos(rz), np.sin(rz)
    R = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    m = np.eye(4); m[:3, :3] = R * s; m[:3, 3] = x, y, z; return m


def altura(land, x, y):
    """altura del terreno (LAND de esm.Lector.saca) en (x, y) del juego, interpolada"""
    x, y = np.asarray(x, float), np.asarray(y, float); out = np.zeros(x.shape)
    for k, v in land.items():
        cx, cy = [int(q) * 4096 for q in k.split(",")]; m = (x >= cx) & (x < cx + 4096) & (y >= cy) & (y < cy + 4096)
        if m.any():
            A_ = np.array(v["alt"]); gx, gy = (x[m] - cx) / 128, (y[m] - cy) / 128; i, j = np.minimum(gx.astype(int), 31), np.minimum(gy.astype(int), 31); fx, fy = gx - i, gy - j
            out[m] = A_[j, i] * (1 - fx) * (1 - fy) + A_[j, i + 1] * fx * (1 - fy) + A_[j + 1, i] * (1 - fx) * fy + A_[j + 1, i + 1] * fx * fy
    return out


def ovalo(rx, ry, sem=1., cx=0., cy=0., k=.05):
    """contorno irregular para `forma`: óvalo de radios rx, ry (unidades del juego) con borde roto"""
    def f(P):
        x, y = (P[:, 0] - cx) / rx, (P[:, 1] - cy) / ry; a = np.arctan2(y, x)
        return np.hypot(x, y) - (1 + k * np.sin(2 * a + sem) + k * .8 * np.sin(5 * a + sem * 2.3) + k * .45 * np.sin(13 * a + sem * 4.1) + k * .3 * np.sin(29 * a + sem * 7.7))
    f.r = max(rx, ry); return f


def _corta(P, N, uv, col, F, forma, fino=9.):
    """parte en 4 los triángulos que cruzan el contorno hasta lados < fino y tira los de fuera"""
    for _ in range(9):
        d = forma(P); D = d[F]; den, fue = (D < 0).all(1), (D > 0).all(1); T = P[F][:, :, :2]; L = np.max([np.linalg.norm(T[:, i] - T[:, (i + 1) % 3], axis=1) for i in range(3)], 0); C2 = T.mean(1); cerca = np.abs(forma(np.c_[C2, C2[:, 0] * 0])) * forma.r < L * 1.2
        parte = (~(den | fue) | (cerca & (L > 200))) & (L > fino)
        if not parte.any(): break
        Q = F[parte]; e = np.sort(np.concatenate([Q[:, [0, 1]], Q[:, [1, 2]], Q[:, [2, 0]]]), 1); u, inv = np.unique(e, axis=0, return_inverse=True); inv = inv.ravel(); n = len(P); m = len(Q); a, b, c = [n + inv[i * m:(i + 1) * m] for i in range(3)]
        P, N, uv, col = [np.concatenate([q, (q[u[:, 0]] + q[u[:, 1]]) / 2]) for q in (P, N, uv, col)]
        F = np.concatenate([F[~parte], np.stack([Q[:, 0], a, c], 1), np.stack([a, Q[:, 1], b], 1), np.stack([c, b, Q[:, 2]], 1), np.stack([a, b, c], 1)])
    d = forma(P); return P, N, uv, col, F[(d[F] < 0).sum(1) >= 2]


def arma(nombre, sel, centro, cam=0., abre=50., tope=420., suelo=None, quita=(), techo=-.35, salida=None, brillo=None, tex=1024, recorta=None, forma=None, piso=None, fondo=None):
    """sel = refs (o tuplas iguales) · centro (x, y, z) del juego = origen del .glb, con z en el PISO · cam = azimut del juego (grados, 0 = +x, 90 = +y) desde donde mira la cámara, ± `abre`
    tope: altura máxima sobre el piso · quita: trozos de ruta que no entran · recorta(P Nx3 relativo al centro) → máscara de vértices que SÍ entran · brillo: {trozo: [r,g,b]} emisivo
    forma: f(P) → <0 dentro (ver `ovalo`): corta la sala con ese contorno (parte los triángulos grandes del borde) · fondo: tira lo que queda entero bajo esa altura · piso: (textura .dds, z, medida de la loseta) = suelo que rellena la forma"""
    PN = A.nifly(); sel = [r for r in sel if r[1].endswith(".nif") and not any(q in r[1] for q in ("marker", "/fx", "effects/", *quita))]
    ruta = lambda m: m if m.startswith("meshes/") else "meshes/" + m
    un = sorted({ruta(r[1]) for r in sel}); rutas, falta = MO.preparar("tes", un, estricto=False); crudo = os.path.join(MO.KIT, "bethesda_crudo", "tes"); G = A.Glb(); K, mats = {}, {}
    if falta: print("   faltan:", len(falta), falta[:5])

    def pon(k, P, n, uv, col, F):
        if forma: P, n, uv, col, F = _corta(P, n, uv, col, F, forma)
        if not len(F): return
        u, inv = np.unique(F, return_inverse=True); q = mats[k]; q["V"].append(P[u]); q["N"].append(n[u]); q["uv"].append(uv[u]); q["C"].append(col[u]); q["F"].append(inv.reshape(-1, 3) + q["n"]); q["n"] += len(u)
    a0, a1 = [np.array([np.cos(np.radians(q)), np.sin(np.radians(q)), 0]) for q in (cam - abre, cam + abre)]; C = np.array(centro, float)
    for r in sel:
        f = os.path.join(crudo, *ruta(r[1]).split("/"))
        if f not in K:
            K[f] = []
            if os.path.exists(f):
                nf = PN.NifFile(f)
                for sh in nf.shapes:
                    if any(q in sh.name.lower() for q in MALO) or "Effect" in type(sh.shader).__name__ or "effect" in (sh.shader_block_name or "").lower(): continue
                    X = A.M4(sh.transform); nd = sh.parent
                    while nd is not None: X = A.M4(nd.transform) @ X if nd.name != getattr(nf.rootNode, "name", None) else X; nd = nd.parent
                    V = np.array([list(v)[:3] for v in sh.verts], float); F = np.array([list(t)[:3] for t in sh.tris], int).reshape(-1, 3); uv = np.array([list(q)[:2] for q in sh.uvs], float); N = np.array([list(q)[:3] for q in (sh.normals or [])], float)
                    if not len(F) or len(uv) != len(V): continue
                    if len(N) != len(V):
                        N = np.zeros_like(V); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); [np.add.at(N, F[:, i], fn) for i in range(3)]
                    V = V @ X[:3, :3].T + X[:3, 3]; N = N @ X[:3, :3].T; col = np.array([list(q)[:3] for q in (sh.colors or [])], float); tx = {a: b.replace("\\", "/").lower() for a, b in (sh.textures or {}).items() if b}; al = sh.alpha_property; corte = bool(al and al.properties.flags & 512); mezcla = bool(al and al.properties.flags & 1) and not corte
                    dos = bool(getattr(sh.shader, "flags2_test", lambda q: False)(16)) if hasattr(sh.shader, "flags2_test") else corte
                    if mezcla: continue
                    p = lambda q: os.path.join(crudo, *(q[q.find("textures/"):] if "textures/" in q else "textures/" + q).split("/"))[:-4] + ".png"
                    d = tx.get("Diffuse", ""); k = (d, corte, dos)
                    if k not in mats:
                        m = dict(name=os.path.basename(d)[:-4] or "liso", pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=.9, **({} if d else dict(baseColorFactor=[.07, .06, .05, 1]))))
                        if d and os.path.exists(p(d)): m["pbrMetallicRoughness"]["baseColorTexture"] = dict(index=G.tex(p(d), tope=tex, alfa=corte))
                        nn = tx.get("Normal", "")
                        if nn.endswith("_n.dds") and os.path.exists(p(nn)): m["normalTexture"] = dict(index=G.tex(p(nn), tope=tex, normal=True))
                        if corte: m.update(alphaMode="MASK", alphaCutoff=.4)
                        if dos or corte: m["doubleSided"] = True
                        for q, c in (brillo or {}).items():
                            if q in d or q in r[1]: m["emissiveFactor"] = list(c); m["emissiveTexture"] = dict(m["pbrMetallicRoughness"]["baseColorTexture"])
                        G.mt.append(m); mats[k] = dict(i=len(G.mt) - 1, V=[], N=[], uv=[], C=[], F=[], n=0)
                    K[f].append((V, N, uv, col, F, k, corte or dos))
        M = mat(r)
        for V, N, uv, col, F, k, lib in K[f]:
            P = V @ M[:3, :3].T + M[:3, 3] - C; n = N @ M[:3, :3].T; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); fn /= np.maximum(np.linalg.norm(fn, axis=1, keepdims=True), 1e-9); z = P[F][:, :, 2]
            ok = z.min(1) < tope
            if fondo is not None: ok &= z.max(1) > fondo
            if not lib:
                ok &= ~((fn[:, 2] < techo) & (z.min(1) > 130)); esp = np.maximum(fn @ a0, fn @ a1) < -.05; ok &= ~(esp & (np.abs(fn[:, 2]) < .75) & (z.max(1) > 90))      # techo · pared que da la espalda
            if recorta is not None: ok &= recorta(P)[F].any(1)
            if not ok.any(): continue
            pon(k, P, n, uv, col if len(col) == len(V) else np.ones((len(V), 3)), F[ok])
    if piso:
        t, z, w = piso; r = forma.r * 1.3; k = ("piso", False, False); t = t.lower(); MO.preparar_texturas("tes", [t]) if hasattr(MO, "preparar_texturas") else None; f = os.path.join(crudo, *t.split("/"))[:-4] + ".png"
        if not os.path.exists(f): raise SystemExit("falta la textura del piso " + f)
        G.mt.append(dict(name="piso", pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=.95, baseColorTexture=dict(index=G.tex(f, tope=tex, alfa=False))))); mats[k] = dict(i=len(G.mt) - 1, V=[], N=[], uv=[], C=[], F=[], n=0)
        m = 65 if callable(z) else 25; q = np.linspace(-r, r, m); X, Y = np.meshgrid(q, q); Z = z(X.ravel(), Y.ravel()) if callable(z) else np.full(X.size, float(z)); P = np.c_[X.ravel(), Y.ravel(), Z]; i = (np.arange(m - 1)[:, None] * m + np.arange(m - 1)).ravel(); F = np.concatenate([np.stack([i, i + 1, i + m + 1], 1), np.stack([i, i + m + 1, i + m], 1)])
        Q = Z.reshape(m, m); gy, gx = np.gradient(Q, q[1] - q[0]); n = np.c_[-gx.ravel(), -gy.ravel(), np.ones(m * m)]; n /= np.linalg.norm(n, axis=1, keepdims=True); pon(k, P, n, P[:, :2] / w, np.ones((len(P), 3)), F)
    C4 = A.C4[:3, :3]; ms, nodos, nt = [], [], 0
    for k, q in mats.items():
        if not q["n"]: continue
        V, N, F = np.concatenate(q["V"]) @ C4.T, np.concatenate(q["N"]) @ C4.T, np.concatenate(q["F"]); nt += len(F); at = dict(POSITION=G.acc(V.astype("f"), "VEC3", 34962, True), NORMAL=G.acc(N.astype("f"), "VEC3", 34962), TEXCOORD_0=G.acc(np.concatenate(q["uv"]).astype("f"), "VEC2", 34962), COLOR_0=G.acc(np.concatenate(q["C"]).clip(0, 1).astype("f"), "VEC3", 34962))
        ms.append(dict(name=G.mt[q["i"]]["name"], primitives=[dict(attributes=at, indices=G.acc(F.astype("I").ravel(), "SCALAR", 34963), material=q["i"])])); nodos.append(dict(name=f"p{len(ms)}_{ms[-1]['name']}", mesh=len(ms) - 1))
    J = dict(asset=dict(version="2.0", generator="Fabrica celda.py"), scene=0, scenes=[dict(nodes=list(range(len(nodos))))], nodes=nodos, meshes=ms, materials=G.mt, accessors=G.a, bufferViews=G.v, buffers=[dict(byteLength=len(G.b) + (-len(G.b) % 4))], samplers=[dict(wrapS=10497, wrapT=10497, magFilter=9729, minFilter=9987)], images=G.im, textures=G.tx)
    b = bytes(G.b) + b"\0" * (-len(G.b) % 4); j = json.dumps(J).encode(); j += b" " * (-len(j) % 4); f = salida or os.path.join(MO.KIT, "modelos_tes", nombre + ".glb")
    open(f, "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(j) + len(b)) + struct.pack("<I", len(j)) + b"JSON" + j + struct.pack("<I", len(b)) + b"BIN\0" + b); print(f"{nombre}: {len(sel)} piezas, {nt} triángulos, {os.path.getsize(f) // 1024} KB", flush=True); return f


def vista(glb, giro=0., incl=45., px=1400, ss=1, marca=()):
    """vista ortográfica en CPU de un .glb estático. giro 0 = cámara al sur (+z del .glb = −y del juego), + = hacia el este · marca [(x, y, z, texto)] en unidades del juego desde el centro"""
    from PIL import Image, ImageDraw
    A._RA = A._RA or A._raster(); j, acc, img = A.lee(glb); g, i_ = np.radians(-giro), np.radians(incl); Ry = np.array([[np.cos(g), 0, np.sin(g)], [0, 1, 0], [-np.sin(g), 0, np.cos(g)]]); Rx = np.array([[1, 0, 0], [0, np.cos(i_), -np.sin(i_)], [0, np.sin(i_), np.cos(i_)]]); T = Rx @ Ry; P = []
    for m in j["meshes"]:
        p = m["primitives"][0]; a = p["attributes"]; V = acc(a["POSITION"]) @ T.T; F = acc(p["indices"]).reshape(-1, 3).astype(int); N = acc(a["NORMAL"]) @ T.T; M = j["materials"][p["material"]]
        if not M.get("doubleSided"): F = F[np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])[:, 2] > 0]
        P.append((V, F, acc(a["TEXCOORD_0"]).astype(float), N, M))
    al = np.concatenate([p[0] for p in P]); lo, hi = al.min(0), al.max(0); k = px * ss / max(hi[0] - lo[0], hi[1] - lo[1]); W, H = int((hi[0] - lo[0]) * k) + 1, int((hi[1] - lo[1]) * k) + 1; Z, I, alf = np.full((H, W), -1e18), np.zeros((H, W, 3)), np.zeros((H, W)); L = np.array([-.4, .7, .6]); L /= np.linalg.norm(L)
    for V, F, uv, N, m in P:
        X = np.stack([(V[:, 0] - lo[0]) * k, (hi[1] - V[:, 1]) * k, V[:, 2]], 1).astype(float); b = m["pbrMetallicRoughness"].get("baseColorTexture"); tx = np.array(Image.open(io.BytesIO(img(b["index"]))).convert("RGBA")) if b else np.full((2, 2, 4), 150, "u1")
        A._RA(X, F, uv, N.astype(float), tx, np.zeros(3), np.ones(3) * 1.5, 100. if m.get("alphaMode") == "MASK" else 0., Z, I, L, alf)
    im = Image.fromarray((np.dstack([I, alf]).clip(0, 1) * 255).astype("u1"), "RGBA"); d = ImageDraw.Draw(im)
    for x, y, z, s in marca:
        q = T @ np.array([x, z, -y]); c = ((q[0] - lo[0]) * k, (hi[1] - q[1]) * k); d.ellipse([c[0] - 5, c[1] - 5, c[0] + 5, c[1] + 5], fill="#ff3020"); d.text((c[0] + 7, c[1] - 6), s, fill="#ffe060")
    return im.resize((W // ss, H // ss), Image.LANCZOS) if ss > 1 else im


def planta(celda, salida, busca="", px=1800):
    from PIL import Image, ImageDraw
    R = refs(celda); P = np.array([r[3:6] for r in R]); lo, hi = P.min(0) - 300, P.max(0) + 300; k = px / max(hi[0] - lo[0], hi[1] - lo[1]); im = Image.new("RGB", (int((hi[0] - lo[0]) * k), int((hi[1] - lo[1]) * k)), "#181818"); d = ImageDraw.Draw(im); q = lambda x, y: ((x - lo[0]) * k, (hi[1] - y) * k)
    for v in range(int(lo[0] // 1000) * 1000, int(hi[0]), 1000): d.line([q(v, lo[1]), q(v, hi[1])], fill="#333"); d.text(q(v, hi[1] - 20), str(v), fill="#8af")
    for v in range(int(lo[1] // 1000) * 1000, int(hi[1]), 1000): d.line([q(lo[0], v), q(hi[0], v)], fill="#333"); d.text(q(lo[0], v), str(v), fill="#8af")
    zz = np.percentile(P[:, 2], [2, 98])
    for r in R:
        x, y = q(r[3], r[4]); c = int(np.clip((r[5] - zz[0]) / max(zz[1] - zz[0], 1), 0, 1) * 200); d.point((x, y), fill=(60 + c, 110, 255 - c))
        if r[0] in ("ACHR",) or (busca and any(b in (r[1] + r[2]).lower() for b in busca.split("|"))): d.ellipse([x - 3, y - 3, x + 3, y + 3], fill="#ff4030" if r[0] == "ACHR" else "#40ff60"); d.text((x + 5, y - 5), f"{(r[2] or os.path.basename(r[1]))[:22]} z{r[5]:.0f}", fill="#ffe")
    im.save(salida); print(celda, len(R), "refs", [r[2] for r in R if r[0] == "ACHR"][:60])


if __name__ == "__main__":
    if sys.argv[1] == "planta": planta(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "")
