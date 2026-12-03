"""Mapa REAL de WoW → un GLB para el Kit Atlas 3D (capa «mundo» de atlas.js).

wow.export (pestaña Maps → Export OBJ) deja por casilla `adt_X_Y.obj` + `tex_X_Y.png` (terreno horneado) +
`adt_X_Y_ModelPlacementInformation.csv` (dónde va cada WMO/M2). Este script abre Blender sin ventana, usa el
complemento oficial de wow.export (io_scene_wowobj) para armar las casillas con sus modelos en su lugar y exporta UN GLB.

    "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe" -b -P nucleo/atlas3d/mundo_glb.py -- \
        <carpeta maps/azeroth> <salida.glb> 35_48 36_48 ... [--con-interiores]

    # utilería suelta (doodads M2 que wow.export ya dejó en OBJ, p. ej. velas y libros): un GLB por modelo
    ... -P nucleo/atlas3d/mundo_glb.py -- --doodads <carpeta_salida> <modelo1.obj> <modelo2.obj> ...

Las coordenadas quedan como en el juego (1 unidad = 1 yarda, Y arriba): atlas.js las reescala y centra.

2-dic-2026 (los edificios se veían rotos, con el interior asomando):
- los grupos INTERIORES de cada WMO (bandera 0x2000 sin 0x8 = exterior) se quitan al leer su OBJ, y con ellos los
  doodads (muebles, cajas, lámparas) que caen dentro de esos grupos: el juego solo los dibuja cuando estás dentro.
  `--con-interiores` vuelve a meterlos (para un diorama dentro de un edificio);
- el modo de mezcla del juego viaja en el nombre del material (`_B<n>`, lo pone el complemento): 0 = opaco SIN alfa (el
  alfa de esas texturas es máscara de brillo: con recorte abría agujeros), 1-2 = recorte, 3-4 = aditivo (llamas,
  vidrios encendidos: atlas.js los suma), 5-6 = multiplicar (calcas de suciedad: atlas.js las esconde).
"""
import builtins
import csv
import io
import json
import os
import re
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
CON_INTERIORES = "--con-interiores" in args
args = [a for a in args if a != "--con-interiores"]

sys.path.insert(0, r"E:\Herramientas\wow.export\addon")
import io_scene_wowobj  # noqa: E402
from io_scene_wowobj import import_wowobj as IW  # noqa: E402

INTERIOR, EXTERIOR = 0x2000, 0x8
_abrir = builtins.open
_wmo = {}
stats = dict(grupos_fuera=0, caras_fuera=0, doodads_fuera=0)


def info_wmo(ruta_obj):
    """{interiores: nombres de grupo solo-interior, cajas: [(min, max)]} del WMO de ese OBJ, o None si no es WMO."""
    clave = os.path.normcase(os.path.abspath(ruta_obj))
    if clave in _wmo:
        return _wmo[clave]
    r = None
    j = os.path.splitext(ruta_obj)[0] + ".json"
    try:
        d = json.load(_abrir(j, encoding="utf-8"))
        if d.get("fileType") == "wmo":
            por_nombre = {}
            for g in d.get("groups", []):
                por_nombre.setdefault(g.get("groupName", ""), []).append(g)
            interiores = {n for n, gs in por_nombre.items()
                          if n and all(g["flags"] & INTERIOR and not g["flags"] & EXTERIOR for g in gs)}
            cajas = [(g["boundingBox1"], g["boundingBox2"]) for n in interiores for g in por_nombre[n]]
            r = dict(interiores=interiores, nombres=sorted((n for n in por_nombre if n), key=len, reverse=True), cajas=cajas)
    except (OSError, ValueError, KeyError):
        r = None
    _wmo[clave] = r
    return r


def grupo_interior(nombre_g, inf):
    # en el OBJ cada lote se llama <grupo><n.º de lote>: «tower0», «entry011». Se busca el nombre MÁS LARGO entre TODOS los
    # grupos (no solo los interiores): «towerexterior020» es el lote 0 de «towerexterior02» (exterior), no el 020 de
    # «towerexterior» (interior); con solo los interiores la torre de magos de Crestagrana desaparecía entera
    for n in inf["nombres"]:
        if nombre_g.startswith(n) and nombre_g[len(n):].isdigit():
            return n in inf["interiores"]
    return False


def obj_sin_interiores(ruta, inf):
    out, quitar, grupos = [], False, set()
    with _abrir(ruta, "rb") as f:
        for linea in f:
            if linea.startswith(b"g "):
                g = linea.split()[1].decode("utf-8", "replace")
                quitar = grupo_interior(g, inf)
                if quitar:
                    grupos.add(g)
            elif quitar and linea.startswith(b"f "):
                stats["caras_fuera"] += 1
                continue
            out.append(linea)
    stats["grupos_fuera"] += len(grupos)
    return io.BytesIO(b"".join(out))


