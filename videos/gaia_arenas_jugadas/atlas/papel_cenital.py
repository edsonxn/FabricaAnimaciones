"""PAPEL de la arena = vista CENITAL ortográfica del propio mundo exportado (20-dic-2026, Gavilán).

El Coliseo de Maldraxxus (mapa 2509) no tiene mapa M en el juego (sin UiMapID; zamimg 404), así que el «papel» de las tomas
es la planta real de la arena vista desde arriba, renderizada con Blender a partir del MISMO GLB que la capa `mundo`. Así
papel y mundo comparten u,v exactas (marco = el rectángulo de la foto).

    "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe" -b -P videos/gaia_arenas_jugadas/atlas/papel_cenital.py -- \
        <mundo.glb> <salida.jpg> [--lado 260] [--px 4096] [--centro x,z] [--solo-info]

Imprime y guarda `<salida>.json` con `marco` [x0, x1, z0, z1] en coordenadas del GLB (glTF: x este, z sur) y el centro y la
caja de cada WMO de la arena (para colocar pilares y salidas).
"""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
glb, salida = os.path.abspath(a[0]), os.path.abspath(a[1])
op = dict(lado=260.0, px=4096, centro=None, solo=False)
i = 2
while i < len(a):
    if a[i] == "--lado": op["lado"] = float(a[i + 1]); i += 2
    elif a[i] == "--px": op["px"] = int(a[i + 1]); i += 2
    elif a[i] == "--centro": op["centro"] = [float(x) for x in a[i + 1].split(",")]; i += 2
    elif a[i] == "--solo-info": op["solo"] = True; i += 1
    else: i += 1

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)


def caja(o):
    ps = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return [min(p.x for p in ps), min(p.y for p in ps), min(p.z for p in ps)], [max(p.x for p in ps), max(p.y for p in ps), max(p.z for p in ps)]


# Blender (x, y, z) ← glTF (x, -z, y): glTF z = -Blender y
info = {}
for o in bpy.data.objects:
    if o.type != "MESH":
        continue
    n = o.name.lower()
    if "arena" in n or "coliseum" in n or "pillar" in n or "tower" in n:
        mn, mx = caja(o)
        info[o.name] = dict(centro_gltf=[(mn[0] + mx[0]) / 2, -(mn[1] + mx[1]) / 2], ancho=mx[0] - mn[0], fondo=mx[1] - mn[1],
                            ymin=mn[2], ymax=mx[2])
todo_mn = [min(caja(o)[0][k] for o in bpy.data.objects if o.type == "MESH") for k in range(3)]
todo_mx = [max(caja(o)[1][k] for o in bpy.data.objects if o.type == "MESH") for k in range(3)]
print("CAJA TOTAL blender", todo_mn, todo_mx)
for k, v in sorted(info.items(), key=lambda kv: -kv[1]["ancho"])[:40]:
    print("OBJ", k, json.dumps(v))
if op["solo"]:
    sys.exit(0)

if op["centro"]:
    cx, cz = op["centro"]
else:
    big = max(info.values(), key=lambda v: v["ancho"] * v["fondo"]) if info else None
    cx, cz = big["centro_gltf"] if big else [(todo_mn[0] + todo_mx[0]) / 2, -(todo_mn[1] + todo_mx[1]) / 2]
h = op["lado"] / 2
marco = [cx - h, cx + h, cz - h, cz + h]

sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x = sc.render.resolution_y = op["px"]
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
sc.view_settings.view_transform = "Standard"
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.ortho_scale = op["lado"]; cam.data.clip_end = 5000
cam.location = (cx, -cz, todo_mx[2] + 200); cam.rotation_euler = (0, 0, 0)
sol = bpy.data.objects.new("sol", bpy.data.lights.new("sol", "SUN")); sc.collection.objects.link(sol)
sol.data.energy = 3.2; sol.rotation_euler = (math.radians(38), 0, math.radians(-35)); sol.data.angle = math.radians(4)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.32, .34, .33, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .9
sc.render.filepath = salida
bpy.ops.render.render(write_still=True)
json.dump(dict(marco=marco, lado=op["lado"], centro=[cx, cz], px=op["px"], objetos=info), open(os.path.splitext(salida)[0] + ".json", "w"), indent=1)
print("PAPEL", salida, "marco", marco)
