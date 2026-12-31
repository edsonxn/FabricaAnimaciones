# -*- coding: utf-8 -*-
"""Arma sitios y utilería del juego SIN Blender (30-dic-2026): lee la geometría de los .nif de FO3/NV en Python puro y escribe el .glb
con trimesh. Hace lo mismo que ciudad_blender.py / nif_a_glb_blender.py para lo que NO se mueve (malla por nif, copias enlazadas, difusa,
alfa por recorte). Los personajes siguen necesitando Blender (personas.py).
  python nucleo/atlas3d/carril_cpu.py --yo fo_misiones_crueles "python -X utf8 videos/fo_misiones_crueles/atlas/nif_cpu.py ciudad <n> …"
                                                              "… nif_cpu.py pieza <n> …"
"""
import io, json, math, os, re, struct, sys
import numpy as np, trimesh
from PIL import Image
RAIZ = "C:/FabricaAnimaciones"; os.chdir(RAIZ); sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda"); sys.path.insert(0, RAIZ + "/videos/fo_misiones_crueles/atlas")
import nif as NIF  # noqa: E402
import modelo as MO  # noqa: E402
MALO = ("bhk", "collision", "editormarker", "marker", "shadow", "occlusion", "portal", "roombound", "glow", "fx")
MF = RAIZ + "/videos/_kit_atlas3d/modelos_fo/"; C = RAIZ + "/videos/_kit_atlas3d/bethesda_crudo/fo/"


def _alto(b, L):
    pass


def mallas(ruta, malo=MALO):
    """[(nombre, V, N, UV, T, difusa|None, alfa)] en coordenadas del nif (Z arriba)."""
    b = open(ruta, "rb").read(); tipos, pos, cad, bs = NIF._bloques(b); dif = NIF.difusas(b); alfa = dict(NIF.ALFA); hijos, tr = {}, {}
    def av(j):
        L = NIF._L(b, pos[j]); n = NIF._net(L, cad); L.u32() if bs > 26 else L.u16()
        f = struct.unpack_from("<13f", b, L.o); L.o += 52; k = L.u32(); L.o += 4 * k; L.i32()
        M = np.eye(4); M[:3, :3] = np.array(f[3:12]).reshape(3, 3) * f[12]; M[:3, 3] = f[:3]; return n, M, L
    out = []
    es_nodo = lambda t: t.endswith("Node") or t in ("NiNode", "BSFadeNode", "NiSwitchNode", "NiBillboardNode", "BSMultiBoundNode", "BSOrderedNode", "BSValueNode", "NiLODNode")
    def baja(j, P):
        if not 0 <= j < len(tipos): return
        t = tipos[j]
        if es_nodo(t):
            n, M, L = av(j)
            if re.search("editormarker|gore", n, re.I): return
            hs = [L.i32() for _ in range(L.u32())]
            for h in hs: baja(h, P @ M)
        elif t in NIF.FORMAS:
            n, M, L = av(j); d = L.i32()
            if any(s in n.lower() for s in malo) or not 0 <= d < len(tipos): return
            g = datos(d, tipos[d])
            if g is None: return
            V, N, U, T = g; W = P @ M; V = V @ W[:3, :3].T + W[:3, 3]
            if N is not None: N = N @ W[:3, :3].T; N = N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-9)
            out.append((n, V, N, U, T, dif.get(n), alfa.get(n, False)))
    def datos(d, t):
        L = NIF._L(b, pos[d]); L.i32(); nv = L.u16(); L.u8(); L.u8(); arr = lambda k: (np.frombuffer(b, "<f4", nv * k, L.o).reshape(nv, k).astype(float), setattr(L, "o", L.o + 4 * nv * k))[0]
        V = arr(3) if L.u8() else None; fl = L.u16(); N = None
        if L.u8():
            N = arr(3)
            if fl & 0xF000: arr(3); arr(3)
        L.o += 16
        if L.u8(): arr(4)
        U = arr(2) if fl & 1 else None; L.u16(); L.i32(); nt = L.u16()
        if V is None: return None
        if t == "NiTriShapeData":
            L.u32()
            if not L.u8(): return None
            T = np.frombuffer(b, "<u2", nt * 3, L.o).reshape(nt, 3).astype(int)
        elif t == "NiTriStripsData":
            ls = [L.u16() for _ in range(L.u16())]; T = []
            if not L.u8(): return None
            for q in ls:
                s = np.frombuffer(b, "<u2", q, L.o).astype(int); L.o += 2 * q; a = np.column_stack([s[:-2], s[1:-1], s[2:]]); a[1::2] = a[1::2][:, [1, 0, 2]]; T.append(a)
            T = np.vstack(T); T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
        else: return None
        return V, N, U, T
    raices = struct.unpack_from("<I", b, pos[-1] + 0)[0] if False else None
    hijo_de = set()
    for j, t in enumerate(tipos):
        if es_nodo(t):
            _, _, L = av(j); hijo_de |= {L.i32() for _ in range(L.u32())}
    for j, t in enumerate(tipos):
        if j not in hijo_de and (es_nodo(t) or t in NIF.FORMAS): baja(j, np.eye(4))
    return out


