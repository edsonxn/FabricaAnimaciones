# -*- coding: utf-8 -*-
"""PASTA 3D (Mil por Minuto, 18-dic-2026, mpm_colgate): RECONSTRUCCIÓN procedural en Blender de cómo se hace un tubo de pasta
dental con rayas (sin logos ni marcas), en el estilo «arcilla» del canal (maqueta mate, como fabrica3d.py y bombon3d.py).

Tomas (cada una con su guion interno de N s, estirado al largo pedido con --seg):
  rayas    GANCHO: tubo acostado que se abre a lo largo: las rayas corren de punta a punta; un rodillo lo exprime y la cinta
           sale rayada sobre el cepillo
  llenado  línea de tubos parados con la tapa abajo: se llenan POR ATRÁS (la boquilla baja al fondo y sube con la pasta) y
           unas mordazas calientes aplastan y sellan la punta
  ojo      el «cuadrito» del tubo: el tubo gira hasta que el sensor ve la marca (foco rojo → verde) y entonces se sella
  mezcla   tanque en corte: caen los polvos, el ancla mezcla y, al hacer vacío, las burbujas suben y desaparecen
  tubo     la lámina impresa se enrolla en un mandril, se suelda la costura y le ponen hombro y tapa

  "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe" -b --factory-startup --python nucleo/pasta3d.py -- \
        --toma rayas --salida <carpeta> [--seg 10] [--muestras 24] [--cuadro N]
  python nucleo/pasta3d.py --tomas <carpeta> --lista rayas:12,llenado:12 [--muestras 24]   → <carpeta>/<toma>.mp4
  python nucleo/pasta3d.py --prueba <carpeta> --lista rayas,llenado          → tres cuadros por toma + hoja.jpg
"""
import math
import os
import random
import sys

