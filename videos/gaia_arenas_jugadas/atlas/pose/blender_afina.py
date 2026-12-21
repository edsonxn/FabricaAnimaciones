# -*- coding: utf-8 -*-
"""Afina la pose de la cámara del juego DENTRO de Blender (render texturizado) comparando con el cuadro (Gavilán, 20-dic-2026).
  blender -b -P blender_afina.py -- <glb> <cuadro.jpg> <semilla.json> <salida.json> [--liquido obj] [--iter 160] [--fijos 6,7]
Pose = [tx, tz, ty, d, yaw, pitch, vfov, ppx] (glTF; ver blender_poses.py).
Costo = (1 - IoU de la peste) + (1 - NCC de bordes); HUD del juego fuera (máscara de ajusta.valido, copiada aquí)."""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
glb, cuadro, fsem, fsal = [os.path.abspath(v) for v in a[:4]]
op = dict(zip(a[4::2], a[5::2]))
W, H = 480, 270
ITER = int(op.get("--iter", 160))
PESO_NCC = float(op.get("--ncc", 0))
FIJOS = [int(v) for v in op.get("--fijos", "").split(",") if v != ""]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.eevee.taa_render_samples = 4
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.25, .25, .3, 1)
sol = bpy.data.objects.new("sol", bpy.data.lights.new("sol", "SUN")); sc.collection.objects.link(sol)
sol.data.energy = 3.0; sol.rotation_euler = (math.radians(40), 0, math.radians(-30))
if "--liquido" in op:
    antes = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=os.path.abspath(op["--liquido"]), forward_axis="NEGATIVE_Z", up_axis="Y")
    liq = [o for o in bpy.data.objects if o not in antes][0]
    m = bpy.data.materials.new("liquido"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (0, 1, 0, 1); em.inputs[1].default_value = 1
    out = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(em.outputs[0], out.inputs[0])
    liq.data.materials.append(m)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.clip_start = .3; cam.data.clip_end = 3000
tmp = os.path.join(os.path.dirname(fsal), "_afina_tmp.png")


def leer(ruta):
    im = bpy.data.images.load(ruta, check_existing=False)
    px = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], 4)[::-1, :, :3]
    bpy.data.images.remove(im)
    return px


def reduce(px, w, h):           # promedio por bloques (sin cv2 en Blender)
    H0, W0 = px.shape[:2]
    ys = (np.arange(h + 1) * H0 / h).astype(int); xs = (np.arange(w + 1) * W0 / w).astype(int)
    out = np.zeros((h, w) + px.shape[2:], np.float32)
    for i in range(h):
        fila = px[ys[i]:ys[i + 1]].mean(0)
        for j in range(w):
            out[i, j] = fila[xs[j]:xs[j + 1]].mean(0)
    return out


def hsv_mask(rgb):              # peste del juego: h 30-55 (cv2) = 60-110°, s > .59, v > .47
    mx = rgb.max(2); mn = rgb.min(2); d = mx - mn + 1e-6
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == g, 60 * ((b - r) / d) + 120, np.where(mx == r, (60 * ((g - b) / d)) % 360, 60 * ((r - g) / d) + 240))
    return (h > 60) & (h < 110) & (d / (mx + 1e-6) > .59) & (mx > .47)


def bordes(gray):
    gx = np.zeros_like(gray); gy = np.zeros_like(gray)
    gx[:, 1:-1] = gray[:, 2:] - gray[:, :-2]; gy[1:-1] = gray[2:] - gray[:-2]
    m = np.hypot(gx, gy)
    for _ in range(2):          # desenfoque 3x3 dos veces
        m = (m + np.roll(m, 1, 0) + np.roll(m, -1, 0) + np.roll(m, 1, 1) + np.roll(m, -1, 1)) / 5
    return m


# cuadro del juego: máscaras hechas fuera con _ref.py (cv2), <cuadro>_ref.npz junto a la salida
Z = np.load(op["--ref"]); GM, V, GB = Z["GM"], Z["V"], Z["GB"]


def pon(p):
    tx, tz, ty, d, yaw, pitch, vfov, ppx = p
    yr, pr = math.radians(yaw), math.radians(pitch)
    fwd = (math.sin(yr) * math.cos(pr), -math.sin(pr), -math.cos(yr) * math.cos(pr))
    C = (tx - fwd[0] * d, ty - fwd[1] * d, tz - fwd[2] * d)
    cam.location = Vector((C[0], -C[2], C[1]))
    cam.rotation_euler = Vector((fwd[0], -fwd[2], fwd[1])).to_track_quat("-Z", "Y").to_euler()
    cam.data.angle_y = math.radians(vfov)
    cam.data.shift_x = -(ppx - 960) / 1080   # 20-dic: sensor VERTICAL = corrimiento contra el ALTO (antes /1920: ppx nominal)


def costo(p):
    pon(p)
    sc.render.filepath = tmp
    bpy.ops.render.render(write_still=True)
    R = leer(tmp)
    RM = (R[..., 1] > .8) & (R[..., 0] < .3) & (R[..., 2] < .3)
    iou = (RM & GM & V).sum() / max(((RM | GM) & V).sum(), 1)
    RB = bordes(R.mean(2)) / 2.0
    a1 = GB[V] - GB[V].mean(); b1 = RB[V] - RB[V].mean()
    ncc = (a1 * b1).sum() / (math.sqrt((a1 ** 2).sum() * (b1 ** 2).sum()) + 1e-9)
    return (1 - iou) + PESO_NCC * (1 - ncc), iou, ncc


sem = json.load(open(fsem))
paso = np.array([2.0, 2.0, 2.0, 3.0, 4.0, 3.0, 5.0, 30.0])
mejor = None
for s0 in sem:
    p = np.array(s0, float)
    c, iou, ncc = costo(p)
    print("SEMILLA %.3f iou %.3f ncc %.3f %s" % (c, iou, ncc, np.round(p, 2).tolist()), flush=True)
    st = paso.copy()
    it = 0
    while it < ITER and st.max() > .05:
        mejora = False
        for k in range(8):
            if k in FIJOS:
                continue
            for sg in (1, -1):
                q = p.copy(); q[k] += sg * st[k]
                c2, i2, n2 = costo(q); it += 1
                if c2 < c:
                    p, c, iou, ncc = q, c2, i2, n2; mejora = True
                    break
        if not mejora:
            st *= .5
    print("FIN %.3f iou %.3f ncc %.3f %s" % (c, iou, ncc, np.round(p, 3).tolist()), flush=True)
    if mejor is None or c < mejor[0]:
        mejor = (c, iou, ncc, p.tolist())
json.dump(dict(costo=mejor[0], iou=mejor[1], ncc=mejor[2], pose=mejor[3],
               claves="tx tz ty d yaw pitch vfov ppx (glTF)"), open(fsal, "w"), indent=1)
pon(mejor[3]); sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
sc.render.image_settings.file_format = "JPEG"; sc.render.filepath = fsal.replace(".json", ".jpg")
bpy.ops.render.render(write_still=True)
print("LISTO", mejor)
