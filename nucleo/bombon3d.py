# -*- coding: utf-8 -*-
"""BOMBÓN 3D (Mil por Minuto, 10-dic-2026, mpm_ferrero): RECONSTRUCCIÓN procedural en Blender de la línea de un bombón de
avellana tipo Rocher (sin logos ni marcas), en el estilo «arcilla» del canal (maqueta mate, como fabrica3d.py).

Tomas (cada una con su guion interno de N s, estirado al largo pedido con --seg):
  capas     el bombón dorado: el papel se abre, un corte en cuña muestra el interior y las 5 partes se separan en fila (GANCHO)
  tostador  horno túnel largo: la avellana entra clara y sale tostada (el color cambia al cruzar el horno)
  placa     hoja de barquillo con medias esferas en la banda: boquillas de crema y luego una avellana en cada hueco
  cierre    dos hojas: una se voltea sobre la otra (caja de huevos), una prensa recorta y quedan las bolas
  bano      bolas en la banda: cortina de chocolate → lluvia de avellana picada → cortina de chocolate con leche
  dorado    una bola sobre papel dorado: el papel la envuelve y baja a su capacillo café

  "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe" -b --factory-startup --python nucleo/bombon3d.py -- \
        --toma capas --salida <carpeta> [--seg 10] [--muestras 24] [--cuadro N]
  python nucleo/bombon3d.py --tomas <carpeta> --lista capas:10,tostador:10 [--muestras 24]   → <carpeta>/<toma>.mp4
  python nucleo/bombon3d.py --prueba <carpeta> --lista capas,tostador          → un cuadro a la mitad y al final de cada toma + hoja.jpg
"""
import math
import os
import random
import sys

BLENDER = r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
GUION = {"capas": 12.0, "tostador": 10.0, "placa": 14.0, "cierre": 11.0, "bano": 12.0, "dorado": 9.0}


def _cl(u):
    return max(0.0, min(1.0, u))


def _suave(u):
    u = _cl(u)
    return u * u * (3 - 2 * u)


def tramo(t, a, b):
    return _suave((t - a) / max(1e-6, b - a))