def csv_sin_interiores(ruta, inf, **kw):
    texto = _abrir(ruta, **kw).read()
    filas = list(csv.reader(io.StringIO(texto), delimiter=";"))
    if not filas or "PositionX" not in filas[0]:
        return io.StringIO(texto)
    ix, iy, iz = (filas[0].index(k) for k in ("PositionX", "PositionY", "PositionZ"))
    out = [filas[0]]
    for f in filas[1:]:
        try:
            p = [float(f[ix]), float(f[iy]), float(f[iz])]
        except (ValueError, IndexError):
            out.append(f)
            continue
        if any(all(a[k] - .05 <= p[k] <= b[k] + .05 for k in range(3)) for a, b in inf["cajas"]):
            stats["doodads_fuera"] += 1
            continue
        out.append(f)
    s = io.StringIO()
    csv.writer(s, delimiter=";", lineterminator="\n").writerows(out)
    s.seek(0)
    return s


def abrir_filtrado(ruta, modo="r", *a, **kw):
    """`open` del complemento: el OBJ de un WMO sale sin sus grupos interiores y su CSV de doodads sin lo de dentro."""
    if not CON_INTERIORES and isinstance(ruta, str):
        if ruta.lower().endswith(".obj") and "b" in modo:
            inf = info_wmo(ruta)
            if inf and inf["interiores"]:
                return obj_sin_interiores(ruta, inf)
        elif ruta.endswith("_ModelPlacementInformation.csv"):
            inf = info_wmo(ruta[:-len("_ModelPlacementInformation.csv")] + ".obj")
            if inf and inf["cajas"]:
                return csv_sin_interiores(ruta, inf, **kw)
    return _abrir(ruta, modo, *a, **kw)


IW.open = abrir_filtrado      # el complemento busca `open` en su módulo antes que en builtins


def importar(carpeta, archivos, **extra):
    bpy.ops.import_scene.wowobj(directory=carpeta, files=[{"name": a} for a in archivos], importWMO=True,
                                importWMOSets=True, importM2=True, importGOBJ=True, importTextures=True, useAlpha=True,
                                useTerrainBlending=False, createEmissiveMaterials=False, importLiquid=True,
                                importUVAnimations=False, **extra)


def reducir_materiales():
    """el exportador glTF solo entiende Principled BSDF + Image Texture: cada material se reduce a eso (la primera imagen
    que tenga), con el alfa según el modo de mezcla del juego (`_B<n>` al final del nombre)."""
    n_mat = 0
    for m in bpy.data.materials:
        if not m.use_nodes:
            continue
        nt = m.node_tree
        img = next((n.image for n in nt.nodes if n.type == "TEX_IMAGE" and n.image), None)
        nombre = m.name.lower()
        liquido = "liquid" in nombre or "water" in nombre
        mb = re.search(r"_b(\d+)(\.\d+)?$", nombre)
        modo = int(mb.group(1)) if mb else 1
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
            terreno = nombre.startswith("tex_") or "adt" in nombre
            if terreno or modo == 0:
                m.blend_method = "OPAQUE"
            elif modo in (1, 2):
                # recorte = MASK en el glTF. Blender 4.2 ya no lo saca de blend_method (todo salía BLEND: three.js lo
                # dibuja sin escribir profundidad y los muros dejaban ver lo de dentro); el exportador lo reconoce por
                # el nodo Math «Round» entre el alfa y el BSDF (corte en .5)
                red = nt.nodes.new("ShaderNodeMath")
                red.operation = "ROUND"
                nt.links.new(tex.outputs["Alpha"], red.inputs[0])
                nt.links.new(red.outputs[0], bsdf.inputs["Alpha"])
                m.blend_method = "CLIP"
                m.alpha_threshold = .5
            else:                               # 3-4 aditivo, 5-6 multiplicar: atlas.js decide por el nombre
                nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
                m.blend_method = "BLEND"
        n_mat += 1
    return n_mat


def exportar(salida):
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=salida, export_format="GLB", export_image_format="WEBP", export_image_quality=85,
                              export_apply=True, export_yup=True, export_animations=False, export_extras=False)
    print(f"[mundo_glb] listo: {salida} ({os.path.getsize(salida) / 1e6:.1f} MB)")


bpy.ops.wm.read_factory_settings(use_empty=True)
io_scene_wowobj.register()

def limpiar():
    for col in (bpy.data.objects, bpy.data.meshes, bpy.data.materials, bpy.data.images):
        for x in list(col):
            col.remove(x)


if args[0] == "--doodads":
    destino, modelos = args[1], args[2:]
    for ruta in modelos:
        limpiar()
        importar(os.path.dirname(os.path.abspath(ruta)), [os.path.basename(ruta)])
        n = reducir_materiales()
        print(f"[mundo_glb] {os.path.basename(ruta)}: {n} materiales")
        exportar(os.path.join(destino, os.path.splitext(os.path.basename(ruta))[0] + ".glb"))
else:
    carpeta, salida, casillas = args[0], args[1], args[2:]
    importar(carpeta, [f"adt_{c}.obj" for c in casillas])
    n_mat = reducir_materiales()
    objs = [o for o in bpy.data.objects if o.type == "MESH"]
    print(f"[mundo_glb] {len(objs)} mallas, {n_mat} materiales; interiores fuera: {stats}")
    exportar(salida)
