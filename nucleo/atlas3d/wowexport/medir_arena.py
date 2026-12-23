# -*- coding: utf-8 -*-
"""Segundo -P de Blender, detrás de mundo_glb.py (la escena sigue abierta): mide el piso y lo que arde de una arena.
Lee ARENA_CENTRO="x,z" (yardas del GLB) y ARENA_MEDIDA=<salida.json>. Deja, por cada punto de una rejilla de 5 yd, todas las alturas
que atraviesa un rayo hacia abajo: en las arenas techadas el primer golpe es el techo, por eso no se decide aquí el piso."""
import json, os, re
import bpy
from mathutils import Vector
cx, cz = map(float, os.environ["ARENA_CENTRO"].split(","))
if os.environ.get("ARENA_GLB"):            # suelto: blender -b -P medir_arena.py con el GLB ya hecho
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.environ["ARENA_GLB"])
FUERA = re.compile(r"_col_|collision|1000x1000", re.I)
for o in list(bpy.data.objects):
    if FUERA.search(o.name):
        bpy.data.objects.remove(o)
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get(); esc = bpy.context.scene
reja = []
for i in range(-10, 11):
    for j in range(-10, 11):
        x, z = cx + i * 5, cz + j * 5
        o, hs = Vector((x, -z, 5000.0)), []
        for _ in range(14):
            ok, p, n, _, ob, _ = esc.ray_cast(dg, o, Vector((0, 0, -1)))
            if not ok:
                break
            if n.z > .7 or n.z < -.7:
                hs.append([round(p.z, 2), ob.name[:48]])
            o = p + Vector((0, 0, -.05))
        reja.append([x, z, hs])
arde = {}
for o in bpy.data.objects:
    if o.type == "MESH" and re.search("brazier|torch|candle|lamp|lantern|fire|light|crystal|glow", o.name, re.I):
        p = o.matrix_world @ (sum((Vector(v) for v in o.bound_box), Vector()) / 8)
        if abs(p.x - cx) < 110 and abs(-p.y - cz) < 110:
            k = re.sub(r"[._]?\d*$", "", o.name.lower()); arde[k] = arde.get(k, 0) + 1
json.dump(dict(centro=[cx, cz], reja=reja, arde=arde), open(os.environ["ARENA_MEDIDA"], "w", encoding="utf-8"))
print("[medir_arena]", os.environ["ARENA_MEDIDA"], len(reja), arde)