# ====================================================================================================== lado Blender
def _blender(args):
    import bmesh
    import bpy
    from mathutils import Vector

    toma = args.get("toma", "capas")
    seg = float(args.get("seg", GUION[toma]))
    fps = 30
    nfr = max(2, int(round(seg * fps)))
    sc = bpy.context.scene
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    sc.render.fps = fps
    sc.frame_start, sc.frame_end = 1, nfr
    K = GUION[toma] / max(seg, 1e-6)          # segundos de guion por segundo real

    def T(f):
        return (f - 1) / fps * K

    rnd = random.Random(7)

    # ---------------------------------------------------------------- materiales (arcilla mate + oro)
    def nodos(m):
        m.use_nodes = True
        nt = m.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        return nt, nt.nodes.new("ShaderNodeOutputMaterial")

    def mate(nombre, color, rugoso=1.0, metal=0.0, bump=0.0, escala=30.0, emis=None, emis_f=0.0, capa=0.0):
        m = bpy.data.materials.new(nombre)
        nt, out = nodos(m)
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        b.inputs["Base Color"].default_value = (*color, 1)
        b.inputs["Roughness"].default_value = rugoso
        b.inputs["Metallic"].default_value = metal
        b.inputs["Coat Weight"].default_value = capa
        if emis:
            b.inputs["Emission Color"].default_value = (*emis, 1)
            b.inputs["Emission Strength"].default_value = emis_f
        if bump > 0:
            nz = nt.nodes.new("ShaderNodeTexNoise")
            nz.inputs["Scale"].default_value = escala
            nz.inputs["Detail"].default_value = 6
            bu = nt.nodes.new("ShaderNodeBump")
            bu.inputs["Strength"].default_value = bump
            nt.links.new(nz.outputs[0], bu.inputs["Height"])
            nt.links.new(bu.outputs[0], b.inputs["Normal"])
        nt.links.new(b.outputs[0], out.inputs[0])
        return m

    def oblea(nombre):
        """Barquillo: rejilla fina en relieve (textura de onda en X e Y)."""
        m = bpy.data.materials.new(nombre)
        nt, out = nodos(m)
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        b.inputs["Base Color"].default_value = (.86, .64, .36, 1)
        b.inputs["Roughness"].default_value = 1.0
        tc = nt.nodes.new("ShaderNodeTexCoord")
        suma = None
        for eje in ("X", "Y"):
            w = nt.nodes.new("ShaderNodeTexWave")
            w.wave_type = "BANDS"
            w.bands_direction = eje
            w.inputs["Scale"].default_value = 9.0
            nt.links.new(tc.outputs["Object"], w.inputs["Vector"])
            if suma is None:
                suma = w
            else:
                mx = nt.nodes.new("ShaderNodeMath")
                mx.operation = "MAXIMUM"
                nt.links.new(suma.outputs["Fac"], mx.inputs[0])
                nt.links.new(w.outputs["Fac"], mx.inputs[1])
                suma = mx
        bu = nt.nodes.new("ShaderNodeBump")
        bu.inputs["Strength"].default_value = .35
        nt.links.new(suma.outputs[0], bu.inputs["Height"])
        nt.links.new(bu.outputs[0], b.inputs["Normal"])
        nt.links.new(b.outputs[0], out.inputs[0])
        return m

    def por_x(nombre, cortes, colores, bumps, rugosos, escala=38.0):
        """Material que cambia según la X del MUNDO (la pieza «se baña» al cruzar una cortina): cortes = [x1, x2, …]."""
        m = bpy.data.materials.new(nombre)
        nt, out = nodos(m)
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(geo.outputs["Position"], sep.inputs[0])
        lo, hi = cortes[0] - 1.0, cortes[-1] + 1.0
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = lo
        mr.inputs["From Max"].default_value = hi
        nt.links.new(sep.outputs["X"], mr.inputs["Value"])

        def rampa(valores, es_color):
            r = nt.nodes.new("ShaderNodeValToRGB")
            cr = r.color_ramp
            cr.interpolation = "LINEAR"
            pos = [0.0] + [(c - lo) / (hi - lo) for c in cortes]
            while len(cr.elements) < len(pos):
                cr.elements.new(0.5)
            for i, p in enumerate(pos):
                cr.elements[i].position = min(.999, p + (0.0 if i == 0 else .004))
                v = valores[i]
                cr.elements[i].color = (*v, 1) if es_color else (v, v, v, 1)
            nt.links.new(mr.outputs[0], r.inputs[0])
            return r
        rc = rampa(colores, True)
        nt.links.new(rc.outputs[0], b.inputs["Base Color"])
        rr = rampa(rugosos, False)
        nt.links.new(rr.outputs[0], b.inputs["Roughness"])
        rb = rampa(bumps, False)
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = escala
        nz.inputs["Detail"].default_value = 4
        mul = nt.nodes.new("ShaderNodeMath")
        mul.operation = "MULTIPLY"
        nt.links.new(nz.outputs[0], mul.inputs[0])
        nt.links.new(rb.outputs[0], mul.inputs[1])
        bu = nt.nodes.new("ShaderNodeBump")
        bu.inputs["Strength"].default_value = 1.0
        nt.links.new(mul.outputs[0], bu.inputs["Height"])
        nt.links.new(bu.outputs[0], b.inputs["Normal"])
        nt.links.new(b.outputs[0], out.inputs[0])
        return m

    def cortina(nombre, color):
        """Chocolate que cae: ruido estirado en Z que corre hacia abajo (mapping animado)."""
        m = bpy.data.materials.new(nombre)
        nt, out = nodos(m)
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        b.inputs["Base Color"].default_value = (*color, 1)
        b.inputs["Roughness"].default_value = .25
        b.inputs["Coat Weight"].default_value = .4
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (6, 6, .6)
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        for f, z in ((1, 0.0), (nfr, 3.5 * seg)):
            mp.inputs["Location"].default_value = (0, 0, z)
            mp.inputs["Location"].keyframe_insert("default_value", frame=f)
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 3
        nz.inputs["Detail"].default_value = 3
        nt.links.new(mp.outputs[0], nz.inputs["Vector"])
        bu = nt.nodes.new("ShaderNodeBump")
        bu.inputs["Strength"].default_value = .5
        nt.links.new(nz.outputs[0], bu.inputs["Height"])
        nt.links.new(bu.outputs[0], b.inputs["Normal"])
        nt.links.new(b.outputs[0], out.inputs[0])
        return m

    # colores (arcilla del canal + bombón)
    P = dict(
        piso=mate("arena", (.93, .86, .74)), maquina=mate("crema", (.86, .80, .70)), marco=mate("verde_agua", (.38, .62, .60)),
        banda=mate("menta", (.55, .76, .66)), acento=mate("mostaza", (.95, .74, .30)), tubo=mate("terracota", (.86, .52, .36)),
        oblea=oblea("oblea"), crema=mate("crema_cacao", (.33, .18, .09), rugoso=.7, bump=.08, escala=12),
        avellana=mate("avellana", (.50, .29, .13), rugoso=.85, bump=.25, escala=22),
        costra=mate("costra", (.22, .11, .05), rugoso=.85, bump=.9, escala=42),
        leche=mate("choco_leche", (.36, .19, .09), rugoso=.55, bump=.35, escala=30, capa=.2),
        oro=mate("oro", (1.0, .72, .28), rugoso=.28, metal=1.0, bump=.45, escala=9),
        capacillo=mate("capacillo", (.27, .14, .07), rugoso=.8),
        brasa=mate("brasa", (1.0, .45, .12), emis=(1.0, .42, .08), emis_f=6.0),
        oscuro=mate("hueco", (.05, .04, .035)),
    )

    # ---------------------------------------------------------------- geometría
    def link(o):
        sc.collection.objects.link(o)
        return o

    def obj(nombre, me, loc=(0, 0, 0), mat=None, padre=None):
        o = link(bpy.data.objects.new(nombre, me))
        o.location = loc
        if mat:
            if me.materials:
                me.materials[0] = mat
            else:
                me.materials.append(mat)
        if padre:
            o.parent = padre
        return o

    def malla_bm(nombre, bm, suave=True):
        me = bpy.data.meshes.new(nombre)
        if suave:
            for f in bm.faces:
                f.smooth = True
        bm.to_mesh(me)
        bm.free()
        return me

    def esfera_bm(bm, c, r, esc=(1, 1, 1), seg=40, anillos=20, ruido=0.0):
        g = bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=anillos, radius=r)
        for v in g["verts"]:
            if ruido:
                v.co *= 1 + rnd.uniform(-ruido, ruido)
            v.co = Vector((v.co.x * esc[0] + c[0], v.co.y * esc[1] + c[1], v.co.z * esc[2] + c[2]))
        return g["verts"]

    def esfera(nombre, r, loc=(0, 0, 0), mat=None, esc=(1, 1, 1), seg=48, anillos=24, padre=None):
        bm = bmesh.new()
        esfera_bm(bm, (0, 0, 0), r, esc, seg, anillos)
        return obj(nombre, malla_bm(nombre, bm), loc, mat, padre)

    def caja(nombre, x0, y0, z0, x1, y1, z1, mat, padre=None):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts:
            v.co = Vector(((x1 - x0) * v.co.x, (y1 - y0) * v.co.y, (z1 - z0) * v.co.z))
        o = obj(nombre, malla_bm(nombre, bm, False), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), mat, padre)
        bev = o.modifiers.new("bisel", "BEVEL")
        bev.width = min(.04, abs(x1 - x0) / 4, abs(y1 - y0) / 4, abs(z1 - z0) / 4)
        bev.segments = 3
        return o

    def cil(nombre, r, z0, z1, mat, loc=(0, 0, 0), seg=40, padre=None, r1=None):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r1 is None else r1, depth=z1 - z0)
        for v in bm.verts:
            v.co.z += (z0 + z1) / 2
        return obj(nombre, malla_bm(nombre, bm, False), loc, mat, padre)

    def nuez_bm(bm, c, r, giro):
        """Avellana: esfera algo puntiaguda arriba, girada al azar."""
        g = bmesh.ops.create_uvsphere(bm, u_segments=14, v_segments=10, radius=r)
        ca, sa = math.cos(giro), math.sin(giro)
        for v in g["verts"]:
            z = v.co.z
            k = 1.0 - .22 * max(0.0, z / r) ** 2
            x, y = v.co.x * k, v.co.y * k
            z = z * .92 + (.12 * r if z > .6 * r else 0)
            x, z = x * ca - z * sa, x * sa + z * ca
            v.co = Vector((x + c[0], y + c[1], z + c[2]))

    def aplicar(o):
        with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o]):
            for md in list(o.modifiers):
                bpy.ops.object.modifier_apply(modifier=md.name)

    def ocultar_en(o, f_ocultar):
        """Escala 0 desde el cuadro f (con salto)."""
        o.scale = (1, 1, 1)
        o.keyframe_insert("scale", frame=max(1, f_ocultar - 1))
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=f_ocultar)
        for fc in (o.animation_data.action.fcurves if o.animation_data and o.animation_data.action else []):
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"

    def anima(o, attr, fn):
        """Llave en cada cuadro: fn(t) → valor (t en segundos de guion)."""
        for f in range(1, nfr + 1):
            setattr(o, attr, fn(T(f)))
            o.keyframe_insert(attr, frame=f)

    piso = obj("piso", bpy.data.meshes.new("piso"), (0, 0, 0), P["piso"])
    piso.data.from_pydata([(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)], [], [(0, 1, 2, 3)])

    def papel(nombre, centro, r, s=1.7, n=56):
        """Papel dorado: rejilla cuadrada con clave de forma «cerrado» (envuelve una esfera de radio r, puntas juntas arriba)."""
        bm = bmesh.new()
        bmesh.ops.create_grid(bm, x_segments=n, y_segments=n, size=s)
        me = malla_bm(nombre, bm)
        o = obj(nombre, me, centro, P["oro"])
        o.shape_key_add(name="base")
        k = o.shape_key_add(name="cerrado", from_mix=False)
        cz = r                                  # centro de la esfera respecto al papel
        for v, kv in zip(me.vertices, k.data):
            x, y = v.co.x, v.co.y
            rho = math.hypot(x, y)
            a = math.atan2(y, x)
            u = min(rho / (s * 1.02), 1.0)
            phi = math.pi * min(u, .965)
            ex = max(0.0, rho / s - 1.0)         # esquinas: copete arriba
            rr = r * (1.04 + .035 * rnd.uniform(-1, 1) * u) + .10 * ex
            kv.co = Vector((rr * math.sin(phi) * math.cos(a + 1.3 * ex), rr * math.sin(phi) * math.sin(a + 1.3 * ex),
                            cz - rr * math.cos(phi) + .38 * ex * r))
        sol = o.modifiers.new("grosor", "SOLIDIFY")
        sol.thickness = .006
        return o

    def capacillo(nombre, loc, r0=.62, r1=.86, h=.34, n=72):
        bm = bmesh.new()
        abajo, arriba = [], []
        for i in range(n):
            a = 2 * math.pi * i / n
            ondula = 1 + (.035 if i % 2 else -.035)
            abajo.append(bm.verts.new((r0 * ondula * math.cos(a), r0 * ondula * math.sin(a), 0)))
            arriba.append(bm.verts.new((r1 * ondula * math.cos(a), r1 * ondula * math.sin(a), h)))
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((abajo[i], abajo[j], arriba[j], arriba[i]))
        bm.faces.new(abajo[::-1])
        o = obj(nombre, malla_bm(nombre, bm, False), loc, P["capacillo"])
        o.modifiers.new("grosor", "SOLIDIFY").thickness = .012
        return o

    def banda(x0, x1, y0, y1, z, base=True):
        caja("banda", x0, y0, z - .06, x1, y1, z, P["banda"])
        if base:
            caja("base", x0, y0 + .1, 0, x1, y1 - .1, z - .06, P["maquina"])
        for x in (x0 + .1, x1 - .1):
            for y in (y0, y1):
                cil("rodillo", .09, y0, y1, P["marco"], loc=(x, 0, z - .03))

    camara = []      # [(t, (x, y, z), (tx, ty, tz), lente)]

    # ================================================================ TOMAS
    if toma in ("capas", "dorado"):
        R0 = .95
        cz = R0 + .02
        if toma == "capas":
            # 5 partes concéntricas (dentro → fuera): avellana · crema · barquillo · costra · baño de chocolate con leche
            partes = [("avellana", .30, None, P["avellana"]), ("crema", .58, None, P["crema"]), ("barquillo", .66, .08, P["oblea"]),
                      ("costra", .80, .14, P["costra"]), ("leche", .86, .06, P["leche"])]
            fila = [-3.55, -2.15, -.45, 1.45, 3.55]
            objs = []
            for i, (n, r, grosor, mat) in enumerate(partes):
                if n == "avellana":
                    bm = bmesh.new()
                    nuez_bm(bm, (0, 0, 0), r, .25)
                    o = obj(n, malla_bm(n, bm), (0, 0, cz), mat)
                    o.scale = (1.0, .92, 1.15)
                else:
                    o = esfera(n, r, (0, 0, cz), mat)
                    if grosor:
                        so = o.modifiers.new("grosor", "SOLIDIFY")
                        so.thickness = grosor
                        so.offset = -1
                    # corte en cuña (octante hacia la cámara): cortador hijo de la pieza → se mueve con ella
                    cut = caja("corte_" + n, 0, -2.2, 0, 2.2, 0, 2.2, P["oscuro"], padre=o)
                    cut.modifiers.clear()
                    cut.hide_render = True
                    cut.display_type = "WIRE"
                    bo = o.modifiers.new("cuna", "BOOLEAN")
                    bo.operation = "DIFFERENCE"
                    bo.solver = "EXACT"
                    bo.object = cut
                    anima(cut, "location", lambda t: (2.6 * (1 - tramo(t, 3.6, 5.0)), -2.6 * (1 - tramo(t, 3.6, 5.0)) - 1.1,
                                                      2.6 * (1 - tramo(t, 3.6, 5.0)) - 1.1))
                objs.append(o)
            for i, o in enumerate(objs):     # se separan en fila: primero la de fuera
                xf = fila[i]
                orden = 4 - i
                anima(o, "location", lambda t, xf=xf, orden=orden: (xf * tramo(t, 5.6 + .35 * orden, 7.6 + .35 * orden), 0,
                                                                   cz + .5 * math.sin(math.pi * tramo(t, 5.6 + .35 * orden, 7.6 + .35 * orden))))
                anima(o, "rotation_euler", lambda t: (0, 0, math.radians(-8) * math.sin(t * .9)))
            pa = papel("papel", (0, 0, cz - R0 - .005), R0)
            kb = pa.data.shape_keys.key_blocks["cerrado"]
            for f in range(1, nfr + 1):          # cerrado → se abre (1,0-3,4 s) → se va
                kb.value = 1 - tramo(T(f), 1.0, 3.4)
                kb.keyframe_insert("value", frame=f)
            anima(pa, "location", lambda t: (0, 4.5 * tramo(t, 4.6, 6.4), cz - R0 - .005 - .3 * tramo(t, 4.6, 6.4)))
            anima(pa, "rotation_euler", lambda t: (0, 0, math.radians(35) * (1 - tramo(t, 0, 3.4))))
            camara = [(0, (2.2, -4.6, 2.5), (0, 0, cz), 50), (3.4, (2.9, -5.0, 2.9), (0, 0, cz), 48),
                      (5.2, (2.6, -6.0, 3.2), (0, 0, cz), 42), (8.6, (1.6, -9.6, 3.6), (0, 0, cz + .1), 38),
                      (12, (1.2, -10.2, 3.5), (0, 0, cz + .1), 38)]
        else:   # dorado
            bola = esfera("bola", .86, (0, 0, cz), P["leche"])
            pa = papel("papel", (0, 0, cz - .86 - .005), .86)
            kb = pa.data.shape_keys.key_blocks["cerrado"]
            for f in range(1, nfr + 1):
                kb.value = tramo(T(f), 1.0, 4.4)
                kb.keyframe_insert("value", frame=f)
            grupo = bpy.data.objects.new("grupo", None)
            link(grupo)
            bola.parent = grupo
            pa.parent = grupo
            anima(grupo, "location", lambda t: (-3.2 * tramo(t, 5.0, 7.0), 0, 1.1 * math.sin(math.pi * tramo(t, 5.0, 7.0))
                                                - .30 * tramo(t, 6.6, 7.0)))
            anima(grupo, "rotation_euler", lambda t: (0, 0, math.radians(50) * tramo(t, 4.4, 7.0)))
            capacillo("capacillo", (-3.2, 0, 0))
            camara = [(0, (2.4, -3.6, 2.4), (0, 0, cz), 50), (4.6, (1.6, -4.4, 2.2), (-.4, 0, cz + .25), 48),
                      (7.0, (-1.3, -4.6, 2.5), (-3.2, 0, .85), 46), (9, (-2.0, -4.2, 2.3), (-3.2, 0, .85), 48)]

    elif toma == "tostador":
        Z = .9
        banda(-30, 14, -1.15, 1.15, Z)
        # horno túnel: x de -7 a 7
        caja("techo", -7, -1.5, 2.3, 7, 1.5, 2.6, P["maquina"])
        caja("pared_f", -7, -1.5, Z, 7, -1.3, 2.3, P["maquina"])
        caja("pared_t", -7, 1.3, Z, 7, 1.5, 2.3, P["maquina"])
        for x in range(-7, 8, 2):
            caja("costilla", x - .12, -1.62, Z - .1, x + .12, 1.62, 2.72, P["marco"])
        for x in (-5, -2, 1, 4):        # ventanas de brasa (calor adentro)
            caja("ventana", x - .6, -1.52, 1.35, x + .6, -1.49, 1.9, P["brasa"])
        caja("brasa_techo", -6.9, -1.25, 2.26, 6.9, 1.25, 2.3, P["brasa"])
        for x in (-4.5, 0, 4.5):
            cil("chimenea", .22, 2.6, 4.4, P["tubo"], loc=(x, .6, 0))
        caja("tablero", -9.2, -2.4, 0, -8.2, -1.8, 1.7, P["acento"])
        # avellanas: UNA malla con todas (se mueve entera); el color lo da la X del mundo (cruda → tostada)
        bm = bmesh.new()
        for i in range(150):
            for j in range(7):
                x = -34 + i * .26 + rnd.uniform(-.06, .06)
                y = -.9 + j * .3 + rnd.uniform(-.06, .06)
                nuez_bm(bm, (x, y, Z + .1), .1 * rnd.uniform(.9, 1.1), rnd.uniform(0, 6.28))
        mat = por_x("tueste", [-6.0, 6.0], [(.74, .55, .36), (.74, .55, .36), (.44, .23, .10)], [.2, .2, .35], [.9, .9, .7], 28)
        nueces = obj("nueces", malla_bm("nueces", bm), (0, 0, 0), mat)
        anima(nueces, "location", lambda t: (1.35 * t, 0, 0))
        camara = [(0, (-12.5, -5.2, 3.6), (-7, 0, 1.2), 32), (10, (9.5, -5.6, 3.4), (7.5, 0, 1.1), 32)]

    elif toma in ("placa", "cierre"):
        Z = .8 if toma == "placa" else .0
        PIT, RC, NX, NY = .5, .2, 6, 4

        def hoja(nombre, cx, cy, cz, espejo=False):
            """Hoja de barquillo: placa con NX×NY huecos + medias esferas colgando (una sola malla, oblea)."""
            ax, ay = NX * PIT / 2 + .12, NY * PIT / 2 + .12
            pl = caja(nombre + "_placa", -ax, -ay, -.025, ax, ay, .025, P["oblea"])
            pl.modifiers.clear()
            bmc = bmesh.new()
            centros = [((i - (NX - 1) / 2) * PIT, (j - (NY - 1) / 2) * PIT) for i in range(NX) for j in range(NY)]
            for (x, y) in centros:
                esfera_bm(bmc, (x, y, 0), RC - .005, seg=24, anillos=12)
            cut = obj(nombre + "_cut", malla_bm(nombre + "_cut", bmc), (0, 0, 0))
            bo = pl.modifiers.new("huecos", "BOOLEAN")
            bo.operation, bo.solver, bo.object = "DIFFERENCE", "EXACT", cut
            aplicar(pl)
            bpy.data.objects.remove(cut, do_unlink=True)
            bmh = bmesh.new()
            for (x, y) in centros:
                vs = esfera_bm(bmh, (x, y, 0), RC, seg=28, anillos=14)
                bmesh.ops.delete(bmh, geom=[v for v in vs if v.co.z > 1e-4], context="VERTS")
            cups = obj(nombre + "_copas", malla_bm(nombre + "_copas", bmh), (0, 0, 0), P["oblea"])
            so = cups.modifiers.new("grosor", "SOLIDIFY")
            so.thickness = .022
            raiz = bpy.data.objects.new(nombre, None)
            link(raiz)
            raiz.location = (cx, cy, cz)
            pl.location = (0, 0, 0)
            pl.parent = raiz
            cups.parent = raiz
            return raiz, pl, cups, centros

        if toma == "placa":
            banda(-16, 14, -1.4, 1.4, Z)
            v = .85
            hojas = []
            for k, x_ini in enumerate((-4.2, -8.0, -11.8)):
                raiz, pl, cups, centros = hoja(f"hoja{k}", x_ini, 0, Z + RC + .03)
                anima(raiz, "location", lambda t, x_ini=x_ini: (x_ini + v * t, 0, Z + RC + .03))
                hojas.append((x_ini, raiz, centros))
            XB, XN = -1.2, 2.6           # boquillas de crema · tolva de avellanas
            caja("puente_c", XB - .25, -1.9, 2.0, XB + .25, 1.9, 2.3, P["marco"])
            for pata in (-1.9, 1.9):
                caja("pata", XB - .12, pata - .12, 0, XB + .12, pata + .12, 2.0, P["marco"])
                caja("pata", XN - .12, pata - .12, 0, XN + .12, pata + .12, 2.4, P["tubo"])
            caja("tolva", XN - .45, -1.7, 2.4, XN + .45, 1.7, 3.1, P["acento"])
            boq = []
            for j in range(NY):
                y = (j - (NY - 1) / 2) * PIT
                b = cil(f"boq{j}", .08, 0, .45, P["maquina"], loc=(XB, y, 1.6), r1=.03)
                boq.append(b)
                cil(f"tubo_n{j}", .07, 1.4, 2.4, P["tubo"], loc=(XN, y, 0))
            # cada boquilla «late» cuando pasa una fila
            filas_t = sorted({(XB - (x_ini + (i - (NX - 1) / 2) * PIT)) / v for x_ini, _, _ in hojas for i in range(NX)})
            for b in boq:
                anima(b, "location", lambda t, b=b: (XB, b.location.y, 1.6 - .25 * max([0.0] + [max(0.0, 1 - abs(t - ft) / .25) for ft in filas_t])))
            for x_ini, raiz, centros in hojas:
                for (x, y) in centros:
                    t_c = (XB - (x_ini + x)) / v
                    t_n = (XN - (x_ini + x)) / v
                    cr = esfera(f"crema", RC * .9, (x, y, -.02), P["crema"], esc=(1, 1, .75), seg=24, anillos=12, padre=raiz)
                    anima(cr, "scale", lambda t, t_c=t_c: (tramo(t, t_c - .05, t_c + .35),) * 3)
                    bm = bmesh.new()
                    nuez_bm(bm, (0, 0, 0), .105, rnd.uniform(0, 6.28))
                    nu = obj("nuez", malla_bm("nuez", bm), (x, y, 1.0), P["avellana"], padre=raiz)
                    anima(nu, "location", lambda t, t_n=t_n, x=x, y=y: (x, y, .07 + 1.5 * (1 - tramo(t, t_n - .35, t_n)) ** 1.6
                                                                      if t > t_n - .35 else 1.57 if t > t_n - 1.2 else 40))
            camara = [(0, (4.6, -5.2, 4.6), (-.4, 0, .95), 34), (14, (5.8, -3.6, 4.2), (.6, 0, .95), 34)]
        else:   # cierre: hoja izquierda (crema + avellana) y derecha (solo crema); la derecha se voltea encima
            banda(-6, 6, -1.6, 1.6, .8, base=True)
            Zh = .8 + RC + .03
            ax = NX * PIT / 2 + .12
            izq, pl_i, cu_i, cen = hoja("izq", -ax, 0, Zh)
            piv = bpy.data.objects.new("bisagra", None)
            link(piv)
            piv.location = (0, 0, Zh)
            der, pl_d, cu_d, _ = hoja("der", ax, 0, 0)
            der.parent = piv
            der.location = (ax, 0, 0)
            for (x, y) in cen:
                esfera("crema", RC * .9, (x, y, -.02), P["crema"], esc=(1, 1, .75), seg=24, anillos=12, padre=izq)
                bm = bmesh.new()
                nuez_bm(bm, (0, 0, 0), .105, rnd.uniform(0, 6.28))
                obj("nuez", malla_bm("nuez", bm), (x, y, .07), P["avellana"], padre=izq)
                esfera("crema_d", RC * .9, (x, y, -.02), P["crema"], esc=(1, 1, .75), seg=24, anillos=12, padre=der)
            anima(piv, "rotation_euler", lambda t: (0, math.radians(-180) * tramo(t, 1.0, 4.4) ** 1.15, 0))
            # prensa que recorta: baja, tapa, sube; mientras tapa, la placa sobrante desaparece
            prensa = bpy.data.objects.new("prensa", None)
            link(prensa)
            caja("prensa_placa", -2 * ax - .25, -1.45, 0, .25, 1.45, .35, P["marco"], padre=prensa)
            for x in (-2 * ax + .4, -.4):
                cil("piston", .12, .35, 4.0, P["maquina"], loc=(x, 0, 0), padre=prensa)
            anima(prensa, "location", lambda t: (0, 0, Zh + .32 + 3.0 * (1 - tramo(t, 5.0, 5.9)) + 3.0 * tramo(t, 6.5, 7.6)))
            f_corte = int(round(6.2 / K * fps)) + 1
            for o in (pl_i, pl_d):
                ocultar_en(o, f_corte)
            camara = [(0, (1.0, -6.6, 4.6), (-1.55, 0, 1.0), 34), (5.0, (0.2, -6.2, 4.2), (-1.55, 0, 1.0), 34),
                      (11, (-.6, -4.6, 2.9), (-1.55, 0, 1.0), 36)]

    elif toma == "bano":
        Z = .9
        banda(-18, 12, -1.3, 1.3, Z)
        XC1, XS, XC2 = -2.6, .6, 3.4
        for xc, col in ((XC1, (.20, .10, .045)), (XC2, (.40, .21, .10))):
            caja("campana", xc - .55, -1.7, 2.3, xc + .55, 1.7, 2.9, P["maquina"])
            for pata in (-1.7, 1.7):
                caja("pata", xc - .1, pata - .1, 0, xc + .1, pata + .1, 2.3, P["marco"])
            cort = caja("cortina", xc - .03, -1.25, Z, xc + .03, 1.25, 2.3, cortina("cortina", col))
            cort.modifiers.clear()
        caja("tolva", XS - .5, -1.55, 2.3, XS + .5, 1.55, 3.1, P["acento"])
        for pata in (-1.6, 1.6):
            caja("pata", XS - .1, pata - .1, 0, XS + .1, pata + .1, 2.3, P["tubo"])
        bm = bmesh.new()                    # lluvia de avellana picada (se esconde dentro de la base de la banda)
        for i in range(2600):
            c = (XS + rnd.uniform(-.32, .32), rnd.uniform(-1.2, 1.2), rnd.uniform(Z, 80))
            g = bmesh.ops.create_cube(bm, size=rnd.uniform(.03, .055))
            for vv in g["verts"]:
                vv.co = Vector((vv.co.x + c[0], vv.co.y + c[1], vv.co.z + c[2]))
        lluvia = obj("lluvia", malla_bm("lluvia", bm, False), (0, 0, 0), mate("picada", (.62, .40, .20)))
        anima(lluvia, "location", lambda t: (0, 0, -6.0 * t))
        caja("tolva_alta", XS - .32, -1.3, 3.1, XS + .32, 1.3, 9, P["acento"])      # tapa la lluvia por encima (fuera de cuadro)
        # bolas: una malla (3 filas), color por la X del mundo
        bm = bmesh.new()
        for i in range(26):
            for j in range(3):
                esfera_bm(bm, (-20 + i * .74, (j - 1) * .74, Z + .27), .27, seg=32, anillos=16)
        mat = por_x("bano", [XC1, XS, XC2], [(.86, .64, .36), (.86, .64, .36), (.20, .10, .045), (.25, .13, .06), (.40, .21, .10)],
                    [.15, .15, .05, 1.2, .7], [1.0, 1.0, .35, .85, .55], 36)
        bolas = obj("bolas", malla_bm("bolas", bm), (0, 0, 0), mat)
        anima(bolas, "location", lambda t: (1.15 * t, 0, 0))
        camara = [(0, (-6.2, -6.4, 3.8), (-2.0, 0, 1.3), 34), (12, (6.6, -6.2, 3.6), (2.4, 0, 1.3), 34)]

    # ---------------------------------------------------------------- cámara (interpolada entre llaves)
    objetivo = bpy.data.objects.new("objetivo", None)
    link(objetivo)
    cam_d = bpy.data.cameras.new("cam")
    cam = link(bpy.data.objects.new("cam", cam_d))
    sc.camera = cam
    tr = cam.constraints.new("TRACK_TO")
    tr.target = objetivo
    tr.track_axis, tr.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    cam_d.clip_end = 300
    cam_d.dof.use_dof = True
    cam_d.dof.focus_object = objetivo
    cam_d.dof.aperture_fstop = 5.6

    def interp(t):
        if t <= camara[0][0]:
            return camara[0][1:]
        for a, b in zip(camara, camara[1:]):
            if t <= b[0]:
                u = _suave((t - a[0]) / max(1e-6, b[0] - a[0]))
                return tuple(tuple(p + (q - p) * u for p, q in zip(pa, pb)) for pa, pb in zip(a[1:3], b[1:3])) + (a[3] + (b[3] - a[3]) * u,)
        return camara[-1][1:]
    for f in range(1, nfr + 1):
        loc, tgt, lente = interp(T(f))
        cam.location, objetivo.location, cam_d.lens = loc, tgt, lente
        cam.keyframe_insert("location", frame=f)
        objetivo.keyframe_insert("location", frame=f)
        cam_d.keyframe_insert("lens", frame=f)

    # ---------------------------------------------------------------- luz, mundo y render (arcilla)
    w = bpy.data.worlds.new("mundo")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.92, .88, .82, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .9
    sol = bpy.data.lights.new("sol", "SUN")
    sol.energy, sol.color, sol.angle = 3.2, (1, .96, .9), math.radians(14)
    so = link(bpy.data.objects.new("sol", sol))
    so.rotation_euler = [math.radians(a) for a in (40, 10, 35)]
    rel = bpy.data.lights.new("relleno", "AREA")
    rel.energy, rel.size, rel.color = 300, 8, (1, .93, .85)
    ro = link(bpy.data.objects.new("relleno", rel))
    ro.location = (-4, -6, 5)
    c = ro.constraints.new("TRACK_TO")
    c.target = objetivo
    c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    r = sc.render
    r.engine = "BLENDER_EEVEE_NEXT"
    r.resolution_x, r.resolution_y, r.resolution_percentage = int(args.get("ancho", 1920)), int(args.get("alto", 1080)), 100
    ee = sc.eevee
    ee.taa_render_samples = int(args.get("muestras", 24))
    for attr, val in (("use_raytracing", True), ("use_shadows", True), ("use_gtao", True)):
        try:
            setattr(ee, attr, val)
        except Exception:
            pass
    try:
        sc.view_settings.view_transform = "AgX"
    except Exception:
        pass
    salida = args["salida"]
    os.makedirs(salida, exist_ok=True)
    r.image_settings.file_format = "PNG"
    if args.get("cuadro"):
        for q in str(args["cuadro"]).split(","):
            f = min(nfr, max(1, int(q)))
            sc.frame_set(f)
            r.filepath = os.path.join(salida, f"{toma}_{f:04d}.png")
            bpy.ops.render.render(write_still=True)
    else:
        r.filepath = os.path.join(salida, "f_")
        if args.get("desde"):
            sc.frame_start = int(args["desde"])
        bpy.ops.render.render(animation=True)


