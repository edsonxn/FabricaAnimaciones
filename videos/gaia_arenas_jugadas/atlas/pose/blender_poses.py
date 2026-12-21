# -*- coding: utf-8 -*-
"""Renders texturizados del GLB desde poses candidatas de la cámara del juego (Gavilán, 20-dic-2026).
  blender -b -P blender_poses.py -- <glb> <prefijo_salida> <poses.json> [--liquido liquido.obj] [--px 960x540]
poses.json = [[tx, tz, ty, d, yaw, pitch, vfov, ppx], ...] en glTF (x este, y arriba, z sur; yaw 0 = mira a -z, + hacia +x;
pitch + = mira abajo; vfov vertical; ppx = punto principal en px de un cuadro de 1920 de ancho).
Blender: (x, y, z) = glTF (x, -z, y)."""
import json
import math
import os
import sys

import bpy
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
glb, pref, fposes = os.path.abspath(a[0]), os.path.abspath(a[1]), os.path.abspath(a[2])
op = dict(zip(a[3::2], a[4::2]))
W, H = [int(v) for v in op.get("--px", "960x540").split("x")]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.image_settings.file_format = "JPEG"
sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.25, .25, .3, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
sol = bpy.data.objects.new("sol", bpy.data.lights.new("sol", "SUN")); sc.collection.objects.link(sol)
sol.data.energy = 3.0; sol.rotation_euler = (math.radians(40), 0, math.radians(-30))

if "--liquido" in op:                      # obj en glTF (x, y arriba, z) ya a la altura del líquido
    antes = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=os.path.abspath(op["--liquido"]), forward_axis="NEGATIVE_Z", up_axis="Y")
    liq = [o for o in bpy.data.objects if o not in antes][0]
    m = bpy.data.materials.new("liquido"); m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (.25, .9, .05, 1)
    bs.inputs["Emission Color"].default_value = (.25, .9, .05, 1)
    bs.inputs["Emission Strength"].default_value = 1.2
    liq.data.materials.append(m)

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.clip_start = .3; cam.data.clip_end = 3000
for i, p in enumerate(json.load(open(fposes))):
    tx, tz, ty, d, yaw, pitch, vfov, ppx = p
    yr, pr = math.radians(yaw), math.radians(pitch)
    fwd = (math.sin(yr) * math.cos(pr), -math.sin(pr), -math.cos(yr) * math.cos(pr))      # glTF
    C = (tx - fwd[0] * d, ty - fwd[1] * d, tz - fwd[2] * d)
    cam.location = Vector((C[0], -C[2], C[1]))
    dirb = Vector((fwd[0], -fwd[2], fwd[1]))
    cam.rotation_euler = dirb.to_track_quat("-Z", "Y").to_euler()
    cam.data.angle_y = math.radians(vfov)
    cam.data.shift_x = -(ppx - 960) / 1080   # 20-dic: sensor VERTICAL = corrimiento contra el ALTO (antes /1920: ppx nominal)        # punto principal a la derecha del centro = lente corrida a la izquierda
    sc.render.filepath = "%s_%02d.jpg" % (pref, i)
    bpy.ops.render.render(write_still=True)
    print("POSE", i, p)
