# -*- coding: utf-8 -*-
"""Corre DENTRO de Blender 4.2 sin ventana (lo llama ciudad.py): arma una CIUDAD entera del juego en su sitio real.
  blender -b --factory-startup --python ciudad_blender.py -- <pynifly_dir> <plan.json>
plan.json = {"salida": glb, "centro": [cx, cy, cz], "refs": [[nif_abs, x, y, z, rx, ry, rz, escala], …]}
Cada .nif se importa UNA vez (mallas unidas en coordenadas del nif) y cada referencia es una copia enlazada (misma malla):
el .glb guarda la malla una sola vez. Coordenadas del juego (Z arriba) menos `centro`; el exportador glTF pasa a Y arriba.
Giro de Bethesda (radianes, sentido horario visto desde arriba) → Blender XYZ con signo cambiado.
"""
import json
import os
import sys

import bpy
from mathutils import Euler, Matrix, Vector

args = sys.argv[sys.argv.index("--") + 1:]
PYN, PLAN = args[0], args[1]
sys.path.insert(0, PYN)
import io_scene_nifly  # noqa: E402

io_scene_nifly.register()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nif as NIF  # noqa: E402  (texturas de FO3/NV, que PyNifly no lee)
plan = json.load(open(PLAN, encoding="utf-8"))
CX, CY, CZ = plan.get("centro", [0, 0, 0])
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)

MALO = ("bhk", "collision", "editormarker", "marker", "shadow", "occlusion", "portal", "roombound", "glow", "fx")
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


def simplificar(m):
    if m.get("_simple") or not m.use_nodes:
        return
    imgs = imagenes(m.node_tree)
    dif = next((i for i in imgs if not any(s in (i.filepath or i.name).lower().replace("\\", "/") for s in NO_DIF)), None)
    alfa = getattr(m, "blend_method", "OPAQUE") != "OPAQUE"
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
    else:
        bsdf.inputs["Base Color"].default_value = (.5, .48, .44, 1)
        m.blend_method = "OPAQUE"
    m["_simple"] = 1


def importar(ruta):
    """→ una malla (bpy.types.Mesh) en coordenadas del nif, o None."""
    antes = set(bpy.data.objects)
    try:
        bpy.ops.import_scene.pynifly(filepath=ruta, do_create_bones=False, do_import_collisions=False,
                                     do_import_animations=False)
    except Exception as e:      # noqa: BLE001
        print("FALLA", os.path.basename(ruta), str(e)[:120], flush=True)
    nuevos = [o for o in bpy.data.objects if o not in antes]
    NIF.poner_difusas(nuevos, ruta)
    bpy.context.view_layer.update()
    mallas = []
    for o in nuevos:
        n = o.name.lower()
        if o.type == "MESH" and o.data.polygons and not any(s in n for s in MALO) and o.display_type not in ("WIRE", "BOUNDS"):
            me = o.data.copy()
            me.transform(o.matrix_world)
            mallas.append(me)
    for o in nuevos:
        bpy.data.objects.remove(o, do_unlink=True)
    if not mallas:
        return None
    # unir en un objeto temporal
    objs = []
    for me in mallas:
        ob = bpy.data.objects.new("t", me)
        bpy.context.scene.collection.objects.link(ob)
        objs.append(ob)
    bpy.ops.object.select_all(action="DESELECT")
    for ob in objs:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    me = ob.data
    me.name = os.path.splitext(os.path.basename(ruta))[0]
    bpy.data.objects.remove(ob, do_unlink=True)
    for m in me.materials:
        if m:
            simplificar(m)
    return me


cache = {}
n_ok = 0
for nif, x, y, z, rx, ry, rz, esc in plan["refs"]:
    if nif not in cache:
        cache[nif] = importar(nif) if os.path.exists(nif) else None
    me = cache[nif]
    if me is None:
        continue
    ob = bpy.data.objects.new(me.name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.matrix_world = (Matrix.Translation(Vector((x - CX, y - CY, z - CZ))) @
                       Euler((-rx, -ry, -rz), "XYZ").to_matrix().to_4x4() @ Matrix.Scale(esc, 4))
    n_ok += 1
print("REFS", n_ok, "de", len(plan["refs"]), "· mallas únicas", sum(1 for v in cache.values() if v), flush=True)
for m in bpy.data.materials:
    simplificar(m)
TOPE = int(plan.get("tope_textura", 512))             # el navegador del motor carga el .glb entero: texturas a ≤ 512 px
for im in bpy.data.images:
    if im.size[0] > TOPE or im.size[1] > TOPE:
        k = TOPE / max(im.size)
        im.scale(max(1, int(im.size[0] * k)), max(1, int(im.size[1] * k)))
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=plan["salida"], export_format="GLB", use_selection=False, export_apply=False,
                          export_image_format="JPEG", export_jpeg_quality=85, export_animations=False, export_skins=False,
                          export_morph=False, export_lights=False, export_cameras=False)
print("GLB", plan["salida"], os.path.getsize(plan["salida"]), flush=True)
