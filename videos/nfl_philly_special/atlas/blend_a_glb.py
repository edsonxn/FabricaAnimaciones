"""Convierte un .blend de BlendSwap (materiales viejos de Cycles) a GLB para three.js.
Rehace cada material como Principled BSDF con su textura de color (+ bump→normal) para que el GLB
lleve las texturas; aplica subsurf; quita cámaras, luces y planos sueltos.
Uso (dentro de turno.py):  blender -b <archivo.blend> -P atlas/blend_a_glb.py -- <salida.glb> <informe.txt>
"""
import bpy, sys, os

args = sys.argv[sys.argv.index("--") + 1:]
salida, informe = args[0], args[1]
lin = []
base = os.path.dirname(bpy.data.filepath)
for sub in ("textures", "Textures", "texturas", "."):
    d = os.path.join(base, sub)
    if os.path.isdir(d):
        try:
            bpy.ops.file.find_missing_files(directory=d)
        except Exception as e:
            lin.append(f"find_missing_files {sub}: {e}")


def existe(img):
    return img and img.source == "FILE" and os.path.exists(bpy.path.abspath(img.filepath))


def elegir(imgs, claves):
    for k in claves:
        for im in imgs:
            if k in im.name.lower() or k in os.path.basename(im.filepath).lower():
                return im
    return None


# 1) fuera cámaras, luces, planos sueltos (piso del autor) y objetos ocultos de render
for o in list(bpy.data.objects):
    if o.type in ("CAMERA", "LIGHT") or (o.type == "MESH" and o.name.lower().startswith("plane")):
        bpy.data.objects.remove(o, do_unlink=True)

# 2) materiales → Principled con textura
hechos = set()
for o in bpy.data.objects:
    if o.type != "MESH":
        continue
    for m in o.data.materials:
        if not m or m.name in hechos or not m.use_nodes:
            continue
        hechos.add(m.name)
        imgs = [n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and existe(n.image)]
        col = elegir(imgs, ("color", "diffuse", "albedo", "base")) or (imgs[0] if len(imgs) == 1 else None)
        bump = elegir(imgs, ("normal", "bump"))
        if bump is col:
            bump = None
        # color plano de respaldo: el primer BSDF que tenga color
        plano = None
        for n in m.node_tree.nodes:
            if n.type in ("BSDF_DIFFUSE", "BSDF_PRINCIPLED", "BSDF_GLOSSY") and "Color" in n.inputs:
                plano = tuple(n.inputs["Color"].default_value)
                break
        nt = m.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        p = nt.nodes.new("ShaderNodeBsdfPrincipled")
        nt.links.new(p.outputs["BSDF"], out.inputs["Surface"])
        nm = m.name.lower()
        p.inputs["Roughness"].default_value = 0.28 if ("helmet" in nm or "ship" in nm) else 0.6
        p.inputs["Metallic"].default_value = 0.6 if ("fix" in nm or "mask" in nm) else 0.0
        if col:
            t = nt.nodes.new("ShaderNodeTexImage"); t.image = col
            nt.links.new(t.outputs["Color"], p.inputs["Base Color"])
        elif plano:
            p.inputs["Base Color"].default_value = plano
        if bump:
            tb = nt.nodes.new("ShaderNodeTexImage"); tb.image = bump
            tb.image.colorspace_settings.name = "Non-Color"
            if "normal" in bump.name.lower():
                nmap = nt.nodes.new("ShaderNodeNormalMap")
                nt.links.new(tb.outputs["Color"], nmap.inputs["Color"])
                nt.links.new(nmap.outputs["Normal"], p.inputs["Normal"])
            else:
                bn = nt.nodes.new("ShaderNodeBump"); bn.inputs["Strength"].default_value = 0.4
                nt.links.new(tb.outputs["Color"], bn.inputs["Height"])
                nt.links.new(bn.outputs["Normal"], p.inputs["Normal"])
        lin.append(f"MAT {m.name}: color={col.name if col else (plano and 'plano')} bump={bump.name if bump else '-'}")

# 3) subsurf a nivel 1 (se aplica al exportar)
for o in bpy.data.objects:
    for md in getattr(o, "modifiers", []):
        if md.type == "SUBSURF":
            md.levels = min(md.levels, 1); md.render_levels = min(md.render_levels, 1)

for o in bpy.data.objects:
    extra = ""
    if o.type == "MESH":
        extra = f" verts={len(o.data.vertices)} mods={[m.type for m in o.modifiers]}"
    if o.type == "ARMATURE":
        extra = f" huesos={len(o.data.bones)} {[b.name for b in o.data.bones][:60]}"
    lin.append(f"{o.type:9s} {o.name}{extra} parent={o.parent.name if o.parent else '-'}")
lin.append(f"acciones: {[a.name for a in bpy.data.actions]}")

bpy.ops.export_scene.gltf(
    filepath=salida, export_format="GLB", use_selection=False,
    export_apply=True, export_skins=True, export_animations=True,
    export_yup=True, export_texcoords=True, export_normals=True,
    export_materials="EXPORT", export_image_format="JPEG", export_image_quality=88,
)
lin.append(f"GLB: {salida} {os.path.getsize(salida)/1e6:.1f} MB")
open(informe, "w", encoding="utf-8").write("\n".join(lin))
