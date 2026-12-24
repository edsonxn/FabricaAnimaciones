# -*- coding: utf-8 -*-
"""El GIGANTE de Skyrim levanta la maza y golpea (24-dic-2026), horneado por código como aleteo_dragon.py (los .hkx de SE no se
leen). Corre en Blender vía NIF_ANIMAR con giant.nif + giantclub.nif. Un clip de 2,6 s: impacto en 1,38 s (f = .53)."""
import math
import bpy
from mathutils import Matrix, Vector
FPS, PER = 30, 2.6
N = round(PER * FPS)
arms = [o for o in bpy.data.objects if o.type == "ARMATURE"]
arm = max(arms, key=lambda o: len(o.data.bones))
REST = {b.name: (arm.matrix_world @ b.matrix_local) for b in arm.data.bones}
INV = arm.matrix_world.inverted()
def H(sub):
    return next((n for n in REST if sub in n), None)
print("GIGANTE huesos", len(REST), sorted(REST)[:70], flush=True)
AX, AY, AZ = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))
def lado(n):
    if " R " in n or n.endswith(".R"): return "R"
    if " L " in n or n.endswith(".L"): return "L"
    return ""
def grupo(n):
    s = lado(n)
    if s and any(k in n for k in ("Pinkie", "Ring", "Middle", "Index", "Thumb", "Hand")): return "mano" + s
    if s and "Forearm" in n: return "ante" + s
    if s and ("UpperArm" in n or "Upperarm" in n): return "brazo" + s
    if s and "Clavicle" in n: return "clav" + s
    if any(k in n for k in ("Head", "Jaw", "Mouth", "Brow", "Neck")): return "cabeza"
    if "Spine2" in n: return "torso2"
    if "Spine1" in n: return "torso1"
    if any(k in n for k in ("Thigh", "Calf", "Foot", "Toe")): return "pierna"
    return "cuerpo"
def J(n):
    return REST[n].to_translation()
hombro = {s: J(H(f"NPC {s} UpperArm")) if H(f"NPC {s} UpperArm") else None for s in "RL"}
codo = {s: J(H(f"NPC {s} Forearm [")) if H(f"NPC {s} Forearm [") else None for s in "RL"}
if not hombro["R"]:                                  # PyNifly renombra «NPC UpperArm.R»
    hombro = {s: J(next(n for n in REST if "UpperArm" in n and lado(n) == s)) for s in "RL"}
    codo = {s: J(next(n for n in REST if "Forearm" in n and "Twist" not in n and lado(n) == s)) for s in "RL"}
mano = {s: J(next(n for n in REST if "Hand" in n and lado(n) == s)) for s in "RL"}
esp1 = J(next(n for n in REST if "Spine1" in n)); esp2 = J(next(n for n in REST if "Spine2" in n)); cue = J(next(n for n in REST if "Neck" in n))
print("GIGANTE hombro", hombro, "codo", codo, "mano", mano, flush=True)
sx = {s: (1 if mano[s].x > 0 else -1) for s in "RL"}
pie = J(next(n for n in REST if "Toe0" in n)); tal = J(next(n for n in REST if "Foot" in n))
FR = 1 if pie.y > tal.y else -1                       # hacia dónde mira (+Y o -Y)
print("GIGANTE frente", FR, "lado R", sx["R"], flush=True)
# la maza: al puño MZ, siguiendo la línea del antebrazo
maza = [o for o in bpy.data.objects if o.type == "MESH" and ("club" in o.name.lower() or not any(m.type == "ARMATURE" for m in o.modifiers))]
maza = [o for o in maza if o.data.polygons and not o.vertex_groups]
print("MAZA", [(o.name, len(o.data.vertices)) for o in maza], flush=True)
import os, numpy as np
P_ = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(os.environ["NIF_ANIMAR"])), "gig_pose.py"), encoding="utf-8").read(), P_)
POSE = P_["Pose"]({k: tuple(v) for k, v in hombro.items()}, {k: tuple(v) for k, v in codo.items()}, {k: tuple(v) for k, v in mano.items()}, tuple(esp1), tuple(esp2), tuple(cue), FR, sx)
MZ = P_["MZ"]
def pose(f): return {k: Matrix(M.tolist()) for k, M in POSE(f).items()}
def giro(p, g, eje):
    return Matrix.Translation(p) @ Matrix.Rotation(math.radians(g), 4, eje) @ Matrix.Translation(-p)