_MAT = {}


def material(dds, alfa, tope):
    k = (dds, alfa)
    if k in _MAT: return _MAT[k]
    p = os.path.join(C, *dds.split("/"))[:-4] + ".png" if dds else None
    if p and os.path.exists(p):
        im = Image.open(p); im.load(); s = tope / max(im.size)
        if s < 1: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
        f = io.BytesIO()
        if alfa and im.mode == "RGBA": im.save(f, "PNG")
        else: im.convert("RGB").save(f, "JPEG", quality=87)
        f.seek(0); im = Image.open(f); im.load()
        m = trimesh.visual.material.PBRMaterial(name=os.path.basename(dds)[:-4], baseColorTexture=im, roughnessFactor=.9, metallicFactor=0.0, doubleSided=True, **(dict(alphaMode="MASK", alphaCutoff=.5) if alfa and im.mode == "RGBA" else {}))
    else:
        m = trimesh.visual.material.PBRMaterial(name="liso", baseColorFactor=[128, 122, 112, 255], roughnessFactor=.9, metallicFactor=0.0, doubleSided=True)
    _MAT[k] = m; return m


Y_ARRIBA = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1.0]])


def geos(ruta, base, tope, quita=None, solo=None):
    """una geometría por textura."""
    gr = {}
    for n, V, N, U, T, d, a in mallas(ruta):
        if quita and re.search(quita, n, re.I) or solo and not re.search(solo, n, re.I): continue
        gr.setdefault((d, a), []).append((V, N, U, T))
    out = []
    for i, ((d, a), L) in enumerate(gr.items()):
        o = 0; Vs, Ns, Us, Ts = [], [], [], []
        for V, N, U, T in L:
            Vs.append(V); Ns.append(N if N is not None else np.tile([0, 0, 1.0], (len(V), 1))); Us.append(U if U is not None else np.zeros((len(V), 2))); Ts.append(T + o); o += len(V)
        V, N, U, T = map(np.vstack, (Vs, Ns, Us, Ts)); R = Y_ARRIBA[:3, :3]
        m = trimesh.Trimesh(vertices=V @ R.T, faces=T, vertex_normals=N @ R.T, process=False)
        m.visual = trimesh.visual.TextureVisuals(uv=np.column_stack([U[:, 0], 1 - U[:, 1]]), material=material(d, a, tope)); out.append((f"{base}_p{i}", m))
    return out


def rot(rx, ry, rz):
    """Euler(-rx,-ry,-rz,'XYZ') de Blender = Rz·Ry·Rx"""
    a, b, c = -rx, -ry, -rz; X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]); Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]); Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return Z @ Y @ X


def escribe(salida, refs, centro, tope=512, extra=None):
    """refs = [[nif relativo «meshes/…», x, y, z, rx, ry, rz, escala], …]"""
    un = sorted({r[0] for r in refs}); _, falta = MO.preparar("fo", un, estricto=False)
    if falta: print("  sin sacar:", len(falta), falta[:6])
    sc = trimesh.Scene(); G, cuenta, ok = {}, {}, 0; YI = np.linalg.inv(Y_ARRIBA)
    for r in refs:
        ruta = os.path.join(C, *r[0].split("/")); b = os.path.splitext(os.path.basename(r[0]))[0]
        if r[0] not in G:
            try: G[r[0]] = geos(ruta, b, tope, **(extra or {}).get(r[0], {})) if os.path.exists(ruta) else []
            except Exception as e: print("  FALLA", b, repr(e)[:110]); G[r[0]] = []      # noqa: BLE001
            for g, m in G[r[0]]: sc.geometry[g] = m
        M = np.eye(4); M[:3, :3] = rot(*r[4:7]) * r[7]; M[:3, 3] = [r[1] - centro[0], r[2] - centro[1], r[3] - centro[2]]; M = Y_ARRIBA @ M @ YI
        i = cuenta[b] = cuenta.get(b, -1) + 1; ok += 1
        for q, (g, _) in enumerate(G[r[0]]): sc.graph.update(frame_from="world", frame_to=f"{b}_{i:03d}" + (f"_p{q}" if q else ""), matrix=M, geometry=g)
    b = sc.export(file_type="glb"); open(salida + ".tmp", "wb").write(b); os.replace(salida + ".tmp", salida); print("GLB", os.path.basename(salida), ok, "refs", len(G), "modelos", round(len(b) / 2 ** 20, 1), "MB", flush=True)


