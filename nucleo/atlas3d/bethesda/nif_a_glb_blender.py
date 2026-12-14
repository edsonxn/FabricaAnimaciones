# -*- coding: utf-8 -*-
"""Corre DENTRO de Blender 4.2 sin ventana (lo llama modelo.py): importa uno o varios .nif con PyNifly y exporta UN .glb.
  blender -b --factory-startup --python nif_a_glb_blender.py -- <pynifly_dir> <salida.glb> <a.nif>[@x,y,z,rz] [b.nif …]
Cada .nif puede ir con su posición (unidades del juego, Z arriba) y giro en grados para armar un conjunto (castillo + torres).
Quita colisiones, marcadores y luces; deja solo mallas con textura.
"""
import math
import os
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
PYN, SALIDA, NIFS = args[0], args[1], args[2:]
sys.path.insert(0, PYN)
import io_scene_nifly  # noqa: E402

io_scene_nifly.register()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nif as NIF  # noqa: E402  (texturas de FO3/NV, que PyNifly no lee)

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)

for item in NIFS:
    ruta, pos = (item.split("@") + [None])[:2]
    antes = set(bpy.data.objects)
    try:
        bpy.ops.import_scene.pynifly(filepath=ruta, do_create_bones=False, do_import_collisions=False, do_import_animations=False)
    except TypeError:
        bpy.ops.import_scene.pynifly(filepath=ruta)
    nuevos = [o for o in bpy.data.objects if o not in antes]
    NIF.poner_difusas(nuevos, ruta)
    print("NIF", os.path.basename(ruta), len(nuevos), "objetos", flush=True)
    if pos:
        x, y, z, rz = [float(v) for v in pos.split(",")]
        raices = [o for o in nuevos if o.parent not in nuevos]
        piv = bpy.data.objects.new("pos_" + os.path.basename(ruta), None)
        bpy.context.scene.collection.objects.link(piv)
        for o in raices:
            o.parent = piv
        piv.location = (x, y, z)
        piv.rotation_euler = (0, 0, math.radians(rz))

# NIF_ANIMAR=<script.py> (13-dic): el modelo conserva su esqueleto y el script le hornea un clip (aleteo_dragon.py);
# el .glb sale con piel y animación (el motor la reproduce con AnimationMixer: `anim`/`vel` de la capa modelo).
ANIMAR = os.environ.get("NIF_ANIMAR")
if ANIMAR:
    exec(compile(open(ANIMAR, encoding="utf-8").read(), ANIMAR, "exec"), {"bpy": bpy, "__name__": "animar"})

# fuera lo que no es malla visible: colisiones (bhk*), marcadores, mallas de editor, sombras/LOD
MALO = ("bhk", "collision", "editormarker", "marker", "_lod", "shadow", "occlusion", "portal", "roombound")
for o in list(bpy.data.objects):
    n = o.name.lower()
    if o.type == "MESH" and (any(m in n for m in MALO) or not o.data.polygons or o.display_type in ("WIRE", "BOUNDS")):
        bpy.data.objects.remove(o, do_unlink=True)
    elif o.type in ("LIGHT", "CAMERA") or (o.type == "ARMATURE" and not ANIMAR):
        bpy.data.objects.remove(o, do_unlink=True)

mallas = [o for o in bpy.data.objects if o.type == "MESH"]
sin_tex = 0
for o in mallas:
    o.hide_set(False)
    o.hide_render = False
    tiene = any(n.type == "TEX_IMAGE" and n.image for m in o.data.materials if m and m.use_nodes for n in m.node_tree.nodes)
    sin_tex += not tiene
print("MALLAS", len(mallas), "sin_textura", sin_tex, "vertices", sum(len(o.data.vertices) for o in mallas), flush=True)

# los nodos de PyNifly (grupos de sombreado de Bethesda) no los entiende glTF: material simple Principled con la difusa
NO_DIF = ("_n.", "_msn", "_g.", "_m.", "_e.", "_s.", "_p.", "_em.", "_sk.", "_b.", "cubemap", "/cubemaps/")


def imagenes(nt, vistos=None):
    vistos = vistos or set()
    out = []
    for n in nt.nodes:
        if n.type == "TEX_IMAGE" and n.image:
            out.append(n.image)
        elif n.type == "GROUP" and n.node_tree and n.node_tree.name not in vistos:
            vistos.add(n.node_tree.name)
            out += imagenes(n.node_tree, vistos)
    return out


for m in list(bpy.data.materials):
    if not m.use_nodes:
        continue
    imgs = imagenes(m.node_tree)
    dif = next((i for i in imgs if not any(s in (i.filepath or i.name).lower().replace("\\", "/") for s in NO_DIF)), None)
    alfa = getattr(m, "blend_method", "OPAQUE") != "OPAQUE" and not os.environ.get("NIF_OPACO")   # NIF_OPACO=1: dragón (su alfa no es recorte)
    if "_alfa_nif" in m:                 # FO3/NV: lo que dice la NiAlphaProperty del .nif (nif.py)
        alfa = bool(m["_alfa_nif"])
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = .9
    nt.links.new(bsdf.outputs[0], out.inputs[0])
    if dif:
        tx = nt.nodes.new("ShaderNodeTexImage")
        tx.image = dif
        nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
        if alfa:
            # recorte explícito (glTF MASK): 1 - (alfa < .5); con el enlace directo Blender 4.2 exporta BLEND (translúcido)
            lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = .5
            inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
            nt.links.new(tx.outputs["Alpha"], lt.inputs[0])
            nt.links.new(lt.outputs[0], inv.inputs[1])
            nt.links.new(inv.outputs[0], bsdf.inputs["Alpha"])
            m.blend_method = "CLIP"
            m.alpha_threshold = .5
    print("MAT", m.name, "->", dif.filepath if dif else "SIN TEXTURA", flush=True)

os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=SALIDA, export_format="GLB", use_selection=False, export_apply=not ANIMAR,
                          export_image_format="JPEG", export_jpeg_quality=88, export_animations=bool(ANIMAR),
                          export_skins=bool(ANIMAR),
                          export_morph=False, export_lights=False, export_cameras=False)
print("GLB", SALIDA, os.path.getsize(SALIDA), flush=True)
