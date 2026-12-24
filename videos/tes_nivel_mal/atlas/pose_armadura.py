# -*- coding: utf-8 -*-
"""Armaduras de Skyrim DE PIE con pose (24-dic-2026): baja los brazos de la pose de enlace; si viene un escudo, lo sujeta al
antebrazo izquierdo (POSE_MODO=escudo) y hornea el clip «escudo» (0 = brazo abajo → 1 = escudo levantado delante de la cara, donde cae la maza). Corre vía NIF_ANIMAR."""
import math, os
import bpy
from mathutils import Matrix, Vector
FPS = 30
def lado(n):
    if " R " in n or n.endswith(".R"): return "R"
    if " L " in n or n.endswith(".L"): return "L"
    return ""
def grupo(n):
    s, m = lado(n), n.lower()
    if s and any(k in m for k in ("pinkie", "ring", "middle", "index", "thumb", "hand", "finger", "forearm")): return "ante" + s
    if s and "upperarm" in m: return "brazo" + s
    return "cuerpo"
arms = [o for o in bpy.data.objects if o.type == "ARMATURE"]
REST = {}
for a in arms:
    for b in a.data.bones: REST.setdefault(b.name, a.matrix_world @ b.matrix_local)
MODO = os.environ.get("POSE_MODO", "")          # "" quieto · escudo · tajo (espada en la derecha) · arco (en la izquierda)
for o in list(bpy.data.objects):                 # fuera sangre, funda y brillos sueltos del arma
    if o.type == "MESH" and any(k in o.name.lower() for k in ("blood", "scb", "glow", "refraction", "flames")): bpy.data.objects.remove(o, do_unlink=True)
ARMA = lambda o: any(k in o.name.lower() for k in ("sword", "bow", "shield"))
piel = [o for o in bpy.data.objects if o.type == "MESH" and o.data.polygons and o.vertex_groups and not ARMA(o)]
esc = [o for o in bpy.data.objects if o.type == "MESH" and o.data.polygons and (ARMA(o) or not o.vertex_groups)]
for o in piel + esc:
    v = [o.matrix_world @ p.co for p in o.data.vertices]
    print("POSE", o.name, len(v), "min", [round(min(p[i] for p in v), 1) for i in range(3)], "max", [round(max(p[i] for p in v), 1) for i in range(3)], flush=True)
def J(s, *claves):
    for n in REST:
        if lado(n) == s and claves[0] in n.lower() and "twist" not in n.lower(): return REST[n].to_translation()
hombro = {s: J(s, "upperarm") for s in "RL"}; codo = {s: J(s, "forearm") for s in "RL"}; mano = {s: J(s, "hand") for s in "RL"}
print("POSE hombro", hombro, "codo", codo, "mano", mano, flush=True)
# 24-dic, corrección: las articulaciones salen de la MALLA (dónde se mezclan los pesos de un hueso y el siguiente), no de los huesos del .nif, que
# venían en otra pose y dejaban el brazo a medias con el arma flotando
def _art():
    ac = {}
    for o in piel:
        nom = {g.index: g.name.lower() for g in o.vertex_groups if g.name in REST}; sd = {g.index: lado(g.name) for g in o.vertex_groups}
        for v in o.data.vertices:
            w = {}
            for g in v.groups:
                if g.group not in nom: continue
                n, s_ = nom[g.group], sd[g.group]
                k = "f" if s_ and "forearm" in n else "u" if s_ and "upperarm" in n else "h" if s_ and any(q in n for q in ("hand", "finger", "thumb", "index", "middle", "ring", "pinkie")) else "c"
                w[(k, s_ if k != "c" else "")] = w.get((k, s_ if k != "c" else ""), 0) + g.weight
            p = o.matrix_world @ v.co
            for s_ in "RL":
                f, u, h, c = (w.get((k, s_), 0) for k in "fuh"), 0, 0, w.get(("c", ""), 0); f, u, h = f
                for q, x in (("hombro", u * c), ("codo", u * f), ("mano", f * h), ("palma", h if h > .6 else 0)):
                    if x > .02: t = ac.setdefault((q, s_), [Vector((0, 0, 0)), 0]); t[0] += p * x; t[1] += x
    return {k: t[0] / t[1] for k, t in ac.items()}
ART = _art(); palma = {}
for s in "RL":
    hombro[s] = ART.get(("hombro", s), hombro[s]); codo[s] = ART.get(("codo", s), codo[s]); mano[s] = ART.get(("mano", s), mano[s]); palma[s] = ART.get(("palma", s), mano[s])
