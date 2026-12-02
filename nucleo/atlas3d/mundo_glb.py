"""Mapa REAL de WoW → un GLB para el Kit Atlas 3D (capa «mundo» de atlas.js).

wow.export (pestaña Maps → Export OBJ) deja por casilla `adt_X_Y.obj` + `tex_X_Y.png` (terreno horneado) +
`adt_X_Y_ModelPlacementInformation.csv` (dónde va cada WMO/M2). Este script abre Blender sin ventana, usa el
complemento oficial de wow.export (io_scene_wowobj) para armar las casillas con sus modelos en su lugar y exporta UN GLB.

    "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe" -b -P nucleo/atlas3d/mundo_glb.py -- \
        <carpeta maps/azeroth> <salida.glb> 35_48 36_48 ...

Las coordenadas quedan como en el juego (1 unidad = 1 yarda, Y arriba): atlas.js las reescala y centra.
"""
import os
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
carpeta, salida, casillas = args[0], args[1], args[2:]

sys.path.insert(0, r"E:\Herramientas\wow.export\addon")
import io_scene_wowobj  # noqa: E402

bpy.ops.wm.read_factory_settings(use_empty=True)
io_scene_wowobj.register()

files = [{"name": f"adt_{c}.obj"} for c in casillas]
bpy.ops.import_scene.wowobj(directory=carpeta, files=files, importWMO=True, importWMOSets=True, importM2=True,
                            importGOBJ=True, importTextures=True, useAlpha=True, useTerrainBlending=False,
                            createEmissiveMaterials=False, importLiquid=True, importUVAnimations=False)

# el exportador glTF solo entiende Principled BSDF + Image Texture: cada material se reduce a eso (la primera imagen
# que tenga) con recorte de alfa para hojas y rejas
n_mat = 0
for m in bpy.data.materials:
    if not m.use_nodes:
        continue
    nt = m.node_tree
    img = next((n.image for n in nt.nodes if n.type == "TEX_IMAGE" and n.image), None)
    liquido = "liquid" in m.name.lower() or "water" in m.name.lower()
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = .9
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    if liquido:
        bsdf.inputs["Base Color"].default_value = (.12, .24, .30, 1)
        bsdf.inputs["Alpha"].default_value = .75
        bsdf.inputs["Roughness"].default_value = .15
        m.blend_method = "BLEND"
    elif img:
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = img
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        terreno = m.name.lower().startswith("tex_") or "adt" in m.name.lower()
        if not terreno:
            nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
            m.blend_method = "CLIP"
            m.alpha_threshold = .5
    n_mat += 1

objs = [o for o in bpy.data.objects if o.type == "MESH"]
print(f"[mundo_glb] {len(objs)} mallas, {n_mat} materiales")
os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=salida, export_format="GLB", export_image_format="WEBP", export_image_quality=85,
                          export_apply=True, export_yup=True, export_animations=False, export_extras=False)
print(f"[mundo_glb] listo: {salida} ({os.path.getsize(salida) / 1e6:.1f} MB)")
