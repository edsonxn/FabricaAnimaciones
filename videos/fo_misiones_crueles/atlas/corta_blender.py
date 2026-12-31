# -*- coding: utf-8 -*-
"""Corta el techo de un .glb (casa de muñecas). blender -b --python corta_blender.py -- in.glb out.glb z [regex_a_cortar] [regex_a_quitar_si_su_base_queda_arriba] [z2]
Sin regex: corta todo. z en unidades del juego (el eje vertical del .glb es Y; Blender lo importa en Z)."""
import re, sys
import bpy, bmesh
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.import_scene.gltf(filepath=a[0], merge_vertices=False)
z = float(a[2]); rx = re.compile(a[3], re.I) if len(a) > 3 else None; rq = re.compile(a[4], re.I) if len(a) > 4 else None
n = q = 0
hechas = {}
for o in list(bpy.data.objects):
    if o.type != "MESH":
        continue
    zs = [(o.matrix_world @ Vector(c)).z for c in o.bound_box]
    if rq and rq.search(o.name) and min(zs) > z - 40:
        bpy.data.objects.remove(o); q += 1; continue
    if rx and not rx.search(o.name):
        if min(zs) > z:
            bpy.data.objects.remove(o); q += 1        # lo que estaba posado en el techo se va con él
        continue
    if max(zs) <= z:
        continue
    if min(zs) >= z:
        bpy.data.objects.remove(o); q += 1; continue
    if o.data.users > 1:
        o.data = o.data.copy()
    M = o.matrix_world; I = M.inverted()
    co = I @ Vector((0, 0, z)); no = (M.to_3x3().transposed() @ Vector((0, 0, 1))).normalized()
    b = bmesh.new(); b.from_mesh(o.data)
    bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=co, plane_no=no, clear_outer=True)
    b.to_mesh(o.data); b.free(); n += 1
print("CORTE", n, "mallas cortadas;", q, "quitadas a z", z)
bpy.ops.export_scene.gltf(filepath=a[1], export_format="GLB", export_image_format="AUTO", export_apply=False)
print("GLB", a[1])