def _args(lista):
    out, i = {}, 0
    while i < len(lista):
        if lista[i].startswith("--"):
            k = lista[i][2:]
            if i + 1 < len(lista) and not lista[i + 1].startswith("--"):
                out[k] = lista[i + 1]
                i += 2
            else:
                out[k] = True
                i += 1
        else:
            i += 1
    return out


# ====================================================================================================== lado Python normal
def _correr(toma, salida, log, extra):
    import subprocess
    subprocess.run([BLENDER, "-b", "--factory-startup", "--python", os.path.abspath(__file__), "--", "--toma", toma,
                    "--salida", salida] + extra, check=True, stdout=open(log, "w"), stderr=subprocess.STDOUT)


def prueba(carpeta, tomas_, muestras=12):
    """Dos cuadros por toma (mitad y final del guion) a 960x540 + hoja.jpg."""
    import subprocess
    carpeta = os.path.abspath(carpeta)          # Blender resuelve las relativas contra C:\ (10-dic-2026: cuadros en C:\videos)
    os.makedirs(carpeta, exist_ok=True)
    pngs = []
    for t in tomas_:
        n = int(GUION[t] * 30)
        qs = [int(n * .25), int(n * .55), n - 2]
        _correr(t, carpeta, os.path.join(carpeta, f"_{t}.log"),
                ["--cuadro", ",".join(map(str, qs)), "--muestras", str(muestras), "--ancho", "960", "--alto", "540"])
        pngs += [os.path.join(carpeta, f"{t}_{q:04d}.png") for q in qs]
    entradas = sum([["-i", p] for p in pngs], [])
    filas = (len(pngs) + 2) // 3
    lay = "|".join(f"{(i % 3) * 960}_{(i // 3) * 540}" for i in range(len(pngs)))
    subprocess.run([FFMPEG, "-y", "-loglevel", "error"] + entradas + ["-filter_complex",
                    f"xstack=inputs={len(pngs)}:layout={lay}:fill=black,scale=1440:-1", os.path.join(carpeta, "hoja.jpg")], check=True)
    print("hoja:", os.path.join(carpeta, "hoja.jpg"), filas, "filas")