print("POSE malla hombro", hombro, "codo", codo, "mano", mano, "palma", palma, flush=True)
pt = next((REST[n].to_translation() for n in REST if "toe" in n.lower()), None); pf = next((REST[n].to_translation() for n in REST if "foot" in n.lower()), None)
FR = 1 if (pt is None or pf is None or pt.y > pf.y) else -1
sx = {s: (1 if mano[s].x > 0 else -1) for s in "RL"}
print("POSE frente", FR, sx, flush=True)
mez = lambda a, b, k: (Vector(a) * (1 - k) + Vector(b) * k).normalized()
R0 = [(.30, 0, -1), (.18, .30, -1)]    # brazo caído: (x hacia fuera, y al frente, z) de hombro→codo y codo→mano
CL = {   # modo → {lado: [(f, brazo, antebrazo), …]}
    "escudo": {"L": [(0, *R0), (1, (.40, .80, -.05), (-.62, .45, .62))]},
    "tajo": {"R": [(0, (.32, .25, -1), (.10, .95, .18)), (.34, (.55, .10, .80), (.05, -.10, 1)), (.44, (.52, .05, .86), (.05, -.25, 1)), (.56, (.10, .92, -.38), (-.30, 1, -.42)), (.68, (.10, .90, -.42), (-.32, 1, -.45)), (1, (.32, .25, -1), (.10, .95, .18))]},
    "arco": {"L": [(0, *R0), (1, (.30, 1, .06), (.12, 1, .04))], "R": [(0, *R0), (1, (1, -.12, .10), (-.70, .62, .12))]},
}.get(MODO, {})
def G(k):
    g = {"cuerpo": Matrix.Identity(4)}
    for s in "RL":
        KF = CL.get(s, [(0, *R0), (1, *R0)]); d1, d2 = KF[-1][1:]
        for (a, a1, a2), (b, b1, b2) in zip(KF, KF[1:]):
            if a <= k <= b:
                x = (k - a) / (b - a); x = x ** 1.8 if b == .56 else x * x * (3 - 2 * x); d1, d2 = mez(a1, b1, x), mez(a2, b2, x); break
        mx = lambda d: Vector((sx[s] * d[0], FR * d[1], d[2])).normalized()
        d1, d2 = mx(d1), mx(d2)
        R1 = (codo[s] - hombro[s]).normalized().rotation_difference(d1).to_matrix().to_4x4()
        B = Matrix.Translation(hombro[s]) @ R1 @ Matrix.Translation(-hombro[s])
        c2 = B @ codo[s]
        v2 = (B.to_3x3() @ (mano[s] - codo[s])).normalized()
        g["brazo" + s] = B
        g["ante" + s] = Matrix.Translation(c2) @ v2.rotation_difference(d2).to_matrix().to_4x4() @ Matrix.Translation(-c2) @ B
    return g
# a mundo, sin padres ni modificadores
for o in piel + esc:
    m = o.matrix_world.copy(); o.parent = None
    o.data = o.data.copy() if o.data.users > 1 else o.data
    o.data.transform(m); o.matrix_world = Matrix.Identity(4)
    for x in list(o.modifiers): o.modifiers.remove(x)
def pesos(o):
    nom = {g.index: grupo(g.name) for g in o.vertex_groups if g.name in REST}; r = []      # fuera los grupos SBP_* (partes de desmembrado, peso 1 en todo): dejaban el brazo a medias
    for v in o.data.vertices:
        d = {}
        for g in v.groups:
            if g.group in nom: d[nom[g.group]] = d.get(nom[g.group], 0) + g.weight
        t = sum(d.values()) or 1; r.append({k: w / t for k, w in d.items()} or {"cuerpo": 1})
    return r