BLENDER = r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
GUION = {"rayas": 12.0, "llenado": 12.0, "ojo": 9.0, "mezcla": 10.0, "tubo": 10.0}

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

    toma = args.get("toma", "rayas")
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

    # colores (arcilla del canal + pasta dental; sin logos ni marcas)
    def por_z(nombre, cortes, colores, rugoso=.8, capa=.15):
        """Material en bandas según la Z LOCAL del objeto (cortes en unidades de objeto; colores = len(cortes)+1)."""
        m = bpy.data.materials.new(nombre)
        nt, out = nodos(m)
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        b.inputs["Roughness"].default_value = rugoso
        b.inputs["Coat Weight"].default_value = capa
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs[0])
        lo, hi = cortes[0] - 1.0, cortes[-1] + 1.0
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = lo
        mr.inputs["From Max"].default_value = hi
        nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
        r = nt.nodes.new("ShaderNodeValToRGB")
        cr = r.color_ramp
        cr.interpolation = "CONSTANT"
        pos = [0.0] + [(c - lo) / (hi - lo) for c in cortes]
        while len(cr.elements) < len(pos):
            cr.elements.new(0.5)
        for i, p in enumerate(pos):
            cr.elements[i].position = min(.999, p)
            cr.elements[i].color = (*colores[i], 1)
        nt.links.new(mr.outputs[0], r.inputs[0])
        nt.links.new(r.outputs[0], b.inputs["Base Color"])
        nt.links.new(b.outputs[0], out.inputs[0])
        return m

    ROJO_T, BLANCO_T = (.78, .07, .07), (.94, .93, .90)
    P = dict(
        piso=mate("arena", (.93, .86, .74)), maquina=mate("crema", (.86, .80, .70)), marco=mate("verde_agua", (.38, .62, .60)),
        banda=mate("menta", (.55, .76, .66)), acento=mate("mostaza", (.95, .74, .30)), tubo=mate("terracota", (.86, .52, .36)),
        acero=mate("acero", (.62, .64, .66), rugoso=.45, metal=.6),
        pasta=mate("pasta", (.95, .95, .93), rugoso=.35, bump=.05, escala=18, capa=.3),
        roja=mate("raya_roja", (.85, .08, .10), rugoso=.35, capa=.3),
        azul=mate("raya_azul", (.10, .42, .90), rugoso=.35, capa=.3),
        tapa=mate("tapa", (.96, .96, .94), rugoso=.5),
        marca_ojo=mate("marca_ojo", (.05, .30, .16), rugoso=.6),
        cerda=mate("cerdas", (.40, .78, .95), rugoso=.6),
        mango=mate("mango", (.95, .74, .30), rugoso=.55),
        burbuja=mate("burbuja", (.52, .62, .74), rugoso=.12, capa=.6),
        polvo=mate("polvo", (.98, .97, .95), rugoso=1.0),
        luz_roja=mate("luz_roja", (1, .1, .05), emis=(1, .1, .05), emis_f=8.0),
        luz_verde=mate("luz_verde", (.1, 1, .25), emis=(.1, 1, .25), emis_f=8.0),
        brasa=mate("brasa", (1.0, .45, .12), emis=(1.0, .42, .08), emis_f=6.0),
        oscuro=mate("hueco", (.05, .04, .035)),
    )
    P["tubo_rojo"] = None      # se crea por toma (cortes según el largo)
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

    # ---------------------------------------------------------------- piezas de la pasta
    def tubo(nombre, L, r, plano=.5, loc=(0, 0, 0), padre=None, abierto=True, nang=48, nlar=36, arco=None, boca=True):
        """Tubo de pasta a lo largo de +Z: hombro en z=0 (boquilla hacia -Z), extremo abierto en z=L.
        Clave de forma «sellado»: el último `plano` del largo se aplasta (ancho en X, delgado en Y), como el engargolado."""
        bm = bmesh.new()
        anillos = []
        zs = [-.22, -.12, -.04] + [L * k / nlar for k in range(nlar + 1)]
        for z in zs:
            rr = (r * (.42 + .58 * ((z + .22) / .22) ** .6)) if z < 0 else r
            if arco:      # medio tubo (cáscara abierta): ángulos de arco[0] a arco[1], sin cerrar la vuelta
                angs = [arco[0] + (arco[1] - arco[0]) * i / nang for i in range(nang + 1)]
            else:
                angs = [2 * math.pi * i / nang for i in range(nang)]
            anillos.append([bm.verts.new((rr * math.cos(a_), rr * math.sin(a_), z)) for a_ in angs])
        nv = len(anillos[0])
        for a, b in zip(anillos, anillos[1:]):
            for i in range(nv if not arco else nv - 1):
                j = (i + 1) % nv
                bm.faces.new((a[i], a[j], b[j], b[i]))
        if not abierto and not arco:
            bm.faces.new(anillos[-1][::-1])
        me = malla_bm(nombre, bm)
        cortes = [L * .70, L * .86]
        mat = por_z(nombre + "_mat", cortes, [ROJO_T, BLANCO_T, ROJO_T])
        o = obj(nombre, me, loc, mat, padre)
        o.shape_key_add(name="base")
        k = o.shape_key_add(name="sellado", from_mix=False)
        z0 = L * (1 - plano)
        for v, kv in zip(me.vertices, k.data):
            x, y, z = v.co
            u = _suave((z - z0) / max(1e-6, L - z0)) if z > z0 else 0.0
            kv.co = Vector((x * (1 + .55 * u), y * (1 - .93 * u), z))
        so = o.modifiers.new("grosor", "SOLIDIFY")
        so.thickness = .012
        so.offset = -1
        if boca:      # boquilla y tapa
            cil(nombre + "_boca", r * .40, -.42, -.2, P["tapa"], padre=o)
        return o

    def sellar(o, fn):
        kb = o.data.shape_keys.key_blocks["sellado"]
        for f in range(1, nfr + 1):
            kb.value = fn(T(f))
            kb.keyframe_insert("value", frame=f)

    def varilla(nombre, r, largo, mat, loc=(0, 0, 0), rot=(0, 0, 0), padre=None, seg=32):
        """Cilindro de z=0 a z=largo (origen en la base: se estira con scale.z)."""
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=largo)
        for v in bm.verts:
            v.co.z += largo / 2
        o = obj(nombre, malla_bm(nombre, bm), loc, mat, padre)
        o.rotation_euler = rot
        return o

    def cortador(nombre, x0, y0, z0, x1, y1, z1, padre, objetivo_):
        cut = caja(nombre, x0, y0, z0, x1, y1, z1, P["oscuro"], padre=padre)
        cut.modifiers.clear()
        cut.hide_render = True
        cut.display_type = "WIRE"
        bo = objetivo_.modifiers.new("corte", "BOOLEAN")
        bo.operation = "DIFFERENCE"
        bo.solver = "EXACT"
        bo.object = cut
        return cut

    # ================================================================ TOMAS
    if toma == "rayas":
        # GANCHO: tubo acostado, se abre a lo largo (corte) y se ven las rayas que corren de punta a punta; un rodillo lo
        # exprime desde el fondo y la cinta sale ya rayada sobre el cepillo.
        L, R, ZC = 3.4, .5, 1.25
        t_ = tubo("tubo", L, R, plano=.32, loc=(1.6, 0, ZC), arco=(0, math.pi))          # mitad de atrás (y ≥ 0)
        t_.rotation_euler = (0, math.radians(90), 0)          # +Z local → +X: boquilla a la izquierda (-X)
        sellar(t_, lambda t: 1.0)
        fr_ = tubo("tubo_frente", L, R, plano=.32, loc=(1.6, 0, ZC), arco=(math.pi, 2 * math.pi), boca=False)
        sellar(fr_, lambda t: 1.0)
        anima(fr_, "location", lambda t: (1.6, -2.6 * tramo(t, 2.0, 3.8), ZC + 1.4 * tramo(t, 2.0, 3.8)))
        anima(fr_, "rotation_euler", lambda t: (math.radians(-70) * tramo(t, 2.0, 3.8), math.radians(90), 0))
        anima(fr_, "scale", lambda t: (1, 1, 1) if t < 3.9 else (0, 0, 0))
        LP = L * .74                                          # largo de la pasta adentro (antes del engargolado)
        rest = lambda t: 1 - .72 * tramo(t, 5.0, 10.0)         # lo que queda adentro
        core = varilla("pasta_dentro", R * .86, LP, P["pasta"], loc=(0, 0, .03), padre=t_, seg=48)
        anima(core, "scale", lambda t: (1, 1, max(.02, rest(t))))
        tiras = []
        for k, (ang, mat) in enumerate([(-150, "roja"), (-120, "azul"), (-90, "roja"), (-60, "azul"), (-30, "roja"), (150, "azul"),
                                        (90, "roja"), (30, "azul")]):
            a = math.radians(ang)
            tir = varilla(f"raya_{k}", R * .17, LP, P[mat], loc=(R * .78 * math.cos(a), R * .78 * math.sin(a), .03), padre=t_, seg=24)
            anima(tir, "scale", lambda t: (1, 1, max(.02, rest(t))))
            tiras.append(tir)
        # rodillo que exprime (viene del fondo hacia la boquilla)
        rod = varilla("rodillo_a", .16, 1.6, P["acero"], rot=(math.radians(90), 0, 0))
        rod2 = varilla("rodillo_b", .16, 1.6, P["acero"], rot=(math.radians(90), 0, 0))
        xr = lambda t: 1.42 + LP * rest(t) + .2
        anima(rod, "location", lambda t: (xr(t) + 1.2 * (1 - tramo(t, 4.0, 5.0)), .8, ZC + .66))
        anima(rod2, "location", lambda t: (xr(t) + 1.2 * (1 - tramo(t, 4.0, 5.0)), .8, ZC - .66))
        # cinta que sale por la boquilla (hacia -X) sobre el cepillo
        XB = 1.6 - .42
        largo_c = lambda t: max(.001, 2.6 * tramo(t, 5.3, 10.2))
        cinta = varilla("cinta", .16, 1.0, P["pasta"], loc=(XB, 0, ZC), rot=(0, math.radians(-90), 0), seg=40)
        anima(cinta, "scale", lambda t: (1, 1, largo_c(t)))
        for k, (ang, mat) in enumerate([(-150, "roja"), (-110, "azul"), (-70, "roja"), (-30, "azul"), (90, "roja"), (40, "azul"), (140, "azul")]):
            a = math.radians(ang)
            c = varilla(f"cinta_raya_{k}", .05, 1.0, P[mat], loc=(XB, .13 * math.cos(a), ZC + .13 * math.sin(a)),
                        rot=(0, math.radians(-90), 0), seg=16)
            anima(c, "scale", lambda t: (1, 1, largo_c(t)))
        # cepillo
        caja("mango", -4.6, -.13, ZC - .62, 1.25, .13, ZC - .46, P["mango"])
        bm = bmesh.new()
        for i in range(30):
            for j in range(4):
                c = (-1.5 + i * .088, -.10 + j * .068, ZC - .30)
                g = bmesh.ops.create_cube(bm, size=1.0)
                for vv in g["verts"]:
                    vv.co = Vector((vv.co.x * .055 + c[0], vv.co.y * .05 + c[1], vv.co.z * .28 + c[2]))
        obj("cerdas", malla_bm("cerdas", bm, False), (0, 0, 0), P["cerda"])
        camara = [(0, (1.4, -4.6, 2.6), (1.6, 0, ZC), 42), (2.0, (2.1, -4.0, 2.2), (1.9, 0, ZC), 44),
                  (4.4, (2.0, -5.0, 2.4), (1.8, 0, ZC), 38), (7.5, (.6, -5.4, 2.5), (.6, 0, ZC - .1), 36),
                  (10.5, (-.2, -3.4, 2.2), (-.2, 0, ZC - .15), 44), (12, (-.4, -3.1, 2.1), (-.3, 0, ZC - .15), 46)]

    elif toma in ("llenado", "ojo"):
        L, R = 2.2, .32
        Z0 = .78                       # altura del hombro (la tapa abajo, en la copa)
        ZT = Z0 + L                    # boca abierta arriba
        caja("mesa", -9, -1.0, 0, 9, 1.0, .40, P["maquina"])
        if toma == "llenado":
            s = [1.2 + 2.0 * k for k in range(14)]
            MOV = .7

            def pos(t):
                return sum(tramo(t, a, a + MOV) for a in s)

            def ds(j):
                return 0.0 if j <= 0 else s[j - 1] + MOV

            def fill(i, t):
                return 1.0 if i < 0 else tramo(t, ds(i) + .25, ds(i) + 1.05)

            def sello(i, t):
                j = i + 2
                return 1.0 if j < 0 else tramo(t, ds(j) + .35, ds(j) + .75)
            for i in range(-4, 9):
                h = bpy.data.objects.new(f"porta_{i}", None)
                link(h)
                anima(h, "location", lambda t, i=i: (-i + pos(t), 0, 0))
                cil(f"copa_{i}", .40, .40, Z0 - .05, P["marco"], padre=h)
                tb = tubo(f"tubo_{i}", L, R, plano=.30, loc=(0, 0, Z0), padre=h)
                sellar(tb, lambda t, i=i: sello(i, t))
                pz = varilla(f"pasta_{i}", R * .86, L * .68 + .15, P["pasta"], loc=(0, 0, -.15), padre=tb, seg=32)
                anima(pz, "scale", lambda t, i=i: (1, 1, max(.002, fill(i, t))))
            # boquilla de llenado (x = 0): baja hasta el fondo y sube con la pasta
            caja("puente", -1.2, -.9, ZT + 1.6, 3.2, .9, ZT + 2.0, P["acento"])
            for xx in (-1.1, 3.1):
                caja("pata", xx - .1, .7, 0, xx + .1, .9, ZT + 1.6, P["acento"])
            noz = varilla("boquilla", .09, 2.6, P["acero"], seg=24)

            def punta(t):
                j = int(round(pos(t)))
                d0, d1 = ds(j), (s[j] if j < len(s) else 99)
                f = fill(j, t)
                dentro = tramo(t, d0, d0 + .22) * (1 - tramo(t, d1 - .32, d1 - .08))
                nivel = Z0 - .15 + f * (L * .68 + .15) + .08
                return nivel * dentro + (ZT + .45) * (1 - dentro)
            anima(noz, "location", lambda t: (0, 0, punta(t)))
            # mordazas calientes (x = 2): cierran desde ±Y y aplastan la punta
            def cierre(t):
                j = int(round(pos(t)))
                d0, d1 = ds(j), (s[j] if j < len(s) else 99)
                return tramo(t, d0 + .25, d0 + .5) * (1 - tramo(t, d1 - .4, d1 - .15))
            for lado in (-1, 1):
                mj = caja(f"mordaza_{lado}", 1.55, -.18, ZT - .50, 2.45, .18, ZT + .02, P["acero"])
                caja(f"brasa_{lado}", 1.6, -.03, ZT - .45, 2.4, .03, ZT - .05, P["brasa"], padre=mj)
                anima(mj, "location", lambda t, lado=lado: (2.0, lado * (.62 - .38 * cierre(t)), ZT - .24))
            camara = [(0, (2.2, -4.4, 7.4), (.6, 0, ZT - .3), 32), (6, (1.6, -4.8, 7.0), (.9, 0, ZT - .4), 34),
                      (12, (3.4, -5.0, 6.2), (1.6, 0, ZT - .6), 36)]
        else:   # ojo: el «cuadrito» del tubo es para el sensor de la máquina
            h = bpy.data.objects.new("porta", None)
            link(h)
            cil("copa", .40, .40, Z0 - .05, P["marco"])
            tb = tubo("tubo", L, R, plano=.30, loc=(0, 0, Z0), padre=h)
            ZM = L * .62
            marca = caja("marca_ojo", R + .002, -.09, ZM - .09, R + .03, .09, ZM + .09, P["marca_ojo"], padre=tb)
            gira = lambda t: math.radians(-430) * (1 - tramo(t, .4, 4.0))
            anima(h, "rotation_euler", lambda t: (0, 0, gira(t)))
            sellar(tb, lambda t: tramo(t, 5.6, 6.3))
            # sensor (a +X, a la altura de la marca) con su rayo y su foco rojo → verde
            caja("sensor", 1.25, -.22, Z0 + ZM - .2, 1.75, .22, Z0 + ZM + .2, P["acento"])
            caja("poste", 1.42, -.08, .4, 1.58, .08, Z0 + ZM - .2, P["marco"])
            rayo = varilla("rayo", .012, 1.0, P["luz_roja"], loc=(1.25, 0, Z0 + ZM), rot=(0, math.radians(-90), 0), seg=8)
            anima(rayo, "scale", lambda t: (1, 1, .9))
            fr = esfera("foco_rojo", .09, (1.5, -.26, Z0 + ZM + .3), P["luz_roja"])
            fv = esfera("foco_verde", .09, (1.5, -.26, Z0 + ZM + .3), P["luz_verde"])
            anima(fr, "scale", lambda t: (1, 1, 1) if t < 4.0 else (0, 0, 0))
            anima(fv, "scale", lambda t: (0, 0, 0) if t < 4.0 else (1.1, 1.1, 1.1))
            for lado in (-1, 1):
                mj = caja(f"mordaza_{lado}", -.45, -.18, ZT - .50, .45, .18, ZT + .02, P["acero"])
                caja(f"brasa_{lado}", -.4, -.03, ZT - .45, .4, .03, ZT - .05, P["brasa"], padre=mj)
                anima(mj, "location", lambda t, lado=lado: (0, lado * (.62 - .38 * tramo(t, 5.4, 6.0) * (1 - tramo(t, 7.4, 7.9))), ZT - .24))
            camara = [(0, (2.6, -3.4, 3.4), (.4, 0, Z0 + ZM), 40), (3.2, (2.4, -2.6, 3.0), (.7, 0, Z0 + ZM), 52),
                      (4.6, (1.9, -2.2, 3.0), (.6, 0, Z0 + ZM), 58), (6.4, (2.8, -3.8, 3.8), (.3, 0, ZT - .5), 42),
                      (9, (3.0, -4.0, 3.9), (.3, 0, ZT - .6), 40)]

    elif toma == "mezcla":
        RT, HT = 1.6, 3.0
        tanque = cil("tanque", RT, .3, HT, P["acero"], seg=64)
        hueco = cil("hueco", RT - .08, .38, HT + .1, P["oscuro"], seg=64)
        hueco.hide_render = True
        hueco.display_type = "WIRE"
        b0 = tanque.modifiers.new("hueco", "BOOLEAN")
        b0.operation, b0.solver, b0.object = "DIFFERENCE", "EXACT", hueco
        tapa_ = cil("tapa_tanque", RT + .05, HT, HT + .14, P["acero"], seg=64)
        pasta = cil("masa", RT - .1, .38, 2.25, P["pasta"], seg=64)
        for o_ in (tanque, tapa_, pasta):
            c_ = caja("corte_" + o_.name, -3, -3.4, -1, 3, 0, 5, P["oscuro"])
            c_.modifiers.clear()
            c_.hide_render = True
            c_.display_type = "WIRE"
            bo = o_.modifiers.new("corte", "BOOLEAN")
            bo.operation, bo.solver, bo.object = "DIFFERENCE", "EXACT", c_
        caja("patas", -1.2, -1.2, 0, 1.2, 1.2, .3, P["marco"])
        # agitador (ancla) que gira
        ag = bpy.data.objects.new("agitador", None)
        link(ag)
        ag.location = (0, 0, 0)
        varilla("eje", .09, HT + 1.2, P["tapa"], loc=(0, 0, .5), padre=ag)
        caja("pala_a", -1.30, -.06, .55, -1.16, .06, 2.4, P["acento"], padre=ag)
        caja("pala_b", 1.16, -.06, .55, 1.30, .06, 2.4, P["acento"], padre=ag)
        caja("pala_c", -1.30, -.06, .5, 1.30, .06, .66, P["acento"], padre=ag)
        anima(ag, "rotation_euler", lambda t: (0, 0, 2.2 * t + .6 * tramo(t, 3, 4) * t))
        # motor y tubo de vacío arriba; manómetro que baja
        caja("motor", -.45, -.45, HT + .14, .45, .45, HT + 1.0, P["marco"])
        tubo_v = varilla("tubo_vacio", .14, 2.2, P["acero"], loc=(.9, .6, HT + .14), seg=24)
        cil("manometro", .34, -.04, .04, P["tapa"], loc=(.9, .42, HT + 1.6), seg=48).rotation_euler = (math.radians(90), 0, 0)
        aguja = varilla("aguja", .025, .27, P["luz_roja"], loc=(.9, .35, HT + 1.6), seg=8)
        anima(aguja, "rotation_euler", lambda t: (0, math.radians(-75 + 150 * tramo(t, 3.2, 5.0)), 0))
        # polvos que caen al principio (carbonato / sílice)
        bm = bmesh.new()
        for i in range(900):
            c = (rnd.uniform(-.5, .5), rnd.uniform(.05, .6), rnd.uniform(2.3, 14))
            g = bmesh.ops.create_cube(bm, size=rnd.uniform(.03, .06))
            for vv in g["verts"]:
                vv.co = Vector((vv.co.x + c[0], vv.co.y + c[1], vv.co.z + c[2]))
        lluvia = obj("polvo", malla_bm("polvo", bm, False), (0, 0, 0), P["polvo"])
        anima(lluvia, "location", lambda t: (0, 0, -4.0 * t if t < 3.0 else -60))
        # burbujas en la cara del corte: suben y desaparecen al prender el vacío
        burb = []
        for i in range(70):
            x, z = rnd.uniform(-1.35, 1.35), rnd.uniform(.5, 2.1)
            r_ = rnd.uniform(.04, .10)
            b = esfera(f"burbuja_{i}", r_, (x, -.01, z), P["burbuja"], seg=16, anillos=8)
            t_on = 3.2 + rnd.uniform(0, 1.6)
            anima(b, "location", lambda t, x=x, z=z, t_on=t_on: (x, -.01, z + max(0.0, t - t_on) * .9))
            anima(b, "scale", lambda t, z=z, t_on=t_on: tuple([max(0.0, 1 - tramo(t, t_on + .2, t_on + .2 + (2.2 - z) / .9))] * 3))
        camara = [(0, (2.2, -6.0, 4.6), (0, 0, 2.0), 34), (3.0, (1.4, -5.6, 3.6), (0, 0, 1.6), 38),
                  (6.5, (-.4, -5.2, 3.0), (0, 0, 1.4), 42), (10, (-1.6, -5.4, 3.2), (0, 0, 1.6), 40)]

    elif toma == "tubo":
        # lámina impresa → se enrolla en un mandril → costura soldada → hombro y tapa
        R, L = .5, 2.6
        bm = bmesh.new()
        bmesh.ops.create_grid(bm, x_segments=72, y_segments=20, size=1.0)
        me = malla_bm("lamina", bm)
        for v in me.vertices:
            u, w_ = (v.co.x + 1) / 2, (v.co.y + 1) / 2
            v.co = Vector(((u - .5) * 2 * math.pi * R * .985, 0, w_ * L))
        lam = obj("lamina", me, (0, 0, .5), por_z("lamina_mat", [L * .70, L * .86], [ROJO_T, BLANCO_T, ROJO_T]))
        lam.shape_key_add(name="base")
        k = lam.shape_key_add(name="enrollado", from_mix=False)
        for v, kv in zip(me.vertices, k.data):
            a = v.co.x / R
            kv.co = Vector((R * math.sin(a), R * math.cos(a) - R, v.co.z))
        so = lam.modifiers.new("grosor", "SOLIDIFY")
        so.thickness = .012
        kb = lam.data.shape_keys.key_blocks["enrollado"]
        for f in range(1, nfr + 1):
            kb.value = tramo(T(f), 1.4, 4.0)
            kb.keyframe_insert("value", frame=f)
        mand = cil("mandril", R * .93, 0, L + .3, P["acero"], loc=(0, R, .4))
        anima(mand, "location", lambda t: (0, -R, .4 - 3.2 * (1 - tramo(t, 0, 1.2))))
        sold = varilla("soldadura", .03, L, P["brasa"], loc=(0, -2 * R, .5), seg=12)
        anima(sold, "scale", lambda t: (1 - tramo(t, 6.4, 7.0) + .001, 1 - tramo(t, 6.4, 7.0) + .001, max(.001, tramo(t, 4.2, 6.0))))
        hombro = cil("hombro", R * 1.01, 0, .26, P["tapa"], r1=R * .36, seg=48)
        anima(hombro, "location", lambda t: (0, -R, .5 + L + 2.4 * (1 - tramo(t, 6.4, 7.6))))
        tapa_ = cil("tapa", R * .5, 0, .34, P["tapa"], seg=48)
        anima(tapa_, "location", lambda t: (0, -R, .5 + L + .26 + 1.8 * (1 - tramo(t, 7.8, 9.4))))
        anima(tapa_, "rotation_euler", lambda t: (0, 0, -6.0 * tramo(t, 7.8, 9.6)))
        camara = [(0, (1.6, -5.2, 2.6), (0, -.3, 1.7), 36), (4.0, (2.4, -4.4, 2.4), (0, -.5, 1.8), 40),
                  (6.6, (1.2, -4.2, 3.4), (0, -.5, 2.6), 42), (10, (2.0, -4.6, 3.4), (0, -.5, 2.3), 38)]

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
