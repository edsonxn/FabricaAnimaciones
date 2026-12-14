# -*- coding: utf-8 -*-
"""Aleteo del dragón de Skyrim horneado por código (13-dic-2026). Corre DENTRO de Blender vía NIF_ANIMAR (nif_a_glb_blender.py).

Por qué por código: las animaciones del juego (`mtidle_hover.hkx`) son Havok 2010 de 64 bits (Skyrim SE) y el hkxcmd que
trae PyNifly solo lee las de 32 (LE): EXPORTKF no saca nada. PyNifly importa los huesos de la piel SIN jerarquía, así que
la cadena se arma aquí con cinemática directa: hombro → codo → muñeca → dedos (cada articulación con retraso de fase:
el ala ondula, no bate tiesa), el cuerpo sube en el golpe hacia abajo, la cola se mece y el cuello acompaña.
Un ciclo exacto (PERIODO) → el clip se repite sin salto. Uso en tomas: capa modelo con `vel` (1 = 1,2 s por aletazo).
"""
import math
import os

import bpy
from mathutils import Matrix, Vector

PERIODO = float(os.environ.get("ALETEO_PERIODO", "1.2"))      # s por aletazo (el dragón del juego en vuelo estático ≈ 1,2 s)
FPS = 30
N = round(PERIODO * FPS)
A_HOMBRO, A_CODO, A_MUNECA, A_DEDO, A_PUNTA = 28, 12, 8, 6, 4       # grados (con 40/24/18 el ala llegaba a la vertical y al suelo)
CENTRO = 2            # el .nif descansa con las alas en V hacia arriba: el batido se centra más abajo
BOB = 22.0                                                     # unidades del juego (envergadura ≈ 1 100)
Y, Z, X = Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0))

arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
REST = {b.name: b.matrix_local.copy() for b in arm.data.bones}


def gira(n, grados, eje):
    p = REST[n].to_translation()
    return Matrix.Translation(p) @ Matrix.Rotation(math.radians(grados), 4, eje) @ Matrix.Translation(-p)


def pose(f):
    ph = 2 * math.pi * f / N
    s = math.sin
    cuerpo = Matrix.Translation((0, 0, -BOB * s(ph - .7)))      # sube cuando las alas bajan
    M = {n: cuerpo for n in REST}
    for lado, k in (("L", 1), ("R", -1)):                       # +Y sube la punta izquierda; la derecha va en espejo
        h = cuerpo @ gira(f"NPC {lado}UpArm1", k * (CENTRO + A_HOMBRO * s(ph)), Y)
        c = h @ gira(f"NPC {lado}Forearm1", k * A_CODO * s(ph - .55), Y)
        m = c @ gira(f"NPC {lado}Hand", k * A_MUNECA * s(ph - 1.05), Y)
        for n in ("UpArm1", "UpArm2"):
            M[f"NPC {lado}{n}"] = h
        for n in ("Forearm1", "Forearm2", "Elbow"):
            M[f"NPC {lado}{n}"] = c
        for n in ("Hand", "Thumb1"):
            M[f"NPC {lado}{n}"] = m
        for d in range(1, 5):
            b1, b2 = f"NPC {lado}Finger{d}1", f"NPC {lado}Finger{d}2"
            if b1 in REST:
                d1 = m @ gira(b1, k * A_DEDO * s(ph - 1.45), Y)
                M[b1] = d1
                if b2 in REST:
                    M[b2] = d1 @ gira(b2, k * A_PUNTA * s(ph - 1.85), Y)
    t = cuerpo                                                  # cola: onda lateral y un poco vertical
    for i in range(1, 9):
        n = f"NPC Tail{i}"
        if n in REST:
            t = t @ gira(n, 3.2 * s(ph - .5 * i), Z) @ gira(n, 1.6 * s(ph - .4 * i + 1), X)
            M[n] = t
    q = cuerpo                                                  # cuello: cabeceo suave a contratiempo
    for i in range(1, 6):
        n = f"NPC Neck{i}"
        if n in REST:
            q = q @ gira(n, 1.4 * s(ph + 2.2 - .3 * i), X)
            M[n] = q
    for n in ("NPC Head", "NPC Jaw", "NPC LUpLip", "NPC RUpLip", "NPC LLBrow", "NPC LUBrow", "NPC RLBrow", "NPC RUBrow",
              "NPC Tongue1", "NPC Tongue2"):
        if n in REST:
            M[n] = q
    return M


bpy.context.view_layer.objects.active = arm
for o in bpy.data.objects:
    o.select_set(o == arm)
bpy.ops.object.mode_set(mode="POSE")
arm.animation_data_create()
arm.animation_data.action = bpy.data.actions.new("aleteo")
orden = []                                                      # padres antes que hijos (unos pocos huesos sí tienen jerarquía)


def recorre(b):
    orden.append(b.name)
    for h in b.children:
        recorre(h)


for b in arm.data.bones:
    if not b.parent:
        recorre(b)
sc = bpy.context.scene
sc.render.fps, sc.frame_start, sc.frame_end = FPS, 0, N
for pb in arm.pose.bones:
    pb.rotation_mode = "QUATERNION"
for f in range(N + 1):
    sc.frame_set(f)
    M = pose(f % N)
    for n in orden:
        pb = arm.pose.bones[n]
        pb.matrix = M[n] @ REST[n]
        if arm.data.bones[n].children:
            bpy.context.view_layer.update()
        pb.keyframe_insert("location", frame=f)
        pb.keyframe_insert("rotation_quaternion", frame=f)
    bpy.context.view_layer.update()
bpy.ops.object.mode_set(mode="OBJECT")
print("ALETEO", N, "cuadros,", len(orden), "huesos", flush=True)