W = {o.name: pesos(o) for o in piel}
if esc:   # el escudo se coloca en la pose LEVANTADA (cara al frente, centro delante del antebrazo) y se pasa al reposo con la inversa
    vs = [v.co for o in esc for v in o.data.vertices]
    lo = Vector([min(v[i] for v in vs) for i in range(3)]); hi = Vector([max(v[i] for v in vs) for i in range(3)]); ce = (lo + hi) / 2
    eje = min(range(3), key=lambda i: hi[i] - lo[i]); otros = [i for i in range(3) if i != eje]; rad = min(hi[i] - lo[i] for i in otros) / 2
    borde = [v[eje] for v in vs if max(abs(v[i] - ce[i]) for i in otros) > rad * .85]; med = sum(borde) / max(len(borde), 1)
    n = Vector((0, 0, 0)); n[eje] = 1 if (hi[eje] - med) > (med - lo[eje]) else -1          # cara = lado del que sobresale el umbo
    print("POSE escudo", lo, hi, "eje", eje, "borde", med, "cara", n, flush=True)
    LA = "R" if MODO == "tajo" else "L"; g1 = G(0 if MODO == "tajo" else 1); a, b = g1["ante" + LA] @ codo[LA], g1["ante" + LA] @ mano[LA]
    if MODO == "escudo":
        cen = (a + b) / 2 + Vector((0, FR * 7, 0))
        X = Matrix.Translation(cen) @ n.rotation_difference(Vector((0, FR, 0))).to_matrix().to_4x4() @ Matrix.Translation(-ce)
    else:                                                  # el puño del arma es el origen de su .nif
        lar = max(range(3), key=lambda i: hi[i] - lo[i]); u = Vector((0, 0, 0)); u[lar] = 1 if hi[lar] > -lo[lar] else -1
        puno = g1["ante" + LA] @ palma[LA]
        if MODO == "tajo": M_ = u.rotation_difference(Vector((0, FR * .55, .85)).normalized()).to_matrix().to_4x4()
        else:                                              # arco: palas en vertical y el vientre (centro) hacia el blanco
            pal = max((i for i in range(3) if i != lar), key=lambda i: hi[i] - lo[i])
            pun = [v[pal] for v in vs if abs(v[lar]) > .85 * max(hi[lar], -lo[lar])]; cen_ = [v[pal] for v in vs if abs(v[lar]) < .15 * hi[lar]]
            fr = Vector((0, 0, 0)); fr[pal] = 1 if sum(cen_) / max(len(cen_), 1) > sum(pun) / max(len(pun), 1) else -1
            base = Matrix((fr, u.cross(fr), u)).transposed(); dest = Vector((0, FR, 0)); z = Vector((0, 0, 1))
            M_ = (Matrix((dest, z.cross(dest), z)).transposed() @ base.inverted()).to_4x4()
        X = Matrix.Translation(puno) @ M_
    inv = g1["ante" + LA].inverted()
    for o in esc:
        o.data.transform(inv @ X); W[o.name] = [{"ante" + LA: 1}] * len(o.data.vertices)
for a in arms: bpy.data.objects.remove(a, do_unlink=True)
if not esc:
    g = G(0)
    for o in piel:
        for v, w in zip(o.data.vertices, W[o.name]):
            v.co = sum((k * (g[n_] @ v.co) for n_, k in w.items()), Vector((0, 0, 0)))
        o.vertex_groups.clear(); o.data.update()
else:
    ad = bpy.data.armatures.new("maniqui"); arm = bpy.data.objects.new("maniqui", ad); bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    for o in bpy.data.objects: o.select_set(o == arm)
    bpy.ops.object.mode_set(mode="EDIT")
    GR = ["cuerpo", "brazoL", "anteL", "brazoR", "anteR"]
    for n_ in GR:
        e = ad.edit_bones.new(n_); e.head = (0, 0, 0); e.tail = (0, 0, 10)
    bpy.ops.object.mode_set(mode="POSE")
    R = {n_: arm.data.bones[n_].matrix_local.copy() for n_ in GR}
    arm.animation_data_create(); arm.animation_data.action = bpy.data.actions.new(MODO)
    N = 30 if MODO == "tajo" else 15; sc = bpy.context.scene; sc.render.fps, sc.frame_start, sc.frame_end = FPS, 0, N
    for pb in arm.pose.bones: pb.rotation_mode = "QUATERNION"
    for f in range(N + 1):
        sc.frame_set(f); g = G(f / N)
        for n_ in GR:
            pb = arm.pose.bones[n_]; pb.matrix = g[n_] @ R[n_]
            pb.keyframe_insert("location", frame=f); pb.keyframe_insert("rotation_quaternion", frame=f)
    bpy.ops.object.mode_set(mode="OBJECT")
    for o in piel + esc:
        o.vertex_groups.clear(); vg = {n_: o.vertex_groups.new(name=n_) for n_ in GR}
        for i, w in enumerate(W[o.name]):
            for n_, k in w.items(): vg[n_].add([i], k, "REPLACE")
        m = o.modifiers.new("Armature", "ARMATURE"); m.object = arm; o.parent = arm
print("POSE lista", len(piel), len(esc), flush=True)