# el PUÑO (24-dic): el mango cruza la palma en la línea de los nudillos (índice hacia arriba) y los dedos se cierran sobre él; la muñeca se
# ladea MUNECA grados (gig_pose.py)
def D_(k, s=MZ): return next(n for n in REST if k in n and lado(n) == s)
NUD = (J(D_("Index1")) + J(D_("Pinkie1"))) / 2; YEM = (J(D_("Index3")) + J(D_("Pinkie3"))) / 2; PUL = J(D_("Thumb2"))
PUNO = NUD * .5 + YEM * .22 + PUL * .28
D_NUEVA = Vector((sx[MZ] * .30, FR * .94, .12)).normalized()
CURVA = {"1": 48, "2": 72, "3": 52}
def dedo(n):      # giro acumulado de las falanges
    s = lado(n); k = next((q for q in ("Pinkie", "Ring", "Middle", "Index", "Thumb") if q in n), None); M = Matrix.Identity(4)
    if not s or not k: return M
    for f in "123":
        m = D_(k + f, s); a = CURVA[f] * (1 if s == MZ else .35) * (-.35 if k == "Thumb" else 1)
        M = M @ giro(J(m), sx[s] * a, AY)
        if m == n: break
    return M
DEDO = {n: dedo(n) for n in REST}
if maza:
    hR = next(n for n in REST if "Hand" in n and lado(n) == MZ)
    for o in maza:
        o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4); o.parent = None
    vs = [v.co for o in maza for v in o.data.vertices]
    lo = Vector([min(v[i] for v in vs) for i in range(3)]); hi = Vector([max(v[i] for v in vs) for i in range(3)])
    eje = max(range(3), key=lambda i: hi[i] - lo[i]); print("MAZA caja", lo, hi, "eje", eje, flush=True)
    d = Vector((0, 0, 0)); d[eje] = 1 if abs(hi[eje]) > abs(lo[eje]) else -1        # del puño (origen) a la cabeza
    dest = D_NUEVA
    p = PUNO
    X = Matrix.Translation(p) @ d.rotation_difference(dest).to_matrix().to_4x4()
    for o in maza:
        o.data.transform(X)
        o.matrix_world = Matrix.Identity(4)
        g = o.vertex_groups.new(name=hR); g.add(range(len(o.data.vertices)), 1.0, "REPLACE")
        m = o.modifiers.new("Armature", "ARMATURE"); m.object = arm
        o.data.transform(arm.matrix_world.inverted()); o.parent = arm; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_world = arm.matrix_world.copy()
for a_ in arms:
    if a_ is not arm: bpy.data.objects.remove(a_, do_unlink=True)
bpy.context.view_layer.objects.active = arm
for o in bpy.data.objects: o.select_set(o == arm)
bpy.ops.object.mode_set(mode="POSE")
arm.animation_data_create(); arm.animation_data.action = bpy.data.actions.new("mazo")
orden = []
def recorre(b):
    orden.append(b.name)
    for h in b.children: recorre(h)
for b in arm.data.bones:
    if not b.parent: recorre(b)
sc = bpy.context.scene; sc.render.fps, sc.frame_start, sc.frame_end = FPS, 0, N
for pb in arm.pose.bones: pb.rotation_mode = "QUATERNION"
for f in range(0, N + 1):
    sc.frame_set(f); G = pose(f / N)
    for n in orden:
        pb = arm.pose.bones[n]; pb.matrix = INV @ G[grupo(n)] @ DEDO[n] @ REST[n]
        if arm.data.bones[n].children: bpy.context.view_layer.update()
        pb.keyframe_insert("location", frame=f); pb.keyframe_insert("rotation_quaternion", frame=f)
    bpy.context.view_layer.update()
bpy.ops.object.mode_set(mode="OBJECT")
print("MAZO", N, "cuadros", flush=True)