def corta(n, z, salida):
    """quita los triángulos por encima de z (unidades del juego sobre el centro) → casa de muñecas sin techo (lo que hacía corta_blender.py)."""
    s = trimesh.load(MF + f"sec_{n}.glb", process=False, force="scene"); o = trimesh.Scene(); q = 0
    for nd in s.graph.nodes_geometry:
        M, g = s.graph[nd]; m = s.geometry[g]; y = trimesh.transform_points(m.vertices, M)[:, 1]; a = (y[m.faces] > z).any(1)
        if a.all(): continue
        if not a.any(): o.geometry.setdefault(g, m) if hasattr(o.geometry, "setdefault") else None; o.graph.update(frame_from="world", frame_to=nd, matrix=M, geometry=g); continue
        q += 1; r = m.copy(); r.update_faces(~a); r.remove_unreferenced_vertices(); k = f"{nd}_corte"; o.geometry[k] = r; o.graph.update(frame_from="world", frame_to=nd, matrix=M, geometry=k)
    b = o.export(file_type="glb"); open(MF + salida + ".glb", "wb").write(b); print("CORTE", salida, q, "piezas cortadas", round(len(b) / 2 ** 20, 1), "MB")


def ciudad(n, sufijo=""):
    import pueblos as PU
    S = PU.SITIOS.get(n) or PU.INTER[n]; d = json.load(open(C + S["refs"] + "_wl.json", encoding="utf-8")); R = d["refs"]
    if n in PU.INTER:
        R = [r for r in R if S["z"][0] <= r[3] <= S["z"][1]]; cj = S.get("caja") or [-1e9, -1e9, 1e9, 1e9]; cen = S["centro"]; inc = PU.BASE + ",decals/"; q = "lod,effects,fx,lightpollution,marker,collision,occlusion"
    else:
        x, y, z = S["centro"]; z = z if z is not None else PU.z_land(S["refs"], x, y); c = S["ciudad"]; cj = [x - c, y - c, x + c, y + c]; cen = [x, y, z]; inc = S.get("incluye", PU.BASE); q = S.get("q0", PU.QUITA) + S.get("quita", "")
        k = S.get("sin_caja")
        if k: R = [r for r in R if not (k[0] <= r[1] <= k[2] and k[1] <= r[2] <= k[3] and r[3] >= k[4])]
    inc, q = [i for i in inc.split(",") if i], [i for i in q.split(",") if i]
    if len(cj) == 4 and cj[3] < cj[1]: cj = [min(cj[0], cj[2]), min(cj[1], cj[3]), max(cj[0], cj[2]), max(cj[1], cj[3])]
    sel = [r for r in R if any(i in r[0] for i in inc) and not any(i in r[0] for i in q) and cj[0] <= r[1] <= cj[2] and cj[1] <= r[2] <= cj[3]]
    escribe(MF + f"sec_{n}{sufijo}.glb", sel, cen)
    xs, ys, zs = ([s[k] for s in sel] for k in (1, 2, 3)); json.dump(dict(centro=cen, n=len(sel), bbox=[min(xs), min(ys), min(zs), max(xs), max(ys), max(zs)]), open(MF + f"sec_{n}{sufijo}.json", "w", encoding="utf-8"), indent=1)
    if S.get("corte"): corta(n, S["corte"] - cen[2], f"sec_{n}_abierto")


def pieza(n):
    import sacar_modelos as SM
    e = SM.PEDIDO[n]; e = [e] if isinstance(e, str) else e; refs = []
    for x in e:
        r, p = (x.split("@") + [None])[:2]; p = [float(v) for v in p.split(",")] if p else [0, 0, 0]; refs.append([r, *p[:3], 0, 0, math.radians(p[3]) if len(p) > 3 else 0, 1])
    escribe(MF + n + ".glb", refs, [0, 0, 0], tope=1024)


if __name__ == "__main__":
    for n in sys.argv[2:]: globals()[sys.argv[1]](n, *(["_prueba"] if os.environ.get("PRUEBA") else [])) if sys.argv[1] == "ciudad" else pieza(n)