def tomas(salida, lista, muestras=24):
    import subprocess
    import time
    salida = os.path.abspath(salida)
    os.makedirs(salida, exist_ok=True)
    for toma, seg, nombre in lista:
        d = os.path.join(salida, "_cuadros", nombre)
        nfr = int(round(seg * 30))
        t0 = time.time()
        falta = next((f for f in range(1, nfr + 1) if not os.path.exists(os.path.join(d, f"f_{f:04d}.png"))), None)
        if falta:
            _correr(toma, d, os.path.join(salida, f"_{nombre}.log"), ["--seg", str(seg), "--muestras", str(muestras),
                                                                       "--desde", str(max(1, falta - 1))])
        subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(d, "f_%04d.png"),
                        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", os.path.join(salida, f"{nombre}.mp4")], check=True)
        print(f"{nombre}: {seg} s en {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    if "bpy" in sys.modules or ("--" in sys.argv and any("blender" in a.lower() for a in sys.argv[:1])):
        _blender(_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []))
    else:
        a = _args(sys.argv[1:])
        if a.get("prueba"):
            prueba(a["prueba"], a["lista"].split(","), int(a.get("muestras", 12)))
        elif a.get("tomas"):
            lista = []
            for x in a["lista"].split(","):     # toma:seg[:nombre]
                p = x.split(":")
                lista.append((p[0], float(p[1]), p[2] if len(p) > 2 else p[0]))
            tomas(a["tomas"], lista, int(a.get("muestras", 24)))
